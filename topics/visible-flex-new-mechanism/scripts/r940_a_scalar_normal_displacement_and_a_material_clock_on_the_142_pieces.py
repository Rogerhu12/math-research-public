"""Test a scalar normal correction jointly with a C2 change of material coordinates.

The geometric fields, spline conventions and checked hashes come from the
frozen Gauge142 reader at 5a3e01d67b6b721dc58cb136a7a8f2decede9e8a.
These are sampled diagnostics, including interpolation of the shifted metric.
"""
import copy
import hashlib
import json
from pathlib import Path
import runpy
import sys
import time

import numpy as np
import scipy.sparse as sp

G = runpy.run_path(sys.argv[1])
started = time.monotonic()
G['opening'].__globals__['started'] = started
dot, cross, gram, whiten, pencil, create, normop = [
    G[k] for k in ('dot', 'cross', 'gram', 'whiten', 'pencil', 'create', 'normop')]
log = G['log']
radius = .2986651


def elapsed():
    return dict(seconds=time.monotonic() - started, memory=G['memory']())


def normal(F):
    n = cross(F[2], F[1])
    return n / np.sqrt(dot(n, n))


def submesh(M, rid, aid):
    N = copy.copy(M.N)
    N.v = N.v[rid]
    N.phi = N.phi[aid]
    N.radial = (1. - N.v)[:, None]
    X = M.X[:, :, rid][:, :, :, aid]
    return N, X


def hermite_mesh(N, X):
    # Components of the metric in (L dv, C rho dtheta) and their two
    # first derivatives. The mixed derivative is estimated numerically.
    _, a, b, c, d, e = X
    def slope(da, db):
        return np.stack([2*dot(a, da), dot(a, db)+dot(b, da), 2*dot(b, db)])
    v = slope(N.L*c, N.L*d + b/N.radial)
    z = slope(N.C*N.radial*d, N.C*N.radial*e)
    mixed = .5*(np.gradient(v, N.phi, axis=2)+np.gradient(z, N.v, axis=1))
    return gram(X), v, z, mixed


def stencil(points, q):
    i = np.clip(np.searchsorted(points, q)-1, 0, len(points)-2)
    h = points[i+1]-points[i]
    z = (q-points[i])/h
    return [(i, (1-z)**2*(1+2*z), h*z*(1-z)**2),
            (i+1, z**2*(3-2*z), h*z*z*(z-1))]


def shifted(N, fields, y):
    a, b, av, bv, az, bz = y
    # At the pole the finite map has to be a Cartesian displacement,
    # not an additive angular increment with an anisotropic leading term.
    r=N.radial
    z=np.clip((N.v[:,None]-.58)/.33,0.,1.)
    c=z**3*(10.+z*(-15.+6.*z))
    cv=30*z**2*(1.-z)**2/.33
    U,V=r+a,r*b
    d=np.hypot(U,V)
    t=np.arctan2(V,U)
    def chain(A,B,da,db,dc):
        return (da+c*((U/d-1.)*A+V/d*B)+dc*(d-U),
                db+c*((U*B-V*A)/(d*d)-db)+dc*(t-b))
    av,bv=chain(av-1.,r*bv-b,av,bv,cv)
    az,bz=chain(az,r*bz,az,bz,0.)
    a,b=a+c*(d-U),b+c*(t-b)
    v, phi = N.v[:, None]-a, N.phi[None, :]-b
    g, gv, gz, gvz = fields
    h = np.zeros_like(g)
    for i, w, u in stencil(N.v, v):
        for j, r, s in stencil(N.phi, phi):
            h += w*r*g[:, i, j] + u*r*gv[:, i, j] + w*s*gz[:, i, j] + u*s*gvz[:, i, j]
    A, B, C = h
    p = 1.-av
    q = -N.L*az/(N.C*N.radial)
    z = -N.C*(1.-v)*bv/N.L
    t = (1.-bz)*(1.-v)/N.radial
    return (A*p*p+2*B*p*z+C*z*z,
            A*p*q+B*(p*t+q*z)+C*z*t,
            A*q*q+2*B*q*t+C*t*t), float(np.min(p*t-q*z))


