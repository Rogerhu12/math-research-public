"""Read multiple signed Ritz states without rebuilding the same source block for each field.

Call read_bank with one reference shell, positive-thickness PathSolver instances,
one RadialRule, and specs containing name, h_mm, degree, target_mm, state_path,
member, receipt_path, receipt_sha256, npz_sha256 and x_sha256. Optional
contract_sha256 binds a corrected state. Files are the already recovered
official Actions members. Arrays and resumable sums remain in the numeric work
directory. The returned small observations may be published separately.
"""
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
from copy import copy
import tempfile
import time

import numpy as np

import amplitude_radial_equilibrium_4f20805d as v1
from amplitude_radial_profile_4f20805d import RemainingRule
from fold_source_checkpoint_4f20805d import grid_identity
from q151_ritz import E,NU,dot

STRAINS=('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')


def require(ok,message):
    if not ok:
        raise ValueError(message)


def stamp(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,allow_nan=False).encode()).hexdigest()


def layout(shell):
    return dict(native_grid=grid_identity(shell),K=shell.K,M=shell.M,scale=shell.scale,
                ring_q=shell.grid.q[shell.rings].tolist(),ring_side=shell.grid.side[shell.rings].tolist(),
                snapshots=list(shell.angles),retained_basis=shell.enrichment,
                coefficients={k:v1.digest(v) for k,v in shell.enrichment_coeff.items()},
                gauge=v1.digest(shell.gauge),two_control_rows=v1.digest(shell.observables),
                two_offsets=v1.digest(shell.natural_observables))


def read_states(specs,solvers,n):
    fields={}
    requested=[]
    receipts={}
    for row in specs:
        h=float(row['h_mm'])
        require(np.isfinite(h) and h>0 and h in solvers and solvers[h].s.h==h,'Different signed thickness')
        rp=Path(row['receipt_path'])
        key=rp,row['receipt_sha256']
        if key not in receipts:
            require(v1.sha(rp)==key[1],'Different Actions source receipt')
            receipts[key]=json.loads(rp.read_bytes())['outputs']
        record=receipts[key][row['member']]
        state=Path(row['state_path'])
        require(state.stat().st_size==record['bytes'] and
                v1.sha(state)==record['sha256']==row['npz_sha256'],'Numerical state is not the signed member')
        with np.load(state,allow_pickle=False) as archive:
            x=archive['x'].copy()
            require(x.shape==(n,) and x.dtype==np.dtype('<f8') and np.isfinite(x).all() and
                    v1.digest(x)==row['x_sha256'],'Different coefficient payload')
            if row.get('contract_sha256'):
                require(str(archive['contract'])==row['contract_sha256'],'Different signed solver contract')
        require(record.get('npy_raw_payload_sha256',{}).get('x.npy',row['x_sha256'])==row['x_sha256'],
                'Producer raw coefficient SHA differs')
        a=row['degree']
        C=row['target_mm']
        require(np.isfinite(a) and (C is None or (np.isfinite(C) and C>=0)),'Invalid material controls')
        signature=v1.digest(x)
        if signature not in fields:
            fields[signature]=x
        requested.append(dict(name=row['name'],h_mm=h,degree=float(a),target_mm=C,identity=signature,
                signed_receipt_sha256=key[1],signed_member=row['member'],signed_npz_sha256=row['npz_sha256']))
    require(requested and len({e['name'] for e in requested})==len(requested),'Distinct named requests are required')
    keys=sorted({(v['identity'],v['h_mm']) for v in requested})
    return fields,requested,keys


def coefficients(block,x,thicknesses,j0,sign):
    # M and B are generalized energies per h and h³. Both geometry and residual
    # are at the *same* material x. h values inside the strain extremum are retained.
    y=block.jets(x)
    n,j,e,k=block.forms_at(y)
    ref=block.s
    wm,S=ref.invariant(e,E/(2*(1-NU**2)))
    wb,B=ref.invariant(k,E/(24*(1-NU**2)))
    sv=[v[...,None] for v in S]
    bv=[v[...,None] for v in B]
    p,q,r,s,t=y[1:]
    gn=bv[0]*r+2*bv[1]*s+bv[2]*t
    gc=(gn-dot(gn,n)[...,None]*n)/np.maximum(j,1e-18)[...,None]
    m0=sv[0]*p+sv[1]*q
    m1=sv[1]*p+sv[2]*q
    b0=np.cross(q,gc)
    b1=np.cross(gc,p)
    b2,b3,b4=bv[0]*n,2*bv[1]*n,bv[2]*n
    gm=gb=None
    if len(thicknesses)>1:
        zero=np.zeros_like(m0)
        gm=block.basis.adj(np.stack((m0,m1,zero,zero,zero)))
        gb=block.basis.adj(np.stack((b0,b1,b2,b3,b4)))
    def peak(f):
        a,b,c=f
        mid=.5*(ref.ai[0]*a+2*ref.ai[1]*b+ref.ai[2]*c)
        rad=np.sqrt(np.maximum(mid**2-ref.detai*(a*c-b*b),0))
        return float(np.max(abs(mid)+rad))
    mid=peak(e)
    area=float(np.min(j/j0))
    M,B=float(wm.sum())/1000,float(wb.sum())/1000
    for h in thicknesses:
        h3=h**3
        if gm is None:
            grad=block.basis.adj(np.stack((h*m0+h3*b0,h*m1+h3*b1,h3*b2,h3*b3,h3*b4)))
        else:
            grad=h*gm+h3*gb
        yield h,np.array([h*M,h3*B]),np.array([mid,peak(e-sign*h*k/2),peak(e+sign*h*k/2)]),area,grad


