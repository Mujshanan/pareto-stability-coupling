#!/usr/bin/env python3
"""Exact integer-array replay of all nontrivial supports k=2,3,4,5."""
import argparse, base64, gzip, hashlib, itertools, json, zlib
from collections import Counter
from fractions import Fraction as F
import numpy as np
from verify_244_blockers_exact import H, STATES, pair_allowed

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
EXPECTED_WITNESSES = 378
EXPECTED_ALL = {2:41212,3:656609,4:5262195,5:17649574}
EXPECTED_WITNESS = {2:24255,3:380603,4:3050827,5:10238213}
I64_MAX=2**63-1

def strict_forms(ms):
    pairs=[pair_allowed(tuple(ms[i]),tuple(ms[j])) for i,j in itertools.combinations(range(5),2)]
    if any(len(p)!=1 for p in pairs):
        raise ValueError("non-singleton pairwise ratio set")
    forms=[]
    for i in range(5):
        row=[F(0)]*5;row[i]=F(1);forms.append(row)
    for (i,j),parts in zip(itertools.combinations(range(5),2),pairs):
        (lo,lo_closed),(hi,hi_closed)=parts[0]
        if lo>0 and not lo_closed:
            row=[F(0)]*5;row[i]=F(1);row[j]=-lo;forms.append(row)
        if hi is not None and not hi_closed:
            row=[F(0)]*5;row[j]=hi;row[i]=F(-1);forms.append(row)
    return forms

def load_partition(path,archive_hash):
    d=json.load(open(path,encoding="utf-8"))
    if d.get("archive_sha256")!=archive_hash or d.get("pairwise_feasible_count")!=630:
        raise SystemExit("ABSTAIN: partition manifest/archive mismatch")
    try: c=json.loads(zlib.decompress(base64.b64decode(d["classes_zlib_base64"])))
    except Exception as e: raise SystemExit("ABSTAIN: malformed partition payload: "+str(e))
    expected={"uniform_stored_blockers","uniform_fresh_blockers","stable_at_one_positive_weight","family_blocked_at_every_positive_weight"}
    if set(c)!=expected: raise SystemExit("ABSTAIN: partition class keys")
    ids=set().union(*(set(v) for v in c.values()))
    if len(ids)!=630: raise SystemExit("ABSTAIN: partition union not 630")
    return c,ids

def build_states(k):
    arr=np.asarray(list(itertools.product(STATES,repeat=k)),dtype=np.int8).reshape(-1,k,2)
    sumr=arr[:,:,0].sum(axis=1)
    sums=arr[:,:,1].sum(axis=1)
    counts=Counter((int(r),int(s)) for r,s in zip(sumr,sums))
    return arr,sumr,sums,counts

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
                if type(idx)!=int or idx in archive: raise SystemExit(f"ABSTAIN: bad archive index at line {line_no}")
                archive[idx]=rec
    wm=json.load(open(a.witnesses,encoding="utf-8"))
    if wm.get("archive_sha256")!=ah or wm.get("record_count")!=EXPECTED_WITNESSES:
        raise SystemExit("ABSTAIN: witness manifest/archive mismatch")
    rays=wm.get("rays"); assignments=wm.get("assignments")
    if not isinstance(rays,list) or not isinstance(assignments,list) or len(assignments)!=EXPECTED_WITNESSES:
        raise SystemExit("ABSTAIN: malformed witness manifest")
    witnesses=[]
    for idx,k in assignments:
        if type(idx)!=int or type(k)!=int or not 0<=k<len(rays): raise SystemExit("ABSTAIN: bad witness assignment")
        witnesses.append((idx,[int(x) for x in rays[k]]))
    witness_ids={idx for idx,_ in witnesses}
    if len(witness_ids)!=EXPECTED_WITNESSES: raise SystemExit("ABSTAIN: duplicate witness IDs")
    classes,all_ids=load_partition(a.partition,ah)
    if set(classes["stable_at_one_positive_weight"])!=witness_ids:
        raise SystemExit("ABSTAIN: witness IDs differ from partition stable-weight class")

    h=np.asarray(H,dtype=np.int64)
    max_bound=0
    witness_counts={}
    all_counts={}
    for k in (2,3,4,5):
        arr,sumr,sums,count_by_total=build_states(k)
        total_all=0
        for idx in all_ids:
            ms=archive[idx]["ms"]
            for support in itertools.combinations(range(5),k):
                old=[ms[i] for i in support]
                key=(sum(x[0] for x in old),sum(x[1] for x in old))
                total_all+=count_by_total[key]-1
        if total_all!=EXPECTED_ALL[k]:
            raise SystemExit(f"ABSTAIN: support-{k} full-universe count mismatch: {total_all}")
        all_counts[k]=total_all

        checked=0
        for idx,w in witnesses:
            rec=archive.get(idx)
            if rec is None or rec.get("type")!="UNIV_3": raise SystemExit(f"FAIL {idx}: missing/non-UNIV_3")
            ms=np.asarray(rec["ms"],dtype=np.int64)
            if any(x<=0 for x in w): raise SystemExit(f"FAIL {idx}: nonpositive weight")
            if any(sum(row[j]*w[j] for j in range(5))<=0 for row in strict_forms(rec["ms"])):
                raise SystemExit(f"FAIL {idx}: witness outside strict positive domain")
            bound=7*sum(w)
            if bound>=I64_MAX: raise SystemExit(f"ABSTAIN {idx}: int64 overflow bound")
            max_bound=max(max_bound,bound)
            for support in itertools.combinations(range(5),k):
                old=ms[list(support)]
                keyr=int(old[:,0].sum()); keys=int(old[:,1].sum())
                mask=(sumr==keyr)&(sums==keys)
                new=arr[mask].astype(np.int64)
                new=new[np.any(new!=old[None,:,:],axis=(1,2))]
                g0=h[new[:,:,0]]-h[old[None,:,0]]
                g1=h[new[:,:,1]]-h[old[None,:,1]]
                ws=np.asarray([w[i] for i in support],dtype=np.int64)
                x=g0@ws; y=g1@ws
                bad=(x>=0)&(y>=0)&((x+y)>0)
                if np.any(bad):
                    j=int(np.flatnonzero(bad)[0])
                    raise SystemExit(f"FAIL {idx}: support-{k} Pareto improvement at candidate {j}")
                checked+=len(new)
        if checked!=EXPECTED_WITNESS[k]:
            raise SystemExit(f"ABSTAIN: support-{k} witness count mismatch: {checked}")
        witness_counts[k]=checked

    out={"status":"PASS","archive_sha256":ah,"stable_weight_witnesses":len(witnesses),
         "candidate_moves_checked_at_witnesses_by_support":{str(k):witness_counts[k] for k in (2,3,4,5)},
         "full_630_candidate_universe_by_support":{str(k):all_counts[k] for k in (2,3,4,5)},
         "total_witness_candidate_checks":sum(witness_counts.values()),
         "total_full_630_candidate_universe":sum(all_counts.values()),
         "pareto_improving_moves_found":0,
         "maximum_proven_int64_dot_bound":max_bound,
         "claim":"Each of the 378 stable-weight records has one strictly admissible weight with no Pareto-improving nontrivial redistribution on any support size 2, 3, 4, or 5.",
         "scope_limit":"The 252 other records are blocked at every admissible weight by triple moves. This finite archive classification does not establish exporter completeness or a global theorem."}
    json.dump(out,open(a.output,"w",encoding="utf-8"),indent=2)
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()
