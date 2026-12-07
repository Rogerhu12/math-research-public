"""Compute the harmonic marking, full scalar density, periods and physical two-jets on a torus."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.ndimage import map_coordinates
from scipy.sparse.linalg import splu

TAU = 2 * np.pi
EX = np.array([1., 0., 0.])
EZ = np.array([0., 0., 1.])


def grid(n, shift=0.):
    knots = TAU * (np.arange(n) + shift) / n
    return np.stack(np.meshgrid(knots, knots, indexing="ij"), axis=-1)


def fourier_modes(u, v):
    """Each basis vanishes at both material x-axis meridians' inner and outer points."""
    terms = []
    def add(f, fu, fv):
        terms.append((f, fu, fv))
    for k in (0, 1, 2):
        cu, su = np.cos(2*k*u), np.sin(2*k*u)
        for m in (1, 2, 3):
            c, s = np.cos(m*v), np.sin(m*v)
            add(cu*s, -2*k*su*s, m*cu*c)
            if k:
                add(su*s, 2*k*cu*s, m*su*c)
    for k in (1, 2):
        cu, su = np.cos(2*k*u), np.sin(2*k*u)
        for m in (0, 1, 2, 3):
            c, s = np.cos(m*v), np.sin(m*v)
            add((cu-1)*c, -2*k*su*c, -m*(cu-1)*s)
            add(su*c, 2*k*cu*c, -m*su*s)
    add(np.cos(2*v)-1, 0*v, -2*np.sin(2*v))
    add(np.cos(3*v)-np.cos(v), 0*v, np.sin(v)-3*np.sin(3*v))
    return np.stack([np.stack(x, axis=-1) for x in terms], axis=-2)


MODES = fourier_modes(np.array(0.), np.array(0.)).shape[0]


def radius_fields(p, z, pre=None):
    u, v = p[...,0], p[...,1]
    base = np.stack([.495+.005*np.cos(4*u), -.02*np.sin(4*u), 0*u], axis=-1)
    if np.any(z):
        modes = pre if pre is not None else fourier_modes(u,v)
        base += np.einsum("...mi,m->...i", modes,z)
    return tuple(np.moveaxis(base, -1, 0))


def physical(p, z, b=0., pre=None):
    u, v = p[...,0], p[...,1]
    r, ru, rv = radius_fields(p,z,pre)
    er = np.stack([np.cos(u),np.sin(u),0*u],axis=-1)
    et = np.stack([-np.sin(u),np.cos(u),0*u],axis=-1)
    e = np.cos(v)[...,None]*er + np.sin(v)[...,None]*EZ
    ev = -np.sin(v)[...,None]*er + np.cos(v)[...,None]*EZ
    x = er + r[...,None]*e
    xu = (1+r*np.cos(v))[...,None]*et + ru[...,None]*e
    xv = r[...,None]*ev + rv[...,None]*e
    if b:
        d = 1-2*b*x[...,0]+b*b*np.sum(x*x,axis=-1)
        y = (x-b*np.sum(x*x,axis=-1)[...,None]*EX)/d[...,None]
        def deriv(t):
            dot=np.sum(x*t,axis=-1)
            return (t-2*b*dot[...,None]*EX-y*(-2*b*t[...,0]+2*b*b*dot)[...,None])/d[...,None]
        return y, deriv(xu), deriv(xv)
    return x,xu,xv


def gram(xu,xv):
    return np.stack([np.sum(xu*xu,axis=-1),np.sum(xu*xv,axis=-1),
                     np.sum(xv*xv,axis=-1)],axis=-1)


def det(g):
    return g[...,0]*g[...,2]-g[...,1]**2


def symmetric(g):
    return np.stack([g[...,0],g[...,1],g[...,1],g[...,2]],axis=-1).reshape(g.shape[:-1]+(2,2))


