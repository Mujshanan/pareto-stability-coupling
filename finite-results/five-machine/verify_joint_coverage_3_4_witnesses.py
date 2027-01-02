#!/usr/bin/env python3
"""Exact integer-array verifier for 4-machine non-improvement at 378 weights."""
import argparse, base64, gzip, hashlib, itertools, json, zlib
from fractions import Fraction as F
import numpy as np
from verify_244_blockers_exact import H, STATES, pair_allowed

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
EXPECTED_WITNESSES = 378
EXPECTED_WITNESS_CANDIDATES = 3050827
EXPECTED_ALL630_CANDIDATES = 5262195
I64_MAX = 2**63-1

def strict_forms(ms):
    pairs=[pair_allowed(tuple(ms[i]),tuple(ms[j])) for i,j in itertools.combinations(range(5),2)]
    if any(len(p)!=1 for p in pairs):
        raise ValueError("non-singleton pairwise ratio set")
    forms=[]
    for i in range(5):
        row=[F(0)]*5; row[i]=F(1); forms.append(row)
    for (i,j),parts in zip(itertools.combinations(range(5),2),pairs):
        (lo,lo_closed),(hi,hi_closed)=parts[0]
        if lo>0 and not lo_closed:
            row=[F(0)]*5; row[i]=F(1); row[j]=-lo; forms.append(row)
        if hi is not None and not hi_closed:
            row=[F(0)]*5; row[j]=hi; row[i]=F(-1); forms.append(row)
    return forms

def make_groups4():
    groups={}
    for t in itertools.product(STATES,repeat=4):
        key=(sum(x[0] for x in t),sum(x[1] for x in t))
        groups.setdefault(key,[]).append(t)
    return groups

