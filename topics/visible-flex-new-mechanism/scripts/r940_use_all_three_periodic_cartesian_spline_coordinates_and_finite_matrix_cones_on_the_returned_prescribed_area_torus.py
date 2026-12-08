"""Finite three-Gram steps in actual periodic Cartesian spline coordinates.

The real metric operator is evaluated before selection of any active directions.
An upper Schur remainder and the lower tangent bound cover every unit tangent.
All geometry and marked displacements are recomputed from the complete six jets.
"""
from pathlib import Path
from fractions import Fraction
import json
import time
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import clarabel
import r940_enforce_one_elliptic_sign_on_all_five_torus_shapes_and_eliminate_the_gauss_and_focal_equations_before_periodic_reconstruction as hard
old=hard.old;co=old.co;fix=old.fix;base=old.base
R=old.saved.R;DMAX=old.saved.DMAX
NX,NY=19,11
NC=NX*NY;ND=3*NC
SP=BSpline.basis_element(np.arange(7.),extrapolate=False)

def values(p):
    p=np.asarray(p)%1;ij=[];w=[];ds=(NX,NY)
    for axis,n in enumerate(ds):
        x=p[:,axis]*n;i=np.floor(x).astype(int)[:,None]+np.arange(-2,4)
        y=x[:,None]-i+3;ij.append(i%n);w.append([np.nan_to_num(SP(y,nu=j),nan=0.)*n**j for j in (0,1,2)])
    col=(ij[0][:,:,None]*NY+ij[1][:,None,:]).ravel();row=np.tile(np.arange(len(p))[:,None],(1,36)).ravel()
    def mat(i,j):
        z=(w[0][i][:,:,None]*w[1][j][:,None,:]).ravel()
        return sparse.csr_matrix((z,(row,col)),shape=(len(p),NC))
    return [mat(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

def evals(B,C):
    return np.stack([x@C for x in B],axis=1)

class Movie:
    def __init__(self):
        self.parent=old.Parent();q=np.load(next(Path('constrained-cartan').rglob('gauss-exact-elliptic-branches-and-their-physical-world-increments.npz')))
        self.shape_time=q['time'];coeff=q['selected_world_coeff'];self.shape=np.tensordot(q['world'],coeff,axes=(1,0)) if np.any(coeff) else None
        self.kn=self.parent.kn.copy();self.delta=np.zeros((len(self.kn),NC,3))
        z=json.loads(next(Path('area-narrow').rglob('tight-true-area-normalizer-of-the-same-prescribed-torus-metric.json')).read_text())
        a,b=map(Fraction,z['scale']);self.target=co.target.Metric();self.target.c=float((a+b)/2);self.scale=self.target.c
    def base(self,t,p):
        W=self.parent.raw(t,p)
        if self.shape is not None:W=W+old.f_eval(old.saved.blend(self.shape_time,self.shape,t),p)
        return W
    def raw(self,t,p):
        return self.base(t,p)+evals(values(p),old.saved.blend(self.kn,self.delta,t))
    def lower(self,p):return np.linalg.inv(self.target.lower(p))
    def marks(self):return [self.raw(t,self.parent.m.base.ms)[:,0] for t in (self.kn[0],self.kn[-1])]

def pack(mat):return np.stack([(mat[...,0,0]+mat[...,1,1])/2,(mat[...,0,0]-mat[...,1,1])/2,mat[...,0,1]],axis=-1)

def compact(rows,idx):
    return [M[idx].toarray() for M in rows]

def covectors(B,M):
    return (B[...,None]*M[:,None,:]).reshape(len(M),-1)

def pencils(b,W,L):
    T=L@W[:,1:3];G=T@T.swapaxes(1,2);Tb=np.einsum('pab,pbn->pan',L,np.stack(b[1:3],axis=1))
    ds=[]
    for a,c in ((0,0),(1,1),(0,1)):
        ds.append(covectors(Tb[:,c],T[:,a])+covectors(Tb[:,a],T[:,c]))
    D=np.stack([.5*(ds[0]+ds[1]),.5*(ds[0]-ds[1]),ds[2]],axis=1)
    return pack(G),D,Tb

def focal(b,W):
    T=W[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G));TI=np.linalg.solve(G,T);q,d,unused=pencils(b,W,L)
    S=W[:,[3,4,4,5]].reshape(-1,2,2,3);H=np.einsum('pij,pj->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    h=pack(L@H@L.swapaxes(1,2));DI=[]
    for a,c in ((0,0),(1,1),(0,1)):
        x=L[:,a];y=L[:,c]
        f=x[:,:1]*y[:,:1]*b[3]+(x[:,:1]*y[:,1:]+x[:,1:]*y[:,:1])*b[4]+x[:,1:]*y[:,1:]*b[5]
        w=np.einsum('pi,pj,pijd->pd',x,y,S)
        t=np.einsum('pij,pj->pi',TI,w)
        DI.append(covectors(f-t[:,:1]*b[1]-t[:,1:]*b[2],n))
    di=np.stack([.5*(DI[0]+DI[1]),.5*(DI[0]-DI[1]),DI[2]],axis=1)
    return q,R*h,d,R*di

def radvals(w):
    T=w[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    d=w[0,0]-w[1,0];d2=d@d
    return np.r_[1.-2*R*abs(n@d)/d2,1.-(2*R*abs(d@(n[0]+n[1]))+R*R*np.sum((n[0]-n[1])**2))/d2]

class Constraints:
    def __init__(self,naux):
        self.n=ND+1+naux;self.cones=[];self.A=[];self.b=[]
    def cone(self,Y,X,kind):
        mat=np.asarray(X).reshape(-1,self.n)
        self.A.append(sparse.csc_matrix(-mat));self.b.append(np.asarray(Y).ravel());self.cones.append(kind(len(mat)))
    def pad(self,v):
        return np.pad(v,[(0,0)]*(v.ndim-1)+[(0,self.n-ND)])
    def loewner(self,y,x):
        self.cone(y,x,clarabel.SecondOrderConeT)
    def linear(self,y,x):
        self.cone(y,x,clarabel.NonnegativeConeT)

def leaders(p,score,count):
    order=np.argsort(score)[::-1];chosen=[]
    for j in order:
        if all(np.linalg.norm(((p[j]-p[v]+.5)%1-.5)*[NX,NY])>.32 for v in chosen):chosen.append(j)
        if len(chosen)==count:break
    return np.asarray(chosen,int)

def controls(movie,k,p,qg,L,B):
    t=movie.kn[k];W=movie.raw(t,p);G=L@W[:,1:3];e=np.linalg.eigvalsh(G@G.swapaxes(1,2));score=abs(e-1).max(1)
    ix=leaders(p,score,95);ix=np.unique(np.r_[ix,np.argsort(score)[-55:],np.arange(0,len(p),max(1,len(p)//32))])
    # One rho per group of nearby material sites. The bound rho >= ||L dV||_F^2
    # is imposed as a rotated second-order cone on every selected site.
    zg=8;group=(np.floor(p[ix,0]*4).astype(int)*2+np.floor(p[ix,1]*2).astype(int))%zg
    con=Constraints(zg);E=np.eye(con.n);et=E[ND];x,d,Tb=pencils(compact(B,ix),W[ix],L[ix])
    for j,i in enumerate(ix):
        er=E[ND+1+group[j]];dd=con.pad(d[j]);eye=np.array([1.,0.,0.])
        up=eye-x[j];u=-dd.copy();u[0]+=et-er;con.loewner(up,u)
        lo=x[j]-eye;u=dd.copy();u[0]+=et;con.loewner(lo,u)
        # 1+rho >= norm((1-rho),2*vec(L dV)).
        V=np.zeros((8,con.n));V[0]=er;V[1]=-er
        for a in range(2):
            for c in range(3):V[2+3*a+c,c:ND:3]=2*Tb[j,a]
        con.loewner([1,1,0,0,0,0,0,0],V)
    GW=movie.raw(t,qg);r=base.shape_data(GW)[0]
    fc=leaders(qg,-r,48);fmin,fp=fix.near_focal(movie,t,qg,GW)
    gp=np.vstack([qg[fc],fp]);Wf=movie.raw(t,gp);bf=[v.toarray() for v in values(gp)]
    q,h,d,di=focal(bf,Wf)
    for i in range(len(gp)):
        for sign in (-1.,1.):
            v=q[i]+sign*h[i];v[0]-=.00004
            con.loewner(v,con.pad(d[i]+sign*di[i]))
    _,remote=base.far_sets(GW,7)
    _,extra=fix.pair_prices(movie,t,qg,GW);pairs=[np.array([qg[i],qg[j]]) for _,i,j,_ in remote]
    if extra is not None:pairs.append(np.asarray(extra[0]))
    for pair in pairs:
        if np.linalg.norm((pair[0]-pair[1]+.5)%1-.5)<.025:continue
        wf=movie.raw(t,pair);bf=[w.toarray() for w in values(pair)];z=radvals(wf);df=np.zeros((3,ND));step=2e-6
        for j in range(2):
            for a in range(3):
                for c in range(3):
                    dz=np.zeros_like(wf);dz[j,a,c]=step
                    dv=(radvals(wf+dz)-radvals(wf-dz))/(2*step)
                    df[:,c:ND:3]+=dv[:,None]*bf[a][j]
        con.linear(z-3e-5,con.pad(df))
    if k==0:
        _,d=fix.distance_max(movie,t,qg,GW);pp=np.asarray(d);dd=movie.raw(t,pp)[:,0];v=dd[1]-dd[0];sz=np.linalg.norm(v);u=v/sz
        delta=(values(pp)[0].toarray()[1]-values(pp)[0].toarray()[0])[:,None]*u
        con.linear([DMAX-sz-1.e-5],con.pad(-delta.reshape(1,ND)))
    if k in (0,len(movie.kn)-1):
        pos=values(movie.parent.m.base.ms)[0]
        Z=sparse.kron(pos,sparse.eye(3)).toarray();con.cone(np.zeros(len(Z)),con.pad(Z),clarabel.ZeroConeT)
    # Penalize rapidly changing coefficients through both true periodic material directions.
    dx=sparse.kron(sparse.diags([-np.ones(NX),np.ones(NX-1),[1]],[0,1,1-NX]),sparse.eye(NY))
    dy=sparse.kron(sparse.eye(NX),sparse.diags([-np.ones(NY),np.ones(NY-1),[1]],[0,1,1-NY]))
    sm=.04*sparse.eye(NC)+.16*(dx.T@dx)+.48*(dy.T@dy)+.08*((dy@dy).T@(dy@dy))
    H=sparse.block_diag([sparse.kron(sm,sparse.eye(3)),sparse.eye(1+zg)*1e-7],format='csc')
    box=np.r_[np.full(ND,.025),.8,np.full(zg,.012)]
    con.linear(box,-E);con.linear(np.r_[box[:ND],0.,np.zeros(zg)],E)
    J=sparse.vstack(con.A,format='csc');cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=90
    sol=clarabel.DefaultSolver(H,np.r_[np.zeros(ND),1.,np.full(zg,.003)],J,np.concatenate(con.b),con.cones,cfg).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None,[str(sol.status),float(score.max())]
    return np.array(sol.x[:ND]).reshape(NC,3),[str(sol.status),float(score.max()),float(sol.x[ND]),float(fmin)]

def examine(m,times,p,g,geom):
    L=m.lower(p);s=[];phys=[]
    for j,t in enumerate(times):
        W=m.raw(t,p);T=L@W[:,1:3];e=np.linalg.eigvalsh(T@T.swapaxes(1,2));s.append([abs(e-1).max(),abs(np.log(e)).max(),np.mean(np.log(e)**2)])
        if geom:phys.append(fix.facts(m,t,g,j==0))
    a=np.array(s);marks=base.macro(m.marks(),m.parent.m.base.weights)
    return dict(relative=float(a[:,0].max()),log=float(a[:,1].max()),rms=float(np.sqrt(a[:,2].mean())),macro=float(marks),
             D=phys[0]['diameter'] if geom else None,focal=min((x['focal'] for x in phys),default=None),remote=min((x['remote'] for x in phys),default=None)),phys

def main():
    start=time.monotonic();m=Movie();p=fix.pts(64,38,.713,.283);g=fix.pts(63,37,.422,.743);b=values(p);L=m.lower(p)
    hold=fix.pts(85,47,.193,.437);Lh=m.lower(hold);Bh=values(hold);changes=[];rows=[]
    for i,t in enumerate(m.kn):
        z,log=controls(m,i,p,g,L,b);w=m.base(t,hold);basis=Lh@w[:,1:3]
        ev=np.linalg.eigvalsh(basis@basis.swapaxes(1,2));initial=abs(ev-1).max()
        if z is not None:
            dw=Lh@evals(Bh,z)[:,1:3]
            for a in (1.,.5,.25,.125,.0625,.03125):
                v=basis+a*dw;e=np.linalg.eigvalsh(v@v.swapaxes(1,2))
                if abs(e-1).max()<initial-1.e-5:m.delta[i]=a*z;changes.append([i,a,float(initial),float(abs(e-1).max())]);break
        rows.append(log);print('REAL CARTESIAN FIELD',i,log,changes[-1] if changes and changes[-1][0]==i else None,flush=True)
    arr=m.delta.copy();m.delta*=0.;times=np.unique(np.r_[m.kn,np.linspace(m.kn[0],m.kn[-1],77),np.linspace(m.kn[0],m.kn[-1],28)])
    scorepoints=fix.pts(103,57,.319,.819);geopoints=fix.pts(87,47,.553,.143)
    orig,origgeo=examine(m,times,scorepoints,geopoints,True);trials=[]
    for a in (1.,.5,.25,.125,.0625,.03125,.015625,0.):
        m.delta[:]=arr*a
        if not a:
            tests,geo=orig,origgeo
        else:
            tests,_=examine(m,times,scorepoints,g,False)
            if tests['relative']>orig['relative']-2.e-5:continue
            tests,geo=examine(m,times,scorepoints,geopoints,True)
        trials.append([a,tests])
        if tests['D']<=DMAX and min(tests['focal'],tests['remote'])>=R and tests['macro']>=.3*DMAX+.01:break
    out=dict(number_material_knots=len(m.kn),nonzero_local_steps=len(changes),tested_phases=len(times),fixed_scale=m.scale,initial=orig,actual=tests,scale=a,
             underlying_cartan_run=48116199288,seconds=time.monotonic()-start)
    np.savez_compressed('actual-periodic-cartesian-spline-continuation-with-all-three-finite-tensor-directions.npz',time=m.kn,spline=m.delta,parent=48116199288)
    Path('periodic-cartesian-finite-tensor-cone-and-contact-tests.json').write_text(json.dumps(dict(summary=out,knots=rows,local=changes,trials=trials,geometry=geo,time=times.tolist())))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
