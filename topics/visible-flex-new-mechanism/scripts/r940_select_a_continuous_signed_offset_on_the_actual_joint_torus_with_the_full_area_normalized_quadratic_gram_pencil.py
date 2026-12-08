"""Optimize one actual normal offset over all material tangent directions.

The original common target is frozen. Each knot has one true spatially
constant signed distance before area scaling. A bottleneck dynamic program
prices the same affine-in-time distances at all 33 intermediate phases, then
the chosen physical movie is independently remeasured. Exact area on a torus
is affine in signed distance by Gauss--Bonnet.
"""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from flint import ctx
import r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters as ray

joint=ray.joint
ph=ray.ph
chart=ray.chart
R=ray.R
GRID=13
LAST=GRID-1
CENTER=LAST//2


def safe_radius(co,directions):
    # The norm bound is independently paid for the rounded world directions.
    z=max(sum(F.from_float(float(x))**2 for x in v) for v in directions.reshape(-1,3))
    n=F(1)+F(1,2**35)
    if z>n*n:raise ArithmeticError('world direction norm')
    width=F(1449,1000)
    weight=n*max(sum(abs(F.from_float(float(x))) for x in row) for row in co)
    L=F(5,8)*weight/width
    H=weight/width**2
    if L>=1:raise ArithmeticError('loss of ambient injectivity bound')
    rho=(1-L)**2/(H+(1+L)/F(5817845,10**8))
    return rho,L,H


def ambient(m,t,W,co):
    w=W.copy()
    for k,f in ph.neighboring(t):
        if f and np.any(co[k]):
            w+=f*(ph.columns(W,m.anchor[k],m.direction[k])@co[k])
    return w


