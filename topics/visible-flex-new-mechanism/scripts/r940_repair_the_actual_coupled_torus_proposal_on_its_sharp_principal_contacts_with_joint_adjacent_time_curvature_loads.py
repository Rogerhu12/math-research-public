"""Repair observed sharp focal contacts of the saved nonzero joint proposal.

The shape basis has zero value and derivative at its chosen contact. Its
specified normal second derivative changes the actual signed principal
curvature at that contact. One sparse program couples the 33 physical
time knots using 65 true time slices, followed by a separate 97-time
radius and full common-tensor check. The initial world is fixed.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters as ray

joint=ray.joint
ph=ray.ph
chart=ray.chart
WIDTH=.55
K=10
NK=33
GOAL=.959
R=ray.R


def principal(W,sign):
    T=W[:,1:3];G=T@T.swapaxes(1,2);n=sign*ph.normals(W)
    B=np.einsum('pi,pji->pj',n,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.inv(np.linalg.cholesky(G))
    k,Q=np.linalg.eigh(L@B@L.swapaxes(1,2))
    v=Q.swapaxes(1,2)@L
    return k,v,n,G


def centers(W,sign):
    kval,v,n,G=principal(W,sign);score=abs(kval)
    inds=[];T=W[:,1:3]
    for ij in np.argsort(-score.ravel()):
        i,j=divmod(int(ij),2)
        if all(np.linalg.norm(W[i,0]-W[k,0])>.38 for k,l in inds):
            inds.append((i,j))
        if len(inds)==K:break
    if len(inds)!=K:raise ArithmeticError('physical cover')
    ii,jj=np.asarray(inds).T
    dirs=np.einsum('pk,pkj->pj',v[ii,jj],T[ii])
    dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    return W[ii,0],-np.sign(kval[ii,jj,None])*n[ii],dirs


def columns(W,sites):
    C,N,E=sites
    out=np.empty((*W.shape,len(C)))
    for j,(p,n,e) in enumerate(zip(C,N,E)):
        d=W[:,0]-p
        r2=np.einsum('pi,pi->p',d,d);s=np.maximum(0,1-r2/WIDTH**2)
        x=d@e;xt=W[:,1:3]@e;x2=W[:,3:]@e
        T=W[:,1:3]
        st=-2*np.einsum('pi,pki->pk',d,T)/WIDTH**2
        rs=np.einsum('pi,pki->pk',d,W[:,3:])+np.einsum('pki,pki->pk',T[:,[0,0,1]],T[:,[0,1,1]])
        sh=-2*rs/WIDTH**2
        g=s**5;dg=5*s[:,None]**4*st
        hg=20*s[:,None]**3*st[:,[0,0,1]]*st[:,[0,1,1]]+5*s[:,None]**4*sh
        val=np.empty(W.shape[:2])
        q=.5*x**2;dq=x[:,None]*xt
        hq=xt[:,[0,0,1]]*xt[:,[0,1,1]]+x[:,None]*x2
        val[:,0]=g*q
        val[:,1:3]=g[:,None]*dq+q[:,None]*dg
        val[:,3:]=g[:,None]*hq+q[:,None]*hg+dg[:,[0,0,1]]*dq[:,[0,1,1]]+dg[:,[0,1,1]]*dq[:,[0,0,1]]
        out[:,:,:,j]=val[:,:,None]*n
    return out


class Movie:
    def __init__(self,m,co,material):
        self.m=m;self.co=co;self.material=material
        self.area_layout=chart.grid(99,57,(.339,.163))
        self.area_cache={}
        self.sites=[]
        self.used={}
        saved=json.loads(next(Path('held-ray').rglob('new-resolved-material-and-physical-ray-on-the-actual-torus.json')).read_text())
        for section in ('screen','held'):
            for a in saved[section].values():
                self.used.setdefault(F(a['phase']),[]).append(a['source_label'])

    def sampled(self,t,p):
        W=self.m.geo(t,p)
        return ph.state(self.m,t,(W,np.broadcast_to(np.eye(2),(len(p),2,2)),p),self.co)['W']

    def area(self,t):
        if t not in self.area_cache:self.area_cache[t]=self.sampled(t,self.area_layout)
        return self.area_cache[t]

    def registered(self,t,z):
        (W,mt,p),_=joint.mapping(self.m,t,z,self.material)
        return ph.state(self.m,t,(W,mt,p),self.co)['W'],mt,p

    def probes(self,t,grid):
        pts=self.used.get(t,[])
        if not pts:return grid
        nodes=np.unique(np.asarray(pts),axis=0)
        stencil=np.array([[0,0],[.0008,0],[-.0008,0],[0,.0008],[0,-.0008]])
        return np.vstack((grid,(nodes[:,None]+stencil).reshape(-1,2)%1))

    def restore(self,t,z):
        p=self.probes(t,z)
        return self.sampled(t,p)

    def neighbors(self,t):
        f=float(t)*(NK-1);j=min(NK-2,int(f));h=f-j
        return [(i,w) for i,w in ((j,1-h),(j+1,h)) if w]


def kload(W,J,k,axis,n,G):
    T=W[:,1:3]
    dn=-np.einsum('pai,pab,pbjk,pj->pik',T,np.linalg.inv(G),J[:,1:3],n,optimize=True)
    db=np.einsum('pik,pji->pjk',dn,W[:,3:])+np.einsum('pi,pjik->pjk',n,J[:,3:])
    db=db[:,[0,1,1,2]].reshape(-1,2,2,K)
    num=np.einsum('pri,pijk,prj->prk',axis,db,axis,optimize=True)
    Tdir=axis@T
    return num-2*k[:,:,None]*np.einsum('pri,prj,pijk->prk',axis,Tdir,J[:,1:3],optimize=True)


def program(movie):
    grid=chart.grid(111,61,(.463,.273))
    for j in range(NK):
        t=F(j,NK-1)
        movie.sites.append(centers(movie.restore(t,grid),movie.m.s.gauge))
    blocks=[];rhs=[]
    for j in range(65):
        t=F(j,64)
        W=movie.restore(t,grid)
        k,v,n,g=principal(W,movie.m.s.gauge)
        ix=np.unique(np.r_[np.argsort(-abs(k).max(1))[:450],np.flatnonzero(abs(k).max(1)>1.025)])
        W,k,v,n,g=W[ix],k[ix],v[ix],n[ix],g[ix]
        A=movie.area(t);at=A[:,1:3];ag=at@at.swapaxes(1,2);aj=ph.areas(A)
        mat=np.zeros((len(k),2,NK*K))
        for l,f in movie.neighbors(t):
            cols=columns(W,movie.sites[l])
            ca=columns(A,movie.sites[l])
            da=np.einsum('p,pij,pjd,pidk->k',aj,np.linalg.inv(ag),at,ca[:,1:3],optimize=True)/aj.sum()
            J=cols-W[:,:,:,None]*da/2
            mat[:,:,l*K:(l+1)*K]=f*kload(W,J,k,v,n,g)
        for sign in (-1.,1.):
            mask=sign*k>.99
            a=sign*mat[mask]
            blocks.append(sparse.hstack((sparse.csr_matrix(a),-np.ones((len(a),1))),format='csr'))
            rhs.extend(1/GOAL-sign*k[mask])
    for j in range(NK):
        row=np.zeros(NK*K+1);row[j*K:(j+1)*K]=1
        blocks.append(sparse.csr_matrix(row[None,:]));rhs.append(.145)
    lp=linprog(np.r_[np.full(NK*K,1.e-5),1.],A_ub=sparse.vstack(blocks),b_ub=rhs,
               bounds=[(0,0)]*K+[(0,.065)]*((NK-1)*K)+[(0,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    coef=lp.x[:-1].reshape(NK,K)
    return coef,float(lp.x[-1]),len(rhs)


def actual(movie,t,W,A,coef):
    y=W.copy();a=A.copy()
    for j,f in movie.neighbors(t):
        if np.any(coef[j]):
            y+=f*(columns(W,movie.sites[j])@coef[j])
            a+=f*(columns(A,movie.sites[j])@coef[j])
    scale=np.sqrt(movie.m.s.area/ph.areas(a).mean())
    return scale*y,scale


def main():
    tic=time.monotonic();ctx.prec=120
    m=ray.FastMovie()
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    proposed=np.load(next(Path('joint-three').rglob('new-physical-torus-and-its-full-positive-material-shears-with-a-single-smooth-metric.npz')))
    m.anchor=proposed['world_centers'];m.direction=proposed['world_directions']
    co=proposed['proposed_world'];material=proposed['proposed_material']
    movie=Movie(m,co,material)
    coeff,slack,nrows=program(movie)
    print('ACTUAL POLAR FOCAL LP',slack,nrows,float(abs(coeff).max()),flush=True)
    alphas=(0.,.5,.75,1.)
    z=np.vstack((joint.marks,chart.grid(113,61,(.231,.617))))
    H=joint.common_metric(m,z,old['coef']);out={a:[] for a in alphas}
    endpairs={a:[] for a in alphas}
    for j in range(97):
        t=F(j,96)
        W,mt,p=movie.registered(t,z);A=movie.area(t)
        for a in alphas:
            Y,scale=actual(movie,t,W,A,a*coeff)
            log,rel,sq=ray.tensor_price(Y,H@mt,1.)
            rf,idx,val,norm=ray.local_radius(Y,1.)
            ix=np.arange(len(Y))[::3];sign=m.s.gauge
            ri,ro=ph.par.signed_radii(Y[ix,0],sign*norm[ix],p[ix],np.sort(sign*val[ix],axis=1))
            out[a].append(dict(t=str(t),log=log,relative=rel,rms=float(np.sqrt(sq)),focal=rf,
                         radius=min(ri,ro,rf),source=p[idx].tolist(),scale=float(scale)))
            if t in (0,1):endpairs[a].append(float(np.linalg.norm(Y[0,0]-Y[1,0])))
        if j%16==0:print('HELD NEW SHARP FOCAL FIELD',str(t),out[1.][-1],flush=True)
    def summarize(a):
        v=out[a]
        return dict(log=max(x['log'] for x in v),relative=max(x['relative'] for x in v),
                    focal=min(x['focal'] for x in v),radius=min(x['radius'] for x in v),
                    macro=abs(endpairs[a][1]-endpairs[a][0])/2,
                    worst=min(v,key=lambda x:x['radius']))
    summary={a:summarize(a) for a in alphas}
    viable=[a for a in alphas if a>0 and summary[a]['radius']>=R and summary[a]['macro']>.3*ray.END+.001
            and summary[a]['log']<=summary[0.]['log']+.003]
    choice=min(viable,key=lambda a:summary[a]['log']) if viable else None
    lip=float(6*WIDTH*np.sum(abs(coeff),axis=1).max())*(1+1.e-8)
    if lip>=1:raise ArithmeticError(('world embedding bound',lip))
    result=dict(chosen=choice,lp_slack=slack,lp_rows=nrows,working_radius=R,independent_times=97,
                independent_material=len(z),all=summary,ambient_derivative_upper=lip,seconds=time.monotonic()-tic)
    C,N,E=map(np.array,zip(*movie.sites))
    np.savez_compressed('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz',
        coef=co,material=material,world_centers=m.anchor,world_directions=m.direction,
        focal_centers=C,focal_normals=N,focal_tangents=E,repair_proposal=coeff,selected_multiplier=np.nan if choice is None else choice)
    Path('finite-coupled-focal-linear-program-and-independent-97-phase-returns.json').write_text(json.dumps(dict(summary=result,full=out)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
