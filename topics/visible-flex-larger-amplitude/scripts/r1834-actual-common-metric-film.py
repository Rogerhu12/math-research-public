"""Joint continuous movie with the actual common metric in its objective.
Both coarse physical-step states are continued. The Cholesky normalization
is differentiated fully, including all cross-time derivatives of the mean.
"""
from pathlib import Path
import os,hashlib
raw=(Path("../joint")/"source.py").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="796cb7cba7b2e1731357730159270f86d38c5cd3cecd5c82d1b144cfffbc3bb8"
src=raw.decode().split("\ntest_derivative()\n")[0]
src=src.replace("self.kscale=.035 if letter<2 else .070","self.kscale=.10")
old="""            H0=J0.transpose(0,2,1)@J0
            Kbar+=(J0[...,None]*W[ti]).reshape(Kbar.shape)/len(clock)
            for at in range(nt):
                for bt in range(nt):Hloc[:,:,at,:,bt]+=H0*(W[ti,at]*W[ti,bt])
"""
assert src.count(old)==1
src=src.replace(old,"            Kbar+=(J0[...,None]*W[ti]).reshape(Kbar.shape)/len(clock)\n")
start=src.index("        fields=np.array(fields)\n")
stop=src.index("\ndef actual",start)
src=src[:start]+"        nx=len(E)\n        actuals=np.array(fields).reshape(len(clock),nx,self.nq,3)\n        actuals+=np.stack([np.ones_like(E),F/np.sqrt(E*G),np.ones_like(G)],-1)\n        avg=actuals.mean(0)\n        a,b0,c=avg.transpose(2,0,1)\n        b=b0/a\n        d=c-b0*b0/a\n        if not (np.all(a>0) and np.all(d>0)):\n            if jac:raise ValueError(\"nonpositive actual mean metric\")\n            return np.inf\n        s=np.sqrt(a*d)\n        X,Y,Z=actuals.transpose(3,0,1,2)\n        r1=X/a-1.\n        r2=(Y-b*X)/s\n        r3=(Z-2*b*Y+b*b*X)/d-1.\n        residual=np.stack([r1,np.sqrt(2.)*r2,r3],-1)\n        res=np.concatenate([residual.ravel(),*penalties])\n        if not jac:return res@res\n        A=np.zeros((nx,self.nq,3,3))\n        A[:,:,0,0]=1./a\n        A[:,:,1,0]=-np.sqrt(2.)*b/s\n        A[:,:,1,1]=np.sqrt(2.)/s\n        A[:,:,2,0]=b*b/d\n        A[:,:,2,1]=-2*b/d\n        A[:,:,2,2]=1./d\n        da=np.zeros((nx,self.nq,3));da[:,:,0]=1.\n        db=np.stack([-b/a,1./a,np.zeros_like(a)],-1)\n        dd=np.stack([b*b,-2*b,np.ones_like(a)],-1)\n        B=np.zeros((len(clock),nx,self.nq,3,3))\n        B[:,:,:,0,:]=-X[...,None]/a[None,...,None]**2*da\n        B[:,:,:,1,:]=np.sqrt(2.)*(-X[...,None]*db/s[None,...,None]\n            -.5*r2[...,None]*(da/a[...,None]+dd/d[...,None]))\n        B[:,:,:,2,:]=(-2*Y+2*b*X)[...,None]*db/d[None,...,None] \\\n            -(r3+1)[...,None]*dd/d[None,...,None]\n        z=2*P*nt\n        K=Kbar.reshape(nx,self.nq,3,z)\n        KC=np.zeros_like(K)\n        HB=np.zeros((nx,self.nq,3,3))\n        grad=np.zeros((nx,2*P,nt))\n        gb=np.zeros((nx,self.nq,3))\n        for ti in range(len(clock)):\n            J=Jlocal[ti].reshape(nx,self.nq,3,2*P)\n            AJ=np.einsum(\"yqij,yqjk->yqik\",A,J,optimize=True)\n            JJ=AJ.reshape(nx,3*self.nq,2*P)\n            H0=JJ.transpose(0,2,1)@JJ\n            for at in range(nt):\n                for bt in range(nt):Hloc[:,:,at,:,bt]+=H0*(W[ti,at]*W[ti,bt])\n            C=np.einsum(\"yqji,yqjk->yqik\",B[ti],AJ,optimize=True)\n            KC+=(C[...,None]*W[ti]).reshape(KC.shape)\n            HB+=np.einsum(\"yqji,yqjk->yqik\",B[ti],B[ti],optimize=True)\n            g0=np.einsum(\"yqij,yqi->yj\",AJ,residual[ti],optimize=True)\n            grad+=g0[...,None]*W[ti]\n            gb+=np.einsum(\"yqji,yqj->yqi\",B[ti],residual[ti],optimize=True)\n        Hloc=Hloc.reshape(nx,z,z)\n        KC=KC.reshape(nx,3*self.nq,z)\n        cross=Kbar.transpose(0,2,1)@KC\n        Hloc+=cross+cross.transpose(0,2,1)\n        BK=np.einsum(\"yqij,yqjk->yqik\",HB,K,optimize=True).reshape(nx,3*self.nq,z)\n        Hloc+=Kbar.transpose(0,2,1)@BK\n        grad=grad.reshape(nx,z)+(Kbar.transpose(0,2,1)@gb.reshape(nx,-1,1))[...,0]\n        L2=kron(R.maps(np.arange(nx),2),eye(nt),format=\"csr\")\n        HM=bsr_matrix((Hloc,np.arange(nx),np.arange(nx+1)),shape=(nx*z,nx*z))\n        hs+=L2.T@HM@L2\n        rhs+=L2.T@grad.ravel()\n        return res@res,rhs,hs.tocsc()\n"+src[stop:]
exec(compile(src,"actual-metric-coupled-definitions.py","exec"))
p=Path("../physical/physical-step-film.npz")
assert hashlib.sha256(p.read_bytes()).hexdigest()==[
"304c9e66d646e47dd3963d1387a59a21250c153f2c926625b1b071fedb1d50c4",
"b01243726bb87576c57d4b946f7123a04364e3a18bdbc128be475f92e3a675de"][letter]
seed=np.load(p)
assert np.max(abs(seed["knots"]-knots))<1.e-13
assert np.max(abs(seed["tknots"]-tkn))<1.e-13
v=seed["controls"].copy()
test_derivative()
check=Coupled(np.array([0.,.11,.28,.63,1.17,1.8,2.3,3.5,5.2]),32)
gen=np.random.default_rng(1834)
u=gen.normal(size=v.shape);u/=np.linalg.norm(u)
loss,grad,H=check.evaluate(v,True)
eps0=2.e-6
observed=(check.evaluate(v+eps0*u)-check.evaluate(v-eps0*u))/(2*eps0)
predicted=2*u.ravel()@grad
print("SEED_DERIVATIVE",letter,observed,predicted,abs(observed-predicted),flush=True)
assert abs(observed-predicted)<3.e-5*max(1.,abs(predicted))
fit=Coupled(rows(3),44)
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
lam=.02
for step in range(64):
    loss,grad,H=fit.evaluate(v,True)
    a=positive_band(H)
    diag=np.maximum(a[0],1.e-13);initial=a[0].copy()
    for trial in range(18):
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
        if np.isfinite(new) and rate>1.e-4:
            row=[step,trial,loss,new,lam,rawmax,pos,der,fraction]
            history.append(row);v=vn
            print("STEP",letter,*row,flush=True)
            lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",letter,step,loss,lam,flush=True);break
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(49)*np.pi/48))/2
grid=actual(v,testy,160,times)
for row in grid:print("FILM",letter,*row,flush=True)
file="actual-common-metric-film.npz"
np.savez_compressed(file,case=letter,knots=knots,tknots=tkn,controls=v,history=history,readings=grid,y=testy,times=times)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
