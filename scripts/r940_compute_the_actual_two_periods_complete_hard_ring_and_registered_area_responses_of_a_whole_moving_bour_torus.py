"""The registered hard ring, conformal periods and actual area density of each complete physical Bour torus."""
from pathlib import Path
import ast,json,types,sys
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
from scipy.optimize import minimize
from scipy.ndimage import map_coordinates

dep='r940_price_the_intrinsic_periods_and_normalize_the_area_of_the_five_step_torus_before_relabeling_it'
mod=types.ModuleType(dep);mod.np=np
parsed=ast.parse(Path('period_base.py').read_text())
defs=[x for x in parsed.body if isinstance(x,ast.FunctionDef) and x.name in ('waves','gradient','minusdiv')]
assert len(defs)==3
exec(compile(ast.fix_missing_locations(ast.Module(body=defs,type_ignores=[])),'<pinned-torus-gradient>', 'exec'),mod.__dict__)
sys.modules[dep]=mod
from exact_periods import Periods
from sections import local,signed_witness
TAU=2*np.pi
norm=lambda x:np.linalg.norm(x,axis=-1)
def q_interp(u,q,W,U,Q):
    # Periodic quintic in q from value, first and second physical derivatives; every original angular mode is evaluated.
    n=len(u);qq=(Q-q[0])%TAU+q[0]
    jj=np.searchsorted(q,qq,side='right')-1; nextj=(jj+1)%len(q)
    h=(q[nextj]-q[jj])%TAU;s=(qq-q[jj])/h;h=h[None,:,None];s=s[None,:,None]
    a=W[:,jj,0,:].astype(float);b=h*W[:,jj,2,:];c=h*h*W[:,jj,5,:]*.5
    A=W[:,nextj,0,:]-a-b-c;B=h*W[:,nextj,2,:]-b-2*c;C=h*h*W[:,nextj,5,:]-2*c
    d=10*A-4*B+C/2;e=-15*A+7*B-C;f=6*A-3*B+C/2
    y=a+s*(b+s*(c+s*(d+s*(e+s*f))))
    z=(b+s*(2*c+s*(3*d+s*(4*e+s*5*f))))/h
    w=(2*c+s*(6*d+s*(12*e+s*20*f)))/(h*h)
    stack=np.stack([y,z,w],axis=2);ft=np.fft.fft(stack,axis=0)/n
    k=np.fft.fftfreq(n,1/n);phase=np.exp(1j*np.outer(U,k))
    def interp(ind,ord):
        return np.tensordot(phase*((1j*k)**ord)[None,:],ft[:,:,ind],axes=(1,0)).real
    return np.stack([interp(0,0),interp(0,1),interp(1,0),interp(0,2),interp(1,1),interp(2,0)],axis=-2)
def basis(U,Q):
    u,q=np.meshgrid(U,Q,indexing='ij');d=np.angle(np.exp(1j*q));r=np.abs(d)
    v=np.clip((r-.075)/.72,0,1)
    e=v**4*(35+v*(-84+v*(70-20*v)))
    de=np.sign(d)*140*v**3*(1-v)**3/.72
    dde=420*v**2*(1-v)**2*(1-2*v)/(.72**2)
    allp=[]
    def bump(x,c):
        cs=np.cos((x-c)/2);sn=np.sin((x-c)/2)
        return cs**8,-4*cs**7*sn,14*cs**6*sn**2-2*cs**8
    for i in range(8):
        a,b,c=bump(u,i*TAU/8)
        for j in (1,2,3,4,5):
            h,h1,h2=bump(q,TAU*j/6)
            p=e*h;v=de*h+e*h1;w=dde*h+2*de*h1+e*h2
            allp.append(np.stack([a*p,b*p,a*v,c*p,b*v,a*w],axis=-1))
    return np.stack(allp,axis=-1)
def world(base,L,c):
    return base+np.einsum('...vb,bk->...vk',L,c,optimize=True)