def calibrate(out,shell,rule,contract,fields,by_x):
    filename=out/'first_block_validation.json'
    if filename.is_file():
        r=json.loads(filename.read_bytes())
        require(r['contract']==contract and r['passed'],'Unverified source-block validation')
        return r,0
    reader=v1.SplitQuadrature(shell,rule,False)
    block,jac,sign=next(reader.blocks())
    rows=[]
    all_h=sorted({h for values in by_x.values() for h in values})
    for h in all_h:
        key=next(key for key in sorted(by_x) if h in by_x[key])
        x=fields[key]
        # Use the actual h at the two independently called operators. At least
        # the thickest/thinnest and every intervening requested h are exercised.
        split=next(v for v in coefficients(block,x,by_x[key],jac,sign) if v[0]==h)
        original=copy(block)
        original.h=h
        original.Cm=E*h/(2*(1-NU**2))
        original.Cb=E*h**3/(24*(1-NU**2))
        reader.cached=[(original,jac,sign)]
        obs,g,_=reader.evaluate(x)
        energy=np.asarray([obs['membrane_J'],obs['bending_J']])
        absE=float(max(abs(split[1]-energy)))
        absS=float(max(abs(split[2]-np.asarray([obs[k] for k in STRAINS]))))
        absG=float(max(abs(split[4]-g)))
        ok=bool(absE<=1e-14+2e-10*max(abs(energy)) and absS<=1e-13 and
                abs(split[3]-obs['min_area_ratio'])<=1e-13 and absG<=2e-10*max(1.,max(abs(g))))
        rows.append(dict(x_sha256=key,h_mm=h,energy_abs_J=absE,strain_abs=absS,gradient_inf_abs=absG,passed=ok))
    result=dict(contract=contract,passed=all(v['passed'] for v in rows),first_signed_rule_block=rows)
    v1.save(filename,result)
    require(result['passed'],'Independent first-block reference comparison failed')
    return result,1


def persist(out,contract,done,keys,energies,peaks,area,gradient,previous):
    # Fewer than 900 KB of numeric floats per shard, independent of batch size.
    per=max(1,900000//((gradient.shape[1]+6)*8))
    items=[]
    for i in range(0,len(keys),per):
        stop=min(len(keys),i+per)
        target=out/f'block{done}_part{i}.npz'
        with tempfile.NamedTemporaryFile(dir=out,delete=False) as stream:
            temp=Path(stream.name)
            np.savez_compressed(stream,energies=energies[i:stop],peaks=peaks[i:stop],
                                area=area[i:stop],gradient=gradient[i:stop])
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp,target)
        items.append(dict(file=target.name,start=i,stop=stop,sha256=v1.sha(target)))
    record=dict(contract=contract,completed_blocks=done,shards=items)
    v1.save(out/'bank.json',record)
    if previous:
        for entry in previous['shards']:
            if entry['file'] not in {v['file'] for v in items}:
                (out/entry['file']).unlink(missing_ok=True)
    return record


def restore(out,contract,nb,arrays):
    pointer=out/'bank.json'
    if not pointer.is_file():
        return 0,None
    saved=json.loads(pointer.read_bytes())
    done=saved['completed_blocks']
    require(saved['contract']==contract and 0<=done<=nb,'Different field set, implementation or quadrature')
    i=0
    for rec in saved['shards']:
        stop=rec['stop']
        require(rec['start']==i and i<stop<=len(arrays['area']) and
                rec['file']==f'block{done}_part{i}.npz','Invalid block accumulator')
        file=out/rec['file']
        require(v1.sha(file)==rec['sha256'],'Changed numeric block shard')
        with np.load(file,allow_pickle=False) as blob:
            for key,array in arrays.items():
                val=blob[key]
                require(array[i:stop].shape==val.shape and val.dtype==array.dtype and np.isfinite(val).all(),
                        'Invalid stored '+key)
                array[i:stop]=val
        i=stop
    require(i==len(arrays['area']),'Incomplete state group')
    return done,saved


