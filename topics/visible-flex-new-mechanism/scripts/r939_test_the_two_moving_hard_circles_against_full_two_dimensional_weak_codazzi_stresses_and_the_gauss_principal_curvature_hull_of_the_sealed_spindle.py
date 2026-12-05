"""Test the hard second-form traces by two periodic Codazzi fields and the exact pointwise convex hull under a fixed Gauss curvature and principal bound."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import minimize

import r939_fit_three_relative_second_forms_on_the_entire_actual_spindle_metric_with_its_two_moving_rim_frames_and_reconstruct_a_single_cartesian_annulus as form

TAU=form.TAU;arc=form.arc;g=form.g;sp=form.sp;diag=form.diag


def radial(x,knots,d=0):
    k=np.r_[[0.]*3,knots,[1.]*3]
    return BSpline(k,np.eye(len(k)-4),3)(x,d)


def trapezoid(x):
    t=np.diff(x)/2
    return np.r_[t[0],t[1:]+t[:-1],t[-1]]


def symmetric(x):
    return np.stack((x[:,0],x[:,1],x[:,1],x[:,2]),axis=1).reshape(-1,2,2)


class Tests:
    def __init__(self,W,x,u,knots,n,limit):
        if min(x)>0 or max(x)<1:raise ValueError('both true material rims are required')
        inside=(x>=0.)&(x<=1.);x=x[inside];W=W[:,inside]
        assert x[0]==0 and x[-1]==1 and np.all(np.diff(x)>0)
        self.x=x;self.u=u
        R,Rx=radial(x,knots),radial(x,knots,1);U,Uu=form.angle(u,n),form.angle(u,n,1)
        self.edge=tuple(sparse.kron(sp(R[[j]]),sp(U),format='csr') for j in (0,-1))
        B=sparse.kron(sp(R),sp(U),format='csr');Bx=sparse.kron(sp(Rx),sp(U),format='csr');Bu=sparse.kron(sp(R),sp(Uu),format='csr')
        F=form.flatten(W);ga=F['ga'];G=F['G'];II=F['II'].T
        self.bound=limit;K=F['det']/np.linalg.det(G);L=np.linalg.cholesky(G)
        if np.max(abs(K))>limit**2+1.e-7:raise ArithmeticError('the reference itself exceeds the assumed Gauss bound')
        self.K=K;self.p=(limit+K/limit)/2;self.v=(limit-K/limit)/2
        # On a positive terminal strip the branch is inherited from the
        # actual upper cap. The sampled connectivity audit is reported separately.
        pos=np.min(K.reshape(len(x),-1),axis=1)>1.e-6
        ok=np.logical_and.accumulate(pos[::-1])[::-1]
        self.cap=np.repeat(ok,len(u))
        self.sign=np.sign(np.trace(np.linalg.solve(G,symmetric(II)),axis1=1,axis2=2))
        self.w=np.repeat(trapezoid(x),len(u))*TAU/len(u)
        self.PsiSize=B.shape[1]*2
        both=lambda a,b:sparse.hstack((a,b),format='csr')
        # Boundary = integral(A*h_xx+B*h_xu+C*h_uu), with the coordinate
        # measure dx du. Moving the unknown to h-h0 eliminates the numerical
        # cancellation of the reference at zero boundary deformation.
        A=both(-Bu-diag(ga[1,0])@B,-diag(ga[2,0])@B)
        M=both(Bx+diag(ga[0,0]-ga[1,1])@B,-Bu+diag(ga[1,0]-ga[2,1])@B)
        C=both(diag(ga[0,1])@B,Bx+diag(ga[1,1])@B)
        self.old=A.T@(self.w*II[:,0])+M.T@(self.w*II[:,1])+C.T@(self.w*II[:,2])
        # Frobenius contraction uses T_xu=M/2, so a=trace(L.T T L),
        # b=(Q_00-Q_11,2Q_01). This absorbs the coordinate metric exactly.
        l,m,q=L[:,0,0],L[:,1,0],L[:,1,1]
        q00=diag(l*l)@A+diag(l*m)@M+diag(m*m)@C
        q11=diag(q*q)@C
        self.P=(q00+q11).tocsr();self.V=(q00-q11).tocsr();self.S=(diag(l*q)@M+diag(2*m*q)@C).tocsr()
        self.h0edge=II.reshape(len(x),len(u),3)[[0,-1],:,1:].transpose(0,2,1)
        self.raw_calibration=float(np.max(abs(self.edge_vector(self.h0edge)-self.old)))
        self.first_positive=float(x[ok][0]) if np.any(ok) else None

    def edge_vector(self,d):
        rows=[]
        for j in range(2):
            rows.append((self.edge[1].T@d[1,j]-self.edge[0].T@d[0,j])*TAU/len(self.u))
        return np.concatenate(rows)

    def flux(self,hard,t):
        hs=[]
        for end in (0,1):
            s=np.array([float(end)])
            now=g.geometric(hard.get(bool(end),t,s,self.u)[:,0])['II'][1:]
            old=g.geometric(hard.get(bool(end),0.,s,self.u)[:,0])['II'][1:]
            hs.append(now-old)
        return self.edge_vector(np.array(hs))

    def cost(self,c,sign=True,eps=0.,grad=False):
        a=self.P@c;v=self.V@c;s=self.S@c;b=np.sqrt(v*v+s*s+eps**2)
        aa=np.sqrt(a*a+eps**2);p=self.p;d=self.v
        f=p*aa+d*b;da=p*np.divide(a,aa,out=np.zeros_like(a),where=aa>0);db=d.copy()
        if sign and np.any(self.cap):
            sel=self.cap;sg=self.sign
            surf=sel&((sg*a>=0)|(b>=-sg*a*d/p))
            f[surf]=sg[surf]*a[surf]*p[surf]+d[surf]*b[surf]
            da[surf]=sg[surf]*p[surf]
            inter=sel&~surf
            if np.any(inter):
                u=a[inter];w=b[inter];root=np.sqrt(np.maximum(1.e-30,u*u-w*w))
                sk=np.sqrt(self.K[inter]);f[inter]=-sk*root;da[inter]=-sk*u/root;db[inter]=sk*w/root
        value=self.w@f-self.old@c
        if not grad:return float(value)
        db=np.divide(db,b,out=np.zeros_like(b),where=b>1.e-30)
        der=self.P.T@(self.w*da)+self.V.T@(self.w*db*v)+self.S.T@(self.w*db*s)-self.old
        return float(value),der


def maximize(train,d,test,dt,initial,sign):
    # Normalization d·c=1 leaves a convex, homogeneous minimization. Using
    # its Euclidean projected gradient avoids a potentially ill-scaled single
    # eliminated boundary coefficient.
    d2=d@d
    if d2<1.e-18:return None
    cp=d/d2;proj=lambda z:z-d*((d@z)/d2)
    y=np.zeros_like(d) if initial is None else proj(initial/max(1.e-10,d@initial))
    trace=[]
    for eps in (.025,.003,.00035):
        def obj(v):
            c=cp+proj(v);val,g=train.cost(c,sign,eps,True)
            rg=2.e-8
            return val+.5*rg*(v@v),proj(g)+rg*v
        z=minimize(obj,y,method='L-BFGS-B',jac=True,options=dict(maxiter=68,ftol=1.e-12,gtol=2.e-7,maxcor=16,maxls=30))
        y=z.x;c=cp+proj(y)
        trace.append(dict(eps=eps,steps=int(z.nit),value=float(z.fun),message=str(z.message)))
    def row(mesh,dl):
        flux=float(dl@c);width=mesh.cost(c,sign)
        return dict(boundary_flux=flux,centered_support=width,ratio=flux/max(1.e-15,width),excess=flux-width)
    return c,dict(trace=trace,first=row(train,d),independent=[row(h,dl) for h,dl in zip(test,dt)])


def run(a,c):
    start=time.perf_counter();cfg=c['weak_form'];hard=form.transport.CachedHard(a,c)
    raw=[]
    for k in range(2):
        with np.load(a.input/'saved_reference'/f'clean-reference-{k}.npz') as f:raw.append((arc.spec.warp(f['W']),f['x'],f['u']))
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:raw.append((f['W'],f['x'],f['u']))
    out=dict(status='in progress',levels=[])
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for layer in cfg['levels']:
        Q=[Tests(w,x,u,np.asarray(layer['knots']),layer['angular'],1/.29628) for w,x,u in raw]
        # Optimize on the densest old reference. Two separate layouts,
        # including a distinct original native/free source, enter diagnostics.
        train=Q[2];test=Q[:2]
        rec=dict(dim=train.PsiSize,grids=[[len(q.x),len(q.u)] for q in Q],calibration=[q.raw_calibration for q in Q],
                 positive_terminal_start=[q.first_positive for q in Q],K=[[float(q.K.min()),float(q.K.max())] for q in Q],cases=[])
        out['levels'].append(rec)
        for t in cfg['times']:
            ds=[q.flux(hard,t) for q in Q];prev=None;entry=dict(t=t,tests=[])
            for sign in (False,True):
                ans=maximize(train,ds[2],test,ds[:2],prev,sign)
                if ans is None:continue
                prev,stat=ans;stat['signed_terminal_cap']=sign
                stat['field']=arc.spec.save_npz(a.out/f'full-weak-codazzi-{layer["angular"]}-{t}-{int(sign)}.npz',
                     c=prev,radial=np.asarray(layer['knots']),angular=np.array(layer['angular']))
                entry['tests'].append(stat)
            rec['cases'].append(entry);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
