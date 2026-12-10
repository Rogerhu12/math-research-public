"""Reproduce the R1606 signed comparisons from their retained rational inputs.

Set SCIENCE_INPUT to 0, .16 or .28. The three original frozen polynomial
words are supplied beside this launcher; no earlier fit is recomputed.
"""
import json
import os
from pathlib import Path
import certified_normal as verify


def basis(key):
    F=verify.F
    words=json.loads(Path(__file__).with_name("normal-words.json").read_text())
    chebs=[[F(1)],[F(-1),0,F(2)]]
    for _ in range(2,7):
        chebs.append(verify.add(verify.scale(verify.mul(chebs[-1],chebs[1]),2),
                                verify.scale(chebs[-2],-1)))
    groups={}
    for j,i,text in words[key]:
        p=[F(0)]*j+verify.scale(verify.mul([1,0,-1],chebs[i]),F(text))
        groups[j]=verify.add(groups.get(j,[]),p)
    return [(j,verify.derivative_entries(p,j)) for j,p in sorted(groups.items())]


if __name__=="__main__":
    os.environ.setdefault("SCIENCE_INPUT","0")
    verify.basis=basis
    verify.main()
