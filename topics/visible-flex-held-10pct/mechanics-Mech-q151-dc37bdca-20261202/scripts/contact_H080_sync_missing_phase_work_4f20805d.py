"""Assemble the missing derivatives of authenticated held fields in one pass over their common material nodes."""
from copy import copy
from pathlib import Path
from types import SimpleNamespace
import json

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_multiple_source_tiles_4f20805d import _atomic_state


def source_gradients(stream,fields,owner,path,guard,checkpoint_tiles=32):
    names=sorted(fields);N=stream.size;n=N-12
    check(n==627 and all(v['x'].shape==(n,) for v in fields.values()) and len(stream.old.basis.extra)==27,
          'Different F15 and material-phase columns')
    probe=np.sin(.827*(1+np.arange(n)));probe/=np.linalg.norm(probe)
    signed=[fields[name]['shell_gradient'] is not None for name in names]
    identity=dict(source=owner,rule=stream.rule,names=names,physical_x={s:raw(fields[s]['x']) for s in names},
                  retained_gradient={s:raw(fields[s]['shell_gradient']) if exists else None for s,exists in zip(names,signed)},
                  schedule=len(stream.schedule),tile_rings=[len(stream.schedule[0][2]),len(stream.schedule[-1][2])])
    # Signed rows accumulate only 12 new derivatives. A changed checkpoint lacking its shell
    # derivative accumulates all 639 directly, from the same block constructed for the other histories.
    bank=dict(gradient=np.zeros((len(names),N)),energy_Nmm=np.zeros(len(names)),old_probe=np.zeros(len(names)))
    from contact_parent_stream_rule_4f20805d import StreamedShell
    faces=('middle','exterior','interior')
    unknown=[name for name in names if fields[name]['observed'] is None]
    check(unknown==['native-94'] and sum(signed)==6,'Different six retained and one uncovered source')
    bank.update(energy_parts=np.zeros(2),min_area=np.full(1,np.inf),peak_min=np.full(3,np.inf),peak_max=np.full(3,-np.inf))
    checked={};start=0
    if path.is_file():
        with np.load(path,allow_pickle=False) as s:
            m=json.loads(s['metadata'].item());check(m['identity']==identity and 0<=m['done']<=len(stream.schedule),'Different material-work checkpoint')
            for k,v in bank.items():
                check(v.shape==s[k].shape and raw(s[k])==m['payload'][k],'Different material-work payload '+k)
                bank[k]=s[k].copy()
            start=m['done'];checked=m['explicit']
    chart={}
    for i,(c,side,_,_) in enumerate(stream.schedule):chart.setdefault((c,side),[]).append(i)
    spot={v[len(v)//2] for v in chart.values()}
    for i in range(start,len(stream.schedule)):
        guard();block,ref_area=stream.block(i);basis=block.basis;base=copy(basis);base.extra=list(basis.extra[:-12])
        modes=np.stack([col[1:] for col in basis.extra[-12:]]);action=base.apply(probe)[1:]
        def reduced(force):
            return np.r_[np.einsum('aruvc,ruvc->a',modes,force,optimize=False),np.vdot(action,force).real]
        for j,name in enumerate(names):
            x=fields[name]['x'];full=np.r_[x,np.zeros(12)]
            if signed[j]:
                here=copy(block);here.basis=copy(basis);y=block.grid.y0+base.apply(x)
                here.jets=lambda _,y=y:y
                here.basis.adj=reduced
                e,g=here.energy_gradient(full)
                bank['gradient'][j,n:]+=g[:12];bank['old_probe'][j]+=g[-1]
                if i in spot:
                    eu,gu=block.energy_gradient(full);expected=np.r_[gu[n:],gu[:n]@probe];err=max(abs(g-expected))
                    check(abs(e-eu)<1e-10+1e-9*abs(e) and err<1e-9+1e-8*max(abs(expected)),'Different added source columns '+name)
                    checked.setdefault(str(i),{})[name]=dict(energy_abs_Nmm=float(abs(e-eu)),gradient_abs=float(err))
            else:
                # The one uncovered native field needs its complete source energy, extrema and gradient.
                # The scalar integrator caches jets/forms on its block; isolate it from the six signed receivers.
                one=SimpleNamespace(size=N,schedule=[stream.schedule[i]],guard=guard,calls=0,total_seconds=0.,
                                    block=lambda _,b=block,a=ref_area:(copy(b),a))
                e,g,info=StreamedShell.evaluate(one,full)
                bank['energy_parts']+=np.array([info['membrane_J'],info['bending_J']])*1000.
                bank['min_area'][0]=min(bank['min_area'][0],info['min_area_ratio'])
                for m,face in enumerate(faces):
                    bank['peak_min'][m]=min(bank['peak_min'][m],info['quadrature_strain_extrema'][face+'_min'])
                    bank['peak_max'][m]=max(bank['peak_max'][m],info['quadrature_strain_extrema'][face+'_max'])
                bank['gradient'][j]+=g;bank['old_probe'][j]+=g[:n]@probe
                if i in spot:
                    from contact_dense_seed_residual_4f20805d import elastic,matrix
                    parts,independent=elastic(block.grid.y0,matrix(block),full,block.s.weights,block.Cm,block.Cb)
                    err=np.linalg.norm(g-independent);ae=abs(float(sum(parts))-e)
                    check(ae<1e-7+1e-7*abs(e) and (err<1e-11 or err<1e-7*np.linalg.norm(independent)),
                          'Cartesian source derivative disagrees at '+name)
                    checked.setdefault(str(i),{})[name]=dict(energy_abs_Nmm=float(ae),gradient_l2_abs=float(err))
            bank['energy_Nmm'][j]+=e
        if (i+1)%checkpoint_tiles==0 or i+1==len(stream.schedule):
            _atomic_state(Path(path),dict(identity=identity,done=i+1,explicit=checked,payload={k:raw(v) for k,v in bank.items()}),bank)
    check(all(set(checked.get(str(i),{}))==set(names) for i in spot),'Missing chart or hemisphere virtual-work comparison')
    um,ub=bank['energy_parts']/1000.
    fresh=dict(membrane_J=float(um),bending_J=float(ub),shell_J=float(um+ub),min_area_ratio=float(bank['min_area'][0]),
               quadrature_strain_extrema={face+'_'+sign:float(bank['peak_'+sign][i])
                    for i,face in enumerate(faces) for sign in ('min','max')})
    check(np.isfinite(bank['energy_parts']).all() and np.isfinite(bank['min_area'][0]) and bank['min_area'][0]>0 and
          all(np.isfinite(v) for v in fresh['quadrature_strain_extrema'].values()),'Invalid new G5 shell field')
    result={};diagnostics={}
    for j,s in enumerate(names):
        f=fields[s];g=bank['gradient'][j].copy()
        if signed[j]:g[:n]=f['shell_gradient']
        expected=float(g[:n]@probe);err=abs(expected-bank['old_probe'][j]);E=1000.*(f['shell_J'] if signed[j] else fresh['shell_J']);dE=abs(E-bank['energy_Nmm'][j])
        check(err<2e-8+2e-7*abs(expected) and dE<2e-8+2e-8*abs(E),'Different whole source energy or retained work '+s)
        result[s]=g;diagnostics[s]=dict(reused_signed_old_gradient=signed[j],physical_derivatives_computed=12 if signed[j] else N,
                                        old_directional_abs=float(err),shell_energy_abs_Nmm=float(dE))
    return result,fresh,dict(restored_tiles=start,computed_tiles=len(stream.schedule)-start,fields=diagnostics,four_chart_checks=checked)
