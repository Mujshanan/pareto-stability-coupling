#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from pathlib import Path
S=tuple((r,s) for r in range(6) for s in range(r,6))
Q=(0,0,1,3,6,10)
C=((0,0),(1,1),(1,4),(2,5),(5,5),(5,5))
BY= {}
def rec(k):
 global BY
 if k in BY:return BY[k]
 d={}
 for R in product(S,repeat=k):
  key=(sum(x[0] for x in R),sum(x[1] for x in R))
  d.setdefault(key,[]).append(R)
 BY[k]=d;return d
by4=rec(4)

# Explicit opposing triple moves, with indices in the six-machine configuration.
A_idx=(0,3,4)
A_before=tuple(C[i] for i in A_idx)
A_after=((1,1),(1,4),(5,5))
B_idx=(1,2,5)
B_before=tuple(C[i] for i in B_idx)
B_after=((0,0),(2,5),(5,5))
for before,after in ((A_before,A_after),(B_before,B_after)):
 assert sum(x[0] for x in before)==sum(x[0] for x in after)
 assert sum(x[1] for x in before)==sum(x[1] for x in after)
 assert all(x in S for x in before+after)
# First-coordinate gain on A is a-1; second-coordinate gain on B is 4-a.
A_slope=sum(int(n[0]>=1)-int(o[0]>=1) for o,n in zip(A_before,A_after))
A_const=sum(Q[n[0]]-Q[o[0]] for o,n in zip(A_before,A_after))
B_slope=sum(int(n[1]>=1)-int(o[1]>=1) for o,n in zip(B_before,B_after))
B_const=sum(Q[n[1]]-Q[o[1]] for o,n in zip(B_before,B_after))
assert (A_slope,A_const)==(1,-1)
assert (B_slope,B_const)==(-1,4)
print('opposing A',A_idx,A_before,'->',A_after,'weighted gain=(a-1)/6')
print('opposing B',B_idx,B_before,'->',B_after,'weighted gain=(4-a)/6')

def intersect_ge(interval, A,B, strict=False):
 # interval=(lo,lo_inc,hi,hi_inc); intersect A*a+B >=0 (strict if >0)
 lo,li,hi,ui=interval
 if A==0:
  ok=(B>0 if strict else B>=0)
  return interval if ok else None
 root=F(-B,A)
 # A>0 -> a >= root; A<0 -> a <= root
 if A>0:
  inc=not strict
  if root>lo: lo,li=root,inc
  elif root==lo: li=li and inc
 else:
  inc=not strict
  if root<hi: hi,ui=root,inc
  elif root==hi: ui=ui and inc
 if lo>hi or (lo==hi and not (li and ui)):return None
 return lo,li,hi,ui

def interval_block(coeff):
 A,B,Cc,D=coeff
 I=(F(1),False,F(4),False)
 I=intersect_ge(I,A,B,False)
 if I is None:return None
 I=intersect_ge(I,Cc,D,False)
 if I is None:return None
 I=intersect_ge(I,A+Cc,B+D,True)
 return I

def fmt(I):
 if I is None:return 'empty'
 lo,li,hi,ui=I
 return ('[' if li else '(')+str(lo)+','+str(hi)+(']' if ui else ')')

def merge(intervals):
 xs=sorted(intervals,key=lambda x:(x[0],not x[1],x[2]))
 out=[]
 for I in xs:
  if not out:out.append(list(I));continue
  cur=out[-1]
  # merge if overlap or touch with at least one including endpoint
  if I[0]<cur[2] or (I[0]==cur[2] and (I[1] or cur[3])):
   if I[2]>cur[2]:cur[2],cur[3]=I[2],I[3]
   elif I[2]==cur[2]:cur[3]=cur[3] or I[3]
  else:out.append(list(I))
 return [tuple(x) for x in out]

coeffs=set(); raw=0; ncoal=0
for I in combinations(range(6),4):
 old=tuple(C[i] for i in I)
 key=(sum(x[0] for x in old),sum(x[1] for x in old))
 for R in by4[key]:
  if R==old:continue
  raw+=1
  a0=b0=a1=b1=0
  for o,n in zip(old,R):
   a0+=int(n[0]>=1)-int(o[0]>=1); b0+=Q[n[0]]-Q[o[0]]
   a1+=int(n[1]>=1)-int(o[1]>=1); b1+=Q[n[1]]-Q[o[1]]
  # equal weights 1/6; denominator is irrelevant for signs.
  if any((a0,b0,a1,b1)):coeffs.add((a0,b0,a1,b1))
intervals=[];empty=0; nonempty=[]
for c in sorted(coeffs):
 I=interval_block(c)
 if I is None:empty+=1
 else:
  intervals.append(I); nonempty.append((c,I))
U=merge(intervals)
print('raw nonidentity feasible replacements',raw)
print('unique affine gain coefficient quadruples',len(coeffs))
print('nonempty blocking intervals',len(intervals),'empty',empty)
for c,I in nonempty: print('  coefficient',c,'interval',fmt(I))
print('union blockers in (1,4):')
for I in U:print(' ',fmt(I))
# Complement in (1,4)
comps=[];cur=F(1);cur_inc=False
for lo,li,hi,ui in U:
 if lo>cur or (lo==cur and cur_inc and not li):
  comps.append((cur,cur_inc,lo,not li))
 cur,cur_inc=hi,not ui
if cur<F(4):comps.append((cur,cur_inc,F(4),False))
print('weights: lambda=(1/6,...,1/6)')
print('stable complement in opposing interval:')
for I in comps:print(' ',fmt(I))
# print simple blocker intervals nearest boundary