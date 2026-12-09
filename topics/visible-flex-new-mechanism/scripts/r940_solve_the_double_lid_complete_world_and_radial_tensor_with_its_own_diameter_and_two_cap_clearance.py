"""Couple a shared radial SPD field to the actual mirrored physical cap and both signed motions."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
from r940_repair_the_actual_77th_lid_on_both_banks_with_the_returned_material_chart_and_richer_world_directions import RefinedWorld
from r940_release_both_material_coordinates_of_the_actual_77th_outward_world_at_its_frozen_metric import Layer,metric_profile


class Caps(RefinedWorld):
    def __init__(self,ref,r,t,cfg,base,chart):
        super().__init__(ref,r,t,cfg,base,chart)
        rr,tt,J=r,t,np.tile(np.eye(2),(len(r),1,1))
        for co in chart[1]:rr,tt,J=chart[0].apply(rr,tt,J,co)
        edge=np.linspace(.021,.997,cfg['tensor_spans']+1)
        self.knots=np.r_[[edge[0]]*3,edge,[edge[-1]]*3]
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-4),3,extrapolate=False)
        self.k=np.nan_to_num(self.spline(rr)[:,3:-3])
        E,_=metric_profile(ref.true,rr)
        self.L=np.stack((np.sqrt(E),rr),axis=1)[:,:,None]*J/np.stack((np.hypot(1,ref.dh(r)),r),axis=1)[:,None,:]
    def spectrum(self,j,target):
        T=self.k@target
        A=np.empty((len(T),2,2));A[:,0,0]=1+T[:,0];A[:,1,1]=1+T[:,2]
        A[:,0,1]=A[:,1,0]=T[:,1]
        H=self.L.transpose(0,2,1)@A@self.L
        x,V=np.linalg.eigh(H)
        U=(V*x[:,None,:]**-.5)@V.transpose(0,2,1)
        met=core.evaluate(j,self.r,self.ref.dh(self.r))
        y,V=np.linalg.eigh(U@met['g']@U);met['lam']=y;met['v']=U@V
        return met
    def controls_positive(self,t):
        return np.min(1+(t[:,0]+t[:,2])/2-np.hypot((t[:,0]-t[:,2])/2,t[:,1]))>.35

def directions(k):
    out=[]
    for a in range(-k,k+1):
        for b in range(-k,k+1):
            out.extend(([k,a,b],[a,k,b],[a,b,k]))
    v=np.asarray(out,dtype=float)
    v[:,1]=abs(v[:,1])
    v[v[:,0]<0]*=[-1,1,-1]
    v=np.unique(v,axis=0);v/=np.linalg.norm(v,axis=1)[:,None]
    return v

def widths(P,dirs,k):
    h=ConvexHull(P).vertices;batch=P[h].copy();batch[:,1]+=.405
    caps=1.001*np.hypot(dirs[:,0],dirs[:,2])+.005*dirs[:,1]+.4
    def support(q):
        m=batch@q.T
        ix=np.argmax(m,axis=0);w=m[ix,np.arange(len(q))]
        return np.maximum(w,caps),np.where(w>caps,h[ix],-1)
    v,i=support(dirs);q=dirs*np.array([-1,1,-1]);z,j=support(q)
    c=1-1/(4*k*k);return (v+z)/c,i,j,dirs/c,q/c

def fixedside(n):
    S,N,A,_=core.shell(n)
    keep=~((S[:,1]<-.8099999999)&(np.hypot(S[:,0],S[:,2])<1-1.e-9))
    return S[keep],N[keep],A

def pole(ref,p,A):
    a,d,tx,_=p;h=ref.h(np.array([.02]))[0];u=a*d*h
    B=(1-np.cos(u))/a+tx
    dB=np.array([(a*d*h*np.sin(u)-(1-np.cos(u)))/a**2,h*np.sin(u),1,0])
    e=np.sin(1/128)
    return min(abs(B),np.sqrt(2)*A)-abs(B)*e,np.sign(B)*((abs(B)<np.sqrt(2)*A)-e)*dB

def measure(w,j,pose,t,dirs,side,cfg):
    P=j[:,0];W,_,_,_,_=widths(P,dirs,cfg['cube']);D=float(W.max());rho=cfg['ratio']*D
    m=w.spectrum(j,t);v=core.calc_values(m,rho)
    S,N,A=side
    B,_=pole(w.ref,pose,A)
    g=float(v[:,:2].max());f=float(v[:,2:].max())
    roll=core.ball_defect(P,m['N'],S,N,rho)
    gap=float(P[:,1].min()+.405-rho)
    slack=max(4*roll/rho,0.,-4*gap/rho)
    score=g+cfg['focal_cost']*max(0.,f-cfg['safe_focal'])+cfg['ball_cost']*max(0.,slack-.00005)+cfg['macro_cost']*max(0.,cfg['macro_margin']-B/D)
    return m,v,dict(gram=g,focal=f,local_ball=roll,opposite_half_clearance=gap,diameter=D,
        radius=rho,marked_lower=float(B),ratio=float(B/D),score=float(score),rank=float(m['area'].min()))

def direction(w,j,p,co,t,v,m,rep,keep,dirs,side,cfg):
    n=4+len(co);nT=t.size;tot=n+nT+5;rows=[];rhs=[]
    dd=n+nT;D=rep['diameter'];rho=rep['radius'];cols=list(w.columns(p))
    def add(F,b,slack,limit,T=None):
        F=np.atleast_2d(F);X=np.zeros((len(F),tot));X[:,:n]=F;X[:,dd]=b
        if T is not None:X[:,n:dd]=T
        if slack:X[:,dd+slack]=-1
        rows.append(X);rhs.append(np.broadcast_to(limit,len(F)).copy())
    selected=core.selected(v,w.r,w.t,keep,120)
    for k,ix in enumerate(selected):
        K=core.row_kernels(m,ix,k,rho);F=free.scatter(w,cols,ix,K)
        if k<2:
            y=np.einsum('nij,nj->ni',w.L[ix],m['v'][ix,:,1-k])
            tensor=np.stack((y[:,0]**2,2*y[:,0]*y[:,1],y[:,1]**2),axis=1)
            tensor*=((2*k-1)*m['lam'][ix,1-k])[:,None]
            A=(w.k[ix,:,None]*tensor[:,None,:]).reshape(len(ix),-1)
            add(F,0.,1,-v[ix,k],A)
        else:add(F,v[ix,k]/D,2,cfg['safe_focal']-v[ix,k])
    S,N,A=side
    F,b,sl=free.pair_grad(w,cols,j,m,S,N,rho)
    if len(sl):add(F,b*cfg['ratio'],3,.00005-sl)
    ix=np.argsort(j[:,0,1])[:100];K=np.zeros((len(ix),6,3));K[:,0,1]=-4/rho
    add(free.scatter(w,cols,ix,K),4*cfg['ratio']/rho,3,4*(.405+j[ix,0,1]-rho)/rho)
    B,der=pole(w.ref,p,A);F=np.zeros(n);F[:4]=-der/D
    add(F,B/D**2,4,B/D-cfg['macro_margin'])
    width,ii,jj,u,z=widths(j[:,0],dirs,cfg['cube']);pick=np.argsort(width)[-70:]
    F=np.zeros((len(pick),n))
    for ids,V in [(ii[pick],u[pick]),(jj[pick],z[pick])]:
        move=ids>=0;K=np.zeros((move.sum(),6,3));K[:,0]=V[move]
        if move.any():F[move]+=free.scatter(w,cols,ids[move],K)
    add(F,-1.,None,D-width[pick])
    tt=cfg['trust'];tt2=cfg['tensor_trust']
    bounds=[(-2*tt,2*tt),(-tt,tt),(-2*tt,2*tt),(-2*tt,2*tt)]+[(-tt,tt)]*len(co)+[(-tt2,tt2)]*nT+[(-.18,.18)]+[(0.,None)]*4
    obj=np.r_[np.zeros(dd),0.,1.,cfg['focal_cost'],cfg['ball_cost'],cfg['macro_cost']]
    sol=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method='highs',options={'time_limit':100})
    return sol.x[:dd] if sol.success else None,selected,sol.message

def main():
    cfgp,refp,wp,chartp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    for f,k in [(wp,'world_sha'),(chartp,'chart_sha')]:
        if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg[k]:raise ValueError(k)
    ref=core.FrozenProfile(refp,cfg['reference_parameters']);raw=np.load(wp);saved=np.load(chartp)
    chart=(Layer(len(saved['knot'])-7,int(saved['modes'])),saved['layers'])
    base=raw['base_coefficients'];pose=raw['pose'].copy();co=raw['coefficients'].copy()
    def state(grids):
        samples=[ref.bank(*g) for g in grids];r,t=(np.concatenate(a) for a in zip(*samples))
        return Caps(ref,r,t,cfg,base,chart)
    w=state([(134,152,.671),(148,168,.757),(198,216,.287)])
    t=raw['tensor_coefficients'].copy() if 'tensor_coefficients' in raw else np.zeros((w.k.shape[1],3))
    j=w.evaluate(pose,co);dirs=directions(cfg['cube']);side=fixedside(216)
    m,v,last=measure(w,j,pose,t,dirs,side,cfg);history=[];keep=[set() for _ in range(4)]
    print('RESTORED_TRUE_DOUBLE_CAP_WORLD',len(j),json.dumps(last),flush=True)
    for it in range(cfg['iterations']):
        dx,ix,msg=direction(w,j,pose,co,t,v,m,last,keep,dirs,side,cfg)
        if dx is None:print('LP_STOP',msg,flush=True);break
        done=False
        for a in range(15):
            f=.65**a;p2=pose+f*dx[:4];co2=co+f*dx[4:4+len(co)];t2=t+f*dx[4+len(co):].reshape(t.shape)
            if min(p2[:2])<=.10 or not w.controls_positive(t2):continue
            j2=w.evaluate(p2,co2);mm,vv,res=measure(w,j2,p2,t2,dirs,side,cfg)
            for k in range(4):keep[k].update(map(int,np.argpartition(vv[:,k],-15)[-15:]))
            if res['ratio']<.30015 or res['rank']<.04 or res['score']>=last['score']-2e-7:continue
            pose,co,t,j,m,v,last=p2,co2,t2,j2,mm,vv,res
            history.append(dict(**last,factor=f));done=True
            print('DOUBLE_WORLD_SPD',len(history),f,json.dumps(last),flush=True);break
        if not done and all(keep[k].issubset(set(map(int,ix[k]))) for k in range(4)):break
        np.savez_compressed(out/'double-cap-physical-world-and-orbit-tensor.npz',pose=pose,base_coefficients=base,
                            coefficients=co,tensor_coefficients=t,tensor_knots=w.knots,history=json.dumps(history))
    audit=state([(cfg['audit_radial'],cfg['audit_angles'],.472)]);J=audit.evaluate(pose,co)
    _,_,report=measure(audit,J,pose,t,dirs,fixedside(cfg['audit_angles']),cfg)
    fp=out/'double-cap-physical-world-and-orbit-tensor.npz'
    np.savez_compressed(fp,pose=pose,base_coefficients=base,coefficients=co,tensor_coefficients=t,tensor_knots=w.knots,
                        history=json.dumps(history),audit=json.dumps(report),construction_chart=cfg['chart_sha'])
    print('INDEPENDENT_DOUBLE_CAP_NUMERICAL',len(history),len(J),json.dumps(report),hashlib.sha256(fp.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    main()
