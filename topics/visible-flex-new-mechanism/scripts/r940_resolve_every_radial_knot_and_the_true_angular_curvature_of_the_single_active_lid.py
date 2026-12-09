"""Resolve every radial derivative break of the retained finite angular physical cap."""
import numpy as np
from scipy.optimize import brentq

import r940_couple_true_rolling_geometry_to_the_material_independent_harmonic_disk_on_the_latest_double_lid as model


def radial_partitions(ref, cfg):
    def y(r):
        return float((1-r+ref.h(np.asarray([r]))[0])/ref.den)

    def radius(c):
        return brentq(lambda r: y(r)-c, .02, 1., xtol=5e-15)

    boundaries=[.02,.021,.025,.6,.997,1.]
    boundaries.extend(r for r in ref.true.breakpoints if .02<r<1.)
    if cfg.get('release_curved_birth'):
        opt=cfg['release_curved_birth']
        boundaries.extend([*opt['base_switch'],*opt['controls'],opt['outer']])
    boundaries.extend(radius(q) for q in (.003,.997))
    for count in (16,cfg['radial_spans']):
        boundaries.extend(radius(q) for q in np.linspace(y(.997),y(.021),count+1)[1:-1])
    out=[]
    for value in sorted(boundaries):
        if not out or value-out[-1]>5e-13:
            out.append(value)
    return np.asarray(out)


def curvatures(F):
    r,t=F[...,1,:],F[...,2,:]
    N=np.cross(r,t)
    det=np.einsum('...k,...k->...',N,N)
    if np.any(det<1e-21):
        raise ArithmeticError('physical cap rank in radial knot survey')
    N/=np.sqrt(det)[...,None]
    second=np.einsum('...ki,...i->...k',F[...,3:,:],N)
    e,f,g=np.moveaxis(second,-1,0)
    E=np.sum(r*r,axis=-1)
    G=np.sum(t*t,axis=-1)
    H=(e*G-2*f*np.sum(r*t,axis=-1)+g*E)/(2*det)
    K=(e*g-f*f)/det
    disc=np.sqrt(np.maximum(0,H*H-K))
    return np.stack((H-disc,H+disc),axis=-1)


class FocalSurvey:
    """Interpolate only in the original finite physical angle. A radial grid remains finite."""
    def __init__(self,ref,cfg,base,radial_substeps,angles,offset=.0):
        cuts=radial_partitions(ref,cfg)
        # Explicit endpoints and clustered interior radii in every smooth data span.
        frac=(1-np.cos(np.pi*(np.arange(radial_substeps)+.5+offset)/radial_substeps))/2
        self.radii=np.unique(np.r_[cuts,(cuts[:-1,None]+np.diff(cuts)[:,None]*frac).ravel()])
        self.sections=np.clip(np.searchsorted(cuts,self.radii,side='right')-1,0,len(cuts)-2)
        self.count=2*max(6,cfg['angular_modes'])+3
        self.angles=angles
        self.cuts=cuts
        radii=np.repeat(self.radii,self.count)
        phase=np.tile(2*np.pi*np.arange(self.count)/self.count,len(self.radii))
        self.world=model.state(ref,cfg,base,radii,phase)
        self.check_ids=np.unique(np.linspace(0,len(self.radii)-1,47).astype(int))
        self.check_angle=(.371+self.check_ids*.217)%(2*np.pi)
        self.check=model.state(ref,cfg,base,self.radii[self.check_ids],self.check_angle)

    def inspect(self,p,c,verify=False):
        raw=self.world.evaluate(p,c).reshape(len(self.radii),self.count,6,3)
        coeff=np.fft.rfft(raw,axis=1)/self.count
        result=[]
        ip=0
        for start in range(0,len(self.radii),32):
            jets=np.fft.irfft(coeff[start:start+32],n=self.angles,axis=1)*self.angles
            vals=np.abs(curvatures(jets))
            am=np.argmax(vals,axis=1)
            row=np.arange(len(am))[:,None]
            branch=np.broadcast_to(np.arange(2),am.shape)
            best=vals[row,am,branch]
            for bi in range(len(am)):
                result.append((int(self.sections[ip]),ip,
                               int(am[bi,0]),float(best[bi,0]),int(am[bi,1]),float(best[bi,1])))
                ip+=1
        picked=[]
        # Keep a distinct lower and upper principal channel in each smooth radial span.
        for segment in range(len(self.cuts)-1):
            candidates=[a for a in result if a[0]==segment]
            for k in range(2):
                item=max(candidates,key=lambda a:a[3+2*k])
                picked.append([float(self.radii[item[1]]),float(2*np.pi*item[2+2*k]/self.angles),
                               float(item[3+2*k]),k])
        picked.sort(key=lambda a:-a[2])
        report=dict(curvature=picked[0][2],worst=picked[0],full_angular_grid=self.angles,
                    radii=len(self.radii),radial_pieces=len(self.cuts)-1)
        if verify:
            exp=np.exp(1j*self.check_angle[:,None]*np.arange(coeff.shape[1]))
            out=coeff[self.check_ids,0].real+2*np.einsum('nk,nkij->nij',exp[:,1:],coeff[self.check_ids,1:]).real
            direct=self.check.evaluate(p,c)
            report['relative_full_six_jet_interpolation_error']=float(np.max(abs(out-direct)/(1+abs(direct))))
            report['largest_extra_fourier_coefficient']=float(abs(coeff[:,-1]).max())
            if report['relative_full_six_jet_interpolation_error']>5.e-10:
                raise ArithmeticError('physical angular six-jet bandwidth is insufficient')
        return report,np.asarray(picked)[:,:2]
