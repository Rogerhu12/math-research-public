"""Enclose both coordinates and normal centers on the complete fixed phase of the registered hard ribbon."""
from pathlib import Path
import sys,numpy as np
import star
from star import g,s,rat,R,v
from math import isqrt
out=Path("max-star");out.mkdir(exist_ok=True)
def enclose(p):
    lo,hi=star.bank.integer_box(p)
    d=(lo+hi)//2;e=np.maximum(hi-d,d-lo)
    return [*map(int,d),isqrt(int(e@e))+1]
def run(micro):
    delta=85000; hard=[]; knots=[]
    for chart in ("wide","narrow","plane","rounding","first","arc"):
        box={"wide":(-1350000,755000,-50000,50000),"narrow":(730000,806000,-3000,3000),"arc":(0,1000000,0,0)}.get(chart,(0,1000000,-3000,3000))
        todo=[box];nb=0
        while todo:
            b=todo.pop()
            if chart in ("wide","narrow"):
                p,n=star.actual((micro,micro,*b))
            else:p,n=s.material(chart,g.interval(*b[:2]),g.interval(*b[2:]))
            try: row=enclose(v(p,n,R))
            except (TypeError,ValueError,OverflowError): row=None
            if row is not None and row[3]<=delta:
                hard.append(row);nb+=1;continue
            scales=[1,1] if chart in ("wide","narrow") else [{"arc":3,"plane":.05,"rounding":1.9,"first":.02}[chart],2.7]
            j=2*max((j for j in range(2) if b[2*j+1]>b[2*j]+1),key=lambda j:scales[j]*(b[2*j+1]-b[2*j]))
            todo.extend(tuple(c) for c in star.t.box_halves(list(b),j))
        knots.append([chart,nb])
    arr=np.array(hard,dtype=np.int64)
    np.savetxt(out/"hard-outer.txt",arr,fmt="%d",header=str(len(arr)),comments="")
    print("complete physical outer balls",knots,int(arr[:,3].max()),flush=True)
if __name__=="__main__":run(int(sys.argv[1]))