def polar_clock(N):
    # Near the pole the two extra fields are the transverse linear maps
    # (-x,-y) and (-x,y), so the pole scale and anisotropy are both free.
    u = (N.v[:, None]-.58)/.33
    x = np.clip(u, 0., 1.)
    j = x**3*(10.+x*(-15.+6.*x))
    jv = 30.*x**2*(1.-x)**2/.33
    r = N.radial
    c, s = np.cos(2*N.phi), np.sin(2*N.phi)
    h = np.ones_like(c)
    zero = np.zeros((len(N.v), len(c)))
    rows = [(j*r*h, j*r*c), (zero, j*s),
            ((jv*r-j)*h, (jv*r-j)*c), (zero, jv*s),
            (zero, -2*j*r*s), (zero, 2*j*c)]
    return [sp.csr_matrix(np.stack(v, axis=-1).reshape(-1, 2)) for v in rows]


def clock_maps(N, knots, waves):
    C = G['scalar_maps'](N, knots, waves)
    P = polar_clock(N)
    return [[sp.hstack([c, P[2*j+i]], format='csr') for i,c in enumerate(row)]
            for j,row in enumerate(C)]


def clock_apply(C, y, shape):
    return [(p@y).reshape(shape) for row in C for p in row]


def basis(N, knots, m):
    angles = np.linspace(0., np.pi/2, m+1)
    matrices = []
    for i,j in N.pairs:
        u = G['matrix_basis'](knots, N.v, i)/(N.L**i*(N.radial*N.C)**j)
        v = G['matrix_basis'](angles, N.phi, j)
        matrices.append((u, v))
    return matrices, G['polar_rows'](N)


def direction(N, F, knots, m):
    # One unknown per node multiplies one actual normal taken from the
    # full physical jet grid. Reflect its Cartesian components as vectors.
    h = len(knots)-1
    iv = np.argmin(abs(N.v[:, None]-np.array(knots[:-2])), axis=0)
    iz = np.argmin(abs(N.phi[:, None]-np.linspace(0., np.pi/2, m+1)), axis=0)
    samples = normal(F)[:, iv][:, :, iz].copy()
    samples[2, 0] = 0.
    samples[1, :, 0] = samples[0, :, -1] = 0.
    rows, cols, weights = [], [], []
    for i in range(-1,h-1):
        for j in range(-1,m+2):
            u, v = abs(i), j
            if j < 0:
                v = 1
            if j > m:
                v = m-1
            sign = np.array([-1 if j>m else 1, -1 if j<0 else 1, -1 if i<0 else 1])
            rows.append((i+1)*(m+3)+j+1)
            cols.append(u*(m+1)+v)
            weights.append(samples[:, u, v]*sign)
    return [sp.csr_matrix((d,(rows,cols)), shape=((h+3)*(m+3),(h-1)*(m+1)))
            for d in np.array(weights).T]


def expand(B, D):
    jet, pole = B
    output = []
    for j,(u,v) in enumerate(jet):
        A = sp.kron(sp.csr_matrix(u), sp.csr_matrix(v), format='csr')
        row = []
        for i,d in enumerate(D):
            tail = sp.csr_matrix(pole[j].reshape(-1,3)) if i==2 else sp.csr_matrix((A.shape[0],3))
            M = sp.hstack([A@d,tail],format='csr')
            M.eliminate_zeros()
            row.append(M)
        output.append(row)
    return output


def deform(B, D, h):
    jet, pole = B
    coeff = [d@h[:-3] for d in D]
    Y = np.asarray([[u@x.reshape(u.shape[1],v.shape[1])@v.T for x in coeff] for u,v in jet])
    Y[:,2] += pole@h[-3:]
    return Y


def gram_jacobian(F, H, mult):
    u,v,w = mult
    U,V = whiten(F, mult)
    def row(a,b):
        m = list(u*a+v*b)+list(w*b)
        return sum(P.multiply(s.ravel()[:, None]) for P,s in zip(H[1]+H[2],m)).tocsr()
    o = np.zeros_like(U)
    return [row(2*U,o), row(np.sqrt(2)*V,np.sqrt(2)*U), row(o,2*V)]


def curvature(F):
    n = normal(F)
    z = [-radius*dot(n,d) for d in F[3:]]
    return pencil(gram(F),z)


