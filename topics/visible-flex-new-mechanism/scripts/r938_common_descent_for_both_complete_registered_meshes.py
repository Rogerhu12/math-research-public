"""Fit a complete periodic registered first bridge, then compare the same closed shell on all four actual grids."""
import argparse
import hashlib
import sys
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,save_json,plain,ClockStop
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models
from r893_actual_larger_static_shoulder_and_complete_active_world import good
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import prepare,ID
from r929_actual_broadened_Enneper_connector_and_whole_world import pack,unpack,local_rows
from r931_direct_registered_world_from_selected_checkpoints import ROOT,setup,read
from r931_bounded_registered_coordinates_before_full_shell_linearization import coordinate_step,summary
from r938_take_two_field_steps_on_the_entire_registered_shell import full
from r938_periodic_darboux_whole_first_bridge_and_physical_six import Atlas,measure,L,EPS,contacts
from r938_darboux_bridge_on_the_same_closed_marked_shell import Candidate,VERSION
from r938_complete_insertion_and_identical_physical_operands import same_input_observers

OUT=Path('r938-both-meshes')


def nets(which):
    n=18 if not which else 27;nr=17 if not which else 27
    s=np.unique(np.r_[0,EPS,2*EPS,np.linspace(.015,L-.015,nr),L-2*EPS,L-EPS,L])
    p=2*np.pi*(np.arange(n)+(.33 if which else 0.))/n
    return s,p


def safe(r):
    return r['ordered_pairs'] is None or r['ordered_pairs']['coincident'] is None


def screen(q,prior=None):
    a=Atlas(q);r0,d0=measure(a,*nets(0),None if prior is None else prior[0])
    r1,d1=measure(a,*nets(1),None if prior is None else prior[1])
    return r0,r1,d0,d1


def real_array(value,ndim,name,metadata=None):
    """Normalize finite numerical physical values before linear algebra, and reject wrapped records."""
    from decimal import Decimal
    from numbers import Real
    a=np.asarray(value)
    note=dict(operand=name,source_dtype=str(a.dtype),shape=list(a.shape))
    if a.ndim!=ndim:raise ValueError('wrong physical operand rank: '+str(note))
    if a.dtype.kind=='O':
        kinds={}
        for item in a.flat:
            k=type(item).__module__+'.'+type(item).__name__
            kinds[k]=kinds.get(k,0)+1
            if not isinstance(item,(Real,Decimal)) or isinstance(item,(bool,np.bool_)):
                raise TypeError('nonnumeric declared physical entry: '+str((note,k,repr(item)[:150])))
        note['object_scalar_classes']=kinds
    elif a.dtype.kind not in 'fiu':
        raise TypeError('physical array does not contain real numbers: '+str(note))
    result=np.ascontiguousarray(a,dtype=np.float64)
    if not np.isfinite(result).all():raise ValueError('nonfinite physical operand: '+str(note))
    if metadata is not None:metadata.append(note)
    return result


