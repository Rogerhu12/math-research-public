"""Stable evaluation of all 48 physical phase carriers with the original 1404 coordinates retained."""
from copy import copy
import shutil
from types import SimpleNamespace

import numpy as np
from scipy.fft import fft,ifft

import amplitude_radial_equilibrium_4f20805d as radial
import phase_carrier_material_extended_4f20805d as geometry
import phase_density_full_chart_source_4f20805d as registered
from phase_density_full_chart_source_4f20805d import legacy,precision,require,audit_family,ANGLES
from free_shell_4f20805d import Field
from q151_ritz import components

LD,CLD=np.longdouble,np.clongdouble
MODES=precision.MODES


def interpolation():
    pi=precision.PI
    alpha=np.arange(48,dtype=LD)*pi/48
    beta=(np.arange(48,dtype=LD)+LD('.5'))*pi/48
    delta=beta[None,:]-alpha[:,None]
    weights=1+np.cos(48*delta)
    for m in range(1,24):
        weights+=2*np.cos(2*m*delta)
    weights/=48
    arg=MODES[:,None]*alpha
    shift=np.cos(arg)-CLD(1j)*np.sin(arg)
    arg=MODES[:,None]*beta
    mask=np.cos(arg)-CLD(1j)*np.sin(arg)-shift@weights
    low=(MODES%2==0)&(abs(MODES)<=46)
    require(np.max(abs(mask[low]))<1.e-15 and np.max(abs(weights.sum(axis=0)-1))<1.e-16,
            'Unexpected low-mode phase interpolation defect')
    mask[low]=0
    return weights,mask