def poisson_features(W,L,load=True,ref_area=None):
    # All map functions use unit-period material coordinates.
    n,m=W.shape[:2];T=TAU*W[...,1:3,:];p=Periods(T)
    area=float(p.density.mean())
    ref=area if ref_area is None else ref_area
    H=p.H;frob=[]
    C=p.C;inv=p.inverse;rho=p.density;dU=p.D
    def gradient(lam):
        return mod.gradient(lam,p.k,p.l)
    def outer(a,b):
        return a[...,None]*b[...,None,:]
    def response(A,weight):
        A=(A+A.swapaxes(-1,-2))*.5
        val=rho*weight+np.einsum('...ij,...ij->...',A,C)
        S=.5*val[...,None,None]*inv-rho[...,None,None]*(inv@A@inv)
        stress=2*S@T/(n*m)
        return TAU*np.einsum('nmiv,nmib->bv',stress,L[:,:,1:3],optimize=True).ravel()
    areaJ=response(np.zeros_like(C),np.ones_like(rho)/area) if load else None
    E=np.array([H[0,0],H[0,1],H[1,1]])
    det=np.linalg.det(H);features=[np.log(H[0,0]/np.sqrt(det)),H[0,1]/np.sqrt(det),np.log(area/ref)]
    names=['logH00','shearH01','log_area']
    if load:
        hs=np.stack([response(outer(dU[...,i],dU[...,j]),0) for i,j in ((0,0),(0,1),(1,1))])
        ddet=np.array([H[1,1],-2*H[0,1],H[0,0]])@hs/det
        frob.extend([hs[0]/H[0,0]-.5*ddet,hs[1]/np.sqrt(det)-.5*H[0,1]/np.sqrt(det)*ddet,areaJ])
    u=np.arange(n)/n;q=np.arange(m)/m
    base=np.stack(np.meshgrid(u+1/8,q,indexing='ij'),axis=-1)
    ring=p.U[:,0]-base[:,0];shift=-ring.mean(0);pos=p.U+shift
    for k in (1,2,3):
        for op in (np.cos,np.sin):
            val=op(TAU*k*u);rhs=np.zeros((n,m));rhs[:,0]=m*val
            dl=gradient(p.solve(rhs)) if load else None
            for j in (0,1):
                features.append(float(val@ring[:,j]/n));names.append(f'rim_{k}_{op.__name__}_{j}')
                if load:frob.append(response(-outer(dl,dU[...,j]),0))
    for wave in ((1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)):
        k=TAU*np.asarray(wave);angle=pos@k
        for op,fn,d in [('cos',np.cos,-np.sin(angle)),('sin',np.sin,np.cos(angle))]:
            f=fn(angle)
            features.append(float(np.mean(f*rho)/ref));names.append(f'mass_{wave}_{op}')
            if load:
                rhs=rho*d/ref
                rimtotal=rhs.mean();rhs=rhs.copy();rhs[:,0]-=m*rimtotal
                dl=gradient(p.solve(rhs));jk=np.einsum('...ij,j->...i',dU,k)
                frob.append(response(-outer(dl,jk),f/ref))
    return dict(values=np.array(features),names=names,jac=np.asarray(frob) if load else None,area=area,H=H,U=p.U,D=p.D,min_det=float(np.linalg.det(p.D).min()),shift=shift,res=max(p.stats))
def sphere(W,r,find=False):
    G,N,k,area=local(W);X=W[...,0,:].reshape(-1,3);NN=N.reshape(-1,3);P=X+r*NN;B=X-r*NN;tree=cKDTree(X)
    balls=[float(tree.query(P)[0].min()-r),float(tree.query(B)[0].min()-r),float(cKDTree(P).query(B)[0].min()-2*r)]
    hull=ConvexHull(X);diam=float(pdist(X[hull.vertices]).max())
    return dict(K=float(k.max()),ball=balls,D=diam,positive=float(area.min()))
