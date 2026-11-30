"""One independent clamped XYZ rectangle across the artificial x=.108 boundary, on literal 42c."""
from pathlib import Path
import argparse,hashlib,importlib.util,json
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import lsmr
PARENT='42cdd0adbd5b91636e76daf944defb8531e209d52cb3e5ae589f480beda71f30'
SEED='eca1ff176f56e52f10cba8515ed50aa27113728a834b3ff4239b44c0c6badcfa'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def emit(s,**kw):print(json.dumps(dict(stage=s,**kw)),flush=True)
def basis(t,x):
    b=BSpline(t,np.eye(len(t)-6),5,extrapolate=False)
    return [np.nan_to_num(b(x,nu=j)[:,3:-3]) for j in range(3)]
def spatial(root,nx,ny,m):
    class B:pass
    b=B();b.nx,b.ny,b.m=nx,ny,m
    b.tx=root.knots(nx,.04,.374);yk=root.seed.Y_KNOTS
    b.ty=root.knots(ny,.0054,.03,yk[(yk>.0054)&(yk<.03)])
    b.mask=np.ones((2*m+1,3))
    b.shape=(len(b.tx)-12,len(b.ty)-12,2*m+1,3)
    return b
def setup(root,b,z,x,y,t):
    old=root.Basis(16,48,6)
    g=root.Grid(old,x,y,t,12)
    g.X=basis(z['tx'],x);g.Y=basis(z['ty'],y)
    raw=z['C']
    g.base=tuple(p+g.component(raw,*o) for p,o in zip(g.base,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))))
    g.X=basis(b.tx,x);g.Y=basis(b.ty,y);g.T=root.time_basis(t,b.m);g.shape=b.shape;g.b=b
    return g

def axes(raw,alternate):
    xt=.1181174;yt=.0066932;time=np.arctan2(16,63)
    extra=[-.0015,0,.0015] if not alternate else [-.00069,.00069]
    x=np.unique(np.r_[np.linspace(.04,.374,27+6*alternate),raw.FLAT+(raw.END-raw.FLAT)*np.array([.04,.46,.54,.96]),.108,.2496,xt+np.array(extra)])
    y=np.unique(np.r_[np.linspace(.0054,.03,29+9*alternate),raw.Y_KNOTS[(raw.Y_KNOTS>.0054)&(raw.Y_KNOTS<.03)],yt+np.array(extra)/5])
    t=np.unique(np.r_[np.pi*(np.arange(15+4*alternate)+alternate*.31)/(15+4*alternate),time+np.array([-.035,0,.035]),np.pi,np.pi/12,7*np.pi/12])
    return x,y,t
def diag_scale(eq):
    g=eq.g;V,U=eq.V,eq.U;weight=eq.weight**2
    def diag(a,b,d):
        return np.einsum('xi,yj,tk,txyc->ijkc',g.X[a]**2,g.Y[b]**2,g.T**2,d,optimize=True)
    # Squared true physical first-variation columns, diagonal part; the
    # preconditioner only changes coordinates of the exact forward/adjoint.
    h=diag(1,0,(4*V*V+2*U*U)*weight[...,None])+diag(0,1,(4*U*U+2*V*V)*weight[...,None])
    if eq.smoothing:
        h2=0.
        for a,b,coef in ((2,0,1),(1,1,2),(0,2,1)):
            h2+=coef*np.einsum('i,j,k->ijk',np.sum(g.X[a]**2,axis=0),np.sum(g.Y[b]**2,axis=0),np.sum(g.T**2,axis=0))[...,None]
        h+=eq.smoothing**2*h2
    return 1/np.sqrt(np.maximum(h,1e-14))
