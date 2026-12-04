"""Test the physical field difference between the two actual H150/.1, phase-five equilibria."""
import argparse
from copy import copy
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H010_chord_actual_fields_4f20805d as data
import amplitude_radial_finish_4f20805d as pieces
from fold_wall_complete_material_virtual_work_4f20805d import checkpoint, forces

radial, require = data.radial, data.require
STEPS = np.array([1/32, -1/32, 1/64, -1/64])


def actual_rows(model, displacement):
    w = model.registration_weights
    w = w / w.sum()
    template = model.grid.yr[0]
    centered = template - np.einsum('ru,ruc->c', w, template)
    translations = np.einsum('ru,ruc->c', w, displacement)
    rotations = np.einsum('ru,ruc->c', w, np.cross(centered, displacement))
    u = model.grid.u
    radial_motion = displacement[model.rings, :, 0]*np.cos(u) + displacement[model.rings, :, 1]*np.sin(u)
    a = np.deg2rad(5)
    cs = np.array([2*np.mean(radial_motion*fun(2*(u-a))) for fun in (np.cos,np.sin)])
    return np.r_[translations, rotations, cs]


def feasible(c, w):
    mc,mw = c['shell'],w['shell']
    require(mc.size == 3009 and mw.size == 3168 and c['control'] == w['control'] == dict(degree=5.,target_mm=None)
            and mc.h == mw.h == .1 and np.array_equal(mc.grid.q, mw.grid.q)
            and np.array_equal(mc.grid.u,mw.grid.u) and np.array_equal(mc.rings,mw.rings)
            and max(np.max(abs(i-j))/max(1.,np.max(abs(i))) for i,j in zip(mc.grid.y0,mw.grid.y0,strict=True)) <= 1e-9,
            'Incompatible signed physical fields or 48-ring phase control')
    dc = mc.basis.apply(c['x'])[0]
    dw = mw.basis.apply(w['x'])[0]
    delta = dw-dc
    measurements = []
    lifts = []
    for state,disp in ((c,dc),(w,dw)):
        model,x = state['shell'],state['x']
        off, A = model.projected_equator(np.deg2rad(5.))
        pose_cs = actual_rows(model, disp)
        require(np.max(abs(pose_cs-np.r_[model.gauge@x,A@x])) <= 1e-8,
                'Control and pose rows did not reproduce the native Cartesian displacement')
        fields = actual_rows(model,delta)
        measurements.append(dict(pose=pose_cs[:6].tolist(),cs=(off+pose_cs[6:]).tolist(),
                                 uncorrected_variation_pose_C_S=fields.tolist()))
        lifts.append((np.vstack([model.gauge,A[1]]),fields[[0,1,2,3,4,5,7]]))
    J,r = lifts[0]
    corr = -np.linalg.lstsq(J,r,rcond=None)[0]
    corrected = delta+mc.basis.apply(corr)[0]
    for state,measurement in zip((c,w),measurements,strict=True):
        vals = actual_rows(state['shell'],corrected)
        measurement['actual_variation_pose_C_S'] = vals.tolist()
        measurement['minimum_trial_C_mm'] = min(measurement['cs'][0]+STEPS*vals[6])
        require(max(abs(vals[[0,1,2,3,4,5,7]])) <= 1e-8 and abs(measurement['cs'][1]) <= 1e-8 and
                measurement['minimum_trial_C_mm'] > 1e-7,'Field chord violates the gauge or fixed phase')
    return corr,measurements


def geometry(states, rule, entry):
    chart,side,begin,end = entry
    tile=pieces.ChartBlock(rule,chart,side,slice(begin,end))
    blocks=[next(radial.SplitQuadrature(v['shell'],tile,False).blocks()) for v in states]
    (bc,jc,sc),(bw,jw,sw)=blocks
    require(sc==sw and (bc.h,bc.Cm,bc.Cb)==(bw.h,bw.Cm,bw.Cb) and
            max(np.max(abs(a-b))/max(1.,np.max(abs(a))) for a,b in
                [(jc,jw),(bc.s.weights,bw.s.weights),*zip(bc.grid.y0,bw.grid.y0,strict=True)]) <= 1e-9,
            'Different natural shell on the common material quadrature')
    return blocks