def common_step(jacobians,residuals,current,lo,hi,trust):
    from scipy.optimize import linprog
    input_types=[]
    residuals=[real_array(x,1,'fixed-label physical residual '+str(i),input_types) for i,x in enumerate(residuals)]
    jacobians=[real_array(x,2,'fixed-label physical variations '+str(i),input_types) for i,x in enumerate(jacobians)]
    if len(jacobians)!=2 or len(residuals)!=2 or any(j.shape!=(len(r),len(current)) for j,r in zip(jacobians,residuals,strict=True)):
        raise ValueError('two registered residuals and their true column blocks mismatched: '+str(input_types))
    lo=np.maximum(lo-current,-trust);hi=np.minimum(hi-current,trust)
    if np.any(lo>0) or np.any(hi<0):
        raise ValueError('physical coordinates outside their stated bounds')
    gradients=np.stack([r@j for r,j in zip(residuals,jacobians,strict=True)])
    scales=np.maximum(np.linalg.norm(gradients,axis=1),1.e-14)
    G=gradients/scales[:,None]
    n=len(current)
    H=sum(j.T@j/max(1.e-12,float(r@r)) for j,r in zip(jacobians,residuals,strict=True))
    H=H+np.eye(n)*max(1.e-7,.0001*np.trace(H)/n)
    a=np.linalg.solve(H,G.T).T
    norm=np.sqrt(np.maximum(0.,np.sum(G*a,axis=1)))
    candidates=[]
    if np.min(norm)>1.e-12:
        raw=-np.sum(a/norm[:,None],axis=0)
        step=np.clip(raw*trust/max(1.e-15,np.max(abs(raw))),lo,hi)
        candidates.append(('common preconditioned gradient',step))
    # Optimize on the true box, including one-sided directions on the boundary.
    lp=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[G,np.ones(2)],b_ub=np.zeros(2),
               bounds=list(zip(lo,hi,strict=True))+[(0.,None)],method='highs')
    if lp.success:candidates.append(('common bounded linear program',lp.x[:-1]))
    options=[]
    for name,step in candidates:
        slopes=gradients@step
        if not np.all(np.isfinite(slopes)):continue
        # Prefer simultaneous model decrease; shorten a long LP direction using the two quadratic residuals.
        if np.max(slopes)<0.:
            curvature=np.array([np.linalg.norm(j@step)**2 for j in jacobians])
            t=min(1.,float(np.min(-slopes/np.maximum(curvature,1.e-30))))
            p=t*step
            if t>0:options.append((float(np.max(G@p)),name,p))
    if not options:return np.zeros(n),[0.,0.],dict(method='no common descent in this bounded span',
                                    lp_status=int(lp.status),raw_gradient_norms=scales.tolist(),numeric_operands=input_types)
    _,name,p=min(options,key=lambda z:z[0])
    return p,(gradients@p).tolist(),dict(method=name,lp_status=int(lp.status),raw_gradient_norms=scales.tolist(),numeric_operands=input_types)


def fit(q,cfg,progress):
    q=q.copy();source=q.copy();history=[]
    blocks=([2,6,9,15,20,24,27,33],[0,3,4,7,10,12,14,17,18,21,23,25,28,30,32,35],list(range(36)))
    for it,dims in enumerate(blocks):
        r,v,base,iv=screen(q);marks=[base['labels'],iv['labels']]
        def fixed(x):
            a=Atlas(x)
            return [measure(a,*nets(j),marks[j])[0] for j in (0,1)]
        h=2.e-5;cols=[[],[]]
        for col in dims:
            progress(['two actual marked nets, centered coordinate',it,col,aid(q)])
            d=np.zeros(36);d[col]=h
            bp=fixed(q+d);bm=fixed(q-d)
            for j in (0,1):cols[j].append((bp[j]-bm[j])/(2*h))
        jj=[np.column_stack(k) for k in cols]
        probe=np.sin(np.arange(len(dims))+.41);probe/=np.linalg.norm(probe)
        d=np.zeros(36);d[dims]=probe*h/2;pp=fixed(q+d);mm=fixed(q-d)
        err=[]
        for j in (0,1):
            obs=(pp[j]-mm[j])/h;pred=jj[j]@probe
            err.append(float(np.linalg.norm(pred-obs)/max(1.e-9,np.linalg.norm(obs),np.linalg.norm(pred))))
        node=dict(indices=dims,source_q=aid(q),relative_direction_errors=err,work=base,independent=iv,trials=[],accepted_first_bridge=False)
        history.append(node)
        if not np.isfinite(err).all() or max(err)>.025:
            node['gate']='signed direction unresolved';continue
        lo=np.full(len(dims),-9.);hi=-lo
        step,slopes,info=common_step(jj,[r,v],q[dims],lo,hi,min(.8,float(cfg['trust'])))
        node.update(signed_slopes=slopes,direction=info)
        if max(slopes)>=0:continue
        for back in range(8):
            scale=.5**back;t=q.copy();t[dims]+=scale*step
            try:
                rt,vt,dt,di=screen(t);rf,vf=fixed(t)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                node['trials'].append(dict(scale=scale,q=t.tolist(),rejected=str(ex)));continue
            node['trials'].append(dict(scale=scale,q=t.tolist(),work=dt,independent=di,
                     frozen_merits=[float(rf@rf),float(vf@vf)]))
            if (safe(dt) and safe(di) and rf@rf<r@r+2.e-4*slopes[0]*scale
                    and vf@vf<v@v+2.e-4*slopes[1]*scale and rt@rt<r@r and vt@vt<v@v):
                q=t;node['accepted_first_bridge']=True;break
    return dict(source=source.tolist(),trial=q.tolist(),history=history,complete_shell_acceptance=False)