def forms(w,sign):
    T=w[:,1:3]
    G=T@T.swapaxes(1,2)
    n=np.cross(T[:,0],T[:,1])
    J=np.linalg.norm(n,axis=1);n*=sign/J[:,None]
    B=np.einsum('pi,pji->pj',n,w[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    Z=np.linalg.solve(G,B)
    half=np.linalg.inv(np.linalg.cholesky(G))
    eig=np.linalg.eigvalsh(half@B@half.swapaxes(1,2))
    return G,B,B@Z,n,J,eig


def area(m,t,co,nx,ny):
    p=chart.grid(nx,ny,(.339,.163) if nx==99 else (.247,.819))
    w=ambient(m,t,m.geo(t,p),co)
    g,b,c,n,J,k=forms(w,m.s.gauge)
    return J.mean(),np.mean(J*np.trace(np.linalg.solve(g,b),axis1=1,axis2=2))


class Slice:
    def __init__(self,m,t,z,H,co,mat,area_layout):
        (W,mt,self.p),_=joint.mapping(m,t,z,mat)
        w=ambient(m,t,W,co)
        self.X=w[:,0]
        G,B,C,self.N,J,self.cur=forms(w,m.s.gauge)
        S=H@mt
        self.pencil=[S@g@S.swapaxes(1,2) for g in (G,-2*B,C)]
        self.A,self.M2=area(m,t,co,*area_layout)
        self.Aref=m.s.area
        self.in_focal=1./max(1e-18,-self.cur.min())
        self.out_focal=1./max(1e-18,self.cur.max())
        v=np.arange(len(w))[::3]
        self.inner,self.outer=ph.par.signed_radii(self.X[v],self.N[v],self.p[v],self.cur[v])
        self.inner=min(self.inner,self.in_focal);self.outer=min(self.outer,self.out_focal)
        tt=F(t)
        self.mx=None
        if tt in (0,1):
            ww=ambient(m,t,m.registered(t,joint.marks)[0],co)
            self.mx=ww[:,0],forms(ww,m.s.gauge)[3]

    def eval(self,d,reroll=False):
        s=np.sqrt(self.Aref/(self.A-d*self.M2))
        G,B,C=self.pencil
        M=(s*s)*(G+d*(B+d*C))
        # Eigenvalues of each full symmetric 2x2 tensor. Frobenius
        # off-diagonal terms are retained even for changing principal axes.
        av=(M[:,0,0]+M[:,1,1])/2
        off=np.hypot((M[:,0,0]-M[:,1,1])/2,M[:,0,1])
        low=av-off;high=av+off
        if min(low)<=0:raise ArithmeticError('nonpositive material tensor')
        score=max(-np.log(low.min()),np.log(high.max()))
        rel=max(1-low.min(),high.max()-1)
        inside=s*(self.inner+d);outside=s*(self.outer-d)
        focal=s*min(self.in_focal+d,self.out_focal-d)
        rad=min(inside,outside,focal)
        if reroll:
            v=np.arange(len(low))[::3]
            X=s*(self.X[v]+d*self.N[v])
            k=self.cur[v]/(1-d*self.cur[v])/s
            ri,ro=ph.par.signed_radii(X,self.N[v],self.p[v],k)
            rad=min(ri,ro,focal)
        chord=None if self.mx is None else s*np.linalg.norm(np.diff(self.mx[0]+d*self.mx[1],axis=0))
        return dict(log=float(score),relative=float(rel),radius=float(rad),focal=float(focal),
                    scale=float(s),chord=None if chord is None else float(chord))


def best_path(rows,grid,initial):
    # Lexicographic: minimize the greatest radius/macro deficit first;
    # then minimize full worst log spectum, then summed logs and roughness.
    parent={CENTER:((0.,0.,0.),[CENTER])}
    for i in range(8):
        nex={}
        for b in range(GRID):
            for a,(old,orbit) in parent.items():
                parts=[rows[4*i+j][(4-j)*a+j*b] for j in range(5)]
                bad=max(0.,max(R-v['radius'] for v in parts))
                if i==7:
                    dmat=abs(initial-parts[-1]['chord'])/2
                    bad=max(bad,.3*ray.END+.001-dmat)
                cost=(max(old[0],bad),max(old[1],max(v['log'] for v in parts)),
                      old[2]+sum(v['log'] for v in parts[1:])+.001*abs(grid[b]-grid[a]))
                if b not in nex or cost<nex[b][0]:nex[b]=(cost,orbit+[b])
        parent=nex
    return min(parent.values(),key=lambda v:v[0])


def main():
    tic=time.monotonic();ctx.prec=120
    m=ray.FastMovie()
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    new=np.load(next(Path('held-ray').rglob('new-resolved-material-and-physical-ray-on-the-actual-torus.npz')))
    co=new['coef'];mat=new['material'];m.anchor=new['world_centers'];m.direction=new['world_directions']
    rho,L,hess=safe_radius(co,m.direction)
    radius=F(int(3*rho*10**6/4),10**6)
    grid=np.linspace(-float(radius),float(radius),GRID)
    sub=np.linspace(-float(radius),float(radius),4*LAST+1)
    grid[CENTER]=0.;sub[4*CENTER]=0.
    z=chart.grid(83,47,(.291,.731))
    H=joint.common_metric(m,z,old['coef'])
    rows=[]
    for j in range(33):
        t=F(j,32)
        obj=Slice(m,t,z,H,co,mat,(99,57))
        rows.append([obj.eval(d) for d in sub])
    initial=rows[0][4*CENTER]['chord']
    cost,path=best_path(rows,grid,initial)
    offsets=grid[path]
    if offsets[0]!=0:raise ArithmeticError('initial shape changed')
    zz=chart.grid(107,59,(.517,.341))
    HH=joint.common_metric(m,zz,old['coef'])
    hist=[[],[]]
    for j in range(65):
        t=F(j,64)
        w=Slice(m,t,zz,HH,co,mat,(127,73))
        for i,d in enumerate((0.,ph.linear(offsets,t))):
            hist[i].append(w.eval(d,True))
        if j%8==0:print('SIGNED AREA PENCIL',float(t),hist[1][-1],flush=True)
    def summary(x):
        return dict(log=max(v['log'] for v in x),relative=max(v['relative'] for v in x),
                    radius=min(v['radius'] for v in x),focal=min(v['focal'] for v in x),
                    macro=abs(x[-1]['chord']-x[0]['chord'])/2)
    before,after=map(summary,hist)
    ok=after['radius']>=R and after['macro']>.3*ray.END+.001 and after['log']<before['log']-1e-5
    out=dict(retained=bool(ok),parent_ray=new['ray'].tolist(),old=before,proposal=after,frozen_initial_metric_floor=hist[0][0],
             largest_held_before_time=int(np.argmax([v['log'] for v in hist[0]]))/64,
             largest_held_proposal_time=int(np.argmax([v['log'] for v in hist[1]]))/64,
             knots=offsets.tolist(),train_cost=list(cost),raw_reach_bound=str(rho),ambient_lipschitz_upper=str(L),
             ambient_hessian_upper=str(hess),signed_radius_window=str(radius),seconds=time.monotonic()-tic)
    np.savez_compressed('actual-torus-with-area-fixed-signed-normal-time-knots.npz',coef=co,material=mat,
             offsets=offsets if ok else np.zeros_like(offsets),proposed_offsets=offsets,
             target_parent=48138277001,world_centers=m.anchor,world_directions=m.direction)
    Path('complete-normal-area-gram-pencil-and-held-two-sided-contacts.json').write_text(json.dumps(dict(summary=out,
         training=rows,held_base=hist[0],held_proposal=hist[1])))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
