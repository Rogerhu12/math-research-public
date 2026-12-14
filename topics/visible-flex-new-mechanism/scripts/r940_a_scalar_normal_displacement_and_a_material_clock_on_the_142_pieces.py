"""Test a scalar normal correction jointly with a C2 change of material coordinates.

The geometric fields, spline conventions and checked hashes come from the
frozen Gauge142 reader at 5a3e01d67b6b721dc58cb136a7a8f2decede9e8a.
These are sampled diagnostics, using a shared scalar correction and the original reverse clock.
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


def jacobi(N, X, v):
    # Reverse registration. Compare G(Y) against Psi^*g, g=G(X), where
    # Psi=exp_g(-v), hence the final physical map is Y o Psi^{-1}.
    # Use the full quadratic A=I-nabla v at the unshifted point.
    a,b,av,bv,ap,bp = v
    L,C,r = N.L,N.C,N.radial
    tangential = L*X[1]*a+C*r*X[2]*b
    dx = L*X[3]*a+C*r*X[4]*b+X[1]*av+(C*r/L)*X[2]*bv
    dy = L*X[4]*a+C*r*X[5]*b+(L/(C*r))*X[1]*ap+X[2]*bp
    n = normal(X)
    dx = dx - dot(n,dx)*n
    dy = dy - dot(n,dy)*n
    U,V = X[1]-dx, X[2]-dy
    D = (dot(U,U),dot(U,V),dot(V,V))
    # Rigorous analytic allowance from global |K|<=11.21, evaluated
    # numerically per site; these mesh values themselves are not enclosures.
    speed2 = dot(tangential,tangential)
    grad = np.sqrt(np.maximum(0.,pencil(gram(X),(dot(dx,dx),dot(dx,dy),dot(dy,dy)))[-2]))
    z2 = 11.21*speed2
    err = z2*(.5+grad/6.)/np.maximum(1.e-15,1.-z2/12.)/np.maximum(1.e-15,1.-grad)
    return D, np.sqrt(speed2),grad,err

def prices(D, F, J):
    q = pencil(D, gram(F))
    above = q[-2]/(np.maximum(1.e-15,1.-J)**2)-1.
    below = 1.-q[-1]/((1.+J)**2)
    return np.maximum(above,below)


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
    Gp,speed,gradient,allowance = jacobi(N,X,shift)
    ratio,lip=H0
    Gp=tuple(g*ratio for g in Gp)
    paid = prices(Gp,V,allowance)
    paid = (1.+paid)/np.maximum(1.e-10,1.-lip*speed/ratio)-1.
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
                grad=float(np.max(abs(disp[1:3]))),vmax=float(speed.max()),vgrad=float(gradient.max()),allowance=float(allowance.max()),paid=float(paid.max()),
                focus=float(cost.max()),focus_at=[float(N.v[k[0]]),float(N.phi[k[1]])])

def fit(cfg, N, X, F, H0, C, T, B, D, R, W, eps):
    # Nonlinear residual updates with a single frozen least-squares matrix.
    # Three blocks in the projection are Gram spectrum, physical shift
    # and the two signed focal products at the displaced position.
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
    K = sp.block_diag([reg,R], format='csr')
    Df=gram_jacobian(F,maps,M)
    J=[sp.hstack([p,t],format='csr') for p,t in zip(Df,T)]
    J=sp.vstack(J,format='csr')
    K += J.T@J
    WH,WF=cfg['weights']
    A=sp.vstack(maps[0],format='csr')
    Bf,start=focus_rows(F,maps,-2.)
    assert Bf.shape[0]==2*np.prod(shape)
    K += sp.block_diag([WH**2*(A.T@A)+WF**2*(Bf.T@Bf),sp.csr_matrix((z,z))],format='csr')
    solve=G['factor'](K+sp.eye(n+z,format='csr')*1.e-16)
    del K
    log('RESOLVENT',sites=int(np.prod(shape)),cols=[n,z],**elapsed())
    def fields(q):
        h=q[:n]
        V=np.stack([np.stack([(p@h).reshape(shape) for p in pcs]) for pcs in maps])
        shift=clock_apply(C,q[n:],shape)
        g,_,_,_=jacobi(N,X,shift)
        aa,bb,cc=gram(F+V)-np.asarray(g)*H0[0]
        d=np.stack([u*u*aa,np.sqrt(2.)*u*(v*aa+w*bb),v*v*aa+2*v*w*bb+w*w*cc])
        hi,lo=curvature(F+V)[-2:]
        return d,V[0],np.stack([hi,-lo])
    def clamp_h(V):
        r=cfg['cap']
        return V*np.minimum(1.,r/np.sqrt(dot(V,V)+1.e-28))
    def prox(q,goal):
        d,h,f=q
        return G['project'](d,goal),clamp_h(h),np.minimum(f,cfg['focus'])
    def update(a,b,k):
        return tuple(x+k*y for x,y in zip(a,b))
    def step(rhs):
        d,h,f=rhs
        b=J.T@d.ravel()
        b[:n]+=WH**2*(A.T@h.ravel())+WF**2*(Bf.T@f.ravel())
        return solve(b)
    def verify_jac():
        probe=np.random.default_rng(499).normal(size=n+z)*1.e-6
        d=fields(1.e-3*probe)
        e=fields(-1.e-3*probe)
        chk=[float(np.max(abs((x-y).ravel()/2.e-3-B0)))
             for x,y,B0 in zip(d,e,[J@probe,A@probe[:n],Bf@probe[:n]])]
        log('CLOCK_AND_FOCAL_TEST',errors=chk)
        assert chk[0]<1.e-8 and chk[1]<1.e-13
    verify_jac()
    x=np.zeros(n+z)
    val=fields(x)
    dual=tuple(np.zeros_like(z) for z in val)
    initial=float(normop(val[0]).max())
    for it,(relative,count) in enumerate(cfg['passes']):
        goal=initial*relative
        box=prox(val,goal)
        dual=tuple(cfg['carry']*z for z in dual)
        for cyc in range(count):
            delta=step(update(update(box,dual,-1.),val,-1.))
            relax=min(cfg['damping'],cfg['step']/max(float(np.max(abs(delta[:n-3]))),1.e-12))
            x+=relax*delta
            val=fields(x)
            plus=update(val,dual,1.)
            box=prox(plus,goal)
            dual=tuple(cfg['leak']*z for z in update(plus,box,-1.))
            if (cyc+1)%32==0 or cyc+1==count:
                d,h,f=val
                log('PROJECTION',it=it,i=cyc+1,goal=goal,
                    peak=float(normop(d).max()),motion=float(np.sqrt(dot(h,h)).max()),
                    focal=float(f.max()),step=float(abs(delta).max()),**elapsed())
            if np.max(abs(x))>.1 or not np.all(np.isfinite(x)):
                log('UNSTABLE_TRIAL',it=it,i=cyc+1,**elapsed())
                return
        yield it,x[:n].copy(),x[n:].copy()


def shared_scalar(base,cfg,N,X,pieces,out):
    # Derive one frozen conformal metric (1+a)g. The sampling used here
    # covers both exchanged halves and several times inside each piece.
    low=np.zeros(X.shape[2:])
    high=np.zeros_like(low)
    ref=gram(X)
    for j,C in pieces():
        for t in cfg['times']:
            z=pencil(ref,gram(G['curve'](C,t)))
            high=np.maximum(high,z[-2]-1.)
            low=np.minimum(low,z[-1]-1.)
        if j%14==0:
            log('SHARED_SWEEP',piece=j,**elapsed())
    high=np.maximum(high,high[:,::-1])
    low=np.minimum(low,low[:,::-1])
    mid=.5*(low+high)
    raw=np.maximum(high,-low)
    opt=.5*(high-low)/(1.+mid)
    ind=np.unravel_index(np.argmax(opt),opt.shape)
    log('SCALAR_WINDOW',raw=float(raw.max()),independent=float(opt.max()),
        at=[float(N.v[ind[0]]),float(N.phi[ind[1]])],**elapsed())

    def scalar_axis(points,samples,polar):
        m=len(points)-1
        H=np.zeros((m+3,m-1 if polar else m+1))
        for i in range(-1,m+2):
            if polar and i>=m-1:
                continue
            j=abs(i) if i<=m else m-1
            H[i+1,j]=1.
        return tuple(G['matrix_basis'](points,samples,k)@H for k in [0,1])

    U,du=scalar_axis(np.array(base['mesh']),N.v,True)
    V,dv=scalar_axis(np.linspace(0.,np.pi/2,cfg['scalar']+1),N.phi,False)
    left=np.linalg.pinv(U)
    right=np.linalg.pinv(V).T
    def fit(M):
        c=left@M@right
        return .5*(c+c[:,::-1])
    def trial(p):
        shift=U@p@V.T
        err=np.maximum(high-shift,shift-low)/(1.+shift)
        r=(du@p@V.T)/N.L
        t=(U@p@dv.T)/(N.radial*N.C)
        u,v,w=create(None,X)
        norm=np.hypot(u*r,v*r+w*t)
        return shift,float(err.max()),float(np.max(norm))
    p=fit(mid)
    target=float(opt.max())
    lower=(1.+high)/(1.+target)-1.
    upper=(1.+low)/(1.-target)-1.
    candidates=[]
    for it in range(121):
        shift,peak,lip=trial(p)
        if it in (0,12,60,120):
            log('SCALAR_TRIAL',it=it,peak=peak,lip=lip,
                max_abs=float(np.max(abs(shift))),**elapsed())
        candidates.append((peak+lip*cfg['slope_price'],p.copy()))
        p+=fit(np.clip(shift,lower,upper)-shift)
    p=min(candidates,key=lambda pair:pair[0])[1]
    shift,peak,lip=trial(p)
    loc=out/'static.npz'
    np.savez_compressed(loc,coeff=p)
    log('STATIC_SCALAR',peak=peak,lip=lip,max_abs=float(abs(shift).max()),
        sha=hashlib.sha256(loc.read_bytes()).hexdigest(),**elapsed())
    return 1.+shift,lip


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
    eval_metric = shared_scalar(base,cfg,N,X,pieces,out)
    info = []
    for m,refine in cfg['angles']:
        knots=np.asarray(base['mesh'])
        if refine:
            knots=np.sort(np.r_[knots,(knots[:-1]+knots[1:])/2])
        rv = np.flatnonzero(np.isin(np.arange(len(N.v))%len(cfg['offsets']),cfg['train']))
        az = np.arange(0,len(N.phi),cfg['angular_stride'])
        assert az[-1]+1==len(N.phi)
        Nt,Xt = submesh(M,rv,az)
        trial_metric = (eval_metric[0][rv][:,az],eval_metric[1])
        B = basis(Nt,knots,m)
        Be = basis(N,knots,m)
        C = clock_maps(Nt,knots,m)
        Ce = clock_maps(N,knots,m)
        T=G['tangent_jacobian'](Nt,Xt,C,create(None,Xt))
        T=[P.multiply(trial_metric[0].ravel()[:,None]).tocsr() for P in T]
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
