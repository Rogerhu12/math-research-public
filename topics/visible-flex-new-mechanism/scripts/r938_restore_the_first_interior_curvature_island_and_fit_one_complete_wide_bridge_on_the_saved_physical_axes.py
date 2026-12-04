"""Restore the unresolved elliptic chamber and fit a fully evaluated Cartesian bridge from the actual returned data."""
import argparse
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_continue_the_two_moving_mirrors_with_a_nonpositive_entrance_and_a_resolved_elliptic_budget as update
import r938_resolve_every_possible_positive_curvature_interval_in_the_actual_arclengths_of_two_changed_mirrors as isle
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as body
import r938_fit_the_actual_off_axis_wide_annulus_without_changing_its_two_registered_rims_or_mirror_jets as fit
prior=update.prior;old=prior.old;plain=prior.plain


def read(folder,rec,copy=False):
    f=folder/rec['name']
    if old.digest(f)!={k:rec[k] for k in ('name','bytes','sha256')}:raise ValueError('Different paid member '+str(f))
    if copy:
        with np.load(f,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
    return json.loads(f.read_bytes())


def interval_sites(signature):
    ans=[]
    for lo,hi,label,a,b in signature['partition']:
        if label=='nonpositive K':continue
        # At a transition the definite operators approach a one-sided limit.
        # Keep both physical endpoints and approach them from inside the actual band.
        width=hi-lo
        ans.extend(lo+width*x for x in [0.,.0001,.01,.12,.32,.5,.68,.88,.99,.9999,1.])
    return np.unique(np.clip(ans,0,1))


def hard_ports(rims,shape,B):
    out=[]
    for j,(X,t,u,a,b,c) in enumerate(rims):
        N=np.cross(u,t);N/=np.linalg.norm(N,axis=1)[:,None]
        G=np.stack((np.sum(t*t,axis=1),np.sum(t*u,axis=1),np.sum(u*u,axis=1)))
        h=np.stack((np.sum(N*a,axis=1),np.sum(N*b,axis=1),np.sum(N*c,axis=1)))
        d=G[0]*G[2]-G[1]**2;sm=(G[2]*h[0]+G[0]*h[2]-2*G[1]*h[1])/d
        prod=(h[0]*h[2]-h[1]**2)/d;dif=np.sqrt(np.maximum(sm**2-4*prod,0))
        idx=0 if j==0 else -1;sg=[int(np.sign(m['curvature'][idx])) for m in shape['meridians']]
        k= -shape['physical'][idx,2]/shape['physical'][idx,0]
        n=h[0]/G[0]
        out.append(dict(K_profile=float(k),signed_meridian_axis=sg,n_range=[float(n.min()),float(n.max())],
            Gauss_range=[float(prod.min()),float(prod.max())],kappa=float(np.max((abs(sm)+dif)/2)),budget=B,
            same_finite_rim_sign_at_every_label=bool(k<=0 or min(sg)>0 and n.min()>0 or max(sg)<0 and n.max()<0),
            angular_axis_values=[float(n[0]),float(n[len(n)//4])]))
    return out


def actual_mirrors(surface,params,model,y,z,grid,hard,rims,B,x):
    # Query the mathematical mirror inputs at exactly the same normalized physical
    # labels as the actual tensor map. A second quadrature measures the radius
    # integral independently of the map's own quintic reference.
    model.extra_points=x;g=model.prepare(y,grid);s=model.state(g,z)
    a=g['normalized_stations'];idx=np.array([np.argmin(abs(a-f)) for f in x])
    if max(abs(a[idx]-x))>2e-11:raise ValueError('Unmatched independent axis labels')
    p,v,acc=s['physical'][idx].T
    prop=np.stack([surface.ref(x,nu=i)/surface.L**i for i in range(3)],axis=1)
    data,_=surface.jets(x,np.array([0.,np.pi/2]),params)
    A,T,U,H,SU,UU=data
    graph={'D':A[:,1]-A[:,0]};ft=[];ns=[];es=[];cur=[];fcur=[];angs=[];lengths=[]
    gaps=[];dirsign=[];arc=[];orth=[]
    for i in (0,1):
        def lift(q):
            res=np.zeros((len(q),3));res[:,i]=q[:,0];res[:,2]=q[:,1];return res
        source=s['meridians'][i];m=s['meridians'][1-i]
        P=lift(source['position'][idx]);ts=lift(source['tangent'][idx]);no=lift(source['normal'][idx])
        ea=np.zeros_like(ts);ea[:,1-i]=1 if i==0 else -1
        fi=source['curvature'][idx];fm=m['curvature'][idx];zz=s['z_on_nodes'][idx]
        ref=np.stack((P,ts,p[:,None]*ea,fi[:,None]*no,v[:,None]*ea,
                     -p[:,None]*(v[:,None]*ts+(zz*fm)[:,None]*no)))
        errors=np.linalg.norm(data[:,:,i]-ref,axis=-1)
        gaps.append([dict(maximum=float(row.max()),fraction=float(x[row.argmax()])) for row in errors])
        speed=np.linalg.norm(T[:,i],axis=1);us=np.linalg.norm(U[:,i],axis=1)
        if min(speed.min(),us.min())<=1e-11:raise ValueError('An actual mirror column collapsed')
        tt=T[:,i]/speed[:,None];ee=U[:,i]/us[:,None]
        nn=np.cross(ee,tt);size=np.linalg.norm(nn,axis=1)
        if size.min()<=1e-11:raise ValueError('An actual mirror tangent plane collapsed')
        nn/=size[:,None];ft.append(tt);ns.append(nn);es.append(ee)
        cur.append(np.sum(nn*H[:,i],axis=1)/speed**2);fcur.append(np.sum(nn*UU[:,i],axis=1)/us**2)
        an=np.unwrap(np.arctan2(tt[:,i],tt[:,2]))+np.pi/2
        an-=2*np.pi*np.rint(an[-1]/(2*np.pi));angs.append(an)
        l=np.r_[0.,np.cumsum(np.diff(x)*surface.L*(speed[:-1]+speed[1:])/2.)]
        lengths.append(float(l[-1]));arc.append(float(np.max(abs(l-x*surface.L))))
        dirsign.append(float(np.min(np.sum(ee*ea,axis=1))))
        orth.append(float(np.max(abs(np.sum(ee*tt,axis=1)))))
    a0,b0=angs;ad=(a0-b0)/2;am=(a0+b0)/2
    graph.update(tangents=ft,normals=ns,quaternion=np.column_stack((np.cos(ad),-np.sin(am),np.sin(ad),-np.cos(am)))/np.sqrt(2),
                frames=[np.stack((e,t,n),axis=2) for e,t,n in zip(es,ft,ns,strict=True)])
    P,V,dd=prop.T;positive=dd<0.;same=cur[0]*cur[1]>0
    az=np.sign(cur[0])*(B*P-dd/B)/2;rad=(B*P+dd/B)/2
    common=P[:,None]*(ft[1]-ft[0])-V[:,None]*graph['D']
    DN=ns[1]-ns[0]
    rr=dict(quarter_chord=np.linalg.norm(graph['D'],axis=1)/(.5*np.pi*P)-1,
            actual_K_sign_mismatch=np.where(positive&~same,-dd/(P*B**2),-1.),
            actual_transverse_curvature=np.maximum(abs(fcur[0]),abs(fcur[1]))/B-1.)
    rr['general_two_column']=(prior.space.two_columns(((P+dd/B**2)/2)[:,None]*DN,common)-.5*np.pi*P*rad)/(.5*np.pi*P)
    rr['positive_two_column']=np.where(positive&same,(prior.space.two_columns(P[:,None]*DN+az[:,None]*graph['D'],common)-.5*np.pi*P*rad)/(.5*np.pi*P),-1.)
    valid_lift=min(dirsign)>.99 and max(orth)<.01
    for name,h,beta in [('general',np.zeros_like(P),B*P),('positive',az,rad)]:
        vals=prior.space.both_signed(graph,prop,h,beta)
        for tag,val in vals.items():
            if tag=='signed_spin' and not valid_lift:continue
            rr[name+'_'+tag]=np.where(positive&same,val,-1.) if name=='positive' else val
    summaries={k:dict(maximum=float(vals.max()),fraction=float(x[vals.argmax()])) for k,vals in rr.items()}
    return dict(original_bezier_and_integral_vs_actual_six_jets=gaps,order=['X','Xs','Xu','Xss','Xsu','Xuu'],
       actual_quarter_reference_test=summaries,each_actual_arclength_quadrature=lengths,integral_meridian_reference_length=float(surface.L),
       maximum_actual_arc_station_difference=arc,minimum_signed_angular_alignments=dirsign,
       tangent_frame_projection=orth,shared_Spin_branch_is_numerical=valid_lift,
       quintic_p_v_acc_vs_original_integral=np.max(abs(prop-s['physical'][idx]),axis=0).tolist(),
       scope='The four-column and direction tests use both actual tensor-map endpoints and normalized material directions, tested against its own fixed unit-meridian reference. The new actual curves can differ in physical speed or total length; the six observed errors and integral comparisons are recorded separately. The unwrapped angular lift here is sampled on those curves.')


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',previous_64_lines_repeated=0,previous_geometry_masters=0,
        new_curves=[],whole_body=[],new_curve_masters=0,new_curve_candidates=0,new_surface_directions=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def npz(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);return old.digest(p)
    save()
    try:
        _,_,E,hard,ancient,bd=old.inputs(cfg,args.input)
        m0=cfg['moved'];od=read(args.input/'moved',m0['summary'])
        base=read(args.input/'moved',m0['states'][-1],True)
        roots=[v['root'] for v in od['layers'][-1]['canonical_formula_quadrature']['roots']]
        p0=prior.chamber.ChangingPair(base['controls'],base['parameters'],roots,base['ray_sign'],E,cfg['chamber'])
        pi=cfg['chamber_parent'];paid=read(args.input/'chamber_parent',pi['summary'])
        src=read(args.input/'chamber_parent',pi['field'],True)
        if paid['held'][-1]['corrected_on_this_rule']['file']!=pi['field'] or paid['new_stage_line_candidates']!=64:
            raise ValueError('The first interior elliptic witness has a different source')
        held=paid['held'][-1]['corrected_on_this_rule']['actual']['families']['positive_joint_frame_chord']
        if held['index']!=1 or held['maximum']<1.49:raise ValueError('Expected the actual first elliptic island')
        with np.load(args.input/'hard'/cfg['hard']['field']['name'],allow_pickle=False) as f:
            rims=np.stack((f['hard_left'],f['hard_right_rotated']))
        opt={**cfg['chamber'],**cfg['resolved']}
        def signature(C,W,Q,gate,level):
            return isle.audit(C,W,Q,src['radial_knots'],opt['sign_scale'],gate,*level,negative_blend=opt['negative_curvature_blend'] if gate[0]>0 else 0.)
        former=signature(src['controls'],src['W'],src['Q'],[-2.,-1.],opt['initial_enclosure'])
        doc['original_signature']=former;save()
        x=1./(len(src['physical'])-1);component=None;open_group=[]
        for row in former['partition']+[[1.,1.,'nonpositive K','','']]:
            if row[2]!='nonpositive K':open_group.append(row);continue
            if open_group and open_group[0][0]<=x<=open_group[-1][1]:
                component=[open_group[0][0],open_group[-1][1]]
            open_group=[]
        if component is None:raise ValueError('The previous first positive node is outside all certified possible components')
        left=max(opt['minimum_gate'][0],component[1]+opt['gate_guard'])
        right=max(opt['minimum_gate'][1],left+opt['gate_transition'])
        if right>=.5:raise ValueError('The complete first component is too wide for the specified local release')
        gate=[left,right];model=update.Released(p0,src['geometry'],gate,opt);y=np.zeros(model.ng)
        z=src['interior_fields'].copy()
        rims3=[r[:3] for r in rims];held_grid=opt['candidate_grid'];fine_stage=update.Restoration(model,hard,rims3,opt,held_grid,opt['candidate_rim_stride'])
        model.extra_points=[];g=fine_stage.geometry(y)
        gap=max(np.max(abs(update.plane.elevate(c,model.degree)-v)) for c,v in zip(src['controls'],g['controls'],strict=True))
        if gap>1e-8:raise ValueError('The higher-order curve coordinates did not restore the frozen curve')
        exactz,proj=model.moment_projection(g,z)
        if exactz is None:exactz,proj=model.moment_projection(g,z,relax=True)
        if exactz is None:raise ValueError('Could not initialize the two moment equations after the elliptic change')
        doc.update(released_curve_source=pi['field'],geometry_replay=float(gap),former_first_component=component,
                   normalized_true_arc_gate=gate,initial_moments=proj,source_boundary=bd);save();z=exactz
        def candidate(y,z,level,repair=True):
            # First obtain the physical coordinates and weights, then locate every possible sign
            # component of this candidate's finite dyadic curves independently of the training mesh.
            model.extra_points=[]
            g=fine_stage.geometry(y);s=model.state(g,z)
            mark=signature(g['controls'],s['W'],s['Q'],gate,level)
            model.extra_points=interval_sites(mark)
            g=fine_stage.geometry(y)
            if repair:
                cs,pr=model.moment_projection(g,z)
                if cs is None:return None
                z=cs
                # The moment correction can move a zero. Reclassify the corrected field, freeze it,
                # and include one-sided evaluations of every remaining possible component.
                s=model.state(g,z);mark=signature(g['controls'],s['W'],s['Q'],gate,level)
                model.extra_points=interval_sites(mark);g=fine_stage.geometry(y)
            s,rr,det=fine_stage.evaluate(g,z)
            return z,g,s,rr,det,mark
        initial=candidate(y,z,opt['candidate_enclosure'])
        if initial is None:raise ValueError('The nonuniform seed had no nonnegative two-moment projection')
        z,g,s,rr,det,marks=initial;doc['initial_candidate']=update.report(rr,det);save()
        for k,st in enumerate(opt['work_stages']):
            for i,trust in enumerate(st['trust']):
                model.extra_points=interval_sites(marks)
                op=update.Restoration(model,hard,rims3,opt,st['grid'],st['angular_stride'])
                wg=op.geometry(y);ws,wr,wd=op.evaluate(wg,z)
                step,info=update.plan(op,y,z,wg,wr,wd,trust,st)
                row=dict(stage=k,index=i,derivative_stations=wg['normalized_stations'],master=info,trials=[])
                doc['new_curves'].append(row);doc['new_curve_masters']+=1;save()
                if step is None:continue
                best=(det['joint_defect'],y,z,g,s,rr,det,marks,0.)
                for amp in st['fractions']:
                    cy=y+amp*step[:model.ng];cz=z+amp*step[model.ng:]
                    trial=candidate(cy,cz,opt['candidate_enclosure'])
                    doc['new_curve_candidates']+=1
                    if trial is None:row['trials'].append(dict(amp=amp,moments=False));save();continue
                    cz,cg,cs,cr,cd,cm=trial;score=cd['joint_defect']
                    ok=cd['hard_origin_prefix_excess']<=max(1e-9,det['hard_origin_prefix_excess']+1e-9)
                    row['trials'].append(dict(amp=amp,admitted=ok,full=update.report(cr,cd),sign_cells=cm['status_cells']))
                    if ok and score<best[0]-1e-9:best=(score,cy,cz,cg,cs,cr,cd,cm,amp)
                    save()
                _,y,z,g,s,rr,det,marks,row['accepted']=best
                row.update(chosen=update.report(rr,det),file=npz('resolved-curve-%d-%d.npz'%(k,i),y=y,z=z,
                    controls=g['controls'],W=s['W'],Q=s['Q'],nodes=g['normalized_stations'],physical=s['physical']))
                save()
        frozen_y=y.copy();frozen_z=z.copy()
        mark=signature(g['controls'],s['W'],s['Q'],gate,opt['final_enclosure'])
        model.extra_points=interval_sites(mark)
        geometric=update.Restoration(model,hard,rims3,opt,opt['physical_grid'],opt['physical_rim_stride'])
        g=geometric.geometry(y);s,rr,det=geometric.evaluate(g,z)
        final=signature(g['controls'],s['W'],s['Q'],gate,opt['final_enclosure'])
        model.extra_points=np.unique(np.r_[model.extra_points,interval_sites(final)])
        g=geometric.geometry(y);s,rr,det=geometric.evaluate(g,z)
        doc['final_curves']=dict(signature=final,whole=update.report(rr,det),end_signs=hard_ports(rims,s,geometric.B0),
            strict_finite_dyadic_geometry=update.rational_curves(g['controls'],opt['origin_bound'],opt['certificate_depth']),
            state=npz('retained-two-physical-meridians-and-radius.npz',y=frozen_y,z=frozen_z,controls=g['controls'],
                W=s['W'],Q=s['Q'],knots=model.knots,gate=gate,normalized_stations=g['normalized_stations'],
                length=g['length'],height_shift=g['height'],position=np.stack([a['position'] for a in s['meridians']]),
                tangent=np.stack([a['tangent'] for a in s['meridians']]),curvature=np.stack([a['curvature'] for a in s['meridians']]),
                physical=s['physical'],signed_multiplier=s['z_on_nodes']))
        save()
        # Near coincident edges from rigorous classification are valuable for frame tests but poor
        # interpolation sites. Build the same continuous curve/profile at an independent shape grid.
        model.extra_points=[];surface_stage=update.Restoration(model,hard,rims3,opt,opt['surface_input'],opt['physical_rim_stride'])
        g=surface_stage.geometry(y);s,rr,det=surface_stage.evaluate(g,z)
        who=cfg['surface'];shape=body.Annulus(s,rims,g['height'],hard['old_shift'],who)
        initial=body.metrics(shape,np.linspace(0,1,who['initial_grid'][0]),np.linspace(0,np.pi/2,who['initial_grid'][1]),np.zeros(shape.size),surface_stage.B0)[0]
        doc['material_map_initial']=initial;save()
        def store_state(q,h,rr):
            doc['all_angle_steps']=h;doc['working_and_independent']=rr
            doc['new_surface_directions']=len(h)
            doc['current_shape']=npz('actual-off-axis-shape.npz',variation=q,curve_controls=g['controls'],radius_W=s['W'],radius_Q=s['Q'],
                length=g['length'],axis_knots=shape.axis_spline.t,axis_controls=shape.axis_spline.c,
                radius_bernstein=shape.ref.c,station=shape.station,hard_spectrum=shape.want)
            save()
        q,h,working=fit.fit(shape,who,surface_stage.B0,store_state)
        for k,(ns,nu) in enumerate(who['held']):
            x=np.unique(np.r_[0.,(np.arange(ns)+.347)/(ns-1+.694),1.])
            u=np.unique(np.r_[0.,.5*np.pi*(np.arange(nu)+.219)/(nu-1+.438),.5*np.pi])
            rep,X=body.metrics(shape,x,u,q,surface_stage.B0,True)
            uu=shape.u0;seam,_=shape.jets(np.array([0.,1.]),uu,q)
            ref=shape.hard.transpose(1,0,2,3)
            mismatch=[np.max(np.linalg.norm(a-b,axis=-1),axis=1) for a,b in zip(seam,ref,strict=True)]
            val,der=shape.jets(x,np.array([0.,np.pi/2]),q)
            inc=np.linalg.norm(val[1],axis=-1)**2;gg=np.linalg.norm(val[2],axis=-1)**2/shape.ref(x)[:,None]**2
            mix=np.sum(val[1]*val[2],axis=-1)/shape.ref(x)[:,None]
            rep['actual_two_mirrors']=actual_mirrors(shape,q,model,frozen_y,frozen_z,opt['comparison_grid'],hard,rims,surface_stage.B0,x)
            rep.update(finite_hard_six_difference=mismatch,axis_Gram_max=np.max(np.stack((abs(inc-1),abs(gg-1),abs(mix))),axis=(1,2)),
                file=npz('independent-whole-material-map-%d.npz'%k,x=x,u=u,X=X,p=shape.ref(x),
                         preserved_polar_height=hard['nominal_pole']+g['height']))
            doc['whole_body'].append(rep);save()
        doc.update(status='complete',scope='Arb boxes cover the independently normalized arclengths of the stored dyadic curves and their nonnegative fields. Integrated physical p, endpoint moments, the common-length roots and frame norms are numerical. The tensor map is one finite C2 position between the Fourier-projected hard rings. Its own interpolated p is evaluated on both complete material maps. Raw hard-jet differences, all peak metrics and the sampled normal balls are separate. The smooth original outer portions still require an analytic seam and a joint diameter/reach certificate.');save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
