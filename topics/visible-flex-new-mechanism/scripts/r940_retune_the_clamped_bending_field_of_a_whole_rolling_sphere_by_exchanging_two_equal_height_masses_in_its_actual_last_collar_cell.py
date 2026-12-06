"""Change just one spatial collar cell while keeping its two positions, slopes and height integral."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import qr
import closed


ELL=.125
GAMMA=.125
LOW=ELL*ELL/128.


def bump(v):
    x=np.clip(v,0.,1.)
    return 64*(x*(1-x))**3


def support(v):
    return bump((v-0.5625)/.25)-math.exp(-ELL*.5)*bump((v-0.0625)/.25)


def enter_last(m,depth):
    # The old artifact contains the outgoing projective line only. Integrate
    # the shorter incoming collar once here, at a changed depth and new orders.
    z=np.zeros(len(m));k=m*m-1
    for j in range(depth,0,-1):
        ell=ELL/2**j;y=np.r_[z,np.ones(len(m))]
        def rhs(v,y):
            A,H=np.split(y,2);Q,R=closed.slope_value(ell,v,True,128.)
            return np.r_[k*ell*A-m*m*Q*H,k*R*A-m*m*ell*H]
        for a,b in [(0,.375),(.375,.5),(.5,.875),(.875,1.)]:
            sol=solve_ivp(rhs,(a,b),y,method='DOP853',rtol=8e-12,atol=6e-14)
            if not sol.success:raise ArithmeticError(sol.message)
            y=sol.y[:,-1]
        A,H=np.split(y,2);z=A/(8*H)
    return z


def last_cell(m,z0,p):
    p=np.asarray(p);d=np.expm1(p)[:,None];k=m*m-1
    y=np.stack(np.broadcast_arrays(np.broadcast_to(z0,(len(p),len(m))),np.ones((len(p),len(m)))))
    shape=y.shape
    def dr(v,q):
        Z,H=q.reshape(shape);base=closed.slope_value(ELL,v,True,128.)[0]
        Q=base+LOW*d*support(v)
        if Q.min()<=0:raise ArithmeticError('lost positive physical slope')
        return np.stack([k*ELL*Z-m*m*Q*H,k*ELL**2/Q*Z-m*m*ELL*H]).ravel()
    for a,b in zip((0.,0.0625,0.3125,.375,.5,0.5625,0.8125,.875),(0.0625,0.3125,.375,.5,0.5625,0.8125,.875,1.)):
        sol=solve_ivp(dr,(a,b),y.ravel(),method='DOP853',rtol=2e-10,atol=5e-13)
        if not sol.success:raise ArithmeticError(sol.message)
        y=sol.y[:,-1].reshape(shape)
    U=GAMMA*ELL**3*y[0];H=y[1];n=np.hypot(U,H)
    return U/n,H/n


def through_flare(m,rad,Rf):
    alpha=math.atan(1./128);turn=closed.Turn(alpha,np.pi/2);r1=rad+Rf*turn.curve(1.)[0]
    k=m*m-1;init=np.zeros((2,2,len(m)))
    init[0]=[k*np.sin(alpha)/m/r1,m*np.cos(alpha)/r1]
    init[1]=[k*np.cos(alpha)/m/r1,-m*np.sin(alpha)/r1]
    def dr(t,v):
        A,C=v.reshape(init.shape);co,sn,dd=turn.at(t);r=r1-Rf*turn.curve(t)[0];L=Rf*turn.length
        return np.stack([L*co*A/r+(dd+(m*m/sn-sn)*L/r)*C,-dd*A]).ravel()
    sol=solve_ivp(dr,(0,1),init.ravel(),method='DOP853',rtol=5e-12,atol=6e-14,dense_output=True)
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.y[:,-1].reshape(init.shape),sol


class Boundary:
    def __init__(self,m,lower,transfer,upper,rad,length):
        self.m=m;self.z=lower;self.B=transfer;self.upper=upper
        self.K=(m*m-1)/rad;self.L=length

    def fields(self,p):
        U,H=last_cell(self.m,self.z,p)
        A=self.B[0,0]*U+self.B[0,1]*H
        C=self.B[1,0]*U+self.B[1,1]*H
        scale=np.hypot(A,C)
        return U,H,scale,(A+self.L*self.K*C)/scale,C/scale

    def evaluate(self,p,full=False):
        U,H,scale,A,C=self.fields(p);n=len(self.m)
        mats=self.upper[None,:,:n]*A[:,None,:]+self.upper[None,:,n:]*C[:,None,:]
        if not full:return np.linalg.slogdet(mats)[0]
        su,sv,vh=np.linalg.svd(mats)
        return U,H,scale,A,C,sv,vh[:,-1,:]


def cos_parity(result,m,rad,Rc,quarter,edges):
    state=result['edge_states'];mid=result['mid_states'];values=[];w=0j;cy=0.
    def rhs(t,y):
        _,_,dd=quarter.at(t)
        return -.5j*np.exp(1j*theta(t))*dd*y[0]
    def theta(t):
        c,s,_=quarter.at(t);return math.atan2(s,c)
    def cv(t,y,z):
        kap=quarter.at(t)[2]/(Rc*quarter.length)
        return Rc*quarter.length*(-z.imag+.75*rad*kap*y[len(m)])
    for i,(a,b) in enumerate(zip(edges[:-1],edges[1:])):
        h=b-a;c=(a+b)/2;y0=state[i];ym=mid[i];y1=state[i+1]
        k0,km,k1=rhs(a,y0),rhs(c,ym),rhs(b,y1)
        wm=w+h*(5*k0+8*km-k1)/24;w1=w+h*(k0+4*km+k1)/6
        za=np.exp(-1j*theta(a))*w;zm=np.exp(-1j*theta(c))*wm;zb=np.exp(-1j*theta(b))*w1
        values.append([za.real,za.imag,cy]);cy+=h*(cv(a,y0,za)+4*cv(c,ym,zm)+cv(b,y1,zb))/6
        w=w1
    z=np.exp(-1j*theta(edges[-1]))*w
    values.append([z.real,z.imag,cy])
    return np.asarray(values)


def solve(cfg,prior,out):
    out.mkdir(exist_ok=True,parents=True);L=cfg['L'];Lh=cfg['Lh'];Rf=cfg['Rf'];Rc=cfg['Rc']
    quarter=closed.Turn(0.,np.pi/2);rn=cfg['rn'];rad=rn*quarter.curve(1.)[1]
    whole=np.arange(2,max(cfg['orders'])+1);z0=enter_last(whole,cfg['depth'])
    BB,fl=through_flare(whole,rad,Rf)
    data={}
    oldmax=15;newm=whole[whole>oldmax]
    newcap=closed.regular_cap(newm,rad,rn,quarter,cfg['cut']) if len(newm) else np.empty((2,0))
    ref=np.load(next(prior.rglob(f'original-polar-pencil-{oldmax}-{Lh}.npz')))
    cap=np.c_[ref['cap'],newcap]
    vals=np.linspace(*cfg['range'],cfg['coarse'])
    U,H=last_cell(whole,z0,vals);AA=BB[0,0]*U+BB[0,1]*H;CC=BB[1,0]*U+BB[1,1]*H
    sc=np.hypot(AA,CC)
    old=np.load(next(prior.rglob('natural-flare-full-transfer.npz')));nold=len(old['m'])
    bv,bh=last_cell(whole,z0,np.array([0.]));ratio=bv[0,:nold]/bh[0,:nold]
    baseline_error=float(np.max(abs(ratio-old['U'])))
    np.savez_compressed(out/'changed-last-collar-and-both-flare-columns.npz',inputs=vals,incoming=z0,m=whole,
        U=U,H=H,A=AA,C=CC,flare_grid=fl.t,flare_fundamental=fl.y,cap=cap)
    allroots={};summ=[]
    for M in cfg['orders']:
        m=whole[whole<=M];n=len(m)
        prev=list(prior.rglob(f'elbow-full-transfer-{M}.npz'))
        if prev:
            p=np.load(prev[0]);edges=p['edges'];back=p['matrices']
        else:
            edges,back=closed.turn_back(m,rad,Rc,quarter,cfg['slabs'])
            np.savez_compressed(out/f'new-elbow-propagator-{M}.npz',m=m,edges=edges,matrices=back)
        left,st,scale=closed.upper_space(m,rad,Rc,quarter,edges,back,cap[:,:n],Lh)
        obj=Boundary(m,z0[:n],BB[:,:,:n],left,rad,L);data[M]=(obj,edges,back,st,scale)
        A=(AA[:,:n]+L*obj.K*CC[:,:n])/sc[:,:n];C=CC[:,:n]/sc[:,:n]
        matrices=left[None,:,:n]*A[:,None,:]+left[None,:,n:]*C[:,None,:]
        signs=np.linalg.slogdet(matrices)[0];ss=np.linalg.svd(matrices,compute_uv=False)[:,-1]
        ii=np.flatnonzero(signs[1:]*signs[:-1]<0)
        if len(ii):
            lo=vals[ii].copy();hi=vals[ii+1].copy()
            for _ in range(cfg['bisect']):
                mid=(lo+hi)/2;sg=obj.evaluate(mid)
                choose=sg==signs[ii];lo=np.where(choose,mid,lo);hi=np.where(choose,hi,mid)
            roots=(lo+hi)/2
        else:roots=[]
        allroots[M]=list(map(float,roots))
        print('CHANGED_TRUE_COLLAR_ROOTS',M,baseline_error,list(roots),float(min(ss)),flush=True)
        np.savez_compressed(out/f'actual-last-collar-signs-{M}.npz',m=m,params=vals,signs=signs,sv=ss,roots=roots)
    # A root selected on the finest order gets tested at the *same physical
    # parameter* on all other truncations. Extra roots from the next order
    # are useful controls for spectral pollution.
    last=cfg['orders'][-1];below=cfg['orders'][-2]
    pool=allroots[last] or allroots[below]
    if not pool:pool=[float(vals[len(vals)//2])]
    other=allroots[below] or [0.]
    targets=sorted(pool,key=lambda p:min(abs(p-q) for q in other))[:cfg['targets']]
    for j,p in enumerate(targets):
        for M,(obj,edges,back,st,scale) in data.items():
            U,H,norm,A,C,sv,x=obj.evaluate([p],True);low=np.vstack([np.diag(A[0]),np.diag(C[0])])
            trial=(L,x[0],norm[0],low,float(sv[0,-1]))
            res=closed.recover(trial,obj.m,rad,Rc,quarter,edges,back,st,scale,Lh,rn*quarter.curve(1.)[0])
            cos=cos_parity(res,obj.m,rad,Rc,quarter,edges)
            az,cee,cy=cos[-1];cz=cy-(Lh+rn*quarter.curve(1.)[0])*cee
            dd=dict(order=M,parameter=p,extra_low_multiplier=math.expm1(p),lower_seam=res['lower_match'],
                    smallest=float(sv[0,-1]),gram_rate=float(res['normalized_bend_gram_rate']),
                    sine_tilt=float(res['turn_rigid_tilt']),cosine_end_axis=float(az),cosine_end_vertical=float(-cee),
                    cosine_tip_y=float(cz),last_mode_leak=res['last_mode_leak'])
            summ.append(dd);print('SAME_RETUNED_REAL_REFERENCE',json.dumps(dd),flush=True)
            np.savez_compressed(out/f'same-graph-field-{j}-{M}.npz',**res,cos_rigid_jets=cos,U=U,H=H,
                                modes=obj.m,param=p,edges=edges,raw_weights=x)
    (out/'real-two-boundary-continuation.json').write_text(json.dumps(dict(baseline=baseline_error,roots=allroots,fields=summ),indent=1)+'\n')


if __name__=='__main__':solve(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
