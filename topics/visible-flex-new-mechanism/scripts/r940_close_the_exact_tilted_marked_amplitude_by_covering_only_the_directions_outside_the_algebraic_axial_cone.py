"""The four axial labels pay the comparison cone exactly. Cover its complement in six charts."""
import json,sys
from fractions import Fraction
from pathlib import Path
import directed as ar
import tilted

def sq(x):
    # Integer powering in a ball containing zero can dispatch to logarithmic powering.
    # Interval endpoints give the exact monotone range of the nonnegative square.
    lo=x.lower();hi=x.upper()
    assert x.is_finite()
    lower=lo*lo if lo>0 else hi*hi if hi<0 else ar.arb(0)
    return lower.union(max(lo*lo,hi*hi))

def cube(face,i,j,d):
    den=ar.arb(1<<d)
    a=(2*ar.arb(i)/den-1).union(2*ar.arb(i+1)/den-1)
    b=(2*ar.arb(j)/den-1).union(2*ar.arb(j+1)/den-1)
    norm=ar.root(1+sq(a)+sq(b))
    assert norm>0
    v=[a,b];v.insert(face//2,ar.arb(-1 if face%2 else 1))
    return [x/norm for x in v]

def bound(W,V,X,T):
    f=[y-tilted.ardot(v,V) for y,v in zip(T,X)]
    h=ar.root(sq(W[0]-V[0])+sq(W[1]-V[1]));z=W[2]-V[2]
    hi=[v.lower() for v in f];lo=[v.upper() for v in f]
    # The two original constant-support semicircles provide a disk lower support
    # at all three levels, uniformly in this full true roll-extent interval.
    span=ar.rat('.465').union(ar.rat('.471'))
    for B,S in ((ar.a,0),(ar.ell+span,-span),(ar.ell,-2*span-ar.side)):
        hi.append((z*S+h*B).lower());lo.append((z*S-h*B).upper())
    return (max(hi)-min(lo))/2

def cover(tilt,drift,out):
    a=ar.rat(tilt);h=ar.rat(drift);sa=a.sin();ca=a.cos()
    # Full initial pole (0,h,H) and final pole (h,0,H) around the stationary lower axis.
    W=[-sa,ar.arb(0),ca];initial_axis=[ar.arb(0),-sa,ca]
    def rx(v):return [v[0],ca*v[1]-sa*v[2],sa*v[1]+ca*v[2]]
    X=[];T=[]
    for r in (ar.q*ar.rat('.40'),ar.q*ar.rat('.75'),ar.q):
        for j in range(16):
            u=j*ar.pi/8;v=rx(ar.cap(r,u,0)[0]);v[1]+=h;v[2]+=ar.H;X.append(v)
            v=rx(ar.cap(r,u+ar.pi/2,0)[0])
            T.append(tilted.ardot(W,[v[1]+h,-v[0],v[2]+ar.H]))
    p=ar.q-ar.q**3/3;A=ar.q*ar.q;cstar=(4*A*A-p*p)/(4*A*A+p*p)
    work=[(k,0,0,0) for k in range(6)];exact=[];other=[];openlist=[]
    while work:
        face,i,j,d=work.pop();v=cube(face,i,j,d)
        if tilted.ardot(initial_axis,v)>=cstar:exact.append([face,i,j,d]);continue
        if bound(W,v,X,T)>2*A:other.append([face,i,j,d]);continue
        if d>=18:openlist.append([face,i,j,d]);continue
        work.extend((face,2*i+k,2*j+l,d+1) for k in (0,1) for l in (0,1))
    def volume(rows):return sum((Fraction(1,4**d) for _,i,j,d in rows),Fraction())
    assert volume(exact)+volume(other)+volume(openlist)==6
    data=dict(tilt=tilt,drift=drift,axial_cone=exact,vertical_support=other,remaining=openlist)
    (out/('tilt-'+tilt+'-drift-'+drift+'.json')).write_text(json.dumps(data,separators=(',',':')))
    print('EXACT_TILTED_RIGID_QUOTIENT',tilt,drift,len(exact),len(other),len(openlist),str(volume(openlist)),flush=True)
def main(out):
    out.mkdir(exist_ok=True,parents=True)
    for a,d in [('.08','0'),('-.08','0'),('.17','0'),('-.17','0'),('.08','.04'),('-.08','.04')]:
        cover(a,d,out)
if __name__=='__main__':main(Path(sys.argv[1]))
