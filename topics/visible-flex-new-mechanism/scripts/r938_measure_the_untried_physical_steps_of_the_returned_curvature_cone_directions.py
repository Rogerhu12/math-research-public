"""Read the genuinely untested finite positions of the two returned cone plans.

There is no master solve and no Cauchy integration. At equal observed radial
stations the diagonal metric is refitted to all angles. Curvature, phase and
support come from the same six derivatives of the one complete position.
"""
import argparse
import hashlib
import io
import json
import math
import time
import traceback
from pathlib import Path

import numpy as np

import r938_reduce_the_true_phase_and_curvature_of_the_returned_sphere_with_finite_position_cones as base

aff,donor,old,hard,prev,cap,native=base.aff,base.donor,base.old,base.hard,base.prev,base.cap,base.native
mother=aff.mother
NORM,DOT,A,T=base.NORM,base.DOT,base.A,base.T


def validated_plans(folder,receipt,initial,final,pins,physical_parent):
    c=initial.copy();line=[]
    for st,lock in zip(receipt['steps'],pins,strict=True):
        if (st['index']!=lock['stage'] or st['plan']!=lock['chosen_plan']
            or st['fraction']!=lock['accepted_fraction'] or st['proposals']!=lock['proposals']):
            raise ValueError('different signed packet of master directions')
        # The parent field inside each locked NPZ is itself the SHA256 of
        # the immediately preceding upstream state. Recreate those exact
        # original bytes before applying any direction from this stage.
        expected=physical_parent(c)
        if not st['accepted']:raise ValueError('unrecognized upstream accepted sequence')
        lastbase=c.copy();directions=[]
        for identity in st['proposals']:
            with np.load(old.checked(folder,identity),allow_pickle=False) as z:
                directions.append(dict(file=identity,dc=z['dc'].copy(),hc=z['hc'].copy(),
                    parent=str(z['parent']),labels=z['radial_labels'].copy()))
        if any(d['parent']!=expected for d in directions):raise ValueError('master references a different immediate state')
        k=st['plan'];c=c+st['fraction']*directions[k]['dc']
        line.append(dict(stage=st['index'],plan=k,fraction=st['fraction'],physical_parent_sha256=expected,file=directions[k]['file']))
    if not np.array_equal(c,final):raise ArithmeticError('four paid additions do not reproduce the frozen state')
    return lastbase,directions,line


def inherited_components(st,metrics,r):
    out=[]
    for v in st['trials']:
        if 'cone' not in v:continue
        z=v['cone'];f=np.array([z['common'],z['phase'],r*z['k']-1])
        out.append(dict(plan=v['plan'],f=v['fraction'],inner=f,inner_gain=(metrics-f)/metrics,
            direct=v.get('actual_metrics'),direct_gain=v.get('actual_common_gain'),
            tau_ratio=z['tau_ratio'],support_lower=z['support_lower']))
    return out


def dual_top(B,g):
    val,Q=np.linalg.eigh(B);g=(Q.swapaxes(-1,-2)@g[...,None])[...,0]
    gap=np.maximum(0.,val[...,1]-val[...,0]);lo=np.zeros_like(gap);hi=NORM(g)
    for _ in range(45):
        mid=(lo+hi)/2;d=np.maximum(mid,1e-150)
        up=np.hypot(g[...,0]/(gap+d),g[...,1]/d)>1
        lo=np.where(up,mid,lo);hi=np.where(up,hi,mid)
    d=np.maximum(hi,1e-14*np.maximum(1.,abs(val[...,1])))
    return val[...,1]+d+g[...,0]**2/(gap+d)+g[...,1]**2/d


