"""Move all rolling elbow spheres using restored polar charts, with a true physical field and two complete material coordinates."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, lsq_linear
from scipy.sparse import coo_matrix,vstack,diags,eye
from scipy.spatial import cKDTree
import r938_uniformize_the_entire_compact_elbow_sphere_at_each_time_with_polar_harmonic_tails_and_a_global_material_tensor as h

TWOPI=2*np.pi
D0=7.052653
RTEST=.1*D0
RADIAL_CENTERS=np.array([-4.1,-1.4,1.4,4.1])
LABEL_WIDTH=2.8
WORLD_WIDTH=1.7


def load_frame(folder,file):
    a=np.load(folder/file);f=h.Sphere.__new__(h.Sphere)
    f.t=float(a['t']);f.ext=float(a['ext']);f.drop=float(a['drop']);f.scale=float(a['scale'])
    f.body=h.src.Circular(.08,.97);f.polar=h.PolarDomain();f.coeff=a['coeff']
    f.spline=h.BSpline(a['knots'],np.eye(len(f.coeff)),int(a['k']))
    f.order=(f.coeff.shape[1]-1)//2;f.keys=np.repeat(np.arange(f.order+1),2)[1:]
    f.ends=(f.spline(np.array([-h.XC,h.XC]))@f.coeff.reshape(len(f.coeff),-1)).reshape(2,-1,2)
    f.mean=a['mean']
    return f


def label_basis(w,u):
    radial=np.exp(-.5*((w[:,None]-RADIAL_CENTERS)/LABEL_WIDTH)**2)
    dw=radial*(RADIAL_CENTERS-w[:,None])/LABEL_WIDTH**2
    nu=h.material_angle(u,2);dnu=h.material_angle(u,2,1)
    prod=lambda a,b:(a[:,:,None]*b[:,None,:]).reshape(len(w),-1)
    return (np.c_[np.ones(len(w)),prod(radial,nu)],np.c_[np.zeros(len(w)),prod(dw,nu)],
            np.c_[np.zeros(len(w)),prod(radial,dnu)])


def gaussian(Y,centers):
    d=Y[:,None,:]-centers[None,:,:];k=np.exp(-.5*np.sum(d*d,axis=2)/WORLD_WIDTH**2)
    return k,-k[:,:,None]*d/WORLD_WIDTH**2,d


class World:
    def __init__(self,frame):
        self.f=frame;self.steps=[]
        s,u=np.meshgrid(np.linspace(-.87,.87,5)*h.src.CUT,np.array([0.,2*np.pi/3,4*np.pi/3]),indexing='ij')
        self.centers=frame.body.true_jets(s,u,frame.t,frame.ext,frame.drop,'symmetric')[0]
        self.n=len(self.centers)*3+42
    def add(self,direction,amount):
        nc=len(self.centers)*3
        self.steps.append((amount*direction[:nc].reshape(-1,3),amount*direction[nc:nc+21],amount*direction[nc+21:]))
    def labels(self,w,u):
        J=np.tile(np.eye(2),(len(w),1,1))
        for _,a,b in reversed(self.steps):
            B,Bw,Bu=label_basis(w,u)
            w=w+B@a
            q0=Bw@a+1;q1=Bu@a
            B,Bw,Bu=label_basis(w,u)
            u=u+B@b
            r0=Bw@b;r1=Bu@b+1
            K=np.stack([q0,q1,r0*q0,r1+r0*q1],axis=1).reshape(-1,2,2)
            J=K@J
        return w,u+np.pi*self.f.t/2,J
    def move(self,Y,T,V=None):
        for C,_,_ in self.steps:
            G,P,d=gaussian(Y,self.centers)
            J=np.eye(3)[None]+np.einsum('ci,ncj->nij',C,P)
            if V is not None:
                dt=np.einsum('ncj,njk->nck',d,T)/WORLD_WIDTH**2
                gram=np.swapaxes(T,1,2)@T/WORLD_WIDTH**2
                quad=dt[:,:,:,None]*dt[:,:,None,:]-gram[:,None,:,:]
                V=np.einsum('nij,njab->niab',J,V)+np.einsum('ci,nc,ncab->niab',C,G,quad)
            Y=Y+G@C;T=J@T
        return Y,T,V
    def actual(self,w,u):
        fw,fu,L=self.labels(w,u);x,J,err=self.f.inverse(fw,fu)
        s,rho,outer=self.f.polar.material(x[:,0]);Y,ys,yu,*_=self.f.body.true_jets(s,x[:,1]-self.f.t*np.pi/2,self.f.t,self.f.ext,self.f.drop,'symmetric')
        D=np.stack([ys*rho[:,None],yu],axis=2)@np.linalg.solve(J,L)
        Y,D,_=self.move(Y,D)
        return Y,D,np.swapaxes(D,1,2)@D
    def geom(self,ns,nu,phase):
        f=self.f;layers=h.source_breaks()*h.A
        s=np.unique(np.r_[np.linspace(-h.src.RAD,h.src.RAD,ns+2)[1:-1],layers,(layers[:-1]+layers[1:])/2])
        uv=TWOPI*(np.arange(nu)+phase)/nu;S,U=np.meshgrid(s,uv,indexing='ij')
        Y,ys,yu,aa,ab,bb=f.body.true_jets(S,U,f.t,f.ext,f.drop,'symmetric')
        T=np.stack([ys,yu],axis=2);V=np.stack([aa,ab,ab,bb],axis=2).reshape(len(Y),3,2,2)
        Y,T,V=self.move(Y,T,V)
        N=np.cross(T[:,:,0],T[:,:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        I=np.swapaxes(T,1,2)@T;II=np.einsum('nj,njkl->nkl',N,V)
        W=np.linalg.inv(np.linalg.cholesky(I));ev=np.linalg.eigvalsh(W@II@np.swapaxes(W,1,2))
        tree=cKDTree(Y);balls=[]
        for sign in [-1,1]:
            dd,ix=tree.query(Y+sign*RTEST*N,k=2)
            balls.append(float(RTEST-np.min(np.where(ix[:,0]==np.arange(len(Y)),dd[:,1],dd[:,0]))))
        return float(np.abs(ev).max()),balls


def nominal(rows):
    unit=rows/np.sqrt(np.linalg.det(rows))[:,:,None,None]
    b=unit.mean(axis=0);b=b/np.sqrt(np.linalg.det(b))[:,None,None]
    W=np.linalg.inv(np.linalg.cholesky(b));E=np.linalg.eigvalsh(W[None]@rows@np.swapaxes(W,1,2)[None])
    # Use smooth power means of the normalized eigenvalues, avoiding moving active representatives.
    log=np.log(E);from scipy.special import logsumexp
    a=48.;n=2*len(rows)
    hi=(logsumexp(a*log,axis=(0,2))-np.log(n))/a
    lo=-(logsumexp(-a*log,axis=(0,2))-np.log(n))/a
    m=(np.exp(lo)+np.exp(hi))/2
    rel=E/m[None,:,None]
    return b,rel,max(float(np.max(rel)-1),float(1-np.min(rel)))


def sample(worlds,w,u):
    data=[f.actual(w,u) for f in worlds]
    b,ev,err=nominal(np.array([r[2] for r in data]))
    wh=np.unravel_index(np.argmax(np.abs(ev-1)),ev.shape)
    return data,b,err,(int(wh[0]),float(w[wh[1]]),float(u[wh[1]]))


def direction(worlds,w,u,cfg):
    data,b,base,_=sample(worlds,w,u);N=len(w);J=len(worlds);nc=worlds[0].n
    K=cfg['angles'];a=np.pi*(np.arange(K)+.17)/K
    v=np.linalg.solve(np.swapaxes(np.linalg.cholesky(b),1,2),np.tile(np.array([np.cos(a),np.sin(a)])[None],(N,1,1)))
    B,Bw,Bu=label_basis(w,u);rows=[];cols=[];vals=[];right=[];rnum=0
    for j,(f,(X,T,I)) in enumerate(zip(worlds,data)):
        # Material Lie derivative in these actual coordinates; difference only of derivative columns, final spatial reads exact.
        HH=cfg['derivative_step']
        dI=[(f.actual(w+hw,u+hu)[2]-f.actual(w-hw,u-hu)[2])/(2*HH) for hw,hu in [(HH,0),(0,HH)]]
        A=np.einsum('nij,njk->nik',T,v);stretch=np.sum(A*A,axis=1);y=np.log(stretch)
        ga,grad,_=gaussian(X,f.centers);da=np.einsum('nci,nik->nkc',grad,A)
        phys=(2*da[:,:,:,None]*np.swapaxes(A,1,2)[:,:,None,:]/stretch[:,:,None,None]).reshape(N,K,-1)
        Iv=I@v
        derivs=[]
        slope=Bw[:,None,:]*v[:,0,:,None]+Bu[:,None,:]*v[:,1,:,None]
        for k in [0,1]:
            q=np.einsum('nik,nij,njk->nk',v,dI[k],v)
            derivs.append((B[:,None,:]*q[:,:,None]+2*Iv[:,k,:,None]*slope)/stretch[:,:,None])
        D=np.concatenate([phys,*derivs],axis=2).reshape(-1,nc)
        for sg in [-1,1]:
            nrow=len(D);idx=np.arange(rnum,rnum+nrow)
            rows.extend([np.repeat(idx,nc),idx,idx]);cols.extend([np.tile(j*nc+np.arange(nc),nrow),J*nc+np.repeat(np.arange(N),K),np.full(nrow,J*nc+N)])
            vals.extend([(sg*D).ravel(),np.full(nrow,-sg),-np.ones(nrow)]);right.extend(-sg*y.ravel());rnum+=nrow
    mat=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(rnum,J*nc+N+1)).tocsr()
    cost=np.r_[np.zeros(J*nc+N),1.]
    bounds=[]
    for j,f in enumerate(worlds):
        n=len(f.centers)*3
        bounds.extend(([(0,0)] if j==0 else [(-cfg['physical_trust'],cfg['physical_trust'])])*n)
        bounds.extend([(-cfg['material_trust'],cfg['material_trust'])]*42)
    bounds.extend([(None,None)]*N+[(0,None)])
    # Remove all signed duplicates and center the true target independently at each material station.
    nr=N*K
    ids=np.concatenate([np.arange(2*j*nr+nr,2*j*nr+2*nr) for j in range(J)])
    model=mat[ids,:J*nc+N];obs=-np.asarray(right)[ids]
    obs=obs.reshape(J,N,K);center=(obs.max(axis=(0,2))+obs.min(axis=(0,2)))/2
    residual=obs-center[None,:,None];scale=max(.04,np.quantile(np.abs(residual),.92))
    score=np.abs(residual)
    # Each time contributes independent station neighborhoods on the moving sphere.
    active=[]
    for j in range(J):
        order=np.argsort(score[j].max(axis=1))
        for ii in np.unique(np.r_[order[-38:],order[::max(1,N//19)]]):
            active.extend(j*nr+ii*K+x for x in np.unique([np.argmax(score[j,ii]),np.argmin(residual[j,ii]),np.argmax(residual[j,ii])]))
    active=np.unique(active);dr=residual.ravel()[active]
    wt=.45+np.minimum(2.6,(abs(dr)/scale)**2)
    # The scalar in each station is an actual free update to the common conformal scale.
    # Restrict to represented columns and eliminate the prescribed initial spatial columns.
    bound=np.array([(.15 if j>=J*nc else max(abs(bounds[j][0]),abs(bounds[j][1]))) for j in range(J*nc+N)])
    B=model[active].multiply(wt[:,None]).tocsr();strength=np.sqrt(np.asarray(B.multiply(B).sum(axis=0)).ravel())
    keep=np.flatnonzero((bound>0)&(strength>1e-11));unit=bound[keep]
    A=B[:,keep]@diags(unit);rhs=-wt*dr
    eta=.012;A=vstack([A,eta*eye(len(keep))],format='csr')
    opt=lsq_linear(A,np.r_[rhs,np.zeros(len(keep))],bounds=(-1.,1.),method='trf',lsq_solver='lsmr',
        max_iter=16,lsmr_tol=3e-4,tol=1e-5,lsmr_maxiter=85)
    if not np.all(np.isfinite(opt.x)):raise RuntimeError(opt.message)
    dx=np.zeros(J*nc+N);dx[keep]=unit*opt.x
    after=dr+model[active]@dx
    print('NEW_SPARSE_HARMONIC_DIRECTION',len(active),len(keep),int(opt.status),float(opt.cost),float(np.max(abs(after))),flush=True)
    return dx[:J*nc].reshape(J,nc),float(np.max(abs(after))),base

def label_limit(z,world):
    n=len(world.centers)*3;a=z[n:n+21];b=z[n+21:]
    # Derivatives of all Gaussian plane factors attain their maximum at one width.
    W=np.sum(np.abs(a[1:]))/(LABEL_WIDTH*np.sqrt(np.e))
    U=np.sum(np.abs(b[1:])*np.tile([0,1,1,2,2],len(RADIAL_CENTERS)))
    return max(float(W),float(U))


def global_lower(worlds):
    r=.7315
    for k in range(len(worlds[0].steps)):
        S=max(np.sum(np.linalg.norm(world.steps[k][0],axis=1)) for world in worlds)
        a=S/(WORLD_WIDTH*np.sqrt(np.e));b=S/WORLD_WIDTH**2
        if a>=1:return 0.
        r=r*(1-a)**2/(1+a+b*r)
    return float(r)


def grid(cfg,j):
    w=np.linspace(-h.XC-1.8,h.XC+1.8,cfg[0])+.003*j
    w=np.unique(np.r_[w,0.,-h.XC-7,h.XC+7])
    u=(np.arange(cfg[1])+.173*j)*TWOPI/cfg[1]
    W,U=np.meshgrid(w,u,indexing='ij')
    return W.ravel(),U.ravel()


def end_report(worlds):
    poles=[]
    for w in worlds:
        f=w.f;P=f.body.true_jets(np.array([-h.src.RAD,h.src.RAD]),np.zeros(2),f.t,f.ext,f.drop,'symmetric')[0]
        P,_,_=w.move(P,np.zeros((2,3,2)))
        poles.append(float(np.linalg.norm(P[0]-P[1])))
    return dict(polar_chords=poles,material_lower=(poles[-1]-poles[0])/2,
                hausdorff_lower=(poles[-1]-D0)/2)


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);old=Path(cfg['prior_path'])
    import hashlib
    summary=(old/'summary.json').read_bytes()
    if hashlib.sha256(summary).hexdigest()!=cfg['prior_summary']:raise RuntimeError('prior arrays on mismatched run')
    worlds=[World(load_frame(old,'polar_chart_'+str(i)+'.npz')) for i in range(1,10)]
    for j,w in enumerate(worlds):
        v=np.zeros(w.n)
        if j:
            off=w.centers-[0.,0.,.2];v[:45]=(.003*j/8*np.stack([off[:,0]*.3,-off[:,1]*.4,np.sin(off[:,0]+.5*off[:,1])],axis=1)).ravel()
        w.add(v,1.)
    stages=[];recovery=dict(restored_prior_hash=cfg['prior_summary'],previous_run=47465856486,
        previous_run_scientific_output='initial common tensor only, no retained direction')
    (out/'summary.json').write_text(json.dumps(recovery)+'\n')
    for stage in range(cfg['stages']):
        w,u=grid(cfg['training'],stage)
        if stage:
            w=np.r_[w,[hit[1] for hit in recent]];u=np.r_[u,[hit[2] for hit in recent]]
        if stage==0:
            A,B=grid(cfg['accepted_grid'],0)
            base=sample(worlds,A,B)
            print('ORIGINAL_SMOOTH_COMMON_TENSOR',base[2],base[3],flush=True)
        z,lp,lin=direction(worlds,w,u,cfg)
        A,B=grid(cfg['accepted_grid'],0)
        baseline=sample(worlds,A,B)[2]
        limit=max(label_limit(d,ww) for d,ww in zip(z,worlds))
        amounts=[];win=None
        for scale in cfg['amplitudes']:
            f=min(scale,.8/max(limit,1.e-12))
            for ww,d in zip(worlds,z):ww.add(d,f)
            error=sample(worlds,A,B)[2]
            geom=[x.geom(*cfg['shape_grid'],phase=.071*stage) for x in worlds]
            k=max(ky for ky,_ in geom);bad=max(max(q) for _,q in geom)
            legal=(error<baseline and k<cfg['k_guard'] and bad<cfg['penetration_guard'])
            if legal and (win is None or win['error']>error):win=dict(scale=f,error=error)
            amounts.append([f,error,k,bad,bool(legal)])
            for ww in worlds:ww.steps.pop()
        if win is not None:
            for ww,d in zip(worlds,z):ww.add(d,win['scale'])
        rows=[]
        for i,layout in enumerate(cfg['check_grids']):
            W,U=grid(layout,i+1);dat,bb,er,hit=sample(worlds,W,U)
            rows.append([er,hit])
        recent=[row[1] for row in rows]
        rec=dict(stage=stage,working_before=baseline,active_lp=lp,training=lin,amounts=amounts,accepted=win,held=rows)
        stages.append(rec);print('NEW_WHOLE_WORLD_STAGE',json.dumps(rec,default=lambda v:v.item()),flush=True)
        recovery.update(stages=stages,whole_time_geometric_lower=global_lower(worlds),endpoints=end_report(worlds))
        (out/'summary.json').write_text(json.dumps(recovery,indent=2,default=lambda v:v.item())+'\n')
        co=np.array([[np.r_[C.ravel(),a,b] for C,a,b in x.steps] for x in worlds])
        np.savez_compressed(out/'new_true_shapes_and_material_coordinate_steps.npz',controls=co,centers=np.array([x.centers for x in worlds]))
    final=[]
    for j,test in enumerate(cfg['final']):
        w,u=grid(test,j+1)
        # Sample materially transported shoulder neighborhoods on the unchanged charts and true held grids.
        for ww in worlds:
            e=h.source_breaks();us=TWOPI*(np.arange(12)+.11*j)/12
            xx,uu=np.meshgrid(np.unique(np.r_[e,(e[1:]+e[:-1])/2]),us,indexing='ij')
            y,_=ww.f.chart(xx.ravel(),uu.ravel())
            w=np.r_[w,y[:,0]];u=np.r_[u,y[:,1]-np.pi*ww.f.t/2]
        data,b,err,hit=sample(worlds,w,u)
        vals=[x.geom(*cfg['fine_shape'][j],phase=.215+.173*j) for x in worlds]
        final.append(dict(points=len(w),error=err,hotspot=hit,shape=vals,
                     max_curvature=max(a for a,bb in vals),max_penetration=max(max(bb) for a,bb in vals)))
    recovery['final']=final;recovery['r_test']=RTEST
    print('NINE_ACTUAL_ELBOW_WORLDS',json.dumps(recovery),flush=True)
    (out/'summary.json').write_text(json.dumps(recovery,indent=2,default=lambda v:v.item())+'\n')

if __name__=='__main__':main()
