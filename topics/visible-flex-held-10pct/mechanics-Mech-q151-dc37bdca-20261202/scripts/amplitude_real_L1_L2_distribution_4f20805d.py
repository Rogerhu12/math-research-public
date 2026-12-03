"""Resolve the signed energy redistribution and the local-support displacement of three physical L1/L2 pairs."""
import argparse
import json
import tempfile
import time
from pathlib import Path

import numpy as np

import amplitude_G5_meridian_profiles_4f20805d as profiles
import amplitude_real_L1_to_L2_three_anchors_4f20805d as equilibrium
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
from amplitude_radial_profile_4f20805d import RemainingRule
from q151_ritz import R

require=equilibrium.require
SURF=('middle','both_faces','exterior','interior')
JETS=('position','dq','du','dqq','dqu','duu')


def fields(a,request,tmp):
    f=a.base/request['L2_plan']
    require(radial.sha(f)==request['L2_plan_sha256'],'Different signed L1-to-L2 hierarchy')
    plan=json.loads(f.read_bytes())
    original=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    original._geom=radial.Q151Geometry.from_cache(a.cache)
    old=equilibrium.mer.build(original,plan['parent_knots'])
    model,change=equilibrium.deeper.build(old,np.asarray(plan['target_extra_positive_q']))
    base=equilibrium.fields(a,tmp,plan,old)
    received=a.base/request['L2_received']
    require(radial.sha(received)==request['L2_received_sha256'],'Different L2 reception')
    receipt=json.loads(received.read_bytes())
    names=['local_summary.json']
    for case in base:
        c=receipt['states'][case['name']]
        names.extend([case['name']+'_local_result.json',c['corrected']['member']])
    folder,proof=spectra.fetch_members(a,request['L2_source'],names,tmp)
    require(proof['receipt_sha256']==receipt['receipt_sha256'] and
            proof['members']['local_summary.json']==receipt['summary_sha256'],'Different official L2 producing run')
    summary=json.loads((folder/'local_summary.json').read_bytes())
    require(summary['source_plan_sha256']==request['L2_plan_sha256'] and summary['contract']==receipt['contract'],
            'Different L2 space or signed source')
    cases=[]
    for case in base:
        name=case['name']
        entry=receipt['states'][name]
        point=summary['states'][name]
        state=entry['corrected']
        require(state==point['corrected'] and point['source_x_sha256']==radial.digest(case['x']) and
                point['original_G3_G5'] and point['both_reference_gradient_gates'] and
                proof['members'][point['small_result']]==entry['output_sha256']==point['sha256'] and
                proof['members'][state['member']]==state['npz_sha256'],'Different actual L2 field or missing original L1 parent')
        doc=json.loads((folder/point['small_result']).read_bytes())
        x2=nested.checked_x(folder/state['member'],state['x_sha256'],state['contract'])
        x1=np.zeros(model.size)
        x1[model.parent_indices]=case['x']
        require(doc['embedding']['old_dimension']==old.size and doc['embedding']['new_dimension']==model.size
            and doc['embedding']['signed_meridian_edges']==model.local_edges
            and radial.digest(x1)==doc['embedding']['embedded_x_sha256'] and
            radial.digest(model.parent_indices)==doc['embedding']['parent_index_sha256'] and
            np.max(abs(model.gauge@x2))<1e-8,'Different local basis or bounded body frame')
        off,A=model.projected_equator(np.deg2rad(case['row']['degree']))
        require(np.max(abs(off+A@x2-[doc['G5']['C_mm'],doc['G5']['S_mm']]))<1e-8,'Different actual material constraints')
        added=x2-x1
        added[model.parent_indices]=0.
        cases.append(dict(name=name,x1=x1,x2=x2,new=added,old_record=case['original']['fine'],new_record=doc['G5'],
            parent_x=case['source']['field']['x_sha256'],new_x=state['x_sha256'],source_L1=case['source']['field'],source_L2=state))
    return model,cases,change,proof


