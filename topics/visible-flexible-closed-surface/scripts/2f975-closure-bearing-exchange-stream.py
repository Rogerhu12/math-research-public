"""Smooth physical Gram and curvature updates with off-endpoint exchange constraints."""
import argparse
import hashlib
import importlib.util
import json
import resource
import mmap
import tempfile
from pathlib import Path

import numpy as np
from scipy.ndimage import maximum_filter
from scipy.optimize import minimize

source = Path(__file__).with_name('2f975-closure-bearing-bulk.py')
spec = importlib.util.spec_from_file_location('bulk',source)
bulk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bulk)
block = bulk.block
R = block.release
dot = R.normal.dot
PARAMS = [((17,37,6),.31),((23,53,9),.713),((29,65,13),.487),
          ((31,71,15),.871),((33,73,17),.487),((35,79,19),.183),((39,83,21),.383)]


def point_grid(f,level):
    grid = object.__new__(block.Grid)
    angles = np.pi*np.array([0,8,9,10,11,12,13,14,15,16])/16
    times = .5-.5*np.cos(angles)
    grid.time = np.polynomial.chebyshev.chebvander(np.cos(angles),level[2])
    grid.groups = []
    for j,x0,u0 in [(5,221/256,835*2*np.pi/1024),(3,.2623714285714286,2.4005744572987524)]:
        x = x0 + np.array([-.015,-.0075,-.003,0,.003,.0075,.015])
        u = u0 + np.array([-.075,-.035,-.015,0,.015,.035,.075])
        r,az = f.basis(j,x,u,*level[:2])
        basis = block.Factored(r,az,len(u))
        g,_,kg = f.original.geometry(j,x,u)
        g = g.reshape(-1,2,2)
        wh = np.linalg.inv(np.linalg.cholesky(g))
        base = [f.six(j,x,u,t*np.pi/3).reshape(6,-1,3) for t in times]
        grid.groups.append((j,x,u,basis,g,wh,kg.ravel(),base))
    return grid


def maxabs(a,b,d):
    return abs(.5*(a+d))+np.hypot(.5*(a-d),b)


def scan(grids,c,thresholds):
    """Collect separated local high points and the actual unthresholded grid peaks."""
    peaks=np.zeros((len(grids),2));detmin=np.inf;pool=[{},{}]
    for ig,grid in enumerate(grids):
        for it,tw in enumerate(grid.time):
            ct=(tw@c.reshape(len(tw),-1)).reshape(-1,3)
            for ij,(j,x,u,B,g,wh,_,base) in enumerate(grid.groups):
                _,v,w,A,M,D=base[it]+B@ct
                n=np.cross(v,w);d=dot(n,n);detmin=min(detmin,d.min());area=np.sqrt(d);n/=area[:,None]
                E=dot(v,v);F=dot(v,w);q=wh[:,0,0,None]*v;r=wh[:,1,0,None]*v+wh[:,1,1,None]*w
                gram=maxabs(dot(q,q)-1,dot(q,r),dot(r,r)-1)
                a,m,b=dot(A,n),dot(M,n),dot(D,n);h=1/np.sqrt(E);l=-F*h/area;k=1/(h*area)
                curv=maxabs(h*h*a,h*(l*a+k*m),l*l*a+2*l*k*m+k*k*b)
                for typ,arr in enumerate((gram,curv)):
                    peaks[ig,typ]=max(peaks[ig,typ],arr.max())
                    if thresholds is None or arr.max()<thresholds[typ]:continue
                    vals=arr.reshape(len(x),len(u))
                    if ig==len(grids)-1: # These Cartesian neighborhoods do not wrap around u.
                        high=maximum_filter(vals,size=(3,3),mode='nearest')
                    else:high=maximum_filter(vals,size=(3,3),mode=('nearest','wrap'))
                    ix,iu=np.where((vals==high)&(vals>thresholds[typ]))
                    for i,k in zip(ix,iu):
                        val=vals[i,k]
                        # Merge neighboring grids at similar physical coordinates.
                        key=(j,round(tw[1]*15),round(x[i]*55),round(u[k]*15))
                        prev=pool[typ].get(key)
                        if prev is None or val>prev[0]:
                            pool[typ][key]=(val,(ig,it,ij,int(i),int(k),typ))
        for _,_,_,_,_,_,_,base in grid.groups:
            if isinstance(base,np.memmap):base._mmap.madvise(mmap.MADV_DONTNEED)
    return peaks,float(detmin),pool