class Mesh:
    def __init__(self,n):
        self.n=n
        self.delta=TAU/n
        self.p=grid(n)
        ids=np.arange(n*n).reshape(n,n)
        self.cell=np.stack([ids,np.roll(ids,-1,axis=0),np.roll(ids,(-1,-1),axis=(0,1)),
                            np.roll(ids,-1,axis=1)],axis=-1).reshape(-1,4)
        self.rows=np.broadcast_to(self.cell[:,:,None],(n*n,4,4)).ravel()
        self.cols=np.broadcast_to(self.cell[:,None,:],(n*n,4,4)).ravel()
        self.samples=[]
        for sx in (.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)):
            for sy in (.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)):
                p=self.p.reshape(-1,2)+self.delta*np.array([sx,sy])
                D=np.array([[-(1-sy),1-sy,sy,-sy],[-(1-sx),-sx,sx,1-sx]])
                modes=fourier_modes(p[:,0],p[:,1]) if n<=32 else None
                self.samples.append((p,D,modes))

    def solve(self,z):
        n=self.n
        stiff=np.zeros((n*n,4,4))
        load=np.zeros((n*n,2))
        tensors=[]
        for p,D,modes in self.samples:
            _,xu,xv=physical(p,z,pre=modes)
            g=gram(xu,xv)
            jac=np.sqrt(det(g))
            B=symmetric(np.stack([g[:,2],-g[:,1],g[:,0]],axis=-1)/jac[:,None])
            tensors.append(B)
            stiff+=(D.T @ B @ D)/4
            np.add.at(load,self.cell,-self.delta*(D.T @ B)/4)
        mat=sparse.coo_matrix((stiff.ravel(),(self.rows,self.cols)),shape=(n*n,n*n)).tocsc()
        h=np.zeros((n*n,2))
        h[1:]=splu(mat[1:,1:]).solve(load[1:])
        cap=np.zeros((2,2))
        for (_,D,_),B in zip(self.samples,tensors):
            grad=np.eye(2)+D @ h[self.cell]/self.delta
            cap+=np.mean(np.swapaxes(grad,-1,-2) @ B @ grad,axis=0)/4
        return Marking(h.reshape(n,n,2),cap)


def spectral(a,axis):
    n=a.shape[axis]
    f=np.fft.fftfreq(n,1/n)
    f[n//2]=0
    shape=[1]*a.ndim
    shape[axis]=n
    return np.fft.ifft(np.fft.fft(a,axis=axis)*(1j*f).reshape(shape),axis=axis).real


class Marking:
    def __init__(self,h,cap):
        self.h=h
        self.cap=cap
        self.n=len(h)
        self.dh=np.stack([spectral(h,0),spectral(h,1)],axis=-1)

    def sample(self,p,derivative=False):
        shape=p.shape[:-1]
        q=(p.reshape(-1,2)*self.n/TAU).T
        a=self.dh if derivative else self.h
        tail=a.shape[2:]
        a=a.reshape(self.n,self.n,-1)
        values=[map_coordinates(a[...,j],q,order=3,mode='grid-wrap') for j in range(a.shape[-1])]
        return np.stack(values,axis=-1).reshape(shape+tail)

    def invert(self,eta):
        p=eta.copy()
        for _ in range(14):
            res=p+self.sample(p)-eta
            if np.max(abs(res))<2e-12:
                break
            J=np.eye(2)+self.sample(p,True)
            dp=np.linalg.solve(J,res[...,None])[...,0]
            l=np.maximum(1,np.linalg.norm(dp,axis=-1)/1.1)
            p-=dp/l[...,None]
        residual=float(np.max(abs(p+self.sample(p)-eta)))
        if residual>2e-7:
            raise ValueError(f"harmonic inverse residual {residual}")
        return p


def area(z,b,n=72):
    x,xu,xv=physical(grid(n),z,b)
    return TAU**2*np.mean(np.linalg.norm(np.cross(xu,xv),axis=-1))


AREA=area(np.zeros(MODES),0.,192)


def fields(mesh,z,time,eta,marking=None,shift=None):
    mark=marking or mesh.solve(z)
    beta=time*(np.array([0.,np.pi])+mark.sample(np.array([0.,np.pi])))
    if shift is not None:
        beta+=time*(1-time)*shift
    p=mark.invert(eta+beta)
    x,xu,xv=physical(p,z,.001*time)
    scale=np.sqrt(AREA/area(z,.001*time))
    g=symmetric(gram(xu,xv))*scale**2
    J=np.eye(2)+mark.sample(p,True)
    Ji=np.linalg.inv(J)
    actual=np.swapaxes(Ji,-1,-2) @ g @ Ji
    density=np.sqrt(np.linalg.det(actual))
    return dict(p=p,X=scale*x,metric=actual,density=density,capacity=mark.cap,
                min_jac=np.linalg.det(J).min(),beta=beta,scale=scale)


def relative(g,g0):
    L=np.linalg.cholesky(g0)
    Li=np.linalg.inv(L)
    return np.linalg.eigvalsh(Li@g@np.swapaxes(Li,-1,-2))-1


def record(f,f0):
    g=f['metric']; d=f['density']/f0['density']-1
    c=f['capacity']; ci=np.linalg.inv(c)*np.sqrt(np.linalg.det(c))
    dev=g/f['density'][...,None,None]-ci
    return dict(density_max=float(abs(d).max()),density_min_ratio=float(d.min()+1),
                density_max_ratio=float(d.max()+1),density_log_rms=float(np.mean(np.log1p(d)**2)**.5),
                full_metric_peak=float(abs(relative(g,f0['metric'])).max()),
                capacity=c.tolist(),capacity_det=float(np.linalg.det(c)),
                harmonic_metric_error=float(abs(dev).max()),min_harmonic_jac=float(f['min_jac']))


def physical_checks(z,t):
    p=grid(64); x,xu,xv=physical(p,z,.001*t)
    scale=(AREA/area(z,.001*t))**.5
    x,xu,xv=scale*x,scale*xu,scale*xv
    cross=np.cross(xu,xv)
    normal=cross/np.linalg.norm(cross,axis=-1,keepdims=True)
    g=symmetric(gram(xu,xv))
    b=np.stack([np.sum(normal*spectral(xu,0),axis=-1),np.sum(normal*spectral(xu,1),axis=-1),
                np.sum(normal*spectral(xv,1),axis=-1)],axis=-1)
    Li=np.linalg.inv(np.linalg.cholesky(g))
    principal=np.linalg.eigvalsh(Li@symmetric(b)@np.swapaxes(Li,-1,-2))
    vol=TAU**2*np.mean(np.sum(x*cross,axis=-1))/3
    rcheck=.307
    flat=x[::2,::2].reshape(-1,3)
    normals=normal[::2,::2].reshape(-1,3)
    from scipy.spatial.distance import cdist
    cs=cdist(flat+rcheck*normals,flat-rcheck*normals)-2*rcheck
    sample_d=cdist(flat,flat).max()
    return dict(max_curvature=float(np.max(abs(principal))),volume=float(vol),area=float(AREA),
                two_sphere_gap=float(cs.min()),sample_diameter=float(sample_d),
                enclosing_diameter=float(2*np.linalg.norm(x,axis=-1).max()))


def plain(x):
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x))


