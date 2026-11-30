"""Actual same-g XYZ solve on the full complement of the true held rectangle.

The physical parent is fixed. No y-reflection constraint or artificial central
strip is imposed. Fit and each finite observer run in separate processes.
These finite observers are not a continuous certificate.
"""
import argparse, hashlib, importlib.util, json, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
KERNEL='c1f78499e0d33f08854a34a073cac0e2cd6eb121f64402e5f26717aed785cce7'
PARENT='6441dafe61526a54dc10207b3de802e13e1b5d3373d1eb3e52812eed05556e1c'
SEED='eca1ff176f56e52f10cba8515ed50aa27113728a834b3ff4239b44c0c6badcfa'
ALPHAS=(0.,1.,.7,.5,.35,.25,.16,.10,.06,.035,.02,.01,.005)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
def scientific():
    import numpy as np
    from scipy.interpolate import BSpline
    from scipy.sparse.linalg import lsmr
    source=HERE/'3f95_root_packet_full_xyz_v5.py'
    if sha(source)!=KERNEL or sha(HERE/'3f95_root_packet_seed.py')!=SEED:
        raise ValueError('literal kernel or physical seed differs')
    spec=importlib.util.spec_from_file_location('actual_packet_kernel',source)
    root=importlib.util.module_from_spec(spec);spec.loader.exec_module(root)
    return root,np,BSpline,lsmr
def make_basis(root,np,nx,ny,m):
    class Basis:pass
    b=Basis();b.nx,b.ny,b.m=nx,ny,m
    def knot(n,lo,hi,joins,extra):
        v=np.unique(np.round(np.r_[np.linspace(lo,hi,n+1),extra],15))
        interior=[float(z) for z in v if lo<z<hi and z not in joins]
        return np.r_[[lo]*6,sorted(interior+list(joins)*3),[hi]*6]
    b.tx=knot(nx,-root.seed.END,root.seed.END,[-.108,.108],[-.1181174,.1181174,0.])
    b.ty=knot(ny,-.03,.03,[.00479,.00521],root.seed.Y_KNOTS)
    b.shape=(len(b.tx)-12,len(b.ty)-12,2*m+1,3)
    b.mask=np.zeros((2*m+1,3));b.mask[0,:2]=1
    for k in range(1,m+1):b.mask[2*k-1:2*k+1,2 if k%2 else slice(0,2)]=1
    xx=np.arange(b.shape[0])+3;yy=np.arange(b.shape[1])+3
    allowed=((b.tx[xx+6,None]<=-.108)|(b.tx[xx,None]>=.108)
             |(b.ty[None,yy+6]<=.00479)|(b.ty[None,yy]>=.00521))
    return b,allowed
def spline(np,BSpline,t,x):
    q=BSpline(t,np.eye(len(t)-6),5,extrapolate=False)
    return [np.nan_to_num(q(x,nu=j)[:,3:-3]) for j in range(3)]
def axes(root,np,index,b=None):
    nx,ny,nt=((49,81,18),(65,109,22),(79,137,26))[index]
    hx=.1181174;hy=.0066932;ht=np.arctan2(16,63)
    delta=np.array([-.0017,-.0005,0,.0005,.0017])
    x=np.unique(np.r_[np.linspace(-.374,.374,nx),hx+delta,-hx+delta,
          root.seed.FLAT+root.seed.LENGTH*np.r_[.04,.46,.54,.96],
          -root.seed.FLAT-root.seed.LENGTH*np.r_[.04,.46,.54,.96],-.108,.108,0.])
    y=np.unique(np.r_[np.linspace(-.03,.03,ny),root.seed.Y_KNOTS,
          hy+delta/8,-hy+delta/8,.00675,-.00675,.00479,.00521])
    t=np.unique(np.r_[np.pi*(np.arange(nt)+.17*index)/nt,ht+np.r_[-.025,0,.025],
          np.pi/12,7*np.pi/12,0.,np.pi])
    if b is not None:
        ux=np.unique(b.tx);uy=np.unique(b.ty)
        x=np.unique(np.r_[x,(ux[:-1]+ux[1:])/2])
        y=np.unique(np.r_[y,(uy[:-1]+uy[1:])/2,.005,-.005])
    return x,y,t
