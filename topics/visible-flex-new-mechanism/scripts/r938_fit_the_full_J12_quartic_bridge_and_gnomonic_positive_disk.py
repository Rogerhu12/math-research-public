"""A simultaneous bridge and whole spherical disk fit to the physical J12 outlet."""
import argparse
import hashlib
import json
import math
import os
import time
from pathlib import Path

import numpy as np
from numpy.polynomial import chebyshev as cheb
from numpy.polynomial import polynomial as poly
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, np.ndarray):
        return clean(x.tolist())
    if isinstance(x, np.generic):
        return clean(x.item())
    return (None if isinstance(x, float) and not math.isfinite(x) else x)


def dump(path, value):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(clean(value), allow_nan=False) + '\n')
    os.replace(temp, path)


def arc_integral(x):
    # Integrate the Chebyshev interpolant from 0 to each radial node.
    z = 2*x - 1
    v = cheb.chebvander(z, len(z)-1)
    prim = cheb.chebint(np.eye(len(z)), lbnd=-1, scl=.5, axis=0)
    return np.linalg.solve(v.T, (cheb.chebvander(z, len(z)) @ prim).T).T


def eval_periodic(y, u, order=0):
    # y contains a full 2pi period, with the sample axis first.
    n = len(y)
    coeff = np.fft.rfft(y, axis=0) / n
    k = np.arange(len(coeff))
    fac = (1j*k)**order
    fac[1:] *= 2
    if n % 2 == 0:
        fac[-1] *= .5
    out = np.exp(1j*np.outer(u, k)) @ (fac[:, None]*coeff.reshape(len(k), -1))
    return out.real.reshape((len(u),) + y.shape[1:])


def dot(a, b):
    return np.sum(a*b, axis=-1)


