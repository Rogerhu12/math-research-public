"""Price a harmonic value on the true flat polar disk by primal and goal fluxes.

The enclosure theorem concerns exact energies. This first implementation compares
independent quadrature rules to measure the remaining certificate budget.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
import r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric as model


POLAR_RADIUS = .02


def edges(ref, count):
    values = np.unique(np.r_[np.linspace(POLAR_RADIUS, 1, count+1), ref.true.breakpoints,
                      np.interp(np.linspace(0, 1, count+1), ref.q[::-1], ref.r[::-1])])
    values = values[(values >= POLAR_RADIUS) & (values <= 1)]
    values = values[np.r_[True, np.diff(values)>1e-12]]
    values[-1] = 1.
    return values


def rule(ring, m, order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    nodes, weights = (1+nodes)/2, weights/2
    i, j = np.indices((len(ring)-1, m))
    i, j = i.ravel(), j.ravel()
    dr, dt = np.diff(ring)[i], 2*np.pi/m
    ids = np.column_stack((i*m+j, i*m+(j+1)%m, (i+1)*m+j, (i+1)*m+(j+1)%m))
    for x, wx in zip(nodes, weights):
        for y, wy in zip(nodes, weights):
            radial = np.array([y-1, -y, 1-y, y])/dr[:,None]
            angular = np.broadcast_to(np.array([x-1,1-x,-x,x])/dt,radial.shape)
            yield ring[i]+x*dr, (j+y)*dt, wx*wy*dr*dt, ids, np.stack((radial,angular),axis=2)


class Physical:
    def __init__(self, ref, cfg, raw):
        self.ref = ref
        self.cfg = cfg
        self.raw = raw
        self.cache = {}
        self.reference_error = 0.

    def direct(self, r, theta):
        pieces = []
        for start in range(0,len(r),1300):
            sel = slice(start,start+1300)
            world = model.branch.state(self.ref,self.cfg,self.raw['base_coefficients'],r[sel],theta[sel])
            pieces.append(world.evaluate(self.raw['pose'],self.raw['coefficients'])[:,1:3])
        return np.concatenate(pieces)

    def tensors(self, r, theta):
        radii, which = np.unique(r, return_inverse=True)
        angles = 2*np.pi*np.arange(21)/21
        missing = np.array([x for x in radii if float(x) not in self.cache])
        if len(missing):
            waves = self.direct(np.repeat(missing,21),np.tile(angles,len(missing))).reshape(-1,21,2,3)
            coeff = np.fft.fft(waves,axis=1)/21
            for x, data in zip(missing,coeff):
                self.cache[float(x)] = data
        coeff = np.stack([self.cache[float(x)] for x in radii])
        freqs = np.rint(np.fft.fftfreq(21)*21)
        df = np.empty((len(r),2,3))
        for start in range(0,len(r),2500):
            sel = slice(start,start+2500)
            phase = np.exp(1j*theta[sel,None]*freqs)
            df[sel] = np.einsum('qi,qiab->qab',phase,coeff[which[sel]]).real
        sample = np.array([1,len(r)//3,len(r)-2])
        check = self.direct(r[sample],theta[sample])
        error = float(abs(check-df[sample]).max())
        self.reference_error = max(error,self.reference_error)
        if error > 1e-9:
            raise ValueError('physical Fourier jet reconstruction')
        gram = df@df.transpose(0,2,1)
        area = np.sqrt(np.linalg.det(gram))
        if np.min(area) <= 0:
            raise ValueError('physical immersion')
        return area[:,None,None]*np.linalg.inv(gram), gram/area[:,None,None]


def hat_load(p,m):
    """Fourier series of the Poisson kernel tested against the nodal hats."""
    if abs(p) >= .8*POLAR_RADIUS:
        raise ValueError('Fourier tail bound assumes |p|/a < .8')
    j = np.arange(-12*m,12*m+1)
    mode = np.zeros(m,complex)
    np.add.at(mode,j%m,np.sinc(j/m)**2*(abs(p)/POLAR_RADIUS)**abs(j)*np.exp(1j*j*np.angle(p)))
    return np.fft.fft(mode).real/m


def radial_flux(p,theta):
    z = p/POLAR_RADIUS
    return -(1-abs(z)**2)/(2*np.pi*abs(np.exp(1j*theta)-z)**2)


def element_sum(ids, values, N):
    return np.bincount(ids.ravel(),weights=values.ravel(),minlength=N)


def rot(a):
    return np.stack((a[...,1],-a[...,0]),axis=-1)


def contraction(a,matrix,b):
    return np.einsum('ni,nij,nj->n',a,matrix,b)


def flat_energy(vals,base,flat,m):
    trace = vals[:m]
    edge = np.exp(2j*np.pi*np.arange(m)/m)*2*np.pi/m*np.sinc(1/m)**2
    return np.pi*POLAR_RADIUS**2*abs(base)**2+2*POLAR_RADIUS*np.dot((base*edge).real,trace)+trace@flat@trace


def flat_defect(u,base,psi,flat,m):
    mid = 2*np.pi*(np.arange(m)+.5)/m
    mean_u = (base*POLAR_RADIUS*np.exp(1j*mid)).real*np.sinc(1/m)+(u[:m]+np.roll(u[:m],-1))/2
    return flat_energy(u,base,flat,m)+flat_energy(psi,0,flat,m)-2*np.dot(mean_u,np.roll(psi[:m],-1)-psi[:m])


def solve_stream_and_goals(world,ring,m,points,flat):
    N = len(ring)*m
    K = None
    flux_rhs = np.zeros((N,len(points)))
    for r,t,w,ids,db in rule(ring,m,2):
        A,B = world.tensors(r,t)
        mat = w[:,None,None]*(db@A@db.transpose(0,2,1))
        ix = np.broadcast_to(ids[:,:,None],mat.shape).ravel()
        jx = np.broadcast_to(ids[:,None,:],mat.shape).ravel()
        el = coo_matrix((mat.ravel(),(ix,jx)),shape=(N,N)).tocsc()
        K = el if K is None else K+el
        for j,p in enumerate(points):
            y = radial_flux(p,t)[:,None]*B[:,:,0]
            rhs = np.einsum('nka,na->nk',db,rot(y))
            flux_rhs[:,j] += element_sum(ids,w[:,None]*rhs,N)
    ir,ic=np.indices((m,m))
    K += coo_matrix((flat.ravel(),(ir.ravel(),ic.ravel())),shape=(N,N)).tocsc()
    dirichlet = splu(K[:-m,:-m].tocsc())
    neumann = splu(K[1:,1:].tocsc())
    trace = np.stack([hat_load(p,m) for p in points],axis=1)
    rhs = np.zeros((N,len(points)))
    rhs[:m] = trace
    goal = np.zeros_like(rhs)
    goal[:-m] = dirichlet.solve(rhs[:-m])
    gstream = np.zeros_like(rhs)
    gstream[1:] = neumann.solve(flux_rhs[1:])
    load = -1j*2*np.pi/m*np.sinc(1/m)**2*np.exp(2j*np.pi*np.arange(m)/m)
    rprim = np.zeros((N,2))
    rprim[-m:] = np.stack((load.real,load.imag),axis=1)
    pstream = np.zeros_like(rprim)
    pstream[1:] = neumann.solve(rprim[1:])
    return pstream, goal, gstream, trace


def evaluate(world,ring,m,points,flat,v,sol,order):
    ps,z,zs,trace = sol
    bases = (1,-1j)
    vr = np.stack((v.real,v.imag),axis=1)
    ep = np.array([flat_defect(vr[:,i],bases[i],ps[:,i],flat,m) for i in range(2)])
    ed = np.array([flat_defect(z[:,j],0,zs[:,j],flat,m) for j in range(len(points))])
    residual_cross = np.empty((len(points),2))
    for j in range(len(points)):
        for i in range(2):
            both = flat_defect(vr[:,i]+z[:,j],bases[i],ps[:,i]+zs[:,j],flat,m)
            residual_cross[j,i] = .5*(both-ep[i]-ed[j])
    coord = np.stack((points.real,points.imag),axis=1)+trace.T@vr[:m]
    coeff = 2*np.pi/m*np.sinc(1/m)**2*np.exp(2j*np.pi*np.arange(m)/m)*POLAR_RADIUS
    mixed = np.stack([z[:m].T@(flat@vr[:m,i]+(bases[i]*coeff).real) for i in range(2)],axis=1)
    for r,t,w,ids,db in rule(ring,m,order):
        A,B = world.tensors(r,t)
        e = np.exp(1j*t)
        d0 = np.stack((e,1j*r*e),axis=1)
        field = d0+np.einsum('nka,nk->na',db,v[ids])
        grads = (field.real,field.imag)
        primal_errors = []
        for i,g in enumerate(grads):
            gpsi = np.einsum('nka,nk->na',db,ps[ids,i])
            err = (A@g[:,:,None])[:,:,0]-rot(gpsi)
            primal_errors.append(err)
            ep[i] += np.dot(w,contraction(err,B,err))
        for j,p in enumerate(points):
            gz = np.einsum('nka,nk->na',db,z[ids,j])
            gps = np.einsum('nka,nk->na',db,zs[ids,j])
            err = (A@gz[:,:,None])[:,:,0]-rot(gps)
            err[:,0] -= radial_flux(p,t)
            ed[j] += np.dot(w,contraction(err,B,err))
            for i,g in enumerate(grads):
                residual_cross[j,i] += np.dot(w,contraction(primal_errors[i],B,err))
                mixed[j,i] += np.dot(w,contraction(g,A,gz))
    if min(ep.min(),ed.min()) < -1e-11:
        raise ValueError('negative computed squared flux defect')
    radius = np.sqrt(np.maximum(0,ed[:,None])*np.maximum(0,ep[None,:]))
    return dict(quadrature=order,primal_squared=ep.tolist(),dual_squared=ed.tolist(),
                trial_pole_coordinates=coord.tolist(),corrected=(coord-mixed).tolist(),
                component_radii=radius.tolist(),hypercircle_center=(coord-mixed+.5*residual_cross).tolist(),
                hypercircle_radii=(.5*radius).tolist(),max_Fourier_check=world.reference_error)


def main():
    req,rp,fp,out=map(Path,sys.argv[1:])
    cfg=json.loads(req.read_text());out.mkdir(exist_ok=True)
    raw=np.load(fp)
    if not bool(raw['independent']) or not len(raw['harmonic_correction']):
        raise ValueError('missing saved harmonic field')
    coeff=hashlib.sha256(b''.join(raw[k].tobytes() for k in ('pose','coefficients','base_coefficients'))).hexdigest()
    if coeff!=str(raw['physical_coefficients_sha256']):
        raise ValueError('inconsistent returned world')
    cfg['release_curved_birth']=None
    if 'actual_birth_definition' in raw.files:
        cfg['release_curved_birth']=json.loads(str(raw['actual_birth_definition']))
    ref=model.disk.FastProfile(rp,cfg['reference_parameters'])
    n,m=int(raw['grid_n']),int(raw['grid_m']);ring=edges(ref,n);v=raw['harmonic_correction']
    if len(ring)*m!=len(v):
        raise ValueError('reconstructed mesh dimensions')
    flat=model.disk.inner_disk(m)[0]
    points=np.array([complex(x,y) for x,y in cfg['polar_goals']])
    world=Physical(ref,cfg,raw)
    sol=solve_stream_and_goals(world,ring,m,points,flat)
    results=[]
    for order in cfg['goal_orders']:
        report=evaluate(world,ring,m,points,flat,v,sol,order)
        results.append(report)
        print('TRUE_POLAR_GOAL_FLUX_ESTIMATORS',json.dumps(report),flush=True)
    rec=dict(run_parent=cfg['physical_run'],archive=cfg['physical_archive_sha256'],physical_member_sha256=hashlib.sha256(fp.read_bytes()).hexdigest(),
             coefficients_sha256=coeff,grid=[n,m],points=cfg['polar_goals'],results=results)
    (out/'true-polar-harmonic-goal-flux-prices.json').write_text(json.dumps(rec,indent=2)+'\n')


if __name__=='__main__':
    main()
