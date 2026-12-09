"""Couple a shared radial SPD field to the actual mirrored physical cap and both signed motions."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,cKDTree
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
        u=np.clip((r-.025)/.575,0.,1.);cut=1-u**3*(10-15*u+6*u*u)
        c1=-30*u*u*(1-u)**2/.575
        c2=-60*u*(1-u)*(1-2*u)/(.575**2)
        h=r*cut;hr=cut+r*c1;hrr=2*c1+r*c2
        cs=np.cos(t);sn=np.sin(t)
        self.tilt_jet=np.stack((h*cs,hr*cs,-h*sn,hrr*cs,-hr*sn,-h*cs),axis=1)
        self.h0=float(ref.h(np.array([.02]))[0])
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-4),3,extrapolate=False)
        self.k=np.nan_to_num(self.spline(rr)[:,3:-3]);self.port=PortBudget(self)
        E,_=metric_profile(ref.true,rr)
        self.L=np.stack((np.sqrt(E),rr),axis=1)[:,:,None]*J/np.stack((np.hypot(1,ref.dh(r)),r),axis=1)[:,None,:]
    def evaluate(self,p,co):
        F=super().evaluate(p[:4],co)
        phi=p[0]*p[1]*self.h0;new=phi+p[4]
        F[:,:,0]+=(np.cos(new)-np.cos(phi))*self.tilt_jet
        F[:,:,1]+=(np.sin(phi)-np.sin(new))*self.tilt_jet
        return F
    def columns(self,p):
        phi=p[0]*p[1]*self.h0;new=phi+p[4]
        for k,F in enumerate(super().columns(p[:4])):
            if k<2:
                dphi=self.h0*p[1-k]
                F[:,:,0]+=dphi*(np.sin(phi)-np.sin(new))*self.tilt_jet
                F[:,:,1]+=dphi*(np.cos(phi)-np.cos(new))*self.tilt_jet
            yield F
        F=np.zeros((len(self.r),6,3))
        F[:,:,0]=-np.sin(new)*self.tilt_jet;F[:,:,1]=-np.cos(new)*self.tilt_jet
        yield F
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


class PortBudget:
    """Necessary meridian-length budget on the complete radial metric, both hard ports fixed."""
    def __init__(self,w):
        edge=np.unique(np.r_[0.,1.,w.ref.true.breakpoints,w.knots])
        edge=edge[(edge>=0)&(edge<=1)]
        x,a=np.polynomial.legendre.leggauss(10)
        dr=np.diff(edge)/2
        self.r=(edge[:-1,None]+dr[:,None]*(1+x)).reshape(-1)
        self.weights=(dr[:,None]*a).reshape(-1)
        self.k=np.nan_to_num(w.spline(self.r)[:,3:-3])
        self.speed=np.sqrt(metric_profile(w.ref.true,self.r)[0])
        self.h=float(w.ref.h(np.array([.02]))[0]);self.t=2*np.pi*np.arange(96)/96
        self.nodes=np.unique(np.r_[self.r,np.linspace(.0001,1,2001),edge[edge>0]])
        self.E,self.Er=metric_profile(w.ref.true,self.nodes)
        self.shape=[np.nan_to_num(w.spline(self.nodes,k)[:,3:-3]) for k in (0,1,2)]
    def curvature(self,co,ix=None):
        ix=slice(None) if ix is None else ix
        C=[z[ix]@co for z in self.shape]
        u,b,w=C[0].T;ur,br,wr=C[1].T;wrr=C[2][:,2]
        H=1+w;Q=1+u-b*b/H
        Qr=ur-2*b*br/H+b*b*wr/(H*H)
        a=self.nodes[ix];root=np.sqrt(H)
        J=a*root;Jr=root+a*wr/(2*root)
        Jrr=wr/root+a*wrr/(2*root)-a*wr**2/(4*root**3)
        return -(Jrr-Jr*(self.Er[ix]/self.E[ix]+Qr/Q)/2)/(J*self.E[ix]*Q)
    def curvature_rows(self,co,rho):
        ck=self.curvature(co);ids=np.argsort(abs(ck))[-60:];z=co.astype(complex).copy()
        J=np.empty((len(ids),co.size))
        for a in range(co.size):
            z.flat[a]+=1j*1.e-20
            J[:,a]=self.curvature(z,ids).imag*1.e20
            z.flat[a]-=1j*1.e-20
        return abs(ck[ids])*rho**2,J*(np.sign(ck[ids])*rho**2)[:,None]
    def polar(self,target):
        u,v,z=(self.k@target).T;Z=1+z;vZ=v/Z
        q=np.sqrt(1+u-v*vZ)
        L=self.weights@(self.speed*q)
        chi=self.weights@(self.speed*vZ/self.r)
        b=self.weights*self.speed/(2*q)
        dL=np.stack((b@self.k,(-2*vZ*b)@self.k,(vZ**2*b)@self.k),axis=1)
        c=self.weights*self.speed/(self.r*Z)
        dchi=np.stack((np.zeros(len(target)),c@self.k,(-c*vZ)@self.k),axis=1)
        return L,chi,dL.reshape(-1),dchi.reshape(-1)
    def chord(self,pose,chi,rho):
        a,d,tx,ty,tilt=pose;phi=a*d*self.h
        B=(1-np.cos(phi))/a+tx;Y=np.sin(phi)/a+ty
        x=np.cos(self.t)-B;z=np.sin(self.t)
        chord=np.sqrt(x*x+z*z+Y*Y)
        q=self.t+chi;phi+=tilt
        ca=(np.cos(q)*(np.cos(phi)*x+Y*np.sin(phi))+z*np.sin(q))/chord
        alpha=np.arccos(np.clip(ca,-1,1));beta=np.arcsin(np.clip(abs(Y)/chord,0,1))
        # Disjoint endpoint intervals hold at the test angles only if rho*(alpha+beta)<=chord.
        valid=rho*(alpha+beta)<=chord
        cost=alpha-np.sin(alpha)+beta-np.sin(beta)
        return chord+rho*cost,cost,valid
    def rows(self,pose,t,rho,grads):
        L,chi,DL,Dchi=self.polar(t);length,cost,ok=self.chord(pose,chi,rho)
        if not ok.any():return (0.,L,chi) if not grads else ([],[],[],[])
        if not grads:return float(max(0.,(length[ok]-L).max())),float(L),float(chi)
        ix=np.flatnonzero(ok);pgrad=[]
        for j in range(5):
            q=np.zeros(5);q[j]=2.e-6
            pgrad.append((self.chord(pose+q,chi,rho)[0][ix]-self.chord(pose-q,chi,rho)[0][ix])/(2*q[j]))
        cg=(self.chord(pose,chi+2.e-6,rho)[0][ix]-self.chord(pose,chi-2.e-6,rho)[0][ix])/4.e-6
        T=cg[:,None]*Dchi-DL
        return np.stack(pgrad,axis=1),T,cost[ix],length[ix]-L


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
    a,d,tx,_,_=p;h=ref.h(np.array([.02]))[0];u=a*d*h
    B=(1-np.cos(u))/a+tx
    dB=np.array([(a*d*h*np.sin(u)-(1-np.cos(u)))/a**2,h*np.sin(u),1,0,0])
    e=np.sin(1/128)
    return min(abs(B),np.sqrt(2)*A)-abs(B)*e,np.sign(B)*((abs(B)<np.sqrt(2)*A)-e)*dB

def cross_lids(P,m,rho,rows=False):
    radial=np.linalg.norm(P[:,::2],axis=1)
    lower=np.stack((radial,-.81-P[:,1]),axis=1);tree=cKDTree(lower)
    worst=0.;items=[]
    for sig in (-1,1):
        center=P+sig*rho*m['N'];radius=np.linalg.norm(center[:,::2],axis=1)
        c=np.stack((radius,center[:,1]),axis=1)
        dist,q=tree.query(c)
        worst=max(worst,float((rho-dist).max()))
        if not rows:continue
        score=(rho**2-dist**2)/(2*rho**2)
        idx=np.flatnonzero(score>2.e-9)
        if len(idx)>120:idx=idx[np.argpartition(score[idx],-120)[-120:]]
        if not len(idx):continue
        jj=q[idx];v=lower[jj]-c[idx]
        def lift(xx,rad,v,flip):
            g=np.zeros((len(xx),3));g[:,::2]=xx[:,::2]*((flip*v[:,0])/np.maximum(rad,1.e-15))[:,None]
            g[:,1]=v[:,1]
            return g
        vi=lift(center[idx],radius[idx],v,1);vj=lift(P[jj],radial[jj],v,-1)
        T=m['T'][idx];b=np.linalg.solve(m['g'][idx],np.einsum('nij,nj->ni',T,vi)[...,None])[...,0]/m['scale'][idx]
        Ki=np.zeros((len(idx),6,3));Ki[:,0]=vi;Ki[:,1:3]=-sig*rho*b[:,:,None]*m['N'][idx,None,:]
        Kj=np.zeros_like(Ki);Kj[:,0]=vj
        cp=dist[idx]**2/rho**3+sig*np.einsum('ij,ij->i',vi,m['N'][idx])/rho**2
        items.append((idx,jj,4*Ki/rho**2,4*Kj/rho**2,4*cp,4*score[idx]))
    return worst,items

def measure(w,j,pose,t,dirs,side,cfg):
    P=j[:,0];W,_,_,_,_=widths(P,dirs,cfg['cube']);D=float(W.max());rho=cfg['ratio']*D
    m=w.spectrum(j,t);v=core.calc_values(m,rho)
    S,N,A=side
    B,_=pole(w.ref,pose,A)
    g=float(v[:,:2].max());f=float(v[:,2:].max());curv=float(rho**2*abs(w.port.curvature(t)).max())
    roll=core.ball_defect(P,m['N'],S,N,rho)
    gap=float(P[:,1].min()+.405-rho);cross,_=cross_lids(P,m,rho)
    debt,length,twist=w.port.rows(pose,t,rho,False)
    slack=max(4*roll/rho,4*cross/rho,0.,2*debt)
    score=g+cfg['focal_cost']*max(0.,f-cfg['safe_focal'],curv-.98)+cfg['ball_cost']*max(0.,slack-.00005)+cfg['macro_cost']*max(0.,cfg['macro_margin']-B/D)
    return m,v,dict(gram=g,focal=f,local_ball=roll,cross_ball_all_relative_azimuths=cross,opposite_half_clearance=gap,diameter=D,
        radius=rho,target_curvature=curv,marked_lower=float(B),ratio=float(B/D),meridian_length=length,polar_twist=twist,port_debt=debt,score=float(score),rank=float(m['area'].min()))

def direction(w,j,p,co,t,v,m,rep,keep,dirs,side,cfg):
    n=5+len(co);nT=t.size;tot=n+nT+5;rows=[];rhs=[]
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
    cur,cj=w.port.curvature_rows(t,rho)
    add(np.zeros((len(cur),n)),2*cur/D,2,.98-cur,cj)
    S,N,A=side
    F,b,sl=free.pair_grad(w,cols,j,m,S,N,rho)
    if len(sl):add(F,b*cfg['ratio'],3,.00005-sl)
    _,cross=cross_lids(j[:,0],m,rho,True)
    for ii,jj,Ki,Kj,dr,cut in cross:
        cf=free.scatter(w,cols,ii,Ki)+free.scatter(w,cols,jj,Kj)
        add(cf,dr*cfg['ratio'],3,.00005-cut)
    gp,gt,cd,sg=w.port.rows(p,t,rho,True)
    if len(sg):
        ap=np.zeros((len(sg),n));ap[:,:5]=2*gp
        add(ap,2*cd*cfg['ratio'],3,-2*sg,2*gt)
    B,der=pole(w.ref,p,A);F=np.zeros(n);F[:5]=-der/D
    add(F,B/D**2,4,B/D-cfg['macro_margin'])
    width,ii,jj,u,z=widths(j[:,0],dirs,cfg['cube']);pick=np.argsort(width)[-70:]
    F=np.zeros((len(pick),n))
    for ids,V in [(ii[pick],u[pick]),(jj[pick],z[pick])]:
        move=ids>=0;K=np.zeros((move.sum(),6,3));K[:,0]=V[move]
        if move.any():F[move]+=free.scatter(w,cols,ids[move],K)
    add(F,-1.,None,D-width[pick])
    tt=cfg['trust'];tt2=cfg['tensor_trust']
    bounds=[(-2*tt,2*tt),(-tt,tt),(-2*tt,2*tt),(-2*tt,2*tt),(-.04,.04)]+[(-tt,tt)]*len(co)+[(-tt2,tt2)]*nT+[(-.18,.18)]+[(0.,None)]*4
    obj=np.r_[np.zeros(dd),0.,1.,cfg['focal_cost'],cfg['ball_cost'],cfg['macro_cost']]
    sol=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method='highs',options={'time_limit':100})
    return sol.x[:dd] if sol.success else None,selected,sol.message

def main():
    cfgp,refp,wp,chartp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    for f,k in [(wp,'world_sha'),(chartp,'chart_sha')]:
        if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg[k]:raise ValueError(k)
    ref=core.FrozenProfile(refp,cfg['reference_parameters']);raw=np.load(wp);saved=np.load(chartp)
    chart=(Layer(len(saved['knot'])-7,int(saved['modes'])),saved['layers'])
    enriched='base_coefficients' in raw
    base=raw['base_coefficients'] if enriched else raw['coefficients']
    pose=raw['pose'].copy()
    co=raw['coefficients'].copy() if enriched else None
    if len(pose)==4:pose=np.r_[pose,0.]
    def state(grids):
        samples=[ref.bank(*g) for g in grids]
        samples.append((np.array([182/256,23/64,39/64,39/64]),np.array([np.pi,np.pi,6*np.pi/32,54*np.pi/32])))
        r,t=(np.concatenate(a) for a in zip(*samples))
        return Caps(ref,r,t,cfg,base,chart)
    w=state([(134,152,.671),(148,168,.757),(198,216,.287)])
    if co is None:co=np.zeros(len(w.soft))
    t=raw['tensor_coefficients'].copy() if 'tensor_coefficients' in raw else np.zeros((w.k.shape[1],3))
    j=w.evaluate(pose,co);dirs=directions(cfg['cube']);side=fixedside(216)
    m,v,last=measure(w,j,pose,t,dirs,side,cfg);history=[];start=time.monotonic();keep=[set(range(len(j)-4,len(j))) for _ in range(4)]
    print('RESTORED_TRUE_DOUBLE_CAP_WORLD',len(j),json.dumps(last),flush=True)
    for it in range(cfg['iterations']):
        if time.monotonic()-start>cfg['direction_seconds']:
            print('RESERVE_TIME_FOR_INDEPENDENT_RETURN',len(history),flush=True);break
        dx,ix,msg=direction(w,j,pose,co,t,v,m,last,keep,dirs,side,cfg)
        if dx is None:print('LP_STOP',msg,flush=True);break
        done=False
        for a in range(15):
            f=.65**a;p2=pose+f*dx[:5];co2=co+f*dx[5:5+len(co)];t2=t+f*dx[5+len(co):].reshape(t.shape)
            if min(p2[:2])<=.10 or not w.controls_positive(t2):continue
            j2=w.evaluate(p2,co2);mm,vv,res=measure(w,j2,p2,t2,dirs,side,cfg)
            for k in range(4):keep[k].update(map(int,np.argpartition(vv[:,k],-15)[-15:]))
            if res['ratio']<min(.30015,last['ratio'])-1.e-10 or res['rank']<.04 or res['opposite_half_clearance']+res['radius']<.003 or res['score']>=last['score']-2e-7:continue
            pose,co,t,j,m,v,last=p2,co2,t2,j2,mm,vv,res
            history.append(dict(**last,factor=f));done=True
            print('DOUBLE_WORLD_SPD',len(history),f,json.dumps(last),flush=True);break
        if not done and all(keep[k].issubset(set(map(int,ix[k]))) for k in range(4)):break
        np.savez_compressed(out/'double-cap-physical-world-and-orbit-tensor.npz',pose=pose,base_coefficients=base,
                            coefficients=co,tensor_coefficients=t,tensor_knots=w.knots,history=json.dumps(history))
    audit=state([(cfg['audit_radial'],cfg['audit_angles'],.472)]);J=audit.evaluate(pose,co)
    _,_,report=measure(audit,J,pose,t,dirs,fixedside(cfg['audit_angles']),cfg)
    report['original_focal_witness_repriced']=float(report['radius']*abs(core.evaluate(J[-4:-3],audit.r[-4:-3],ref.dh(audit.r[-4:-3]))['curv']).max())
    R,keys=np.unique(audit.r[:-4],return_inverse=True)
    density=.5*J[:,0,0]**2*np.cross(J[:,2],J[:,1])[:,0]
    by_radius=np.bincount(keys,weights=density[:-4])/np.bincount(keys)
    a,d,tx,ty,tau=pose;h=audit.h0;angle=a*d*h
    B=(1-np.cos(angle))/a+tx;tilt=angle+tau;r0=.02
    polar=np.pi*np.sin(tilt)*(.5*B**2*r0**2+.125*np.cos(tilt)**2*r0**4)
    if R[0]!=r0 or R[-1]!=1:raise ValueError('moment audit must include both fixed boundaries')
    report['signed_horizontal_volume_moment_numerical']=float(polar+2*np.pi*np.trapezoid(by_radius,R))
    fp=out/'double-cap-physical-world-and-orbit-tensor.npz'
    np.savez_compressed(fp,pose=pose,base_coefficients=base,coefficients=co,tensor_coefficients=t,tensor_knots=w.knots,
                        history=json.dumps(history),audit=json.dumps(report),construction_chart=cfg['chart_sha'])
    print('INDEPENDENT_DOUBLE_CAP_NUMERICAL',len(history),len(J),json.dumps(report),hashlib.sha256(fp.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    main()