def run(o):
    rootpath=o.root/'3f95_root_packet_full_xyz_v2.py'
    if sha(rootpath)!='cf594266d4b310e036b1d5fe278beb3a93315639eca82ab66b95eadf1993d54f' or sha(o.root/'3f95_root_packet_seed.py')!=SEED or sha(o.parent)!=PARENT:raise ValueError('different base')
    spec=importlib.util.spec_from_file_location('packet_root',rootpath);root=importlib.util.module_from_spec(spec);spec.loader.exec_module(root)
    b=spatial(root,o.x,o.y,o.modes);corr=np.zeros(b.shape)
    o.out.mkdir(parents=True,exist_ok=False)
    with np.load(o.parent,allow_pickle=False) as z:
        gs=[setup(root,b,z,*axes(root.seed,j)) for j in (0,1)]
        x,y,t=axes(root.seed,0)
        guard=setup(root,b,z,np.unique(np.r_[np.linspace(0,.374,31),x]),np.unique(np.r_[np.linspace(-.03,.0054,37),-y,root.seed.Y_KNOTS]),t)
    points=lambda g,c:g.residual(c)[3]
    fixed=points(guard,corr)
    xx,yy=guard.x[:,None],guard.y[None,:]
    fixed=np.where(((xx<=.04)|(xx>=.374)|(yy<=.0054)|(yy>=.03))[None],fixed,0)
    fixed_peak=float(fixed.max());ci=np.unravel_index(np.argmax(fixed),fixed.shape)
    def score(c):return [float(points(g,c).max()) for g in gs]
    def geom(c):return [g.geometry(c) for g in gs]
    before=score(corr);last=PARENT
    emit('true-42c-start',axes=[[len(g.x),len(g.y),len(g.t)] for g in gs],dofs=corr.size,source=sha(__file__),parent=PARENT,
         real_local=before,fixed_grid=fixed_peak,fixed_material=[guard.x[ci[1]],guard.y[ci[2]],guard.t[ci[0]]],initial_K=[k['K'] for k in geom(corr)])
    for j in range(o.steps):
        before=score(corr);traces=[];directions=[]
        for power in o.power:
            eq=root.Eq(gs[0],corr,o.smoothing,power,20)
            eq.scale=diag_scale(eq)
            sol=lsmr(eq.operator,eq.rhs,atol=2e-10,btol=2e-10,maxiter=o.iter,damp=o.damp)
            d=sol[0].reshape(corr.shape)*eq.scale
            traces.append([power,int(sol[2]),float(sol[3]/np.linalg.norm(eq.rhs))]);directions.append(d)
        if len(directions)>1:directions.append((directions[0]+directions[1])/2)
        candidates=[]
        for di,d in enumerate(directions):
            for alpha in (1.,.65,.4,.25,.15,.09,.05,.025,.0125,.00625,.0025):
                c=corr+alpha*d
                if root.field_bound(c)>o.max_gap:continue
                s=score(c)
                if max(s)>=max(before)-1e-13:continue
                gg=geom(c)
                if any(k['K']>9.38 or k['min_projection']<.998 or k['nx']>.0023 or k['ny']>.044 for k in gg):continue
                candidates.append((max(s),di,alpha,s,gg,c))
        if not candidates:
            emit('local-no-accepted',steps=j,local=before,lsmr=traces);break
        _,di,alpha,after,gg,corr=min(candidates,key=lambda rec:rec[0])
        path=o.out/('physical-%02d.npz'%(j+1))
        with path.open('xb') as f:
            np.savez_compressed(f,C=corr,tx=b.tx,ty=b.ty,modes=b.m,group='positive-y holding-exterior extra rectangle',
                                base=PARENT,parent=last,seed_sha=SEED,g_spec='native exact arithmetic mean at j*pi/48, j=0..47',
                                mirror='negative x uses diag(-1,1,1) applied to positive-x displacement')
        last=sha(path);emit('real-region-child',step=j+1,field=last,alpha=alpha,direction=di,before=before,after=after,full_sample_union=max(fixed_peak,max(after)),prior_union=max(fixed_peak,max(before)),
                            ls=traces,K=[g['K'] for g in gg],C0=root.field_bound(corr))
    report=dict(last=last,parent=PARENT,local=score(corr),fixed=fixed_peak,whole_sample=max(fixed_peak,max(score(corr))),geometry=geom(corr))
    (o.out/'actual.json').write_text(json.dumps(report));emit('terminal',**report)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--x',type=int,default=12);p.add_argument('--y',type=int,default=14);p.add_argument('--modes',type=int,default=4);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--iter',type=int,default=180);p.add_argument('--power',type=float,nargs='+',default=[48,800]);p.add_argument('--smoothing',type=float,default=2e-6);p.add_argument('--damp',type=float,default=.0002);p.add_argument('--max-gap',type=float,default=.00004)
    run(p.parse_args())

