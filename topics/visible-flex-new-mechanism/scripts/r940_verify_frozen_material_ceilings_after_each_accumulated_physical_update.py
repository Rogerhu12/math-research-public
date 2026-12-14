"""Merge certified compact replacements across the full affine material.
Keep direct checks that every unresolved original cell is covered and
that every changed cell occurs. A zero record marks an unresolved cell.
"""
import json,hashlib
from pathlib import Path
from collections import Counter

def load(path):
 raw=Path(path).read_bytes()
 rows=json.loads(raw)
 assert rows==sorted(rows)
 result={(j,k):level for j,k,level in rows}
 assert len(result)==len(rows)
 assert all(0<=j<240 and 0<=k<102 and 0<=e<=100 for (j,k),e in result.items())
 return result

def supports(paths):
 cells=set()
 for path in paths:
  for block in json.loads(Path(path).read_text()):
   for kind,nodes,col,axis,amp in block['terms']:
    lo=nodes[0] if kind=='bump' else 0
    hi=nodes[-1]
    for j in range(col[0],col[-1]):
     for k in range(lo,hi):cells.add((j,k))
 return cells

def summary(A):
 data=json.dumps(sorted((j,k,e) for (j,k),e in A.items()),separators=(',',':')).encode()
 totals=Counter(A.values())
 return dict(n=len(A),pending=totals[0],ceilings=totals,sha256=hashlib.sha256(data).hexdigest())

def first():
 base={}
 for j in range(4):
  V=load('bounds-%d.json'%j)
  assert len(V)==6120 and all(a//60==j for a,b in V)
  base.update(V)
 assert len(base)==24480
 changed=load('updated-cells.json')
 assert len(changed)==436 and set(changed)==supports(['compact-pulses.json'])
 assert all(changed.values())
 B={p for p,e in base.items() if not e}
 print('BEFORE',json.dumps(summary(base)),flush=True)
 print('COVERAGE',json.dumps(dict(covered=len(B&set(changed)),outside=sorted(B-set(changed))[:20])),flush=True)
 assert B<=set(changed)
 base.update(changed)
 assert all(0<e<=100 for e in base.values())
 print('COMPLETE',json.dumps(summary(base)),flush=True)
 return base

if __name__=='__main__':first()
