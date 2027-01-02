#!/usr/bin/env python3
"""Exact checker for 30 supplemental stable-weight witnesses."""
import argparse,gzip,hashlib,itertools,json
from fractions import Fraction as F
from verify_244_blockers_exact import H,STATES,pair_allowed
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def strict_forms(ms):
    pairs=[pair_allowed(tuple(ms[i]),tuple(ms[j])) for i,j in itertools.combinations(range(5),2)]
    if any(len(p)!=1 for p in pairs): raise ValueError('non-singleton pair interval')
    out=[]
    for i in range(5):
        r=[F(0)]*5;r[i]=1;out.append(r)
    for (i,j),parts in zip(itertools.combinations(range(5),2),pairs):
        (lo,lc),(hi,hc)=parts[0]
        if lo>0 and not lc:
            r=[F(0)]*5;r[i]=1;r[j]=-lo;out.append(r)
        if hi is not None and not hc:
            r=[F(0)]*5;r[j]=hi;r[i]=-1;out.append(r)
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--witnesses',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    if hashlib.sha256(open(a.archive,'rb').read()).hexdigest()!=ARCHIVE_SHA:raise SystemExit('ABSTAIN: archive hash')
    archive={}
    with gzip.open(a.archive,'rt',encoding='utf-8') as f:
        for n,line in enumerate(f,1):
            if line.strip():
                r=json.loads(line);i=r.get('idx')
                if type(i)!=int or i in archive:raise SystemExit(f'ABSTAIN: archive index line {n}')
                archive[i]=r
    d=json.load(open(a.witnesses,encoding='utf-8'))
    if d.get('archive_sha256')!=ARCHIVE_SHA or d.get('record_count')!=30:raise SystemExit('ABSTAIN: manifest')
    rays=d.get('rays');assign=d.get('assignments')
    if not isinstance(rays,list) or len(rays)!=2 or not isinstance(assign,list) or len(assign)!=30:raise SystemExit('ABSTAIN: assignment shape')
    ids=[x[0] for x in assign]
    if len(set(ids))!=30:raise SystemExit('ABSTAIN: duplicate IDs')
    groups={}
    for t in itertools.product(STATES,repeat=3):groups.setdefault((sum(x[0] for x in t),sum(x[1] for x in t)),[]).append(t)
    checked=0
    for idx,k in assign:
        if type(idx)!=int or type(k)!=int or not 0<=k<2:raise SystemExit('ABSTAIN: bad assignment')
        rec=archive.get(idx)
        if rec is None or rec.get('type')!='UNIV_3':raise SystemExit(f'FAIL {idx}: source')
        ms=[tuple(x) for x in rec['ms']];w=[F(x) for x in rays[k]]
        forms=strict_forms(ms)
        if any(sum(row[j]*w[j] for j in range(5))<=0 for row in forms):raise SystemExit(f'FAIL {idx}: inadmissible witness')
        for support in itertools.combinations(range(5),3):
            old=tuple(ms[i] for i in support);key=(sum(x[0] for x in old),sum(x[1] for x in old))
            for new in groups[key]:
                if new==old:continue
                g0=[0]*5;g1=[0]*5
                for j,i in enumerate(support):g0[i]=H[new[j][0]]-H[old[j][0]];g1[i]=H[new[j][1]]-H[old[j][1]]
                x=sum(w[i]*g0[i] for i in range(5));y=sum(w[i]*g1[i] for i in range(5))
                if x>=0 and y>=0 and x+y>0:raise SystemExit(f'FAIL {idx}: improving move')
                checked+=1
    result={'status':'PASS','archive_sha256':ARCHIVE_SHA,'witness_records':30,'candidate_moves_checked':checked,
            'claim':'Each of these 30 records has an admissible positive weight with no Pareto-improving move in the declared three-machine replacement universe.'}
    json.dump(result,open(a.output,'w'),indent=2);print(json.dumps(result,indent=2))
if __name__=='__main__':main()
