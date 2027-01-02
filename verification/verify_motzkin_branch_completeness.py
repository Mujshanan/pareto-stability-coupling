#!/usr/bin/env python3
"""Exact completeness check for canonical Lemma-1 branch orders in MOTZKIN rows."""
import argparse, gzip, hashlib, itertools, json
from collections import Counter

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
H = (0,0,3,4,6,7)
EXPECTED_RECORDS = 4266
EXPECTED_BRANCHES = 4465

def canonical_branches(ms):
    n=5
    pay=[(H[s[0]],H[s[1]]) for s in ms]
    parent=list(range(n))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b: parent[b]=a
    for i,j in itertools.combinations(range(n),2):
        pi,pj=pay[i],pay[j]
        i_le_j=pi[0]<=pj[0] and pi[1]<=pj[1]
        j_le_i=pj[0]<=pi[0] and pj[1]<=pi[1]
        if not i_le_j and not j_le_i:
            union(i,j)
    raw={}
    for i in range(n): raw.setdefault(find(i),[]).append(i)
    comps=[tuple(sorted(g)) for g in raw.values()]
    comp_of={i:k for k,g in enumerate(comps) for i in g}
    precedence=set()
    for i,j in itertools.combinations(range(n),2):
        pi,pj=pay[i],pay[j]
        i_le_j=pi[0]<=pj[0] and pi[1]<=pj[1]
        j_le_i=pj[0]<=pi[0] and pj[1]<=pi[1]
        ci,cj=comp_of[i],comp_of[j]
        if i_le_j and not j_le_i:
            if ci!=cj: precedence.add((cj,ci))
        elif j_le_i and not i_le_j:
            if ci!=cj: precedence.add((ci,cj))
        if ms[i]==ms[j] and ci!=cj:
            precedence.add((ci,cj))
    out=set()
    for perm in itertools.permutations(range(len(comps))):
        pos={c:k for k,c in enumerate(perm)}
        if all(pos[a]<pos[b] for a,b in precedence):
            out.add(tuple(comps[c] for c in perm))
    return out

def canonical_stored(branch):
    cls=branch.get("cls_order")
    if not isinstance(cls,list) or not cls: raise ValueError("missing cls_order")
    flat=[]; result=[]
    for group in cls:
        if not isinstance(group,list) or not group: raise ValueError("empty/malformed class")
        g=tuple(sorted(group)); result.append(g); flat.extend(g)
    if sorted(flat)!=list(range(5)) or len(flat)!=5:
        raise ValueError("cls_order is not a partition of five indices")
    return tuple(result)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True);p.add_argument("--output",required=True)
    a=p.parse_args()
    digest=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if digest!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA-256 mismatch")
    records=[];seen=set()
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if not line.strip():continue
            rec=json.loads(line);idx=rec.get("idx")
            if type(idx)!=int or idx in seen: raise SystemExit(f"ABSTAIN: malformed/duplicate index at line {line_no}")
            seen.add(idx)
            if rec.get("type")=="MOTZKIN": records.append(rec)
    if len(records)!=EXPECTED_RECORDS:
        raise SystemExit(f"ABSTAIN: expected {EXPECTED_RECORDS} MOTZKIN rows, got {len(records)}")
    total=0;hist=Counter();mismatches=[]
    for rec in records:
        expected=canonical_branches(rec["ms"])
        try: actual=[canonical_stored(b) for b in rec.get("branches",[])]
        except Exception as e:
            mismatches.append({"idx":rec["idx"],"error":str(e)});continue
        if len(actual)!=len(set(actual)):
            mismatches.append({"idx":rec["idx"],"error":"duplicate stored branch order"});continue
        if set(actual)!=expected:
            mismatches.append({"idx":rec["idx"],"expected_count":len(expected),"actual_count":len(actual)})
        total+=len(actual);hist[len(actual)]+=1
    if total!=EXPECTED_BRANCHES: raise SystemExit(f"ABSTAIN: expected {EXPECTED_BRANCHES} branches, got {total}")
    if mismatches: raise SystemExit(json.dumps({"status":"FAIL","mismatches":mismatches[:20],"count":len(mismatches)},indent=2))
    out={"status":"PASS","archive_sha256":digest,"motzkin_records":len(records),
         "stored_branches":total,"branch_order_sets_exactly_match":True,
         "records_by_branch_count":{str(k):hist[k] for k in sorted(hist)},
         "canonical_rule":"Incomparable payoff vectors are tied; strict componentwise dominance orders the weight classes; identical machine states are quotiented by increasing canonical index; all linear extensions are enumerated.",
         "scope_limit":"This validates the stored canonical branch-order list under the reconstructed Lemma-1 cone and identical-state symmetry rule. It does not recover the original exporter source or by itself prove the global theorem."}
    json.dump(out,open(a.output,"w",encoding="utf-8"),indent=2);print(json.dumps(out,indent=2))
if __name__=="__main__":main()
