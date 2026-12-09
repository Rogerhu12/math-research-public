"""Continue the actual 32-step world with its measured material marks and its own diameter."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
from r940_price_all_material_marks_of_the_first_finite_high_excess_annulus import align, compensated_rotation


def shift_function(ref,r):
    h,w,ww=ref.h(r),ref.dh(r),ref.ddh(r)
    q=(1-r+h)/ref.den
    s=np.clip((q-.003)/.994,0.,1.)
    d1=30*s**2*(1-s)**2
    d2=60*s*(1-s)*(1-2*s)
    sp=(w-1)/(ref.den*.994)
    spp=ww/(ref.den*.994)
    zero=np.zeros(len(r))
    return np.stack((s**3*(10-15*s+6*s*s),d1*sp,zero,d2*sp**2+d1*spp,zero,zero),axis=1)


class World:
    def __init__(self,ref,r,t,cfg):
        self.ref,self.r,self.t=ref,r,t
        self.soft=core.make_columns(ref,r,t,cfg['radial_spans'],cfg['angular_modes'])
        self.shift=shift_function(ref,r)
        self.ids=np.arange(len(r))

    def evaluate(self,p,co):
        j=core.bending(self.ref,self.r,self.t,p[0],p[1])
        j[:,:,0]+=self.shift*p[2]
        j[:,:,1]+=self.shift*p[3]
        return j+core.delta(j,self.soft,co)

    def columns(self,p):
        ni=self.ids
        for k in range(2):
            a,d=p[:2].astype(complex)
            if k==0:a+=1j*1.e-20
            else:d+=1j*1.e-20
            yield core.bending(self.ref,self.r,self.t,a,d).imag*1.e20
        for axis in (0,1):
            z=np.zeros((len(ni),6,3))
            z[:,:,axis]=self.shift
            yield z


class Marks:
    def __init__(self,ref,raw,cfg):
        self.moving=raw['moving']
        m=self.moving
        self.alpha=float(raw['phase'])
        self.weights=raw['w']
        self.X=raw['X'].copy();self.Y=raw['Y'].copy()
        self.half=compensated_rotation(self.alpha)
        self.left=World(ref,raw['r'][m],raw['t'][m],cfg)
        self.right=World(ref,raw['r'][m],raw['t'][m]+self.alpha,cfg)

    def value(self,p,co,grad=False):
        m=self.moving;w=self.weights
        self.X[m]=self.left.evaluate(p,co)[:,0]
        self.Y[m]=self.right.evaluate(p,co)[:,0]@self.half
        e,_,R,b=align(self.X,self.Y,w)
        W=np.sqrt(max(e,1.e-16))
        if not grad:return W
        force=w[m,None]*(self.Y[m]-self.X[m]@R-b)/W
        f0=-force@R.T;f1=force@self.half.T
        def deriv(side,f):
            columns=list(side.columns(p));K=np.zeros((len(f),6,3));K[:,0]=f
            pose=[np.sum(j[:,0]*f) for j in columns]
            return np.r_[pose,core.scatter(side.soft,side.ids,K).sum(axis=0)]
        return W,deriv(self.left,f0)+deriv(self.right,f1)


def diameter_feet(P):
    h=ConvexHull(P).vertices
    top,i,j=-1.,0,0
    for start in range(0,len(h),260):
        mat=cdist(P[h[start:start+260]],P[h])
        a,b=np.unravel_index(np.argmax(mat),mat.shape)
        if mat[a,b]>top:top,i,j=mat[a,b],h[start+a],h[b]
    s=np.hypot(P[:,0],P[:,2]);dz1=P[:,1]+.4;dz2=P[:,1]+.41
    dz=np.where(abs(dz1)>abs(dz2),dz1,dz2)
    ell=np.hypot(1.001+s,dz)
    fixed=.8+np.hypot(2.002,.01)
    return max(float(top),float(.4+ell.max()),fixed),(float(top),int(i),int(j),s,dz,ell)


def measure(world,j,pose,co,marks,shell,normals,cfg):
    D,feet=diameter_feet(j[:,0]);rho=cfg['ratio']*D
    metric=core.evaluate(j,world.r,world.ref.dh(world.r))
    values=core.calc_values(metric,rho)
    W=marks.value(pose,co)
    g=values[:,:2].max();fk=values[:,2:].max()
    bf=core.ball_defect(j[:,0],metric['N'],shell,normals,rho)
    fm=max(0.,fk-cfg['safe_focal'])
    bm=max(0.,4*bf/rho-.00008)
    mm=max(0.,cfg['macro_margin']-W/D)
    score=g+cfg['focal_cost']*fm+cfg['ball_cost']*bm+cfg['macro_cost']*mm
    report=dict(gram=float(g),focal=float(fk),ball=float(bf),diameter=float(D),radius=float(rho),
                marked_lower=float(W),ratio=float(W/D),rank=float(metric['area'].min()),score=float(score))
    return metric,values,feet,report


def scatter(w,cols,ix,K):
    return np.column_stack([*[np.einsum('nki,nki->n',K,c[ix]) for c in cols],
                            core.scatter(w.soft,ix,K)])


def pair_grad(w,cols,j,met,S,nn,rho):
    P=j[:,0]
    X,N,items=core.ball_rows(P,met,S,nn,rho,180)
    if not items:return [],[],[]
    i=np.array([n[0] for n in items]);j0=np.array([n[1] for n in items])
    sig=np.array([n[2] for n in items]);v=np.array([n[3] for n in items])
    vv=X[j0]-X[i]-rho*sig[:,None]*N[i]
    def at(ids,K):
        move=ids<len(P)
        A=np.zeros((len(ids),len(cols)+len(w.soft)))
        if np.any(move):A[move]=scatter(w,cols,ids[move],K[move])
        return A
    K=np.zeros((len(i),6,3));K[:,0]=vv/rho
    move=i<len(P);ii=i[move]
    T=met['T'][ii];dot=np.einsum('nij,nj->ni',T,vv[move])
    b=np.linalg.solve(met['g'][ii],dot[...,None])[...,0]/met['scale'][ii]
    K[move,1:3]=-sig[move,None,None]*b[:,:,None]*met['N'][ii,None,:]
    A=at(i,K);K[:]=0;K[:,0]=-vv/rho
    A+=at(j0,K)
    # For c=rho^-1 (rho^2-|d-sigma rho N|^2)/(2 rho), c_rho=|d|^2/rho^3-sigma d.N/rho^2.
    d=X[j0]-X[i]
    cprime=np.sum(d*d,axis=1)/rho**3-sig*np.einsum('ij,ij->i',d,N[i])/rho**2
    return 4*A/rho,4*cprime,4*v/rho

def propose(world,j,pose,co,marks,met,vals,feet,info,remember,S,nn,cfg):
    D,rho=info['diameter'],info['radius']
    cols=list(world.columns(pose));n=4+len(world.soft)
    # Variables after real field: dD, metric epigraph, focal debt, ball debt, material debt.
    rows=[];rhs=[]
    def add(A,dd,slack,limit):
        A=np.atleast_2d(A)
        M=np.zeros((len(A),n+5));M[:,:n]=A;M[:,n]=dd
        if slack is not None:M[:,n+slack]=-1.
        rows.append(M);rhs.append(np.broadcast_to(limit,(len(A),)).copy())
    selected=core.selected(vals,world.r,world.t,remember,120)
    for k,ix in enumerate(selected):
        K=core.row_kernels(met,ix,k,rho)
        A=scatter(world,cols,ix,K)
        if k<2:add(A,0.,1,-vals[ix,k])
        else:add(A,vals[ix,k]/D,2,cfg['safe_focal']-vals[ix,k])
    bp,bd,bb=pair_grad(world,cols,j,met,S,nn,rho)
    if len(bb):add(bp,bd*cfg['ratio'],3,.00008-bb)
    W,dW=marks.value(pose,co,True)
    add(-dW/D,W/(D*D),4,W/D-cfg['macro_margin'])
    top,i,k,s,dz,ell=feet
    P=j[:,0]
    K=np.zeros((2,6,3));K[0,0]=(P[i]-P[k])/max(top,1.e-12);K[1,0]=-K[0,0]
    add(scatter(world,cols,np.array([i,k]),K).sum(axis=0),-1.,None,D-top)
    ix=np.argpartition(ell,-80)[-80:]
    K=np.zeros((len(ix),6,3))
    for ax in (0,2):
        K[:,0,ax]=(1.001+s[ix])*P[ix,ax]/np.maximum(s[ix],1.e-12)/ell[ix]
    K[:,0,1]=dz[ix]/ell[ix]
    add(scatter(world,cols,ix,K),-1.,None,D-.4-ell[ix])
    add(np.zeros(n),-1.,None,D-(.8+np.hypot(2.002,.01)))
    tt=cfg['trust']
    bounds=[(-tt*2,tt*2),(-tt,tt),(-tt*2,tt*2),(-tt*2,tt*2)]+[(-tt,tt)]*len(co)
    bounds += [(-.12,.12)]+[(0.,None)]*4
    obj=np.r_[np.zeros(n),0.,1.,cfg['focal_cost'],cfg['ball_cost'],cfg['macro_cost']]
    fit=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bounds,method='highs',
                options=dict(time_limit=100.))
    if not fit.success:return None,selected,fit.message
    return fit.x[:n],selected,fit.message


def main():
    cfg_file,ref_file,old_file,marks_file,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfg_file.read_text());out.mkdir(exist_ok=True)
    for key,path in [('world_sha',old_file),('marks_sha',marks_file)]:
        if hashlib.sha256(path.read_bytes()).hexdigest()!=cfg[key]:raise ValueError('unexpected '+key)
    raw=np.load(old_file);ref=core.FrozenProfile(ref_file,cfg['reference_parameters'])
    marks=Marks(ref,np.load(marks_file),cfg)
    pose=np.array([float(raw['turn']),float(raw['vertical_scale']),0.,0.])
    co=raw['coefficients'].copy()
    r,t=ref.bank(cfg['radial'],cfg['angles'],cfg['shift']);world=World(ref,r,t,cfg)
    S,nn,_,_=core.shell(cfg['angles'])
    j=world.evaluate(pose,co)
    met,values,feet,last=measure(world,j,pose,co,marks,S,nn,cfg)
    print('RESTORED_TRUE_32_WITH_OWN_DIAMETER',len(r),json.dumps(last),flush=True)
    remember=[set() for _ in range(4)];history=[]
    for iteration in range(cfg['iterations']):
        dx,ix,msg=propose(world,j,pose,co,marks,met,values,feet,last,remember,S,nn,cfg)
        if dx is None:
            print('PROPOSAL_STOP',msg,flush=True);break
        accepted=False
        for shift in range(12):
            scale=.7**shift
            p2=pose+scale*dx[:4];c2=co+scale*dx[4:]
            if p2[0]<=.1 or p2[1]<=.1:continue
            j2=world.evaluate(p2,c2)
            mt,vf,ft,trial=measure(world,j2,p2,c2,marks,S,nn,cfg)
            for col in range(4):
                ids=np.argpartition(vf[:,col],-8)[-8:]
                remember[col].update(map(int,ids))
            if trial['rank']<.05 or trial['score']>=last['score']-8.e-7:continue
            j,pose,co,met,values,feet,last=j2,p2,c2,mt,vf,ft,trial
            history.append(dict(step=scale,pose=pose.tolist(),**last))
            print('TRUE_WORLD_AND_END_POSE',len(history),scale,pose.tolist(),json.dumps(last),flush=True)
            np.savez_compressed(out/'free-pose-outward-world-at-its-own-diameter.npz',pose=pose,
                                coefficients=co,history=json.dumps(history))
            accepted=True;break
        if not accepted and all(remember[c].issubset(set(map(int,ix[c]))) for c in range(4)):
            print('NO_ACCEPTED_STEP_ON_CURRENT_BANK',len(history),flush=True);break
    r,t=ref.bank(cfg['audit_radial'],cfg['audit_angles'],.759);audit=World(ref,r,t,cfg)
    S,nn,_,_=core.shell(cfg['audit_angles'])
    _,_,_,rr=measure(audit,audit.evaluate(pose,co),pose,co,marks,S,nn,cfg)
    path=out/'free-pose-outward-world-at-its-own-diameter.npz'
    np.savez_compressed(path,pose=pose,coefficients=co,history=json.dumps(history),audit=json.dumps(rr))
    print('INDEPENDENT_COMPLETE_NEW_INPUT',len(history),len(r),json.dumps(rr),hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main()
