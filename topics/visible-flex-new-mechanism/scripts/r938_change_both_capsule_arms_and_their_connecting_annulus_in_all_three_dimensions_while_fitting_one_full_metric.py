"""Jointly change three-dimensional elbow surfaces, material maps and a single metric throughout a closed movie."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist

import r938_roll_two_rigid_capped_elbows_about_their_common_axis_and_measure_the_entire_connecting_annulus as parent

MODES=[(j,k,si) for j in range(4) for k,si in [(0,False),(1,False),(1,True),(2,False),(2,True)]]
NP=len(MODES)
WINDOW=Polynomial([1,0,-1])**3
POLYS=[WINDOW*Polynomial([0,1])**j for j in range(4)]
DIRS=np.stack([np.cos(np.arange(8)*np.pi/8),np.sin(np.arange(8)*np.pi/8)],axis=1)


def phase(p,s,u,t):
    half=p['cut']-.015
    f,fp,fpp=parent.smoother((s+half)/(2*half))
    m,mp,mpp=parent.smoother((s+p['d']/2)/p['d'])
    outside=abs(s)>=half
    fp[outside]=0;fpp[outside]=0
    off=abs(s)>=p['d']/2
    mp[off]=0;mpp[off]=0
    v=u+np.pi*t*(f-m)
    vs=np.pi*t*(fp/(2*half)-mp/p['d'])
    vss=np.pi*t*(fpp/(2*half)**2-mpp/p['d']**2)
    x,a,b,aa,ab,bb=parent.jets(p,s,v,t)
    return [x,a+b*vs[:,None],b,aa+2*ab*vs[:,None]+bb*vs[:,None]**2+b*vss[:,None],ab+bb*vs[:,None],bb]


def basis(p,s,u):
    half=p['cut']-.015
    x=s/half
    active=abs(x)<1
    rad=[[P.deriv(j)(np.clip(x,-1,1))*active/half**j for P in POLYS] for j in range(3)]
    def one(i,h):
        return np.column_stack([rad[i][j]*np.cos(k*u+(h-int(si))*np.pi/2)*k**h for j,k,si in MODES])
    return [one(0,0),one(1,0),one(0,1),one(2,0),one(1,1),one(0,2)]


def time_fields(t):
    return np.array([1-t,t,4*t*(1-t)])


def material_shape(p,s,u,t,field,with_jac=False,want_world=False):
    N=len(s)
    tf=time_fields(t);cc=np.einsum('i,ijk->jk',tf,field);W=cc[:,:3]
    B=basis(p,s,u)
    a=[b@cc[:,3] for b in B];v=[b@cc[:,4] for b in B]
    a[0]+=s;v[0]+=u;a[1]+=1;v[2]+=1
    if want_world:
        for i in range(6):
            a[i]=[s,np.ones(N),np.zeros(N),np.zeros(N),np.zeros(N),np.zeros(N)][i]
            v[i]=[u,np.zeros(N),np.ones(N),np.zeros(N),np.zeros(N),np.zeros(N)][i]
    J=a[1]*v[2]-a[2]*v[1]
    if np.min(J)<.15 or np.max(abs(a[0]))>=p['poles']:
        raise ValueError('fold in full material chart')
    V=basis(p,a[0],v[0])
    Y=[y+q@W for y,q in zip(phase(p,a[0],v[0],t),V)]
    X,Ys,Yu,Yss,Ysu,Yuu=Y
    j=lambda w:w[:,None]
    def first(i):
        return Ys*j(a[i])+Yu*j(v[i])
    def second(i,k,m):
        return Yss*j(a[i]*a[k])+Ysu*j(a[i]*v[k]+a[k]*v[i])+Yuu*j(v[i]*v[k])+Ys*j(a[m])+Yu*j(v[m])
    jets=[X,first(1),first(2),second(1,1,3),second(1,2,4),second(2,2,5)]
    if not with_jac:
        return jets,J
    # The five physical or material components at each Fourier-polynomial mode.
    # True world at identical material points is varied in all three spatial directions.
    def tangent_derivative(i):
        col=np.zeros((N,3,NP,5))
        dx=V[1]*j(a[i])+V[2]*j(v[i])
        for d in range(3):
            col[:,d,:,d]=dx
        for comp,U0,U1,U2 in [(3,Ys,Yss,Ysu),(4,Yu,Ysu,Yuu)]:
            col[:,:,:,comp]=(U1*j(a[i])+U2*j(v[i]))[:,:,None]*B[0][:,None,:]+U0[:,:,None]*B[i][:,None,:]
        return (col[:,:,None,:,:]*tf[None,None,:,None,None]).reshape(N,3,-1)
    return jets,J,[tangent_derivative(1),tangent_derivative(2)]


def forms(j):
    X,a,b,aa,ab,bb=j
    dot=lambda v,w:np.einsum('ni,ni->n',v,w)
    n=np.cross(a,b);n/=np.linalg.norm(n,axis=1)[:,None]
    I=np.stack([dot(a,a),dot(a,b),dot(b,b)],axis=-1)
    II=np.stack([dot(n,aa),dot(n,ab),dot(n,bb)],axis=-1)
    return I,II,n


def grid(p,ns,nu,shift):
    s=(np.arange(ns)+.5+shift*.21)*2*p['poles']/ns-p['poles']
    s=np.unique(np.r_[s,0,p['d']/2,-p['d']/2, p['d']/2+np.array([.1,.5,.9])*parent.E*p['length']])
    u=(np.arange(nu)+.15+shift)*2*np.pi/nu
    A,B=np.meshgrid(s,u,indexing='ij')
    return A.ravel(),B.ravel()


def measure(p,field,layout,ref_times,work=False):
    ns,nu,nt,shift=layout;s,u=grid(p,ns,nu,shift);N=len(s)
    times=np.linspace(0,1,nt);cache={}
    for t in sorted(set(np.r_[times,ref_times])):
        out=material_shape(p,s,u,t,field,with_jac=work)
        I,II,n= forms(out[0]);X=out[0][0]
        dI=None
        if work:
            A,B=out[0][1:3];dA,dB=out[2]
            con=lambda a,b:np.einsum('ni,nic->nc',a,b)
            dI=np.stack([2*con(A,dA),con(A,dB)+con(B,dA),2*con(B,dB)],axis=1)
        cache[t]=dict(I=I,II=II,X=X,n=n,J=out[1],dI=dI)
    g=np.mean([cache[t]['I'] for t in ref_times],axis=0)
    g00,g01,g11=g.T;step=(g11-g01*g01/g00)**-.5
    w1=step[:,None]*DIRS[:,1]
    w0=DIRS[:,0]/np.sqrt(g00)[:,None]-(g01/g00)[:,None]*w1
    H=np.stack([w0*w0,2*w0*w1,w1*w1],axis=2)
    if work:
        dg=np.mean([cache[t]['dI'] for t in ref_times],axis=0)
        gcols=np.einsum('npi,nic->npc',H,dg)
    vals=[];rows=[];allg=[];curv=[];balls=[];dmax=[];jac=[];low=[]
    for t in times:
        q=cache[t];I=q['I'];X=q['X'];n=q['n']
        k=parent.profiles.eigen(q['II'],I);ge=parent.profiles.eigen(I,g)
        allg.append(max(abs(ge[0]-1).max(),abs(ge[1]-1).max()))
        low.append(ge[0].min());curv.append(max(abs(k[0]).max(),abs(k[1]).max()));jac.append(q['J'].min())
        # Both physical endpoints always belong to the same world as the material sampling.
        true_pole=parent.jets(p,np.array([-p['poles'],p['poles']]),np.zeros(2),t)[0]
        off= X if len(X)<2000 else X[::max(1,len(X)//1800)]
        dmax.append(float(np.max(pdist(np.vstack([off,true_pole])))))
        tree=cKDTree(X);r=p['D0_upper']*.1
        for sig in [-1,1]:
            dist,ii=tree.query(X+sig*r*n,k=2)
            d=np.where(ii[:,0]==np.arange(N),dist[:,1],dist[:,0])
            balls.append(float(r-d.min()))
        if work:
            val=np.einsum('npi,ni->np',H,I)-1
            C=np.einsum('npi,nic->npc',H,q['dI'])-(1+val)[:,:,None]*gcols
            # Force every material region and both signs into the read.
            pick=np.unique(np.r_[np.argsort(abs(val).ravel())[-1100:],np.arange(0,val.size,max(1,val.size//310))])
            rows.append(C.reshape(-1,C.shape[-1])[pick])
            vals.append(val.ravel()[pick])
    met=dict(error=max(allg),smallest=min(low),curvature=max(curv),ball=max(balls),jac=min(jac),
             D0=dmax[0],max_D=max(dmax),errors=allg,curvatures=curv,balls=balls)
    return (met,np.concatenate(rows),np.concatenate(vals)) if work else met


def world_guards(p,field,layout,cfg):
    ns,nu,nt,shift=layout;s,u=grid(p,ns,nu,shift)
    r=.1*p['D0_upper'];bound=cfg['linear_k'];mat=[];rhs=[]
    for t in np.linspace(0,1,nt):
        tf=time_fields(t)
        J,_=material_shape(p,s,u,t,field,want_world=True)
        I,II,n=forms(J);X,A,B,AA,AB,BB=J
        bas=basis(p,s,u);b0,bs,bu,bss,bsu,buu=bas
        i0,i1,i2=I.T;det=i0*i2-i1*i1
        h1=(i2-i1*i1/i0)**-.5
        def lift(P):
            out=np.zeros((len(P),3,NP,5))
            out[:,:,:,:3]=tf[None,:,None,None]*P[:,None,:,:]
            return out.reshape(len(P),-1)
        def coeff(V):
            a=np.einsum('ni,ni->n',V,A);b=np.einsum('ni,ni->n',V,B)
            return (i2*a-i1*b)/det,(i0*b-i1*a)/det
        for ca,sa in DIRS[::2]:
            y=h1*sa;x=ca/np.sqrt(i0)-i1/i0*y
            Q=x[:,None]**2*AA+2*(x*y)[:,None]*AB+y[:,None]**2*BB
            H=x[:,None]*A+y[:,None]*B;c0,c1=coeff(Q)
            F=x[:,None]**2*bss+2*(x*y)[:,None]*bsu+y[:,None]**2*buu-c0[:,None]*bs-c1[:,None]*bu
            U=x[:,None]*bs+y[:,None]*bu
            kval=np.einsum('ni,ni->n',Q,n)
            for sign in [-1,1]:
                left=sign*F[:,:,None]*n[:,None,:]-2*bound*U[:,:,None]*H[:,None,:]
                rem=bound-sign*kval
                ix=np.argsort(rem)[:min(100,len(rem))]
                mat.append(lift(left[ix]));rhs.append(rem[ix])
        tree=cKDTree(X)
        for sign in [-1,1]:
            _,ix=tree.query(X+sign*r*n,k=10)
            D=X[ix]-X[:,None,:]
            d2=np.sum(D*D,axis=-1)
            val=np.where(d2>.0009,2*sign*r*np.einsum('nki,ni->nk',D,n)/np.maximum(d2,1e-40)-1,-1e3)
            k=np.argmax(val,axis=1);idx=ix[np.arange(len(X)),k];adv=X[idx]-X
            d2=np.sum(adv*adv,axis=1);c0,c1=coeff(adv)
            diff=b0[idx]-b0
            grad=2*sign*r*((diff-c0[:,None]*bs-c1[:,None]*bu)[:,:,None]*n[:,None,:])-2*diff[:,:,None]*adv[:,None,:]
            tol=cfg['linear_ball_relative']
            rem=(1+tol)*d2-2*sign*r*np.einsum('ni,ni->n',adv,n)
            valid=np.flatnonzero(d2>.0009)
            ix=valid[np.argsort(rem[valid]/d2[valid])[:min(165,len(valid))]]
            mat.append(lift(grad[ix]/d2[ix,None,None]));rhs.append(rem[ix]/d2[ix])
    return np.vstack(mat),np.concatenate(rhs)


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    p=parent.geometry_budget(*cfg['parameters']);parent.prepare(p)
    ref=np.linspace(0,1,5)
    field=np.zeros((3,NP,5))
    hist=[];best=measure(p,field,cfg['check'],ref)
    initial=best.copy();print('ELBOW_SPREAD_INITIAL',json.dumps(best),flush=True)
    for i in range(cfg['directions']):
        met,C,y=measure(p,field,cfg['work'],ref,True)
        physical,room=world_guards(p,field,cfg['guard_grid'],cfg)
        count=C.shape[1]; obj=np.r_[np.zeros(count),1.]
        inds=np.argsort(abs(y))[-min(6500,len(y)):]
        C=C[inds];y=y[inds]
        mat=np.block([[C,-np.ones((len(y),1))],[-C,-np.ones((len(y),1))]])
        limits=np.tile([cfg['spatial_step']]*3+[cfg['radial_label_step'],cfg['angular_label_step']],3*NP)
        # Each physical and tag step has its own actual units; all reference phases also enter dg.
        constraints=np.vstack([mat,np.column_stack([physical,np.zeros(len(room))])])
        r=linprog(obj,A_ub=constraints,b_ub=np.r_[-y,y,room],bounds=[(-q,q) for q in limits]+[(0,None)],method='highs')
        if not r.success:raise ValueError(r.message)
        direction=r.x[:-1].reshape(field.shape)
        trials=[];win=None
        for scale in cfg['amplitudes']:
            candidate=field+scale*direction
            try:
                q=measure(p,candidate,cfg['check'],ref)
                permissible=(q['error']<best['error']-1e-6 and q['curvature']<=cfg['k_guard'] and q['ball']<=cfg['ball_guard']
                          and q['D0']<=p['material_lower']/.3 and q['jac']>.20)
                trials.append(dict(scale=scale,error=q['error'],curvature=q['curvature'],ball=q['ball'],D0=q['D0'],jac=q['jac'],admissible=bool(permissible)))
                if permissible and (win is None or q['error']<win[0]['error']):win=(q,candidate,scale)
            except ValueError as e:
                trials.append(dict(scale=scale,error=str(e)))
        if win:
            best,field,scale=win
        else:
            scale=0.
        hist.append(dict(index=i,linear=float(r.fun),selected=scale,trials=trials))
        np.savez_compressed(out/'partial_elbow_controls.npz',field=field,reference_times=ref)
        (out/'partial_elbow_directions.json').write_text(json.dumps(hist,indent=2)+'\n')
        print('ELBOW_WORLD_STEP',json.dumps(hist[-1]),flush=True)
        if win is None:break
    held=[measure(p,field,lay,ref) for lay in cfg['held']]
    np.savez_compressed(out/'elbow_world_charts_metric_reference.npz',field=field,controls=p['parameters'],reference_times=ref)
    world=float(abs(field[:,:,:3]).max());moves=[]
    for t in np.linspace(0,1,7):
        s,u=grid(p,67,43,.19)
        a=material_shape(p,s,u,t,field,want_world=True)[0][0]
        b=phase(p,s,u,t)[0]
        moves.append(np.max(np.linalg.norm(a-b,axis=1)))
    doc=dict(initial=initial,selected=best,history=hist,held=held,max_spatial_coefficient=world,
          maximum_real_world_movements=moves,common_metric='Arithmetic mean of the five entire corrected smooth material Gram fields, identical at every time.',
          fixed_complete_caps=True)
    (out/'summary.json').write_text(json.dumps(doc,indent=2)+'\n')
    print('ELBOW_HELD',json.dumps(held),'REAL_MOVEMENTS',moves,flush=True)
if __name__=='__main__':main()
