"""Continue the completed refined word with two integral-preconditioned budgets.
The original controls and common-metric objective are retained. New global rows
enforce constant area and total mean curvature. Their actual quadrature
derivatives are solved as low-rank updates of the spatial band matrix.
"""
from pathlib import Path
import os,hashlib
_balance_case=int(os.environ["HIGHER_POWER"])
os.environ["HIGHER_POWER"]="2"
_src=Path("../intermediate/source.py").read_bytes()
assert hashlib.sha256(_src).hexdigest()=="9ba834aaf5f9c37b97fde9fc08095ce5bcc066487f157108712301895a3eee89"
_prefix=_src.decode().split("\nassert hashlib.sha256(p.read_bytes()).hexdigest()==expected")[0]
_prefix=_prefix.replace('Path("../continued/source.py")','Path("r1830-rank-one-polar-film.py")')
exec(compile(_prefix,"completed-movie-definitions.py","exec"))
# Differentiate the active principal curvature through its actual unit direction.
_cl=_r1838_class
_begin=_cl.index("            a=H/ sq+np.sign(H)")
_finish=_cl.index("            Z=pl[...,None]*B",_begin)
_cl=_cl[:_begin]+"""            s11=l/e
            s12=(o-f*l/e)/np.sqrt(det)
            s22=(e*h-2*f*o+f*f*l/e)/det
            angle=.5*np.arctan2(2*s12,s11-s22)
            top=H+sq;bottom=H-sq
            choose=abs(bottom)>abs(top)
            angle=angle+choose*np.pi/2
            kval=np.where(choose,bottom,top)
            sign=np.sign(kval)
            wy=np.cos(angle)/np.sqrt(e)-f*np.sin(angle)/np.sqrt(e*det)
            wq=np.sqrt(e/det)*np.sin(angle)
            pE=-sign*kval*wy*wy
            pF=-2*sign*kval*wy*wq
            pG=-sign*kval*wq*wq
            pl=sign*wy*wy
            po=2*sign*wy*wq
            ph=sign*wq*wq
"""+_cl[_finish:]
exec(compile(_cl,"principal-direction-metric-objective.py","exec"))
_state=Path("../fine/prolonged-whole-film.npz")
assert hashlib.sha256(_state.read_bytes()).hexdigest()=="29cd43aef081663089a5642b2e59ee4d91fff5828d46a287ec3639b33c9e29e4"
_parent=np.load(_state)
knots=_parent["knots"].copy();tkn=_parent["tknots"].copy()
v=_parent["controls"].copy();length=float(_parent["length"])
M,P,nt=v.shape;dof=P//3;j=(dof-1)//2
assert (M,P,nt)==(len(knots)-9,51,7)
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
tsp=BSpline(tkn,np.eye(nt),3);edges=np.unique(knots)
clock=np.linspace(0,1,17);W=tsp(clock);pc=P*nt
orders=np.r_[0,np.arange(1,j+1),np.arange(1,j+1)]
odd=orders%2==1;idx=np.arange(M*P).reshape(M,3,dof);a0=idx[0,:,0]
Q=eye(M*P,format="lil")
for component in range(3):
    for mode in range(dof):
        x,y,z=idx[:3,component,mode]
        if odd[mode]:Q[y,y]=0;Q[y,x]=1.
        else:Q[x,x]=0;Q[z,z]=0;Q[z,y]=3.
Q=Q.tocsr()
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cholesky_banded,cho_solve_banded
def quadrature(order,nq):
    nodes,weights=leggauss(order)
    breaks=np.unique(np.r_[edges,.65,.73,1.8,length,np.linspace(8.5,15.,14)])
    left,right=breaks[:-1],breaks[1:]
    yy=((left[:,None]+right[:,None])/2+(right-left)[:,None]*nodes/2).ravel()
    ww=2*((right-left)[:,None]*weights/2).ravel()[:,None]*(2*np.pi/nq)
    return Whole(yy,nq,False),ww
