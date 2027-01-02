#!/usr/bin/env python3
"""Check four-machine summary counts and its blocker-ID subset claim."""
import argparse,base64,json,zlib
ARCHIVE_SHA='92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f'
def decode(path,key):
 d=json.load(open(path,encoding='utf-8'))
 return json.loads(zlib.decompress(base64.b64decode(d[key])))
def main():
 p=argparse.ArgumentParser();p.add_argument('--summary',required=True);p.add_argument('--partition',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 s=json.load(open(a.summary,encoding='utf-8'));q=json.load(open(a.partition,encoding='utf-8'))
 if s.get('archive_sha256')!=ARCHIVE_SHA or q.get('archive_sha256')!=ARCHIVE_SHA:raise SystemExit('ABSTAIN: archive identity')
 data=decode(a.summary,'summary_zlib_base64');classes=decode(a.partition,'classes_zlib_base64')
 if data.get('record_count')!=630 or data.get('uniform_blocker_records')!=213:raise SystemExit('ABSTAIN: summary counts')
 expected={'records':630,'vertices':1661,'active_sets':3138844,'candidates':4072613,'vertexpass':148035,'blocker_moves':11609}
 if data.get('totals')!=expected:raise SystemExit('ABSTAIN: aggregate totals differ')
 ids=data.get('uniform_blocker_ids')
 if not isinstance(ids,list) or len(ids)!=213 or len(set(ids))!=213:raise SystemExit('ABSTAIN: blocker ID list')
 triple=set(classes['uniform_stored_blockers'])|set(classes['uniform_fresh_blockers'])
 if not set(ids)<=triple:raise SystemExit('FAIL: four-machine blocker outside triple-uniform class')
 out={'status':'PASS','four_machine_uniform_blocker_records':213,'four_machine_blocker_moves':11609,'candidate_replacements':4072613,'all_213_already_triple_uniform_blocked':True,'new_records_eliminated':0}
 json.dump(out,open(a.output,'w'),indent=2);print(json.dumps(out,indent=2))
if __name__=='__main__':main()
