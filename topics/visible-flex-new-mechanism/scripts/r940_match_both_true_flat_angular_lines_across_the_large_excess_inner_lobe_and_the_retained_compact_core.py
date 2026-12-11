"""Shoot both genuine flat low modes across a new high-excess Hu reference."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.special import roots_legendre

HSTEP = 2.0 ** -12
BASE = HSTEP ** 16
WIDTH = 2 * HSTEP / (1 - 0.5) + 2 * HSTEP ** 13 / (1 - 0.5 ** 13)
A, R, REACH = 0.04, 1.06, 0.29
SL, T, LAMBDA = 0.5381191973159, 1.15, 0.036456131922913275
AC = math.sqrt(18 / 5)
VL = 0.25 / (LAMBDA * math.exp(2 * AC * T))
VMIN = AC - math.sqrt(AC ** 2 - 1.4 + T ** 2)
VMAX = AC - math.sqrt(AC ** 2 - 1.4)
VR = VMIN + (VMAX - VMIN) / 4
LEFT, RIGHT = A * math.exp(WIDTH), R * math.exp(-WIDTH)


def smooth(t):
    return t ** 3 * (10 + t * (-15 + 6 * t))


def primitive(t):
    return t ** 4 * (2.5 + t * (-3 + t))


def normal(w):
    return w / math.hypot(1., w)


def tail(mode, sign, count):
    lam = mode * (mode - 1)
    k = lam
    for n in reversed(range(count)):
        h = HSTEP * 2. ** -n
        t, tn = math.expm1(sign * h), math.expm1(sign * h / 2)
        z = 2 ** -16 * math.exp(-(2 * n + 1) / 10) * tn * k
        a = h ** 5
        j = 1 - (mode - 1) * t + a * (1 + mode * t)
        d = (1 - (mode - 1) * t) ** 2 - lam * a * t ** 2 - t * j * z / a
        k = (((1 + mode * t) ** 2 - lam * t ** 2 / a) * z + lam * t * j) / (t * d)
    return np.array([1., mode + math.expm1(sign * HSTEP) * k])


def core(x, r, v, mode):
    w = LAMBDA * math.exp(-2 * AC * x) * v
    q = normal(w)
    c = LAMBDA * math.exp(-2 * AC * x) * (x*x-1.4) * r / (v * (1+w*w)**1.5)
    p = r/v*(AC-math.sqrt(mode)*x+(1/x if mode == 9 else 0))
    f = math.exp(AC*x-math.sqrt(mode)*x*x/2)*(x if mode==9 else 1)
    return q, c, f*np.array([1.,p])


def geometry():
    base = normal(BASE)
    m, p, d = 3.4, 0.94, 0.001
    q, c, _ = core(-T, SL, VL, 4)
    peak = p - m*d*(.5-2*primitive(.5))
    early = base + m*d/2
    late = q+d*(m-c)/2
    sizes = np.array([d,(peak-early)/m,d,(peak-late)/m,d])
    starts = SL - sizes.sum() + np.r_[0.,np.cumsum(sizes)[:-1]]
    def left(i,t):
        if i == 0:
            return base + m*d*primitive(t), m*smooth(t)
        if i == 1:
            return early + m*sizes[i]*t, m
        if i == 2:
            return peak + m*d*(t-2*primitive(t)), m*(1-2*smooth(t))
        if i == 3:
            return peak - m*sizes[i]*t, -m
        return late + d*(-m*t+(c+m)*primitive(t)), -m+(c+m)*smooth(t)
    qr, cr, _ = core(T,1.,VR,4)
    dr = .017
    def right(i,t):
        # t increases from the weak outside to the retained core.
        val = base + (qr-base)*t*t*(3-2*t) + dr*cr*t*t*(1-t)
        dq = -(6*(qr-base)*t*(1-t)+dr*cr*t*(2-3*t))/dr
        return val,dq
    return [(starts,sizes,left),(np.array([1+dr]),np.array([-dr]),right)]


def nonlinear_positions(m, f, p, r, w):
    return np.stack((w*(p-m*f)/(m-1), f),axis=-1)


def strong(side, mode, geometries, tolerance, collect=False):
    start, size, shape = geometries[side]
    x, r, v = (-T,SL,VL) if side==0 else (T,1.,VR)
    _,_,state = core(x,r,v,mode)
    samples = []
    for i in reversed(range(len(size))):
        # Clustering at t=0 resolves the transition out of the tiny positive slope.
        # All shape calls use local t, so no difference of global radii loses this scale.
        tiny = BASE ** (.25 if side==0 else .5) if i==0 else 1.
        span = math.log1p(1/tiny)
        def evaluate(s, z, raw=False):
            t=tiny*math.expm1(s)
            dt=tiny*math.exp(s)
            q, dq=shape(i,t)
            rr=start[i]+size[i]*t
            dr=size[i]*dt
            if raw:
                w=q/math.sqrt(1-q*q)
                f,p=z
                wp=dq/(1-q*q)**1.5
                return [
                    rr,q,dq,*nonlinear_positions(mode,f,p,rr,w),p/rr,-w*p/rr,
                    wp/w*(mode*f-p)/rr,-wp*mode*f/rr]
            dy=dr/rr
            dl=dr*dq/(q*(1-q*q))
            return np.array([dy*z[1],dy*z[1]+dl*(mode*z[0]-z[1])])
        sol=solve_ivp(evaluate,(span,0.),state,method='DOP853',rtol=tolerance,
                      atol=tolerance*1e-3,dense_output=collect,max_step=span/32)
        if not sol.success:
            raise ArithmeticError(sol.message)
        if collect:
            for s in np.linspace(0,span,161):
                samples.append(evaluate(s,sol.sol(s),True))
        state=sol.y[:,-1]
    return state, samples


def flow(values, length, source, mode, smooth_width=0., with_grad=False):
    vals=np.r_[0.,values,0.]
    nc=len(values)
    v=np.array(source,dtype=float)
    V=np.zeros((2,nc))
    eye=np.eye(nc)
    zero=np.zeros(nc)
    lam=mode*(mode-1)
    # The balanced second coordinate is p-mf. A level jump rescales it exactly.
    v[1]-=mode*v[0]
    hel=length/len(vals)
    for i,level in enumerate(vals):
        t=math.expm1(hel-(smooth_width if i<len(vals)-1 else 0))
        M=np.array([[1+mode*t,t],[-lam*t,1-(mode-1)*t]])
        v=M@v
        V=M@V
        if i<len(vals)-1:
            dl=vals[i+1]-level
            dlc=(eye[i] if i<nc else zero)-(eye[i-1] if i>0 else zero)
            if smooth_width:
                M,D=smooth_transfer(mode,dl,smooth_width)
                old=v
                v=M@v
                V=M@V+np.outer(D@old,dlc)
            else:
                e=math.exp(-dl)
                v[1]*=e
                V[1]=e*V[1]-v[1]*dlc
        norm=np.linalg.norm(v)
        if not np.isfinite(norm) or norm == 0:
            raise ArithmeticError('singular projective transport')
        v/=norm
        V=(V-v[:,None]*(v@V)[None,:])/norm
    v[1]+=mode*v[0]
    V[1]+=mode*V[0]
    norm=np.linalg.norm(v)
    v/=norm
    V=(V-v[:,None]*(v@V)[None,:])/norm
    return (v,V) if with_grad else v


_GLX,_GLW=roots_legendre(20)
_GLX=(_GLX+1)/2
_GLW=_GLW/2
def smooth_transfer(m,dl,h):
    # First Dyson integral in g/w_left coordinates, with the exact ramp tracking.
    # For the accepted controls a separate full DOP853 matrix is always used.
    lam=m*(m-1)
    s=smooth(_GLX)
    e=np.exp(s*dl)
    U=np.array([[m,np.sum(_GLW/e)],[-lam*np.sum(_GLW*e),1-m]])
    dU=np.array([[0,-np.sum(_GLW*s/e)],[-lam*np.sum(_GLW*s*e),0]])
    Q=np.eye(2)+h*U
    D=h*dU
    d=math.exp(-dl)
    D[1]=d*(D[1]-Q[1])
    Q[1]*=d
    return Q,D


def true_flow(values,length,source,m,transition,steps):
    # Integrate the genuine smooth ramp after balancing at its midpoint slope.
    vals=np.r_[0.,values,0.]
    f, p=source
    v=np.array([f,p-m*f])
    cell=length/len(vals)
    for i,b in enumerate(vals):
        has=i+1<len(vals)
        t=math.expm1(cell-(transition if has else 0))
        v=np.array([[1+m*t,t],[-m*(m-1)*t,1-(m-1)*t]])@v
        if has:
            dl=vals[i+1]-b
            # Exact Dyson integral with the elementary 2x2 ODE. Evolve v directly, at controlled absolute error.
            mid=dl/2
            v[1]*=math.exp(-mid)
            scale=np.linalg.norm(v);v/=scale
            def rate(x,z):
                a=math.exp(dl*smooth(x)-mid)
                return transition*np.array([m*z[0]+z[1]/a,-m*(m-1)*a*z[0]+(1-m)*z[1]])
            sol=solve_ivp(rate,(0,1),v,method='DOP853',rtol=2e-13,atol=3e-15,max_step=1/steps)
            if not sol.success:raise ArithmeticError(sol.message)
            v=sol.y[:,-1]
            v[1]*=math.exp(-mid)
        v/=np.linalg.norm(v)
    v[1]+=m*v[0]
    return v/np.linalg.norm(v)


def curve_metrics(g):
    out={}
    for degree in (48,96):
        t,w=roots_legendre(degree);t=(1+t)/2;w=w/2
        H=.01929981718889084;E=.0012340580829283235;K=0.;Kp=0.
        for starts,sizes,shape in g:
            for i,size in enumerate(sizes):
                rows=np.array([shape(i,x) for x in t])
                q=rows[:,0];dq=rows[:,1];ss=np.sqrt(1-q*q)
                E+=abs(size)*np.sum(w*q*q/(ss*(1+ss)))
                H+=abs(size)*np.sum(w*q/ss)
                K=max(K,max(abs(dq)));Kp=max(Kp,max(q/(starts[i]+size*t)))
        out[str(degree)]=dict(E=float(E),H=float(H),K=K,Kp=Kp,Dcap=.58+math.hypot(2.122,.42))
    return out


def choose(side,g,out):
    modes=[4,9]; targets=[]; details={}
    for m in modes:
        st, samples=strong(side,m,g,3e-13,True)
        st2,_=strong(side,m,g,2e-12)
        data=np.asarray(samples)
        np.savez_compressed(out/('new-inner-lobe-world-port-%d-j%d.npz'%(side,math.isqrt(m))),
            samples=data,columns=np.asarray(['r','nu','nu_r','horizontal','height','height_r',
                                              'horizontal_r','height_rr','horizontal_rr']),target=st)
        b=st/np.linalg.norm(st)
        targets.append(b)
        details[str(m)]=dict(target_vector=b.tolist(),
            independent_projective_difference=abs(np.linalg.det(np.stack((b,st2/np.linalg.norm(st2))))),
            strong_sample_amplitude=float(np.max(abs(data[:,3:5]))),
            strong_sample_first_derivative=float(np.max(abs(data[:,5:7]))),
            strong_sample_second_derivative=float(np.max(abs(data[:,7:9]))))
    sg=-1 if side==0 else 1
    source=[tail(m,sg,5) for m in modes]
    cut=LEFT if side==0 else RIGHT
    length=math.log(g[side][0][0]/cut)
    def residual(c,d=0.,jac=False):
        rows=[]
        for m,v,b in zip(modes,source,targets):
            dest,grad=flow(c,length,v,m,d,True)
            perp=np.array([-b[1],b[0]])
            rows.append(perp@(grad if jac else dest))
        return np.array(rows)
    random=np.random.default_rng(18972+side)
    # Wider changes stay physically tiny because the common baseline is 2^-192.
    best=None; count=0
    seed_controls=np.array([[3.5508453946789658,2.5161022285400656,0.9250377387330619,1.3431538290970115,0.5290626488726088,2.932648382048812],[-3.820916826494269,6.408359128018017,-1.3006887855374205,5.53519786388502,5.692006552055935,4.762950417834584]])
    for ntry in range(100):
        c=seed_controls[side] if ntry==0 else random.uniform(-11,11,6)
        sol=least_squares(lambda z:residual(z),c,jac=lambda z:residual(z,jac=True),
            method='trf',bounds=(-28,28),ftol=1e-13,xtol=1e-13,gtol=1e-13,max_nfev=250)
        count+=1
        e=np.linalg.norm(sol.fun)
        sv=np.linalg.svd(residual(sol.x,jac=True),compute_uv=False)
        objective=e + 1e-13/(max(1e-14,sv[-1]))
        if best is None or objective<best[0]:
            best=objective,sol.x,sv
        if e<5e-10 and sv[-1]>.001:break
    co=best[1].copy()
    import itertools
    pairs=list(itertools.combinations(range(len(co)),2))
    J=residual(co,jac=True)
    cols=list(max(pairs,key=lambda c:abs(np.linalg.det(J[:,list(c)]))))
    width=math.copysign(2**-42,length)
    def full(x):
        ans=co.copy();ans[cols]=x;return ans
    sol=least_squares(lambda x:residual(full(x),width),co[cols],
        jac=lambda x:residual(full(x),width,True)[:,cols],xtol=2e-15,gtol=2e-15,ftol=2e-15,max_nfev=100)
    co[cols]=sol.x
    J=residual(co,width,True)[:,cols]
    def actual(c,steps):
        return np.array([np.dot([-b[1],b[0]],true_flow(c,length,v,m,width,steps))
                         for m,v,b in zip(modes,source,targets)])
    for k in range(5):
        err=actual(co,4)
        if np.max(abs(err))<1e-13:break
        if np.linalg.cond(J)>1e10:break
        dz=np.linalg.solve(J,-err)
        if np.linalg.norm(dz)>1:break
        co[cols]+=dz
    err=actual(co,12)
    # This is a local nonlinear solve in the physical profile, not trace gluing.
    Jfd=np.stack([(actual(co+np.eye(len(co))[j]*2e-7,4)-actual(co-np.eye(len(co))[j]*2e-7,4))/4e-7
                  for j in cols],axis=1)
    result=dict(side=side,source=[v.tolist() for v in source],profiles=co.tolist(),cut=cut,
        loglength=length,transition_width=width,normalized_true_residual=err.tolist(),
        controlled_columns=cols,jacobian_fd=Jfd.tolist(),jacobian_analytic=J.tolist(),
        singular_values=np.linalg.svd(Jfd,compute_uv=False).tolist(),starts=count,core=details)
    (out/('physical-mode-pair-%d.json'%side)).write_text(json.dumps(result,indent=2))
    print('ACTUAL LINE PAIR',json.dumps(result),flush=True)
    return result


def main():
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    g=geometry();price=curve_metrics(g)
    print('LITERAL NEW INNER LOBE',json.dumps(price),flush=True)
    (out/'radial-geometry.json').write_text(json.dumps(price))
    cases=[choose(side,g,out) for side in range(2)]
    err=max(abs(r) for c in cases for r in c['normalized_true_residual'])
    if err>2e-8 or min(c['singular_values'][-1] for c in cases)<1e-8:
        raise ArithmeticError('Explicit matching still needs a new weak profile')
    print('BOTH PHYSICAL PORT MATCHES',err,flush=True)


if __name__=='__main__':
    main()