def angular_caps(W,M,N,tau,nodes):
    # Whiten the actual lower metric once. The doubled-angle coefficient
    # map has size 3 x 2. Its singular radius multiplies the circular
    # segment distance, not the arc length or a first-difference estimate.
    C=aff.white(M)
    a,b,c=C[...,0,0,None],C[...,1,0,None],C[...,1,1,None]
    u=a*a*W[...,0,:];v=a*(b*W[...,0,:]+c*W[...,1,:])
    w=b*b*W[...,0,:]+2*b*c*W[...,1,:]+c*c*W[...,2,:]
    origin=((u+w)/2).reshape(-1,3)
    coeff=np.stack(((u-w)/2,v),axis=-1).reshape(-1,3,2)
    normal=N.reshape(-1,3);tau=tau.ravel();ct=np.sqrt(1-tau*tau)
    S=coeff.swapaxes(-1,-2)@coeff
    lip=np.sqrt(np.maximum(0.,np.linalg.eigvalsh(S)[:,1]))
    left=np.zeros(len(normal));right=np.full(len(normal),np.inf)
    active=np.arange(len(normal));report=[]
    for n in nodes:
        if not len(active):break
        z=2*np.pi*np.arange(n)/n
        dirs=np.stack((np.cos(z),np.sin(z)),axis=0)
        for j in range(0,len(active),600):
            ix=active[j:j+600]
            vec=origin[ix,:,None]+coeff[ix]@dirs
            nn=np.einsum('nij,ni->nj',vec,normal[ix]);wn=np.linalg.norm(vec,axis=1)
            tang=np.linalg.norm(vec-nn[:,None,:]*normal[ix,:,None],axis=1);an=abs(nn)
            capval=np.where(tang<=tau[ix,None]*wn,wn,ct[ix,None]*an+tau[ix,None]*tang)
            left[ix]=np.maximum(left[ix],capval.max(axis=1))
            right[ix]=np.minimum(right[ix],capval.max(axis=1)+lip[ix]*(1-math.cos(math.pi/n)))
        report.append([int(n),len(active),float(left.max()),float(right.max())])
        active=np.flatnonzero(right>=left.max()-2e-10)
    return dict(lower=float(left.max()),upper=float(right.max()),levels=report,
                upper_index=int(np.argmax(right)))


