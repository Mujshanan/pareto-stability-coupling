#!/usr/bin/env python3
"""Exact four-machine uniform-blocker search over the 630-record partition."""
import argparse,base64,gzip,hashlib,itertools,collections,json,math,zlib
from fractions import Fraction as F
from verify_244_blockers_exact import H,STATES,pair_allowed,vertices_exact
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def strict_forms(ms):
 pairs=[pair_allowed(ms[i],ms[j]) for i,j in itertools.combinations(range(5),2)]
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
 p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--partition-manifest',required=True);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=630);p.add_argument('--output',required=True);a=p.parse_args()
 h=hashlib.sha256(open(a.archive,'rb').read()).hexdigest()
 if h!=ARCHIVE_SHA:raise SystemExit('ABSTAIN archive hash')
 d=json.load(open(a.partition_manifest,encoding='utf-8'))
 if d.get('archive_sha256')!=h:raise SystemExit('ABSTAIN partition/archive hash')
 classes=json.loads(zlib.decompress(base64.b64decode(d['classes_zlib_base64'])))
 ids=sorted(set().union(*(set(v) for v in classes.values())))
 if len(ids)!=630 or not 0<=a.start<=a.end<=630:raise SystemExit('ABSTAIN partition/range')
 wanted=set(ids);archive={}
 with gzip.open(a.archive,'rt',encoding='utf-8') as f:
  for n,line in enumerate(f,1):
   if line.strip():
    r=json.loads(line);idx=r.get('idx')
    if idx in wanted:archive[idx]=r
 if len(archive)!=630:raise SystemExit('ABSTAIN archive binding')
 groups=collections.defaultdict(list)
 for t in itertools.product(STATES,repeat=4):groups[(sum(x[0] for x in t),sum(x[1] for x in t))].append(t)
 supports=list(itertools.combinations(range(5),4)); totals=collections.Counter();blockers=[]
 for idx in ids[a.start:a.end]:
  ms=[tuple(x) for x in archive[idx]['ms']];verts,active=vertices_exact(ms);forms=strict_forms(ms)
  vint=[]
  for v in verts:
   den=1
   for x in v:den=math.lcm(den,x.denominator)
   vint.append(tuple(int(x*den) for x in v))
  formpos=[[sum(form[j]*v[j] for j in range(5))>0 for v in verts] for form in forms]
  cand=vp=0;found=[]
  for support in supports:
   old=tuple(ms[i] for i in support);key=(sum(x[0] for x in old),sum(x[1] for x in old))
   for new in groups[key]:
    if new==old or any(new[j]==old[j] for j in range(4)):continue
    cand+=1;g0=[0]*5;g1=[0]*5
    for j,i in enumerate(support):g0[i]=H[new[j][0]]-H[old[j][0]];g1[i]=H[new[j][1]]-H[old[j][1]]
    vals=[];ok=True
    for v in vint:
     x=sum(v[j]*g0[j] for j in range(5));y=sum(v[j]*g1[j] for j in range(5))
     if x<0 or y<0:ok=False;break
     vals.append((x,y))
    if not ok:continue
    vp+=1;zero=[k for k,(x,y) in enumerate(vals) if x+y==0]
    if zero and all(any(formpos[f][k] for k in zero) for f in range(len(forms))):continue
    found.append({'support':list(support),'old':[list(x) for x in old],'new':[list(x) for x in new],'g0':list(map(str,g0)),'g1':list(map(str,g1)),'zero_vertices':len(zero)})
  totals['records']+=1;totals['vertices']+=len(verts);totals['active_sets']+=active;totals['candidates']+=cand;totals['vertexpass']+=vp;totals['blocker_moves']+=len(found)
  if found:blockers.append({'idx':idx,'candidate_count':cand,'vertexpass_count':vp,'vertices':len(verts),'active_sets':active,'blockers':found})
 out={'archive_sha256':h,'range':[a.start,a.end],'record_count':630,'totals':dict(totals),'blocker_records':len(blockers),'blockers':blockers,
      'scope':'Exact sufficient uniform-blocker test over the closed pairwise polytope with strict-domain zero-face handling. No blocker does not prove stability.'}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps({k:v for k,v in out.items() if k!='blockers'},indent=2))
if __name__=='__main__':main()