def local_values(block,y,sign):
    _,j,e,k=block.forms_at(y)
    require(np.isfinite(j).all() and np.min(j)>0,'Degenerate physical surface')
    mid=profiles.strain_abs(block.s,e)
    outer=profiles.strain_abs(block.s,e-sign*block.h*k/2)
    inner=profiles.strain_abs(block.s,e+sign*block.h*k/2)
    energy=np.stack((block.s.invariant(e,block.Cm)[0],block.s.invariant(k,block.Cb)[0]))/1000.
    return np.stack((mid,np.maximum(outer,inner),outer,inner)),energy


def record_peaks(values,indices,q,u,peak,qhit,uhit):
    # These are sampled peaks on the actual material fiber, including their sign-independent quantity.
    angle=np.argmax(values,axis=2)
    maxima=np.take_along_axis(values,angle[:,:,None],axis=2)[:,:,0]
    for idx in np.unique(indices):
        pick=np.flatnonzero(indices==idx)
        j=pick[np.argmax(maxima[:,pick],axis=1)]
        row=np.arange(len(j))
        vv=maxima[row,j]
        mask=vv>peak[:,idx]
        peak[mask,idx]=vv[mask]
        qhit[mask,idx]=q[j[mask]]
        uhit[mask,idx]=u[angle[row[mask],j[mask]]]


def assemble(a,model,cases,rule,boundaries,sig):
    size=sum(len(e)-1 for e in boundaries.values())
    starts={(ch,side):hemi*size+(0 if ch=='shoulder' else len(boundaries['shoulder'])-1)
            for hemi,side in enumerate((1,-1)) for ch in ('shoulder','cap')}
    n=2*size
    # Energy arrays hold both actual energies and the positive/negative pointwise
    # L2-L1 components before summation over the azimuth or material panels.
    energy=np.zeros((3,4,2,n))
    # Quantities 0..11 are the four physical peaks on L1, L2 and their pointwise gap.
    # 12..29 are six jet norms per total change, new-column part and retained-column part.
    peak=np.zeros((3,30,n))
    pq=np.zeros_like(peak)
    pu=np.zeros_like(peak)
    f=a.out/'source_panel_differences.npz'
    if a.resume:
        m=json.loads((a.base/'results/runs'/a.resume.split('/')[0]/('extension-'+a.resume.split('/')[1]+'-'+a.resume.split('/')[2])/'run.json').read_bytes())
        require(m['script_sha256']==radial.sha(Path(__file__)),'Different previous local-response diagnostic')
        folder,_=spectra.fetch_members(a,a.resume,[f.name],a.tmp)
        f.write_bytes((folder/f.name).read_bytes())
    done=0
    if f.exists():
        with np.load(f,allow_pickle=False) as z:
            require(str(z['contract'])==sig,'Different saved fields or material support')
            done=int(z['completed'])
            for key,array in [('energy',energy),('peak',peak),('q',pq),('u',pu)]:
                val=z[key]
                require(val.shape==array.shape and np.isfinite(val).all(),'Bad panel accumulator')
                array[:]=val
    require(0<=done<=556,'Invalid saved G5 coverage')
    def save():
        profiles.save_npz(f,contract=sig,completed=done,energy=energy,peak=peak,q=pq,u=pu)
    for block,j0,sign in radial.SplitQuadrature(model,RemainingRule(rule,done),False).blocks():
        if time.monotonic()>=a.deadline:
            save()
            raise TimeoutError('Stopped at a signed source tile boundary')
        g=block.grid
        ch='shoulder' if g.dq[0]<0 else 'cap'
        side=int(g.side[0])
        idx=starts[ch,side]+np.searchsorted(boundaries[ch],g.q,side='right')-1
        for ic,case in enumerate(cases):
            y1=block.jets(case['x1'])
            y2=block.jets(case['x2'])
            peaks1,e1=local_values(block,y1,sign)
            peaks2,e2=local_values(block,y2,sign)
            delta=e2-e1
            for j,vec in enumerate((e1,e2,np.maximum(0.,delta),np.minimum(0.,delta))):
                for k in range(2):
                    np.add.at(energy[ic,j,k],idx,vec[k].sum(axis=1))
            total=y2-y1
            new=block.basis.apply(case['new'])
            jets=[np.linalg.norm(v,axis=-1) for v in (total,new,total-new)]
            quantities=np.concatenate((peaks1,peaks2,abs(peaks2-peaks1),*jets))
            record_peaks(quantities,idx,g.q,g.u,peak[ic],pq[ic],pu[ic])
        done+=1
        if done%32==0 or done==556:
            save()
    require(done==556,'Full material panel coverage missing')
    return energy,peak,pq,pu,f