def common_grid_log(W,features,ref):
    # Inspect the full material change suggested by global harmonic coordinates. Its hard ring is checked separately.
    n,m=W.shape[:2];u,v=np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij')
    x=np.stack([u+1/8,v],axis=-1);pot=features['U']-x
    target=ref['U']+ref['shift']-features['shift'];s=target-x
    def evalgrid(array,pos):
        shape=array.shape[2:];d=array.reshape(n,m,-1)
        crd=np.stack([((pos[...,0]-1/8)%1)*n,(pos[...,1]%1)*m],axis=0)
        return np.stack([map_coordinates(d[:,:,j],crd,order=3,mode='grid-wrap') for j in range(d.shape[-1])],axis=-1).reshape(n,m,*shape)
    position=target.copy()
    for it in range(15):
        residual=position+evalgrid(pot,position)-target
        D=evalgrid(features['D'],position)
        corr=np.linalg.solve(D.swapaxes(-1,-2),residual[...,None])[...,0]
        size=norm(corr);position-=corr*np.minimum(1,.12/np.maximum(size,1e-12))[...,None]
    residual=float(norm(position+evalgrid(pot,position)-target).max())
    D=evalgrid(features['D'],position);A=ref['D']@np.linalg.inv(D)
    T=A@evalgrid(TAU*W[:,:,1:3,:],position);G=T@T.swapaxes(-1,-2)
    return G,residual,float(np.max(abs((position-x)[:,0])))
def focal_rows(W,L,r,per_axis=7):
    # Differentiate each active true eigen-direction in a fixed world chart.
    G,N,kk,den=local(W);n,m=den.shape
    G=W[:,:,1:3,:]@W[:,:,1:3,:].swapaxes(-1,-2)
    I=(W[:,:,3:,:]*N[...,None,:]).sum(-1)[...,[0,1,1,2]].reshape(n,m,2,2)
    E,V=np.linalg.eigh(G);B=(V/np.sqrt(E)[...,None,:])@V.swapaxes(-1,-2)
    k,Z=np.linalg.eigh(B@I@B);directions=B@Z
    peak=np.max(abs(k),axis=-1);selected=set()
    for ib in np.array_split(np.arange(n),per_axis):
        for jb in np.array_split(np.arange(m),per_axis):
            block=peak[np.ix_(ib,jb)]
            a,b=np.unravel_index(block.argmax(),block.shape)
            selected.add((int(ib[a]),int(jb[b])))
    rows=[];values=[]
    for i,j in selected:
        tangent=W[i,j,1:3];ni=N[i,j]
        if np.max(abs(L[i,j,1:]))<1e-13:continue
        for eig in (0,1):
            kap=k[i,j,eig];sg=1 if kap>=0 else -1
            if r*abs(kap)<.63:continue
            d=directions[i,j,:,eig]
            d2=np.array([d[0]**2,2*d[0]*d[1],d[1]**2])
            ww=d2@W[i,j,3:];metric=G[i,j]
            gfac=np.linalg.solve(metric,tangent@ww);nr=r*sg*ni
            mat=(d2@L[i,j,3:]-gfac@L[i,j,1:3])[:,None]*nr[None,:]-2*r*abs(kap)*(d@L[i,j,1:3])[:,None]*(d@tangent)[None,:]
            rows.append(mat.ravel());values.append(float(r*abs(kap)))
    return np.asarray(rows),np.asarray(values)
def direct_diameter_row(W,L):
    P=W[...,0,:].reshape(-1,3);B=L[...,0,:].reshape(len(P),-1)
    hi=ConvexHull(P).vertices
    from scipy.spatial.distance import cdist
    i,j=np.unravel_index(np.argmax(cdist(P[hi],P[hi])),(len(hi),len(hi)));a,b=hi[i],hi[j]
    diff=P[a]-P[b];d=norm(diff);return d,((B[a]-B[b])[:,None]*(diff/d)).ravel()
def compare_shapes(F):
    a=np.stack([s['values'] for s in F]);err=a-a.mean(0)
    return dict(ranges=np.ptp(a,axis=0).tolist(),period_area_spread=float(abs(err[:,:3]).max()),hard_rim_rms=float(np.sqrt(np.mean(err[:,3:15]**2))),mass_rms=float(np.sqrt(np.mean(err[:,15:]**2))),values=a.tolist(),min_harm_det=min(s['min_det'] for s in F),max_poisson=max(s['res'] for s in F))
def weights(names):
    return np.array([2.3 if i<3 else 4. if i<15 else .6 for i in range(len(names))])
def defect(V,w):
    v=V-V.mean(0);return float(np.sqrt(np.mean((v*w)**2)))
