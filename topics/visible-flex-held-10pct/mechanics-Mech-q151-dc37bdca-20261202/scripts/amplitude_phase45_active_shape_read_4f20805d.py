"""Measure changes between the real 40-degree, stalled 45-degree, active-corrected, and common-zero fields."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_source_B_registration_4f20805d as reg
import amplitude_source_field_bank_4f20805d as bank
import amplitude_multithickness_registered_sweeps_4f20805d as sweep

PAIRS=(('previous40','stalled45'),('stalled45','zero'),('corrected','stalled45'),('corrected','zero'))


def read(a,model,rule,fields,contract):
    folder=a.out/'shape'/contract
    folder.mkdir(parents=True,exist_ok=True)
    pointer=folder/'cursor.json'
    names=tuple(fields)
    x=fields['corrected']['x']
    reuse=next((n for n in names if n!='corrected' and np.array_equal(fields[n]['x'],x)),None)
    regpairs=[reg.new_moments() for _ in PAIRS]
    regB=[reg.new_moments() for _ in names]
    maxima=np.zeros((len(PAIRS),6))
    norms=np.zeros(len(PAIRS))
    energy=np.zeros(2)
    peaks=np.zeros(3)
    g=np.zeros_like(x)
    area=float('inf')
    start=0
    previous=None
    if pointer.exists():
        previous=json.loads(pointer.read_bytes())
        f=folder/previous['file']
        sweep.require(previous['contract']==contract and radial.sha(f)==previous['sha256'],'Different signed shape read')
        with np.load(f,allow_pickle=False) as z:
            start=int(z['done'])
            regpairs=[reg.restored(t) for t in z['regpairs']]
            regB=[reg.restored(t) for t in z['regB']]
            maxima,norms,energy,peaks,g=[z[k].copy() for k in ('maxima','norms','energy','peaks','g')]
            area=float(z['area'])
        sweep.require(start==previous['blocks'] and 0<=start<=556 and
                      len(regpairs)==len(PAIRS) and len(regB)==len(fields) and g.shape==x.shape,
                      'Incomplete restored shape collection')
    reader=radial.SplitQuadrature(model,bank.RemainingRule(rule,start),False)
    done=start
    for done,(block,j0,sign) in enumerate(reader.blocks(),start+1):
        ys={name:block.jets(fields[name]['x']) for name in names if name!='corrected' or reuse is None}
        if reuse is not None:
            ys['corrected']=ys[reuse]
        ref=reg.reference_B(block,verify=done in (1,556))
        for moment,name in zip(regB,names,strict=True):
            reg.update(moment,ref,ys[name][0],block.s.weights)
        for i,(left,right) in enumerate(PAIRS):
            delta=ys[right]-ys[left]
            maxima[i]=np.maximum(maxima[i],np.max(abs(delta),axis=(1,2,3)))
            norms[i]=max(norms[i],float(np.max(np.linalg.norm(delta[0],axis=-1))))
            reg.update(regpairs[i],ys[left][0],ys[right][0],block.s.weights)
        if reuse is None:
            private=copy(block)
            private.jets=lambda _,j=ys['corrected']:j
            _,parts,p,minimum,gradient=next(bank.coefficients(private,x,[model.h],j0,sign))
            energy+=parts
            peaks=np.maximum(peaks,p)
            area=min(area,minimum)
            g+=gradient
        if done%16==0 or done==556 or time.monotonic()>=a.deadline:
            file=folder/f'after_{done}.npz'
            sweep.write_npz(file,done=done,regpairs=np.stack(list(map(reg.packed,regpairs))),
                regB=np.stack(list(map(reg.packed,regB))),maxima=maxima,norms=norms,energy=energy,
                peaks=peaks,g=g,area=area if reuse is None else 0.)
            new=dict(contract=contract,blocks=done,file=file.name,sha256=radial.sha(file))
            radial.save(pointer,new)
            if previous and previous['file']!=file.name:
                (folder/previous['file']).unlink(missing_ok=True)
            previous=new
            if done<556 and time.monotonic()>=a.deadline:
                raise TimeoutError('Saved real G5 displacement comparison at a source-block boundary')
    sweep.require(done==556,'Incomplete source shape sweep')
    if reuse is None:
        obs=dict(membrane_J=float(energy[0]),bending_J=float(energy[1]),total_J=float(sum(energy)),
            quadrature_mid_abs=float(peaks[0]),quadrature_exterior_abs=float(peaks[1]),
            quadrature_interior_abs=float(peaks[2]),min_area_ratio=area)
    else:
        r=fields[reuse]
        g=r['g']
        keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','min_area_ratio')
        obs={k:r['doc']['G5'][k] for k in keys}
    alignment={}
    for i,(left,right) in enumerate(PAIRS):
        q=regpairs[i].result()
        alignment[left+'_to_'+right]=dict(proper_Kabsch_RMS_mm=q['B_registered_rms_mm'],
            direct_RMS_mm=q['B_unregistered_rms_mm'],max_direct_position_difference_mm=float(norms[i]),
            max_component_difference_by_cartesian_jet=maxima[i].tolist(),area_A_mm2=q['B_registration_area_A_mm2'])
    return obs,g,dict(completed_source_blocks=done,rule=rule.meta,fields={k:radial.digest(v['x']) for k,v in fields.items()},
        real_shape_comparisons=alignment,supplied_B_registration={n:m.result() for n,m in zip(names,regB,strict=True)},
        old_energy_or_gradient_reintegrations=0,new_G5_energy_gradients=int(reuse is None),reused_new_field_from=reuse)
