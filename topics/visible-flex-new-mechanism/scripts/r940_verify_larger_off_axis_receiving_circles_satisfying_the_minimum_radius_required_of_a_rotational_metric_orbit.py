"""Curvature-compatible orbital radii on the new actual off-axis throat plane."""
from pathlib import Path
import sys
from fractions import Fraction
import original as b
CASES=[('.60','.65'),('.63','.55'),('.59','.45'),('.55','.32'),('.60','0'),('.62','.72')]
def main(index,folder):
    a,t=CASES[index];b.rad=b.rat(a);b.beta=b.rat(t);b.cosb=b.beta.cos();b.sinb=b.beta.sin()
    admissible=b.rad**2-b.r**2*(1+b.sinb**2)
    assert admissible>0
    assert (b.rad-b.width*abs(b.sinb))**2-b.r**2*(1+b.sinb**2)>0
    # The earlier three-variable phase proof depends only on e and c-width, retained exactly.
    print('ROTATIONAL_RADIUS_TEST',index,a,t,str(admissible),flush=True)
    for n,dim,fun in [('upper',[13,15],b.upper_test),('lower',[14],b.lid_test)]:
        todo=[[(0,0)]*len(dim)];keep=[];miss=[];vis=0;lo=None
        while todo:
            box=todo.pop();vis+=1;v=fun(box)
            if all(x>0 for x in v):
                keep.append(box);ll=min(float(x.lower())-1e-11 for x in v)
                lo=ll if lo is None else min(lo,ll)
                continue
            ix=max(range(len(dim)),key=lambda i:dim[i]-box[i][1]);j,h=box[ix]
            if any(x<0 for x in v) or h>=dim[ix] or vis>25000:
                miss.append(box);continue
            for s in (0,1):
                k=box.copy();k[ix]=(2*j+s,h+1);todo.append(k)
        area=lambda q:sum((Fraction(1,2**sum(z[1] for z in bb)) for bb in q),Fraction())
        assert area(keep)+area(miss)==1
        folder.mkdir(parents=True,exist_ok=True)
        (folder/(n+'.json')).write_text(b.json.dumps(dict(radius=a,beta=t,lower=lo,passed=keep,remaining=miss),separators=(',',':')))
        print('TRUE_ORBITAL_CONE',index,n,len(keep),len(miss),str(area(keep)),lo,flush=True)
if __name__=='__main__':main(int(sys.argv[1]),Path(sys.argv[2]))