def position_gradient(R,weights,fields):
    A,B,C,D,E,F=fields
    A,B,C,D,E,F=[x*weights[...,None] for x in fields]
    a,b,c=R.rad;T,U,V=R.tr
    def angular(Z,tab,rad):
        return np.einsum("yqc,qh,yc->ych",Z,tab,rad,optimize=True)
    Z0=angular(A,T,a)+angular(B,T,b)+angular(D,T,c)
    Z0+=angular(C,U,a)+angular(E,U,b)+angular(F,V,a)
    Z1=angular(B,T,a)+2*angular(D,T,b)+angular(E,U,a)
    Z2=angular(D,T,a)
    grad=sum(np.einsum("ym,ych->mch",R.B[:,k],Z,optimize=True)
             for k,Z in enumerate([Z0,Z1,Z2])).ravel()
    grad=np.asarray(Q.T@grad).ravel()
    pole=np.sum(A*R.H[0,:,None,None]+B*R.H[1,:,None,None]
                +D*R.H[2,:,None,None],axis=(0,1))
    grad[a0]+=pole
    return grad
def integral_values(vv,R,weights,times,derivative=False):
    values=[];jac=[]
    for t in times:
        R.set(float(t));wt=tsp(t)
        X,U,V,B,C,D=R.xyz((vv@wt).reshape(M,3,dof))
        e,f,g=dot(U,U),dot(U,V),dot(V,V);det=e*g-f*f
        area=np.sqrt(det);N=np.cross(V,U)/area[...,None]
        l,o,h=[dot(N,z) for z in [B,C,D]]
        num=g*l-2*f*o+e*h
        H=num/(2*det);K=(l*h-o*o)/det
        values.append([np.sum(weights*area),np.sum(weights*num/(2*area))])
        if not derivative:continue
        zero=0*U
        pu=(g[...,None]*U-f[...,None]*V)/area[...,None]
        pv=(e[...,None]*V-f[...,None]*U)/area[...,None]
        ja=position_gradient(R,weights,[zero,pu,pv,zero,zero,zero])
        pE=h/(2*area)-num*g/(4*area**3)
        pF=-o/area+num*f/(2*area**3)
        pG=l/(2*area)-num*e/(4*area**3)
        pl=g/(2*area);po=-f/area;ph=e/(2*area)
        Z=pl[...,None]*B+po[...,None]*C+ph[...,None]*D
        zy,zq=dot(Z,U),dot(Z,V)
        pu=2*pE[...,None]*U+pF[...,None]*V-N*((g*zy-f*zq)/det)[...,None]
        pv=pF[...,None]*U+2*pG[...,None]*V-N*((e*zq-f*zy)/det)[...,None]
        jh=position_gradient(R,weights,[zero,pu,pv,pl[...,None]*N,po[...,None]*N,ph[...,None]*N])
        jac.append(np.stack([ja,jh])[:,:,None]*wt)
    values=np.asarray(values)
    if derivative:return values,np.asarray(jac).reshape(len(times),2,-1)
    return values
_fit=Coupled(rows(3),64)
_Rint,_Wint=quadrature(8,96)
_weight=[30.,100.][_balance_case]
def objective(vv,jacobian=False):
    if jacobian:
        base,grad,H=_fit.evaluate(vv,True)
        vals,J=integral_values(vv,_Rint,_Wint,clock,True)
    else:
        base=_fit.evaluate(vv)
        vals=integral_values(vv,_Rint,_Wint,clock)
    avg=vals.mean(0)
    residual=_weight*(vals/avg-1.)
    loss=base+np.sum(residual*residual)
    if not jacobian:return loss
    J=_weight*(J/avg[None,:,None]-vals[:,:,None]*J.mean(0)[None,:,:]/avg[None,:,None]**2)
    J=J.reshape(-1,vv.size)
    grad=grad+J.T@residual.ravel()
    return loss,grad,H,J
