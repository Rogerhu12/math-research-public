#!/usr/bin/env python3
"""Optimize placement and coefficients together before freezing one R349 bridge metric."""
import argparse
import json
import os
from pathlib import Path
from itertools import combinations
import tempfile
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from scipy.linalg import LinAlgError
import importlib.util

HERE=Path(__file__).resolve().parent
def mod(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m
proj=mod('3f95_short_arc_projected_search')
reg=mod('3f95_short_arc_registrations')
joint=mod('3f95_short_arc_placement_schur')
arc,design,band,geo=proj.arc,proj.design,proj.band,proj.geo
OPTIONS=proj.OPTIONS
WIDTH=None


def cap_boxes(caps):
    boxes=[]
    for cut in sorted({k[0] for k in caps}):
        sels=[k for k in caps if k[0]==cut]
        scales=sorted({k[1] for k in sels});heights=sorted({k[2] for k in sels})
        for lo,hi in combinations(scales,2):
            for bot,top in combinations(heights,2):
                keys=[(cut,p,h) for p,h in ((lo,bot),(lo,top),(hi,bot),(hi,top))]
                if any(k not in caps for k in keys):
                    continue
                ll,lh,hl,hh=[caps[k] for k in keys]
                corners=(ll,lh,hl,hh)
                if not all(v['complete_retained_proof'] and v['cap_norm_gate'] for v in corners):
                    continue
                # Exact parameter interpolation argument in the accompanying note.
                # The archived JSON scalars already enclose their quantities.
                # Use an extra numerical margin for this floating choice of a box.
                floor=ll['retained_z_lower']-1e-10
                support=min(c['retained_W_lower'] for c in corners)-1e-10
                norm=hh['retained_norm_upper']+1e-10
                mix=hh['retained_mixed_upper']+1e-10
                curvature=max(ll['retained_original_K'],lh['retained_original_K'])+1e-10
                if not(floor>0 and support>.115 and norm<1.8795 and mix<3.759 and curvature<1/.115):
                    continue
                cap=dict(retained_norm_upper=norm,retained_mixed_upper=mix,retained_W_lower=support,
                         retained_z_lower=floor,retained_arm_height_gap=floor-.463,
                         retained_original_K=curvature,complete_retained_proof=True,cap_norm_gate=True)
                boxes.append(dict(cut=cut,lower=[lo,bot],upper=[hi,top],cap=cap,
                                  parameter_area=(hi-lo)*(top-bot),corners=keys))
    return boxes


def choose(screen,caps,wanted_cut,wanted_flip,moving_cut=False):
    boxes=cap_boxes(caps)
    order=[]
    for row in screen['rows']:
        rot=row['registration_half_sector']
        d=row['design']
        if wanted_cut is not None and d[0]!=wanted_cut or wanted_flip is not None and rot!=wanted_flip:
            continue
        applicable=[]
        for v in boxes:
            same=v['cut']==d[0]
            strip=v['cut']<=d[0]<=1.84 and v['cut']<1.84
            if not (strip if moving_cut else same):
                continue
            if not all(a<=z<=b for a,z,b in zip(v['lower'],d[1:3],v['upper'])):
                continue
            candidate=dict(v)
            if moving_cut:
                # Every cap beginning later is a subset of the very same paid cap.
                candidate['cut_interval']=[v['cut'],1.84]
            applicable.append(candidate)
        if not applicable:
            continue
        win=max(applicable,key=lambda v:v['parameter_area']*((1.84-v['cut']) if moving_cut else 1.))
        order.append((not geo.sample_feasible(row['observed']),row['score'],row,win))
    if not order:
        raise ValueError('No screened physical seed lies in a paid four-corner placement box')
    _,_,row,box=min(order,key=lambda v:(v[0],v[1]))
    return row,box


def initial_field(path,screen_path,early_path,donor):
    """Read the actual fine endpoint-preserving field and its producer receipt."""
    if early_path is None:
        raise ValueError('A preconditioned earlier-cap field needs its matching cap certificate')
    summary=json.loads((path.parent/'early-seeds.json').read_text())
    sha=arc.hashfile(path)
    rec=next((r for r in summary['states'] if r['field_sha']==sha and r['tag']=='fine'),None)
    source=arc.hashfile(HERE/'3f95_short_r349_early_seeds.py')
    ids=(donor.payload_sha,arc.hashfile(screen_path),arc.hashfile(early_path),source)
    if (summary['schema']!='actual-earlier-R349-geometry-seeds-v1' or rec is None or
        (summary['donor'],summary['screen'],summary['cap'],summary['source'])!=ids):
        raise ValueError('The genuine fine earlier-seed receipt or its physical inputs differ')
    with np.load(path,allow_pickle=False) as f:
        if tuple(str(f[k]) for k in ('donor','screen_sha','early_sha','design_source'))!=ids:
            raise ValueError('Earlier seed physical identity differs inside its packet')
        space=tuple(map(int,f['space']))
        physical=tuple(map(float,f['physical']))
        rot=int(f['rotation'])
        x=f['x'].copy()
    if (space!=(12,8) or tuple(rec['design'])!=physical or rec['registration']!=rot or
        design.arrsha(x)!=rec['coef_sha'] or x.shape!=((space[0]-1)*(3*space[1]+2),)
        or not np.all(np.isfinite(x))):
        raise ValueError('The earlier seed representation or coefficient identity differs')
    return dict(physical=physical,rotation=rot,space=space,x=x,archive=sha,coefficient=rec['coef_sha'])


def field(ports,d,t,u,space):
    if WIDTH is not None:
        WIDTH.trim_length_caches(ports,d[3])
    return design.Field(ports,tuple(d),t,u,*space)


def physical_jets(ports,d,model,x,cut_derivative):
    columns=joint.placement_jets(ports,d,model,design.base.upper.polynomials,cut_derivative)
    if WIDTH is None:
        return columns
    w=WIDTH.length_column(ports,d,model,x,design.base,geo.KEYS)
    return [np.concatenate((z,dL[...,None]),axis=-1) for z,dL in zip(columns,w)]


def native_checks(ports,d,space,x,cut_derivative=None):
    t=np.array([.031,.26,.54,.91,1.])
    m=field(ports,d,t,proj.mid,space)
    g=design.mean_metric(m,x)
    dj=physical_jets(ports,d,m,x,cut_derivative)
    H,B,P,grad,w=joint.assemble(band,m,x,g,OPTIONS,dj)
    old,og,ow=proj.dynamic.normal_system(band,m,x,g,OPTIONS)
    hrel=float(np.max(abs(H-old))/max(1.,np.max(abs(old))))
    grel=float(np.max(abs(grad[:len(og)]-og))/max(1.,np.max(abs(og))))
    err=[0.,0.]
    for axis in range(2):
        def evaluate(v):
            p=list(d);p[axis+1]+=v
            return field(ports,p,t,proj.mid,space).jets(x,geo.KEYS)
        eps=2e-5
        plus,minus=evaluate(eps),evaluate(-eps)
        for k,(a,b) in enumerate(zip(plus,minus)):
            diff=(a-b).reshape(*m.shape,3)/(2*eps)
            ref=dj[k][:,:,:,axis]
            err[axis]=max(err[axis],float(np.max(abs(diff-ref))/max(1.,np.max(abs(ref)))))
    if max(hrel,grel)>3e-12 or max(err)>2e-7 or not np.array_equal(w,ow):
        raise ArithmeticError(('Original block or real placement derivative',hrel,grel,err))
    result=dict(Hxx_rel=hrel,gradient_x_rel=grel,true_placement_jet_rel=err,
                nonzero_border=float(np.linalg.norm(B)),placement_gram=P.tolist())
    if cut_derivative is not None:
        # The true native acceleration is piecewise cubic. Stay on the right
        # side of the chosen source knot for the one-sided derivative oracle.
        knots=np.asarray(ports.raw.src.mesh,dtype=float)/float(ports.raw.src.metric.lam)
        nxt=knots[knots>d[0]+1e-12]
        h=min(3e-6,.2*float(nxt[0]-d[0])) if len(nxt) else 3e-6
        z0=m.jets(x,geo.KEYS)
        probes=[]
        for amount in (h,2*h):
            dp=(d[0]+amount,*d[1:])
            probes.append(field(ports,dp,t,proj.mid,space).jets(x,geo.KEYS))
        ce=[]
        for k,(q0,q1,q2) in enumerate(zip(z0,*probes)):
            fd=(4*(q1-q0)-(q2-q0)).reshape(*m.shape,3)/(2*h)
            ref=dj[k][:,:,:,2]
            ce.append(float(np.max(abs(fd-ref))/max(1.,np.max(abs(ref)))))
        result['native_cut_step']=h
        result['native_cut_all_six_right_jet_rel']=ce
        if max(ce)>3e-4:
            raise ArithmeticError(('Native moving cut derivative disagrees with the actual bridge',h,ce))
    if WIDTH is not None:
        nonzero=2e-5*np.sin(1+np.arange(m.nn))
        result['actual_width_jet_test']=WIDTH.real_check(ports,d,m,nonzero,design,geo.KEYS)
    return result


def runlevel(ports,d,box,space,x,work,common,rotation,steps,top,cut_derivative=None):
    t=np.unique(np.r_[0.,1.,(np.arange(3*space[0]+3)+.5)/(3*space[0]+3),np.arange(space[0]+1)/space[0]])
    tc,uc=common
    lo,hi=np.array(box['lower']),np.array(box['upper'])
    if cut_derivative is not None:
        lo=np.r_[lo,box['cut_interval'][0]]
        hi=np.r_[hi,box['cut_interval'][1]]
    if WIDTH is not None:
        lo=np.r_[lo,box['length_interval'][0]]
        hi=np.r_[hi,box['length_interval'][1]]
    count=len(lo)
    def physical_parameters(q):
        return np.asarray([q[1],q[2],q[0],q[3]][:count])
    def observe(model,y,g,width):
        return design.observe(model,y,g,dict(box['cap'],L=width))
    work.mkdir()
    log=work/'steps.jsonl'
    def states(current,y):
        a=field(ports,current,t,proj.mid,space)
        b=field(ports,current,tc,uc,space)
        mu=field(ports,current,tc,proj.mid,space)
        gt=design.mean_metric(a,y);gc=design.mean_metric(mu,y)
        obs=observe(a,y,gt,current[3]),observe(b,y,gc,current[3])
        return a,b,gt,gc,obs
    def save(it,current,y,gt,gc,obs,mode,diag):
        target=proj.identity(dict(mode='moving-181',D=current,rotation=rotation,space=space,
                                  x=design.arrsha(y),donor=ports.payload_sha,angles=design.arrsha(proj.mid)))
        out=design.save_field(work,'step-%03d'%it,x=y,space=space,physical=current,
            rotation=rotation,donor=ports.payload_sha,target_sha=target)
        item=dict(step=it,space=space,physical=current,registration=rotation,field_sha=out['sha'],
                  coefficient_sha=design.arrsha(y),target_sha=target,branch=mode,feasible=all(map(geo.sample_feasible,obs)),
                  train_target=design.arrsha(gt),common_target=design.arrsha(gc),train=proj.compact(obs[0]),
                  common=proj.compact(obs[1]),support_screen=proj.support_screen(obs),minimum_z=[o['zmin'] for o in obs],projection=diag)
        with log.open('ab') as f:f.write(proj.canonical(item)+b'\n')
        proj.emit('placed_field',**item)
        return item
    a,b,gt,gc,obs=states(d,x)
    item=save(0,d,x,gt,gc,obs,'input',{})
    best=(obs[1]['gram'],x.copy(),d,item) if item['feasible'] else None
    damping=.002
    it=0
    descent_steps=0
    while descent_steps<steps:
        it+=1
        if it==steps+1:
            proj.emit('placement_recovery_continues',space=space,feasible_descent_steps=descent_steps,
                      requested_feasible_descent_steps=steps,physical=d)
        ps=[physical_jets(ports,d,q,x,cut_derivative) for q in (a,b)]
        H,B,P,grad,w=joint.assemble(band,a,x,gt,OPTIONS,ps[0])
        geometry=geo.prepare(band,[a,b],x)
        current_loss=band.objective(a,x,gt,w,OPTIONS)[0]
        oldv=max(map(proj.violation,obs))
        restoration=not all(map(geo.sample_feasible,obs))
        accepted=False;wall=False;attempts=[]
        for attempt in range(7):
            reserve=wall and attempt>=2
            if restoration:
                weight=(1.,.65,.35,.15,.05,.015,0.)[attempt]
                constraints=proj.restoration_halfspaces(geometry,weight)
                current_gradient=np.zeros_like(grad)
            else:
                weight=0.
                constraints=proj.buffered(geometry) if reserve else geometry
                current_gradient=grad
            try:
                dx,rep=joint.project_system(H,B,P,current_gradient,damping,constraints,
                           ps,physical_parameters(d),lo,hi,top)
            except (ValueError,ArithmeticError,LinAlgError) as error:
                attempts.append(dict(mu=damping,error=str(error)));damping*=5;continue
            detail=dict(mu=damping,reserve=reserve,phase_one=restoration,recovery_interior_weight=weight,**rep)
            attempts.append(detail)
            detail['direction_status']='dual_converged' if rep['optimized'] else 'approximate_dual'
            if not np.isfinite(dx).all():
                damping*=4;continue
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                params=physical_parameters(d)+alpha*dx[-count:]
                if np.any(params<lo-5e-9) or np.any(params>hi+5e-9):
                    continue
                params=np.clip(params,lo,hi)
                nxt=(float(params[2]) if count>=3 else d[0],float(params[0]),float(params[1]),
                     float(params[3]) if count==4 else d[3])
                y=x+alpha*dx[:-count]
                na=field(ports,nxt,t,proj.mid,space)
                ng=design.mean_metric(na,y)
                loss=band.objective(na,y,ng,w,OPTIONS)[0]
                if not np.isfinite(loss) or not restoration and loss>=current_loss:
                    continue
                oa=observe(na,y,ng,nxt[3])
                if not restoration and not geo.sample_feasible(oa):
                    wall=True;continue
                nb=field(ports,nxt,tc,uc,space)
                nref=field(ports,nxt,tc,proj.mid,space)
                ngc=design.mean_metric(nref,y)
                ob=observe(nb,y,ngc,nxt[3])
                trial=(oa,ob)
                if not all(np.isfinite(list(proj.compact(o).values())).all() for o in trial):
                    continue
                feasible=all(map(geo.sample_feasible,trial))
                if not feasible:
                    wall=True
                    if not restoration or max(map(proj.violation,trial))>=oldv*(.8 if attempt<3 else .99999):
                        continue
                x,d,a,b,gt,gc,obs=y,nxt,na,nb,ng,ngc,trial
                item=save(it,d,x,gt,gc,obs,'restore' if restoration else 'feasible_descent',
                          dict(**detail,alpha=alpha,old_loss=float(current_loss),new_loss=float(loss)))
                if feasible and (best is None or ob['gram']<best[0]):
                    best=(ob['gram'],x.copy(),d,item)
                damping=max(1e-9,damping*(.7 if alpha<.25 else .45))
                if not restoration:
                    descent_steps+=1
                accepted=True;break
            if accepted:break
            damping*=5
        if not accepted:
            proj.emit('placement_stalled',space=space,it=it,attempts=attempts)
            break
    if best is None:
        raise ArithmeticError('No feasible placement and field at this level')
    proj.emit('placement_selected',space=space,chosen=best[3],feasible_descent_steps=descent_steps,requested_feasible_descent_steps=steps,acceptance_sha=arc.hashfile(log))
    return best[1],best[2],best[3]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('--manifest','--screen','--work'):
        p.add_argument(arg,type=Path,required=True)
    p.add_argument('--early',type=Path)
    p.add_argument('--data',type=Path)
    p.add_argument('--cut',type=float)
    p.add_argument('--half-turn',type=int,choices=(0,1))
    p.add_argument('--moving-cut',action='store_true',help='Before freezing, also fit the receiving latitude within a paid cap strip')
    p.add_argument('--initial-seed',type=Path,help='Use the actual earlier fine seed NPZ with its sibling early-seeds.json')
    p.add_argument('--moving-length',action='store_true',help='With --moving-cut also design physical bridge length inside the screened span')
    p.add_argument('--support-reserve',type=float,default=.14,
                   help='Sampled bridge W floor, strictly above the physical .113 reach radius; default .14')
    p.add_argument('--design-steps',type=int,default=80)
    p.add_argument('--frozen-steps',type=int,default=60)
    p.add_argument('--peak-steps',type=int,default=0,help='Extra actual two-grid minimax steps on the same finest field and frozen metric')
    p.add_argument('--top',type=int,default=3)
    o=p.parse_args()
    if min(o.design_steps,o.frozen_steps,o.top)<1:
        p.error('Positive solve counts required')
    if o.peak_steps<0:
        p.error('Nonnegative spectral refinement count required')
    if not (.113<o.support_reserve<=.14):
        p.error('The bridge support reserve must lie in (.113,.14]')
    if o.moving_length and not o.moving_cut:
        p.error('--moving-length requires --moving-cut')
    global WIDTH
    WIDTH=mod('3f95_short_arc_length_column') if o.moving_length else None
    geo.LIMITS['support']=o.support_reserve
    o.work.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='placed-arc-',dir=o.work))
    data=o.data or out/'m12-prefix-data.npz.gz'
    if o.data is None:
        rec=mod('2ecf-r262-four-field-reconstruction')
        rec.fetch_blob(rec.PREFIX_BLOB,3112330,rec.PREFIX_SHA,data)
    original=arc.ArcPorts(o.manifest,data)
    screen=json.loads(o.screen.read_text())
    if ((original.payload_sha,original.manifest_sha)!=(proj.PAYLOAD,proj.MANIFEST)
        or screen['donor_sha']!=original.payload_sha or screen['schema']!='whole-cap-two-D3-registrations-screen-v1'
        or screen['early_sha']!=(arc.hashfile(o.early) if o.early else None)):
        raise ValueError('Actual donor, registration screen or old cap certificate changed')
    caps=reg.cut_data(original,o.early)
    derivative=None
    if o.moving_cut:
        if o.early is None:
            p.error('--moving-cut requires the actual earlier-cap certificate')
        derivative=mod('3f95_short_r349_native_cut_derivative').right_cut_derivative
    warm=initial_field(o.initial_seed,o.screen,o.early,original) if o.initial_seed else None
    selection=screen
    if warm is not None:
        rows=[r for r in screen['rows'] if tuple(r['design'])==warm['physical']
              and r['registration_half_sector']==warm['rotation']]
        if len(rows)!=1:
            raise ValueError('The actual earlier seed has no unique source registration')
        selection=dict(screen,rows=rows)
    seed,box=choose(selection,caps,o.cut,o.half_turn,o.moving_cut)
    if WIDTH is not None:
        lengths=[r['design'][3] for r in screen['rows']]
        box['length_interval']=[min(lengths),max(lengths)]
        if min(lengths)<=0:
            raise ValueError('Only positive actual screened bridge lengths are supported')
    d=tuple(seed['design']);rotation=seed['registration_half_sector']
    ports=reg.registered(original,rotation)
    # The end-window sites in the common grid use the selected physical L.
    proj.D=d
    common=proj.common_grid(ports)
    if warm is None:
        x=np.zeros((proj.DYNAMIC[0][0]-1)*(3*proj.DYNAMIC[0][1]+2))
        warm_receipt=None
    else:
        old_r,old_m=warm['space']
        new_r,new_m=proj.DYNAMIC[0]
        if new_r!=old_r or new_m<old_m:
            raise ValueError('Expected the same radial spline space and extra angular channels')
        padding=np.zeros((new_r-1,3*new_m+2))
        padding[:,:3*old_m+2]=warm['x'].reshape(old_r-1,3*old_m+2)
        x=padding.ravel()
        warm_receipt={k:v for k,v in warm.items() if k!='x'}
        warm_receipt['transferred_coefficient']=design.arrsha(x)
    proj.emit('real_placed_seed',initial_field=warm_receipt,bridge_trial_limits=geo.LIMITS,continuous_support_radius=.113,screen_sha=arc.hashfile(o.screen),early_sha=screen['early_sha'],seed=seed,
              box=box,common_grid=proj.grid_sha(*common),native=native_checks(ports,d,proj.DYNAMIC[0],x,derivative),
              schur=joint.self_test(),dynamic=proj.dynamic.self_test(),geometry=geo.self_test())
    prior=proj.DYNAMIC[0]
    for space in proj.DYNAMIC:
        if prior!=space:
            x=design.transfer(x,prior,space)
        x,d,row=runlevel(ports,d,box,space,x,out/('variable-'+str(space[0])),common,rotation,o.design_steps,o.top,derivative)
        prior=space
    # Only this process's private imported fixed-stage module is configured.
    # Every subsequent level uses the same chosen placement and registration.
    proj.D=d
    if WIDTH is not None:
        # The common design grid remains fixed while L moves. On freezing, also
        # include the new physical endpoint-window nodes in every fixed level.
        prior_grid=proj.grid_sha(*common)
        final_grid=proj.common_grid(ports)
        common=(np.union1d(common[0],final_grid[0]),common[1])
        proj.emit('frozen_width_observer',design_grid=prior_grid,common_grid=proj.grid_sha(*common),
                  final_length=d[3],added_physical_end_sites=True)
    original_metric_id=proj.metric_id
    proj.metric_id=lambda *args:proj.identity(dict(base=original_metric_id(*args),
        registration=rotation,registration_source=arc.hashfile(HERE/'3f95_short_arc_registrations.py')))
    frozen=(prior,x.copy())
    target=proj.metric_id(ports,*frozen,'frozen')
    common_g=design.target_frozen(ports,d,common[0],*frozen)
    packet=design.save_field(out,'fixed-target',x=x,space=prior,physical=d,rotation=rotation,
                             donor=ports.payload_sha,target_sha=target,t=common[0],g=common_g)
    proj.emit('freeze_placed_once',physical=d,rotation=rotation,target_sha=target,
              common_target_sha=design.arrsha(common_g),file_sha=packet['sha'],source=row['field_sha'])
    final=[]
    for space in proj.FROZEN:
        x=design.transfer(x,prior,space)
        stage=proj.Stage(ports,dict(box['cap'],L=d[3]),space,out/('frozen-'+str(space[0])),common,frozen)
        x,r=stage.run(x,o.frozen_steps,o.top)
        if r['target_sha']!=target or r['common_target_sha']!=design.arrsha(common_g):
            raise ArithmeticError('The frozen target changed')
        seams=proj.seam(ports,space,x,common[1])
        proj.emit('fixed_placed',physical=d,rotation=rotation,target=target,selected=r,two_jets=seams)
        final.append(r);prior=space
    if o.peak_steps:
        minimax=mod('3f95_short_arc_frozen_spectral')
        proj.emit('fixed_spectral_jacobian',**minimax.self_test())
        spectral_stage=proj.Stage(ports,dict(box['cap'],L=d[3]),prior,out/('minimax-'+str(prior[0])),common,frozen)
        x,r=minimax.refine(proj,spectral_stage,x,o.peak_steps,o.top)
        if r['target_sha']!=target or r['common_target_sha']!=design.arrsha(common_g):
            raise ArithmeticError('The spectral step changed the frozen metric')
        proj.emit('physical_spectral',selected=r,two_jets=proj.seam(ports,prior,x,common[1]))
        final.append(r)
    proj.emit('finished',physical=d,rotation=rotation,box=box,target=target,selected=final,
              scope='Actual sampled bridge candidates; continuous donor/bridge Gram and reach require separate certificates.')


if __name__=='__main__':
    main()
