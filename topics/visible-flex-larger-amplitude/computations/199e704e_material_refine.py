"""Matrix-free refinement of both complete material coordinates at one fixed physical body."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr

v = importlib.import_module('199e704e_normal_vector')
rim = importlib.import_module('199e704e_normal_rim')
from c9e73f4a_postcompose import profiles, restored, JointFixed
from c9e73f4a_normal_fit import METRIC, CAP, AXIAL

CUTS = np.array([0.,2.**-22,.0003,.0008,.002,.004,.008,.015,.026,.04,.06,.085,.115,
                 .15,.19,.235,.285,.34,.405,.475,.55,.63,.705,.775,.835,.885,.925,
                 .95,.97,.984,.992,.996,.998,.9992,.9996,1.])
COMPONENTS = ((0,0),(0,1),(1,1))
FACTOR = np.array([1.,np.sqrt(2.),1.])


def report(stage, **kw):
    print(json.dumps(dict(stage=stage, **kw), allow_nan=False), flush=True)


class MaterialSpace:
    def __init__(self, modes=18):
        knots = np.r_[np.repeat(CUTS[0],3), CUTS, np.repeat(CUTS[-1],3)]
        self.bs = BSpline(knots, np.eye(len(knots)-4)[:,3:-3], 3)
        self.m = modes
        self.n = self.bs.c.shape[1]
        widths = knots[7:-3]-knots[3:-7]
        self.scales = [widths[:,None] / np.sqrt(1+(widths[:,None]*2*(np.arange(modes)+a)/.65)**2) for a in (0,1)]
        self.size = 2*self.n*modes

    def tables(self, t, u):
        R = [self.bs(t,k) for k in (0,1)]
        T = []
        for a in (0,1):
            k = 2*(np.arange(self.m)+a)
            trig = np.cos if a==0 else np.sin
            T.append([trig(u[:,None]*k+d*np.pi/2)*k**d for d in (0,1)])
        return R,T

    def fields(self, z, tables):
        R,T = tables
        ca,cb = [c*s for c,s in zip(z.reshape(2,self.n,self.m),self.scales)]
        return np.stack([R[0]@ca@T[0][0].T, R[1]@ca@T[0][0].T,
                         R[0]@ca@T[0][1].T, R[1]@cb@T[1][0].T,
                         R[0]@cb@T[1][1].T])

    def adjoint(self, f, tables):
        R,T=tables
        a=R[0].T@(f[0]@T[0][0])+R[1].T@(f[1]@T[0][0])+R[0].T@(f[2]@T[0][1])
        b=R[1].T@(f[3]@T[1][0])+R[0].T@(f[4]@T[1][1])
        return np.stack([a*self.scales[0],b*self.scales[1]]).ravel()


def restore(directory, interior, edge):
    g,ch,physical = v.restored_quarter(directory)
    physical = rim.append_state(physical,interior)
    physical = rim.append_state(physical,edge)
    args = argparse.Namespace(**{k:directory/name for k,name in v.FILES.items()})
    # The physical field above uses the same complete 3675 native material map.
    # Reopen its reference evaluator, without resetting its nonzero saved coordinates.
    from c9e73f4a_native_cartesian import restored as reopen
    gg,cc,_=reopen(args)
    with np.load(directory/'axial-local.npz',allow_pickle=False) as s:
        fixed=JointFixed(gg,cc,s['coordinates'],s)
    return g,ch,physical,fixed


class Sample:
    def __init__(self,physical,fixed,t,u,space,profile=None):
        from c9e73f4a_postcompose import frames
        self.t,self.u,self.space=t,u,space
        self.tables=space.tables(t,u)
        self.fixed=fixed
        self.profile=profile or (lambda x: profiles(fixed,x,True))
        X,W=v.fetch(physical,t,u)
        # G_native is held fixed throughout every material solve.
        D=np.stack((X[1],X[2]),axis=-1)
        self.I=D.swapaxes(-1,-2)@D
        # frames supplies actual v,theta,A,R for the complete original P.
        _,Woriginal,P=frames(fixed,t,u)
        self.v=P[...,0]
        M=np.linalg.inv(Woriginal)
        self.P=np.stack((M[...,0,0]/P[...,2],M[...,0,1]/P[...,2],
                         M[...,1,0]/P[...,3],M[...,1,1]/P[...,3]))
        self.count=len(t)*len(u)

    def matrices(self,z,sensitivity=False):
        a,at,au,bt,bu=self.space.fields(z,self.tables)
        vv=self.v+a
        if np.min(vv)<-1e-12 or np.max(vv)>1+1e-12:
            raise ArithmeticError('material radius left the target cylinder')
        A,R,Av,Rv=self.profile(vv.ravel())
        A,R,Av,Rv=[q.reshape(vv.shape) for q in (A,R,Av,Rv)]
        vt,vu,qt,qu=self.P+np.stack((at,au,bt,bu))
        M=np.stack((A*vt,A*vu,R*qt,R*qu),axis=-1).reshape((*vv.shape,2,2))
        det=vt*qu-vu*qt
        if np.min(det)<=0:
            raise ArithmeticError('sampled material chart lost orientation')
        W=np.linalg.inv(M)
        H=W.swapaxes(-1,-2)@self.I@W
        E=H-np.eye(2)
        if not sensitivity:return E,float(det.min())
        zero=np.zeros_like(A)
        Z=np.stack((np.stack((Av*vt,Av*vu,Rv*qt,Rv*qu),axis=-1),
                    np.stack((A,zero,zero,zero),axis=-1),
                    np.stack((zero,A,zero,zero),axis=-1),
                    np.stack((zero,zero,R,zero),axis=-1),
                    np.stack((zero,zero,zero,R),axis=-1)),axis=-2).reshape((*vv.shape,5,2,2))
        L=Z@W[...,None,:,:]
        dH=-L.swapaxes(-1,-2)@H[...,None,:,:]-H[...,None,:,:]@L
        S=np.stack([dH[...,i,j]*f for (i,j),f in zip(COMPONENTS,FACTOR)],axis=-2)
        return E,S,float(det.min())

    def scalar(self,E):
        return np.stack([E[...,i,j]*f for (i,j),f in zip(COMPONENTS,FACTOR)],axis=-1)

    def score(self,z):
        E,det=self.matrices(z)
        ev=np.linalg.eigvalsh(E)
        i,j,k=np.unravel_index(abs(ev).argmax(),ev.shape)
        return dict(peak=float(abs(ev[i,j,k])),rms=float(np.mean(E**2)**.5),min_jacobian=det,
                    station=[float(self.t[i]),float(self.u[j])])

    def step(self,z,iterations,reg):
        E,S,det=self.matrices(z,True)
        e=self.scalar(E)
        mag=np.max(abs(np.linalg.eigvalsh(E)),axis=-1)
        weight=np.maximum(.06,(mag/max(float(mag.max()),1e-14))**3)
        weight=weight[...,None]/np.sqrt(self.count)
        n=self.space.size; m=e.size;root=np.sqrt(reg)
        def matvec(x):
            f=self.space.fields(x,self.tables)
            val=np.einsum('ijck,kij->ijc',S,f,optimize=True)*weight
            return np.r_[val.ravel(),root*x]
        def rmatvec(y):
            f=np.einsum('ijck,ijc->kij',S,y[:m].reshape(e.shape)*weight,optimize=True)
            return self.space.adjoint(f,self.tables)+root*y[m:]
        op=LinearOperator((m+n,n),matvec=matvec,rmatvec=rmatvec,dtype=float)
        sol=lsmr(op,np.r_[-(e*weight).ravel(),np.zeros(n)],atol=2e-9,btol=2e-9,
                 conlim=1e9,maxiter=iterations)
        report('linear_material_solve',stop=int(sol[1]),iterations=int(sol[2]),
               residual=float(sol[3]),normal_residual=float(sol[4]),condition=float(sol[6]),
               direction_norm=float(np.linalg.norm(sol[0])))
        return sol[0],op,S



def cone_step(sample,z,trust=.006,waves=6,iteration=0):
    """Full two-sided spectral cones; all material variables retain their saved values."""
    import clarabel
    from scipy import sparse
    from c9e73f4a_normal_fit import psd
    E,S,_=sample.matrices(z,True)
    S=S.copy();S[...,1,:]/=np.sqrt(2.)
    field=np.max(abs(np.linalg.eigvalsh(E)),axis=-1)
    selected=v.select(field,150,(22,9))
    radial=np.searchsorted(sample.t,np.r_[CUTS,(CUTS[1:]+CUTS[:-1])/2]).clip(0,len(sample.t)-1)
    angles=np.linspace(0,len(sample.u)-1,11,dtype=int)
    selected=np.union1d(selected,(radial[:,None]*len(sample.u)+angles).ravel())
    R,T=sample.tables;full_n=sample.space.size
    scalar=sample.scalar(E);weighted=scalar*FACTOR
    dual=np.einsum('ijck,ijc->kij',S,weighted,optimize=True)
    importance=abs(sample.space.adjoint(dual,sample.tables))
    active=np.union1d(np.argsort(importance)[-256:],np.arange(iteration%8,full_n,8))
    n=len(active)
    sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_threads=1;sett.max_iter=120
    sett.tol_feas=sett.tol_gap_abs=sett.tol_gap_rel=1e-9
    for wave in range(waves):
        i,j=np.unravel_index(selected,field.shape)
        m=len(i)
        ra=R[0][i,:,None];rt=R[1][i,:,None]
        sa,sb=sample.space.scales
        da=[(ra*T[0][0][j,None,:]).reshape(m,-1),
            (rt*T[0][0][j,None,:]).reshape(m,-1),
            (ra*T[0][1][j,None,:]).reshape(m,-1)]
        db=[(rt*T[1][0][j,None,:]).reshape(m,-1),
            (ra*T[1][1][j,None,:]).reshape(m,-1)]
        jac=[]
        for c in range(3):
            left=sum(da[k]*S[i,j,c,k,None] for k in range(3))*sa.ravel()
            right=sum(db[k]*S[i,j,c,k+3,None] for k in range(2))*sb.ravel()
            jac.append(sparse.hstack([sparse.csr_matrix(left),sparse.csr_matrix(right)],format='csr')[:,active]*trust)
        del da,db,left,right
        out=[];rhs=[];cones=[]
        for sign in (1.,-1.):
            A,b=psd(sign*E[i,j],[sign*a for a in jac],True)
            out.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in i)
        box=sparse.hstack([sparse.vstack([sparse.eye(n),-sparse.eye(n)]),sparse.csr_matrix((2*n,1))])
        out.append(box);rhs.append(np.ones(2*n));cones.append(clarabel.NonnegativeConeT(2*n))
        P=sparse.diags(np.r_[np.full(n,1e-7),0.],format='csc')
        sol=clarabel.DefaultSolver(P,np.r_[np.zeros(n),1.],sparse.vstack(out,format='csc'),np.concatenate(rhs),cones,sett).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):
            raise ArithmeticError(('material cone status',str(sol.status)))
        dz=np.zeros(full_n);dz[active]=np.array(sol.x[:-1])*trust
        scalar=np.einsum('ijck,kij->ijc',S,sample.space.fields(dz,sample.tables))
        linear=E.copy()
        linear[...,0,0]+=scalar[...,0];linear[...,0,1]+=scalar[...,1]
        linear[...,1,0]+=scalar[...,1];linear[...,1,1]+=scalar[...,2]
        err=np.max(abs(np.linalg.eigvalsh(linear)),axis=-1)
        choices=np.setdiff1d(v.select(err,120,(22,9)),selected)
        choices=choices[err.ravel()[choices]>sol.x[-1]+2e-7]
        report('full_material_cones',wave=wave,stations=m,active_columns=n,model=float(sol.x[-1]),
               whole_grid_linear_peak=float(err.max()),new_stations=len(choices),trust=trust)
        if not len(choices):break
        selected=np.union1d(selected,choices)
    return dz

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path);p.add_argument('interior',type=Path)
    p.add_argument('edge',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--design',action='store_true');p.add_argument('--method',choices=['lsmr','cone'],default='cone');p.add_argument('--resume',type=Path);p.add_argument('--trust',type=float,default=.006);p.add_argument('--modes',type=int,default=18);p.add_argument('--rounds',type=int,default=5)
    p.add_argument('--iterations',type=int,default=250);p.add_argument('--regularization',type=float,default=1e-7)
    args=p.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    profile=None
    if args.design:
        module=importlib.import_module('199e704e_construction_collar');model=module.Collar(args.directory)
        g,ch,physical,fixed,profile=model.g,model.ch,model.newphysical,model.f,model.newprofiles
        target=hashlib.sha256(json.dumps(module.PARAMS,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        parent_identity=dict(interior='R1324-'+target,edge='exact-flat-collar-'+target)
    else:
        g,ch,physical,fixed=restore(args.directory,args.interior,args.edge)
        target=METRIC;parent_identity=dict(interior=v.digest(args.interior),edge=v.digest(args.edge))
    space=MaterialSpace(args.modes)
    # Both sides of every radial knot and off-grid angular stations are retained.
    t=np.unique(np.r_[np.linspace(0,1,151),CUTS,(CUTS[1:]+CUTS[:-1])/2,g.base.ends[::3],
                      .11464285714285716,.182957672,.21280708520717953,.25390178571428573])
    u=np.unique(np.r_[np.linspace(0,np.pi/2,113),.1324,.49881291855841436,.21871847588283372])
    sample=Sample(physical,fixed,t,u,space,profile)
    z=np.zeros(space.size)
    if args.resume:
        with np.load(args.resume,allow_pickle=False) as q:
            assert np.array_equal(q['knots'],space.bs.t) and q['coefficients'].shape==(2,space.n,space.m)
            assert str(q['interior'])==parent_identity['interior'] and str(q['edge'])==parent_identity['edge'] and str(q['metric'])==target
            z=np.stack([c/s for c,s in zip(q['coefficients'],space.scales)]).ravel()
    before=sample.score(z)
    report('material_start',grid=[len(t),len(u)],columns=space.size,**before)
    # One adjoint identity and one central derivative check cover the new operator.
    rng=np.random.default_rng(199704);d=rng.normal(size=space.size);d/=np.linalg.norm(d)
    E,S,_=sample.matrices(z,True);pred=np.einsum('ijck,kij->ijc',S,space.fields(d,sample.tables))
    h=1e-5
    got=(sample.scalar(sample.matrices(z+h*d)[0])-sample.scalar(sample.matrices(z-h*d)[0]))/(2*h)
    err=float(np.max(abs(pred-got)))
    y=rng.normal(size=space.fields(d,sample.tables).shape)
    adj=abs(float(np.sum(space.fields(d,sample.tables)*y)-np.dot(d,space.adjoint(y,sample.tables))))
    if err>2e-7 or adj>2e-8:raise ArithmeticError(('new material differential',err,adj))
    report('material_differential',maximum_absolute_error=err,adjoint_error=adj)
    for it in range(args.rounds):
        dz=cone_step(sample,z,args.trust,iteration=it) if args.method=='cone' else sample.step(z,args.iterations,args.regularization)[0]
        best=None
        for alpha in (1.,.5,.25,.10,.04,.012,.004):
            try:row=sample.score(z+alpha*dz)
            except ArithmeticError:continue
            report('material_trial',iteration=it+1,alpha=alpha,**row)
            if row['peak']<before['peak']-1e-9 and (best is None or row['peak']<best[0]['peak']):
                best=row,z+alpha*dz,alpha
        if best is None:break
        before,z,alpha=best
        output=args.output/f'material-{it+1}.npz'
        np.savez_compressed(output,coefficients=np.stack([c*s for c,s in zip(z.reshape(2,space.n,space.m),space.scales)]),
                            knots=space.bs.t,underlying_material=AXIAL,metric=target,cap_metric=CAP,
                            **parent_identity)
        report('material_accepted',iteration=it+1,alpha=alpha,sha256=v.digest(output),**before)
    if not np.any(z):return
    # A separate offset grid does not share either native sampling mesh.
    tf=np.unique(np.r_[t,(t[:-1]+.371*np.diff(t)),g.base.ends])
    uf=np.unique(np.r_[u,u[:-1]+.371*np.diff(u)])
    scores=[]
    for ti in np.array_split(tf,12):
        hold=Sample(physical,fixed,ti,uf,space,profile)
        scores.append((hold.score(np.zeros_like(z)),hold.score(z)))
    report('material_holdout',grid=[len(tf),len(uf)],
           parent_peak=max(a['peak'] for a,b in scores),final_peak=max(b['peak'] for a,b in scores),
           smallest_jacobian=min(b['min_jacobian'] for a,b in scores),
           whole_continuous_certificate=False)


if __name__=='__main__':
    main()