def contact(grids,c,key):
    ig,it,ij,ix,iu,typ=key;g0=grids[ig]
    j,x,u,B,g,wh,_,base=g0.groups[ij];i=ix*len(u)+iu;tw=g0.time[it]
    ct=(tw@c.reshape(len(tw),-1)).reshape(-1,3)
    weights=np.stack([np.outer(B.r[a][ix],B.az[b][iu]).ravel() for a,b in R.physical.JETS])
    _,v,w,A,M,D=base[it][:,i,:]+weights@ct
    n=np.cross(v,w);area=np.linalg.norm(n);n/=area
    J=np.stack((v,w));I=J@J.T
    if typ:
        W=np.linalg.inv(np.linalg.cholesky(I));target=np.array([[A@n,M@n],[M@n,D@n]])
    else:W=wh[i];target=I-g[i]
    vals,vec=np.linalg.eigh(W@target@W.T);z=np.argmax(abs(vals));value=vals[z];a,b=W.T@vec[:,z];tangent=a*v+b*w
    if typ:
        acc=a*a*A+2*a*b*M+b*b*D
        acc=(acc-(acc@n)*n)/area
        grad=[np.cross(w,acc)-2*value*a*tangent,np.cross(acc,v)-2*value*b*tangent,a*a*n,2*a*b*n,b*b*n]
    else:grad=[2*a*tangent,2*b*tangent]
    space=sum(np.outer(weights[h+1],v0) for h,v0 in enumerate(grad))
    return abs(value),np.sign(value)*np.kron(tw,space.ravel())


