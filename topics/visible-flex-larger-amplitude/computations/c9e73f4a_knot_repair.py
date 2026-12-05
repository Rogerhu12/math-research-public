"""A deterministic C2 correction in the exact existing controls of the 414c shoulder."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from c9e73f4a_mobile_embedding import Spline

PARENT='414c60ed47dd3900cf06860ba9149384f3603ab098726ae854e07ab6109f6a49'
KNOT=Q(3466134040483511,36028797018963968)

def solve3(mat,rhs):
    a=[list(row)+[r] for row,r in zip(mat,rhs)]
    for j in range(3):
        k=next(k for k in range(j,3) if a[k][j]);a[j],a[k]=a[k],a[j]
        pivot=a[j][j];a[j]=[v/pivot for v in a[j]]
        for k in range(3):
            if j!=k:
                c=a[k][j];a[k]=[v-c*w for v,w in zip(a[k],a[j])]
    return [row[-1] for row in a]

def produce(source,dest):
    data=source.read_bytes()
    if hashlib.sha256(data).hexdigest()!=PARENT:raise ValueError('different full fixed-reference state')
    d=json.loads(data);knots=list(map(Q,d['shape_knots']));ordinary=d['shape_modes']+1;n=len(knots)-4
    if ordinary!=14 or knots.count(KNOT)!=1:raise ValueError('incompatible original shoulder')
    indices=[30,31,32];v=np.full((n,3),Q(0),dtype=object)
    for i,j in enumerate(indices):v[j+3,i]=Q(1)
    spl=Spline(knots,v);right=next(x for x in knots if x>KNOT);h=right-KNOT
    f0,f1,d0,d1=(spl.val(x,i) for x,i in ((KNOT,0),(right,0),(KNOT,1),(right,1)))
    mat=[f0,d0,(6*(f1-f0)-(4*d0+2*d1)*h)/h**2]
    weights=solve3(mat,[Q(0),Q(0),Q(1)])
    if any(sum(x*y for x,y in zip(row,weights))!=val for row,val in zip(mat,[0,0,1])):raise ArithmeticError('wrong physical jet')
    # tan(u_c)=1/8. The even mirrored Fejer kernel and its central normalization
    # are rational Chebyshev values, requiring no platform trigonometric calls.
    xx=Q(63,65);cheb=[Q(1),xx]
    for k in range(2,ordinary):cheb.append(2*xx*cheb[-1]-cheb[-2])
    angular=[(1 if k==0 else 2)*(1-Q(k,ordinary))*cheb[k] for k in range(ordinary)]
    value=sum(a*y for a,y in zip(angular,cheb));angular=[a/value for a in angular]
    native=np.array(d['shape_knots']);scale=np.minimum(1.,((native[4:]-native[:-4])/.035)**2)[3:-3]
    size=Q(9,200);old=d['shape'];maximum=Q(0)
    for i,v in zip(indices,weights):
        for j,a in enumerate(angular):
            slot=i*ordinary+j;z=Q(old[slot]);new=float(z+size*v*a/Q(scale[i]))
            maximum=max(maximum,abs(Q(new)-z));old[slot]=new
    out=(json.dumps(d,separators=(',',':'))+'\n').encode();dest.write_bytes(out)
    return dict(parent=PARENT,sha256=hashlib.sha256(out).hexdigest(),bytes=len(out),radial_indices=indices,
        radial_shape=[str(w) for w in weights],knot=str(KNOT),amplitude=str(size),max_binary_change=str(maximum))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('output',type=Path)
    a=ap.parse_args();print(json.dumps(produce(a.source,a.output)))