def QP(features,rows,drow,cap,step=0.03):
    import osqp,scipy.sparse as sparse
    nt=len(features);nj,N=features[0]['jac'].shape
    V=np.stack([f['values'] for f in features]);w=weights(features[0]['names'])
    J=sparse.block_diag([w[:,None]*f['jac'] for f in features],format='csr')
    proj=sparse.kron(np.eye(nt)-np.ones((nt,nt))/nt,sparse.eye(nj),format='csr')
    design=proj@J;bias=(proj@(V*w).ravel())
    AA=sparse.block_diag([r[0] for r in rows],format='csr');vv=np.concatenate([r[1] for r in rows])
    # A separate nonnegative first-phase slack is used only in the cone program. World acceptance below retains every finite gate.
    dij=np.zeros(nt*N);dij[:N]=drow[1]
    ar=sparse.vstack([AA,sparse.csr_matrix(dij[None,:]),sparse.eye(nt*N)],format='csc')
    matrix=sparse.vstack([sparse.hstack([ar,np.r_[-np.ones(len(vv)),0,np.zeros(nt*N)][:,None]]),sparse.csc_matrix(np.r_[np.zeros(nt*N),1][None,:])],format='csc')
    lo=np.r_[np.full(len(vv)+1,-np.inf),np.full(nt*N,-step),0]
    hi=np.r_[.99998-vv,cap-drow[0],np.full(nt*N,step),.25]
    P=sparse.block_diag([design.T@design+1.5*sparse.eye(nt*N),sparse.csc_matrix([[1e3]])],format='csc')
    q=np.r_[design.T@bias,3.]
    solver=osqp.OSQP();solver.setup(P=sparse.triu(P).tocsc(),q=q,A=matrix,l=lo,u=hi,verbose=False,max_iter=7500,eps_abs=3e-6,eps_rel=3e-6,polishing=True)
    ans=solver.solve()
    if ans.x is None:raise RuntimeError(ans.info.status)
    return ans.x[:-1].reshape(nt,-1,3),float(ans.x[-1]),ans.info.status
