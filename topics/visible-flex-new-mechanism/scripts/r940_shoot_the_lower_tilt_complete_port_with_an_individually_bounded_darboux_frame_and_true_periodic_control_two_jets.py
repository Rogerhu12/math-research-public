"""Shoot the complete SE(3) endpoint pose on every strong-tilt material ray before imposing transverse metric."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
import darboux as d
import seed
import parent
from geometry_jacobian import CompleteGeometryResidual

A,B=parent.A,parent.B
RAD=11
KNOTS=np.r_[np.zeros(4),np.linspace(0.,1.,RAD-2)[1:-1],np.ones(4)]
SP=BSpline(KNOTS,np.eye(RAD),3)
SINE,COS=352/377,135/377
def Bspl(x):
    t=np.asarray(x)
    z=np.clip((t-.008)/.047,0,1);zz=np.clip((.992-t)/.047,0,1)
    return SP(t)*(z**3*(10-15*z+6*z*z)*zz**3*(10-15*zz+6*zz*zz))[:,None]

def true_initial(u,tw):
    return d.rotation_frame(u,tw)
def log_jac(q):
    a=d.norm(q)
    h=np.maximum(a,1e-8)
    c=np.where(a<.03,1/12+a*a/720+a**4/30240,(1-.5*h/np.tan(.5*h))/(h*h))
    O=d.skew(q)
    return np.eye(3)+.5*O+c[:,None,None]*(O@O)
def vee(A):
    return .5*np.stack([A[...,2,1]-A[...,1,2],A[...,0,2]-A[...,2,0],A[...,1,0]-A[...,0,1]],-1)

class Rods:
    def __init__(self,L,tw,angles,ns):
        self.u=np.asarray(angles);self.L=L;self.tw=tw;self.s=np.linspace(0,L,ns+1);self.ds=L/ns
        self.rad=Bspl((np.arange(ns)+.5)/ns);self.r0=Bspl(np.arange(ns+1)/ns)
        self.G0,self.Q,self.R=true_initial(self.u,tw)
    def eval(self,co,derivative=False,world=False):
        raw=np.einsum('si,uic->suc',self.rad,co,optimize=True)
        q,proj=d.controls(raw)
        E,de=d.increment(q,self.ds)
        gs=[self.G0]
        for e in E:gs.append(gs[-1]@e)
        G=np.stack(gs)
        last=G[-1];ort=last[:,:3,:3]
        rot=Rotation.from_matrix(np.swapaxes(self.R,-1,-2)@ort).as_rotvec()
        res=np.concatenate([last[:,:3,3]-self.Q,rot],axis=-1)
        if world:return G,d.controls(np.einsum('si,uic->suc',self.r0,co,optimize=True))[0],res
        if not derivative:return res
        # Endpoint right increments use the true SE(3) ordered product and the principal SO(3) logarithm.
        tail=np.broadcast_to(np.eye(4),last.shape).copy()
        g=np.zeros((len(E),len(co),6,2));Llog=log_jac(rot)
        for i in range(len(E)-1,-1,-1):
            for k in range(2):
                Z=G[i]@de[k][i]@tail
                local=vee(np.swapaxes(ort,-1,-2)@Z[:,:3,:3])
                g[i,:,:3,k]=Z[:,:3,3]
                g[i,:,3:,k]=np.einsum('uij,uj->ui',Llog,local)
            tail=E[i]@tail
        v=np.einsum('sujk,sukl->sujl',g,proj,optimize=True)
        return res,np.einsum('sujk,sr->ujrk',v,self.rad,optimize=True).reshape(len(co),6,2*RAD)

def solve(rod,x,niter,reg=5e-5):
    x=x.copy();nr=len(x)
    lam=np.full(nr,reg)
    for k in range(niter):
        res,J=rod.eval(x,True)
        cost=d.dot(res,res)
        if np.max(cost)<1e-19:break
        P=J@np.swapaxes(J,-1,-2)+lam[:,None,None]*np.eye(6)
        f=-np.linalg.solve(P,res[...,None])
        step=(np.swapaxes(J,-1,-2)@f)[...,0].reshape(x.shape)
        # Unit curvature is built into every segment; large parameter increments near saturation are damped.
        g=np.minimum(1,2.4/np.maximum(d.norm(step).max(1),1e-30))
        step*=g[:,None,None]
        hit=np.zeros(nr,bool)
        for fac in (1.,.4,.15,.05):
            trial=x+fac*step
            err=rod.eval(trial);better=(d.dot(err,err)<cost*(1-1e-8))&(~hit)
            x[better]=trial[better];hit|=better
            if np.all(hit | (cost<1e-18)):break
        lam=np.where(hit,np.maximum(1e-8,lam*.58),np.minimum(.8,lam*4.2))
        if np.all((lam>.6)|(cost<1e-17)):break
    return x,rod.eval(x)

def boxes(u,L,tw,seedid):
    # Shape-preserving mirrored controls at u and -u. Distinct turn and twist branches seed long physical rods.
    t=np.linspace(0,1,RAD)[None,:];u=u[:,None]
    rng=np.random.default_rng(21900+seedid)
    n=(rng.choice([-1,1])*rng.uniform(1.1,3.5)*np.sin(2*np.pi*t+rng.uniform(-1,1))
       +np.cos(u)*rng.uniform(.4,1.2)+.5*np.sin(4*np.pi*t)*np.cos(2*u))
    m=np.sin(u)*(rng.choice([-1,1])*rng.uniform(.9,3.)*np.cos(2*np.pi*t+rng.uniform(-1,1))+.65)
    if seedid%3==1:
        m=m+.45*np.sin(2*np.pi*t+u)
    if seedid%3==2:
        n=n+rng.uniform(-.5,.5)*np.sin(u);m=m+rng.uniform(-.8,.8)
    return np.stack([n,m],axis=-1)
def periodic_pick(allco,allres):
    k,n=allres.shape
    costs=2.4*np.minimum(allres,4.)+5.5*(allres>.055)+4*(allres>.5)
    ans=None
    for first in range(k):
        best=np.full(k,1e100);best[first]=costs[first,0]
        paths=[]
        for j in range(1,n+1):
            i=j%n;l=(j-1)%n
            jump=np.sqrt(np.mean((allco[:,l,None,:,:]-allco[None,:,i,:,:])**2,axis=(2,3)))
            rr=best[:,None]+jump
            back=np.argmin(rr,axis=0);best=np.min(rr,axis=0)+(costs[:,i] if j<n else 0)
            paths.append(back)
        if ans is not None and ans[0]<=best[first]:continue
        p=[first]
        for row in paths[::-1]:p.append(row[p[-1]])
        ids=np.asarray(p[::-1][:-1])
        ans=(best[first],allco[ids,np.arange(n)],ids)
    return ans[1],ans[2]
def interpolate(angles,co,nodes):
    n=len(angles);k=np.fft.fftfreq(n,1/n)
    first=angles[0]
    return np.einsum('ij,jab->iab',np.exp(1j*(nodes-first)[:,None]*k),np.fft.fft(co,axis=0)/n,optimize=True).real
def spatial_angular_jet(rod,co):
    # A periodic real trigonometric interpolant of the fitted controls is the explicit material function.
    # Propagate its analytic angular two-jet through every midpoint exponential; differentiating an FFT
    # interpolant of the resulting nonlinear positions would in general give different derivatives.
    n=len(co);D=d.theta_matrix(n,1);DD=d.theta_matrix(n,2)
    co1=np.einsum('ij,jab->iab',D,co);co2=np.einsum('ij,jab->iab',DD,co)
    def radial(c):return np.einsum('si,uic->suc',rod.rad,c,optimize=True)
    v=radial(co);v1=radial(co1);v2=radial(co2)
    nn=np.sqrt(1+d.dot(v,v));z=d.dot(v,v1)
    sc=lambda y:y[...,None]
    q=v/sc(nn)
    q1=v1/sc(nn)-v*sc(z/nn**3)
    q2=v2/sc(nn)-2*v1*sc(z/nn**3)-v*sc((d.dot(v1,v1)+d.dot(v,v2))/nn**3)+3*v*sc(z*z/nn**5)
    def algebra(v,axial):
        out=np.zeros(v.shape[:-1]+(4,4))
        out[...,:3,:3]=d.skew(np.stack([v[...,1],-v[...,0],0*v[...,0]],-1))
        out[...,0,3]=float(axial)
        return out*rod.ds
    A0=algebra(q,True);A1=algebra(q1,False);A2=algebra(q2,False)
    p=np.broadcast_to(np.eye(4),A0.shape).copy();p1=np.zeros_like(p);p2=np.zeros_like(p)
    E=p.copy();E1=p1.copy();E2=p2.copy()
    for k in range(1,15):
        p,p1,p2=A0@p/k,(A1@p+A0@p1)/k,(A2@p+2*A1@p1+A0@p2)/k
        E+=p;E1+=p1;E2+=p2
    G=rod.G0;Gu=np.zeros_like(G);Guu=np.zeros_like(G)
    Gu[:,:3,0]=G[:,:3,1];Gu[:,:3,1]=-G[:,:3,0];Gu[:,:3,3]=A*G[:,:3,1]
    Guu[:,:3,0]=-G[:,:3,0];Guu[:,:3,1]=-G[:,:3,1];Guu[:,:3,3]=-A*G[:,:3,0]
    keep=[G];keep1=[Gu];keep2=[Guu]
    for e,eu,euu in zip(E,E1,E2):
        G,Gu,Guu=G@e,Gu@e+G@eu,Guu@e+2*Gu@eu+G@euu
        keep.append(G);keep1.append(Gu);keep2.append(Guu)
    return np.stack(keep),np.stack(keep1),np.stack(keep2)

def physical(rod,co,geometry=True):
    G,q,res=rod.eval(co,world=True)
    X=G[...,:3,3];T=G[...,:3,0];N=G[...,:3,2]
    S=q[...,0,None]*N
    dp=rod.Q-X[-1];dt=rod.R[...,0]-T[-1];L=rod.L
    J,J1,J2=seed.transition(rod.s,.12*L,.9*L);p=(rod.s-L)*J;p1=J+(rod.s-L)*J1;p2=2*J1+(rod.s-L)*J2
    lift=lambda y,g,f:y+g[:,None,None]*dp+f[:,None,None]*dt
    XC,TC,SC=lift(X,J,p),lift(T,J1,p1),lift(S,J2,p2)
    audit,Gu,Guu=spatial_angular_jet(rod,co);assert np.max(abs(audit-G))<2e-11
    Qu=B*rod.R[...,1];Quu=-B*rod.R[...,0]
    dpu=Qu-Gu[-1,:,:3,3];dtu=rod.R[...,1]-Gu[-1,:,:3,0]
    dpuu=Quu-Guu[-1,:,:3,3];dtuu=-rod.R[...,0]-Guu[-1,:,:3,0]
    lifts=lambda v,a,b,g,f:v+a[:,None,None]*g+b[:,None,None]*f
    U=lifts(Gu[...,:3,3],J,p,dpu,dtu)
    M=lifts(Gu[...,:3,0],J1,p1,dpu,dtu)
    V=lifts(Guu[...,:3,3],J,p,dpuu,dtuu)
    W=np.stack([XC,TC,U,SC,M,V],-2)
    GG,NN,KK,area=seed.geometry(W)
    mean=GG.mean(axis=1);C=np.linalg.inv(np.linalg.cholesky(mean))[:,None]
    ev=np.linalg.eigvalsh(C@GG@np.swapaxes(C,-1,-2))-1
    data=dict(raw_pose=float(d.norm(res).max()),raw_position=float(d.norm(res[:,:3]).max()),raw_angle=float(d.norm(res[:,3:]).max()),
      raw_rod_k=float(abs(q[...,0]).max()),raw_pair=float(d.norm(q).max()),raw_rank_fraction=float(np.mean(d.norm(res)<.001)),
      gram=float(abs(ev).max()),rms=float(np.mean(ev**2)**.5),actual_curvature=float(abs(KK).max()),minimum_area=float(area.min()),
      actual_length_min=float(np.trapezoid(d.norm(TC),rod.s,axis=0).min()),actual_length_max=float(np.trapezoid(d.norm(TC),rod.s,axis=0).max()))
    if geometry:
        hard=[parent.hard_sites(42,9,t) for t in [0.,1.08,seed.end]]
        sidx=np.arange(0,len(rod.s),max(1,(len(rod.s)-1)//56))
        WS=W[sidx];scale=A+(B-A)*rod.s[sidx,None]/L;rows=[]
        for j,(hx,hn) in enumerate(hard):
            o=CompleteGeometryResidual(WS,np.broadcast_to(scale,WS.shape[:2]),hx,hn,radius=1.,diameter_limit=10. if j==0 else None,outward_sign=1)
            rows.append(o.records)
        data.update(ordinary=max(max(a['ordinary_-1'],a['ordinary_1']) for a in rows),opposite=max(max(a['opposite_-1'],a['opposite_1']) for a in rows),
           point_D=rows[0]['point_D'],inside_D=rows[0]['inside_ball_D'])
    return data,W,G,q,res

def main(out):
    out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter()
    seed.sine=SINE;seed.cosine=COS;seed.beta=np.arctan2(SINE,COS)
    angles=(np.arange(33)+.13)*2*np.pi/33
    archive=[];stored=[];probe=None
    for L,tw in [(7.85,0.),(8.7,.42),(9.6,0.),(10.4,-.55)]:
        bank=[];prices=[];rod=Rods(L,tw,angles,38)
        for sid in range(6):
            c=boxes(angles,L,tw,sid)
            if probe is None:
                r,J=rod.eval(c,True);rng=np.random.default_rng(101);v=rng.normal(size=c.shape);v/=np.linalg.norm(v)
                eps=1e-5;fd=(rod.eval(c+eps*v)-rod.eval(c-eps*v))/(2*eps)
                actual=np.einsum('uik,uk->ui',J,v.reshape(len(c),-1));probe=np.max(abs(fd-actual));assert probe<3e-7,probe
            q,e=solve(rod,c,24)
            bank.append(q);prices.append(d.norm(e))
        bank=np.asarray(bank);prices=np.asarray(prices)
        co,idx=periodic_pick(bank,prices);j0=rod.eval(co)
        # Coupled periodic smoothing followed by honest independent nonlinear return of all six endpoint conditions.
        for smooth in (.15,.11,.08):
            seedco=(1-2*smooth)*co+smooth*(np.roll(co,1,axis=0)+np.roll(co,-1,axis=0))
            co,j0=solve(rod,seedco,17)
        st,_,_,_,_=physical(rod,co,False)
        rr=dict(L=L,twist=tw,coarse=st,independent_best_per_angle=prices.min(0).tolist(),chosen_branches=idx.tolist())
        archive.append(rr);stored.append(co)
        np.savez_compressed(out/('two-ended-low-tilt-coarse-%.2f.npz'%L),u=angles,length=L,twist=tw,co=co,all_co=bank,pose_norm=prices)
        print('LOW_TILT_CURVATURE_BOUNDED_HANDSHAKE',json.dumps(rr),flush=True)
    take=sorted(range(len(archive)),key=lambda i:(archive[i]['coarse']['raw_pose'],archive[i]['coarse']['rms']))[:2]
    for i in take:
        row=archive[i];fine=(np.arange(105)+.43)*2*np.pi/105
        rod=Rods(row['L'],row['twist'],fine,94)
        pred=interpolate(angles,stored[i],fine)
        co,res=solve(rod,pred,30)
        recipe,W,G,q,err=physical(rod,co,True)
        audit=Rods(row['L'],row['twist'],fine,188)
        Wtest=audit.eval(co)
        recipe['held_188_raw_pose']=float(d.norm(Wtest).max());recipe['held_188_pose_change']=float(d.norm(Wtest-err).max())
        row['independent_world']=recipe
        np.savez_compressed(out/('two-ended-true-bounded-world-%.2f.npz'%row['L']),u=fine,s=rod.s,L=rod.L,twist=rod.tw,
            actual_six=W,raw_world_pose=G,raw_n_m=q,controls=co,raw_end=err,refined_raw_end=Wtest,edge_six=W[[0,-1]])
        print('NEW_BOUNDED_LOW_TILT_COMPLETE_RODS',json.dumps(recipe),flush=True)
    result=dict(seconds=time.perf_counter()-tic,jvp_absolute=float(probe),records=archive)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('TRUE_NEW_LOW_TILT_BOUNDED_ENDS',json.dumps(result))
if __name__=='__main__':main(Path(sys.argv[1]))