def material_nets(models,settings,port,z,cfg):
    from r938_take_two_field_steps_on_the_entire_registered_shell import unpack,grid,offsets,merge,material_time
    q,a,b=unpack(z);phases,_=port.phase_plan(q,a,cfg['phases'])
    output=[]
    for j,(model,setting) in enumerate(zip(models,settings,strict=True)):
        mt,mp,t,p=grid(model,port,setting)
        extra=np.mod(np.asarray(phases)[:,None]+np.pi/2+offsets(j)[None,:],2*np.pi).ravel()
        rad=[material_time(port,L*x) for x in ((.25,.43,.68) if j else (.23,.45,.71))]
        output.append((np.unique(np.r_[mt,rad]),merge(mp,extra),np.unique(np.r_[t,rad]),merge(p,extra)))
    return output


def solve(req,cfg):
    req['scope']['active_spatial_input']=VERSION
    if req['scope']['active_metric_variant']!='R924' or cfg['active_target_for_the_new_rows']!=ID:raise ValueError('wrong fixed g')
    OUT.mkdir(exist_ok=True);opening={};state=dict(identity=VERSION,whole_accepted=[],continuous_qualification=False)
    def progress(mark):
        state['next']=mark;save_json(OUT/'state.json',state)
    try:
        host=setup(req,cfg,ROOT,opening);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0]
        widths,off=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],off)
        a,b=cfg['positive_R917_A_and_insertion'][0]
        base=dict(host.seeds)['893'];z=pack(port.pack(base,*host.seed_amplitudes['893']),a,b)
        original=Path('r938-official-two-field-state/state.json')
        if original.is_file() and VERSION=='R938-Darboux-full-period-true-both-hard-collars-36-fields-and-complete-R924-shell-v1':
            prior=read(original);saved=real_array(prior['q'],1,'official two-field checkpoint')
            if (saved.shape!=z.shape or aid(saved)!=prior['q_id'] or prior['identity']!=VERSION
                 or prior.get('whole_accepted')!=[] or not np.array_equal(saved[-10:],z[-10:])):
                raise ValueError('different paid periodic two-field checkpoint')
            z=saved.copy();state['starting_two_field_public_q']=prior['q_id']
        state.update(initial_q=z.tolist(),initial_id=aid(z),q=z.tolist(),actual_parent=aid(base),material_target=ID)
        key=[VERSION,aid(z[338:374]),[list(map(float,nets(j)[0])) for j in (0,1)],cfg['trust']]
        local=host.book.unit('R938_both_meshes_common_darboux_direction_8_16_36',key,
                           lambda:fit(z[338:374],cfg,progress))
        save_json(OUT/'first-bridge-measurements.json',local)
        trial=z.copy();trial[338:374]=np.asarray(local['trial']);state['proposed_q']=trial.tolist()
        for tag,t in [('baseline',z),('proposed',trial)]:
            at=port.world.cached(t[338:374]);s,p=nets(1);jets=at.six(s,p)
            np.savez_compressed(OUT/(tag+'-registered-first-bridge.npz'),**at.raw,
                         measured_s=s,measured_phi=p,actual_six=jets,entire_q=t,raw_constraints=at.raw['curvature_equations'])
        schedule=cfg['levels'][0];settings=[schedule[v] for v in ('work','independent')]
        models=make_models(host,cfg,schedule)
        progress(['entire two by two registered baseline and all original physical phases',aid(z)])
        current,net=full(host,models,settings,port,z,cfg,progress);state['baseline_full']=summary(current)
        if not np.array_equal(z,trial):
            progress(['entire two by two registered proposed shell',aid(trial)])
            after,after_net=full(host,models,settings,port,trial,cfg,progress)
            state['proposed_full']=summary(after)
            if good(after,current,cfg):
                state['whole_accepted'].append(dict(method='36 periodic Gauss field coordinates',from_q=aid(z),to_q=aid(trial)))
                z,current,net=trial,after,after_net
        state['q']=z.tolist();state['q_id']=aid(z);lo,hi=port.limits()
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=[338+c for c in (0,4,6,12,19,25,30,35)]
        dims.extend([0,168,names[('middle','rate',0,0,0,0)],names[('middle','roll',0,0,2,1)],
                     names[('outer','trace',0,2,0,0)],port.endpoint_column,len(lo)-2,len(lo)-1])
        allnets=material_nets(models,settings,port,z,cfg)
        if any(not np.array_equal(x,y) for x,y in zip(allnets[0],net,strict=True)):
            raise ValueError('work mesh differs from actual four-chart measurement')
        tags=[current['charts'][3*j]['tags'] for j in (0,1)]
        def rows(y,cols,j):
            return local_rows(host,models[j],port,y,settings[j],allnets[j],cfg,current['k'],current['sc'],tags[j],cols)
        typed=[]
        rlist=[real_array(rows(z,[],j)[0],1,'shell baseline '+str(j),typed) for j in (0,1)];jlist=[]
        for j in (0,1):
            blocks=[]
            for i in range(0,len(dims),4):
                cols=dims[i:i+4];progress(['actual paired shell frozen physical columns',aid(z),j,cols])
                block=host.book.unit('R938_two_registered_meshes_full_physical_columns',
                     [port.port_id,aid(z),j,[aid(x) for x in allnets[j]],cols],
                     lambda cols=cols,j=j:rows(z,cols,j)[1])
                block=real_array(block,2,'actual shell columns '+str([j,cols]),typed)
                if block.shape!=(len(rlist[j]),len(cols)):raise ValueError('actual full physical column shape mismatch')
                blocks.append(block)
                np.savez_compressed(OUT/('current-jacobian-grid-'+str(j)+'-block-'+str(i)+'.npz'),
                       q=z,indices=cols,residual=rlist[j],columns=block)
                save_json(OUT/'current-operator-types.json',typed)
            jlist.append(np.column_stack(blocks))
        step,slopes,info=common_step(jlist,rlist,z[dims],lo[dims],hi[dims],cfg['trust'])
        node=dict(indices=dims,signed_slopes=slopes,solver=info,step=step.tolist(),trials=[])
        state['coupled_direction']=node
        if max(slopes)<0:
            for back in range(cfg['backtracks']):
                scale=.5**back;t=z.copy();t[dims]=np.clip(z[dims]+step*scale,lo[dims],hi[dims])
                signed=[float(r@(j@(t[dims]-z[dims]))) for r,j in zip(rlist,jlist,strict=True)]
                progress(['paired full shape trial',aid(t),back]);rt=[real_array(rows(t,[],j)[0],1,'full coupled trial '+str(j)) for j in (0,1)]
                trial=dict(q=aid(t),scale=scale,signed=signed,frozen_merits=[float(f@f) for f in rt])
                node['trials'].append(trial)
                if max(signed)>=0 or not all(f@f<r@r+2.e-4*sp for f,r,sp in zip(rt,rlist,signed,strict=True)):continue
                after,_=full(host,models,settings,port,t,cfg,progress)
                trial['full']=summary(after)
                if good(after,current,cfg):
                    state['whole_accepted'].append(dict(method='coupled two-grid full shell direction',from_q=aid(z),to_q=aid(t)))
                    z=t;current=after;break
        state['q']=z.tolist();state['q_id']=aid(z);state['current_full']=summary(current)
        state['completed']=True;progress(None)
    except ClockStop:
        state['clock_limit']=True;state['unpaid']=opening['fresh'].next
    except Exception as ex:
        state['error']=repr(ex);raise
    finally:
        if 'fresh' in opening:state.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(OUT/'state.json',state)
        print('R938_COMMON '+plain({k:state.get(k) for k in ('q_id','whole_accepted','clock_limit','new_units','new_exclusive_seconds','completed','error','continuous_qualification')}),flush=True)


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    parser=argparse.ArgumentParser()
    parser.add_argument('--world',choices=('two','one'),required=True)
    for field in ('request','config'):parser.add_argument('--'+field,type=Path,required=True)
    args=parser.parse_args();request=read(args.request)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=request['source_sha256'][str(args.config)]:
        raise ValueError('different complete solver configuration')
    if args.world=='one':
        from r938_integrated_polar_codazzi_with_two_endpoint_moments import Atlas,measure,Candidate,VERSION
        from r938_single_gauss_residual_and_all_physical_shell_observations import derivative_check,driver
        from unittest.mock import patch
        OUT=Path('r938-one-field-both-meshes');OUT.mkdir(exist_ok=True)
        with patch.object(driver,'OUT',OUT):derivative_check()
    receipts=[];OUT.mkdir(exist_ok=True)
    try:
        with same_input_observers(receipts):solve(request,read(args.config))
    finally:
        save_json(OUT/'full-insertion-same-operand-checks.json',receipts)