# Check only the new active-curvature derivative and global integral derivative.
_rng=np.random.default_rng(1850)
_direction=_rng.normal(size=v.shape);_direction/=np.linalg.norm(_direction)
_loss,_grad,_H,_J=objective(v,True)
_pred=2*_grad@_direction.ravel()
_valid=False
for _h in [1.e-5,1.e-6,1.e-7,1.e-8]:
    _plus=objective(v+_h*_direction)
    _minus=objective(v-_h*_direction)
    _left=(_loss-_minus)/_h
    _right=(_plus-_loss)/_h
    _finite=(_plus-_minus)/(2*_h)
    _tol=5.e-5*max(1.,abs(_pred))
    _interval=min(_left,_right)-_tol<=_pred<=max(_left,_right)+_tol
    print("ACTIVE_DIRECTION_CHECK",_balance_case,_h,_left,_right,_finite,_pred,
          abs(_finite-_pred),_interval,flush=True)
    _valid=abs(_finite-_pred)<_tol or _interval
    if _valid and _h<=1.e-7:break
assert _valid, "active curvature subgradient failed both finite directional bounds"
del _H,_J
def physical_step(dv):
    R=_fit.R;dv=dv.reshape(v.shape);point=tangent=0.
    for k,t in enumerate(clock):
        R.set(float(t))
        Z=R.xyz((dv@W[k]).reshape(M,3,dof))-R.ref
        point=max(point,np.sqrt(dot(Z[0],Z[0])).max())
        a,b=Z[1:3]
        tr=(R.g3*dot(a,a)+R.g1*dot(b,b)-2*R.g2*dot(a,b))/R.det
        tangent=max(tangent,np.sqrt(np.maximum(tr,0)).max())
    return point,tangent
history=[];lam=.003
for step in range(48):
    loss,grad,H,J=objective(v,True)
    a=positive_band(H);initial=a[0].copy()
    diag=np.maximum(initial+np.sum(J*J,axis=0),1.e-13)
    for trial in range(18):
        a[0]=initial+lam*diag
        try:
            chol=cholesky_banded(a,lower=True,check_finite=False)
            solves=cho_solve_banded((chol,True),np.column_stack([-grad,J.T]),check_finite=False)
            z,BJ=solves[:,0],solves[:,1:]
            dv=z-BJ@np.linalg.solve(np.eye(len(J))+J@BJ,J@z)
        except np.linalg.LinAlgError:lam*=5;continue
        rawmax=abs(dv).max()
        pos,der=physical_step(dv)
        fraction=max(1.,pos/.15,der/.25);dv/=fraction
        vn=v+dv.reshape(v.shape);new=objective(vn)
        predicted=-2*grad@dv-dv@(H@dv)-np.sum((J@dv)**2)
        rate=(loss-new)/max(1.e-30,predicted)
        if np.isfinite(new) and rate>1.e-4:
            history.append([step,trial,loss,new,lam,rawmax,pos,der,fraction])
            print("STEP",_balance_case,*history[-1],flush=True)
            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",_balance_case,step,loss,lam,flush=True);break
    np.savez_compressed("integral-balance-checkpoint.npz",case=_balance_case,knots=knots,tknots=tkn,
                        controls=v,history=history,completed=step+1,length=length,weight=_weight)
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(65)*np.pi/64))/2
grid=actual(v,testy,192,times)
for row in grid:print("FILM",_balance_case,*row,flush=True)
_Rcheck,_Wcheck=quadrature(12,192)
totals=integral_values(v,_Rcheck,_Wcheck,times)
for t,row in zip(times,totals):print("TOTALS",_balance_case,t,*row,flush=True)
file="integral-balanced-whole-film.npz"
np.savez_compressed(file,case=_balance_case,knots=knots,tknots=tkn,controls=v,history=history,
                   readings=grid,y=testy,times=times,length=length,weight=_weight,integrals=totals)
raw=Path(file).read_bytes()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