def get_report(base,controls,L,features):
    Ws=[world(W,L,c) for W,c in zip(base,controls)];metrics=[]
    G0=None
    for W,f in zip(Ws,features):
        G,res,anchor=common_grid_log(W,f,features[0])
        if G0 is None:G0=G
        e,v=np.linalg.eigh(G0);b=(v/np.sqrt(e)[...,None,:])@v.swapaxes(-1,-2)
        ev=np.linalg.eigvalsh(b@G@b)
        metrics.append([float(np.max(abs(np.log(ev)))),res,anchor])
    return metrics
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    files=sorted(root.glob('scalar-normal-complete-order-256-phase-*.npz'))
    if len(files)!=7:raise ValueError('seven complete source shapes are required')
    high=[];old_mat=[]
    for f in files:
        with np.load(f) as a:
            high.append(a['physical_W'])
            old_mat.append(a['W'][:,:,0,:]);u0=a['u'];q0=a['q']
    fullL=basis(u0,q0)
    # Actual geometry is checked on ALL inherited physical stations, including the fine collar and its complete tail.
    zero=np.zeros((len(files),fullL.shape[-1],3));w0=high[0].copy()
    D0,_=direct_diameter_row(w0,fullL);cap=D0+.00012;r=cap/10
    def body_report(c):
        ge=[sphere(world(W,fullL,x),r) for W,x in zip(high,c)]
        return dict(stations=ge,D=ge[0]['D'],max_focal=max(a['K']*r for a in ge),worst_ball=min(min(a['ball']) for a in ge))
    base_report=body_report(zero)
    print('source full physical geometry',cap,r,base_report,flush=True)
    c=zero.copy();history=[];allsizes=[]
    for n,m,steps in [(41,49,3),(65,79,2)]:
        U=np.arange(n)*TAU/n;Q=np.arange(m)*TAU/m
        base=[q_interp(u0,q0,W,U,Q) for W in high]
        L=basis(U,Q);ref=None
        groups=[]
        for W,x in zip(base,c):
            p=poisson_features(world(W,L,x),L,False,ref)
            if ref is None:ref=p['area']
            groups.append(p)
        diag=compare_shapes(groups);reg=get_report(base,c,L,groups)
        print('whole torus canonical metrics',n,m,diag['period_area_spread'],diag['hard_rim_rms'],diag['mass_rms'],diag['min_harm_det'],diag['max_poisson'],reg,flush=True)
        allsizes.append(dict(n=n,m=m,diagnostics=diag,canonical=reg))
        for step in range(steps):
            Fs=[poisson_features(world(W,L,x),L,True,ref) for W,x in zip(base,c)]
            w=weights(Fs[0]['names']);value=defect(np.stack([f['values'] for f in Fs]),w)
            if step==0:
                generator=np.random.default_rng(616077+n);d=generator.normal(size=c[0].shape);d/=np.linalg.norm(d)
                h=2e-5;a=poisson_features(world(base[0],L,c[0]+h*d),L,False,ref)['values'];b=poisson_features(world(base[0],L,c[0]-h*d),L,False,ref)['values']
                fd=(a-b)/(2*h);an=Fs[0]['jac']@d.ravel()
                print('true world hard rim period and mass derivative',n,m,float(np.max(abs(fd-an))),float(np.max(abs(fd-an))/max(np.max(abs(fd)),1e-12)),flush=True)
                if np.max(abs(fd-an))>2e-5:raise ValueError('physical derivative test failed')
            gm=[world(W,fullL,x) for W,x in zip(high,c)]
            rows=[focal_rows(W,fullL,r) for W in gm]
            dr=direct_diameter_row(gm[0],fullL)
            delta,slack,status=QP(Fs,rows,dr,cap)
            before=body_report(c);record=dict(n=n,m=m,step=step,old=value,old_geometry=before,qp_slack=slack,qp_status=status,attempts=[])
            ok=False
            for fraction in (1.,.5,.25,.125,.0625,.03125):
                test=c+fraction*delta;ge=body_report(test)
                valid=ge['D']<=cap+1e-9 and ge['max_focal']<=1.+1e-7 and ge['worst_ball']>=-2.5e-7
                if not valid:
                    record['attempts'].append([fraction,'geometry',ge['D'],ge['max_focal'],ge['worst_ball']]);continue
                trial=[poisson_features(world(W,L,x),L,False,ref) for W,x in zip(base,test)]
                val=defect(np.stack([f['values'] for f in trial]),w)
                record['attempts'].append([fraction,'actual',val,ge['max_focal'],ge['worst_ball']])
                if val<value*(1-1e-8):
                    ok=True;c=test;record['actual']=val;record['accepted']=fraction
                    record['diagnostic']=compare_shapes(trial);break
            history.append(record)
            print('entire actual period-area-hard-trace step',n,m,step,ok,value,record.get('actual'),slack,record['attempts'],flush=True)
            if not ok:break
        (out/'real-complete-harmonic-controlled-shapes.json').write_text(json.dumps(dict(cap=cap,r=r,base_geometry=base_report,sizes=allsizes,history=history,controls=c.tolist()),indent=1))
    final=body_report(c);uind=np.arange(0,len(u0),4)
    qi=np.unique([np.argmin(abs(np.angle(np.exp(1j*(q0-q))))) for q in np.r_[0,np.arange(2,15)*TAU/16]])
    sampled=[]
    for k in (0,-1):
        X=old_mat[k][np.ix_(uind,qi)]+np.einsum('...b,bk->...k',fullL[np.ix_(uind,qi)][:,:,0,:],c[k])
        sampled.append(X.reshape(-1,3))
    pro=[signed_witness(*sampled,s) for s in (1,-1)]
    macro=min(a['lower'] for a in pro)/final['D']
    print('accepted complete seven-time family final',final['D'],final['max_focal'],final['worst_ball'],macro,flush=True)
    (out/'real-complete-harmonic-controlled-shapes.json').write_text(json.dumps(dict(cap=cap,r=r,base_geometry=base_report,sizes=allsizes,history=history,controls=c.tolist(),final_geometry=final,signed_witness=pro,marked_lower=macro),indent=1))
if __name__=='__main__':main()
