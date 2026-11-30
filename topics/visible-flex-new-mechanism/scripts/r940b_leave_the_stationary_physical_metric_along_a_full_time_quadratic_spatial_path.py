"""Leave the stationary physical B11 metric along a rigid-free spatial field with a real quadratic compensation."""
import argparse,json
from pathlib import Path
from math import pi
import numpy as np
from scipy.spatial import cKDTree
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import within,between
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration,diameter
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import (
    formulate,modes,fields,quartic,metric_time_bounds,sites)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def label(g,i):return [str(g.names[i]),*g.material[i].tolist()]


def eigmax(A):return np.max(abs(np.linalg.eigvalsh(A)),axis=-1)


@measured('B11_compensated_fixed_metric_real_physical_trials_and_nuclear_material_witness')
def score(g,ids,U,V,step,sign,D,ng=7):
    y=g.Y[ids];h=g.metric[ids];P=y[:,0];cu=sign*U
    coeff=quartic(y,cu,V);amp=step*D
    X=P-P.mean(axis=0)
    Y=P+amp*cu[:,0]+amp*amp*V[:,0];Y-=Y.mean(axis=0)
    M=Y.T@X/len(X);sv=np.linalg.svd(M,compute_uv=False)
    d2=np.mean(np.sum(X**2+Y**2,axis=1))-2*sv.sum()
    peak=0.;curv=0.;check=0.
    for a in np.linspace(0.,amp,ng):
        z=y+a*cu+a*a*V
        E,K,_,_,_=spectra(z,h);peak=max(peak,float(np.max(abs(E))));curv=max(curv,float(.1*D*np.max(abs(K))))
        expected=sum(a**i*A for i,A in enumerate(coeff))
        check=max(check,float(np.max(abs(np.linalg.eigvalsh(expected)-E))))
    if not np.isfinite([peak,curv,d2,check]).all() or check>2.e-7:raise ArithmeticError('quartic physical Gram mismatch')
    return dict(amplitude_parameter=amp,sign=sign,rms_lower=float(np.sqrt(max(0.,d2))),
                sampled_eta=peak,curvature_ratio=curv,quartic_check=check,
                covariance_skew=float(np.max(abs(M-M.T))),
                minimum_symmetric_cross_covariance=float(np.linalg.eigvalsh((M+M.T)/2)[0]))


@measured('B11_two_signed_normal_balls_and_both_orders_on_a_true_quadratic_spatial_phase')
def geometry(g,z,D):
    T=z[:,1:3];N=np.cross(T[:,0],T[:,1]);length=np.linalg.norm(N,axis=1)
    if length.min()<=1.e-10:raise ArithmeticError('unresolved regularity')
    N=N/length[:,None]*g.orientation[:,None];P=z[:,0];tau=.1*D
    M=np.flatnonzero(g.moving);H=np.flatnonzero(~g.moving);X=P[M];Z=P[H]
    tx=cKDTree(X);tz=cKDTree(Z);pairs=[]
    for s in (-1,1):
        for label0,a,src,tar in (('moving/moving',within(X,tx,N[M],s*tau),M,M),
              ('cap/cap',within(Z,tz,N[H],s*tau),H,H),
              ('moving/cap',between(X+s*tau*N[M],tz,False),M,H),
              ('cap/moving',between(Z+s*tau*N[H],tx,False),H,M)):
            i=int(src[a['source']]);j=int(tar[a['target']])
            d=P[j]-P[i];defect=float(2*s*tau*N[i]@d-d@d)
            pairs.append(dict(kind=label0,sign=s,source=label(g,i),target=label(g,j),defect=defect))
    return max(pairs,key=lambda z:z['defect']),pairs


@measured('B11_whole_time_Gram_envelope_on_the_finer_spatial_grid_and_ordered_physical_replay')
def full(g,f,U,V,amp,sign,D,history):
    n=g.n;idx=np.arange(n);u=sign*fields(g,idx,f,U);v=fields(g,idx,f,V);y=g.Y
    # The floating Bernstein estimate covers the entire scalar time interval at each
    # spatial sample in exact arithmetic. It is not a spatial or roundoff certificate.
    cap,edges=metric_time_bounds(quartic(y,u,v),amp,16)
    p=int(np.argmax(cap));keep=sites(g,650)
    reports=[];largest=0.;defect=-np.inf;maxlo=0.;maxhi=0.;phase0=None
    for a in np.linspace(0.,amp,9):
        z=y+a*u+a*a*v
        E,K,_,_,N=spectra(z,g.metric);kv=np.max(abs(K),axis=1);i=int(np.argmax(kv))
        worst,pairs=geometry(g,z,D);lo=0.;hi=0.
        if a:
            reg=registration(y[keep,0],z[keep,0],30);lo=reg['lower'];hi=reg['finite_upper']
        # Physical previous phase rows were recorded in a co-moving angular chart;
        # convert to the common phase-zero material labels before using them here.
        old=[]
        for q in history:
            j,k=q['turn']
            if k!=g.angles:raise ValueError('material angular rule changed')
            src,tgt=q['source'],q['target']
            if q['source_label']!=label(g,src) or q['target_label']!=label(g,tgt):raise ValueError('parent labels mismatch')
            h,l=g.shift(np.array([src,tgt]),j)
            d=z[l,0]-z[h,0];nrm=N[h]*g.orientation[h]
            old.append(dict(branch=q['branch'],parent_phase=q['turn'],source_material=label(g,h),target_material=label(g,l),
                            sign=q['sign'],defect=float(2*q['sign']*.1*D*(nrm@d)-d@d)))
        phase=dict(a=a,eta=float(np.max(abs(E))),curvature_ratio=float(kv[i]*.1*D),curvature_site=label(g,i),
                   worst_ordered_ball=worst,all_orders=pairs,carried_contacts=old,
                   lower=lo,upper_on_these_material_labels=hi)
        reports.append(phase);largest=max(largest,phase['curvature_ratio'])
        defect=max(defect,worst['defect'],max((v0['defect'] for v0 in old),default=-np.inf))
        maxlo=max(maxlo,lo);maxhi=max(maxhi,hi)
        if a==0:phase0=phase
    return dict(floating_all_time_sampled_metric_envelope=float(cap[p]),envelope_site=label(g,p),
                maximum_time_edge_metric=float(edges.max()),curvature_ratio=largest,ball_defect=defect,
                actual_phases=reports,material_lower=maxlo,material_sample_ratio=maxlo/D,
                sampled_upper=maxhi,number_material_labels=len(keep),spatial_labels=n,
                phase_zero_metric_error=phase0['eta'],phase_zero_curvature=phase0['curvature_ratio'],
                phase_zero_ball=phase0['worst_ordered_ball']['defect'])


