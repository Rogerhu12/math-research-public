"""Retain the full F3.75 space and append the 48 odd shifts in the original 256-mode material FFT."""
from copy import copy
from types import SimpleNamespace
import shutil

import numpy as np
from scipy.linalg import qr,svd

from free_shell_4f20805d import FreeShell,Field
from q151_ritz import components
from single_F5_material_direction_4f20805d import require,probe_sets
from amplitude_radial_equilibrium_4f20805d import digest


def interpolation():
    alpha=np.arange(48)*np.pi/48
    beta=(np.arange(48)+.5)*np.pi/48
    angle=beta[None,:]-alpha[:,None]
    weights=1+np.cos(48*angle)
    for h in range(1,24):
        weights+=2*np.cos(2*h*angle)
    weights/=48
    freq=np.fft.fftfreq(256,1/256).astype(int)
    mask=np.exp(-1j*freq[:,None]*beta)-np.exp(-1j*freq[:,None]*alpha)@weights
    low=(freq%2==0)&(abs(freq)<=46)
    require(np.max(abs(mask[low]))<=1e-12 and np.max(abs(weights.sum(axis=0)-1))<=1e-12,
            'Invalid periodic cardinal interpolation on the retained 48 phase indices')
    # These low even harmonics vanish identically by the discrete Fourier sum.
    # Other frequencies, including the material markers and real Nyquist term, are retained.
    mask[low]=0.
    return alpha,beta,weights,mask


