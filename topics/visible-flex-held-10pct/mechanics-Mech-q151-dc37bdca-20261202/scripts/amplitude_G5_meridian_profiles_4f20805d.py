"""Locate adjacent-space strain changes on the same source G5 quadrature, with no equilibrium solve."""
import argparse
import json
import os
import tempfile
from pathlib import Path

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
from amplitude_radial_profile_4f20805d import RemainingRule
from q151_ritz import R


def require(value,message):
    if not value:
        raise ValueError(message)


def load_fields(a,plan,tmp,old,new,rule):
    cases=[]
    operators=v1.provenance(a.cache,())['input_sha256']
    for case in plan['cases']:
        fields=[]
        records=[]
        for K,shell in ((49,old),(57,new)):
            req=case[str(K)]
            name=req['document']
            member=f'states/K{K}_corrected.npz'
            folder,proof=spectra.fetch_members(a,req['producer'],[name,member],tmp)
            require(proof['receipt_sha256']==req['receipt_sha256'] and
                    proof['members']=={name:req['document_sha256'],member:req['npz_sha256']},
                    'An official source member or receipt differs')
            report=json.loads((folder/name).read_bytes())
            if case['name']=='full90':
                level=report['level']
                inputs=report['inputs']
                material=inputs['inputs']
                alpha,target=inputs['alpha'],inputs['source']['fixed_target_C_mm']
            else:
                level=report['levels'][-1]
                inputs=report['original_inputs']
                material=inputs['source_inputs']
                alpha,target=inputs['alpha_deg'],inputs['C_target_mm']
            require(report['complete'] and report['status']=='evaluated' and material==operators and inputs['M']==5
                    and level['K']==K and level['M']==5 and inputs['h_mm']==shell.h==.6 and level['radial_pass']
                    and v2.material_gates(level) and inputs['rules'][1]==rule.meta and inputs['ring_q']==
                    shell.grid.q[shell.rings].tolist() and case['degree']==alpha and case['target_mm']==target and
                    level['x_sha256']==req['x_sha256'] and level['checkpoint_sha256']==req['npz_sha256'],
                    'Different signed trial space, thickness, material, integration, constraints or field')
            x=nested.checked_x(folder/member,req['x_sha256'],level['contract_sha256'])
            if K==49:
                y,transfer=nested.transfer(old,new,x,{'degree':alpha})
            else:
                y=x
                require(level['parent_x_sha256']==case['49']['x_sha256'],
                        'K57 equilibrium did not start from the named K49 field')
            off,J=new.projected_equator(np.deg2rad(alpha))
            C,S=off+J@y
            require(abs(C-level['fine']['C_mm'])<=1e-8 and abs(S)<=1e-8 and max(abs(new.gauge@y))<=1e-8,
                    'Saved material harmonic or frame does not match the original section')
            fields.append(y)
            records.append(level['fine'])
        cases.append((case,fields,records,transfer))
    return cases


def strain_abs(ref,f):
    a,b,c=f
    mean=.5*(ref.ai[0]*a+2*ref.ai[1]*b+ref.ai[2]*c)
    return abs(mean)+np.sqrt(np.maximum(0.,mean**2-ref.detai*(a*c-b*b)))


def point_fields(block,x,sign):
    _,j,e,k=block.forms_at(block.jets(x))
    require(np.isfinite(j).all() and np.min(j)>0,'Singular material chart in archived field')
    ref=block.s
    mid=strain_abs(ref,e)
    exterior=strain_abs(ref,e-sign*block.h*k/2)
    interior=strain_abs(ref,e+sign*block.h*k/2)
    face=np.maximum(exterior,interior)
    # The invariant includes the native area and source Gauss weights.
    energies=np.stack((ref.invariant(e,block.Cm)[0].sum(axis=1),
                       ref.invariant(k,block.Cb)[0].sum(axis=1)))/1000
    return np.stack((mid,face,exterior,interior)),energies


def save_npz(path,**arrays):
    stage=path.with_suffix('.tmp')
    with stage.open('wb') as stream:
        np.savez_compressed(stream,**arrays)
        stream.flush()
        os.fsync(stream.fileno())
    stage.replace(path)


