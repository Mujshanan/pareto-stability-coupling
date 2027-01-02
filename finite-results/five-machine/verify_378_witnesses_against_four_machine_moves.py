#!/usr/bin/env python3
"""Check 378 exact stable-weight witnesses against all genuine four-machine moves."""
import argparse,base64,gzip,hashlib,itertools,collections,json,zlib
from fractions import Fraction as F
from verify_244_blockers_exact import H,STATES
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def main():
 p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--witnesses',required=True);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=378);p.add_argument('--output',required=True);a=p.parse_args()
 if hashlib.sha256(open(a.archive,'rb').read()).hexdigest()!=ARCHIVE_SHA:raise SystemExit('ABSTAIN archive hash')
 d=json.load(open(a.witnesses,encoding='utf-8'))
 if d.get('archive_sha256')!=ARCHIVE_SHA or d.get('record_count')!=378:raise SystemExit('ABSTAIN witness manifest')
 payload=json.loads(zlib.decompress(base64.b64decode(d['payload_zlib_base64'])))
 rays=payload['rays'];assign=payload['assignments']
 if len(assign)!=378 or len({x[0] for x in assign})!=378 or not 0<=a.start<=a.end<=378:raise SystemExit('ABSTAIN assignment/range')
 archive={};wanted={idx for idx,k in assign}
 with gzip.open(a.archive,'rt',encoding='utf-8') as f:
  for n,line in enumerate(f,1):
   if line.strip():
    r=json.loads(line);idx=r.get('idx')
    if idx in wanted:archive[idx]=r
 if len(archive)!=378:raise SystemExit('ABSTAIN archive binding')
 groups=collections.defaultdict(list)
 for t in itertools.product(STATES,repeat=4):groups[(sum(x[0] for x in t),sum(x[1] for x in t))].append(t)
 supports=list(itertools.combinations(range(5),4));checked=violations=0;bad=[]
 for idx,k in assign[a.start:a.end]:
  ms=[tuple(x) for x in archive[idx]['ms']];w=[F(x) for x in rays[k]]
  if any(x<=0 for x in w):raise SystemExit(f'FAIL {idx}: nonpositive witness')
  for support in supports:
   old=tuple(ms[i] for i in support);key=(sum(x[0] for x in old),sum(x[1] for x in old))
   for new in groups[key]:
    if new==old or any(new[j]==old[j] for j in range(4)):continue
    checked+=1;g0=[0]*5;g1=[0]*5
    for j,i in enumerate(support):g0[i]=H[new[j][0]]-H[old[j][0]];g1[i]=H[new[j][1]]-H[old[j][1]]
    x=sum(w[i]*g0[i] for i in range(5));y=sum(w[i]*g1[i] for i in range(5))
    if x>=0 and y>=0 and x+y>0:
     violations+=1;bad.append({'idx':idx,'support':list(support),'old':[list(x) for x in old],'new':[list(x) for x in new],'gain0':str(x),'gain1':str(y)});break
   if bad and bad[-1]['idx']==idx:break
 out={'archive_sha256':ARCHIVE_SHA,'range':[a.start,a.end],'witness_records':a.end-a.start,'four_machine_candidates_checked':checked,'violating_records':violations,'violations':bad}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps({k:v for k,v in out.items() if k!='violations'},indent=2))
if __name__=='__main__':main()