def diagnose(fs,reference,candidate,r,pre,settings,read,joint_clock,prior):
    out=[];pack=[];shared={float(q[0]):q[1:] for q in joint_clock}
    for k,f in enumerate(fs):
        m=base.Finite(f,reference,r,np.array([.04,.09,.08]),None,settings)
        new,pt=f.six(candidate);D,Z=base.grid_jets(new-m.j,f.d['p'])
        J1=m.J+D;G1=base.gram(J1);G0=m.G
        B=m.J@D.swapaxes(-1,-2);L=G0+B+B.swapaxes(-1,-2)
        if np.min(np.linalg.eigvalsh(L)[...,0])<=0:
            out.append(dict(layout=k,positive_lower_metric=False));continue
        W=m.W+Z-m.conn@D;C=aff.white(G0);P=C@m.J;P1=C@J1
        bore=P@P1.swapaxes(-1,-2);S=(bore+bore.swapaxes(-1,-2))/2
        b=(P1@m.N[...,None])[...,0]
        tilt=m.tau/np.sqrt(1-m.tau**2)
        violation=dual_top(-tilt[...,None,None]*S,b/2)
        full=np.sqrt(np.maximum(aff.eigend(base.gram(D),G0)[0][...,1],0.))
        q=prev.jmetric(f.d,new)
        actual_cos=DOT(m.N,q['N'])
        actual_sin=NORM(np.cross(m.N,q['N']))
        result=angular_caps(W,L,m.N,m.tau,[12,24,48,96,192,384])
        i,u=np.unravel_index(result['upper_index'],m.tau.shape)
        H=np.zeros_like(G0);h=np.asarray([shared[float(t)] for t in f.t])
        H[...,0,0]=h[:,None,0];H[...,1,1]=h[:,None,1]
        high=aff.eigend(G1,H)[0][...,1].max();low=aff.eigend(L,H)[0][...,0].min()
        phase=aff.high_pair(L,G1,np.zeros_like(L))[0].max(axis=1)
        pack.append((f.t,L,G1,phase))
        lo=np.array([m.pt[1,0,0,0],m.pt[2,0,0,1]])
        va=np.array([pt[1,0,0,0],pt[2,0,0,1]])
        pl=2*lo*va-lo**2
        if min(pl)<=0:raise ValueError('lower polar metric lost')
        oe=(max(va**2)-min(pl))/(max(va**2)+min(pl))
        pk=max(abs(pt[[3,5],0,0,2])/pl)
        cond=bool((np.linalg.eigvalsh(S)[...,0]>0).all() and violation.max()<=0 and
                  max(abs((va-lo)/lo))<=m.pttau)
        out.append(dict(layout=k,positive_lower_metric=True,curvature_caps=result,
            upper_tu=[float(f.t[i]),float(f.u[u])],curvature_upper_including_pole_prefix=max(result['upper'],pk,pre['sampled_k']),
            old_total_tangent_ratio=float((full/m.tau).max()),new_directional_violation_upper=float(violation.max()),
            true_normal_dot_min=float(actual_cos.min()),true_sine_ratio=float((actual_sin/m.tau).max()),
            effective_tilt_condition=cond,recentered_metric_upper=max(high-1,1-low,oe,pre['measured_metric']),
            same_grid_inner_phase=max(float(phase.max()-1),max(va**2)/min(pl)-1,pre['prefix_phase_upper']),
            measured=[read[k]['common'],read[k]['phase'],read[k]['k']]))
    joint_phase=max((z.get('same_grid_inner_phase',0.) for z in out),default=0.)
    groups={}
    for j,(t,*_) in enumerate(pack):
        for i,v in enumerate(t):groups.setdefault(float(v),[]).append((j,i))
    for ii in groups.values():
        if len(ii)<2:continue
        ls=[pack[j][1][i] for j,i in ii];gs=[pack[j][2][i] for j,i in ii]
        den=int(np.argmax([len(v) for v in ls]));j,i=ii[den]
        joint_phase=max(joint_phase,base.envelope_pair(den,ls,gs)*pack[j][3][i]-1)
    return dict(prior_same_plan_cone=prior,layouts=out,joint_recentered_inner_phase=float(joint_phase),
        angular_scope='Floating whole-direction bounds at all returned complete material tags; a new capped curvature claim requires the corresponding tilt condition. No interval or continuum material certification.')


