"""Continue the two coarse joint movies using a physical trust region.
Read the verified original source and coefficient array in ../joint.
No old iteration is replayed.
"""
from pathlib import Path
import hashlib,os
raw=(Path("../joint")/"source.py").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="796cb7cba7b2e1731357730159270f86d38c5cd3cecd5c82d1b144cfffbc3bb8"
exec(raw.decode().split("\ntest_derivative()\n")[0])
p=Path("../joint/joint-intrinsic-film.npz")
assert hashlib.sha256(p.read_bytes()).hexdigest()==[
"29e6aa0ad209e164a92f7184b0b83a3b5cbb7e8209afcc050092a35f359c7ee8",
"8fe22239793bc6f10c57e6f6dac945c3c121d46054f2ece4ab0ddc94acdd39eb"][letter]
seed=np.load(p)
assert np.max(abs(seed["knots"]-knots))<1.e-13
assert np.max(abs(seed["tknots"]-tkn))<1.e-13
knots=seed["knots"];tkn=seed["tknots"]
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False);tsp=BSpline(tkn,np.eye(nt),3)
W=tsp(clock)
fit=Coupled(rows(3),44)
v=seed["controls"].copy()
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
for step in range(64):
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
            print("STEP",letter,*row,flush=True)
            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",letter,step,loss,lam,flush=True);break
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(49)*np.pi/48))/2
grid=actual(v,testy,160,times)
for row in grid:print("FILM",letter,*row,flush=True)
file="physical-step-film.npz"
np.savez_compressed(file,case=letter,knots=knots,tknots=tkn,controls=v,history=history,readings=grid,y=testy,times=times)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