def smoother(shape):
    td,nr,nf,_=shape
    # Smooth changes of B-spline control rows, angular frequencies and time orders.
    A=np.eye(nr);d1=np.diff(np.pad(A,((1,1),(0,0))),axis=0)
    d2=np.diff(np.pad(A,((2,2),(0,0))),n=2,axis=0)
    kernel=np.linalg.inv(A+1.2*d1.T@d1+.4*d2.T@d2)
    time=(1+(np.arange(td)/3)**2)**-.5
    az=(1+(((1+np.arange(nf))//2)/5)**2)**-.5
    def smooth(rows):
        rr=rows.reshape(-1,*shape)
        rr=np.einsum('ij,atjfc->atifc',kernel,rr,optimize=True)
        rr*=time[None,:,None,None,None]*az[None,None,None,:,None]
        return rr.reshape(rows.shape)
    return smooth


def process(o):
    with np.load(o.parent,allow_pickle=False) as z:
        c=z['c'];parent=str(z['sha']);level=tuple(int(i) for i in z['level'])
        if hashlib.sha256(c.tobytes()).hexdigest()!=parent or int(z['keep'])!=13:raise ValueError('wrong field')
    out=Path(o.out);out.mkdir(exist_ok=True,parents=True)
    f=R.ReleasedFamily(o.manifest,13);grids=[]
    cache=tempfile.TemporaryDirectory(prefix='jet-cache-',dir=out)
    for ig,(dims,shift) in enumerate(PARAMS):
        g=block.Grid(f,level,dims,shift)
        for ij,group in enumerate(g.groups):
            raw=group[-1]
            path=Path(cache.name)/f'{ig}-{ij}.npy'
            arr=np.lib.format.open_memmap(path,mode='w+',dtype='f8',shape=(len(raw),*raw[0].shape))
            for it,entry in enumerate(raw):arr[it]=entry
            arr.flush();arr._mmap.madvise(mmap.MADV_DONTNEED)
            g.groups[ij]=(*group[:-1],arr)
        grids.append(g)
    del raw,group,entry
    grids.append(point_grid(f,level))
    smooth=smoother(c.shape)
    emit=lambda **kw:print(json.dumps(kw),flush=True)
    def summary(p):return [[float(i) for i in v] for v in p]
    p,det,_=scan(grids,c,None)
    emit(stage='initial',parent=parent,grids=summary(p),min_det=det)
    for step in range(o.steps):
        E,K=p.max(axis=0)
        # Above the reach screen the curvature objective takes priority.
        target=np.array([.92*E,min(2.687,K-.012)])
        p,_,pool=scan(grids,c,[.94*target[0],target[1]-.033])
        keys={}
        def add(rows,budgets):
            for typ,n in enumerate(budgets):
                candidates=sorted(rows[typ].values(),reverse=True)[:n]
                for val,tag in candidates:
                    if tag not in keys:keys[tag]=None
        add(pool,[120,175])
        bulkvec=bulk.bulk_direction(f,grids[0],c,level).ravel()
        won=False
        for exchange in range(o.exchanges):
            J=np.empty((len(keys),c.size));S=np.empty_like(J);typ=[];v=[];norm=[]
            for key in keys:
                value,row=contact(grids,c,key)
                srow=smooth(row[None,:])[0];scale=np.sqrt(row@srow)
                if scale<1e-11:continue
                i=len(v);J[i]=row/scale;S[i]=srow/scale
                v.append(value);norm.append(scale);typ.append(key[-1])
            J=J[:len(v)];S=S[:len(v)]
            H=J@S.T;mult=.15 if K>o.kcap else .55
            rhs=(target[np.array(typ)]-v)/norm-mult*(J@bulkvec);del J
            def obj(y):
                h=H@y+.0005*y
                return .5*(y@h)+rhs@y,h+rhs
            sol=minimize(obj,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(rhs),
                         options={'maxiter':700,'ftol':1e-15,'gtol':5e-11})
            dc=(mult*bulkvec-S.T@sol.x).reshape(c.shape);del S,H
            best=None;probe=None
            for alpha in (1.,.6,.35,.2,.10,.05,.025,.0125):
                trial=c+alpha*dc
                tests,mindet,exposed=scan(grids,trial,target if alpha in (1.,.6) else None)
                e,k=tests.max(axis=0)
                if alpha==1.:probe=exposed
                gain=(K-k)+.14*(E-e)
                if K<=o.kcap:gain=(E-e)-2*max(0,k-o.kcap)
                if mindet>.005 and e<=E+.0015 and k<=max(o.kcap,K-.00002) and gain>2e-5:
                    if best is None or gain>best[0]:best=(gain,alpha,trial,tests,mindet)
                if alpha==.35 and best and best[1]>=.6:break
            if best is not None and (best[1]>=.2 or exchange+1==o.exchanges):
                gain,alpha,c,p,det=best;sha=hashlib.sha256(c.tobytes()).hexdigest()
                np.savez(out/'next.npz',c=c,level=level,keep=13,sha=sha);(out/'next.npz').replace(out/'latest.npz')
                emit(step=step,exchange=exchange,alpha=alpha,gain=gain,field=sha,grids=summary(p),min_det=det,rows=len(rhs),
                     rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
                won=True;break
            before=len(keys);add(probe,[30,50]);emit(stage='exchange',step=step,iteration=exchange,added=len(keys)-before,
                                                    best_alpha=best[1] if best else None)
        if not won:break


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('parent');p.add_argument('out')
    p.add_argument('--kcap',type=float,default=2.71);p.add_argument('--steps',type=int,default=6);p.add_argument('--exchanges',type=int,default=3);process(p.parse_args())