def focus_rows(F,H,threshold):
    # Differential of the two signed generalized eigenvalues, including
    # the normal derivative and the perturbed first form.
    e,f,g,hi,lo = curvature(F)
    ang = .5*np.arctan2(np.sqrt(2.)*f,e-g)
    n = normal(F)
    u,v,w = create(None,F)
    U,V = whiten(F,(u,v,w))
    rows, values = [], []
    for sign,k,phi in [(1.,hi,ang),(-1.,lo,ang+np.pi/2)]:
        hit = (sign*k > threshold)
        if not np.any(hit):
            continue
        b = w*np.sin(phi)
        a = u*np.cos(phi)+v*np.sin(phi)
        d = a*F[1]+b*F[2]
        dd = a*a*F[3]+2*a*b*F[4]+b*b*F[5]
        p = radius*(u*dot(U,dd)+v*dot(V,dd))*n - 2*k*a*d
        q = radius*w*dot(V,dd)*n - 2*k*b*d
        pieces = [p,q,-radius*a*a*n,-2*radius*a*b*n,-radius*b*b*n]
        rows.append(sum(M[hit.ravel()].multiply((sign*s[hit])[:, None])
                        for Q,V0 in zip(H[1:],pieces) for M,s in zip(Q,V0)).tocsr())
        values.append(sign*k[hit])
    if not rows:
        return sp.csr_matrix((0,H[0][0].shape[1])), np.zeros(0)
    return sp.vstack(rows,format='csr'), np.concatenate(values)


def evaluate(N,X,H0,F,shift,disp):
    V = F+disp
    Gp, determinant = shifted(N,H0,shift)
    p = pencil(Gp,gram(V))
    m = p[-2]-1.
    l = 1.-p[-1]
    spec = np.maximum(m,l)
    loc = np.unravel_index(np.argmax(spec),spec.shape)
    a,b = curvature(V)[-2:]
    cost = np.maximum(a,-b)
    k = np.unravel_index(np.argmax(cost),cost.shape)
    return dict(spec=float(spec.max()),rms=float(np.sqrt(np.mean(spec**2))),
                at=[float(N.v[loc[0]]),float(N.phi[loc[1]])],
                disp=float(np.sqrt(dot(disp[0],disp[0])).max()),
                grad=float(np.max(abs(disp[1:3]))),det=determinant,
                focus=float(cost.max()),focus_at=[float(N.v[k[0]]),float(N.phi[k[1]])])

def fit(cfg, N, X, F, H0, C, T, B, D, R, W, eps):
    shape = F.shape[2:]
    M = create(None,X)
    u,v,w = M
    maps = expand(B,D)
    n = maps[0][0].shape[1]
    z = T[0].shape[1]
    reg = sp.csr_matrix((n,n))
    for row,weight in zip(maps,eps):
        for P in row:
            A = weight*P
            reg += A.T@A
    gram_penalty = sp.block_diag([reg,R], format='csr')
    q = np.zeros(n+z)
    for it, (mix,weight,focus_weight,cap_weight) in enumerate(cfg['iterations']):
        Y = F+deform(B,D,q[:n])
        r = clock_apply(C,q[n:],shape)
        g,det = shifted(N,H0,r)
        aa,bb,cc = gram(Y)-g
        E = np.stack([u*u*aa,np.sqrt(2.)*u*(v*aa+w*bb),v*v*aa+2*v*w*bb+w*w*cc])
        J = [sp.hstack([p,t],format='csr') for p,t in zip(gram_jacobian(Y,maps,M),T)]
        scale = normop(E).ravel()
        A = W.copy()
        if it:
            A = A*np.sqrt(1.+weight*np.minimum(9.,scale/(np.mean(scale)+1.e-9))**2)
        K = gram_penalty.copy()
        b = np.zeros(n+z)
        for j,P in enumerate(J):
            Q = P.multiply(A[:,None]).tocsr()
            K += Q.T@Q
            b += Q.T@(A*(P@q-E[j].ravel()))
        rfocus, f0 = focus_rows(Y,maps,cfg['focus_start'])
        if len(f0):
            Z = focus_weight*rfocus
            rhs = Z@q[:n]+focus_weight*(np.minimum(f0,cfg['focus_target'])-f0)
            K += sp.block_diag([Z.T@Z,sp.csr_matrix((z,z))],format='csr')
            b[:n] += Z.T@rhs
        # A coefficient cap restrains each local scalar. The three
        # additional polar controls are checked on the actual field.
        hit = np.flatnonzero(abs(q[:n-3])>cfg['cap_start'])
        if len(hit):
            K += sp.csr_matrix((np.full(len(hit),cap_weight**2),(hit,hit)),shape=K.shape)
            b[hit] += cap_weight**2*cfg['cap_target']*np.sign(q[hit])
        sol = G['factor'](K+sp.eye(n+z,format='csr')*1.e-17)(b)
        if not it:
            probe = np.random.default_rng(214).normal(size=n+z)*1.e-9
            direct = deform(B,D,probe[:n])
            y = np.array([[(P@probe[:n]).reshape(shape) for P in row] for row in maps])
            assert np.max(abs(y-direct))<1.e-8
            du,dv,_,_ = G['tangent_differentials'](N,X,C,probe[n:])
            pred = G['perturbation'](X,du,dv,M)[0]+G['perturbation'](F,direct[1],direct[2],M)[0]
            err = np.max(abs(pred-np.stack([(P@probe).reshape(shape) for P in J])))
            assert err<1.e-13
            dx=deform(B,D,sol[:n])
            if len(f0):
                plus = curvature(F+1.e-4*dx)[-2:]
                minus = curvature(F-1.e-4*dx)[-2:]
                f1 = curvature(F)[-2:]
                num = np.concatenate([s*(p-m)[s*f>cfg['focus_start']]/2.e-4
                                      for p,m,f,s in zip(plus,minus,f1,[1.,-1.])])
                diff = np.max(abs(num-rfocus@sol[:n]))
                log('FOCAL_DIFFERENTIAL',error=float(diff),count=len(f0))
                assert diff<1.e-5*(1+abs(num).max())
            log('NORMAL_MATRIX',sites=int(np.prod(shape)),cols=[n,z],check=float(err),**elapsed())
        q = (1.-mix)*q+mix*sol
        yield it,q[:n],q[n:]