def unit(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


class Inlet:
    def __init__(self, path, expected):
        if digest(path) != expected:
            raise ValueError('wrong physical outlet')
        with np.load(path, allow_pickle=False) as f:
            self.t = float(f['t'])
            self.u = f['material_u'].copy()
            half = f['six'].copy()
        if half.shape != (6, 256, 3) or not np.allclose(self.u, np.arange(256)*np.pi/256,
                                                        atol=2e-15, rtol=0):
            raise ValueError('unexpected physical sampling')
        if abs(self.t-.326517005228893) > 1e-13:
            raise ValueError('unexpected inlet time')
        self.p = 1+self.t**4/64
        self.v = self.t**3/16
        self.acc = 3*self.t**2/16
        self.six = np.concatenate((half, half*np.array([-1., -1., 1.])), axis=1)
        x, tang, xu, tt, tu, uu = self.six
        normal = unit(np.cross(tang, xu))
        self.l = dot(normal, uu)/self.p**2
        self.m = dot(normal, tu)/self.p
        self.n = dot(normal, tt)
        self.gram = max(np.abs(dot(tang, tang)-1).max(), np.abs(dot(tang, xu)/self.p).max(),
                        np.abs(dot(xu, xu)/self.p**2-1).max())
        self.gauss = np.max(abs(self.l*self.n-self.m**2+self.acc/self.p))


def bernstein(deg, j):
    z = np.array([0., 1.])
    return math.comb(deg, j)*poly.polymul(poly.polypow(z, j), poly.polypow([1., -1.], deg-j))


class Meridian:
    def __init__(self, inlet, d):
        self.d = d
        target = 1 / np.sqrt(2.)
        b = np.array([inlet.v, inlet.v+d*inlet.acc/6, .2, -.12, 0.,
                      -target+d*target/6, -target])
        b[4] = 7*(target-inlet.p)/d - b.sum()
        vel = np.zeros(7)
        for j, a in enumerate(b):
            f = bernstein(6, j)
            vel[:len(f)] += a*f
        self.base = poly.polyint(vel, scl=d, k=inlet.p)
        # Endpoint values and the first two derivatives of every log modifier vanish.
        self.mods = [bernstein(9, j) for j in range(3, 7)]

    def fields(self, x, controls):
        p, px, pxx = [poly.polyval(x, poly.polyder(self.base, m=j)) for j in range(3)]
        h, hx, hxx = [sum(a*poly.polyval(x, poly.polyder(b, m=j))
                          for a,b in zip(controls, self.mods)) for j in range(3)]
        e = np.exp(h)
        return p*e, e*(px+p*hx)/self.d, e*(pxx+2*px*hx+p*(hxx+hx*hx))/self.d**2


class Bridge:
    def __init__(self, inlet, mer, settings, nr, na, angular_shift=0.):
        self.inlet, self.mer = inlet, mer
        self.x = (1-np.cos(np.linspace(0, np.pi, nr)))/2
        self.u = 2*np.pi*(np.arange(na)+angular_shift)/na
        self.integral = arc_integral(self.x)*mer.d
        p, v, acc = mer.fields(self.x, np.zeros(4))
        nref = -acc/np.sqrt(1-v*v)
        decay = (1-self.x[:,None])**3
        self.n0 = [nref[:,None]+decay*(eval_periodic(inlet.n, self.u)-nref[0])]
        self.n0.extend(decay*eval_periodic(inlet.n, self.u, j) for j in (1, 2))
        self.l0 = eval_periodic(inlet.l, self.u)
        self.m0 = [eval_periodic(inlet.m, self.u, j) for j in (0, 1)]
        self.ncol = []
        # Each correction is zero at the inlet; Fourier differentiation is exact for controls.
        self.k = 2*np.arange(settings['angular_modes']+1)
        radial = cheb.chebvander(2*self.x-1, settings['radial_modes']-1)*self.x[:,None]
        for shift in range(3):
            ang = (self.k**shift)*np.cos(self.u[:,None]*self.k+shift*np.pi/2)
            b = np.einsum('ij,kl->ikjl', radial, ang)
            self.ncol.append(b.reshape(nr, na, -1))
        self.count = self.ncol[0].shape[-1]

    def integrate(self, y):
        shape = y.shape
        return (self.integral @ y.reshape(shape[0], -1)).reshape(shape)

    def fields(self, coeff, controls, jets=False):
        p, v, acc = self.mer.fields(self.x, controls)
        n, nu, nuu = [f+b@coeff for f,b in zip(self.n0, self.ncol)]
        p0 = self.inlet.p
        m = (p0**2*self.m0[0]+self.integrate(p[:,None]*nu))/p[:,None]**2
        mu = (p0**2*self.m0[1]+self.integrate(p[:,None]*nuu))/p[:,None]**2
        l = (p0*self.l0+self.integrate(mu+v[:,None]*n))/p[:,None]
        out = dict(l=l, m=m, n=n, p=p, v=v, acc=acc)
        if jets:
            pp, vv = p[:,None,None], v[:,None,None]
            dn, du, duu = self.ncol
            dm = self.integrate(pp*du)/pp**2
            dmu = self.integrate(pp*duu)/pp**2
            dl = self.integrate(dmu+vv*dn)/pp
            out['jets'] = dl, dm, dn
        return out


def polynomial_trace(deg, x, j):
    return cheb.chebval(x, cheb.chebder(np.eye(1, deg+1, deg).ravel(), m=j))


class Disk:
    # Smooth even Cartesian potentials on the entire unit gnomonic disk, affine gauge removed.
    def __init__(self, settings, r, u):
        self.r, self.u = np.asarray(r), np.asarray(u)
        rr, uu = np.meshgrid(r, u, indexing='ij')
        x,y = rr*np.cos(uu),rr*np.sin(uu)
        w = np.sqrt(1+rr*rr)
        self.base = [np.ones_like(rr), np.zeros_like(rr), np.ones_like(rr)]
        ct, st = np.cos(uu),np.sin(uu)
        cols = [[], [], []]
        self.modes = []
        for total in range(1, settings['disk_order']+1):
            for i in range(total+1):
                a,b = 2*i, 2*(total-i)
                self.modes.append((a,b))
                scale = max(1., a*a*(a*a-1)/3, b*b*(b*b-1)/3, a*a*b*b)
                xx = polynomial_trace(a,x,2)*polynomial_trace(b,y,0)/scale
                xy = polynomial_trace(a,x,1)*polynomial_trace(b,y,1)/scale
                yy = polynomial_trace(a,x,0)*polynomial_trace(b,y,2)/scale
                cols[0].append(w*(st*st*xx-2*st*ct*xy+ct*ct*yy))
                cols[1].append(-w*w*(-ct*st*xx+(ct*ct-st*st)*xy+ct*st*yy))
                cols[2].append(w**3*(ct*ct*xx+2*ct*st*xy+st*st*yy))
        self.cols = [np.stack(c, axis=-1) for c in cols]
        self.count = len(self.modes)

    def fields(self, coeff):
        return tuple(v+b@coeff for v,b in zip(self.base, self.cols))


def hinge(x):
    return np.where(x.real > 0, x, 0)


def spectrum(l,m,n):
    h = (l+n)/2
    g = np.sqrt(((l-n)/2)**2+m*m+1.e-24)
    return h-g, h+g

class Problem:
    def __init__(self, inlet, cfg, spec, dshift=0.):
        self.cfg, self.inlet = cfg,inlet
        self.mer = Meridian(inlet,cfg['bridge_length'])
        self.b = Bridge(inlet,self.mer,cfg,*spec[:2],angular_shift=dshift)
        self.disk = Disk(cfg, np.linspace(0,1,spec[2]), self.b.u)
        self.nb, self.nd = self.b.count,self.disk.count
        self.total = self.nb+self.nd+4

    def split(self,z):
        return z[:self.nb],z[self.nb:self.nb+self.nd],z[-4:]

    def raw(self,z,jets=False):
        a,h,p = self.split(z)
        return self.b.fields(a,p,jets=jets), self.disk.fields(h)

    def assemble(self,b,d,der=None):
        l,m,n = b['l'],b['m'],b['n']
        L,M,N = d
        if der is not None:
            (dl,dm,dn),(dL,dM,dN) = der
        blocks = []
        def add(value, deriv, scale=1):
            if der is None:
                blocks.append((scale*value).ravel()/np.sqrt(value.size))
            else:
                blocks.append((scale*deriv).reshape(value.size,-1)/np.sqrt(value.size))
        mult = lambda a,z: a[...,None]*z
        for ii,(a,bm,c,da,db,dc,offset,gweight) in enumerate([
                (l,m,n,None if der is None else dl,None if der is None else dm,
                 None if der is None else dn,b['acc'][:,None]/b['p'][:,None],1.),
                (L,M,N,None if der is None else dL,None if der is None else dM,
                 None if der is None else dN,-1.,1.)]):
            g = a*c-bm*bm+offset
            dg = None if der is None else mult(c,da)+mult(a,dc)-2*mult(bm,db)
            add(g,dg,gweight)
            lo,hi = spectrum(a,bm,c)
            if der is not None:
                dh=(da+dc)/2
                dhyp=(mult((a-c)/4,da-dc)+mult(bm,db))/((hi-lo)/2)[...,None]
                dlo,dhi=dh-dhyp,dh+dhyp
            for e, sign, target, ed in [(hi,1,self.cfg['shape_target'],None if der is None else dhi),
                          (lo,-1,self.cfg['shape_target'] if ii==0 else -self.cfg['disk_positive_floor'],
                           None if der is None else dlo)]:
                violation=sign*e-target
                add(hinge(violation),None if der is None else mult(sign*(violation.real>0),ed),
                    self.cfg['curvature_weight'] if ii==0 or sign==1 else 2.)
        for val,dval in [(l[-1]-L[-1],None if der is None else dl[-1]-dL[-1]),
                         (m[-1]-M[-1],None if der is None else dm[-1]-dM[-1]),
                         (n[-1]-N[-1],None if der is None else dn[-1]-dN[-1])]:
            add(val,dval,self.cfg['seam_weight'])
        return np.concatenate(blocks,axis=0)

    def fun(self,z):
        b,d = self.raw(z)
        return self.assemble(b,d)

    def jac(self,z):
        b,d = self.raw(z,jets=True)
        both = self.nb+self.nd
        bjets = [np.pad(col,((0,0),(0,0),(0,self.nd))) for col in b['jets']]
        djets = [np.pad(col,((0,0),(0,0),(self.nb,0))) for col in self.disk.cols]
        ja=self.assemble(b,d,(bjets,djets))
        tail = []
        for j in range(4):
            zz=z.astype(complex)
            zz[both+j] += 1e-25j
            tail.append(self.fun(zz).imag/1e-25)
        return np.column_stack([ja,*tail])

    def diagnostics(self,z):
        b,d=self.raw(z)
        l,m,n=b['l'],b['m'],b['n']
        L,M,N=d
        bg=l*n-m*m+b['acc'][:,None]/b['p'][:,None]
        dg=L*N-M*M-1
        blo,bhi=spectrum(l,m,n)
        dlo,dhi=spectrum(L,M,N)
        kappa=np.maximum(abs(blo),abs(bhi))
        ij=np.unravel_index(np.argmax(kappa),kappa.shape)
        # Area paid by the actual signed shear and area spent by Gauss residual are recorded separately.
        u=self.b.u
        er=np.stack([np.cos(u),np.sin(u)],axis=-1)
        et=np.stack([-np.sin(u),np.cos(u)],axis=-1)
        def primitive(a):
            az=np.fft.fft(a,axis=1)
            k=np.fft.fftfreq(a.shape[1])*a.shape[1]
            az[:,0]=0
            az[:,1:] /= (1j*k[1:])[None,:,None]
            return np.fft.ifft(az,axis=1).real
        cross=lambda a,v:a[...,0]*v[...,1]-a[...,1]*v[...,0]
        Su=b['p'][:,None,None]*(l[:,:,None]*et+b['v'][:,None,None]*m[:,:,None]*er)
        V=primitive(m[:,:,None]*er)
        area=np.pi*cross(primitive(Su),Su).mean(axis=1)
        total=area+np.pi*b['v']**2
        E=1+b['p']*b['acc']-b['v']**2
        signed=2*np.pi*E*cross(V,Su).mean(axis=1)
        error=2*np.pi*b['p']*b['v']*bg.mean(axis=1)
        mat=self.b.integral
        rms=lambda a: np.sqrt(np.mean(a*a))
        return dict(bridge_gauss_max=np.max(abs(bg)),bridge_gauss_rms=rms(bg),
            disk_MA_relative_max=np.max(abs(dg)),disk_MA_relative_rms=rms(dg),
            seam_lmn_max=[np.max(abs(a[-1]-v[-1])) for a,v in zip((l,m,n),d)],
            seam_lmn_rms=[rms(a[-1]-v[-1]) for a,v in zip((l,m,n),d)],
            sampled_disk_min_principal=dlo.min(),sampled_disk_max_principal=dhi.max(),
            sampled_disk_rim_max_H=((L[-1]+N[-1])/2).max(), bridge_max_abs_principal=kappa[ij],
            worst_bridge_label=[self.inlet.t+self.mer.d*self.b.x[ij[0]],u[ij[1]]],
            profile_min_p=b['p'].min(),profile_v=[b['v'].min(),b['v'].max()],
            area_quantity_at_inlet_and_outlet=total[[0,-1]],cap_target_area=np.pi,
            signed_shear_work=(mat@signed)[-1],signed_gauss_defect_work=(mat@error)[-1],
            quadrature_area_identity_gap=total[-1]-total[0]-(mat@(signed+error))[-1],
            normalized_loss=np.linalg.norm(self.fun(z)))


def pose_step(frame,position,omega,width,speed,axis):
    mid=Rotation.from_rotvec(omega*(width/2)).as_matrix()
    whole=Rotation.from_rotvec(omega*width).as_matrix()
    position=position+width*speed*(frame@mid)[...,axis]
    return frame@whole,position


def development(prob,z,out):
    b,d=prob.raw(z)
    u=prob.b.u
    inlet=prob.inlet
    rings=np.stack([eval_periodic(row,u) for row in inlet.six])
    x,tg,xu=rings[:3]
    e=unit(xu)
    normal=unit(np.cross(tg,e))
    T=unit(np.cross(e,normal))
    F=np.stack([e,T,normal],axis=-1)
    X=x.copy()
    # Travel from the known boundary to the pole. The disk is registered
    # to each bridge rim frame even while the measured three II seams are open.
    tbridge=prob.b.x*prob.mer.d+inlet.t
    rd=np.arctan(prob.disk.r)[::-1]
    tdisk=tbridge[-1]+rd[0]-rd
    tail=list(zip([v[::-1] for v in d],['l','m','n']))
    fr=[F.copy()]; pos=[X.copy()]
    paths=[(tbridge,b['m'],b['n']),(tdisk,tail[1][0],tail[2][0])]
    for nodes,m,n in paths:
        for i,h in enumerate(np.diff(nodes)):
            om=np.column_stack(((n[i+1]+n[i])/2,-(m[i+1]+m[i])/2,np.zeros(len(u))))
            F,X=pose_step(F,X,om,h,1.,1)
            fr.append(F.copy());pos.append(X.copy())
    fr,pos=np.asarray(fr),np.asarray(pos)
    tt=np.r_[tbridge,tdisk[1:]]
    p=np.r_[b['p'],np.sin(rd[1:])]
    v=np.r_[b['v'],-np.cos(rd[1:])]
    l=np.concatenate([b['l'],tail[0][0][1:]])
    m=np.concatenate([b['m'],tail[1][0][1:]])
    # Independent path around each full parallel compared to all radial developments.
    h=2*np.pi/len(u)
    fc=fr[:-1,0].copy();xc=pos[:-1,0].copy()
    se3=[0.,0.]
    for j in range(len(u)):
        jp=(j+1)%len(u)
        om=np.column_stack((p[:-1]*(m[:-1,j]+m[:-1,jp])/2,
                          -p[:-1]*(l[:-1,j]+l[:-1,jp])/2,-v[:-1]))
        fc,xc=pose_step(fc,xc,om,h,p[:-1,None],0)
        se3[0]=max(se3[0],float(np.linalg.norm(xc-pos[:-1,jp],axis=-1).max()))
        se3[1]=max(se3[1],float(np.linalg.norm(fc-fr[:-1,jp],axis=(-2,-1)).max()))
    domain=np.arange(len(p)-1)
    xv=np.gradient(pos,tt,axis=0,edge_order=2)[domain]
    k=np.fft.fftfreq(len(u))*len(u)
    xu=np.fft.ifft(1j*k[None,:,None]*np.fft.fft(pos[domain],axis=1),axis=1).real/p[domain,None,None]
    a,bx,c=dot(xv,xv)-1,dot(xv,xu),dot(xu,xu)-1
    gram=np.abs((a+c)/2)+np.hypot((a-c)/2,bx)
    px=-np.cos(u)[:,None]*fr[-1,:,:,1]-np.sin(u)[:,None]*fr[-1,:,:,0]
    py=-np.sin(u)[:,None]*fr[-1,:,:,1]+np.cos(u)[:,None]*fr[-1,:,:,0]
    np.savez_compressed(out/'registered-development.npz',coord=tt,u=u,p=p,position=pos,frame=fr,
                        physical_gram_nonpolar=gram)
    return dict(radial_vs_circumference_all_max_position_frame=se3,
        angular_loop_end_position_frame=[np.linalg.norm(xc-pos[:-1,0],axis=-1).max(),
                                         np.linalg.norm(fc-fr[:-1,0],axis=(-2,-1)).max()],
        pole_position_scatter=np.linalg.norm(pos[-1]-pos[-1].mean(axis=0),axis=1).max(),
        pole_frame_cartesian_scatter=[np.linalg.norm(v-v.mean(axis=0),axis=-1).max()
                                     for v in (px,py,fr[-1,:,:,2])],
        finite_physical_nonpolar_gram_max=gram.max(),finite_physical_bridge_gram_max=gram[:len(tbridge)].max(),
        twice_max_origin_radius_of_sampled_upper_cloud=2*np.linalg.norm(pos,axis=-1).max(),
        note='Integration and angular differentiation are independent finite physical diagnostics; radius is not a uniform diameter or reach certificate.')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',required=True,type=Path)
    parser.add_argument('--inlet',required=True,type=Path)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    opt=parser.parse_args()
    cfg=json.loads(opt.config.read_bytes())
    out=opt.output
    out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    sig=hashlib.sha256(json.dumps({k:cfg[k] for k in (
        'bridge_length','angular_modes','radial_modes','disk_order','curvature_weight',
        'disk_positive_floor','shape_target','seam_weight','physical_npz_sha256')},
        sort_keys=True).encode()).hexdigest()
    summary=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(opt.config),
                 parent_npz_sha256=digest(opt.inlet),signature=sig,mode='direct physical lambda one',
                 old_quartic_or_frame_solves=0,checkpoints=[])
    def record():
        summary['science_ns']=time.perf_counter_ns()-start
        dump(out/'summary.json',summary)
    try:
        inlet=Inlet(opt.inlet,cfg['physical_npz_sha256'])
        fit=Problem(inlet,cfg,cfg['fit_grid'])
        z=np.zeros(fit.total)
        if opt.resume:
            if not opt.resume_sha256 or digest(opt.resume)!=opt.resume_sha256:
                raise ValueError('resume identity missing or wrong')
            with np.load(opt.resume,allow_pickle=False) as f:
                if str(f['signature'])!=sig or str(f['source_sha256'])!=summary['source_sha256']:
                    raise ValueError('resume model or source differs')
                z=f['coefficients'].copy()
                if z.shape!=(fit.total,) or not np.isfinite(z).all():
                    raise ValueError('bad resumed coefficients')
        summary.update(inlet_gram=inlet.gram,inlet_gauss=inlet.gauss,inlet_t=inlet.t,
                      controls=[fit.nb,fit.nd,4],fit_grid=cfg['fit_grid'],held_grid=cfg['held_grid'])
        def state(tag,values):
            name=out/(tag+'.npz')
            b,d=fit.raw(values)
            np.savez_compressed(name,signature=sig,source_sha256=summary['source_sha256'],coefficients=values,
                        bridge_fraction=fit.b.x,angle=fit.b.u,gnomonic_radius=fit.disk.r,
                        disk_l=d[0],disk_m=d[1],disk_n=d[2],**{k:b[k] for k in ('p','v','acc','l','m','n')})
            return dict(file=name.name,bytes=name.stat().st_size,sha256=digest(name))
        summary['initial']=fit.diagnostics(z)
        summary['initial_state']=state('initial-global-cap',z)
        record()
        print('GLOBAL_CAP_INITIAL',json.dumps(clean(summary['initial'])),flush=True)
        # Compare the complete analytic/numerical profile Jacobian away from any accidental
        # hinge coincidence. The test does not replace the held-out physical equations.
        rng=np.random.default_rng(73041)
        test=z+1e-4*rng.normal(size=len(z));direction=rng.normal(size=len(z));direction/=np.linalg.norm(direction)
        analytic=fit.jac(test)@direction
        step=1e-6
        numeric=(fit.fun(test+step*direction)-fit.fun(test-step*direction))/(2*step)
        discrepancy=np.linalg.norm(analytic-numeric)/max(1,np.linalg.norm(numeric))
        summary['relative_Jv_check']=discrepancy
        if not discrepancy<1e-5:
            raise ArithmeticError('full residual Jacobian failed centered test')
        nstep=0
        def progress(x):
            nonlocal nstep
            nstep+=1
            if nstep==1 or nstep%cfg['checkpoint_period']==0:
                row=dict(iteration=nstep,residual_norm=np.linalg.norm(fit.fun(x)),state=state('last-accepted',x))
                summary['checkpoints'].append({k:v for k,v in row.items() if k!='state'})
                summary['last_accepted']=row
                record()
                print('GLOBAL_CAP_ITERATE',nstep,row['residual_norm'],flush=True)
        bound=np.r_[np.full(fit.nb,cfg['bridge_coeff_bound']),np.full(fit.nd,cfg['disk_coeff_bound']),
                    np.full(4,cfg['profile_coeff_bound'])]
        sol=least_squares(fit.fun,z,jac=fit.jac,method='trf',bounds=(-bound,bound),x_scale='jac',
                          max_nfev=cfg['max_evaluations'],ftol=2e-10,xtol=2e-10,gtol=2e-10,
                          callback=progress,verbose=0)
        z=sol.x
        summary.update(solver_status=int(sol.status),solver_message=sol.message,nfev=int(sol.nfev),
            njev=int(sol.njev),cost=sol.cost,optimality=sol.optimality,
            profile_controls=z[-4:],fit=fit.diagnostics(z),final_state=state('fitted-global-cap',z))
        record()
        held=Problem(inlet,cfg,cfg['held_grid'],dshift=.5)
        summary['held']=held.diagnostics(z)
        summary['physical']=development(held,z,out)
        b,d=held.raw(z)
        fname=out/'held-shape-fields.npz'
        np.savez_compressed(fname,signature=sig,source_sha256=summary['source_sha256'],coefficients=z,
            grid_t=inlet.t+held.b.x*held.mer.d,u=held.b.u,disk_gnomonic_r=held.disk.r,
            disk_l=d[0],disk_m=d[1],disk_n=d[2],**b)
        summary['retained_files']=[dict(name=f.name,bytes=f.stat().st_size,sha256=digest(f))
                      for f in (fname,out/'registered-development.npz')]
        summary['status']='completed finite simultaneous bridge and complete positive-disk reading'
        summary['scope']='All Gauss/MA, seam, convexity and spatial readings are finite. The disk position is developed from the connection, independently of the auxiliary convex potential. Final thickness, exact closure, a common-g family and a distinct image require further proof.'
        record()
        print('GLOBAL_CAP_RETURN',json.dumps(clean(summary),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as ex:
        summary['status']='failed with preserved checkpoints'
        summary['error']=repr(ex)
        record()
        raise


if __name__=='__main__':
    main()