def boundary_trace(model,case,knots,edge):
    k=int(np.searchsorted(knots,edge))
    require(knots[k]==edge and 0<k<len(knots)-1,'Compact support is not an original knot')
    u=np.arange(128)*2*np.pi/128
    q0=radial.gauss(knots[k-1:k+2],5)[0]
    q=np.unique(np.r_[knots[k-1:k+2],q0])
    data=[]
    for side in (1,-1):
        v=model.sample('shoulder',q,u,side)
        change=v.basis.apply(case['x2']-case['x1'])
        added=v.basis.apply(case['new'])
        groups=[np.linalg.norm(t,axis=-1).max(axis=2) for t in (change,added,change-added)]
        data.append(dict(side=side,q=q.tolist(),component_order=list(JETS),
            max_over_azimuth={label:a.T.tolist() for label,a in zip(('total','added','retained'),groups)}))
    return data


def summary(model,cases,boundaries,panels,sig):
    en,peaks,pq,pu,f=panels
    rows=[]
    ch,sd,starts,ends=[],[],[],[]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ee=boundaries[chart]
            ch.extend([chart]*(len(ee)-1))
            sd.extend([side]*(len(ee)-1))
            starts.extend(ee[:-1])
            ends.extend(ee[1:])
    ch,sd,starts,ends=map(np.asarray,(ch,sd,starts,ends))
    edge=float(max(model.local_edges))
    inner=float(max(model.parent.local_edges))
    group={'shoulder_inside_L1':(ch=='shoulder')&(ends<=inner),
           'new_outer_shoulder_L2':(ch=='shoulder')&(starts>=inner)&(ends<=edge),
           'shoulder_outside_all_local_support':(ch=='shoulder')&(starts>=edge),'entire_cap':ch=='cap'}
    require(np.array_equal(sum(m.astype(int) for m in group.values()),np.ones(len(ch))),'Support bands do not partition the domain')
    for ic,case in enumerate(cases):
        checks=[]
        for level,ref in enumerate((case['old_record'],case['new_record'])):
            a=[*en[ic,level].sum(axis=1),*peaks[ic,4*level:4*level+4].max(axis=1)]
            b=[ref['membrane_J'],ref['bending_J'],ref['quadrature_mid_abs'],max(ref['quadrature_exterior_abs'],ref['quadrature_interior_abs']),
               ref['quadrature_exterior_abs'],ref['quadrature_interior_abs']]
            gap=np.max(abs(np.asarray(a)-b)/np.maximum(abs(np.asarray(b)),1e-30))
            require(gap<=1e-8,'Signed source energy or peak did not replay')
            checks.append(dict(level=('L1','L2')[level],order=['Um_J','Ub_J',*SURF],recalculated=np.asarray(a).tolist(),
                               maximum_relative_error=float(gap)))
        changes={}
        absolute=en[ic,2,0]-en[ic,3,0]
        total=float(absolute.sum())
        for name,m in group.items():
            changes[name]={}
            for j,prop in enumerate(('membrane','bending')):
                a,b,pos,neg=en[ic,:,j][:,m].sum(axis=1)
                require(abs((b-a)-(pos+neg))<=1e-12*max(1.,a,b),'Energy redistribution did not close')
                changes[name][prop]=dict(L1_J=float(a),L2_J=float(b),signed_L2_minus_L1_J=float(b-a),
                    positive_J=float(pos),negative_J=float(neg),absolute_pointwise_change_J=float(pos-neg))
            changes[name]['fraction_of_total_absolute_membrane_change']=float(absolute[m].sum()/total) if total else None
            changes[name]['jet_maxima']={label:peaks[ic,12+j*6:18+j*6][:,m].max(axis=1).tolist()
                                         for j,label in enumerate(('total','added','retained'))}
        ids=np.argsort(-absolute)[:8]
        concentrated=[dict(chart=ch[i].item(),side=int(sd[i]),q_span=[float(starts[i]),float(ends[i])],
            signed_membrane_J=float(en[ic,1,0,i]-en[ic,0,0,i]),absolute_membrane_J=float(absolute[i])) for i in ids]
        shoulder=(ch=='shoulder')
        physical=[]
        for fraction in (.50,.90,.95):
            unique=np.unique(ends[shoulder])
            shelltotal=absolute[shoulder].sum()
            acc=np.add.reduceat(absolute[shoulder][np.argsort(ends[shoulder])],np.arange(0,2*len(unique),2)).cumsum()
            i=int(np.searchsorted(acc,fraction*shelltotal))
            physical.append(dict(fraction_of_shoulder_absolute_membrane_change=fraction,q_through=float(unique[min(i,len(unique)-1)])))
        samepoint={}
        for block_of_four,name in enumerate(('L1','L2','absolute_pointwise_difference')):
            samepoint[name]={}
            for k,measure in enumerate(SURF):
                j=block_of_four*4+k
                i=int(np.argmax(peaks[ic,j]))
                samepoint[name][measure]=dict(value=float(peaks[ic,j,i]),chart=ch[i].item(),side=int(sd[i]),
                    q=float(pq[ic,j,i]),azimuth_deg=float(np.rad2deg(pu[ic,j,i])),
                    signed_shoulder_distance_from_outer_edge=(float(pq[ic,j,i]-edge) if ch[i]=='shoulder' else None))
        rows.append(dict(case=case['name'],source_L1=case['source_L1'],source_L2=case['source_L2'],
            aggregate_replays=checks,changes_by_support=changes,largest_absolute_membrane_change_panels=concentrated,
            cumulative_shoulder_change=physical,peak_location=samepoint,
            boundary_trace=boundary_trace(model,case,boundaries['shoulder'],edge)))
    return dict(schema='q151-H060-real-L1-L2-shoulder-distribution-v1',contract=sig,complete=True,
        coverage_G5_blocks=556,source_panel_archive_sha256=radial.sha(f),source_panel_archive_file=f.name,
        L1_outer_support_q=inner,L2_outer_support_q=edge,six_material_jet_order=list(JETS),
        raw_panel_layout=dict(energy=['L1','L2','positive_pointwise_L2_minus_L1','negative_pointwise_L2_minus_L1'],
            peak=['L1_strains','L2_strains','absolute_pointwise_strain_change','total_six_jet_norms',
                  'added_six_jet_norms','retained_six_jet_norms'],panel_order=['plus_shoulder','plus_cap','minus_shoulder','minus_cap']),
        # New-column and retained-column pieces are coefficient decompositions
        # of a single physical displacement difference. Their sum is exactly the total.
        cases=rows,number_of_new_equilibria=0,number_of_full_Hessian_assemblies=0,
        scope='The new and retained coordinate components describe the same physical displacement difference in this signed hierarchical basis. Neither isolated component is a separately equilibrated shell. Per-panel energies include quadrature weights; q is the source chart coordinate.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','request'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--resume')
    p.add_argument('--minutes',type=float,default=230.)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Different source request or budget')
    request=json.loads(a.request.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            a.tmp=Path(tmp)
            model,cases,basis,proof=fields(a,request,a.tmp)
            rule=radial.RadialRule(model._geom,5,128,32)
            boundaries={'shoulder':np.asarray(model._geom.data['knots']),'cap':np.linspace(0.,R,33)}
            sig=nested.signature(dict(request=a.request_sha,operator=radial.sha(Path(__file__)),proof=proof,
                                    hierarchy=basis,axes=rule.meta,coordinates=[c['new_x'] for c in cases]))
            arrays=assemble(a,model,cases,rule,boundaries,sig)
            result=summary(model,cases,boundaries,arrays,sig)
            # Keep the 13-latitude boundary traces separate from the short domain overview.
            for r in result['cases']:
                traces=r.pop('boundary_trace')
                fp=a.out/(r['case']+'_L2_edge_traces.json')
                radial.save(fp,traces)
                r['edge_trace_file']=fp.name
                r['edge_trace_sha256']=radial.sha(fp)
            radial.save(a.out/'L1_L2_energy_redistribution.json',result)
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