def evaluate(spec,natural,u,masks,rest):
    # Regular nodes use the signed-mode FFT without taking a difference of two
    # pre-rounded physical configurations. The polar term uses the same precision.
    u=np.asarray(u)
    index=np.rint(u*512/(2*np.pi)).astype(int)
    on_lattice=np.max(abs(u*512/(2*np.pi)-index))<4e-12
    if not on_lattice:
        yield from precision.synth(spec,u,masks,rest,natural,None)
        return
    aligned=bool(np.all(index%2==0))
    length=256 if aligned else 512
    indices=(index//2 if aligned else index)%length
    def synth(sp):
        if length==256:
            result=ifft(sp,axis=2).real*LD(256)
        else:
            extended=np.zeros((6,sp.shape[1],512,3),dtype=CLD)
            extended[:,:,MODES%512,:]=sp
            result=ifft(extended,axis=2).real*LD(512)
        return precision.cartesian_long(result[:,:,indices,:],u)
    correction=None if aligned else synth(spec)-natural
    for j in range(masks.shape[1]):
        field=synth(spec*masks[:,j][None,None,:,None])
        if correction is not None:
            field+=rest[j]*correction
        yield field


class MaterialTable(registered.MaterialTable):
    def _block(self,key,u,spectrum):
        chart,side,group=key
        tag='long-spectrum' if spectrum else 'long-'+radial.digest(u)
        path=self.root/(f'{chart}_{side}_{group}_'+tag+'.npy')
        cache=spectrum or radial.digest(u) in self.special_u
        if cache and path.exists():
            return np.load(path,mmap_mode='r',allow_pickle=False)
        angles=ANGLES if spectrum else u
        vals=geometry.material(self.old,chart,self.batches[key],angles,side)
        if spectrum:
            body=components(vals,np.asarray(angles,dtype=LD))
            if group==0:
                official=registered.source(self.old,chart,self.batches[key],ANGLES,side)
                raw=components(official,ANGLES)
                stored=self.old.grid.samples[:,self.native[chart,side]]
                same=np.array_equal(raw,stored)
                self.native_proof[f'{chart}/{side}']=dict(same=bool(same),original_sha256=radial.digest(stored),
                    recomputed_sha256=radial.digest(raw),extended_source_absolute_by_jet=np.asarray(
                    np.max(abs(body-stored),axis=(1,2,3)),dtype=float).tolist())
                require(same,'Changed one of four official material source tables')
            vals=fft(body,axis=2)/LD(256)
        if cache:
            tmp=path.with_suffix('.tmp')
            with tmp.open('wb') as stream:
                np.save(stream,vals,allow_pickle=False)
            tmp.replace(path)
        return vals

    def sample(self,chart,q,u,side,spectrum=False):
        out=np.empty((6,len(q),256 if spectrum else len(u),3),dtype=CLD if spectrum else LD)
        groups={}
        for i,val in enumerate(q):
            item=self.lookup.get((chart,side,float(val)))
            require(item is not None,'Unknown material coordinate')
            key,j=item
            groups.setdefault(key,[]).append((i,j))
        for key,pairs in groups.items():
            dst,src=np.array(pairs).T
            out[:,dst]=self._block(key,u,spectrum)[:,src]
        return out


class ExtendedShell(legacy.NestedOrbitShell):
    def sample(self,chart,q,u,side):
        q,u=np.asarray(q),np.asarray(u)
        cache=getattr(self,'coarse_sample_cache',None)
        key=(chart,side,radial.digest(q),radial.digest(u))
        path=None
        if cache is not None and key in cache['safe']:
            path=cache['path']/('-'.join(map(str,key))+'.npz')
            if path.exists():
                with np.load(path,allow_pickle=False) as f:
                    basis=copy(self.basis)
                    basis.H=[f['H'+str(i)] for i in range(3)]
                    basis.B=[f['B'+str(i)] for i in range(3)]
                    basis.extra=list(f['extra'])
                    v=Field()
                    v.grid=SimpleNamespace(y0=f['y0'])
                    v.basis,v.size=basis,self.size
                    return v
        view=self.parent.sample(chart,q,u,side)
        spec=self.material_table.sample(chart,q,u,side,True)
        lattice=u*256/(2*np.pi)
        aligned=np.max(abs(lattice-np.rint(lattice)))<2e-12
        natural=None if aligned else self.material_table.sample(chart,q,u,side)
        view.basis.extra.extend(np.array(v,dtype=np.float64) for v in evaluate(spec,natural,u,self.long_masks,self.long_rest))
        view.size=self.size
        if path is not None:
            data={'H'+str(i):v for i,v in enumerate(view.basis.H)}
            data.update({'B'+str(i):v for i,v in enumerate(view.basis.B)})
            data.update(y0=view.grid.y0,extra=np.stack(view.basis.extra))
            amount=sum(v.nbytes for v in data.values())+65536
            if cache['bytes']+amount<cache['budget'] and shutil.disk_usage(cache['path']).free>amount+2*1024**3:
                tmp=path.with_suffix('.tmp')
                with tmp.open('wb') as f:
                    np.savez(f,**data)
                tmp.replace(path)
                cache['bytes']+=path.stat().st_size
        return view



def build(old,rules,scratch):
    new,rep=legacy.build(old)
    if new is None:
        return None,rep
    new.__class__=ExtendedShell
    new.material_table=MaterialTable(old,rules,scratch)
    weights,mask=interpolation()
    inverse=np.asarray(new.new_inverse,dtype=LD)
    norms=np.sum(inverse*inverse,axis=1)
    transform=inverse.T/norms[None,:]
    back=float(max(np.max(abs(transform@inverse-np.eye(48))),np.max(abs(inverse@transform-np.eye(48)))))
    require(np.isfinite(back) and back<1e-10,'48-dimensional change of basis lost an old raw shift')
    new.long_masks=mask@transform
    new.long_rest=weights[0]@transform
    mask_defect=float(np.max(abs(new.long_masks@inverse-mask)))
    rest_defect=float(np.max(abs(new.long_rest@inverse-weights[0])))
    require(max(mask_defect,rest_defect)<1e-10,'Changed the span of the 48 nested raw phase directions')
    native_rep_change=np.zeros(48)
    native_rep_scale=np.zeros(48)
    # Replace only the 48 *new* fields. No original Ritz vector or physical
    # source table is overwritten. All off-grid samples use the same evaluator.
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=new.material_table.native[chart,side]
            for first in range(0,len(ids),8):
                rr=ids[first:first+8]
                spec=new.material_table.sample(chart,old.grid.q[rr],old.grid.u,side,True)
                for j,v in enumerate(evaluate(spec,None,old.grid.u,new.long_masks,new.long_rest)):
                    target=new.basis.extra[len(old.basis.extra)+j]
                    ordinary=target[:,rr]
                    value=np.asarray(v,dtype=float)
                    native_rep_change[j]+=np.sum((value-ordinary)**2)
                    native_rep_scale[j]+=np.sum(value**2)
                    target[:,rr]=value
    require(all(l is r for l,r in zip(old.basis.extra,new.basis.extra[:len(old.basis.extra)],strict=True)),
            'A retained phase vector was replaced')
    new.gauge=new.pose_rows(new.registration_weights,new.grid.yr[0])
    u=new.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    obs=[]
    for trig in (np.cos,np.sin):
        field=np.zeros_like(new.grid.y0[0])
        field[new.rings]=er*(2*trig(2*u)/(len(u)*len(new.rings)))[:,None]
        obs.append(new.position_adjoint(field))
    new.observables=np.asarray(obs)
    require(np.allclose(new.gauge[:,:old.size],old.gauge,rtol=2e-12,atol=2e-13) and
            np.allclose(new.observables[:,:old.size],old.observables,rtol=2e-12,atol=2e-13),
            'Body frame or material C/S changed on the retained subspace')
    rep.update(extended_raw_map_inverse_defect=back,raw_mask_reconstruction_max=mask_defect,
        phase_zero_coefficient_reconstruction_max=rest_defect,arithmetic_significand_bits=np.finfo(LD).nmant+1,
        previous_failed_float_normalized_column_max_change=float(np.max(np.sqrt(native_rep_change/native_rep_scale))),
        exact_material_q_groups=new.material_table.axis_proof,old_physical_coordinates_unchanged=True)
    return new,rep


def independent_gauss(model,rules):
    weights,raw_mask=interpolation()
    angles=ANGLES
    table=precision.lattice_table(256)
    direct_forward=table[(-MODES[:,None]*np.arange(256)[None,:])%256]/LD(256)
    indices=np.array([2,17,41,75,113,176,214])
    checks={}
    for order,rule in zip((3,5),rules,strict=True):
        for label,offset,N in (('aligned',0,256),('half',1,512)):
            full_u=rule.u if offset==0 else rule.u+np.pi/256
            u=full_u[indices]
            positions=indices*(N//256)+offset
            err=np.zeros((48,6),dtype=LD)
            scale=np.zeros_like(err)
            original_raw=np.zeros(6)
            unnormalized_diff=np.zeros(6)
            norm_abs=np.zeros(6)
            raw_phase_error=np.zeros((48,6))
            for side in (1,-1):
                for chart in ('shoulder','cap'):
                    allq=rule.axes[chart][0]
                    sel=np.unique(np.linspace(0,len(allq)-1,17,dtype=int))
                    spread=np.unique(np.r_[sel,np.linspace(0,len(allq)-1,96,dtype=int)])[::-1]
                    q=allq[sel]
                    take=np.array([int(np.flatnonzero(spread==i)[0]) for i in sel])
                    changed=geometry.material(model.parent,chart,allq[spread],angles,side)[:,take]
                    body=components(changed,np.asarray(angles,dtype=LD))
                    formal=registered.source(model.parent,chart,q,angles,side)
                    original_raw=np.maximum(original_raw,np.asarray(np.max(abs(changed-formal),axis=(1,2,3)),float))
                    source=np.einsum('dric,ki->drkc',body,direct_forward,optimize=False)
                    natural=geometry.material(model.parent,chart,allq[spread],u,side)[:,take]
                    spec=model.material_table.sample(chart,q,u,side,True)
                    pr_natural=None if offset==0 else model.material_table.sample(chart,q,full_u,side)[:,:,indices]
                    full=model.sample(chart,q,full_u,side)
                    actual=full.basis.extra[len(model.parent.basis.extra):]
                    require(len(actual)==48,'Production sampler lost an added phase shift')
                    oracle=precision.synth(source,u,model.long_masks,model.long_rest,natural,(N,positions))
                    raw_oracle=precision.synth(source,u,raw_mask,weights[0],natural,(N,positions))
                    raw_production=evaluate(spec,pr_natural,u,raw_mask,weights[0])
                    for j,(v,w,rp,rr) in enumerate(zip(actual,oracle,raw_production,raw_oracle,strict=True)):
                        value=np.asarray(v[:,:,indices],dtype=LD)
                        diff=value-w
                        err[j]+=np.sum(diff**2,axis=(1,2,3))
                        scale[j]+=np.sum(w**2,axis=(1,2,3))
                        norm_abs=np.maximum(norm_abs,np.asarray(np.max(abs(diff),axis=(1,2,3)),float))
                        unnormalized_diff=np.maximum(unnormalized_diff,np.asarray(np.max(abs(rp-rr),axis=(1,2,3)),float))
                    # Actual raw half-step phase targets versus the whole retained-plus-added basis.
                    # All old phase directions come from their unmodified sampler in 'full'.
                    prev=np.stack([model.parent.phase_seed(i*3.75) for i in range(48)])
                    seeds=np.column_stack((model.interpolation_weights.T@prev,model.new_inverse.T))
                    freq=MODES.astype(LD)
                    for j,beta in enumerate((np.arange(48,dtype=LD)+LD('.5'))*precision.PI/48):
                        phase=freq*beta
                        shifted=source*(np.cos(phase)-CLD(1j)*np.sin(phase))[None,None,:,None]
                        target=next(precision.synth(shifted,u,np.ones((256,1),dtype=CLD),np.zeros(1),natural,(N,positions)))
                        actual_raw=full.jets(seeds[j])[:,:,indices]
                        delta=np.max(abs(actual_raw-target),axis=(1,2,3))/np.maximum(1,np.max(abs(target),axis=(1,2,3)))
                        raw_phase_error[j]=np.maximum(raw_phase_error[j],np.asarray(delta,float))
            rel=np.sqrt(err.sum(axis=1)/np.maximum(scale.sum(axis=1),LD('1e-300')))
            worst=int(np.argmax(rel))
            passed=bool(np.all(np.isfinite(rel)) and rel[worst]<1e-7 and np.max(raw_phase_error)<1e-7
                        and np.max(unnormalized_diff)<1e-7 and np.max(original_raw)<1e-7)
            checks[f'G{order}/{label}']=dict(normalized_sixjet_max=float(rel[worst]),worst_column=worst,
                absolute_normalized_by_jet=norm_abs.tolist(),original_native_formula_source_abs_by_jet=original_raw.tolist(),
                independent_raw_carrier_abs_by_jet=unnormalized_diff.tolist(),
                all_48_actual_physical_shifts_relative_by_jet=raw_phase_error.max(axis=0).tolist(),
                original_gate=1e-7,passed=passed)
    return dict(checks=checks,all_normalized_sources_resolved=all(v['passed'] for v in checks.values()),
        scope='Complete 48 added actual production columns on both physical Gauss rules and angular grids; changed extended material groups and explicit forward and inverse DFT checks. Actual raw half-shifts include all retained coordinates.')
