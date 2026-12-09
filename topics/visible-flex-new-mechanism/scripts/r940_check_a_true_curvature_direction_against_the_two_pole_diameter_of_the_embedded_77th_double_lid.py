"""Use a single certified normal curvature and the actual vertical diameter to test the requested tube."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from flint import arb,ctx
from r940_tighten_the_returned_reflected_lid_secants_by_local_cubic_jets_and_oblique_exact_separations import LocalJets,ExactHeight,BasisEnclosure,fact

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def coeffs(f,t):
    V,D=f.pc(t)
    if t<0 or t>1:return V,D,np.full((7,3),arb(0),dtype=object)
    x=fact(max(0.,min(1.,float(t.mid()))));S=f.point_c(x,2);rad=(t-x).abs_upper()
    for n in range(7):
        for k in range(3):S[n,k]+=arb(0,(f.third[n,k]*rad).abs_upper())
    return V,D,S

def second(f,i,N,j,M):
    r=arb(i)/N;a,d,tx,ty=f.B.pose;H=f.H
    # Use only open affine ramps and the open plateau away from the central ODE patch.
    a1=H.left+H.eps;b1=H.peak-H.eps
    if r>a1 and r<b1:nu=H.k*(r-H.left-H.eps/2);dn=H.k
    elif H.left+H.right-r>a1 and H.left+H.right-r<b1:
        nu=H.k*(H.right-r-H.eps/2);dn=-H.k
    elif (r>H.peak and r<H.core_left.lower()-H.delta) or (r>H.core_right.upper()+H.delta and r<H.left+H.right-H.peak):
        nu=H.p;dn=arb(0)
    else:return None
    au=(1-nu**2).sqrt();hr=-nu/au;hrr=-dn/au**3;h=f.H.h(r);phi=a*d*h
    q=(1-r+h)/f.den;qr=(hr-1)/f.den;qrr=hrr/f.den
    t=(q-f.left)/(f.right-f.left);tr=qr/(f.right-f.left);trr=qrr/(f.right-f.left)
    C,D,S=coeffs(f,t);s0=(q-fact('.003'))/fact('.994')
    if s0<0 or s0>1:fr=arb(0);frr=arb(0)
    elif s0>0 and s0<1:
        ds=30*s0**2*(1-s0)**2;dds=60*s0*(1-s0)*(1-2*s0)
        fr=ds*qr/fact('.994');frr=dds*(qr/fact('.994'))**2+ds*qrr/fact('.994')
    else:return None
    theta=2*arb.pi()*j/M;ct=theta.cos();st=theta.sin()
    c,s=phi.cos(),phi.sin()
    tang=np.array([c,-s,arb(0)],object);up=np.array([s,c,arb(0)],object);ez=np.array([arb(0),arb(0),arb(1)],object)
    shift=np.array([tx,ty,arb(0)],object);k=d*(1-a*r*ct)
    Xr=tang*ct+ez*st+up*(k*hr)+shift*fr;Xt=tang*(-st)+ez*ct
    Xrr=up*(k*hrr-2*a*d*ct*hr)+tang*(a*d*k*hr**2)+shift*frr
    Xrt=(tang*(-st)+ez*ct)/r+up*(a*d*st*hr)
    Xtt=(tang*(-ct)-ez*st)/r
    for n in range(7):
        arg=n*theta;cn=arg.cos();sn=arg.sin()
        for axis in range(3):
            y,yt=(sn,n*cn) if axis==2 else (cn,-n*sn)
            D1=D[n,axis]*tr
            Xr[axis]+=D1*y;Xt[axis]+=C[n,axis]*yt/r
            Xrr[axis]+=(S[n,axis]*tr*tr+D[n,axis]*trr)*y
            Xrt[axis]+=D1*yt/r;Xtt[axis]-=n*n*C[n,axis]*y/r**2
    normals=cross(Xr,Xt);length=dot(normals,normals).sqrt()
    g=[dot(Xr,Xr),dot(Xr,Xt),dot(Xt,Xt)]
    ii=[dot(normals,col)/length for col in (Xrr,Xrt,Xtt)]
    return g,ii

def main():
    cfgp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('wrong rigid ports/coefficients')
    ctx.prec=112;f=LocalJets(ExactHeight(65536),BasisEnclosure(wp));f.rcenter=f.tcenter=True
    # A point and its own reflection give a genuine diameter lower bound; take the best such pair.
    Y=arb(0);height_at=None
    for i in range(0,65):
        for j in range(24):
            X,_,_,_=f.boxes(i,64,j,24)
            if X[1].lower()>Y.upper():Y=X[1].lower();height_at=(i,j)
    R=(2*Y+fact('.81'))/10;best=arb(0);address=None
    N,M=256,32
    for i in range(6,255):
        for j in range(M//2+1):
            z=second(f,i,N,j,M)
            if z is None:continue
            g,II=z
            def matrix(h):
                a,b,c=[float(v.mid()) for v in h]
                return np.array([[a,b],[b,c]])
            _,V=eigh(matrix(II),matrix(g))
            for c in V.T:
                u,v=map(int,np.rint(c/max(abs(c))*256))
                den=g[0]*u*u+2*g[1]*u*v+g[2]*v*v
                val=abs(II[0]*u*u+2*II[1]*u*v+II[2]*v*v)/den
                if val.lower()>best.upper():best=val.lower();address=[i,j,u,v]
    print('TRUE_DIAMETER_FOCAL_NECESSITY',height_at,R.lower(),address,best.lower(),(R*best).lower(),flush=True)
    (out/'true-focal-direction-on-the-reflected-seventy-seventh-lid.json').write_text(json.dumps({'radius_low':str(R.lower()),'curvature_low':str(best),'address':address,'N':N,'M':M}))
if __name__=='__main__':
    main()