def output(path,value):
    path.write_text(json.dumps(value,indent=2,default=plain))


def base(cfg,out):
    zero=np.zeros(MODES)
    for n in cfg['levels']:
        mesh=Mesh(n)
        reg=mesh.solve(zero)
        eta=grid(cfg['held_material'])
        results=[]
        all_density=[]; all_metric=[]; all_p=[]
        ref=fields(mesh,zero,0.,eta,reg)
        for t in np.linspace(0,1,9):
            f=fields(mesh,zero,t,eta,reg)
            results.append(dict(t=t,**record(f,ref),**physical_checks(zero,t)))
            all_density.append(f['density']);all_metric.append(f['metric']);all_p.append(f['p'])
        np.savez_compressed(out/f'analytic-mobius-whole-torus-{n}.npz',density=all_density,
                            metric=all_metric,material_preimages=all_p,harmonic_correctors=reg.h,
                            canonical_material=eta,capacity=reg.cap)
        output(out/f'analytic-mobius-whole-torus-{n}.json',results)
        print('baseline',n,results[-1],flush=True)

def geometric_penalty(z,t,n=18):
    p=grid(n)
    x,xu,xv=physical(p,z,.001*t)
    sc=(AREA/area(z,.001*t,36))**.5
    x,xu,xv=sc*x,sc*xu,sc*xv
    normal=np.cross(xu,xv)
    normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
    g=symmetric(gram(xu,xv))
    h=symmetric(np.stack([np.sum(normal*spectral(xu,0),axis=-1),
                          np.sum(normal*spectral(xu,1),axis=-1),
                          np.sum(normal*spectral(xv,1),axis=-1)],axis=-1))
    Li=np.linalg.inv(np.linalg.cholesky(g))
    k=np.linalg.eigvalsh(Li@h@np.swapaxes(Li,-1,-2))
    rs=radius_fields(p,z)[0]
    return np.concatenate([4*np.maximum(abs(k)-3.06,0).ravel()/np.sqrt(n*n),
                           4*np.maximum(.30-rs,0).ravel()/n,4*np.maximum(rs-.68,0).ravel()/n,
                           [max(0,2*np.max(np.linalg.norm(x,axis=-1))-3.18) if t==0 else 0.]])