def direction(blocks,states,correction):
    bc,bw=[x[0] for x in blocks]
    old,new=[b.basis.apply(v['x']) for b,v in zip((bc,bw),states,strict=True)]
    fixed=bc.basis.apply(correction)
    return new-old+fixed,fixed


def natural_value(block,delta):
    saved=copy(block)
    saved.jets=lambda _:block.grid.y0
    # Apply the original full Cartesian Hessian action to this one physical displacement.
    saved.basis=SimpleNamespace(apply=lambda _:delta, adj=lambda f: float(np.vdot(delta[1:],f).real))
    return saved.hessian_action(None)(None)


def durable(a,path,identity,rule,arrays,step):
    terms=[(chart,side,i,min(i+2048//len(rule.u),len(rule.axes[chart][0])))
           for side in (1,-1) for chart in ('shoulder','cap')
           for i in range(0,len(rule.axes[chart][0]),2048//len(rule.u))]
    contract=data.history.nested.signature(dict(state=identity,rule=rule.meta,blocks=terms))
    start=0
    if path.is_file():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['contract'])==contract and set(z.files)=={'contract','done',*arrays},'Different chord prefix')
            start=int(z['done'])
            require(0<start<=len(terms),'Bad chord cursor')
            for k,v in arrays.items():
                x=z[k]
                require(x.shape==v.shape and x.dtype==v.dtype and np.isfinite(x).all(),'Bad chord prefix '+k)
                arrays[k]=x.copy()
    for i,term in enumerate(terms[start:],start+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Reached physical read budget at '+path.name)
        step(term,arrays)
        if i%8==0 or i==len(terms) or time.monotonic()>=a.deadline:
            checkpoint(path,contract=contract,done=i,**arrays)
    return dict(rule=rule.meta,contract=contract,blocks=len(terms),restored=start,sha256=radial.sha(path))


def energy(block,y):
    _,jac,e,k=block.forms_at(y)
    return block.s.invariant(e,block.Cm)[0],block.s.invariant(k,block.Cb)[0],jac


def work(a,states,corr,controls):
    identity=dict(plan=a.plan_sha,fields=[v['field'] for v in states],sources=[v['source'] for v in states],
                  full_g=[radial.digest(v['force']) for v in states], correction=radial.digest(corr))
    prefix=a.out/'chord'
    prefix.mkdir(exist_ok=True)
    metric=[];receipts={}
    for ix,label in enumerate(('canonical','W2')):
        rule=states[ix]['rules'][0]
        def norm(term,s):
            b=geometry(states,rule,term)
            d,_=direction(b,states,corr)
            s['natural'][0]+=natural_value(b[ix][0],d)
        a0={'natural':np.zeros(1)}
        receipts[label+'_natural_chord']=durable(a,prefix/(label+'_G3.npz'),identity,rule,a0,norm)
        metric.append(float(a0['natural'][0]))
    rule=states[1]['rules'][1]
    paired=states[0]['rules'][1]
    require(all(np.array_equal(rule.axes[k][i],paired.axes[k][i]) for k in ('shoulder','cap') for i in (0,1))
            and np.array_equal(rule.u,np.arange(256)*2*np.pi/256) and np.array_equal(rule.u[::2],paired.u)
            and np.array_equal(2*rule.wu[::2],paired.wu),'G5 angular or meridian axes differ')
    require(min(metric)>0 and np.isfinite(metric).all(),'Zero or unresolved field-difference natural scale')
    accum=dict(base=np.zeros((2,2)),work=np.zeros((2,2)),tail=np.zeros(2),gauge_work=np.zeros(2),
               abs_work=np.zeros(2),steps=np.zeros((2,len(STEPS),2)),min_area=np.full((2,len(STEPS)),np.finfo(float).max),
               probes=np.zeros((2,2)), spans_by_side=np.zeros((2,887,4)))
    ids=[[np.argmax(abs(v['force'][:v['shell'].basis.size])),
          v['shell'].basis.size+np.argmax(abs(v['force'][v['shell'].basis.size:]))] for v in states]
    def physical(term,s):
        blocks=geometry(states,rule,term)
        d,fix=direction(blocks,states,corr)
        tail=np.zeros_like(d)
        for sgn,(b,_,_),v in zip((-1.,1.),blocks,states,strict=True):
            for coeff,extra in zip(v['x'][b.basis.size:],b.basis.extra,strict=True):
                if coeff:tail+=sgn*coeff*extra
        base_components=[]
        for ip,((b,j0,_),v) in enumerate(zip(blocks,states,strict=True)):
            y,f,em,eb,_=forces(b,v['x'])
            bend=copy(b);bend.Cm=0.;bend.jets=lambda _,yy=y:yy
            _,fb,_,_,_=forces(bend,v['x'])
            base_components.append((em,eb))
            s['base'][ip]+=[em.sum(),eb.sum()]
            s['work'][ip]+=[np.vdot(f-fb,d[1:]).real,np.vdot(fb,d[1:]).real]
            s['tail'][ip]+=np.vdot(f,tail[1:]).real
            s['gauge_work'][ip]+=np.vdot(f,fix[1:]).real
            s['abs_work'][ip]+=np.sum(abs(f*d[1:]))
            for k,idx in enumerate(ids[ip]):
                coordinate=np.zeros(v['shell'].size);coordinate[idx]=1.
                s['probes'][ip,k]+=np.vdot(f,b.basis.apply(coordinate)[1:]).real
            for k,t in enumerate(STEPS):
                trial_m,trial_b,jac=energy(b,y+t*d)
                s['steps'][ip,k]+=[np.sum(trial_m-em),np.sum(trial_b-eb)]
                s['min_area'][ip,k]=min(s['min_area'][ip,k],float(np.min(jac/j0)))
        chart,side,begin,end=term
        bins=(0 if chart=='shoulder' else 855)+np.arange(begin,end)//5
        em=base_components[1][0]-base_components[0][0]
        eb=base_components[1][1]-base_components[0][1]
        values=np.stack([em.sum(axis=1),np.maximum(0.,em).sum(axis=1),
                         np.minimum(0.,em).sum(axis=1),eb.sum(axis=1)],axis=1)
        np.add.at(s['spans_by_side'][int(side<0)],bins,values)
    receipts['common_G5']=durable(a,prefix/'common_G5.npz',identity,rule,accum,physical)
    spans=accum['spans_by_side']/1000
    cm,wm=accum['base'][:,0]/1000
    require(abs(np.sum(spans[:,:,0])-(wm-cm))<=1e-12 and
            np.max(abs(spans[:,:,0]-spans[:,:,1]-spans[:,:,2]))<=1e-12,'Material span sums failed to reconstruct membrane difference')
    ranked=[]
    for index in np.argsort(abs(spans[:,:,0]).ravel())[-15:][::-1]:
        side,b=np.unravel_index(index,spans.shape[:2])
        chart='shoulder' if b<855 else 'cap'
        i=b if b<855 else b-855
        q=rule.axes[chart][0][5*i:5*i+5]
        ranked.append(dict(chart=chart,side=1 if side==0 else -1,span_index=i,first_q=q[0],last_q=q[-1],
                           W2_minus_canonical_membrane_J=spans[side,b,0],positive_membrane_J=spans[side,b,1],
                           negative_membrane_J=spans[side,b,2],W2_minus_canonical_bending_J=spans[side,b,3]))
    answers=[]
    for i,state in enumerate(states):
        base=accum['base'][i]/1000
        g=state['force'][ids[i]]
        require(np.all(abs(base-state['energy'])<=1e-12+1e-8*abs(state['energy'])) and
                np.all(abs(g-accum['probes'][i])<=1e-10+2e-8*abs(g)),
                'Endpoint energy components or original signed first variation did not replay')
        dU=accum['steps'][i].sum(axis=1)
        slopes=np.array([(dU[0]-dU[1])/(2*STEPS[0]),(dU[2]-dU[3])/(2*STEPS[2])])
        analytic=float(accum['work'][i].sum())
        extrapolated=float((4*slopes[1]-slopes[0])/3)
        error=max(abs(extrapolated-analytic),abs(slopes[0]-slopes[1]),
                  32*np.finfo(float).eps*accum['abs_work'][i])
        norm=np.sqrt(metric[i])
        require(state['gram_min']>0, 'Unresolved physical frame for the retained residual bound')
        legacy=float(state['projected_l2'])/np.sqrt(state['gram_min'])
        lower=max(0.,(abs(analytic)-error)/norm-legacy)
        meaningful=128*np.finfo(float).eps*np.sum(abs(accum['base'][i]))
        finite=bool(np.any((dU < -meaningful)&(accum['min_area'][i]>0)))
        answers.append(dict(source=state['source'],x=radial.digest(state['x']),controls=controls[i],
            natural_norm=norm, chord_natural_energy_Nmm=metric[i], G5_membrane_bending_J=base,
            analytic_membrane_bending_work_Nmm=accum['work'][i], analytic_total_work_Nmm=analytic,
            original_extra_columns_work_Nmm=accum['tail'][i], rigid_and_S_correction_work_Nmm=accum['gauge_work'][i],
            original_separable_columns_work_Nmm=analytic-accum['gauge_work'][i]-accum['tail'][i],
            source_gradient_indices=ids[i],signed_gradient_values=g,measured_gradient_values=accum['probes'][i],
            chord_fractions=STEPS, direct_membrane_bending_energy_changes_J=accum['steps'][i]/1000,
            minimum_trial_area_ratio=accum['min_area'][i], feasible_energy_decrease_measured=finite,
            central_work_Nmm=slopes,richardson_work_Nmm=extrapolated,fd_discrepancy_and_roundoff_Nmm=error,
            signed_unit_chord_work=analytic/norm, reconciled_old_dual_l2_upper=legacy,
            diagnostic_new_direction_unit_work_lower=lower, exceeds_original_stationarity_scale=bool(lower>radial.GATE)))
    for row in answers:
        for key,value in row.items():
            if isinstance(value,np.ndarray):
                row[key]=value.tolist()
    data.paired.scalar_atomic_json(a.out/'two_field_chord.json',dict(identity=identity,receipts=receipts,
        membrane_difference_by_actual_source_span=ranked,source_span_archive=dict(member='chord/common_G5.npz',array='spans_by_side',units='N mm',positive_side_index=0,negative_side_index=1,first_cap_bin=855,columns=['membrane_net','membrane_positive','membrane_negative','bending_net']),
        fields=answers,physical_direction='W2 displacement minus canonical displacement with one fixed-S/body-frame correction',
        extra_work_scope='All nonseparable extra columns, including the original rigid and revolution functions',
        same_control='H150 h=0.1 mm, physical alpha=5 deg, C free at two positive interior values',
        tolerance_scale=radial.GATE,no_equilibrium_or_deformed_tangent=True,combined_space_stationarity_established=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=264)
    parser.add_argument('--resume')
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        p=data.read(a.base,str(a.plan),a.plan_sha)
        require(all(radial.sha(a.base/path)==v for path,v in p['sources'].items()),'Changed field or physical-work source')
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            tmp=Path(t)
            if a.resume:
                run,attempt,case,_,_=a.resume.split('/')
                receipt=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
                require(receipt['script_sha256']==radial.sha(Path(__file__)),'Different resumed chord entry')
                names=[k for k in receipt['outputs'] if k in ('chord/canonical_G3.npz','chord/W2_G3.npz','chord/common_G5.npz')]
                if names:
                    restored,_=data.archive.fetch_members(a,a.resume,names,tmp)
                    import shutil
                    (a.out/'chord').mkdir(exist_ok=True)
                    for k in names:shutil.copy2(restored/k,a.out/k)
            c=data.canonical(data.lane(a,tmp,'canonical'),p,tmp)
            w=data.w2(data.lane(a,tmp,'W2'),p,tmp)
            corr,controls=feasible(c,w)
            work(a,(c,w),corr,controls)
    except TimeoutError as exc:
        radial.save(a.out/'budget.json',dict(reason=str(exc),plan=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
