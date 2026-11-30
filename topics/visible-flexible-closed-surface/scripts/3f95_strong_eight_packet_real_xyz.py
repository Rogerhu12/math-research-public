"""Genuine spatial refinement of the separately frozen eight-packet 48-phase metric."""
from pathlib import Path
import argparse,importlib.util,json
import numpy as np
from scipy.sparse.linalg import lsmr
HERE=Path(__file__).resolve().parent
def mod(n,path):
    sp=importlib.util.spec_from_file_location(n,path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
H=mod('held',HERE/'3f95_strong_packet_hold_exterior.py')
Eight=mod('shaped_eight',HERE/'3f95_strong_eight_curved_envelope.py')
KERNEL='b08d3408aaadc2fa3a5e809c5639b77d98000782c45fdc0170dbc123f5578a72'
FIELDS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def roots(root,nx,ny,m):
    class B:pass
    b=B();b.m=m;b.nx=nx;b.ny=ny
    def make(a,b,n,J,extras):
        mid=set(np.round(np.r_[np.linspace(a,b,n+1),extras],15))-{a,b}-set(J)
        return np.array([a]*6+sorted([i for i in mid if a<i<b]+list(J)*3)+[b]*6)
    b.tx=make(.04,.374,nx,[.108],[.11864,.157,.277])
    b.ty=make(-.04,.04,2*ny,[-.00521,-.00479,.00479,.00521],root.seed.Y_KNOTS)
    if not np.array_equal(b.ty,-b.ty[::-1]):raise ValueError('knot symmetry')
    b.mask=np.zeros((2*m+1,3));b.mask[0,:2]=1
    for k in range(1,m+1):b.mask[2*k-1:2*k+1,2 if k%2 else slice(0,2)]=1
    b.shape=(len(b.tx)-12,len(b.ty)-12,2*m+1,3)
    ix=np.arange(b.shape[0])+3;iy=np.arange(b.shape[1])+3
    yl=b.ty[iy];yr=b.ty[iy+6]
    away=((yr<=.00479)|(yl>=.00521))&((yr<=-.00521)|(yl>=-.00479))
    b.allowed=(b.tx[ix,None]>=.108)|away[None,:]
    return b
sy=np.array([1.,-1.,1.])
def project(c):
    return (c+c[:,::-1]*sy)/2
def grid(root,b,x,y,t,background):
    # The root Grid constructor sets the native field and full actual target.
    g=root.Grid(b,x,y,t,12);g.X=H.basis(b.tx,x);g.Y=H.basis(b.ty,y)
    for path in background:
        with np.load(path,allow_pickle=False) as z:
            C=z['C']
            if np.max(abs(C-C[:,::-1]*sy))>1e-16:raise ValueError('background parity')
            g.X=H.basis(z['tx'],x);g.Y=H.basis(z['ty'],y);g.T=root.time_basis(t,int(z['modes']))
            g.base=tuple(v+g.component(C,*k) for v,k in zip(g.base,FIELDS))
    g.X=H.basis(b.tx,x);g.Y=H.basis(b.ty,y);g.T=root.time_basis(t,b.m)
    evaluate=g.component;back=g.transpose
    g.component=lambda c,dx=0,dy=0:evaluate(project(c),dx,dy)
    g.transpose=lambda d,dx=0,dy=0:project(back(d,dx,dy))
    return g
def axes(b,j):
    x=np.unique(np.r_[np.linspace(0,.374,23+j*6),.108+(.374-.108)*np.r_[.04,.46,.54,.96,np.arange(9)/8],
                      .11864+np.linspace(-.002,.002,3+2*j),.2496,.04,.108,.374])
    y=np.unique(np.r_[np.linspace(0,.04,26+j*6),Eight.build().Y_KNOTS[Eight.build().Y_KNOTS>=0],
                      .00479,.00521,.02069+np.linspace(-.0006,.0006,3+2*j),0,.04])
    t=np.unique(np.r_[np.pi*(np.arange(13+j*3)+j*.29)/(13+j*3),0,.1308996939,.248709989,.519,np.pi/12,7*np.pi/12,np.pi])
    return x,y,t
def run(o):
    kernel=o.root/'3f95_root_packet_full_xyz_v4.py'
    if H.sha(kernel)!=KERNEL:raise ValueError('kernel identity')
    root=mod('eight_root',kernel);root.seed=Eight.build()
    expected=[H.sha(p) for p in o.background];input_hash=H.sha(HERE/'3f95_strong_eight_curved_envelope.py')
    for j,p in enumerate(o.background):
        with np.load(p,allow_pickle=False) as z:
            if str(z['seed'])!=input_hash or list(map(str,z['background']))!=expected[:j]:raise ValueError('new input lineage')
    b=roots(root,o.x,o.y,o.modes);c=np.zeros(b.shape);gs=[grid(root,b,*axes(b,j),o.background) for j in (0,1)]
    o.out.mkdir(parents=True,exist_ok=False)
    def score(c):
        s=[]
        for g in gs:
            e=g.residual(c)[3];z=np.unravel_index(np.argmax(e),e.shape)
            s.append([float(e[z]),float(g.x[z[1]]),float(g.y[z[2]]),float(g.t[z[0]])])
        return s
    def top(s):return max(v[0] for v in s)
    H.emit('shaped-eight-start',frozen_eight_definition=input_hash,old=expected,controls=int(np.sum(b.allowed)*np.sum(b.mask)),initial=score(c),K=[g.geometry(c)['K'] for g in gs])
    prev='';accepted=0
    for j in range(o.steps):
        init=score(c);directions=[];diag=[]
        for p,w in zip(o.powers,o.weights):
            eq=root.Eq(gs[0],c,o.smoothing,p,20,w,9.20,9.23)
            sc=H.diag_scale(eq);sc=2/np.sqrt(sc**-2+sc[:,::-1]**-2)
            eq.scale=sc*b.allowed[:,:,None,None]*b.mask
            sol=lsmr(eq.operator,eq.rhs,maxiter=o.iter,damp=.0001,atol=1e-10,btol=1e-10)
            directions.append(project(sol[0].reshape(b.shape)*eq.scale));diag.append([p,w,int(sol[2]),float(sol[3]/np.linalg.norm(eq.rhs)),len(eq.curvature.indices)])
        if len(directions)==2:directions.append((directions[0]+directions[1])/2)
        best=None
        for i,d in enumerate(directions):
            for alpha in (1.5,1,.68,.46,.3,.2,.13,.08,.05,.03,.015,.0075,.003):
                trial=project(c+alpha*d)
                if np.any(trial[~b.allowed]) or root.field_bound(trial)>4e-5:continue
                s=score(trial)
                if top(s)>=top(init)-1e-13 or best and top(s)>=best[0]:continue
                geo=[g.geometry(trial) for g in gs]
                if max(v['K'] for v in geo)>9.37 or max(v['nx'] for v in geo)>.00265 or min(v['min_projection'] for v in geo)<.997:continue
                best=(top(s),trial,i,alpha,s,geo)
        if best is None:
            H.emit('actual-eight-stall',step=j+1,score=init,diagnostic=diag);break
        _,c,i,alpha,s,geo=best
        p=o.out/('eight-%02d.npz'%(j+1))
        with p.open('xb') as f:np.savez_compressed(f,C=c,tx=b.tx,ty=b.ty,modes=b.m,allowed=b.allowed,seed=input_hash,previous=prev,background=np.array(expected,dtype='U64'),g_spec='new shaped eight-packet exact mean j*pi/48')
        prev=H.sha(p);accepted+=1
        H.emit('actual-eight-accepted',step=j+1,field=prev,alpha=alpha,direction=i,peaks=s,K=[v['K'] for v in geo],C0=root.field_bound(c),diagnostic=diag)
    H.emit('real-eight-terminal',accepted=accepted,field=prev,peaks=score(c))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--background',type=Path,nargs='*',default=[])
    p.add_argument('--x',type=int,default=10);p.add_argument('--y',type=int,default=16);p.add_argument('--modes',type=int,default=4)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--iter',type=int,default=180);p.add_argument('--smoothing',type=float,default=1e-6)
    p.add_argument('--powers',nargs='+',type=float,default=[36,400]);p.add_argument('--weights',nargs='+',type=float,default=[.0001,.00008])
    run(p.parse_args())

