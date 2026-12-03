"""Separate source batching, scaling, and Fourier arithmetic in the actual H010 F1.875 carrier audit."""
import argparse
import json
from pathlib import Path
import tempfile

import numpy as np
from scipy.fft import fft

import amplitude_one_true_F5_4f20805d as parent
import amplitude_radial_equilibrium_4f20805d as radial
import phase_density_F1p875_basis_4f20805d as family
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from q151_ritz import components

require=family.require
MODES=np.fft.fftfreq(256,1/256).astype(int)
PI=np.arccos(np.longdouble(-1))
LONG=np.longdouble
CLONG=np.clongdouble
VARIANTS=('subset_multiply_ratio','subset_multiply_then_divide','full_native_chart_original_order',
          'one_q_original_order_extended_explicit_DFT')


def lattice_table(denominator):
    a=(2*PI/denominator)*np.arange(denominator,dtype=LONG)
    return np.cos(a)+CLONG(1j)*np.sin(a)


def cartesian_long(values,u):
    aa=np.asarray(u,dtype=LONG)
    c=np.cos(aa)[None,None,:]
    sn=np.sin(aa)[None,None,:]
    return np.stack((c*values[...,0]-sn*values[...,1],sn*values[...,0]+c*values[...,1],values[...,2]),axis=-1)


def synth(spec,u,mask,rest,natural,lattice=None):
    # These long sums are independent of the production FFT and the production
    # einsum. Each material mode is evaluated from its signed frequency.
    if lattice is not None:
        N,j=lattice
        E=lattice_table(N)[(MODES[:,None]*j[None,:])%N]
    else:
        angle=MODES.astype(LONG)[:,None]*np.asarray(u,dtype=LONG)
        E=np.cos(angle)+CLONG(1j)*np.sin(angle)
    def physical(s):
        z=np.einsum('drkc,ku->druc',s,E,optimize=False).real
        return cartesian_long(z,u)
    correction=(None if lattice is not None and lattice[0]==256 else
                physical(spec)-np.asarray(natural,dtype=LONG))
    mask=np.asarray(mask,dtype=CLONG)
    for j in range(mask.shape[1]):
        v=physical(spec*mask[:,j][None,None,:,None])
        if correction is not None:
            v+=LONG(rest[j])*correction
        yield v


def full_original_samples(old,chart,q,side,which):
    angles=np.arange(256)*2*np.pi/256
    if which=='one_q':
        raw=np.concatenate([np.asarray(old._geom.jets(chart,np.asarray([v]),angles,side=side))
                            for v in q],axis=1)
    else:
        raw=np.asarray(old._geom.jets(chart,q,angles,side=side))
    if which=='ratio':
        raw=raw*(old.scale*150/old._geom.height)
    else:
        raw=(raw*150/old._geom.height)*old.scale
    return components(raw,angles)


def compare(acc,a,b):
    # Keep both absolute errors and norm ratios, including weak individual jets.
    a=np.asarray(a,dtype=LONG)
    b=np.asarray(b,dtype=LONG)
    d=a-b
    acc[0]+=np.asarray(np.sum(d*d,axis=(2,3,4)),dtype=float)
    acc[1]+=np.asarray(np.sum(b*b,axis=(2,3,4)),dtype=float)
    acc[2]=np.maximum(acc[2],np.asarray(np.max(abs(d),axis=(2,3,4)),dtype=float))


def summarize(acc):
    err,scale,absmax=acc
    metric=np.sqrt(err.sum(axis=1)/np.maximum(scale.sum(axis=1),1e-300))
    byjet=np.sqrt(err/np.maximum(scale,1.e-300))
    worst=int(np.argmax(metric))
    return dict(normalized_individual_sixjet_max=float(metric[worst]),worst_carrier=worst,
        six_maximum_absolute_errors=absmax.max(axis=0).tolist(),
        largest_single_jet_relative=byjet.max(axis=0).tolist(),all_48_individual_below_original_1e_minus_7=bool(metric.max()<1e-7))


