"""Accumulate Rayleigh supports of the fixed-metric, exact-transverse true position derivative."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
dep=HERE/'3f95_short_unequal_longitudinal_position.py'
spec=importlib.util.spec_from_file_location('longitudinal',dep);X=importlib.util.module_from_spec(spec);spec.loader.exec_module(X)
SHAPE=X.SHAPE


def spectral(R):
    a,b,c=R.T
    gap=np.hypot(a-c,2*b)
    angle=.5*np.arctan2(2*b,a-c)
    return np.column_stack(((a+c+gap)/2,(-a-c+gap)/2)),angle


def wall(J,F,indices,angles,signs):
    c=np.cos(angles);s=np.sin(angles)
    h=signs[:,None]*np.column_stack((c*c,2*c*s,s*s))
    return np.einsum('sj,sjn->sn',h,J[indices]),np.einsum('sj,sj->s',h,F[indices])


def solve_supports(F,J,rounds):
    """Use the largest branch of each sign at every pricing site, including branches at trial positions."""
    n,p=J.shape[0],J.shape[2];F=F*1e6;J=J*1e6
    base,theta=spectral(F);arg=np.argsort(-base.ravel())[:500];idx,branch=np.unravel_index(arg,base.shape)
    A,B=wall(J,F,idx,theta[idx]+branch*np.pi/2,1.-2*branch)
    # Unlike an eigenrow at the current tiny F, these fixed cuts see the actual first-order shear.
    ids=np.unique(np.linspace(0,n-1,min(n,600),dtype=int))
    for angle in (0.,np.pi/4,-np.pi/4,np.pi/2):
        for sign in (-1.,1.):
            q,r=wall(J,F,ids,np.full(len(ids),angle),np.full(len(ids),sign))
            A=np.r_[A,q];B=np.r_[B,r]
    best=np.zeros(p);best_peak=float(base.max())
    for i in range(rounds):
        sol=linprog(np.r_[np.zeros(p),1],A_ub=np.c_[A,-np.ones(len(A))],b_ub=-B,bounds=[(-1.,1.)]*p+[(0,None)],method='highs')
        if not sol.success:raise RuntimeError((sol.status,sol.message))
        x=sol.x[:-1]
        V=F+np.einsum('skp,p->sk',J,x)
        vals,theta=spectral(V);peak=float(vals.max())
        if peak<best_peak:best,best_peak=x.copy(),peak
        if peak<sol.fun+2e-6:break
        ids=np.flatnonzero(vals.ravel()>sol.fun+8e-7)
        ids=ids[np.argsort(-vals.ravel()[ids])[:180]]
        idx,branch=np.unravel_index(ids,vals.shape)
        q,r=wall(J,F,idx,theta[idx]+branch*np.pi/2,1.-2*branch)
        A=np.r_[A,q];B=np.r_[B,r]
    print(json.dumps(dict(stage='spectral_exchange',iterations=i+1,rows=len(A),sampled=best_peak/1e6,linear_lp=sol.fun/1e6)),flush=True)
    return best.reshape(SHAPE)


def selected(grid,coef):
    R=grid.rule;R.coefficient=coef
    E0,F0,G0=np.moveaxis(grid.target,-1,0);mu=F0/E0;g=G0-F0*mu
    jrows=[];vrows=[]
    for ti,t in enumerate(grid.t):
        X0,beta=R.phase(t,grid.gg)
        V,U=X0[1:3];e,f,p=np.moveaxis(R.seed.first_form(X0)-grid.target,-1,0)
        A=e/E0;B=(f-mu*e)/np.sqrt(E0*g);C=(p-2*mu*f+mu*mu*e)/g
        vals=(abs(A+C)+np.hypot(A-C,2*B))/2
        # Cover each actual price grid with a fixed non-extremal subset and paired material-cell peaks.
        ix=np.minimum((abs(grid.x)/.42*16).astype(int),15)
        iy=np.minimum((abs(grid.y)/.0388*16).astype(int),15)
        points={(i,j) for i in range(ti%3,len(ix),3) for j in range(ti%5,len(iy),5)}
        for i0 in range(16):
            xi=np.flatnonzero(ix==i0)
            if not xi.size:continue
            for j0 in range(16):
                yi=np.flatnonzero(iy==j0)
                if not yi.size:continue
                ii,jj=np.unravel_index(vals[np.ix_(xi,yi)].argmax(),(len(xi),len(yi)))
                points.add((xi[ii],yi[jj]))
        for u in np.argpartition(vals.ravel(),-32)[-32:]:points.add(np.unravel_index(u,vals.shape))
        ii,jj=np.array(sorted(points)).T;P=(ii,jj)
        r,rx,ry=R.response(t,grid.gg,X0,beta)
        b=R.rder[0][ii,:,None,None];bd=R.rder[1][ii,:,None,None]
        dv=bd*r[P][:,None,:,:]+b*rx[P][:,None,:,:];du=b*ry[P][:,None,:,:]
        de=2*np.einsum('sc,silc->sil',V[P],dv)*X.SCALE
        df=(np.einsum('sc,silc->sil',V[P],du)+np.einsum('sc,silc->sil',U[P],dv))*X.SCALE
        dg=2*np.einsum('sc,silc->sil',U[P],du)*X.SCALE
        m=mu[P][:,None,None]
        jac=np.stack((de/E0[P][:,None,None],(df-m*de)/np.sqrt(E0[P]*g[P])[:,None,None],(dg-2*m*df+m*m*de)/g[P][:,None,None]),axis=1)
        jrows.append((jac[:,:,:,:,None]*X.temporal(t)).reshape(len(ii),3,-1))
        vrows.append(np.column_stack((A[P],B[P],C[P])))
    return np.concatenate(vrows),np.concatenate(jrows)


def fixture():
    F=np.array([[.4,.035,-.14],[-.19,-.06,.13],[.23,.19,.08]])*1e-6
    J=np.zeros((3,3,np.prod(SHAPE)));J[:,:,0]=np.array([[.8,-.6,.2],[-.2,.8,-.7],[.3,.5,.9]])*1e-6
    J[:,:,1]=np.array([[.1,.9,.5],[.6,-.4,-.2],[-.5,-.3,-.4]])*1e-6
    x=solve_supports(F,J,16).ravel();e=spectral(F+np.einsum('skp,p->sk',J,x))[0].max()
    if e>=spectral(F)[0].max()-2e-8:raise AssertionError((x[:2],e))
    print(json.dumps(dict(fixture_initial=float(spectral(F)[0].max()),after=float(e),controls=x[:2].tolist())),flush=True)


def run(n):
    s=X.N.Surface(12).s
    tr=[X.Grid(s,21,21,13,.16,9),X.Grid(s,34,42,20,.69,10)]
    verify=X.Grid(s,41,44,22,.47,11)
    grids=tr+[verify];coef=np.zeros(SHAPE)
    old=[g.sample(coef) for g in grids];print(json.dumps(dict(stage='parent',rows=old)),flush=True)
    for k in range(n):
        packs=[selected(g,coef) for g in tr]
        F=np.concatenate([p[0] for p in packs]);J=np.concatenate([p[1] for p in packs]);del packs
        step=solve_supports(F,J,24);del J,F
        choices=[]
        for alpha in (1.,.75,.5,.25,.125,.0625):
            c=coef+alpha*step
            rows=[g.sample(c) for g in grids]
            print(json.dumps(dict(stage='line',index=k,alpha=alpha,peaks=[z['peak'] for z in rows],K=max(z['K'] for z in rows))),flush=True)
            if all(z['peak']<y['peak']-1e-13 and z['K']<9.025 and z['G']<4.5e-15 for z,y in zip(rows,old)):
                choices.append((max(z['peak'] for z in rows),alpha,c,rows))
        if not choices:break
        _,alpha,coef,old=min(choices,key=lambda p:p[0])
        print(json.dumps(dict(stage='accepted',index=k,alpha=alpha,rows=old,sha=hashlib.sha256(coef.tobytes()).hexdigest())),flush=True)
    hold=X.Grid(s,55,65,35,.38,12)
    print(json.dumps(dict(stage='independent',parent=hold.sample(np.zeros(SHAPE)),selected=hold.sample(coef),controls=coef.tolist(),sha=hashlib.sha256(coef.tobytes()).hexdigest())),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--steps',type=int)
    a=p.parse_args()
    if a.fixture:fixture()
    if a.steps:run(a.steps)
