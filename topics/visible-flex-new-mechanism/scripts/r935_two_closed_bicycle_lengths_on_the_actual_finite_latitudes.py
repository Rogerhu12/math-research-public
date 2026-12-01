"""Closed two-length bicycle predictors from the actual periodic spatial latitudes."""
import numpy as np
from numpy.polynomial import chebyshev as cheb
from numpy.polynomial import polynomial as poly
from r935_free_proper_pose_and_translation_of_each_actual_unit_tangent_latitude import Carrier
from r935_independent_bearings_and_a_globally_regular_zero_mean_latitude import PhaseBody
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value


def unit(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def flow(u, a, h):
    dot = np.sum(u*a, axis=-1, keepdims=True)
    return unit((1-h*h)*u + (2*h)*(1+h*dot)*a)


def cycle(mid, tangent, rate, backwards, repeats):
    """Exact constant-target half steps. A fixed number of full circuits prices the real predictor."""
    sign = 1 if backwards else -1
    order = range(len(mid)-1, -1, -1) if backwards else range(len(mid))
    u = sign*tangent[0].copy()
    h = np.tanh(np.pi/(2*len(mid)*rate))
    nodes = np.empty_like(mid)
    halves = np.empty_like(mid)
    for _ in range(repeats):
        start = u.copy()
        for j in order:
            if not backwards:
                nodes[j] = u
            u = flow(u, sign*mid[j], h)
            halves[j] = u
            u = flow(u, sign*mid[j], h)
            if backwards:
                nodes[j] = u
        error = float(np.linalg.norm(u-start))
    return nodes, halves, error


def reflected(u, tangent):
    return unit(2*np.sum(u*tangent, axis=-1, keepdims=True)*u-tangent)


def angular_values(body, model, stages, degree, radial, ph, z, q, count):
    K = 1+2*sum(order*model['m'] for order, _ in stages)
    n0 = 2*K+1
    angles = 2*np.pi*np.arange(n0)/n0
    s = np.sqrt(1-z*z)
    n = np.column_stack((s*np.cos(angles),s*np.sin(angles),np.full(n0,z)))
    X = body(Carrier(n,np.ones(n0),model),model,stages,degree,radial,ph).six(q)[:,0]
    weights = np.fft.fft(X,axis=0)/n0
    k = np.rint(np.fft.fftfreq(n0)*n0).astype(int)
    radius = model['aspect']*s*np.sqrt(model['b']+(1-model['b'])*z*z)
    Tco = (1j*k[:,None])*weights/radius
    p = 2*np.pi*np.arange(count)/count
    E = np.exp(1j*p[:,None]*k)
    raw = (E@Tco).real
    mid = ((E*np.exp(1j*np.pi*k/count))@Tco).real
    nz = k != 0
    bound = np.sum(np.sqrt(k[nz]**2*np.sum(abs(Tco[nz])**2,axis=1)+(.03/(2*K))**2))
    return (E@weights).real,unit(raw),unit(mid),float(bound),radius,float(np.max(abs(np.linalg.norm(raw,axis=1)-1)))


def ring_shift(X,T,M,bound,radius,W,direction,cfg):
    l0 = cfg['first_angle']/bound
    l1 = l0*(1+direction*W)
    forward, fm, e0 = cycle(M,T,l0,False,cfg['circuits'])
    twice = reflected(forward,T)
    second_mid = reflected(fm,M)
    back0, _, er = cycle(second_mid,twice,l0,True,cfg['circuits'])
    back, _, e1 = cycle(second_mid,twice,l1,True,cfg['circuits'])
    # Baseline subtraction removes the numerical forward/inverse mismatch.
    Z = 2*radius*(l1*back-l0*back0)
    # A second real column removes the best ringwise rigid motion and constant slip.
    centered = X-X.mean(axis=0)
    I = np.eye(3)
    rigid = np.stack([np.broadcast_to(row,X.shape) for row in I]+
                     [np.cross(row,centered) for row in I]+[T],axis=-1)
    coeff = np.linalg.lstsq(rigid.reshape(-1,7),Z.ravel(),rcond=1e-11)[0]
    U = Z-rigid@coeff
    return Z,U,[e0,er,e1,float(2*radius*l0*np.max(np.linalg.norm(forward+back0,axis=1))),
                float(np.sqrt(np.mean(np.sum(Z*Z,axis=1)))),float(np.sqrt(np.mean(np.sum(U*U,axis=1)))),l0,l1]


def build(model,stages,degree,radial,ph,p,cfg):
    fields=[];audit=[];K=cfg['fit_modes'];nz=cfg['fit_rings'];count=cfg['angular_steps']
    if count<=2*K or count%2==0:
        raise ValueError('require an odd complete angular grid resolving the fitted modes')
    zs=np.cos(np.pi*(np.arange(nz)+.5)/nz)
    W=(1-zs*zs)**3;Tmat=cheb.chebvander(zs,cfg['fit_degree']);mat=W[:,None]*Tmat
    for load,low,high in cfg['families']:
        q=value(p,load)
        mids=(low+high)/2;half=(high-low)/2
        sample=[angular_values(PhaseBody,model,stages,degree,radial,ph,mids+half*z,q,count) for z in zs]
        for direction in cfg['length_changes']:
            tabs=[[],[]];stats=[]
            for wt,(X,T,M,b,r,e) in zip(W,sample):
                Z,U,report=ring_shift(X,T,M,b,r,wt,direction,cfg)
                stats.append([e,b,*report])
                for rows,Y in zip(tabs,[Z,U]):
                    c=np.fft.rfft(Y,axis=0)[:K+1]/count
                    rows.append(np.stack([c.real,-c.imag],axis=1)*np.where(np.arange(K+1)==0,1.,2.)[:,None,None])
            for label,rows in zip(('two transforms','rigid and slip removed'),tabs):
                original=np.array(rows);shape=original.shape[1:]
                fit=np.linalg.lstsq(mat,original.reshape(nz,-1),rcond=1e-12)[0]
                err=np.max(abs(mat@fit-original.reshape(nz,-1)))
                # Preserve usable physical scales even when the predicted normal change is small.
                norm=max(cfg['minimum_scale'],float(np.max(abs(fit))))
                power=np.column_stack([cheb.cheb2poly(fit[:,i]).tolist()+[0.]*(len(fit)-len(cheb.cheb2poly(fit[:,i]))) for i in range(fit.shape[1])])
                fields.append(dict(low=low,high=high,load=load,direction=direction,kind=label,
                                   coeff=(power/norm).reshape((len(fit),)+shape).tolist(),scale=norm))
                audit.append(dict(load=load,low=low,high=high,kind=label,direction=direction,
                                  max_abs_coefficient_fit_error=float(err),scale=norm,ring_diagnostics=stats))
    return fields,audit
