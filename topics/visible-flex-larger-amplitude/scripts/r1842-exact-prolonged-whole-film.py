"""Exact spline prolongation of two completed whole movies.
Both saved movies are retained. New space and time coefficients start at the
same actual position and first two spatial derivatives before new fitting.
"""
from pathlib import Path
import os,hashlib
_refine_case=int(os.environ["HIGHER_POWER"])
_parent_word=[1,2][_refine_case]
os.environ["HIGHER_POWER"]=str(_parent_word)
_old_source=Path("../intermediate/source.py").read_bytes()
assert hashlib.sha256(_old_source).hexdigest()==[
"2b1290b3a7fae5b547376caf904a97d65ab79c008c15989acfab72dfd6403e4e",
"9ba834aaf5f9c37b97fde9fc08095ce5bcc066487f157108712301895a3eee89"][_refine_case]
_prefix=_old_source.decode().split("\nassert hashlib.sha256(p.read_bytes()).hexdigest()==expected")[0]
_prefix=_prefix.replace('Path("../continued/source.py")','Path("r1830-rank-one-polar-film.py")')
exec(compile(_prefix,"original-complete-movie-definitions.py","exec"))
_state=Path("../intermediate/free-intermediate-film.npz")
assert hashlib.sha256(_state.read_bytes()).hexdigest()==[
"8dd63a00bbe4019637ea81b4b38c9e2e0f6cb145486db8f24a1af283e81dc412",
"21b66281ecf26c2d14058ffc543a2a1145bb72cd7448fa04cd4756de7e4e733d"][_refine_case]
_seed=np.load(_state)
assert np.max(abs(_seed["knots"]-knots))<1.e-13
assert np.max(abs(_seed["tknots"]-tkn))<1.e-13
_old_v=_seed["controls"].copy()
_old_M,_old_P,_old_dof,_old_nt=M,P,dof,nt
_old_Q=Q.copy();_old_length=length
_old_edges=edges.copy();_old_tkn=tkn.copy()
_check_y=np.array([0.,.031,.167,.501,1.14,2.2,4.1,8.4])
_check_t=[0.,.137,.444,.83,1.]
_check_R=Whole(_check_y,57,False)
_reference=[]
for _time in _check_t:
    _check_R.set(_time)
    _reference.append(_check_R.xyz((_old_v@tsp(_time)).reshape(M,3,dof)))
def insert_knot_exact(t,coeff,x,degree):
    span=int(np.searchsorted(t,x,side="right")-1)
    assert x not in t
    out=np.empty((len(coeff)+1,)+coeff.shape[1:])
    out[:span-degree+1]=coeff[:span-degree+1]
    out[span+1:]=coeff[span:]
    for kk in range(span-degree+1,span+1):
        alpha=(x-t[kk])/(t[kk+degree]-t[kk])
        out[kk]=alpha*coeff[kk]+(1-alpha)*coeff[kk-1]
    return np.insert(t,span+1,x),out
_poles=_old_v.reshape(M,3,dof,nt)[0,:,0].copy()
_coeff=(_old_Q@_old_v.reshape(M*P,nt)).reshape(M,3,dof,nt)
_coeff=np.concatenate([_coeff,np.zeros((3,3,dof,nt))],axis=0)
for _left,_right in zip(_old_edges,_old_edges[1:]):
    if _right<=2.+1.e-13:
        knots,_coeff=insert_knot_exact(knots,_coeff,(_left+_right)/2,5)
assert np.max(abs(_coeff[-3:]))<1.e-13
M=len(knots)-9
edges=np.unique(knots)
j=8;dof=2*j+1;P=3*dof
_new=np.zeros((M,3,dof,_old_nt))
_new[:,:,:7]=_coeff[:-3,:,:7]
_new[:,:,j+1:j+7]=_coeff[:-3,:,7:13]
_new[0,:,0]=_poles
_time_coeff=_new.transpose(3,0,1,2)
for _knot in [.25,.75]:
    tkn,_time_coeff=insert_knot_exact(tkn,_time_coeff,_knot,3)
