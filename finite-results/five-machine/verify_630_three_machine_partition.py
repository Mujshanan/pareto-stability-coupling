#!/usr/bin/env python3
"""Verify disjoint/exhaustive class partition for the 630 pairwise-feasible records."""
import argparse,base64,gzip,hashlib,json,zlib
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
EXPECTED={'uniform_stored_blockers':203,'uniform_fresh_blockers':41,'stable_at_one_positive_weight':378,'family_blocked_at_every_positive_weight':8}
def main():
 p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--manifest',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 h=hashlib.sha256(open(a.archive,'rb').read()).hexdigest()
 if h!=ARCHIVE_SHA:raise SystemExit('ABSTAIN: archive hash mismatch')
 d=json.load(open(a.manifest,encoding='utf-8'))
 if d.get('archive_sha256')!=h or d.get('pairwise_feasible_count')!=630:raise SystemExit('ABSTAIN: manifest/archive mismatch')
 try: classes=json.loads(zlib.decompress(base64.b64decode(d['classes_zlib_base64'])))
 except Exception as e:raise SystemExit('ABSTAIN: invalid compressed class manifest: '+str(e))
 if not isinstance(classes,dict) or set(classes)!=set(EXPECTED):raise SystemExit('ABSTAIN: class keys')
 sets={}
 for name,n in EXPECTED.items():
  vals=classes[name]
  if not isinstance(vals,list) or len(vals)!=n or any(type(x)!=int for x in vals) or len(set(vals))!=n:raise SystemExit(f'ABSTAIN: malformed class {name}')
  sets[name]=set(vals)
 names=list(sets);overlaps=[]
 for i in range(len(names)):
  for j in range(i+1,len(names)):
   if sets[names[i]]&sets[names[j]]:overlaps.append([names[i],names[j],sorted(sets[names[i]]&sets[names[j]])])
 if overlaps:raise SystemExit('FAIL: overlapping classes '+str(overlaps))
 union=set().union(*sets.values())
 if len(union)!=630:raise SystemExit('FAIL: union size')
 archive={}
 with gzip.open(a.archive,'rt',encoding='utf-8') as f:
  for n,line in enumerate(f,1):
   if line.strip():
    r=json.loads(line);idx=r.get('idx')
    if type(idx)!=int or idx in archive:raise SystemExit(f'ABSTAIN: bad archive index line {n}')
    archive[idx]=r
 for idx in union:
  if idx not in archive or archive[idx].get('type')!='UNIV_3':raise SystemExit(f'FAIL: class member {idx} is not an archived UNIV_3 record')
 out={'status':'PASS','archive_sha256':h,'pairwise_feasible_records':630,'disjoint_classes':{k:len(v) for k,v in sets.items()},'union_records':len(union),'overlaps':0,'all_ids_bind_to_archive':True}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps(out,indent=2))
if __name__=='__main__':main()