def cartesian_from_spectrum(spec,u):
    n=spec.shape[2]
    step=2*np.pi/len(u)
    uniform=len(u)>1 and np.max(abs(u-(u[0]+np.arange(len(u))*step)))<1e-13 and n%len(u)==0
    freq=np.fft.fftfreq(n,1/n)
    if uniform:
        result=np.fft.ifft(spec*np.exp(1j*freq*u[0])[None,None,:,None],axis=2).real*n
        result=result[:,:,::n//len(u)]
    else:
        result=np.einsum('drkc,ku->druc',spec,np.exp(1j*freq[:,None]*u),optimize=True).real
    return components(result,u,True)


def evaluate(spec,natural,u,masks,rest):
    # Old phase zero is the analytic natural chart. Away from the original
    # material angular nodes its FFT interpolant differs, so restore that term.
    full=spec.shape[2]
    points=u*full/(2*np.pi)
    aligned=np.max(abs(points-np.rint(points)))<2e-12
    correction=None if aligned else cartesian_from_spectrum(spec,u)-natural
    for j in range(masks.shape[1]):
        result=cartesian_from_spectrum(spec*masks[:,j][None,None,:,None],u)
        if correction is not None:
            result+=rest[j]*correction
        yield result


class NestedOrbitShell(FreeShell):
    def whitener(self,gauge=None):
        require(gauge is not None and self.whitening is not None,'Verified bordered natural reference required')
        self.last_whitened_min=self.whitening_min
        return self.whitening

    def sample(self,chart,q,u,side):
        cache=getattr(self,'coarse_sample_cache',None)
        key=(chart,side,digest(q),digest(u)) if cache is not None else None
        if cache is not None and key in cache['safe']:
            path=cache['path']/('-'.join(map(str,key))+'.npz')
            if path.exists():
                with np.load(path,allow_pickle=False) as z:
                    basis=copy(self.basis)
                    basis.H=[z['H'+str(i)] for i in range(3)]
                    basis.B=[z['B'+str(i)] for i in range(3)]
                    basis.extra=list(z['extra'])
                    view=Field()
                    view.grid=SimpleNamespace(y0=z['y0'])
                    view.basis,view.size=basis,self.size
                    return view
        else:
            path=None
        view=self.parent.sample(chart,q,u,side)
        scale=self.scale*150/self._geom.height
        angles=np.arange(256)*2*np.pi/256
        samples=np.asarray(self._geom.jets(chart,q,angles,side=side))*scale
        spec=np.fft.fft(components(samples,angles),axis=2)/256
        view.basis.extra.extend(evaluate(spec,view.grid.y0,np.asarray(u),self.phase_masks,self.rest_weight))
        view.size=self.size
        if path is not None:
            arrays={'H'+str(i):v for i,v in enumerate(view.basis.H)}
            arrays.update({'B'+str(i):v for i,v in enumerate(view.basis.B)})
            arrays.update(y0=view.grid.y0,extra=np.stack(view.basis.extra))
            amount=sum(v.nbytes for v in arrays.values())+65536
            if cache['bytes']+amount<cache['budget'] and shutil.disk_usage(cache['path']).free>amount+2*1024**3:
                tmp=path.with_suffix('.tmp')
                with tmp.open('wb') as f:
                    np.savez(f,**arrays)
                tmp.replace(path)
                cache['bytes']+=path.stat().st_size
        return view


def build(old):
    require(old.K==41 and old.M==5 and old.grid.nt*old.grid.ss==256 and
        np.array_equal(old.angles,np.arange(3.75,180.,3.75)),'Different original phase family or FFT')
    alpha,beta,weights,mask=interpolation()
    g=old.grid
    n=48
    R=None
    for first in range(0,len(g.q),8):
        sl=slice(first,first+8)
        spec=np.fft.fft(g.samples[:,sl],axis=2)/256
        raw=np.stack(list(evaluate(spec,g.y0[:,sl],g.u,mask,weights[0])))
        weighted=raw*np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
        rows=weighted.reshape(n,-1).T
        R=qr(rows if R is None else np.vstack((R,rows)),mode='economic',check_finite=True)[1]
    _,values,Vt=svd(R,full_matrices=False,check_finite=True)
    # No eigenvalue clipping, column truncation or manufactured normalization.
    origin_scale=max(1.,float(values[0]))
    rank=int(np.count_nonzero(values>1e-11*origin_scale))
    receipt=dict(checked_new_half_phases=n,raw_displacement_difference_singular_range=[float(values[-1]),float(values[0])],
        retained_phase_grid_deg=3.75,candidate_phase_grid_deg=1.875,source_fft=256,
        representation_rank=rank,representation_floor=1e-11*origin_scale,
        numerical_rank_pass=rank==n,all_previous_coordinates_retained=True,frequency_mask_sha256_complex=complex_hash(mask))
    if rank!=n:
        return None,receipt
    transform=Vt.T/values[None,:]
    inverse=values[:,None]*Vt
    new=copy(old)
    new.__class__=NestedOrbitShell
    new.parent=old
    new.phase_masks=mask@transform
    new.rest_weight=weights[0]@transform
    new.new_inverse=inverse
    new.interpolation_weights=weights
    new.half_degrees=np.rad2deg(beta)
    additional=np.empty((n,)+g.y0.shape)
    for first in range(0,len(g.q),8):
        sl=slice(first,first+8)
        spec=np.fft.fft(g.samples[:,sl],axis=2)/256
        additional[:,:,sl]=np.stack(list(evaluate(spec,g.y0[:,sl],g.u,new.phase_masks,new.rest_weight)))
    new.basis=copy(old.basis)
    new.basis.extra=[*old.basis.extra,*additional]
    new.enrichment=[*old.enrichment,*[f'new_F1p875_{j}' for j in range(48)]]
    new.size=old.size+n
    new.s=copy(old.s)
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=new._reference=None
    new.gauge=new.pose_rows(new.registration_weights,g.yr[0])
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.nt)))
    control=[]
    for trig in (np.cos,np.sin):
        field=np.zeros_like(g.y0[0])
        field[new.rings]=er*(2*trig(2*g.u)/(g.nt*len(new.rings)))[:,None]
        control.append(new.position_adjoint(field))
    new.observables=np.asarray(control)
    require(np.allclose(new.gauge[:,:old.size],old.gauge,rtol=2e-12,atol=2e-13) and
            np.allclose(new.observables[:,:old.size],old.observables,rtol=2e-12,atol=2e-13),
            'Old body frame or physical material ring changed')
    receipt.update(old_size=old.size,new_size=new.size,change_of_coordinates_sha256=digest(transform),
                   true_phase_orbit='The original cyclic material Fourier snapshots, including their original cap markers.')
    return new,receipt


