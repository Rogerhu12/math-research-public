"""Signed Federer inequalities and their physical derivatives on a mirrored closed radial graph."""
from itertools import product
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
import osqp


def samples(g,dense=False):
    nt,nu=(120,39) if dense else (72,27)
    t=np.unique(np.r_[np.linspace(0,1,nt),np.linspace(0,.18,nt//2)])
    u=np.linspace(0,np.pi/2,nu);N=len(t)*len(u)
    X,S,V=[g.at(t,u,*z) for z in ((0,0),(1,0),(0,1))]
    X0,S0,V0=[g.base.at(t,u,*z) for z in ((0,0),(1,0),(0,1))]
    normal=np.cross(V,S,axis=0);area=np.linalg.norm(normal,axis=0);normal/=area
    capr=np.linspace(0,g.rho,14 if dense else 10,endpoint=False)
    cap,nc,_=g.endcap.polar(g.p,capr,u)
    arr=lambda x:x.reshape(3,-1).T
    xyz=np.vstack([arr(X),arr(cap)]);nn=np.vstack([arr(normal),arr(nc)])
    n=len(xyz);base=np.vstack([arr(X0),arr(cap)])
    derivatives=[]
    for z in ((0,0),(1,0),(0,1)):
        mat=np.zeros((n,g.dim));mat[:N]=g.design(t,u,*z).reshape(N,g.dim);derivatives.append(mat)
    E=np.sum(S*S,axis=0);F=np.sum(S*V,axis=0);G=np.sum(V*V,axis=0)
    # For tangent derivatives, dn.d = -(G S.d-F V.d)ns/det -(E V.d-F S.d)nu/det.
    dual_s=np.zeros_like(xyz);dual_u=np.zeros_like(xyz)
    dual_s[:N]=arr((G*S-F*V)/area**2);dual_u[:N]=arr((E*V-F*S)/area**2)
    base_n=np.sum(nn*base,axis=1)
    nS=np.zeros(n);nU=np.zeros(n)
    nS[:N]=np.sum(normal*S0,axis=0).ravel();nU[:N]=np.sum(normal*V0,axis=0).ravel()
    f,ft,fu=derivatives
    ns=nS[:,None]*f+base_n[:,None]*ft;nu0=nU[:,None]*f+base_n[:,None]*fu
    return dict(x=xyz,n=nn,base=base,f=f,ds=dual_s,du=dual_u,ns=ns,nu=nu0,
                shape=(len(t),len(u)),cap_start=N)


def select_pairs(data,rho,diameter):
    x=data['x'];n=data['n'];sg=np.array(list(product((-1.,1.),repeat=3)))
    count=len(x);images=(sg[:,None,:]*x[None,:,:]).reshape(-1,3)
    # Only one copy is needed at axis and cap seam coincidences.
    _,ix=np.unique(np.round(images,12),axis=0,return_index=True);image=images[ix]
    tree=cKDTree(image);selected=[];best=0.;witness=None;comparisons=0
    tiny=(1.e-6*diameter)**2
    for i in range(count):
        ix0=tree.query_ball_point(x[i],2*rho)
        if not ix0:continue
        ix0=np.asarray(ix0);d=image[ix0]-x[i];squared=np.einsum('ij,ij->i',d,d)
        ok=squared>tiny
        if not ok.any():continue
        actual=ix[ix0[ok]];ds=squared[ok];d=d[ok];cs=2*(d@n[i])/ds
        comparisons+=len(cs);k=int(np.argmax(abs(cs)))
        if abs(cs[k])>best:
            best=float(abs(cs[k]));witness=(i,int(actual[k]//count),int(actual[k]%count))
        # Retain distinct short/intermediate/long chord lengths and both signs.
        groups=np.digitize(ds,[(.035*diameter)**2,(.09*diameter)**2])
        for level in range(3):
            loc=np.flatnonzero(groups==level)
            if not len(loc):continue
            for m in (loc[np.argmin(cs[loc])],loc[np.argmax(cs[loc])]):
                selected.append((i,int(actual[m]//count),int(actual[m]%count)))
    if not selected:raise ArithmeticError("no finite close chords at this radius")
    unique=np.unique(np.array(selected,dtype=int),axis=0)
    return unique,dict(ordered_near_count=comparisons,retained=len(unique),finite_radius_upper=1./best,
                       phi_normalized_min=1.-rho*best,witness=witness)


def evaluate(data,ids,rho,signs=None,jac=False,denom=None):
    sg=np.array(list(product((-1.,1.),repeat=3)));i,s,j=ids.T;Q=sg[s]
    n=data['n'][i];d=Q*data['x'][j]-data['x'][i]
    sq=np.einsum('ij,ij->i',d,d);nd=np.einsum('ij,ij->i',n,d)
    if signs is None:signs=np.where(nd<0,-1.,1.)
    scale=sq if denom is None else denom
    phi=(sq-2*rho*signs*nd)/scale
    if not jac:return phi
    w=d-(rho*signs)[:,None]*n
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    rows=(2*dot(w,Q*data['base'][j])[:,None]*data['f'][j]-
          2*dot(w,data['base'][i])[:,None]*data['f'][i]+
          (2*rho*signs)[:,None]*(dot(data['ds'][i],d)[:,None]*data['ns'][i]+dot(data['du'][i],d)[:,None]*data['nu'][i]))
    return phi,rows/scale[:,None],signs,sq


def initial_pair_jac(g,make,rho,diameter):
    d0=samples(g);ids,rep=select_pairs(d0,rho,diameter)
    gen=np.random.default_rng(9161);ids=ids[gen.choice(len(ids),min(len(ids),900),replace=False)]
    phi,rows,sign,sq=evaluate(d0,ids,rho,jac=True)
    dz=gen.normal(size=g.dim);dz/=abs(dz).max()
    ep=2.e-7
    lo=evaluate(samples(make(g.z-ep*dz)),ids,rho,sign,denom=sq)
    hi=evaluate(samples(make(g.z+ep*dz)),ids,rho,sign,denom=sq)
    fd=(hi-lo)/(2*ep);pred=rows@dz
    error=float(np.linalg.norm(fd-pred)/max(1.,np.linalg.norm(fd)))
    if error>8.e-5:raise ArithmeticError("fixed signed Federer derivative failed")
    return dict(relative=error,rows=len(ids),**rep)


def screen(g,D,dense=False):
    _,out=select_pairs(samples(g,dense),.1*D,D);out['finite_ratio_upper']=out['finite_radius_upper']/D
    return out

def constrained(g,r,J,trust,geo,geometry,restore=False):
    vals,cap,gap=geometry(g);(rad,dr),(support,dw),*curve=vals
    D=min(geo['D_sample']*1.0003,gap/.200001);rho=.1*D
    data=samples(g);idx,worst=select_pairs(data,rho,D)
    ph,jph,_,_=evaluate(data,idx,rho,jac=True)
    lower=min(0.,worst['phi_normalized_min'])*.90
    W=np.sqrt(1+(r/.003)**2);v=(W*r).ravel()/np.sqrt(r.size)
    M=(W[:,:,None]*J).reshape(-1,g.dim)/np.sqrt(r.size)
    H=sparse.triu(sparse.block_diag((M.T@M+.002**2*np.eye(g.dim),np.array([[1.e-6]])),format='csc'),format='csc')
    gradient=np.r_[M.T@v,.00065]
    limit=max(9.985,max(abs(q[0]).max() for q in curve)*D-.002)/D
    if restore:limit=max(9.965,geo['kD']-.10)/D
    I=np.eye(g.dim);col=lambda b:np.column_stack((b,np.zeros(len(b))))
    blocks=[col(I),col(-I),np.r_[np.zeros(g.dim),-1.][None,:]]
    rhs=[np.full(g.dim,trust),np.full(g.dim,trust),np.zeros(1)]
    tests=[(dr,np.maximum(D/2-rad,0.)),(-jph,ph-lower)]
    for k,dk in curve:
        pos,neg=limit-k,limit+k
        tests.extend([(dk,pos if restore else np.maximum(pos,0.)),(-dk,neg if restore else np.maximum(neg,0.))])
    cut=set();x=np.zeros(g.dim+1);x[-1]=np.ptp(r,axis=1).max();bad={};status=''
    def metric_cuts(x):
        pred=r+np.einsum('ijd,d->ij',J,x[:-1]);imax=pred.argmax(1);imin=pred.argmin(1)
        excess=np.ptp(pred,axis=1)-x[-1];chosen=[]
        for v in np.argsort(excess)[::-1][:60]:
            key=('omega',int(v),int(imax[v]),int(imin[v]))
            if excess[v]>1.e-7 and key not in cut:cut.add(key);chosen.append((v,imax[v],imin[v]))
        if chosen:
            v,a,b=np.array(chosen).T;blocks.append(np.column_stack((J[v,a]-J[v,b],-np.ones(len(v)))))
            rhs.append(r[v,b]-r[v,a])
        return len(chosen),float(excess.max())
    seed=x.copy();seed[-1]=0.;metric_cuts(seed)
    for it in range(22):
        qp=osqp.OSQP()
        qp.setup(P=H,q=gradient,A=sparse.csc_matrix(np.vstack(blocks)),l=None,u=np.concatenate(rhs),
                 eps_abs=8.e-8,eps_rel=5.e-7,max_iter=16000,polishing=False,verbose=False)
        qp.warm_start(x=x);ans=qp.solve();status=ans.info.status
        if ans.x is None or ans.info.status_val not in (1,2,7):return None,dict(status=status)
        x=ans.x;new,bad['omega']=metric_cuts(x)
        for j,(B,b) in enumerate(tests):
            viol=B@x[:-1]-b;bad[j]=float(viol.max())
            ix=[int(i) for i in np.argsort(viol)[::-1][:65] if viol[i]>1.e-7 and (j,int(i)) not in cut]
            if ix:blocks.append(col(B[ix]));rhs.append(b[ix]);cut.update((j,i) for i in ix);new+=len(ix)
        if not new:break
    return x[:-1],dict(status=status,rows=sum(map(len,rhs)),max_excess=bad,source_pairs=worst,
                      target_radius=rho,predicted_max_log_oscillation=float(x[-1]))
