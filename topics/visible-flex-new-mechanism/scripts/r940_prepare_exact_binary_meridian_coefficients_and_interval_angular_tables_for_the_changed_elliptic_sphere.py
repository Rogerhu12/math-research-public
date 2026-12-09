"""Generate exact scalar Bernstein coefficients and outward Fourier moment bounds for the physical sphere."""
import json,math,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Developed
from r940_deform_two_complete_meridians_and_the_whole_nonplanar_annulus_between_an_elliptic_waist_and_a_round_pole import controls

def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
    def __init__(self,a,b=None):self.a=np.asarray(a);self.b=np.asarray(a if b is None else b)
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        return I(down(x.a+y.a),up(x.b+y.b))
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-y
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        a,b,c,d=x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b
        return I(down(np.minimum.reduce([a,b,c,d])),up(np.maximum.reduce([a,b,c,d])))
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,I):y=I(y)
        if np.any(y.a<=0):raise ValueError('denominator')
        return x*I(down(1./y.b),up(1./y.a))
    def upperabs(x):return np.maximum(abs(x.a),abs(x.b))

def radjet(g):
    sh=np.zeros((3,3,3));end=np.zeros_like(sh);width=F(2,25)
    weights=np.full(len(g.k) if hasattr(g,'k') else len(g.wave),2.);weights[[0,-1]]=1.
    wave=np.arange(len(weights),dtype=float)
    def envelope(a,m):
        # At most 513 nonnegative terms and four positive arithmetic operations per term.
        coef=a.upperabs().sum(axis=-1)
        return np.sum(coef*(weights*wave**m)[:,None],axis=0)*(1+4e-12)+1.e-26
    def hull(nums):
        return I(np.min([t.a for t in nums],axis=0),np.max([t.b for t in nums],axis=0))
    def evalbern(row,t):
        for _ in range(len(row)-1):row=[(1.-t)*x+t*y for x,y in zip(row[:-1],row[1:])]
        return row[0]
    for j,(ll,hh) in enumerate(zip(g.l[:-1],g.l[1:])):
        if F(float(ll))>=width:break
        h=I(float(hh))-I(float(ll))
        f=[I(np.stack([v.real,v.imag],axis=-1)) for v in (g.F[j,0],g.F[j,1],g.F[j,2],g.F[j+1,0],g.F[j+1,1],g.F[j+1,2])]
        v,d,k,V,D,K=f
        c=[v,v+h*d/5,v+2*h*d/5+h*h*k/20,V-2*h*D/5+h*h*K/20,V-h*D/5,V]
        for n in range(3):
            b=hull(c)
            for m in range(3):sh[n,m]=np.maximum(sh[n,m],envelope(b,m))
            if F(float(hh))>=width:
                t=(I(down(float(width)),up(float(width)))-I(float(ll)))/h
                v=evalbern(c,t)
                for m in range(3):end[n,m]=envelope(v,m)
            c=[(len(c)-1)*(v-u)/h for u,v in zip(c[:-1],c[1:])]
    return sh,end

def deboor(k,cp,x,i):
    p=3;d=list(cp[i-3:i+1])
    for r in range(1,4):
        for j in range(3,r-1,-1):
            h=(x-k[i-3+j])/(k[i+1+j-r]-k[i-3+j])
            d[j]=(1-h)*d[j-1]+h*d[j]
    return d[3]

def bounds(v):
    v=float(v);return f'{math.nextafter(v,-math.inf):.17g} {math.nextafter(v,math.inf):.17g}'

def main():
    z=np.load(sys.argv[1]);src=np.load(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    p=list(map(lambda v:F(float(v)),src['base_coefficients']))
    H,v,t=p[20:23];rp=F(3,10);y=F(14,25)
    ctrl=[[F(469,100)]*3+p[:5]+[rp+2*t,rp+t,rp],
          [F(164,100)]*3+p[5:10]+[rp+2*t,rp+t,rp],
          [y,y+v,y+2*v]+p[10:15]+[H]*3,[y,y+v,y+2*v]+p[15:20]+[H]*3]
    count,modes=int(src['radial_count']),int(src['modes'])
    k=[F(float(i)) for i in np.r_[[0.]*4,np.arange(1,count+4)/(count+4),[1.]*4]]
    co=src['physical_coefficients'].reshape(-1,3,modes)
    sh,end=radjet(Developed(z['meridian_arclength'],z['angle'],z['position_radial_jet']))
    angRlo=3.36 # 4a+2pi*c divided by 2pi is already greater than 3.36.
    assert 4*3.65/(2*math.pi)+1.04>angRlo
    nrm=lambda a:math.nextafter(np.linalg.norm(a)*(1+2.e-12)+1.e-25,math.inf)
    xy=np.hypot(nrm(sh[0,1])/angRlo,nrm(sh[1,0]))
    beta=np.sqrt((nrm(sh[0,2])/angRlo**2)**2+2*(nrm(sh[1,1])/angRlo)**2+nrm(sh[2,0])**2)
    g=.6**2/3.65+1.04
    foc=(1/g+beta)/(1-xy)**2
    dm=2*(np.hypot(4.69,.48)+nrm(sh[0,0]))
    # For A diagonal and c>r, each horizontal component of N*(Gamma-rN) is nonnegative.
    A=src['A'];r=.95;nn=xy/(1-xy)*2
    sup=min(A)*(.60+1.04-r)-np.max(A)*(nn*(5.+2*r)+nrm(sh[0,0]))
    hard=dict(first_operator_error=float(xy),second_operator_error=float(beta),max_rk=float(r*foc+1e-10),
              center_D=float(dm+1e-10),flow_support=float(sup-1e-10),angular_R_lower=angRlo,
              full_interval_bounds=sh.tolist(),endpoint_bounds=end.tolist())
    print('WHOLE_FINITE_SHOULDER_CERTIFICATE',json.dumps(hard),flush=True)
    (out/'hard.json').write_text(json.dumps(hard,indent=2))
    with (out/'field.txt').open('w') as f:
        f.write(' '.join(bounds(q) for row in ctrl for q in row)+'\n')
        f.write(' '.join(bounds(q) for q in p[23:29])+'\n')
        f.write(' '.join(bounds(q) for q in A)+'\n')
        f.write(' '.join(f'{q:.17g}' for q in end.ravel())+'\n')
        f.write(str(len(k)-7)+'\n')
        for i in range(3,len(k)-4):
            a,b=k[i:i+2];v=[a,(2*a+b)/3,(a+2*b)/3,b]
            f.write(f'{float(a):.17g} {float(b):.17g}\n')
            for axis in range(3):
                for m in range(modes):
                    cp=[F(0)]*3+[F(float(t)) for t in co[:,axis,m]]+[F(0)]*3
                    c0,c1,c2,c3=[deboor(k,cp,x,i) for x in v]
                    a1=(27*c1-8*c0-c3)/6;b1=(27*c2-c0-8*c3)/6
                    f.write(' '.join(bounds(q) for q in (c0,(2*a1-b1)/3,(2*b1-a1)/3,c3))+'\n')
if __name__=='__main__':main()
