#!/usr/bin/env python3
"""Count the exact all-five-changed S^5 replacement universe by dynamic programming."""
import argparse,base64,gzip,hashlib,itertools,json,zlib
from collections import defaultdict
from verify_244_blockers_exact import STATES
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def main():
 p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--partition',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 if hashlib.sha256(open(a.archive,'rb').read()).hexdigest()!=ARCHIVE_SHA:raise SystemExit('ABSTAIN archive hash')
 d=json.load(open(a.partition,encoding='utf-8'))
 if d.get('archive_sha256')!=ARCHIVE_SHA:raise SystemExit('ABSTAIN partition hash')
 classes=json.loads(zlib.decompress(base64.b64decode(d['classes_zlib_base64'])))
 ids=sorted(set().union(*(set(v) for v in classes.values())))
 if len(ids)!=630:raise SystemExit('ABSTAIN expected 630 records')
 wanted=set(ids);archive={}
 with gzip.open(a.archive,'rt',encoding='utf-8') as f:
  for n,line in enumerate(f,1):
   if line.strip():
    r=json.loads(line);idx=r.get('idx')
    if idx in wanted:archive[idx]=r
 if len(archive)!=630:raise SystemExit('ABSTAIN archive binding')
 total=0;minimum=None;maximum=0
 for idx in ids:
  old=[tuple(x) for x in archive[idx]['ms']];target=(sum(x[0] for x in old),sum(x[1] for x in old))
  dp={(0,0):1}
  for oldstate in old:
   nxt=defaultdict(int)
   for (a0,b0),count in dp.items():
    for state in STATES:
     if state!=oldstate:nxt[(a0+state[0],b0+state[1])]+=count
   dp=nxt
  n=dp.get(target,0);total+=n;minimum=n if minimum is None else min(minimum,n);maximum=max(maximum,n)
 out={'archive_sha256':ARCHIVE_SHA,'records':630,'five_machine_all_changed_candidates':total,'minimum_per_record':minimum,'maximum_per_record':maximum,
      'method':'Exact integer dynamic programming; each position excludes its original state and the final two resource sums equal the original totals.'}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps(out,indent=2))
if __name__=='__main__':main()
