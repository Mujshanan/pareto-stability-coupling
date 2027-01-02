#!/usr/bin/env python3
"""Exact integer-vectorized replay of 378 stable weights against all 5-machine moves.
Requires NumPy. Every candidate is evaluated with exact integer arithmetic.
"""
import argparse,base64,gzip,hashlib,itertools,json,zlib
from fractions import Fraction as F
import numpy as np
from verify_244_blockers_exact import H,STATES,pair_allowed
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def strict_forms(ms):
 pairs=[pair_allowed(tuple(ms[i]),tuple(ms[j])) for i,j in itertools.combinations(range(5),2)]
 if any(len(x)!=1 for x in pairs):raise ValueError('non-singleton pair interval')
 forms=[]
 for i in range(5):
  r=[F(0)]*5;r[i]=1;forms.append(r)
 for (i,j),parts in zip(itertools.combinations(range(5),2),pairs):
  (lo,lc),(hi,hc)=parts[0]
  if lo>0 and not lc:
   r=[F(0)]*5;r[i]=1;r[j]=-lo;forms.append(r)
  if hi is not None and not hc:
   r=[F(0)]*5;r[j]=hi;r[i]=-1;forms.append(r)
 return forms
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
 states=list(STATES);R=np.array([x[0] for x in states],dtype=np.int64);S=np.array([x[1] for x in states],dtype=np.int64);hh=np.array(H,dtype=np.int64)
 T=np.fromiter((z for tup in itertools.product(range(21),repeat=5) for z in tup),dtype=np.uint8,count=21**5*5).reshape((-1,5))
 rs=R[T].sum(axis=1);ss=S[T].sum(axis=1);order=np.lexsort((ss,rs));T=T[order];rs=rs[order];ss=ss[order]
 keys=np.stack([rs,ss],axis=1);uniq,starts,counts=np.unique(keys,axis=0,return_index=True,return_counts=True)
 lookup={(int(k[0]),int(k[1])):(int(st),int(ct)) for k,st,ct in zip(uniq,starts,counts)}
 checked=0;violations=[]
 for idx,k in assign[a.start:a.end]:
  rec=archive[idx];ms=[tuple(x) for x in rec['ms']];w=[F(x) for x in rays[k]]
  if any(x<=0 for x in w):raise SystemExit(f'FAIL {idx}: nonpositive witness')
  forms=strict_forms(ms)
  if any(sum(f[j]*w[j] for j in range(5))<=0 for f in forms):raise SystemExit(f'FAIL {idx}: witness outside strict pair domain')
  old=np.array([states.index(x) for x in ms],dtype=np.int64);target=(int(R[old].sum()),int(S[old].sum()))
  st,ct=lookup[target];cand=T[st:st+ct];cand=cand[np.all(cand!=old,axis=1)];checked+=len(cand)
  nr=R[cand];ns=S[cand];g0=hh[nr]-hh[R[old]][None,:];g1=hh[ns]-hh[S[old]][None,:]
  x=g0@np.array([int(z) for z in w],dtype=np.int64);y=g1@np.array([int(z) for z in w],dtype=np.int64)
  bad=np.flatnonzero((x>=0)&(y>=0)&(x+y>0))
  if len(bad):
   j=int(bad[0]);violations.append({'idx':idx,'old':[list(x) for x in ms],'new':[list(states[z]) for z in cand[j]],'gain0':int(x[j]),'gain1':int(y[j])})
 out={'archive_sha256':ARCHIVE_SHA,'range':[a.start,a.end],'witness_records':a.end-a.start,'five_machine_candidates_checked':checked,'violating_records':len(violations),'violations':violations,
      'claim':'Each supplied weight is strictly admissible and has no Pareto-improving replacement involving all five machines.'}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps({k:v for k,v in out.items() if k!='violations'},indent=2))
if __name__=='__main__':main()