def four_gain_arrays(ms,groups):
    g0s=[];g1s=[]
    count=0
    for support in itertools.combinations(range(5),4):
        old=tuple(tuple(ms[i]) for i in support)
        key=(sum(x[0] for x in old),sum(x[1] for x in old))
        for new in groups[key]:
            if new==old: continue
            count+=1
            g0=[0]*5;g1=[0]*5
            for j,i in enumerate(support):
                g0[i]=H[new[j][0]]-H[old[j][0]]
                g1[i]=H[new[j][1]]-H[old[j][1]]
            g0s.append(g0);g1s.append(g1)
    return np.asarray(g0s,dtype=np.int64),np.asarray(g1s,dtype=np.int64),count

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True)
    p.add_argument("--witnesses",required=True)
    p.add_argument("--partition",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    ah=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if ah!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA-256 mismatch")
    archive={}
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if line.strip():
                rec=json.loads(line);idx=rec.get("idx")
                if type(idx)!=int or idx in archive:
                    raise SystemExit(f"ABSTAIN: malformed/duplicate archive index at line {line_no}")
                archive[idx]=rec
    wm=json.load(open(a.witnesses,encoding="utf-8"))
    if wm.get("archive_sha256")!=ah or wm.get("record_count")!=EXPECTED_WITNESSES:
        raise SystemExit("ABSTAIN: witness manifest/archive mismatch")
    rays=wm.get("rays"); assignments=wm.get("assignments")
    if not isinstance(rays,list) or not isinstance(assignments,list) or len(assignments)!=EXPECTED_WITNESSES:
        raise SystemExit("ABSTAIN: malformed witness manifest")
    witness_rows=[]
    for idx,k in assignments:
        if type(idx)!=int or type(k)!=int or not 0<=k<len(rays):
            raise SystemExit("ABSTAIN: malformed ray assignment")
        witness_rows.append((idx,[int(x) for x in rays[k]]))
    witness_ids={idx for idx,_ in witness_rows}
    if len(witness_ids)!=EXPECTED_WITNESSES:
        raise SystemExit("ABSTAIN: duplicate witness IDs")

    pm=json.load(open(a.partition,encoding="utf-8"))
    if pm.get("archive_sha256")!=ah or pm.get("pairwise_feasible_count")!=630:
        raise SystemExit("ABSTAIN: partition manifest/archive mismatch")
    try:
        classes=json.loads(zlib.decompress(base64.b64decode(pm["classes_zlib_base64"])))
    except Exception as e:
        raise SystemExit("ABSTAIN: invalid partition class payload: "+str(e))
    if set(classes)!={
        "uniform_stored_blockers","uniform_fresh_blockers",
        "stable_at_one_positive_weight","family_blocked_at_every_positive_weight"
    }:
        raise SystemExit("ABSTAIN: partition class keys")
    if set(classes["stable_at_one_positive_weight"])!=witness_ids:
        raise SystemExit("ABSTAIN: witness IDs do not equal partition stable-weight class")
    all_ids=set().union(*(set(v) for v in classes.values()))
    if len(all_ids)!=630:
        raise SystemExit("ABSTAIN: partition union is not 630")

    groups=make_groups4()
    witness_count=0
    max_integer_dot_bound=0
    for idx,w in witness_rows:
        rec=archive.get(idx)
        if rec is None or rec.get("type")!="UNIV_3":
            raise SystemExit(f"FAIL {idx}: missing/non-UNIV_3 source")
        ms=rec["ms"]
        if any(x<=0 for x in w):
            raise SystemExit(f"FAIL {idx}: nonpositive witness coordinate")
        if any(sum(row[j]*w[j] for j in range(5))<=0 for row in strict_forms(ms)):
            raise SystemExit(f"FAIL {idx}: witness outside strict positive domain")
        bound=7*sum(w)
        if bound>=I64_MAX:
            raise SystemExit(f"ABSTAIN {idx}: int64 safety bound not met")
        max_integer_dot_bound=max(max_integer_dot_bound,bound)
        G0,G1,count=four_gain_arrays(ms,groups)
        x=G0@np.asarray(w,dtype=np.int64)
        y=G1@np.asarray(w,dtype=np.int64)
        if np.any((x>=0)&(y>=0)&((x+y)>0)):
            j=int(np.flatnonzero((x>=0)&(y>=0)&((x+y)>0))[0])
            raise SystemExit(f"FAIL {idx}: Pareto-improving four-machine move at candidate index {j}")
        witness_count+=count
    if witness_count!=EXPECTED_WITNESS_CANDIDATES:
        raise SystemExit(f"ABSTAIN: witness candidate count mismatch: {witness_count}")

    all_count=0
    for idx in all_ids:
        rec=archive.get(idx)
        if rec is None or rec.get("type")!="UNIV_3":
            raise SystemExit(f"FAIL {idx}: partition member not bound to archive")
        ms=rec["ms"]
        for support in itertools.combinations(range(5),4):
            old=[ms[i] for i in support]
            key=(sum(x[0] for x in old),sum(x[1] for x in old))
            all_count+=len(groups[key])-1
    if all_count!=EXPECTED_ALL630_CANDIDATES:
        raise SystemExit(f"ABSTAIN: all-630 candidate count mismatch: {all_count}")

    out={"status":"PASS","archive_sha256":ah,"stable_weight_witnesses":len(witness_rows),
         "four_machine_candidates_checked_at_witnesses":witness_count,
         "full_630_record_four_machine_candidate_universe":all_count,
         "pareto_improving_four_machine_moves_at_witnesses":0,
         "maximum_proven_int64_dot_bound":max_integer_dot_bound,
         "integer_arithmetic":"NumPy int64 dot products; overflow excluded by checked bound 7*sum(weights) < 2^63.",
         "claim":"Each of the 378 stable-weight records has a strictly admissible weight with no Pareto-improving move of support size three or four.",
         "scope_limit":"This does not establish stability against five-machine moves or at every positive weight."}
    json.dump(out,open(a.output,"w",encoding="utf-8"),indent=2)
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()