def joint(cfg,out):
    times=np.array(cfg['fit_times'])
    nt=len(times)
    width=MODES+2
    mesh=Mesh(cfg['work_harmonic'])
    eta=grid(cfg['work_material'],.2113)
    z=np.zeros((nt,width))
    # A real odd perturbation makes the physical initial/terminal shapes free of the old mirror constraint.
    z[:,0]=.002*(1+.4*times)
    z[:,3]=.0015*np.cos(np.pi*times)
    def evaluate(row,t):
        f=fields(mesh,row[:MODES],t,eta,shift=row[MODES:])
        c=f['capacity']
        target=np.r_[np.log(f['density']).ravel()/np.sqrt(eta.shape[0]*eta.shape[1]),
                     1.5*np.log(c[0,0]/c[1,1]),3*c[0,1]]
        geometry=geometric_penalty(row[:MODES],t)
        return target,geometry,f
    def assemble(values,coef):
        a=[v[0] for v in values]
        mean=np.mean(a,axis=0)
        return np.concatenate([*(x-mean for x in a),*(v[1] for v in values),
                               .03*coef.ravel(),.035*np.diff(coef,axis=0).ravel()])
    history=[]
    for iteration in range(cfg['iterations']+1):
        values=[evaluate(row,t) for row,t in zip(z,times)]
        res=assemble(values,z)
        history.append(dict(iteration=iteration,obj=float(res@res/2),
                            max_density_log=float(np.max(abs(np.log(values[-1][2]['density']/values[0][2]['density'])))),
                            peak_metric=float(abs(relative(values[-1][2]['metric'],values[0][2]['metric'])).max()),
                            geometry_penalty=float(max(abs(v[1]).max() for v in values))))
        output(out/'joint-history.json',history)
        np.save(out/'joint-state.npy',z)
        print('whole joint',history[-1],flush=True)
        if iteration==cfg['iterations']:
            break
        cols=[]
        shape_weights=np.r_[np.ones(MODES)*.013,[.25,.25]]
        for it,(row,t) in enumerate(zip(z,times)):
            for k in range(width):
                if t in (0,1) and k>=MODES:
                    cols.append(np.zeros_like(res))
                    continue
                step=2.5e-5*shape_weights[k]
                newrow=row.copy();newrow[k]+=step
                trial=evaluate(newrow,t)
                pert=values.copy();pert[it]=trial
                cc=z.copy();cc[it,k]+=step
                cols.append((assemble(pert,cc)-res)/step*shape_weights[k])
        J=np.stack(cols,axis=1)
        lm=cfg['damping']
        dz=-np.linalg.solve(J.T@J+lm*np.eye(J.shape[1]),J.T@res).reshape(nt,width)
        factor=min(1.,1/max(1e-16,np.max(abs(dz))))
        dg=dz*factor*shape_weights
        accepted=False
        for alpha in [1,.5,.25,.125,.0625,.03125,.015625]:
            cand=z+alpha*dg
            try:
                vv=[evaluate(row,t) for row,t in zip(cand,times)]
                rr=assemble(vv,cand)
            except (ValueError,np.linalg.LinAlgError):
                continue
            if rr@rr<res@res:
                z=cand
                history[-1]['step']=alpha*factor
                accepted=True
                break
        if not accepted:
            break
    mesh=Mesh(cfg['held_harmonic']); eta=grid(cfg['held_material'],.1037)
    held=[]; allx=[]; allg=[]; allp=[]; alld=[];allz=[]
    for t in np.linspace(0,1,9):
        row=np.array([np.interp(t,times,z[:,j]) for j in range(width)])
        f=fields(mesh,row[:MODES],t,eta,shift=row[MODES:])
        if t==0:
            ref=f
        held.append(dict(t=t,**record(f,ref),**physical_checks(row[:MODES],t)))
        allx.append(f['X']);allg.append(f['metric']);allp.append(f['p']);alld.append(f['density'])
        allz.append(row)
    marks=np.array([[0.,0.],[np.pi,0.]])
    def physical_marks(row,t):
        return fields(mesh,row[:MODES],t,marks,shift=row[MODES:])['X']
    m0=physical_marks(z[0],0.)
    m1=physical_marks(z[-1],1.)
    chord=lambda a: np.linalg.norm(a[0]-a[1])
    stats=dict(initial_mark_distance=chord(m0),terminal_mark_distance=chord(m1),
               material_lower=(chord(m0)-chord(m1))/2,
               relative_to_initial_enclosing=(chord(m0)-chord(m1))/(2*held[0]['enclosing_diameter']),
               volume_change=held[-1]['volume']-held[0]['volume'],max_geometry_curvature=max(h['max_curvature'] for h in held),
               min_two_sphere_gap=min(h['two_sphere_gap'] for h in held),worst_metric=max(h['full_metric_peak'] for h in held))
    output(out/'joint-independent-nine-time.json',dict(controls=MODES,fields=held,summary=stats))
    np.savez_compressed(out/'joint-independent-nine-time.npz',canonical_material=eta,
                        world=allx,metric=allg,density=alld,preimages=allp,
                        coefficient_history=allz,initial_mark=m0,terminal_mark=m1)
    print('joint held',stats,flush=True)


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2])
    out.mkdir(parents=True,exist_ok=True)
    base(cfg,out)
    joint(cfg,out)
