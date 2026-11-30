"""Continue the actual twenty-ninth spatial step by varying the two retained displacement fields."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json
import numpy as np
from scipy.optimize import linprog
from r937_polish_the_two_retained_neighbor_displacements_and_witness_the_actual_diameter import Bands,points,fixed_labels,band_labels,diameter_certificate,peak_certificates,pair_certificate,SOURCE
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_correct_the_two_certified_curvature_peaks_by_spatial_neighbor_averages import gallery_map,CURVATURE
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense,rows
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import pair_data,pair_values
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit,signed_checks
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_curvature,TAU2
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import put,costs


class Survey:
    def __init__(self,F,labels):
        self.labels=labels;self.t,self.p=points(labels);self.mapping=gallery_map(self.t)
        self.B=np.concatenate([F.basis(self.t[i:i+256],self.p[i:i+256]) for i in range(0,len(labels),256)])
        self.Y=F.bank.get(self.t,self.p)+self.B[...,:3]+self.B[...,3:]

    def dense(self,q,r):
        return Dense((self.t,self.p),self.Y+self.B@q,self.mapping,r)


def lp(F,tables,ids,trust,eta_slack,radius,mode):
    n=F.q.size;A=[];rhs=[]
    for i,d in enumerate(tables):
        rr=rows(F,d)
        val,J=pair_data(F,d,ids[i]);rr.append(('limiting',val,J))
        for tag,v,J in rr:
            free=np.max(abs(J),axis=1)>1e-12
            if not np.any(free):continue
            v=v[free];J=J[free]
            if tag=='gram':
                bnd=np.full(len(v),d.stats['eta']+eta_slack) if mode=='reach' else np.full(len(v),d.stats['eta'])
                zcoef=np.zeros(len(v)) if mode=='reach' else -np.ones(len(v))
            elif mode=='reach':
                bnd=np.zeros(len(v));zcoef=-np.ones(len(v))
            else:bnd=np.maximum(0,v)+.0001;zcoef=np.zeros(len(v))
            A.append(np.column_stack((J,np.zeros((len(v),n)),zcoef)));rhs.append(bnd-v)
    eye=np.eye(n);Z=np.zeros(n);A.extend([np.column_stack((eye,-eye,Z)),np.column_stack((-eye,-eye,Z))]);rhs.extend((Z,Z))
    opt=linprog(np.r_[Z,np.full(n,1e-5),1.],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),
                bounds=[(-trust,trust)]*n+[(0.,trust)]*n+[(-.20,3.)],method='highs')
    return (opt.x[:n].reshape(F.q.shape) if opt.success else None),dict(mode=mode,trust=trust,status=opt.message,
                        predicted=float(opt.x[-1]) if opt.success else None)


def objective(tab):
    return max(max(d.stats['curvature']-1,d.stats['ball_defect']) for d in tab)


def endpoint_geometry(dense,survey,official,R,wide,wide_survey):
    labels=survey.labels
    r2,diam=diameter_certificate(wide_survey.labels,wide.P,official)
    cur,ball=peak_certificates(labels,dense,official,r2)
    return dict(diameter=diam,peaks=cur,pairs=ball,finite=dense.stats,
                strict_curvature=any(v['actual_radius_reject'] for v in cur),strict_pair=any(v['reject'] for v in ball))


def run(a):
    W=restore(a,a.radius_sha);F=Bands(W,a.parent)
    with checked(a.true_peaks,CURVATURE) as source:history=json.loads(member(source,'summary.json'))
    labels=fixed_labels(W.parent.base.edges,12,128);ix={x:i for i,x in enumerate(labels)}
    official,directed=F.collapsed()
    nets=[Survey(F,labels),Survey(F,band_labels(history,22,111,Q(1,3))),Survey(F,band_labels(history,31,131,Q(2,5)))]
    observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)];phase=np.linspace(0.,np.pi,11)
    initial,sw=measure(official,observers,phase)
    R=max(float(TAU2)**.5,max(z['tau'] for z in sw))
    test=np.unique(np.linspace(0,len(labels)-1,35,dtype=int))
    gap=float(np.max(abs(nets[0].Y[test]-official.field(nets[0].t[test],nets[0].p[test]))))
    if not np.isfinite(gap) or gap>1e-10:raise ArithmeticError('two-band reconstruction disagrees with the actual twenty-ninth shape')
    known=[(ix[tuple(map(Q,r['source']))],ix[tuple(map(Q,r['target']))],r['reflected'],r['sign'],0.)
           for r in W.radius_already_tested if r['reject']]
    fixed=[(Q(v['label'][0]),Q(v['label'][1]),[float(Q(x)) for x in v['tangent']])
          for b in history['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
    st=dict(actual_input_steps=29,sole_spatial_parent=SOURCE,original_material='R937 original eight-angle',
            reconstruction_gap=gap,active_matrices=len(F.active),steps=[],accepted=[],complete=False,whole_reach=False,whole_metric=False)
    save=lambda:put(a.out/'summary.json',st)
    try:
        for it in range(5):
            d=[g.dense(F.q,R) for g in nets];initial_values=[z.stats for z in d];ids=[]
            for j,x in enumerate(d):
                lim,info=sampled_limit(x);ids.append(lim+(known if j==0 else []))
            start=endpoint_geometry(d[2],nets[2],directed,R,d[0],nets[0])
            init_v=objective(d);itrec=dict(before=initial_values,actual_geometric_witness=start,models=[],trials=[],accepted=None)
            st['steps'].append(itrec);save()
            diagnostics=[]
            for j in range(3):
                vals,J=pair_data(F,d[j],ids[j])
                diagnostics.extend(signed_checks(F,d[j],ids[j],J))
            itrec['signed']=diagnostics;save()
            if not all(v['passes'] for v in diagnostics):raise ArithmeticError('true signed contact derivative failed')
            candidates=[]
            for trust in (.04,.16,.55):
                for mode in ('reach','gram'):
                    q,report=lp(F,d,ids,trust,.001,R,mode);itrec['models'].append(report)
                    if q is None:continue
                    for fraction in (1.,.5,.25,.125):
                        n=F.with_q(F.q+fraction*q)
                        try:nd=[v.dense(n.q,R) for v in nets]
                        except (ArithmeticError,np.linalg.LinAlgError):continue
                        obj=objective(nd);rec=dict(trust=trust,mode=mode,fraction=fraction,after=[v.stats for v in nd])
                        itrec['trials'].append(rec)
                        if any(gg.stats['eta']>dd.stats['eta']+.001 or gg.stats['rms']>dd.stats['rms']+.0004 for gg,dd in zip(nd,d,strict=True)):continue
                        if any(gg.stats[k]>max(lim,dd.stats[k])+.0001 for gg,dd in zip(nd,d,strict=True)
                               for k,lim in (('curvature',1.),('ball_defect',0.))):continue
                        improved=(obj<init_v-max(1e-6,min(.0002,.005*max(0.,init_v)))) or (obj<=max(0.,init_v)+1e-6 and
                                    sum(z.stats['eta'] for z in nd)<sum(z.stats['eta'] for z in d)-.0002)
                        if improved:candidates.append((obj,sum(z.stats['eta'] for z in nd),n,rec))
            save()
            for obj,e,n,rec in sorted(candidates,key=lambda z:z[:2])[:7]:
                actual,cen=n.collapsed()
                z,ns=measure(actual,observers,phase)
                rec['full']=costs(z)
                if not all(u['k']<=max(1.,v['k'])+1e-6 and u['ball']>=min(-1e-10,v['ball'])
                           and u['held']>=.30*u['D'] and u['eta']<=v['eta']+.001 and u['rms']<=v['rms']+.0004 for u,v in zip(z,initial,strict=True)):continue
                if not all(u['k']<=max(1.,v['k'])+1e-6 and u['ball']>=min(-1e-10,v['ball']) for u,v in zip(ns,sw,strict=True)):continue
                R1=max(float(TAU2)**.5,max(s['tau'] for s in ns))
                next_dense=[g.dense(n.q,R1) for g in nets]
                new=endpoint_geometry(next_dense[2],nets[2],cen,R1,next_dense[0],nets[0])
                # The original fixed-direction and ordered-pair strict successes at step 29 stay successful.
                old=[replay_curvature(cen,(t,p),direction) for t,p,direction in fixed]
                rr=[pair_certificate(cen,labels[i],labels[j],side,TAU2) for i,j,side,sg,_ in known]
                rec.update(current_geometry=new,twenty_directions=old,six_ordered_pairs=rr)
                if any(Q(v['tau2_kappa2'][1])>=1 for v in old) or any(Q(v['defect'][1])>=0 for v in rr):continue
                if objective(next_dense)>max(init_v,obj)+1e-6:continue
                if ((not start['strict_curvature'] and new['strict_curvature']) or
                        (not start['strict_pair'] and new['strict_pair'])):continue
                if start['strict_curvature'] and max(Q(z['actual_radius_kappa_squared'][1]) for z in new['peaks'])>max(Q(z['actual_radius_kappa_squared'][1]) for z in start['peaks'])+Q(1,100000):continue
                F,official,directed,initial,sw,R=n,actual,cen,z,ns,R1
                ctrl=dict(iteration=it,output_matrix_updates=F.q.tolist(),trust=rec['trust'],mode=rec['mode'],line=rec['fraction'],
                          original_peak=init_v,finite_peak=objective(next_dense),strict_curvature=new['strict_curvature'],strict_pair=new['strict_pair'])
                st['accepted'].append(ctrl);itrec['accepted']=ctrl
                np.savez(a.out/'actual-two-band-spatial-operand.npz',sources=np.array([[str(r) for r in row] for row in actual.sources]),q=actual.q)
                save();break
            print('two-band actual step',it,itrec['accepted'],flush=True)
            if itrec['accepted'] is None:break
        st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save()
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),source_steps=29,accepted=st['accepted'],
            observed=[(v['before'],v['actual_geometric_witness']) for v in st['steps']]),separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','out'):ap.add_argument(k,type=str if k=='radius_sha' else Path)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);run(args)