def loc(edges,i,q,u):
    chart,side,start,stop,local=edges[i]
    return dict(chart=chart,side=side,panel=local,panel_start=float(start),panel_end=float(stop),
                source_q=float(q),material_azimuth_deg=float(np.rad2deg(u)))


def assemble(a,cases,shell,rule,sig):
    knots=np.asarray(shell._geom.data['knots'])
    cap=np.linspace(0.,R,33)
    boundaries={'shoulder':knots,'cap':cap}
    edges=[]
    starts={}
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            starts[chart,side]=len(edges)
            edges.extend((chart,side,u,v,j) for j,(u,v) in enumerate(zip(boundaries[chart][:-1],boundaries[chart][1:])))
    n=len(cases)
    shape=(n,3,4,len(edges))
    peak=np.zeros(shape)
    qhit=np.zeros(shape)
    uhit=np.zeros(shape)
    energy=np.zeros((n,2,2,len(edges)))
    final=a.out/'profile_panels.npz'
    if a.resume:
        run,att,case,_,_=a.resume.split('/')
        record=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
        require(record['script_sha256']==v1.sha(Path(__file__)),'Different meridian diagnostic')
        folder,proof=spectra.fetch_members(a,a.resume,['profile_panels.npz'],a.tmp)
        final.write_bytes((folder/'profile_panels.npz').read_bytes())
    done=0
    if final.is_file():
        with np.load(final,allow_pickle=False) as z:
            require(str(z['contract'])==sig,'Panel profile belongs to a different field or rule')
            done=int(z['completed_blocks'])
            for k,dest in (('peak',peak),('q',qhit),('u',uhit),('energy',energy)):
                val=z[k]
                require(val.shape==dest.shape and val.dtype==dest.dtype and np.isfinite(val).all(),'Invalid saved panel data')
                dest[:]=val
    total=sum((len(rule.integration(c,s)[0])+15)//16 for s in (1,-1) for c in ('shoulder','cap'))
    require(0<=done<=total==556,'Unexpected number of physical G5 blocks')
    for block,j0,sign in v1.SplitQuadrature(shell,RemainingRule(rule,done),False).blocks():
        g=block.grid
        chart='shoulder' if g.dq[0]<0 else 'cap'
        side=int(g.side[0])
        labels=np.searchsorted(boundaries[chart],g.q,side='right')-1
        require(np.all((labels>=0)&(labels<len(boundaries[chart])-1)),'Source node outside its material panel')
        indices=starts[chart,side]+labels
        for ic,(_,fields,_,_) in enumerate(cases):
            low,e0=point_fields(block,fields[0],sign)
            high,e1=point_fields(block,fields[1],sign)
            for il,vals in enumerate((e0,e1)):
                for metric,vec in enumerate(vals):
                    np.add.at(energy[ic,il,metric],indices,vec)
            for il,value in enumerate((low,high,abs(high-low))):
                for im,arr in enumerate(value):
                    angles=np.argmax(arr,axis=1)
                    maxima=arr[np.arange(len(angles)),angles]
                    for panel in np.unique(indices):
                        ids=np.flatnonzero(indices==panel)
                        k=ids[np.argmax(maxima[ids])]
                        if maxima[k]>peak[ic,il,im,panel]:
                            peak[ic,il,im,panel]=maxima[k]
                            qhit[ic,il,im,panel]=g.q[k]
                            uhit[ic,il,im,panel]=g.u[angles[k]]
        done+=1
        if done%32==0 or done==total:
            save_npz(final,contract=sig,completed_blocks=done,peak=peak,q=qhit,u=uhit,energy=energy)
    require(done==total,'Incomplete G5 source coverage')
    summaries=[]
    for ic,(case,_,records,transfer) in enumerate(cases):
        rows=[]
        for il,label in enumerate(('K49','K57','absolute_pointwise_K57_minus_K49')):
            for im,measure in enumerate(('maximum_mid_abs','maximum_both_surfaces_abs','maximum_exterior_abs','maximum_interior_abs')):
                v=peak[ic,il,im]
                idx=int(np.argmax(v))
                hotspot=loc(edges,idx,qhit[ic,il,im,idx],uhit[ic,il,im,idx])
                chart,side=edges[idx][:2]
                region=np.array([p[:2]==(chart,side) for p in edges])
                component=[]
                for f in (.95,.99):
                    allowed=region & (v>=f*v[idx])
                    lo=hi=idx
                    while lo>0 and allowed[lo-1]:
                        lo-=1
                    while hi+1<len(v) and allowed[hi+1]:
                        hi+=1
                    component.append(dict(threshold_fraction=f,panel_start=edges[lo][4],panel_stop_inclusive=edges[hi][4],
                        source_q_min=float(edges[lo][2]),source_q_max=float(edges[hi][3]),
                        matching_panels_in_same_chart_side=int(allowed.sum())))
                regions=[]
                for si in (1,-1):
                    for ch in ('shoulder','cap'):
                        ids=np.flatnonzero([p[0]==ch and p[1]==si for p in edges])
                        best=int(ids[np.argmax(v[ids])])
                        regions.append(dict(peak=float(v[best]),**loc(edges,best,qhit[ic,il,im,best],uhit[ic,il,im,best])))
                rows.append(dict(level=label,measure=measure,peak=float(v[idx]),location=hotspot,
                                 peak_component=component,maximum_in_each_chart_side=regions))
        replays=[]
        for il,stored in enumerate(records):
            calc=[float(energy[ic,il,i].sum()) for i in range(2)]
            calc.extend(float(peak[ic,il,i].max()) for i in range(4))
            want=[stored['membrane_J'],stored['bending_J'],stored['quadrature_mid_abs'],
                  max(stored['quadrature_exterior_abs'],stored['quadrature_interior_abs']),
                  stored['quadrature_exterior_abs'],stored['quadrature_interior_abs']]
            diffs=[abs(x-y)/max(abs(y),1e-30) for x,y in zip(calc,want)]
            require(max(diffs)<=1e-8,'Direct source G5 profiles disagree with archived energy or strain')
            replays.append(dict(K=(49,57)[il],order_of_values=['Um_J','Ub_J','maximum_mid_abs','maximum_both_surfaces_abs','maximum_exterior_abs','maximum_interior_abs'],
                                integrated=calc,from_signed_state=want,relative_differences=diffs))
        summaries.append(dict(name=case['name'],G5_locations=rows,replayed_aggregates=replays,
                              K49_to_K57_embedding=transfer))
    return dict(cases=summaries,artifact_only_panel_bank=dict(name=final.name,sha256=v1.sha(final),bytes=final.stat().st_size,
        dimensions=list(shape),level_order=['K49','K57','absolute_pointwise_K57_minus_K49'],side_order=[1,-1],
        chart_order=['shoulder','cap'],source_panels_per_side=[len(knots)-1,len(cap)-1],
        quantities=['maximum_mid_abs','maximum_both_surfaces_abs','maximum_exterior_abs','maximum_interior_abs']),blocks=done)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for opt in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+opt,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(v1.sha(a.plan)==a.plan_sha,'Changed K49/K57 source plans')
    plan=json.loads(a.plan.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    old=v1.FreeShell(a.cache,48,128,49,5,.6,scale=1.,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    old._geom=v1.Q151Geometry.from_cache(a.cache)
    new=nested.nested_shell(old,57)
    rule=v1.RadialRule(new._geom,5,128,32)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
        a.tmp=Path(scratch)
        cases=load_fields(a,plan,a.tmp,old,new,rule)
        sig=nested.signature(dict(plan=a.plan_sha,operator=v1.sha(Path(__file__)),rule=rule.meta))
        report=assemble(a,cases,new,rule,sig)
    report.update(schema='q151-actual-K49-K57-source-G5-meridian-hotspots-v1',contract=sig,plan_sha256=a.plan_sha,
        original_ring_q=old.grid.q[old.rings].tolist(),ring_hemispheres=old.grid.side[old.rings].tolist(),
        native_natural_C_mm=old.natural_C,radial_rule=rule.meta,scope='Frozen-field G5 location of strain and per-panel energy; no new equilibrium or displacement-space convergence claim.')
    v1.save(a.out/'meridian_hotspots.json',report)


if __name__=='__main__':
    main()