def brief(r):return {k:v for k,v in r.items() if k!='actual_phases'}


@measured('B11_complete_phase_zero_sampled_diameter_and_geometry_scale')
def phase_zero_diameter(g):
    return max(10.242913910879034,float(diameter(g.Y[:,0])[0]))


def main(donor,old,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(complete=False,source_run=46483652941,phase_family='stationary-B11-departure',fixed_metric=ID,
            spatial_accepts=0,map_accepts=0,continuous_metric_verified=False,continuous_reach_verified=False,
            continuous_D_upper_verified=False,strict_delta_E_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(a['exclusive_ns'] for a in SCIENCE.values())
        f=out/'summary.part';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'fields.part.npz';np.savez_compressed(f,**arrays);f.replace(out/'quadratic-physical-fields.npz')
    try:
        d=next(old.rglob('r940b-eleven-source-two-distinct-materials-and-spatial-time-fields.npz'))
        prev=json.loads(d.with_name('summary.json').read_text());bad=[]
        for name,r in prev['branches'].items():
            physical=[]
            for phase in r['held_out']['phases']:
                for q in phase['ordered_pairs']:
                    physical.append(dict(branch=name,turn=phase['turn'],**q))
            bad.append(max(physical,key=lambda q:q['defect']))
        w,_=actual(donor);basis=Fields();g=Samples(w,basis,22,40,.367);fine=Samples(w,basis,59,104,.681)
        D=phase_zero_diameter(fine);st['sampled_initial_diameter']=D
        f=formulate(g,D);mm=modes(f)
        st['rigid_gauge']={k:f[k] for k in ('dimension','retained','labels','centre_covariance')}
        arrays.update(ambient_centres=f['centres'],ambient_widths=f['width'],coordinate_origin=f['centre'],
                      gauge_training_indices=f['ii'],scale=np.asarray(D))
        st['training_modes']=[];rank=[]
        for i,mode in enumerate(mm):
            u=fields(g,f['ii'],f,mode['U']);v=fields(g,f['ii'],f,mode['V'])
            q={k:x for k,x in mode.items() if k not in ('U','V')};q['offers']=[];st['training_modes'].append(q)
            for sign in (-1,1):
                for step in (.0002,.0008,.003,.012,.04,.09,.17,.30):
                    try:obs=score(g,f['ii'],u,v,step,sign,D)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                        q['offers'].append(dict(error=str(e),sign=sign,step=step));continue
                    q['offers'].append(obs)
                    if obs['curvature_ratio']<=1.04:
                        rank.append((i,obs))
            save()
        selected=[]
        for limit in (1.e-4,.003,.025,.10,.25):
            good=[(i,s) for i,s in rank if s['sampled_eta']<=limit]
            if good:
                for item in sorted(good,key=lambda t:-t[1]['rms_lower'])[:2]:
                    if item not in selected:selected.append(item)
        st['finer_trials']=[];win=None
        for i,s in selected:
            a=s['amplitude_parameter'];sg=s['sign'];m=mm[i]
            try:r=full(fine,f,m['U'],m['V'],a,sg,D,bad)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                st['finer_trials'].append(dict(mode=i,a=a,sign=sg,error=str(e)));save();continue
            st['finer_trials'].append(dict(mode=i,a=a,sign=sg,result=r))
            # All physical admissibility tests here concern the listed finite labels.
            ok=(r['curvature_ratio']<=1 and r['ball_defect']<=3e-8 and
                r['floating_all_time_sampled_metric_envelope']<=.25 and r['material_lower']>1.e-7)
            if ok and (win is None or r['material_lower']>win[0]):
                win=(r['material_lower'],i,a,sg,r)
            save()
        if win:
            _,i,a,sg,r=win;st['spatial_accepts']=1
            st['adopted']=dict(mode=i,extent=a,sign=sg,**brief(r))
            arrays.update(U=mm[i]['U'],V=mm[i]['V'],extent=np.asarray(a),sign=np.asarray(sg))
        else:st['stop']='retained the exact stationary start after the tested nonconstant paths'
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','fixed_metric','spatial_accepts','map_accepts','adopted',
                'stop','sampled_initial_diameter','exclusive_scientific_ns')},default=listify,separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('donor',type=Path);p.add_argument('previous',type=Path);p.add_argument('output',type=Path)
    v=p.parse_args();main(v.donor,v.previous,v.output)