def run():
    base = json.loads(Path(sys.argv[2]).read_text())
    cfg = json.loads(Path(sys.argv[3]).read_text())
    out = Path(sys.argv[4])
    out.mkdir(exist_ok=True)
    base['angular'] = cfg['evaluation_angles']
    base['offsets'] = cfg['offsets']
    M,pieces,_ = G['opening'](base)
    N, X = M.N,M.X
    knots = np.asarray(base['mesh'])
    assert X.shape[2:] == (len(N.v),len(N.phi))
    eval_metric = hermite_mesh(N,X)
    info = []
    for m in cfg['angles']:
        rv = np.flatnonzero(np.isin(np.arange(len(N.v))%len(cfg['offsets']),cfg['train']))
        az = np.arange(0,len(N.phi),cfg['angular_stride'])
        assert az[-1]+1==len(N.phi)
        Nt,Xt = submesh(M,rv,az)
        trial_metric=hermite_mesh(Nt,Xt)
        B = basis(Nt,knots,m)
        Be = basis(N,knots,m)
        C = clock_maps(Nt,knots,m)
        Ce = clock_maps(N,knots,m)
        T=G['tangent_jacobian'](Nt,Xt,C,create(None,Xt))
        R=sp.eye(T[0].shape[1],format='csr')*1.e-13
        for row in C[1:]:
            for p in row:
                R+=cfg['tangent_regularization']*(p.T@p)
        W=np.ones(int(np.prod(Xt.shape[2:])))
        log('BASIS_READY',m=m,knots=len(knots),train=list(Xt.shape),evaluation=list(X.shape),**elapsed())
        for j,coeff in pieces():
            tests=[tau for k,tau in cfg['poses'] if k==j]
            for tau in tests:
                F=G['curve'](coeff,tau)
                Ft=F[:,:,rv][:,:,:,az]
                D=direction(N,F,knots,m)
                full=lambda y:clock_apply(Ce,y,F.shape[2:])
                zero=np.zeros(T[0].shape[1])
                p=evaluate(N,X,eval_metric,F,full(zero),np.zeros_like(F))
                log('ORIGINAL',piece=j,t=tau,m=m,**p,**elapsed())
                info.append([j,tau,m,-1,p])
                solutions=[]
                for it,h,y in fit(cfg,Nt,Xt,Ft,trial_metric,C,T,B,D,R,W,cfg['penalties']):
                    result=evaluate(N,X,eval_metric,F,full(y),deform(Be,D,h))
                    train=evaluate(Nt,Xt,trial_metric,Ft,clock_apply(C,y,Ft.shape[2:]),deform(B,D,h))
                    log('NORMAL_STEP',m=m,piece=j,t=tau,it=it,trained=train['spec'],tf=train['focus'],**result,**elapsed())
                    info.append([j,tau,m,it,result,train])
                    solutions.append(np.r_[h,y])
                path=out/('trial-%d-%d-%d.npz'%(m,j,int(tau*1000)))
                np.savez_compressed(path,solutions=np.array(solutions))
                log('NORMAL_FIELD',path=str(path),sha=hashlib.sha256(path.read_bytes()).hexdigest())
                summary=out/'normal.json'
                summary.write_text(json.dumps(info,indent=1),encoding='utf-8')
                log('SUMMARY',sha=hashlib.sha256(summary.read_bytes()).hexdigest(),**elapsed())
            if j>=max(k for k,t in cfg['poses']):
                break


if __name__=='__main__':
    run()
