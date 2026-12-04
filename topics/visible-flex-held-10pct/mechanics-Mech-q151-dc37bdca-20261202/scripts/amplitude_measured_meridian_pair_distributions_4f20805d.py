"""Locate membrane-energy and face-peak changes on the same material nodes of two measured fields."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import tempfile
import time
from unittest.mock import patch

import numpy as np

import amplitude_measured_meridian_pair_inputs_4f20805d as data
from q151_ritz import E, NU, forms

prior,radial,require=data.prior,data.radial,data.require
panels=prior.panels
geography=data.W1.located


def source_bins(a,model,rules,records,identity):
    bins,first=geography.source_panels(model,rules[0])
    bins2,second=geography.source_panels(model,rules[1])
    require(bins==bins2 and len(first)==len(second),'Different material bins on even and odd grids')
    work=[(i,z) for i,items in enumerate((first,second)) for z in items]
    n=len(bins); nc=len(records)
    payload=dict(energy=np.zeros((2,nc,4,2,n)),peak=np.zeros((2,nc,12,n)),
                 q=np.zeros((2,nc,12,n)),u=np.zeros((2,nc,12,n)))
    file=a.out/'measured_parent_child_panels.npz'
    cursor=0
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        original=a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json'
        m=json.loads(original.read_bytes())
        require(m['script_sha256']==radial.sha(Path(__file__)) and
                m['job']['args'][m['job']['args'].index('--plan-sha')+1]==a.plan_sha,'Different material reader on resume')
        if file.name in m['outputs']:
            loc,_=data.archives.fetch_members(a,a.resume,[file.name],a.tmp)
            file.write_bytes((loc/file.name).read_bytes())
    if file.is_file():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['identity'])==identity,'Different paired physical fields')
            cursor=int(z['done'])
            for k,v in payload.items():
                require(z[k].shape==v.shape and np.isfinite(z[k]).all(),'Invalid diagnostic cursor')
                v[:]=z[k]
    require(0<=cursor<=len(work),'Invalid block count')
    begin=cursor
    for step,(half,(side,chart,sl,ids)) in enumerate(work[cursor:],cursor+1):
        piece=geography.solved.finish.ChartBlock(rules[half],chart,side,sl)
        (block,_,orientation),=radial.SplitQuadrature(model,piece,False).blocks()
        q,_,u,_=piece.integration(chart,side)
        for j,record in enumerate(records.values()):
            h=record['h']
            block.h=h
            block.Cm=E*h/(2*(1-NU**2));block.Cb=E*h**3/(24*(1-NU**2))
            (p0,e0),(p1,e1)=[panels.local_values(block,block.jets(x),orientation) for x in record['xs']]
            delta=e1-e0
            for level,values in enumerate((e0,e1,np.maximum(0.,delta),np.minimum(0.,delta))):
                for c,rows in enumerate(values.sum(axis=2)):
                    np.add.at(payload['energy'][half,j,level,c],ids,rows)
            panels.record_peaks(np.concatenate((p0,p1,abs(p1-p0))),ids,q,u,payload['peak'][half,j],
                                payload['q'][half,j],payload['u'][half,j])
        if step%16==0 or step==len(work) or time.monotonic()>=a.deadline:
            panels.profiles.save_npz(file,identity=identity,done=step,**payload)
            if step<len(work) and time.monotonic()>=a.deadline:raise TimeoutError('Saved material panel prefix')
    return bins,payload,dict(total_source_blocks=len(work),resumed_from=begin,arrays=file.name,arrays_sha256=radial.sha(file))


def peak_traces(model,record,nt):
    u=2*np.pi*np.arange(nt)/nt
    out=[]
    for side in (1,-1):
        r=model.rings[model.grid.side[model.rings]==side]
        require(len(r)==1,'Incorrect control ring')
        q=np.array([0.,model.grid.q[r[0]]])
        view=model.sample('shoulder',q,u,side)
        aa,bb,_,jac=forms(view.grid.y0)
        require(np.min(jac)>0,'Singular material coordinates at the shoulder traces')
        for level,x in zip(record['levels'],record['xs'],strict=True):
            vals,_=prior.surfaces.data_for(view,x,-side,(np.asarray(aa),np.asarray(bb)),record['h'])
            for index,qq in enumerate(q):
                row={key:dict(value=float(np.max(v[index])),azimuth_deg=float(np.rad2deg(u[np.argmax(v[index])])))
                     for key,v in vals.items()}
                out.append(dict(level=level,side=side,q=float(qq),trace=('equator','control_ring')[index],peaks=row))
    return out


def values(doc):
    return [doc['membrane_J'],doc['bending_J'],doc['quadrature_mid_abs'],
            max(doc['quadrature_exterior_abs'],doc['quadrature_interior_abs']),
            doc['quadrature_exterior_abs'],doc['quadrature_interior_abs']]


def describe(model,bins,data,records,rules):
    chart=np.array([row[1] for row in bins]);hi=np.array([row[3] for row in bins])
    cases={}
    for j,(name,r) in enumerate(records.items()):
        es=data['energy'][:,j]
        pk=data['peak'][:,j]
        even=es[0]; both=es.mean(axis=0)
        union=pk.max(axis=0);use=pk[1]>pk[0]
        q=np.where(use,data['q'][1,j],data['q'][0,j]);u=np.where(use,data['u'][1,j],data['u'][0,j])
        replay={};extremes={};changes={}
        def where(i):
            side,label,l,h=bins[i]
            return dict(side=side,chart=label,q_span=[l,h])
        for k,label in enumerate((*r['levels'],'absolute_pointwise_change')):
            if k<2:
                a=[*even[k].sum(axis=1),*pk[0,4*k:4*k+4].max(axis=1)]
                b=[*both[k].sum(axis=1),*union[4*k:4*k+4].max(axis=1)]
                replay[label]=dict(even=prior.replay(a,values(r['even'][k])),combined=prior.replay(b,values(r['combined'][k])))
            extremes[label]={}
            for c,key in enumerate(panels.SURF):
                m=4*k+c; idx=int(np.argmax(union[m]))
                extremes[label][key]=dict(**where(idx),value=float(union[m,idx]),q=float(q[m,idx]),
                                           azimuth_deg=float(np.rad2deg(u[m,idx])))
        for c,label in enumerate(('membrane','bending')):
            pos=both[2,c];neg=both[3,c];mag=pos-neg
            require(np.allclose(both[1,c]-both[0,c],pos+neg,rtol=2e-9,atol=1e-16),'Per-panel energy balance failed')
            charts={}
            for segment in ('shoulder','cap'):
                ids=np.flatnonzero(chart==segment)
                edges,group=np.unique(hi[ids],return_inverse=True)
                mass=np.bincount(group,weights=mag[ids]);cum=np.cumsum(mass)
                qfrac={str(x):float(edges[min(np.searchsorted(cum,x*cum[-1]),len(edges)-1)])
                       for x in (.1,.5,.8,.9,.95)} if cum[-1]>0 else {}
                charts[segment]=dict(absolute_change_J=float(mag[ids].sum()),net_change_J=float((pos[ids]+neg[ids]).sum()),
                                     q_fractions_of_own_absolute_change=qfrac)
            largest=[dict(**where(i),positive_change_J=float(pos[i]),negative_change_J=float(neg[i]),
                    share=float(mag[i]/mag.sum()) if mag.sum() else None) for i in np.argsort(-mag)[:8]]
            changes[label]=dict(chart=charts,largest_material_panels=largest,absolute_change_J=float(mag.sum()))
        cases[name]=dict(h_mm=r['h'],control=r['row'],spaces=list(r['levels']),states=r['source'],
            embedded_parent_sha256=r['embedded'],signed_readback=replay,peaks=extremes,
            energy_redistribution=changes,exact_shoulder_traces=peak_traces(model,r,2*len(rules[0].u)))
    return cases


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','out','grid-dir','plan'):
        parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True);parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=260.)
    a=parser.parse_args();a.deadline=time.monotonic()+60*a.minutes
    p=prior.signed(a.base,str(a.plan),a.plan_sha)
    require(all(radial.sha(a.base/name)==v for name,v in p['sources'].items()),'Different material or panel source')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            a.tmp=Path(temp)
            if p['type']=='phase5_W1':
                class TableFactory:
                    def __new__(cls,*args,**kwargs):
                        proof=json.loads((a.out/'native_material_environment.json').read_bytes())
                        return data.native.signed_table_class(proof,a.out)(*args,**kwargs)
                with patch.object(data.native.production,'MaterialTable',TableFactory):
                    model,rules,cases=data.w1_fields(a,p,a.tmp)
            else:
                require(p['type']=='measured_broad_H010','Unknown physical state family')
                model,rules,cases=data.broad_fields(a,p,a.tmp)
            sig=data.nested.signature(dict(plan=a.plan_sha,rules=[r.meta for r in rules],
                                      states={k:v['source'] for k,v in cases.items()},entry=radial.sha(Path(__file__))))
            layout,panel_data,proof=source_bins(a,model,rules,cases,sig)
            result=describe(model,layout,panel_data,cases,rules)
            radial.save(a.out/'measured_meridian_pairs.json',dict(contract=sig,cases=result,source_archive=p['source'],
                  new_equilibria=0,new_natural_or_deformed_matrices=0,actual_source_rules=[r.meta for r in rules],
                  material_panels=proof,per_panel_units='J',angular_order=['even','odd'],
                  nearby_resolution_scope='Field-to-field differences at the sampled material nodes and two physical traces.'))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(kind='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(kind=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