def read_bank(shell,solvers,rule,specs,out,deadline=None,group=8,*,state_reader=None,write_rows=True):
    require(1<=group<=32,'Expected 1 through 32 streamed source blocks per checkpoint')
    require(rule.meta['source_aligned'] and rule.meta['nt']==128 and rule.meta['order'] in (3,5)
            and rule.meta['axes']['shoulder']['panels']==855,'Different source-aligned integration rule')
    require(rule.meta['cap_panels']==(16 if rule.meta['order']==3 else 32),'Different cap refinement')
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    material=v1.provenance(shell._source,())['input_sha256']
    reference=layout(shell)
    for model in {id(v.s):v.s for v in solvers.values()}.values():
        if model is not shell:
            require(layout(model)==reference and v1.provenance(model._source,())['input_sha256']==material,
                    'Group only identical native geometry, material carriers and controls')
    if state_reader is None:
        fields,requests,keys=read_states(specs,solvers,shell.size)
    else:
        fields,requests,keys=state_reader(specs,solvers,shell)
    by_x={field:[h for sha,h in keys if sha==field] for field in fields}
    index={key:i for i,key in enumerate(keys)}
    sizes=(len(keys),shell.size)
    arrays=dict(energies=np.zeros((sizes[0],2)),peaks=np.zeros((sizes[0],3)),
                area=np.full(sizes[0],np.inf),gradient=np.zeros(sizes))
    files={name:v1.sha(Path(__file__).with_name(name)) for name in (
        Path(__file__).name,'amplitude_source_section_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
        'amplitude_radial_profile_4f20805d.py','free_shell_4f20805d.py','q151_geometry.py','q151_ritz.py')}
    contract=stamp(dict(source=material,space=reference,rule=rule.meta,keys=keys,operators=files))
    validation,validation_blocks=calibrate(out,shell,rule,contract,fields,by_x)
    total=sum(math.ceil(len(rule.integration(c,s)[0])/16) for s in (1,-1) for c in ('shoulder','cap'))
    done,previous=restore(out,contract,total,arrays)
    beginning=done
    reader=v1.SplitQuadrature(shell,RemainingRule(rule,done),False)
    blocks=reader.blocks()
    timings=dict(preparing_blocks_s=0.,field_assembly_s=0.,persistence_s=0.)
    while done<total:
        if deadline is not None and time.monotonic()>=deadline:
            break
        start=time.monotonic()
        pack=list(itertools.islice(blocks,group))
        require(pack,'Incomplete source-block sequence')
        timings['preparing_blocks_s']+=time.monotonic()-start
        start=time.monotonic()
        for block,jac,sign in pack:
            for key,x in fields.items():
                for h,Epart,peak,minarea,g in coefficients(block,x,by_x[key],jac,sign):
                    idx=index[key,h]
                    arrays['energies'][idx]+=Epart
                    arrays['peaks'][idx]=np.maximum(arrays['peaks'][idx],peak)
                    arrays['area'][idx]=min(arrays['area'][idx],minarea)
                    arrays['gradient'][idx]+=g
        timings['field_assembly_s']+=time.monotonic()-start
        done+=len(pack)
        del pack
        start=time.monotonic()
        previous=persist(out,contract,done,keys,**arrays,previous=previous)
        timings['persistence_s']+=time.monotonic()-start
    result=dict(schema='q151-signed-multiple-field-source-readback-v1',contract=contract,order=rule.meta['order'],
                complete=done==total,completed_blocks=done,total_blocks=total,restored_blocks=beginning,
                integration_geometry_preparations_this_invocation=done-beginning,
                calibration_geometry_preparations_this_invocation=validation_blocks,
                first_block_validation=validation,distinct_x=len(fields),
                distinct_x_and_thickness=len(keys),controls_requested=len(requests),wall_times_this_invocation=timings,
                no_equilibrium_solves=True,stationarity_and_energy_must_be_assessed_per_field=True)
    if done==total:
        rows=[]
        for r in requests:
            key,h=r['identity'],r['h_mm']
            i=index[key,h]
            m,b=map(float,arrays['energies'][i])
            obs=dict(membrane_J=m,bending_J=b,total_J=m+b,**dict(zip(STRAINS,arrays['peaks'][i])),
                     maximum_surface_abs=float(max(arrays['peaks'][i,1:])),min_area_ratio=float(arrays['area'][i]))
            solve=solvers[h]
            obs.update(v1.assess(solve.s,solve,r,fields[key],arrays['gradient'][i]))
            fixed=r['target_mm'] is not None
            lifted_fixed=fixed or obs['active_C_nonnegative']
            lift=solve.control(r['degree'],lifted_fixed)[5]
            reactions=lift.T@arrays['gradient'][i]
            obs['S_constraint_reaction_N']=float(reactions[-1])
            if lifted_fixed:
                canonical=solve.control(0.,True)[5].T@arrays['gradient'][i]
                obs['canonical_Ccos_reaction_N'],obs['canonical_Csin_reaction_N']=map(float,canonical)
            obs['registration_min_eigen_mm2']=float(solve.s.strains(fields[key])['registration_min_eigen_mm2'])
            rows.append(dict(**r,**obs))
        result['rows']=rows
    v1.save(out/'observations.json',result if write_rows else {k:v for k,v in result.items() if k!='rows'})
    return result