nt=len(tkn)-4;assert nt==7
v=_time_coeff.transpose(1,2,3,0).reshape(M,P,nt)
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
tsp=BSpline(tkn,np.eye(nt),3)
clock=np.linspace(0,1,17)
W=tsp(clock);pc=P*nt
length=_old_length
orders=np.r_[0,np.arange(1,j+1),np.arange(1,j+1)]
odd=orders%2==1
idx=np.arange(M*P).reshape(M,3,dof);a0=idx[0,:,0]
Q=eye(M*P,format="lil")
for _component in range(3):
    for _mode in range(dof):
        _x,_y,_z=idx[:3,_component,_mode]
        if odd[_mode]:
            Q[_y,_y]=0;Q[_y,_x]=1.
        else:
            Q[_x,_x]=0;Q[_z,_z]=0;Q[_z,_y]=3.
Q=Q.tocsr()
_check_R=Whole(_check_y,57,False)
for _time,_original in zip(_check_t,_reference):
    _check_R.set(_time)
    _now=_check_R.xyz((v@tsp(_time)).reshape(M,3,dof))
    _errors=np.max(abs(_now-_original),axis=(1,2,3))
    print("EXACT_PROLONGATION",_refine_case,_time,*_errors,flush=True)
    assert _errors.max()<3.e-8
check=Coupled(_check_y,32)
_gen=np.random.default_rng(1842)
_direction=_gen.normal(size=v.shape);_direction/=np.linalg.norm(_direction)
_loss,_grad,_H=check.evaluate(v,True)
_eps=2.e-6
_observed=(check.evaluate(v+_eps*_direction)-check.evaluate(v-_eps*_direction))/(2*_eps)
_predicted=2*_direction.ravel()@_grad
print("DERIVATIVE",_refine_case,_observed,_predicted,abs(_observed-_predicted),flush=True)
assert abs(_observed-_predicted)<3.e-5*max(1.,abs(_predicted))
del _H,_check_R,_reference,_coeff,_new,_time_coeff,_old_v,_old_Q
fit=Coupled(rows(3),64)
def physical_step(dv):
    R=fit.R;dv=dv.reshape(v.shape);point=tangent=0.
    for _k,_t in enumerate(clock):
        R.set(_t)
        Z=R.xyz((dv@W[_k]).reshape(M,3,dof))-R.ref
        point=max(point,np.sqrt(dot(Z[0],Z[0])).max())
        a,b=Z[1:3]
        tr=(R.g3*dot(a,a)+R.g1*dot(b,b)-2*R.g2*dot(a,b))/R.det
        tangent=max(tangent,np.sqrt(np.maximum(tr,0)).max())
    return point,tangent
history=[];lam=.02
for step in range(48):
    loss,grad,H=fit.evaluate(v,True)
    a=positive_band(H)
    diag=np.maximum(a[0],1.e-13);initial=a[0].copy()
    for trial in range(18):
        a[0]=initial+lam*diag
        try:dv=solveh_banded(a,-grad,lower=True,check_finite=False)
        except np.linalg.LinAlgError:lam*=5;continue
        rawmax=abs(dv).max()
        pos,der=physical_step(dv)
        fraction=max(1.,pos/.15,der/.25);dv/=fraction
        vn=v+dv.reshape(v.shape)
        new=fit.evaluate(vn)
        rate=(loss-new)/max(1.e-30,-2*grad@dv-dv@(H@dv))
        if np.isfinite(new) and rate>1.e-4:
            history.append([step,trial,loss,new,lam,rawmax,pos,der,fraction])
            print("STEP",_refine_case,*history[-1],flush=True)
            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",_refine_case,step,loss,lam,flush=True);break
    # Each accepted state survives an abnormal ending of a later iteration.
    np.savez_compressed("refinement-checkpoint.npz",case=_refine_case,knots=knots,tknots=tkn,
                        controls=v,history=history,completed=step+1,length=length)
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(65)*np.pi/64))/2
grid=actual(v,testy,192,times)
for row in grid:print("FILM",_refine_case,*row,flush=True)
file="prolonged-whole-film.npz"
np.savez_compressed(file,case=_refine_case,knots=knots,tknots=tkn,controls=v,
                   history=history,readings=grid,y=testy,times=times,length=length)
raw=Path(file).read_bytes()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
