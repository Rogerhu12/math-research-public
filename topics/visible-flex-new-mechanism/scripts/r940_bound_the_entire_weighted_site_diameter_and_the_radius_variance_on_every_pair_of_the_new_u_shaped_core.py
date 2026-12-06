"""Integer proofs of two inequalities on every pair of exact stored dyadic weighted sites."""
from pathlib import Path
import json,sys
import numpy as np

def lowden(x):
    a,b=float(x).as_integer_ratio()
    return a,b.bit_length()-1
class Node:
    def __init__(self,ids,arr):
        q=arr[ids];self.lo=tuple(map(int,q.min(axis=0)));self.hi=tuple(map(int,q.max(axis=0)))
        self.n=len(ids);self.ids=ids if self.n<=15 else None
        if self.ids is None:
            dim=max(range(3),key=lambda i:self.hi[i]-self.lo[i])
            midway=self.n//2;order=np.argsort(q[:,dim],kind='stable')
            self.left=Node(ids[order[:midway]],arr);self.right=Node(ids[order[midway:]],arr)
def run(path,out,variance_den=100000000,diam_milli=9726):
    variance_den=int(variance_den);diam_milli=int(diam_milli)
    p=np.load(path);A=p['true_centers'];w=p['weights']
    x=np.column_stack((A,w));assert np.isfinite(x).all() and w.min()>=1.
    values=[lowden(v) for v in x.ravel()];k=max(n for _,n in values);unit=1<<k
    data=np.array([a<<(k-n) for a,n in values],dtype=object).reshape(-1,4)
    root=Node(np.arange(len(A)),data);stats=[0,0,0,0];bad=[]
    # eps for |dw|^2 <= |da|^2/2+1e-8. Budget for the convex hull of input balls is 9.726.
    def check(a,b,needD,needW):
        stats[0]+=1
        if needD:
            e=diam_milli*unit-1000*(a.hi[3]+b.hi[3])
            d2=sum(max(a.hi[j]-b.lo[j],b.hi[j]-a.lo[j])**2 for j in range(3))
            if e>=0 and 10**6*d2<=e*e:needD=False;stats[1]+=1
        if needW:
            h=max(a.hi[3]-b.lo[3],b.hi[3]-a.lo[3])
            d2=sum(max(0,a.lo[j]-b.hi[j],b.lo[j]-a.hi[j])**2 for j in range(3))
            if variance_den*(2*h*h-d2)<=2*unit**2:needW=False;stats[2]+=1
        if not (needD or needW):return
        if a.ids is not None and b.ids is not None:
            for i in a.ids:
                pi=data[i]
                for j in b.ids:
                    if a is b and j<i:continue
                    pj=data[j];stats[3]+=1
                    d2=sum((pi[n]-pj[n])**2 for n in range(3))
                    e=diam_milli*unit-1000*(pi[3]+pj[3]);h=pi[3]-pj[3]
                    if (needD and (e<0 or 10**6*d2>e*e)) or (needW and variance_den*(2*h*h-d2)>2*unit**2):
                        if len(bad)<16:bad.append([int(i),int(j),needD,needW])
            return
        if a is b:
            check(a.left,a.left,needD,needW);check(a.left,a.right,needD,needW);check(a.right,a.right,needD,needW)
        elif b.ids is not None or (a.ids is None and a.n>=b.n):
            check(a.left,b,needD,needW);check(a.right,b,needD,needW)
        else:
            check(a,b.left,needD,needW);check(a,b.right,needD,needW)
    check(root,root,True,True)
    rec=dict(sites=len(w),scale_exponent=k,complete_pair_count=int(len(w)*(len(w)+1)//2),
             box_nodes=stats[0],capped_diameter_boxes=stats[1],capped_weight_boxes=stats[2],
             exact_leaf_pairs=stats[3],failures=bad,variance_tolerance_denominator=variance_den,ball_diameter_milli=diam_milli,
             diameter_if_empty=diam_milli/1000.+1./variance_den)
    Path(out).write_text(json.dumps(rec,separators=(',',':')));print('WHOLE_INPUT_BALLS',rec,flush=True)
    # Var(w) <= Var(a)/2 + .5e-8; w>=1 gives sqrt(Ew^2-Var(a)/2)<= Ew+.25e-8.
if __name__=='__main__':run(*sys.argv[1:])