def make_grid(root,np,BSpline,b,parent,index):
    x,y,t=axes(root,np,index,b)
    old=root.Basis(16,48,6)
    g=root.Grid(old,x,y,t,12)
    with np.load(parent,allow_pickle=False) as q:
        if sha(parent)!=PARENT or str(q['seed_sha'])!=SEED:raise ValueError('literal physical parent differs')
        oldc=q['C'];tx=q['tx'];ty=q['ty'];m=int(q['modes'])
    g.X=spline(np,BSpline,tx,abs(x));g.Y=spline(np,BSpline,ty,y);g.T=root.time_basis(t,m)
    sign=np.ones((len(x),3));sign[:,0]=np.sign(x)
    keys=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    g.base=tuple(p+g.component(oldc,dx,dy)*sign[None,:,None,:]
                 *np.sign(x)[None,:,None,None]**dx for p,(dx,dy) in zip(g.base,keys))
    g.b=b;g.shape=b.shape
    g.X=spline(np,BSpline,b.tx,x);g.Y=spline(np,BSpline,b.ty,y);g.T=root.time_basis(t,b.m)
    return g
def load_c(np,b,allowed,path):
    if path is None:return np.zeros(b.shape)
    with np.load(path,allow_pickle=False) as q:
        if str(q['base'])!=PARENT or not np.array_equal(q['tx'],b.tx) or not np.array_equal(q['ty'],b.ty):
            raise ValueError('different full-held problem')
        c=q['C'].copy()
    if c.shape!=b.shape or np.any(c[~allowed]):raise ValueError('held support or shape changed')
    return c
def diagonal(root,np,eq):
    g=eq.g;V,U=eq.V,eq.U;W=g.W
    # Exact diagonal of the three true normalized Gram derivative rows.
    ax=2*W[None,...,:,0,None]*V[...,None,:]+W[None,...,:,1,None]*U[...,None,:]
    ay=W[None,...,:,1,None]*V[...,None,:]+2*W[None,...,:,2,None]*U[...,None,:]
    weight=eq.weight**2
    xx=np.sum(ax*ax,axis=-2)*weight[...,None]
    yy=np.sum(ay*ay,axis=-2)*weight[...,None]
    xy=np.sum(ax*ay,axis=-2)*weight[...,None]
    def contract(X,Y,d):return np.einsum('xi,yj,tk,txyc->ijkc',X,Y,g.T*g.T,d,optimize=True)
    h=(contract(g.X[1]**2,g.Y[0]**2,xx)+contract(g.X[0]**2,g.Y[1]**2,yy)
       +2*contract(g.X[1]*g.X[0],g.Y[0]*g.Y[1],xy))
    if eq.smoothing:
        for a,b,k in ((2,0,1),(1,1,2),(0,2,1)):
            h+=eq.smoothing**2*k*np.einsum('i,j,k->ijk',np.sum(g.X[a]**2,axis=0),
                    np.sum(g.Y[b]**2,axis=0),np.sum(g.T**2,axis=0))[...,None]
    return 1/np.sqrt(np.maximum(h,1e-14))
def fit(o):
    root,np,BSpline,lsmr=scientific();b,allowed=make_basis(root,np,o.x,o.y,o.modes)
    c=load_c(np,b,allowed,o.current);g=make_grid(root,np,BSpline,b,o.parent,0)
    eq=root.Eq(g,c,o.smoothing,o.power,20,o.curvature_weight,9.21,9.28)
    eq.scale=diagonal(root,np,eq)*allowed[:,:,None,None]*b.mask[None,None,:,:]
    rng=np.random.default_rng(401);v=rng.normal(size=c.size)*1e-9;w=rng.normal(size=len(eq.rhs))
    a=float(eq.apply(v)@w);bb=float(v@eq.back(w));adj=abs(a-bb)/max(abs(a),abs(bb),1e-30)
    if adj>1e-10:raise ArithmeticError(('scaled-adjoint',adj))
    emit('actual-complement-fit',step=o.step,base=PARENT,current=sha(o.current) if o.current else None,
         axes=[len(g.x),len(g.y),len(g.t)],unknowns=c.size,
         free=int(allowed.sum()*np.count_nonzero(b.mask)),curvature_rows=len(eq.curvature.indices),adjoint=adj)
    sol=lsmr(eq.operator,eq.rhs,maxiter=o.iterations,atol=2e-10,btol=2e-10,damp=o.damping)
    d=sol[0].reshape(b.shape)*eq.scale
    dest=o.out/f'direction-{o.step:02}.npz'
    with dest.open('xb') as f:
        np.savez_compressed(f,C=c,direction=d,tx=b.tx,ty=b.ty,modes=b.m,base=PARENT,seed_sha=SEED,
          previous=sha(o.current) if o.current else '',source=sha(__file__),kernel=KERNEL)
    emit('actual-complement-direction',step=o.step,path=str(dest),sha=sha(dest),iterations=int(sol[2]),relative=float(sol[3]/np.linalg.norm(eq.rhs)))
