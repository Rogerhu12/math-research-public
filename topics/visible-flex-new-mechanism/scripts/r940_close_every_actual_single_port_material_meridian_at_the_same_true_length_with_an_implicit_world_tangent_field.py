"""Unit-speed two-ended physical meridians for the moving high circular port."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from scipy.spatial import cKDTree
import seed
import parent

A,B=seed.a,seed.b
H,h=seed.h+seed.z,seed.h
EZ=np.array([0.,0.,1.])
I=np.eye(3)
COLLAR=.055
def scale(v):return np.asarray(v)[...,None]
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)

def frames(u,twist):
    c,s=np.cos(u),np.sin(u)
    E=np.stack([c,s,0*c],-1);U=np.stack([-s,c,0*c],-1)
    D=np.stack([seed.cosine*c,s,-seed.sine*c],-1)
    Du=np.stack([-seed.cosine*s,c,seed.sine*s],-1)
    V=np.cos(twist)*E+np.sin(twist)*U
    Vu=np.cos(twist)*U-np.sin(twist)*E
    P=H*EZ+A*D;Q=h*EZ+B*V
    return E,U,D,Du,V,Vu,P,Q

def raw(t,frame,control):
    # Angular-only dependence is handled analytically. Coefficients are shared over the complete circle.
    L,twist,rad,tan,vertical,phase,skew=control
    E,U,D,Du,V,Vu,P,Q=frame
    t=np.asarray(t)[:,None,None]
    tm=1-t
    J=t**3*(10-15*t+6*t*t);Jp=30*t*t*tm*tm
    gate=16*t*t*tm*tm;gp=32*t*tm*(1-2*t)
    c,s=np.cos(2*np.pi*t+phase),np.sin(2*np.pi*t+phase)
    z=np.sin(2*np.pi*t+phase+skew)
    dc,ds=-2*np.pi*s,2*np.pi*c
    dz=2*np.pi*np.cos(2*np.pi*t+phase+skew)
    C=rad*c*E+tan*s*U+vertical*z*EZ
    Cu=rad*c*U-tan*s*E
    v=(1-J)*D+J*V+gate*C
    vu=(1-J)*Du+J*Vu+gate*Cu
    vuu=-(1-J)*D-J*V+gate*(-rad*c*E-tan*s*U)
    vt=Jp*(V-D)+gp*C+gate*(rad*dc*E+tan*ds*U+vertical*dz*EZ)
    return v,vu,vuu,vt,gate,gp

def quadrature(cells,order):
    q,w=roots_legendre(order)
    return ((np.arange(cells)[:,None]+(q+1)/2)/cells).ravel(),np.tile(w/(2*cells),cells)

def normalized(v):
    n=norm(v)
    if n.min()<1e-12:raise ArithmeticError("singular normalized world tangent")
    T=v/scale(n)
    return T,(I-T[...,None]*T[...,None,:])/n[...,None,None],n

def mul(P,v):return (P@v[...,None])[...,0]
def curvature_of_normalization(T,p,n):
    b=dot(T,p)
    q=p-scale(b)*T
    return -(2*scale(b)*q+scale(dot(q,q))*T)/scale(n*n)
def weighted(w,a):return np.tensordot(w,a,axes=(0,0))

def close(frame,control,t,w):
    L,twist,*_=control
    E,U,D,Du,V,Vu,P,Q=frame
    middle=L-2*COLLAR
    target=(Q-P-COLLAR*(D+V))/middle
    dt=((B-COLLAR)*Vu-(A+COLLAR)*Du)/middle
    dtt=(-(B-COLLAR)*V+(A+COLLAR)*D)/middle
    v,vu,vuu,vt,g,gp=raw(t,frame,control)
    m=np.zeros_like(P)
    # The finite positive quadrature version has the same convex first variation.
    # Accept steps separately for each material angle, preserving poorly conditioned rows for diagnosis.
    for k in range(55):
        T,p,n=normalized(v+g*m)
        residual=weighted(w,T)-target
        size=norm(residual)
        if size.max()<3e-13:break
        J=weighted(w,g[...,None]*p)
        step=mul(np.linalg.inv(J),residual)
        def objective(change):
            # Difference of the norm potential, rationalized to avoid the endpoint 1/g.
            vv=v+g*m
            return weighted(w,(2*dot(vv,change)+g[...,0]*dot(change,change))/(norm(vv+g*change)+n))-dot(target,change)
        alpha=np.ones(len(m));active=size>2e-13
        for j in range(30):
            change=-scale(alpha)*step
            permit=(objective(change)<=-.03*alpha*dot(residual,step)) | (~active)
            if np.all(permit):break
            alpha[~permit]*=.5
        m[active]-=scale(alpha[active])*step[active]
    T,p,n=normalized(v+g*m)
    residual=weighted(w,T)-target
    if norm(residual).max()>2e-10:raise ArithmeticError("endpoint shooting did not converge")
    J=weighted(w,g[...,None]*p)
    Jinv=np.linalg.inv(J)
    mu=mul(Jinv,dt-weighted(w,mul(p,vu)))
    arg=vu+g*mu
    muu=mul(Jinv,dtt-weighted(w,mul(p,vuu)+curvature_of_normalization(T,arg,n)))
    return m,mu,muu,dict(iterations=k+1,quadrature_closure=float(middle*norm(residual).max()),
        minimum_norm=float(n.min()),minimum_J=float(np.linalg.eigvalsh(J).min()),maximum_target_norm=float(norm(target).max()))

def evaluate(t,frame,control,co):
    m,mu,muu,_=co
    v,vu,vuu,vt,g,gp=raw(t,frame,control)
    T,p,n=normalized(v+g*m)
    arg=vu+g*mu
    Tu=mul(p,arg)
    Tuu=mul(p,vuu+g*muu)+curvature_of_normalization(T,arg,n)
    Ts=mul(p,vt+gp*m)/(control[0]-2*COLLAR)
    return T,Tu,Tuu,Ts,n

def world(control,u,cells,order,co=None):
    L,twist,*_=control;M=L-2*COLLAR
    frame=frames(u,twist)
    E,U,D,Du,V,Vu,P,Q=frame
    t,w=quadrature(cells,order)
    if co is None:co=close(frame,control,t,w)
    T,Tu,Tuu,Ts,n=evaluate(t,frame,control,co)
    def integ(field):
        blocks=(M*w[:,None,None]*field).reshape(cells,order,len(u),3).sum(1)
        return np.concatenate([np.zeros((1,len(u),3)),np.cumsum(blocks,axis=0)],axis=0)
    wall=np.linspace(0,1,cells+1)
    Tgrid,Tugrid,_,Tsgrid,ng=evaluate(wall,frame,control,co)
    X=P+COLLAR*D+integ(T)
    Xu=(A+COLLAR)*Du+integ(Tu)
    Xuu=-(A+COLLAR)*D+integ(Tuu)
    mids=np.stack([X,Tgrid,Xu,Tsgrid,Tugrid,Xuu],-2)
    zero=0*D
    inner=np.stack([P,D,A*Du,zero,Du,-A*D],-2)
    expected=np.stack([Q,V,B*Vu,zero,Vu,-B*V],-2)
    extension=np.stack([X[-1]+COLLAR*V,V,Xu[-1]+COLLAR*Vu,zero,Vu,Xuu[-1]-COLLAR*V],-2)
    err=np.max(norm(extension-expected),axis=0)
    W=np.concatenate([inner[None],mids,extension[None]],axis=0)
    s=np.r_[0,COLLAR+M*wall,L]
    meta=dict(**co[-1],min_unnormalized_on_grid=float(min(ng.min(),n.min())),end_errors=err.tolist())
    return s,W,co,meta

def basic(s,W):
    T,U=W[...,1,:],W[...,2,:]
    unit=dot(T,T);F=dot(T,U);length=norm(U);rho=np.sqrt(np.mean(length**2,axis=1))
    G,N,K,J=seed.geometry(W)
    G0=G.mean(1)
    C=np.linalg.inv(np.linalg.cholesky(G0))[:,None]
    lam=np.linalg.eigvalsh(C@G@np.swapaxes(C,-1,-2))-1
    pos=W[...,0,:]
    area=np.trapezoid(J.mean(1),s)*2*np.pi
    baseupper=np.hypot(norm(pos[...,:2])+3.91,abs(pos[...,2])+.01)+1.005
    horizontal_speed=dot(T,U)/length
    slack=np.sqrt(np.maximum(0.,1-horizontal_speed**2))
    return dict(gram_peak=float(abs(lam).max()),gram_rms=float(np.mean(lam**2)**.5),
        fixed_orthogonal_gram_peak=float(np.max(np.sqrt((F/rho[:,None])**2+((length**2/rho[:,None]**2)-1)**2))),
        maximum_cosine=float(abs(horizontal_speed).max()),norm_T_error=float(abs(unit-1).max()),
        minimum_orthogonal_speed=float(slack.min()),min_area_density=float(J.min()),K_max=float(abs(K).max()),
        K90=float(np.quantile(abs(K),.9)),true_rod_curvature=float(norm(W[...,3,:]).max()),
        area=float(area),max_base_distance_bound=float(baseupper.max()),P_range=[float(rho.min()),float(rho.max())],
        maximum_Euclidean_height=float(pos[...,2].max()),minimum_Euclidean_height=float(pos[...,2].min()))
def score(d):
    return d['gram_rms']+.35*d['gram_peak']+.6*d['true_rod_curvature']+.15*d['K90']+.8*max(0,d['max_base_distance_bound']-10)+.12*min(200,d['K_max'])

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter();records=[]
    rng=np.random.default_rng(624103)
    # Deterministic shared controls, each yielding an entire two-ended material annulus.
    knobs=[]
    for L in (8.30,8.75):
        for tw in (-.75,0.,.75,1.5):
            for phase in (0.,1.57,3.14,4.71):
                for skew in (0.,1.57):
                    knobs.append([L,tw,1.35,1.20,1.65,phase,skew])
    x=(np.arange(35)+.21)*2*np.pi/35
    def trial(c):
        try:
            s,W,co,info=world(c,x,27,6)
            d=basic(s,W)
            return dict(control=list(c),score=score(d),initial=d,input=info)
        except (np.linalg.LinAlgError,ArithmeticError) as e:
            return dict(control=list(c),score=1e6,error=str(e))
    for c in knobs:records.append(trial(c))
    # New global direction, same fixed pointwise shooting, with no injection of old 1323 coefficients.
    for batch,n in ((0,48),(1,48)):
        best=sorted(records,key=lambda r:r['score'])[:4]
        for k in range(n):
            c=np.array(best[k%len(best)]['control'])+rng.normal(size=7)*np.array([.13,.22,.27,.27,.27,.32,.29])/(batch+1)
            c[0]=np.clip(c[0],8.22,9.6)
            records.append(trial(c))
    best=sorted(records,key=lambda r:r['score'])[:3]
    (out/"all-shooting-parameters-and-first-measures.json").write_text(json.dumps(records)+"\n")
    detailed=[]
    from geometry_jacobian import CompleteGeometryResidual
    for i,rec in enumerate(best):
        c=rec['control'];u=(np.arange(137)+.31)*2*np.pi/137
        s,W,co,info=world(c,u,80,10)
        s2,W2,_,test=world(c,u,128,12,co)
        d=basic(s2,W2)
        phases=[0.,.57,1.44,2.39,seed.end]
        hard=[parent.hard_sites(52,10,t) for t in phases]
        takes=np.unique(np.r_[np.arange(0,len(s2),2),len(s2)-1])
        WS=W2[takes]
        guide=A+(B-A)*s2[takes,None]/c[0]
        ss=np.broadcast_to(guide,WS.shape[:2])
        geom=[]
        for j,(hx,hn) in enumerate(hard):
            model=CompleteGeometryResidual(WS,ss,hx,hn,radius=1.,diameter_limit=10. if j==0 else None,
                outward_sign=1,weights=dict(focal=1.,pencil=.1,rank=.1,ordinary=1.,opposite=1.,diameter=1.))
            geom.append({k:float(model.records[k]) for k in ["max_abs_k","ordinary_-1","ordinary_1","opposite_-1","opposite_1","minimum_area","point_D","inside_ball_D"] if k in model.records and model.records[k] is not None})
        detail=dict(coarse=rec,quadrature=info,independent_integration=test,held=d,shape_by_phase=geom)
        detailed.append(detail)
        np.savez_compressed(out/("unit-speed-whole-port-and-hard-edges-%d.npz"%i),s=s2,u=u,six=W2,hard_six=W2[[0,-1]],controls=c,
            shot_center=co[0],shot_center_u=co[1],shot_center_uu=co[2],phases=phases,regime="direct arc-length coordinates; source tangent integrated with implicit closure")
        print("UNIT_SPEED_COMPLETE_PORT",i,json.dumps(detail),flush=True)
    result=dict(seconds=time.perf_counter()-start,total=len(records),successful=sum('initial' in r for r in records),candidates=records,final=detailed)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print("COMMON_COMPLETE_MERIDIAN_LENGTH",result['seconds'],result['total'],result['successful'],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