def run(args,cfg,out,doc,save):
    pre,src,early=prev.read_inputs(args,cfg)
    hold=cfg['convex'];oldfit=json.loads(old.checked(args.convex,hold['summary']).read_bytes())
    if (oldfit['status']!='complete' or oldfit['accepted']!=3 or oldfit['state']!=hold['state'] or
        [v['file'] for v in oldfit['held']]!=hold['maps'] or oldfit['source']!=cfg['returned']['state']):
        raise ValueError('Different accepted complete convex sphere')
    with np.load(old.checked(args.convex,hold['state']),allow_pickle=False) as z:
        weights=z['coefficients'].copy();r=float(z['radius']);L=float(z['L'])
        if (str(z['source'])!=cfg['returned']['state']['sha256'] or str(z['physical_plans'])!=cfg['returned']['plans']['sha256']
            or not np.array_equal(z['radial_breaks'],cfg['blend']['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],cfg['blend']['angle_breaks'])
            or float(z['multiplier'])!=cfg['blend']['paid_multiplier']
            or float(z['spatial_amplitude'])!=cfg['blend']['spatial_amplitude']
            or float(z['donor_eta'])!=cfg['blend']['donor_eta'] or r!=.306
            or L!=float(np.nextafter(5*r,0.))):raise ValueError('Changed convex-position geometry')
    with np.load(old.checked(args.paid,cfg['returned']['plans']),allow_pickle=False) as z:plans=z['native_coefficients'].copy()
    with np.load(old.checked(args.returned,cfg['returned']['state']),allow_pickle=False) as z:
        steps=z['increments'].copy();etas=z['etas'].copy();four=z['old_four'].copy();oldr=float(z['original_radius'])
    with np.load(old.checked(args.hard,cfg['hard']['state']),allow_pickle=False) as z:radial=z['coefficients'].copy()
    with np.load(old.checked(args.cuts,cfg['cuts']['state']),allow_pickle=False) as z:ctrl=z['coefficients'].copy()
    room=oldfit['final_room']
    if room!=native.cap_room(oldr,r,[*etas,cfg['blend']['donor_eta']]):raise ValueError('changed global room')
    parent=cap.Canonical(src[-1],pre,early['held'][-1]['pole_cartesian_stretches'],early['held'][-1]['pole_shape'])
    context=(parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,cfg['blend'])
    PP=old.physical(pre,pre['j'],protected=True)
    flow=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
    pre['fmin']=float(native.test_flow(PP['X'],PP['N'],r,flow).min())
    pre['D_lower']=2*float(NORM(pre['j'][0]).max())
    pre['sigma_min']=float(DOT(PP['X'],PP['N']).min())
    pre['prefix_phase_upper']=2*7.712e-7/(1-7.712e-7)
    data=[hard.read_map(args.convex,m) for m in hold['maps']]

    opt=cfg['affine'];op=cfg['cone'];paid=cfg['signed']
    receipt=json.loads(old.checked(args.signed,paid['summary']).read_bytes())
    if (receipt['status']!='complete' or receipt['accepted']!=8 or receipt['state']!=paid['state']
        or [v['file'] for v in receipt['held']]!=paid['maps'] or receipt['source']!=hold['state']):
        raise ValueError('wrong eight-step position')
    with np.load(old.checked(args.signed,paid['state']),allow_pickle=False) as z:
        c=z['coefficients'].copy()
        if (str(z['parent'])!=hold['state']['sha256'] or float(z['radius'])!=r or float(z['L'])!=L
            or not np.array_equal(z['radial_breaks'],opt['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],opt['angle_breaks'])
            or str(z['global_room_exact'])!=receipt['room']['D_upper_exact']):
            raise ValueError('changed physical affine definition')

    cone=cfg['finite'];up=json.loads(old.checked(args.finite,cone['summary']).read_bytes())
    if (up['status']!='complete' or up['accepted']!=4 or up['state']!=cone['state']
        or up['source']!=paid['state'] or [v['file'] for v in up['held']]!=cone['maps']):
        raise ValueError('different four-step physical state')
    initial=c
    with np.load(old.checked(args.finite,cone['state']),allow_pickle=False) as z:
        c=z['coefficients'].copy()
        if (str(z['parent'])!=paid['state']['sha256'] or str(z['chart_base'])!=hold['state']['sha256'] or
            float(z['L'])!=L or float(z['radius'])!=r or str(z['global_room_exact'])!=up['room']['D_upper_exact'] or
            not np.array_equal(z['radial_breaks'],opt['radial_breaks']) or not np.array_equal(z['angle_breaks'],opt['angle_breaks'])):
            raise ValueError('affine physical chart changed')
    def physical_parent(coeff):
        raw=io.BytesIO()
        np.savez_compressed(raw,coefficients=coeff,parent=paid['state']['sha256'],chart_base=hold['state']['sha256'],
            L=L,radius=r,radial_breaks=opt['radial_breaks'],angle_breaks=opt['angle_breaks'],
            global_room_exact=aff.true_room(room,L,coeff)['D_upper_exact'])
        return hashlib.sha256(raw.getvalue()).hexdigest()
    if physical_parent(c)!=cone['state']['sha256']:raise ValueError('original state byte serialization differs')
    stagebase,dirs,path=validated_plans(args.finite,up,initial,c,cfg['physical_line']['locked_stages'],physical_parent)
    st=up['steps'][-1];idx=st['index'];sample=cfg['physical_line']
    first=np.asarray(up['final_budgets']);prior=np.asarray(st['before'])
    imported=[inherited_components(stage,np.asarray(stage['before']),r) for stage in up['steps']]
    doc.update(source=cone['state'],lineage=path,prior_components=imported,
               before=first,new_master_solves=0,new_Cauchy_integrations=0,repeated_old_physical_trials=0)
    if aff.true_room(room,L,c)!=up['room']:raise ArithmeticError('current certified ball changed')
    fs=[];repro=[]
    for i,(d,key) in enumerate(zip(data,cone['maps'],strict=True)):
        d['vp']=np.gradient(d['p'],d['t'],edge_order=2);f=aff.Affine(d,donor.pole_chart(d),L,opt);fs.append(f)
        j,pt=f.six(c);pol=donor.read_pole(pt)
        with np.load(old.checked(args.finite,key),allow_pickle=False) as field:
            if (not np.array_equal(d['u'],field['u']) or not np.array_equal(d['t'],field['t']) or
                    not np.array_equal(d['p'],field['p'].ravel())):raise ValueError('wrong material grid')
            errs=[float(NORM(x-field[k]).max()) for k,x in zip(('X','Xt','Xu','Xtt','Xtu','Xuu'),j,strict=True)]
            errs+=[float(np.max(abs(pol[k]-field[a]))) for k,a in [('pole','pole'),('pk','pole_shape'),('stretch','pole_cartesian_stretches')]]
        if max(errs)>2e-11:raise ArithmeticError('parent physical sphere not reproduced')
        repro.append(errs)
    doc['parent_six_and_polar']=repro;doc['trials']=[];save()
    tested={(int(v['plan']),float(v['fraction'])) for v in st['trials'] if 'actual_metrics' in v}
    known_plans=sorted({int(z['plan']) for z in st['trials']})
    if len(known_plans)!=2:raise ArithmeticError('expected two saved last-round physical directions')
    measured={};best=None
    def trial(plan,amp):
        nonlocal best
        tag=(int(plan),float(amp))
        if tag in tested or tag in measured:return
        # All new amplitudes refer to the original stage-three anchor. Gain
        # and selection refer to the later accepted four-step sphere 8b40.
        v=stagebase+amp*dirs[plan]['dc']
        rec=dict(plan=int(plan),fraction=float(amp),plan_file=dirs[plan]['file'])
        doc['trials'].append(rec)
        try:
            R=aff.true_room(room,L,v)
            vals,met,joint,clock=base.point_values(fs,v,r,pre)
            improvement=(first-met)/first
            gain=float(min(improvement));flowmin=min(x['flow'] for x in vals)
            rec.update(actual=met,relative=improvement,common_gain=gain,flow=flowmin,
                       room=R,actual_k=[x['k'] for x in vals],joint=joint)
            measured[tag]=gain
            if (gain>sample['tolerance'] and flowmin>sample['flow_floor'] and R['D_upper']<10*r
                    and (best is None or gain>best[0])):
                best=(gain,tag,v,vals,met,joint,clock,R)
                doc['provisional_state']=old.save_npz(out/'paid-physical-line-best.npz',coefficients=v,
                    parent=cone['state']['sha256'],plan_hash=dirs[plan]['file']['sha256'],stage=idx,plan=plan,
                    fraction=amp,L=L,radius=r,radial_breaks=opt['radial_breaks'],angle_breaks=opt['angle_breaks'])
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            rec['error']=repr(exc);measured[tag]=-np.inf
        save()
    for plan in known_plans:
        for amp in sample['unmeasured']:trial(plan,amp)
        # Extend a monotone finite line once when the original full step
        # still improves. Otherwise resolve the interior maximum near .032.
        m=max([(v,a) for (j,a),v in measured.items() if j==plan],default=(-np.inf,0.))
        if m[1]==max(sample['unmeasured']) and m[0]>0:trial(plan,sample['extension'])
        oldread={float(v['fraction']):float(np.min((first-np.asarray(v['actual_metrics']))/first))
                 for v in st['trials'] if v['plan']==plan and 'actual_metrics' in v}
        oldread[0.]=float(np.min((first-prior)/first))
        for _ in range(sample['refinements']):
            sched={**oldread,**{a:g for (j,a),g in measured.items() if j==plan}}
            x=sorted(sched);k=max(range(len(x)),key=lambda j:sched[x[j]])
            choices=[]
            if k:choices.append((x[k]-x[k-1],(x[k]+x[k-1])/2))
            if k+1<len(x):choices.append((x[k+1]-x[k],(x[k]+x[k+1])/2))
            if not choices:break
            trial(plan,max(choices)[1])
    if best is None:
        grant=0.;tag=(int(st['plan']),float(st['fraction']));v=c
        vals=up['held'];metrics=first;joint=up['joint_held'];R=up['room']
        with np.load(old.checked(args.finite,up['joint_clock_file']),allow_pickle=False) as g:
            jointclock=np.column_stack((g['t'],g['clock_squared'],g['normalized_angular_entry']))
    else:grant,tag,v,vals,metrics,joint,jointclock,R=best
    doc.update(accepted=bool(best is not None),final=metrics,joint_held=joint,room=R,
               selected=dict(plan=tag[0],original_fraction=tag[1],common_gain=grant))
    doc['state']=old.save_npz(out/'paid-physical-line-state.npz',coefficients=v,
        parent=cone['state']['sha256'],plan_hash=dirs[tag[0]]['file']['sha256'],plan=tag[0],fraction=tag[1],
        L=L,radius=r,radial_breaks=opt['radial_breaks'],angle_breaks=opt['angle_breaks'])
    doc['joint_clock_file']=old.save_npz(out/'paid-physical-line-shared-metric.npz',t=jointclock[:,0],
            clock_squared=jointclock[:,1],normalized_angular_entry=jointclock[:,2]);save()
    for i,f in enumerate(fs):
        j,pt=f.six(v);q=donor.read_pole(pt);P=prev.jmetric(f.d,j);O=cap.optimum(P['g'])
        deep,_=native.evaluate(f.d,pre,j,pt,r,flow,True);res=dict(vals[i])
        res.update(chord=deep['chord'],room=R,file=old.save_npz(out/f'paid-line-held-sphere-{i}.npz',
            t=f.t,u=f.u,p=f.d['p'][None],X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],
            pole=q['pole'],pole_shape=q['pk'],pole_cartesian_stretches=q['stretch'],
            clock_squared=O['a'],radius_squared=O['b']*f.d['p']**2))
        doc['held'].append(res);save()
    same=next((v for v in imported[-1] if v['plan']==tag[0] and v['f']==tag[1]),None)
    doc['normal_cap_read']=diagnose(fs,stagebase,v,r,pre,op,vals,jointclock,same)
    save()
    if best is not None:
        tt=np.unique(np.r_[A+.004,.3756476,.3783524,.383,.4916905,.9622193312,1.4732,T-.05,
            [h['worst_curvature'][0] for h in vals],[h['worst_common'][0] for h in vals]])
        for nu,h in sample['independent']:
            doc['checks'].append(aff.check_independent(context,opt,tt,nu,h,v));save()
    doc['status']='complete';save()
def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','paid','returned','convex','signed','finite','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns();doc=dict(status='entered',accepted=0,held=[],checks=[],steps=[],continuous_metric_or_tube=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tick
        p=out/'summary.json';tmp=p.with_suffix('.tmp')
        tmp.write_text(json.dumps(doc,allow_nan=False,default=donor.arrjson)+'\n');tmp.replace(p)
    save()
    try:run(a,cfg,out,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
