"""Continuous whole movies whose intermediate polar second form has rank one.
Four positive values of the curvature coefficient. The common metric is designed
jointly. Only the definitions of the earlier solver are reused.
"""
from pathlib import Path
import os,hashlib
variant=int(os.environ["HIGHER_POWER"])
os.environ["HIGHER_POWER"]="1"
raw=(Path("../joint")/"source.py").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="796cb7cba7b2e1731357730159270f86d38c5cd3cecd5c82d1b144cfffbc3bb8"
exec(raw.decode().split("\ntest_derivative()\n")[0])
peak=[.03,.08,.20,.45][variant]
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(36)
cache={}
def mean_height(y):
    key=y.tobytes()
    if key not in cache:
        to=np.minimum(y+6.,16.)
        grid=(y[:,None]+to[:,None])/2+(to-y)[:,None]*gx/2
        G=m.sol.sol(grid.ravel())[2].reshape(grid.shape)
        Gt,Gyt=m.sol.sol(to)[2:4]
        cache[key]=-(.78/G**2 @gw)*(to-y)/2-.78/(2*Gt*Gyt)
    return cache[key]
def jet(f,p,h):
    z=np.zeros_like(f)
    return np.stack([f,p,z,h,z,z])
def mul(a,b):
    return np.stack([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
           a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
           a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
           a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])
def function(x,a,b,c):
    return np.stack([a,b*x[1],b*x[2],c*x[1]**2+b*x[3],
                c*x[1]*x[2]+b*x[4],c*x[2]**2+b*x[5]])
def wave(angle,k):
    c=np.cos(angle);s=np.sin(angle);z=0*c
    return np.stack([c,z,-k*s,z,z,-k*k*c])[:,None]
def create(y,q,t):
    y=np.asarray(y);q=np.asarray(q)
    phase=root-np.pi*t/2
    X,Y=m.jets(y,q,phase)
    F=X+Y
    if t==0. or t==1.:return F
    raw=m.raw(y)
    r,ry,ryy,z,zy,zyy=[a[:,None] for a in raw[0]]
    A,Ay,Ayy=[ampl*a[:,None] for a in raw[1][3:]]
    J=jet(A,Ay,Ayy)
    R=jet(r*r,2*r*ry,2*(ry*ry+r*ryy))
    u=np.clip((y-.65)/1.15,0.,1.)[:,None]
    window=u**3*(10-15*u+6*u*u)
    w1=30*u*u*(1-u)**2/1.15
    w2=60*u*(1-u)*(1-2*u)/1.15**2
    C=peak*np.sin(np.pi*t)*jet(window,w1,w2)
    d=-.5*mul(C,R)
    h=jet(mean_height(y)[:,None],zy,zyy)
    z2=mul(J,J)+2*mul(h,d)+mul(d,d)
    B=J.copy()
    take=y>.65
    if np.any(take):
        v=z2[:,take]
        a=np.sqrt(v[0]);assert np.min(a)>0
        B[:,take]=function(v,a,.5/a,-.25/a**3)
    F[...,2]+=d+mul(B-J,wave(2*(q+phase),2))
    # The cylinder of the same limiting second form supplies the horizontal
    # cubic term in the physical tangent plane.
    vec=np.array([np.sin(phase)/(1+eps),np.cos(phase)])
    scale=np.linalg.norm(vec);vec/=scale
    xx=mul(jet(r,ry,ryy),wave(q+phase-np.pi/2,1))/scale
    ang=mul(2*scale*scale*C,xx)
    s=ang[0];s2=s*s
    small=abs(s)<.015
    inv=np.where(small,1.,s)
    g=np.sin(s)/inv-1.
    gp=(s*np.cos(s)-np.sin(s))/inv**2
    gpp=((2-s2)*np.sin(s)-2*s*np.cos(s))/inv**3
    g[small]=(s2*(-1/6+s2*(1/120+s2*(-1/5040+s2/362880))))[small]
    gp[small]=(s*(-1/3+s2*(1/30+s2*(-1/840+s2/45360))))[small]
    gpp[small]=(-1/3+s2*(1/10+s2*(-1/168+s2/6480)))[small]
    delta=mul(xx,function(ang,g,gp,gpp))
    F[...,:2]+=delta[...,None]*vec
    return F
def verify_position_jets():
    y=np.array([0.,.31,.72,1.22,1.87,2.68,4.1])
    q=np.arange(29)*2*np.pi/29
    t=.375;h=2.e-6
    J=create(y,q,t)
    yy=(create(y+h,q,t)-create(y-h,q,t))/(2*h)
    qq=(create(y,q+h,t)-create(y,q-h,t))/(2*h)
    errs=[abs(yy[0]-J[1]).max(),abs(yy[1]-J[3]).max(),abs(yy[2]-J[4]).max(),
          abs(qq[0]-J[2]).max(),abs(qq[1]-J[4]).max(),abs(qq[2]-J[5]).max()]
    print("POSITION_DERIVATIVES",variant,*errs,flush=True)
    assert max(errs)<3.e-6
    X,Y=m.jets(y,q,root)
    for t,sgn in [(0.,1),(1.,-1)]:
        err=abs(create(y,q,t)-X-sgn*Y).max()
        print("ENDS",variant,t,err,flush=True);assert err<1.e-11
verify_position_jets()

fit=Coupled(rows(3),48)
fit.kscale=.06
v=np.zeros((M,P,nt))
def physical_step(dv):
    R=fit.R;dv=dv.reshape(v.shape);point=tangent=0.
    for k,t in enumerate(clock):
        R.set(t)
        Z=R.xyz((dv@W[k]).reshape(M,3,dof))-R.ref
        point=max(point,np.sqrt(dot(Z[0],Z[0])).max())
        a,b=Z[1:3]
        tr=(R.g3*dot(a,a)+R.g1*dot(b,b)-2*R.g2*dot(a,b))/R.det
        tangent=max(tangent,np.sqrt(np.maximum(tr,0)).max())
    return point,tangent
history=[]
lam=.002
for step in range(56):
    loss,grad,H=fit.evaluate(v,True)
    a=positive_band(H)
    diag=np.maximum(a[0],1.e-13);initial=a[0].copy()
    for trial in range(16):
        a[0]=initial+lam*diag
        try:dv=solveh_banded(a,-grad,lower=True,check_finite=False)
        except np.linalg.LinAlgError:lam*=5;continue
        rawmax=abs(dv).max()
        pos,der=physical_step(dv)
        fraction=max(1.,pos/.15,der/.25)
        dv/=fraction
        vn=v+dv.reshape(v.shape)
        new=fit.evaluate(vn)
        rate=(loss-new)/max(1.e-30,-2*grad@dv-dv@(H@dv))
        if rate>1.e-4:
            row=[step,trial,loss,new,lam,rawmax,pos,der,fraction]
            history.append(row)
            print("STEP",variant,*row,flush=True)
            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",variant,step,loss,lam,flush=True);break
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(49)*np.pi/48))/2
grid=actual(v,testy,160,times)
for row in grid:print("FILM",variant,*row,flush=True)
file="rank-one-polar-film.npz"
np.savez_compressed(file,case=variant,peak=peak,knots=knots,tknots=tkn,controls=v,history=history,readings=grid,y=testy,times=times)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
