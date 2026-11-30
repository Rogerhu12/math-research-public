"""Use actual neighboring material positions to smooth both certified curvature peaks at the fixed metric."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r937_reversible_spatial_neighbor_averages_and_all_six_material_traces import Averages,DirectedAverage,specifications
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense,rows
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import pair_data,pair_values
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit,signed_checks
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_curvature,replay_pair,TAU2
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import put,costs

CURVATURE='dda13d19da2048ab2d6ffd48577ca1262f215482d4c3726f91baf755ffc1b8c5'


def anchors(receipt,F):
    t=[];p=[];normals=[];fixed=[]
    for band in receipt['radial_bands']:
        old=band['localized_real_kappa']['fixed_point_certificate']
        worst=max(old,key=lambda x:Q(x['tau2_kappa2'][0]))
        a,b=map(Q,band['radial_interval'])
        t0,p0=map(Q,worst['label'])
        z=F.bank.get(np.array([float(t0)]),np.array([2*np.pi*float(p0)]))[0]
        n=np.cross(z[1],z[2]);n/=np.linalg.norm(n);normals.append((a,b,n))
        for rec in old:
            if rec['reject']:
                ts,ps=map(Q,rec['label']);fixed.append((ts,ps,[float(Q(x)) for x in rec['tangent']]))
                t.append(float(ts));p.append(2*np.pi*float(ps))
        angles={Q(p['witness']['source'][1]) for p in band['pairs']}
        for rr in np.linspace(-.6,1.6,65):
            for v in angles|{p0}:
                for off in range(-6,7):
                    t.append(float(a)+rr*float(b-a));p.append(2*np.pi*(float(v)+off/512))
    labs=np.unique(np.column_stack((t,p)),axis=0)
    return labs,normals,fixed


def directions(F,normals):
    aa=[];owner=[]
    for j,(lo,a,b,hi,h,d,p,n) in enumerate(F.sources):
        k=min(range(len(normals)),key=lambda i:abs(float((a+b-normals[i][0]-normals[i][1])/2)))
        normal=normals[k][2]
        for matrix in (np.eye(3),np.outer(normal,normal)):
            arr=np.zeros_like(F.q);arr[3*j:3*j+3]=matrix;aa.append(arr.ravel());owner.append(k)
    return np.asarray(aa),np.asarray(owner)


def gallery_map(t):
    g,ix=np.unique(t,return_inverse=True)
    return tuple(x[ix] for x in target(g,np.zeros(3)))


def output_basis(F,t,p):
    return np.concatenate([F.basis(t[i:i+192],p[i:i+192]) for i in range(0,len(t),192)])


def lowdim(groups,A,where=None):
    return [(name,val,J@A.T) for name,val,J in groups if where is None or name in where]


def signed_linear_cuts(groups,owner,goal,trust):
    left=[];right=[];names=[]
    for k in set(owner):
        left.append(np.r_[owner==k,0.][None,:]);right.append(np.array([trust]))
    for tag,v,J in groups:
        if tag=='true_band':
            left.append(np.column_stack((J,-np.ones(len(v)))));right.append(-v)
        else:
            if tag=='gram':bound=np.full(len(v),goal['eta']+.002)
            elif tag=='dense_curvature':bound=np.maximum(0,v)+.002
            elif tag in ('dense_signed_ball','observed_ball'):bound=np.maximum(0,v)+.0006
            else:bound=np.maximum(0,v)+.0001
            left.append(np.column_stack((J,np.zeros(len(v)))));right.append(bound-v)
        names.append([tag,len(v)])
    z=linprog(np.r_[np.zeros(len(owner)),1],A_ub=np.vstack(left),b_ub=np.concatenate(right),
        bounds=[(0,trust)]*len(owner)+[(-.5,None)],method='highs')
    return (z.x[:-1] if z.success else None),dict(trust=trust,status=z.message,names=names,value=float(z.fun) if z.success else None)


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','true_peaks','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,accepted=None,models=[],trials=[],whole_reach=False,whole_metric=False)
    try:
        W=restore(a,a.radius_sha);base=W.registered
        with checked(a.true_peaks,CURVATURE) as f:verified=json.loads(member(f,'summary.json'))
        if verified['source_steps']!=28 or not verified['strict_principal_curvature_obstruction']:raise ValueError('wrong actual source curvatures')
        sources=specifications(verified);F=Averages(base,sources);labs,N,K=anchors(verified,F);A,owner=directions(F,N)
        labels,Y,t,p,_=W.survey(12,128);mapping=gallery_map(t);gmap=gallery_map(labs[:,0])
        observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        ph=np.linspace(0,np.pi,11);old,sw=measure(base,observers,ph)
        R=max(float(TAU2)**.5,max(z['tau'] for z in sw))
        dense=Dense((t,p),Y,mapping,R);gy=F.bank.get(labs[:,0],labs[:,1]);gallery=Dense(labs.T,gy,gmap,R)
        idmap={v:i for i,v in enumerate(labels)};known=[]
        for a0 in W.radius_already_tested:
            if a0['reject']:
                i,j=[idmap[tuple(map(Q,a0[k]))] for k in ('source','target')]
                known.append((i,j,a0['reflected'],a0['sign'],0.))
        lim,info=sampled_limit(dense)
        pair=known+lim;v0,J=pair_data(F,dense,pair);checks=signed_checks(F,dense,pair,J)
        st.update(actual_input=28,sources=[[str(z) for z in r] for r in sources],original_dense=dense.stats,source_radius=R,
            original_gallery=gallery.stats,certified_fixed_directions=len(K),original_limiting=info,original_pair_ratios=v0[:len(known)].tolist(),
            signed_checks=checks);put(a.out/'summary.json',st)
        if not all(x['passes'] for x in checks):raise ArithmeticError('stable signed spatial-averaging derivative failed')
        groups=lowdim(rows(F,dense),A)
        extra=lowdim(rows(F,gallery),A,{'dense_curvature'})
        groups.extend(('true_band',v,J) for _,v,J in extra);groups.append(('observed_ball',v0,J@A.T))
        gb=output_basis(F,labs[:,0],labs[:,1]);db=output_basis(F,t,p)
        # For the two true contact bands (including all original rational peak labels)
        # use an independent spatial LP, plus measured direct isotropic/normal averages.
        models=[]
        for trust in (.3,.7,1.):
            v,report=signed_linear_cuts(groups,owner,dense.stats,trust);st['models'].append(report)
            if v is not None:models.append((f'lp-{trust}',v))
        # Prescreen the full nonlinear curvature in each physical atom on its own band.
        best_by_band=[]
        for k in sorted(set(owner)):
            found=[];mask=np.abs(labs[:,0]-float((N[k][0]+N[k][1])/2))<3*float(N[k][1]-N[k][0])
            for j in np.nonzero(owner==k)[0]:
                qj=A[j].reshape(F.q.shape);yy=gy[mask]+gb[mask]@qj
                try:local=Dense(labs[mask].T,yy,tuple(z[mask] for z in gmap),R)
                except (ArithmeticError,np.linalg.LinAlgError):continue
                found.append((local.stats['curvature'],int(j)))
            best_by_band.append([j for _,j in sorted(found)[:4]])
        if len(best_by_band)==2:
            for j in best_by_band[0]:
                for k in best_by_band[1]:
                    v=np.zeros(len(A));v[j]=v[k]=1.;models.append((f'direct-{j}-{k}',v))
        keep=[]
        for kind,v in models:
            q=(v@A).reshape(F.q.shape);dY=db@q;gY=gb@q
            for alpha in (1.,.5,.25,.125,.0625):
                rec=dict(model=kind,line=alpha);st['trials'].append(rec)
                try:newg=Dense(labs.T,gy+alpha*gY,gmap,R)
                except (ArithmeticError,np.linalg.LinAlgError) as e:
                    rec['undefined_gallery']=str(e);continue
                rec['gallery']=newg.stats
                if newg.stats['curvature']>=gallery.stats['curvature']-.001:continue
                ny=Y+alpha*dY
                try:nd=Dense((t,p),ny,mapping,R)
                except (ArithmeticError,np.linalg.LinAlgError) as e:
                    rec['undefined_dense']=str(e);continue
                bv=pair_values(ny,pair,R)
                rec.update(dense=nd.stats,old_pairs=bv[:len(known)].tolist())
                if (nd.stats['eta']>dense.stats['eta']+.002 or nd.stats['rms']>dense.stats['rms']+.0007
                        or nd.stats['curvature']>max(1.,dense.stats['curvature'])+.0001
                        or nd.stats['ball_defect']>max(0.,dense.stats['ball_defect'])+.0001
                        or max(bv)>max(v0)+.0001):continue
                keep.append((newg.stats['curvature'],nd.stats['ball_defect'],alpha*q,rec))
        put(a.out/'summary.json',st)
        for _,__,q,rec in sorted(keep,key=lambda z:(z[0],z[1]))[:10]:
            field=F.with_q(q);new,ns=measure(field,observers,ph);rec['full']=costs(new)
            if not all(s['eta']<=o['eta']+.002 and s['rms']<=o['rms']+.0007 and s['k']<=max(1.,o['k'])+1e-6
                and s['ball']>=min(-1.e-10,o['ball']) and s['held']>=.3*s['D'] for s,o in zip(new,old,strict=True)):continue
            if not all(s['k']<=max(1.,o['k'])+1e-6 and s['ball']>=min(-1.e-10,o['ball']) for s,o in zip(ns,sw,strict=True)):continue
            R1=max(float(TAU2)**.5,max(z['tau'] for z in ns));ny=Y+db@q;gnew=Dense(labs.T,gy+gb@q,gmap,R1)
            nd=Dense((t,p),ny,mapping,R1);lim1,limstat=sampled_limit(nd)
            if gnew.stats['curvature']>=gallery.stats['curvature']-.001 or lim1[0][4]>lim[0][4]+.0001:continue
            physical=DirectedAverage(W,field);curve=[replay_curvature(physical,(u,p0),d) for u,p0,d in K]
            ordered=[replay_pair(physical,labels[i],labels[j],side) for i,j,side,sg,v in known+lim1[:5]]
            rec.update(deformed_gallery=gnew.stats,dense=nd.stats,original_exact_curvature=curve,
                       actual_replayed_hard_pairs=ordered,recaptured_limiting=limstat)
            old_peak=max(Q(v['tau2_kappa2'][0]) for b in verified['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'])
            if max(Q(v['tau2_kappa2'][1]) for v in curve)>=old_peak:continue
            st['accepted']=rec
            np.savez(a.out/'actual-smoothed-physical-shape.npz',q=q,sources=np.asarray(st['sources'],dtype=str));break
        st['complete']=True
    except Exception as ex:
        st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',st)
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),from_steps=st.get('actual_input'),
            initial=st.get('original_gallery'),models=st['models'],accepted=None if st['accepted'] is None else
            {k:st['accepted'][k] for k in ('model','line','deformed_gallery','original_exact_curvature','actual_replayed_hard_pairs')}),
            separators=(',',':')),flush=True)

if __name__=='__main__':main()