def observe(o):
    root,np,BSpline,lsmr=scientific();b,allowed=make_basis(root,np,o.x,o.y,o.modes)
    g=make_grid(root,np,BSpline,b,o.parent,o.grid)
    with np.load(o.out/f'direction-{o.step:02}.npz',allow_pickle=False) as q:c,d=q['C'],q['direction']
    rows=[]
    for alpha in ALPHAS:
        z=c+alpha*d;bound=root.field_bound(z)
        peak=g.residual(z)[3];i=np.unravel_index(np.argmax(peak),peak.shape)
        rec=dict(alpha=alpha,peak=float(peak.max()),C0=bound,
            hotspot=[float(g.x[i[1]]),float(g.y[i[2]]),float(g.t[i[0]])])
        if bound<=o.displacement:rec['geometry']=g.geometry(z)
        rows.append(rec)
    dest=o.out/f'observer-{o.step:02}-{o.grid}.json';dest.write_text(json.dumps(rows,indent=2))
    emit('whole-patch-finite-observer',step=o.step,grid=o.grid,before=rows[0],minimum=min(r['peak'] for r in rows))
def select(o):
    root,np,BSpline,lsmr=scientific();b,allowed=make_basis(root,np,o.x,o.y,o.modes)
    observations=[json.loads((o.out/f'observer-{o.step:02}-{i}.json').read_text()) for i in range(3)]
    before=[s[0]['peak'] for s in observations];best=None
    for index,alpha in enumerate(ALPHAS[1:],1):
        r=[s[index] for s in observations]
        if any('geometry' not in v for v in r):continue
        if any(v['geometry']['K']>o.curvature_guard or v['geometry']['min_projection']<.998
               or v['geometry']['nx']>.0026 or v['geometry']['ny']>.044 for v in r):continue
        peak=max(v['peak'] for v in r)
        if peak>=max(before)-1e-13 or best and peak>=best[0]:continue
        best=(peak,alpha,r)
    if best is None:
        emit('no-accepted-complete-patch-field',step=o.step,before=before)
        (o.out/f'selection-{o.step:02}.json').write_text(json.dumps(dict(accepted=False,before=before)))
        return
    peak,alpha,rows=best
    with np.load(o.out/f'direction-{o.step:02}.npz',allow_pickle=False) as q:c=q['C']+alpha*q['direction']
    if np.any(c[~allowed]):raise ArithmeticError('nonzero held coefficient')
    path=o.out/f'position-{o.step:02}.npz'
    with path.open('xb') as f:
        np.savez_compressed(f,C=c,tx=b.tx,ty=b.ty,modes=b.m,allowed=allowed,base=PARENT,seed_sha=SEED,
          previous=sha(o.current) if o.current else '',g_spec='native exact arithmetic mean at j*pi/48, j=0..47',
          physical_support='entire signed rectangle minus actual held rectangle; no y symmetry imposed')
    result=dict(accepted=True,path=str(path),sha=sha(path),alpha=alpha,before=before,
        after=[s['peak'] for s in rows],geometry=[s['geometry'] for s in rows],C0=root.field_bound(c),
        source=sha(__file__),whole_continuous_proof=False)
    (o.out/f'selection-{o.step:02}.json').write_text(json.dumps(result,indent=2));emit('accepted-complete-patch-physical-field',step=o.step,**result)
def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    original=sys.argv[1:];current=o.current
    for j in range(1,o.steps+1):
        common=[sys.executable,str(Path(__file__).resolve()),*original,'--step',str(j)]
        if current:common+=['--current',str(current)]
        subprocess.run(common+['--stage','fit'],check=True)
        for i in range(3):subprocess.run(common+['--stage','observe','--grid',str(i)],check=True)
        subprocess.run(common+['--stage','select'],check=True)
        result=json.loads((o.out/f'selection-{j:02}.json').read_text())
        if not result['accepted']:break
        current=Path(result['path'])
    emit('whole-held-complement-terminal',last=str(current) if current else None,field=sha(current) if current else None,source=sha(__file__))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--parent',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--current',type=Path);p.add_argument('--stage',default='run',choices=['run','fit','observe','select'])
    p.add_argument('--step',type=int,default=1);p.add_argument('--grid',type=int,default=0)
    p.add_argument('--x',type=int,default=24);p.add_argument('--y',type=int,default=32);p.add_argument('--modes',type=int,default=6)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--iterations',type=int,default=180)
    p.add_argument('--smoothing',type=float,default=3e-7);p.add_argument('--power',type=float,default=100.)
    p.add_argument('--curvature-weight',type=float,default=1e-4);p.add_argument('--curvature-guard',type=float,default=9.38)
    p.add_argument('--damping',type=float,default=1e-4);p.add_argument('--displacement',type=float,default=1.5e-5)
    o=p.parse_args();globals()[o.stage](o)