def run(a,request,tmp):
    p=a.base/request['original_density_plan']
    require(radial.sha(p)==request['original_density_plan_sha256'],'Different original F1.875 state')
    spec=json.loads(p.read_bytes())
    x,actual,origin=parent.capture(a,spec,tmp)
    old=radial.FreeShell(a.cache,*spec['native'],spec['h_mm'],angles=phase_angles(3.75),grid_dir=a.grid_dir)
    old._geom=radial.Q151Geometry.from_cache(a.cache)
    original_result=a.base/request['failed_density_result']
    require(radial.sha(original_result)==request['failed_density_result_sha256'],'Different failed self-check')
    previous=json.loads(original_result.read_bytes())
    require(previous['status']=='unresolved_original_sixjet_sampler' and not previous['new_equilibrium_claimed']
            and previous['parent_x_sha256']==radial.digest(x),'Wrong precision incident')
    model,rep=family.build(old)
    require(model is not None and rep['representation_rank']==48,'The original 48 half-step shifts did not reproduce')
    require(np.finfo(LONG).eps<np.finfo(np.float64).eps,'Extended precision arithmetic is unavailable')
    mask=model.phase_masks
    rest=model.rest_weight
    _,_,weights,rawmask=family.interpolation()
    table=lattice_table(256)
    inv=table[(-MODES[:,None]*np.arange(256)[None,:])%256]/LONG(256)
    counts=dict(q_rows=0,native_angular_probes=0,half_angular_probes=0,off_grid_angular_probes=0)
    buffers={}
    rawstats={}
    si=np.unique(np.linspace(0,old.grid.nt-1,11,dtype=int))
    source={}
    production_replay=sampler_audit(model,require=False)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=np.flatnonzero((old.grid.side==side)&((old.grid.dq<0)==(chart=='shoulder')))
            # The original four sampler rows are included in thirteen distributed rows.
            index=np.unique(np.r_[np.linspace(0,len(ids)-1,13,dtype=int),np.linspace(0,len(ids)-1,4,dtype=int)])
            q=old.grid.q[ids[index]]
            cached=old.grid.samples[:,ids[index]]
            source[f'{chart}/side{side}']=radial.digest(cached)
            samples=[full_original_samples(old,chart,q,side,'ratio'),
                     full_original_samples(old,chart,q,side,'original'),
                     full_original_samples(old,chart,old.grid.q[ids],side,'original')[:,index],
                     full_original_samples(old,chart,q,side,'one_q')]
            spectra=[np.fft.fft(g,axis=2)/256 for g in samples[:3]]
            long_samples=samples[3].astype(LONG)
            explicit=np.einsum('dric,ki->drkc',long_samples,inv,optimize=False)
            long_fft=fft(long_samples,axis=2)/LONG(256)
            canonical_double=np.fft.fft(samples[3],axis=2)/256
            cached_spec=np.fft.fft(cached,axis=2)/256
            for label,g in zip(VARIANTS,samples,strict=True):
                stats=rawstats.setdefault(label,dict(all_native_source_bytes_equal=True,maximum_absolute_jet_difference=[0.]*6,
                    maximum_relative_scaled_by_native_jet_peak=[0.]*6))
                dif=np.max(abs(g-cached),axis=(1,2,3))
                scale=np.max(abs(cached),axis=(1,2,3))
                stats['all_native_source_bytes_equal']&=bool(np.array_equal(g,cached))
                stats['maximum_absolute_jet_difference']=np.maximum(stats['maximum_absolute_jet_difference'],dif).tolist()
                stats['maximum_relative_scaled_by_native_jet_peak']=np.maximum(stats['maximum_relative_scaled_by_native_jet_peak'],
                    dif/np.maximum(scale,1e-30)).tolist()
            counts['q_rows']+=len(q)
            probes=(('native',old.grid.u[si],(256,2*si)),('half',old.grid.u[si]+np.pi/256,(512,4*si+1)),
                    ('off_grid',np.array([.00171,.1631,1.8011,4.317]),None))
            def add(key,aa,bb):
                if key not in buffers:
                    buffers[key]=np.zeros((3,48,6))
                compare(buffers[key],aa,bb)
            for label,u,lattice in probes:
                counts[label+'_angular_probes']+=len(q)*len(u)
                natural=np.asarray(old._geom.jets(chart,q,u,side=side))*(old.scale*150/old._geom.height)
                def evaluate(sp,mc,ww):
                    return np.stack(list(family.evaluate(sp,natural,u,mc,ww)))
                if label=='native':
                    # The previous full-grid basis is a separately constructed 128-point IFFT.
                    normalized_ref=np.stack([v[:,ids[index]][:,:,si] for v in model.basis.extra[-48:]])
                else:
                    # Extend the signed native source table along the angular variable using explicit long sums.
                    normalized_ref=np.stack(list(synth(cached_spec.astype(CLONG),u,mask,rest,natural,lattice)))
                raw_ref=evaluate(cached_spec,rawmask,weights[0])
                last_norm=last_raw=None
                for name,sp in zip(VARIANTS[:3],spectra,strict=True):
                    normalized=evaluate(sp,mask,rest)
                    raw=evaluate(sp,rawmask,weights[0])
                    add(name+'/'+label+'/normalized_vs_legacy_native_table',normalized,normalized_ref)
                    add(name+'/'+label+'/raw_vs_legacy_native_table',raw,raw_ref)
                    if last_norm is not None:
                        add(name+'/'+label+'/normalized_effect_of_changing_previous_variant',normalized,last_norm)
                        add(name+'/'+label+'/raw_effect_of_changing_previous_variant',raw,last_raw)
                    last_norm,last_raw=normalized,raw
                e1=np.stack(list(synth(explicit,u,mask,rest,natural,lattice)))
                e2=np.stack(list(synth(long_fft,u,mask,rest,natural,lattice)))
                er=np.stack(list(synth(explicit,u,rawmask,weights[0],natural,lattice)))
                variant=VARIANTS[-1]+'/'+label
                add(variant+'/normalized_vs_legacy_native_table',e1,normalized_ref)
                add(variant+'/raw_vs_legacy_native_table',er,raw_ref)
                add(variant+'/extended_FFT_vs_independent_explicit_DFT',e2,e1)
                add(variant+'/double_FFT_and_synthesis_vs_explicit_extended',evaluate(canonical_double,mask,rest),e1)
    combined={k:summarize(v) for k,v in buffers.items()}
    out=dict(schema='q151-H010-real-phase-density-sampler-precision-v1',source=origin,parent_x_sha256=radial.digest(x),
        failed_run_sha256=radial.sha(original_result),previous_mask_normalization=previous['representation'],
        current_mask_normalization=rep,old_mode_transformation_byte_equal=rep['change_of_coordinates_sha256']==
            previous['representation']['change_of_coordinates_sha256'],source_sampling=rawstats,
        longdouble_epsilon=float(np.finfo(LONG).eps),float64_epsilon=float(np.finfo(float).eps),counts=counts,
        original_four_latitude_native_sampler_replay=production_replay,
        canonical_original_chart_buffer_hashes=source,sample_family_order=list(VARIANTS),complete=True,
        checks=combined,old_equilibrium_unchanged=True,new_natural_Hessians_assembled=0,new_equilibria=0,
        phase_density_converged=False,scope='A four-way arithmetic and batching diagnostic at the physical native material samples. The half and off-grid angular evaluations use a separate Fourier synthesis. A successful isolated transfer here does not qualify a new physical displacement space or repair the failed production sampler.')
    radial.save(a.out/'F1p875_source_sampler_diagnosis.json',out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','request'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha,'Different arithmetic diagnostic request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,json.loads(a.request.read_bytes()),Path(tmp))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
