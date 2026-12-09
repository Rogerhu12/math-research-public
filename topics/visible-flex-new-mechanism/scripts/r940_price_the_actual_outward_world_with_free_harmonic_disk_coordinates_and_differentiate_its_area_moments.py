"""Compute the registered disk's intrinsic Dirichlet energy, harmonic area moments and world derivatives."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import zeta

import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
from r940_eliminate_the_full_orbit_metric_on_the_actual_registered_high_excess_world import FastProfile


def polar_mesh(ref, n, m):
    """Bilinear elements on the actual periodic annulus; quadrature preserves the exact circular boundary."""
    radii = np.unique(np.r_[np.linspace(.02, 1., n + 1), ref.true.breakpoints,
                            np.interp(np.linspace(0., 1., n + 1), ref.q[::-1], ref.r[::-1])])
    radii = radii[(radii >= .02) & (radii <= 1.)]
    radii = radii[np.r_[True, np.diff(radii) > 1.e-12]]
    radii[-1] = 1.
    width = 2 * np.pi / m
    i, j = np.indices((len(radii)-1, m))
    i, j = i.ravel(), j.ravel()
    dr = radii[i+1] - radii[i]
    vertices = np.stack((i*m+j, i*m+(j+1)%m, (i+1)*m+j, (i+1)*m+(j+1)%m), axis=1)
    pts = .5 + np.array([-1., 1.]) / np.sqrt(12.)
    arrays = []
    for x in pts:
        for y in pts:
            B = np.tile([(1-x)*(1-y), (1-x)*y, x*(1-y), x*y], (len(i), 1))
            Br = np.array([y-1., -y, 1.-y, y]) / dr[:,None]
            Bt = np.tile([x-1., 1.-x, -x, x], (len(i),1)) / width
            arrays.append((radii[i] + x*dr, width*(j+y), dr*width/4,
                           vertices, B, np.stack((Br,Bt),axis=2)))
    return tuple(np.concatenate(a) for a in zip(*arrays)), len(radii)*m


def inner_disk(m):
    """Exact energy for the harmonic extension of a continuous piecewise-linear angular trace."""
    mode = np.arange(m)
    z = mode[1:] / m
    symbol = np.r_[0., 2*np.pi*np.sin(np.pi*z)**4/np.pi**4 * (zeta(3,z)+zeta(3,1-z))]
    row = np.fft.ifft(symbol).real
    idx = np.arange(m)
    K = row[(idx[:,None]-idx[None,:]) % m]
    # Smooth interior moments use a separate actual harmonic extension of this trace.
    x, w = np.polynomial.legendre.leggauss(16)
    x, w = (x+1.)/2., w/2.
    angles = np.pi*np.arange(2*m)/m
    modes = np.arange(-5*m,5*m+1)
    C = np.zeros((len(x),2*m,m))
    for row_index, rad in enumerate(x):
        sums = np.zeros(2*m,complex)
        np.add.at(sums, modes % (2*m), np.sinc(modes/m)**2 * rad**np.abs(modes))
        kernel = 2*np.fft.ifft(sums).real
        C[row_index] = kernel[(np.arange(2*m)[:,None]-2*idx[None,:])%(2*m)]
    coords = (.02*x[:,None]*np.exp(1j*angles)).ravel()
    weights = np.repeat(.02**2*x*w*np.pi/m,2*m)
    return K, C.reshape(-1,m), coords, weights


def scatter(vertices, values, count):
    result = np.zeros(count,dtype=values.dtype)
    np.add.at(result,vertices.ravel(),values.ravel())
    return result


def solve_complex(factor,b):
    return factor.solve(b.real) + 1j*factor.solve(b.imag)


def actual(ref,cfg,src,r,t):
    jets = []
    for low in range(0,len(r),2500):
        sl = slice(low,low+2500)
        world = free.World(ref,r[sl],t[sl],cfg)
        F = world.evaluate(src['pose'],src['coefficients'])
        base = core.make_columns(ref,r[sl],t[sl],16,6)
        F += core.delta(F,base,src['base_coefficients'])
        jets.append(F[:,1:3])
    return np.concatenate(jets)


def moments(u,weight,total):
    """Differentiate the squared moments, keeping separate the map and area contributions."""
    area_load = np.zeros(len(u))
    u_load = np.zeros(len(u),complex)
    terms = {}
    radius2 = abs(u)**2
    for j in (0,1,3):
        for n in range(1,7):
            P = u**n * radius2**j
            Z = np.sum(weight*P)/total
            terms[f'{j},{n}'] = Z
            common = n*u**(n-1) * radius2**j
            both = 2*j*u**n*radius2**max(0,j-1)
            Dx = common + u.real*both
            Dy = 1j*common + u.imag*both
            area_load += 2/total * ((P-Z)*Z.conjugate()).real
            u_load += 2/total * weight * ((Dx*Z.conjugate()).real+1j*(Dy*Z.conjugate()).real)
    return terms, area_load, u_load



def harmonic_pole_radius(correction,weights,count,m):
    """Locate a zero on the two reflection axes of the actual disk solution."""
    edges=np.r_[.02,.02+np.cumsum(4*weights[:count-m:m]/(2*np.pi/m))]
    trace=correction.reshape(-1,m)
    center=trace[0].mean()
    candidates=[]
    for j,sign in [(0,1.),(m//2,-1.)]:
        vals=(sign*edges+trace[:,j]).real
        for k in np.flatnonzero(vals[:-1]*vals[1:]<=0):
            a=vals[k]/(vals[k]-vals[k+1])
            candidates.append((edges[k]+a*(edges[k+1]-edges[k]),j))
        if center.real*vals[0]<0:
            # The exact harmonic extension of piecewise-linear angular data has Fourier
            # coefficients sinc(k/m)^2 times the nodal DFT. At u near 1 use the trace.
            ft=np.fft.fft(trace[0])/m
            modes=np.arange(-24*m,24*m+1)
            coeff=ft[modes%m]*np.sinc(modes/m)**2*np.exp(2j*np.pi*j*modes/m)
            lo,hi=0.,1.
            for _ in range(54):
                x=(lo+hi)/2
                val=sign*.02*x+np.sum(coeff*x**np.abs(modes)).real
                if val*center.real>0:lo=x
                else:hi=x
            candidates.append((.01*(lo+hi),j))
    if abs(center)<1.e-12:candidates.append((0.,0))
    if not candidates:return None
    rr,j=min(candidates)
    return dict(r=float(rr),theta=float(2*np.pi*j/m),roots=len(candidates),
                reflection_error=float(max(abs(trace[:,0].imag).max(),abs(trace[:,m//2].imag).max())))



def point_data(correction,weights,count,m,point):
    """Interpolation weights and radial derivative of the real harmonic coordinate on its zero axis."""
    edges=np.r_[.02,.02+np.cumsum(4*weights[:count-m:m]/(2*np.pi/m))]
    r,theta=point['r'],point['theta']
    sign=1. if abs(theta)<1.e-12 else -1.
    j=0 if sign>0 else m//2
    load=np.zeros(count)
    if r>=.02:
        k=int(np.clip(np.searchsorted(edges,r)-1,0,len(edges)-2))
        width=edges[k+1]-edges[k];t=(r-edges[k])/width
        load[k*m+j]=1-t;load[(k+1)*m+j]=t
        slope=sign+(correction[(k+1)*m+j].real-correction[k*m+j].real)/width
    else:
        x=r/.02;modes=np.arange(-24*m,24*m+1);orders=abs(modes)
        base=np.sinc(modes/m)**2*np.exp(1j*theta*modes)
        spec=np.zeros(m,complex);np.add.at(spec,modes%m,base*x**orders)
        load[:m]=np.fft.fft(spec).real/m
        nonzero=orders>0;ft=np.fft.fft(correction[:m]/m)
        slope=sign+np.sum((ft[modes[nonzero]%m]*base[nonzero]*orders[nonzero]*
                           x**(orders[nonzero]-1)/.02).real)
    if abs(slope)<1.e-8:raise ArithmeticError('unresolved harmonic fixed point')
    return load,slope


def functional(mesh,N,m,inner,F,need_gradient,pole_weight=0.,particle_gradient=False,return_solution=False,solved_callback=None):
    r,t,w,vid,B,DB = mesh
    fk,C,ui0,wi = inner
    face = F @ F.transpose(0,2,1)
    area = np.sqrt(np.linalg.det(face))
    if area.min() <= 0: raise ArithmeticError('world rank')
    inv = np.linalg.inv(face)
    A = area[:,None,None]*inv
    G = w[:,None,None] * ((DB @ A) @ DB.transpose(0,2,1))
    ia=np.broadcast_to(vid[:,:,None],G.shape).ravel()
    ja=np.broadcast_to(vid[:,None,:],G.shape).ravel()
    ci,cj=np.indices((m,m))
    K=coo_matrix((np.r_[G.ravel(),fk.ravel()],(np.r_[ia,ci.ravel()],np.r_[ja,cj.ravel()])),shape=(N,N)).tocsc()
    factor = splu(K[:-m,:-m])
    e = np.exp(1j*t)
    U0 = r*e
    base_grad = np.stack((e,1j*U0),axis=1)
    b = scatter(vid, w[:,None]*np.einsum('nka,nab,nb->nk',DB,A,base_grad),N)
    edge = 2*np.pi*np.arange(m)/m
    load = (2*np.pi/m)*np.sinc(1/m)**2 * np.exp(1j*edge)
    b[:m] += .02*load
    v = np.r_[solve_complex(factor,-b[:-m]),np.zeros(m)]
    U = U0 + np.sum(B*v[vid],axis=1)
    grad = base_grad + np.einsum('nka,nk->na',DB,v[vid])
    if solved_callback is not None:
        return solved_callback(area,inv,factor,v,U,grad)
    E = .5*np.sum(w*np.einsum('na,nab,nb->n',grad.conj(),A,grad).real)
    E += np.pi*.02**2 + np.vdot(v[:m],.02*load).real + .5*np.vdot(v[:m],fk@v[:m]).real
    rhs = np.zeros(N,complex); rhs[-m:] = -1j*load
    keep=np.arange(1,N)
    nf=splu(K[keep][:,keep])
    vstar=solve_complex(nf,rhs[keep])
    lower = .5*np.vdot(rhs[keep],vstar).real
    all_u = np.r_[U,ui0+C@v[:m]]
    aw = np.r_[w*area,wi]
    Z,da,du=moments(all_u,aw,aw.sum())
    mom = sum(abs(a)**2 for a in Z.values())
    pole_value = v[:m].mean()
    value = E/np.pi-1 + mom + pole_weight*abs(pole_value)**2
    jac = (grad[:,0].conjugate()*grad[:,1]).imag / area
    report = dict(upper=float(E/np.pi-1),dual=float(lower/np.pi-1),moments=float(mom),
                  merit=float(value),max_moment=float(max(abs(a) for a in Z.values())),
                  worst_moment=max(Z,key=lambda k:abs(Z[k])),signed_jac_min=float(jac.min()),
                  area=float(aw.sum()),pole_offset=float(abs(pole_value)),harmonic_pole=harmonic_pole_radius(v,w,N,m))
    if not need_gradient:return (report,v) if return_solution else report
    src = scatter(vid,du[:len(r),None]*B,N)
    src[:m] += C.T@du[len(r):] + (2*pole_weight/m)*pole_value
    adj = np.r_[solve_complex(factor,src[:-m]),np.zeros(m)]
    pgrad = np.einsum('nka,nk->na',DB,adj[vid])
    prod = grad[:,:,None]*grad[:,None,:].conj()/(2*np.pi)
    mix = grad[:,:,None]*pgrad[:,None,:].conj()
    stress0 = (prod-(mix+mix.transpose(0,2,1))/2).real
    tr = np.einsum('nij,nji->n',inv,stress0)
    S = (area*w)[:,None,None]*((.5*(tr+da[:len(r)]))[:,None,None]*inv-inv@stress0@inv)
    answer=(report,2*S@F)
    if not particle_gradient:return answer
    point=report['harmonic_pole']
    if point is None or point['roots']!=1:raise ArithmeticError('ambiguous harmonic fixed point')
    pt,radial_grad=point_data(v,w,N,m,point)
    dual=np.r_[factor.solve(pt[:-m]),np.zeros(m)]
    dual_grad=np.einsum('nka,nk->na',DB,dual[vid])
    T=grad.real[:,:,None]*dual_grad[:,None,:]
    T=(T+T.transpose(0,2,1))/(2*radial_grad)
    contraction=np.einsum('nij,nji->n',inv,T)
    Sr=(area*w)[:,None,None]*(.5*contraction[:,None,None]*inv-inv@T@inv)
    return (*answer,2*Sr@F)


def parameter_grad(ref,cfg,r,t,Fload):
    gradient = None
    for low in range(0,len(r),3000):
        sl=slice(low,low+3000)
        cols=core.make_columns(ref,r[sl],t[sl],cfg['radial_spans'],cfg['angular_modes'])
        part=np.array([np.sum(c[:,1:3]*Fload[sl][indices,:,axis]) for indices,axis,c in cols])
        gradient=part if gradient is None else gradient+part
    return gradient


def native_direction(ref,cfg,r,t,dc):
    out=np.zeros((len(r),2,3))
    for low in range(0,len(r),3000):
        sl=slice(low,low+3000)
        cols=core.make_columns(ref,r[sl],t[sl],cfg['radial_spans'],cfg['angular_modes'])
        for coef,(indices,axis,vals) in zip(dc,cols):
            out[sl][indices,:,axis]+=coef*vals[:,1:3]
    return out


def main():
    cfgp,refp,worldp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfgp.read_text()); out.mkdir(exist_ok=True)
    if hashlib.sha256(worldp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('actual parent')
    ref=FastProfile(refp,cfg['reference_parameters'])
    raw=np.load(worldp)
    results=[];direction=None
    for n,m in cfg['harmonic_meshes']:
        mesh,N=polar_mesh(ref,n,m);r,t=mesh[:2]
        F=actual(ref,cfg,raw,r,t)
        inn=inner_disk(m)
        report,load=functional(mesh,N,m,inn,F,True)
        gradient=parameter_grad(ref,cfg,r,t,load)
        if direction is None:
            direction=-gradient/max(abs(gradient))
        response=float(gradient@direction)
        change=native_direction(ref,cfg,r,t,direction)
        tests=[]
        for sigma in (-2.e-5,2.e-5,.0005,.0015,.003):
            pert=functional(mesh,N,m,inn,F+sigma*change,False)
            tests.append((sigma,pert))
        fd=(tests[1][1]['merit']-tests[0][1]['merit'])/4.e-5
        item=dict(n=n,m=m,quadrature_points=len(r),state=report,derivative=response,
                  central_difference=fd,actual_world_trials=tests)
        results.append(item)
        print('HARMONIC_DISK_INTRINSIC_WORLD',json.dumps(item),flush=True)
        np.savez_compressed(out/'harmonic-disk-physical-gradient-and-actual-finite-direction.npz',
                            world=cfg['world_sha'],gradient=gradient,direction=direction,results=json.dumps(results))
if __name__=='__main__':
    main()
