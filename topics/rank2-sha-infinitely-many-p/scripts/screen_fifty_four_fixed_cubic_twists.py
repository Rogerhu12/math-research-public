#!/usr/bin/env python3
"""Screen 54 fixed rational cubic twists; run only in the certificate workflow.

The two seed families are -8*t² and t², where t=2^a*3^b*5^c and a,b,c=0,1,2.
We remove sixth powers, keep all labels, and verify disjointness. This is a
rank and L-value screen, independent of membership in a theta projection.
"""
import ast
import hashlib
import json
import pathlib
import subprocess
from fractions import Fraction
from certify_fixed_sixteen_cubic_packet import GP, central_interval, certify_two_points
from certify_a102_actual_conductor import enclose_text

def main():
    sources={}
    for base in (-8,1):
        for a in range(3):
            for b in range(3):
                for c in range(3):
                    original=base*(2**a*3**b*5**c)**2
                    d=original
                    scale=1
                    for prime in (2,3,5):
                        while d%(prime**6)==0:
                            d//=prime**6
                            scale*=prime
                    assert d*scale**6==original and d not in sources
                    sources[d]=(base,a,b,c,original,scale)
    assert len(sources)==54
    proc=subprocess.run(["gp","-f","-q","-s","256M"],input="ds="+str(list(sources))+";\n"+GP,
                        text=True,capture_output=True,check=True)
    if proc.stderr.strip() or "GP-COMPLETE" not in proc.stdout:
        raise RuntimeError(proc.stderr or "missing GP sentinel")
    rows={}
    coeffs={}
    for line in proc.stdout.splitlines():
        if line.startswith("ROW|"):
            _,d,N,sg,label,low,high,tors,coords=line.split("|")
            rows[int(d)]=(int(N),int(sg),label,int(low),int(high),int(tors),ast.literal_eval(coords))
        if line.startswith("AN|"):
            _,d,values=line.split("|")
            coeffs[int(d)]=ast.literal_eval(values)
    assert set(rows)==set(sources)
    for d,source in sources.items():
        N,sg,label,low,high,tors,points=rows[d]
        assert all(Fraction(y,dy)**2==Fraction(x,dx)**3+d for x,dx,y,dy in points)
        row=dict(d=d,source=source,N=N,sign=sg,label=label,descent=[low,high],tors=tors,
                 generators=points)
        if label!="outside-elldata":
            assert low<=len(points)<=high
            row["database_rank"]=len(points)
        if len(points)>=2:
            q,w=certify_two_points(d,points,tors)
            row["independence"]=[q,sorted([a,b,*value] for (a,b),value in w.items())]
        if sg==-1:
            row["central"]="zero by functional equation"
        else:
            interval=central_interval(N,coeffs[d])
            row["central_interval"]=enclose_text(interval)
            if low>0:
                assert interval[0]<=0<=interval[1]
                row["central"]="zero by positive rank and analytic rank-zero theorem"
            else:
                row["central"]="positive" if interval[0]>0 else "contains zero"
        print("CUBIC54 "+json.dumps(row,separators=(",",":")),flush=True)
    print("CERTIFIED 54 DISTINCT TWISTS",hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":
    main()
