"""Independent near-diameter material corrections with exact projected second jets and actual moving physical surfaces."""
from pathlib import Path
import hashlib,io,itertools,json,time,zipfile
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr
from ambient_basis import WholeAmbientBasis,farthest_indices
from binary_log import BinaryLogMetric
from marked_map import Stable,project_six,world
from original_projection import TrueNearestProjection
from floating import Model as PhysicalModel,read as read_maps,tb
from seed import shape

R=.43570
DELT=.74
ELEMENT=BSpline.basis_element(np.arange(5),extrapolate=False)
DERIV=[ELEMENT,ELEMENT.derivative(1),ELEMENT.derivative(2)]
OFF=np.asarray(list(itertools.product(range(4),repeat=3))).T

def read_physical():
    raw=Path('moving.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='f737d396863905c0343b771ed057a0efe5f7f875c860b7670e5a3619833ad557'
    a=zipfile.ZipFile(io.BytesIO(raw))
    return np.load(io.BytesIO(a.read(next(n for n in a.namelist() if n.endswith('34355-world-fields-and-diameter-pair.npz')))))

class Cubic:
    def __init__(self,w,origin,dims,spacing):
        self.dims=tuple(dims);self.w=w
        X=w[:,0];T=w[:,1:3];n=len(X)
        y=(X-origin)/spacing
        starts=np.floor(y).astype(int)-1
        choice=starts[:,:,None]+np.arange(4)
        if np.min(choice)<0 or np.max(choice-np.asarray(dims)[None,:,None])>=0:raise ArithmeticError('outside spline array')
        pos=y[:,:,None]-choice+2
        ax=np.stack([np.nan_to_num(f(pos))/spacing**j for j,f in enumerate(DERIV)])
        ix=[choice[:,j,OFF[j]] for j in range(3)]
        cols=np.ravel_multi_index(tuple(ix),dims)
        active,local=np.unique(cols,return_inverse=True);self.active=active
        indptr=64*np.arange(n+1);ij=local.ravel()
        def sp(v):
            return csr_matrix((v.ravel(),ij,indptr),shape=(n,len(active)))
        def prod(p,q,r):
            return ax[p,:,0,:][:,OFF[0]]*ax[q,:,1,:][:,OFF[1]]*ax[r,:,2,:][:,OFF[2]]
        self.v=sp(prod(0,0,0))
        g=np.stack([prod(1,0,0),prod(0,1,0),prod(0,0,1)],axis=2)
        h=np.empty((n,64,3,3))
        for a in range(3):
            for b in range(a,3):
                orders=np.bincount([a,b],minlength=3)
                h[:,:,a,b]=h[:,:,b,a]=prod(*orders)
        self.t=[sp(np.einsum('nki,ni->nk',g,T[:,a])) for a in range(2)]
        self.h=[sp(np.einsum('nki,ni->nk',g,w[:,3+j])+np.einsum('ni,nkij,nj->nk',T[:,a],h,T[:,b],optimize=True))
                for j,(a,b) in enumerate(((0,0),(0,1),(1,1)))]
    def fields(self,C):
        return np.stack([a@C for a in [self.v,*self.t,*self.h]],axis=1)
    def dense(self,C):
        a=np.zeros((np.prod(self.dims),3))
        a[self.active]=C
        return a.reshape((*self.dims,3))
    def bounds(self,C):
        a=self.dense(C)
        d=float(np.linalg.norm(a,axis=-1).max());limits=[]
        for j in range(3):
            pad=[(0,0)]*4;pad[j]=(1,1)
            limits.append(float(np.linalg.norm(np.diff(np.pad(a,pad),axis=j),axis=-1).max()/DELT))
        l=float(np.linalg.norm(limits))
        trans=np.sqrt(max(0.,1-(2*d/R)**2))-l
        return d,l,trans

def physical(W,ph,C):
    b=WholeAmbientBasis(W,ph.centers,1.35,origin=ph.origin,linear_scale=2.,background=.003)
    return W+b.eval(C)

def spatial_derivatives(X,ph,C):
    n=len(X);J=np.zeros((n,3,3));H=np.zeros((n,3,3,3))
    for a,b in ((0,1),(1,2),(2,0)):
        ww=np.zeros((n,6,3));ww[:,0]=X
        ww[:,1,a]=1;ww[:,2,b]=1
        yy=physical(ww,ph,C)
        J[:,:,a]=yy[:,1];J[:,:,b]=yy[:,2]
        H[:,:,a,a]=yy[:,3];H[:,:,a,b]=H[:,:,b,a]=yy[:,4];H[:,:,b,b]=yy[:,5]
    return J,H

def score(A,B):
    m=BinaryLogMetric(np.stack([A,B]))
    s=np.sum(m.loge**2,axis=1)
    return float(np.mean(.5*s+.25*s*s)),m.diagnostics()

class Direction:
    def __init__(self,W,q,sp,ph,C,G0,train,marks,terminal,limit):
        X=W[:,0];T=W[:,1:3];self.sp=sp;self.train=train
        Y=physical(W,ph,C);self.Y=Y
        J,H=spatial_derivatives(X,ph,C)
        g=q['gradient'];hn=q['hessian'];ng=np.linalg.norm(g,axis=1);N=g/ng[:,None]
        P=np.eye(3)[None]-N[:,:,None]*N[:,None,:]
        dN=np.einsum('nij,njk,nak->nai',P,hn,T,optimize=True)/ng[:,None,None]
        self.JP=J@P
        a=-(dN[:,:,:,None]*N[:,None,None,:]+N[:,None,:,None]*dN[:,:,None,:])
        self.M=np.einsum('nij,najk->naik',J,a,optimize=True)+np.einsum('nijk,nak,njl->nail',H,T,P,optimize=True)
        target=np.stack([Y[train],G0[train]])
        tem=BinaryLogMetric(target);weight=1+np.sum(tem.loge**2,axis=1)
        self.metric=BinaryLogMetric(target,weight)
        self.nctrl=len(sp.active);self.sz=3*self.nctrl
        self.zero=np.zeros_like(target)
        self.L=self.metric.residual()
        self.worst=False
        if terminal:
            u=Y[marks[1],0]-Y[marks[0],0];length=np.linalg.norm(u);u/=length
            load=np.zeros_like(X);load[marks[1]]=self.JP[marks[1]].T@u;load[marks[0]]=-self.JP[marks[0]].T@u
            self.markgrad=(sp.v.T@load).ravel()
            self.slack=limit-length
        else:self.markgrad=None
    def j(self,d):
        C=d.reshape(-1,3);v=self.sp.v@C
        vt=np.stack([a@C for a in self.sp.t],axis=1)
        dY=np.einsum('nij,naj->nai',self.JP,vt,optimize=True)+np.einsum('naij,nj->nai',self.M,v,optimize=True)
        w=self.zero.copy();w[0,:,1:3]=dY[self.train]
        return self.metric.jvp(w).ravel()
    def jt(self,l):
        tt=self.metric.vjp(l.reshape(self.L.shape))[0,:,1:3]
        a=np.zeros((len(self.Y),2,3));a[self.train]=tt
        v=np.einsum('naij,nai->nj',self.M,a,optimize=True)
        vt=np.einsum('nij,nai->naj',self.JP,a,optimize=True)
        return (self.sp.v.T@v+sum(self.sp.t[j].T@vt[:,j] for j in range(2))).ravel()
    def solve(self):
        A=LinearOperator((self.L.size,self.sz),matvec=self.j,rmatvec=self.jt,dtype=float)
        d=lsmr(A,-self.L.ravel(),damp=.018,maxiter=70,atol=1e-6,btol=1e-6)[0]
        if self.markgrad is not None:
            row=self.markgrad;excess=row@d-.60*self.slack
            if excess>0:d-=excess*row/max(row@row,1e-20)
        return d.reshape(-1,3)

def held_replay(ctrl,E,P,keep):
    w=ctrl['reference_six'][keep].copy();warm=ctrl['reference_mean'][keep].copy();ws=[w.copy()]
    keys=('center','O','translation','sigma','coeff','anchors')
    n=len(ctrl['coeff'])
    for j in range(n):
        p={k:ctrl[k][j] for k in keys}
        y,_,_=world(w,p);w,q,_=project_six(E,P,y,w[:,0],warm);warm=q['mean']
        if (j+1)%(n//6)==0:ws.append(w.copy())
    return np.array(ws)

def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    D,ctrl=read_maps();old=read_physical();ph=PhysicalModel(D,ctrl);E=Stable(ctrl['centers'])
    P=TrueNearestProjection(E,R,tolerance=3e-10,max_iterations=15)
    Z=old['coefficients'].ravel();allscale=[]
    for scale in (1.,.92,.82,.70,.55,.38,.2,0.):
        st,_=ph.full(scale*Z,np.linspace(0,1,37));allscale.append([scale,st['geometry_violation']])
        if st['geometry_violation']<=1.5e-6:break
    Z*=scale
    controls=ph.coef(Z,ph.tm)
    pool=np.setdiff1d(np.arange(len(ph.ref)),ph.ids)
    hold=pool[farthest_indices(ph.ref[pool,0],390)]
    hw=held_replay(ctrl,E,P,hold)
    base=np.concatenate([ph.base,hw],axis=1);n0=ph.base.shape[1]
    train=np.arange(n0);held=np.arange(n0,base.shape[1]);marks=ph.marks
    X=ph.ref[:,0];origin=X.min(axis=0)-3.4*DELT
    dims=np.ceil((X.max(axis=0)-origin)/DELT).astype(int)+5
    G0=physical(base[0],ph,controls[0])
    length0=float(np.linalg.norm(np.diff(G0[marks,0],axis=0)))
    limit=length0-.6*4.346153-.0015
    outputs=[G0.copy()];raws=[base[0].copy()];rounds=[];maps=[];jetcheck=[]
    for j in range(1,7):
        w=base[j].copy();q=E.evaluate(w[:,0]);c=controls[j];Y=physical(w,ph,c)
        rec=[];layers=[];checks=[];before=[score(Y[x],G0[x]) for x in [train,held]]
        for it in range(16):
            spl=Cubic(w,origin,dims,DELT);dr=Direction(w,q,spl,ph,c,G0,train,marks,j==6,limit)
            cur=score(Y[train],G0[train])[0];d=dr.solve()
            if it==0:
                rng=np.random.default_rng(700+j);v=rng.normal(size=dr.sz);v/=np.linalg.norm(v)
                ld=rng.normal(size=dr.L.size);adj=abs(dr.j(v)@ld-v@dr.jt(ld))
                assert adj<2e-8,adj
                dm=spl.fields(v.reshape(-1,3));h=3e-5;kr=[]
                for sign in (1,-1):
                    wp,_,_=project_six(E,P,w+sign*h*dm,w[:,0],q['mean'])
                    phys=physical(wp,ph,c)
                    met=BinaryLogMetric(np.stack([phys[train],G0[train]]),dr.metric.sqrt_weight**2)
                    kr.append(met.residual().ravel())
                fd=np.linalg.norm((kr[0]-kr[1])/(2*h)-dr.j(v))/max(1e-8,np.linalg.norm(dr.j(v)))
                checks.append([float(adj),float(fd)])
            amp=1.
            while amp>1/4096:
                dmax,lip,tr=spl.bounds(amp*d)
                if dmax<R*.22 and lip<.65 and tr>.23:break
                amp*=.75
            ok=False;trials=[]
            for f in (1.,.67,.4,.22,.10,.04,.01):
                step=amp*f
                vec=spl.fields(step*d)
                w1,q1,_=project_six(E,P,w+vec,w[:,0],q['mean'])
                yy=physical(w1,ph,c);cost,met=score(yy[train],G0[train])
                end=float(np.linalg.norm(np.diff(yy[marks,0],axis=0)))
                trials.append([step,cost,end])
                if cost<cur-1e-9 and (j!=6 or end<=limit+2e-8):
                    dmax,lip,tr=spl.bounds(step*d)
                    layers.append(spl.dense(step*d));w=w1;q=q1;Y=yy
                    rec.append(dict(cost=cost,trial=step,bounds=[dmax,lip,tr],terminal_chord=end,
                        peak=met['maximum_relative_gram_error'],held=score(Y[held],G0[held])[1]))
                    ok=True;break
            if not ok:break
        after=[score(Y[x],G0[x]) for x in [train,held]]
        rounds.append(dict(j=j,before=before,after=after,accepted=len(layers),records=rec,adjoint_and_fd=checks))
        maps.append(layers);outputs.append(Y);raws.append(w);jetcheck.extend(checks)
        print('PROJECTED_CUBIC_REGISTERED_PHASE',j,'steps',len(layers),'cost',before[0][0],after[0][0],
              'peak',after[0][1]['maximum_relative_gram_error'],'held',after[1][1],flush=True)
    ww=np.array(outputs);raw=np.array(raws)
    maxsteps=max(len(q) for q in maps)
    dense=np.zeros((7,maxsteps,*dims,3))
    for j,ll in enumerate(maps,1):
        if ll:dense[j,:len(ll)]=ll
    # At intermediate times interpolate each dense control array piecewise linearly between adjacent phase anchors.
    # Displacement and derivative bounds are convex in the controls; uniform bound below is recomputed over all anchors.
    small=[]
    for k in range(maxsteps):
        mx=0.;ml=0.
        for j in range(7):
            a=dense[j,k];mx=max(mx,float(np.linalg.norm(a,axis=-1).max()))
            der=[]
            for i in range(3):
                pad=[(0,0)]*4;pad[i]=(1,1)
                der.append(np.linalg.norm(np.diff(np.pad(a,pad),axis=i),axis=-1).max()/DELT)
            ml=max(ml,float(np.linalg.norm(der)))
        small.append([mx,ml,float(np.sqrt(max(0,1-(2*mx/R)**2))-ml)])
    assert all(z[2]>.1 for z in small),small
    full=ph.metric(ww[:,:n0]).diagnostics();rest=ph.metric(ww[:,n0:]).diagnostics()
    actual=ph.geo(Z,np.linspace(0,1,37))
    sr=dict(runtime=time.monotonic()-tic,geometry_scales=allscale,accepted_physical_scale=scale,
       geometric_reference_same_for_all_projected_relabels=st,material_count=n0,held_count=len(held),
       full_metric=full,held_metric=rest,phase=rounds,smallness_over_all_continuous_times=small,
       initial_chord=length0,terminal_chord=float(np.linalg.norm(np.diff(ww[-1,marks,0],axis=0))),
       total_variation_projection_derivative_checks=jetcheck,
       definition='Separate cubic material corrections on the original analytic sphere, followed by the actual moving physical shape including its free initial coefficient. All projected cubic control sections interpolate in real time; zero-padded empty later layers are exact identity.')
    (out/'summary.json').write_text(json.dumps(sr,indent=2)+'\n')
    np.savez_compressed(out/'independent-material-corrections-on-the-true-floating-initial-and-later-thick-sphere-family.npz',
         raw_material=raw,physical_material=ww,actual_geometry=actual,geometry_times=np.linspace(0,.3,37),
         phase_times=np.linspace(0,.3,7),original_base=base,reference_ids=np.r_[ph.ids,hold],
         training=train,held=held,mark_indices=marks,cubic_controls=dense,origin_spline=origin,
         spacing=DELT,physical_coefficients=Z.reshape(ph.shape),physical_centers=ph.centers,physical_origin=ph.origin)
    print('MATERIAL_BLOCK_TRUE_RETURN',json.dumps({k:sr[k] for k in ('runtime','accepted_physical_scale','initial_chord','terminal_chord','full_metric','held_metric')}),flush=True)
if __name__=='__main__':
    main()