def complex_hash(a):
    import hashlib
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<c16').tobytes()).hexdigest()


def audit_family(model,x):
    old=model.parent
    mapped=np.r_[x,np.zeros(48)]
    previous=np.stack([old.phase_seed(3.75*i) for i in range(48)])
    seeds=np.column_stack((model.interpolation_weights.T@previous,model.new_inverse.T))
    # Exercise each normalized new basis column and six derivatives, as well
    # as all 48 physical raw half-step fields and the exact zero-extended parent.
    old_point_error=np.zeros(6)
    path_error=np.zeros((48,6))
    col_error=np.zeros((48,6))
    col_scale=np.zeros((48,6))
    for chart,side,q,u,tag in probe_sets(old):
        if tag in ('aligned','half_step'):
            # Fixed independent chart positions; also exercise true polar marks below.
            u=u[::13]
        oldview=old.sample(chart,q,u,side)
        newview=model.sample(chart,q,u,side)
        scale=old.scale*150/old._geom.height
        angles=np.arange(256)*2*np.pi/256
        spec=np.fft.fft(components(np.asarray(old._geom.jets(chart,q,angles,side=side))*scale,angles),axis=2)/256
        freq=np.fft.fftfreq(256,1/256)
        b=oldview.jets(x)
        a=newview.jets(mapped)
        old_point_error=np.maximum(old_point_error,np.max(abs(a-b),axis=(1,2,3))/np.maximum(1,np.max(abs(b),axis=(1,2,3))))
        for j,degree in enumerate(model.half_degrees):
            expected=cartesian_from_spectrum(spec*np.exp(-1j*freq*np.deg2rad(degree))[None,None,:,None],u)
            actual=newview.jets(seeds[j])
            delta=np.max(abs(actual-expected),axis=(1,2,3))/np.maximum(1.,np.max(abs(expected),axis=(1,2,3)))
            path_error[j]=np.maximum(path_error[j],delta)
        if tag=='aligned':
            qidx=np.array([int(np.argmin(abs(old.grid.q-qi)+1.e6*(old.grid.side!=side)+
                1.e6*((old.grid.dq<0)!=(chart=='shoulder')))) for qi in q])
            # Compare a separate sample on a subset of the *native* 128 angles.
            iu=np.array([1,7,29,53,79,101,121])
            independent=model.sample(chart,q,old.grid.u[iu],side)
            for j in range(48):
                expected=model.basis.extra[len(old.basis.extra)+j][:,qidx][:,:,iu]
                actual=independent.basis.extra[len(old.basis.extra)+j]
                col_error[j]+=np.sum((actual-expected)**2,axis=(1,2,3))
                col_scale[j]+=np.sum(expected**2,axis=(1,2,3))
    relative=np.sqrt(np.sum(col_error,axis=1)/np.maximum(np.sum(col_scale,axis=1),1e-30))
    each=np.sqrt(col_error/np.maximum(col_scale,1e-30))
    return mapped,dict(raw48_six_jet_worst=float(np.max(path_error)),worst_raw_half_degree=float(model.half_degrees[np.argmax(path_error)//6]),
        old_six_jet_relative=old_point_error.tolist(),independent_all_new_normalized_columns_max=float(np.max(relative)),
        worst_new_individual_jet_relative=float(np.max(each)),individual_jet_maxima=np.max(each,axis=0).tolist(),
        passed=bool(np.max(path_error)<=1e-7 and np.max(old_point_error)<=1e-9 and max(relative)<=1e-7),
        source_x_sha256=digest(x),embedded_x_sha256=digest(mapped),all_raw_seeds_sha256=digest(seeds))
