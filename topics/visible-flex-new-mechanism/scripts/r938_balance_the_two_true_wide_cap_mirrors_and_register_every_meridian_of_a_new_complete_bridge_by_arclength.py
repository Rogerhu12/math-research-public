"""Use opposite cap anisotropy and true independent meridian roots to change the whole constrained wide annulus."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import least_squares
import r938_recover_each_middle_radius_from_the_shared_physical_length_of_a_full_spatial_wide_meridian as law
import r938_design_the_wide_meridian_radius_from_the_two_mean_shape_fluxes_and_the_original_hard_metric_jets as ref
import r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder as prior

gate=ref.phase.gate
old=law.old


def prior_position_bounds(old_run,native):
    eps=gate.a(Q(1,1000000));radius=gate.a(Q(277,1000));out=[]
    for family in old_run['physical_families']:
        cap=family['cap'];B=(arb(5)/gate.a(float(cap[1]))).upper()
        left,_=gate.native_rim(native,cap,50,1/512,4);right=gate.upper_rim(cap,1.,4)
        lower=arb(0);mark=None
        for j in range(4):
            # Passing a zero comparator returns the hard lower estimate as the first component.
            gap,_=gate.comparison(left[j],right[j],B,arb(0)+1,arb(0))
            value=(gap+1).lower()
            if value>lower:lower=value;mark=j
        X=family['independent'][-1]['nine_point_upper_chain']['points']
        d=[gate.norm([gate.a(Q(float(y))-Q(float(x))) for x,y in zip(A,C)]) for A,C in zip(X,X[1:])]
        def upper(delta):
            q=[(v+2*gate.a(delta))/(2*radius) for v in d]
            if any(not v<1 for v in q):return None
            return sum((2*radius*v.asin() for v in q),arb(0)).upper()
        U=upper(Q(0));target=(lower*((1-eps)/(1+eps)).sqrt()).lower()
        u,v=Q(0),Q(1,8)
        for _ in range(32):
            m=(u+v)/2;w=upper(m)
            if w is not None and w<target:u=m
            else:v=m
        out.append(dict(cap=cap,mark=mark,hard_global_distance_lower=str(lower),spatial_global_distance_upper=str(U),
            any_reference_epsilon_lower=str(((lower**2-U**2)/(lower**2+U**2)).lower()),
            neighborhood=str(u),final_gap=str((target-upper(u)).lower())))
    return out


def choose_cap(lower,seed):
    start=np.asarray(seed,dtype=float)
    def residual(x):
        S,H,theta,ratio=x;h=theta/ratio
        budget=law.mirror_charges(lower,S,H,theta,h)
        return np.r_[4*(budget[0]-budget[1]),.72*(budget.mean()-1.23),
                     .39*(S-start[0]),.85*(H-start[1]),.4*(theta-start[2]),.075*(ratio-start[3])]
    ans=least_squares(residual,start,bounds=([.97,1.36,.49,.92],[1.57,1.49,.79,1.52]),max_nfev=50)
    S,H,q,v=ans.x
    return (S,H,q,q/v,0,1.),dict(nfev=int(ans.nfev),charges=law.mirror_charges(lower,S,H,q,q/v).tolist())


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['equal'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='checking the paid chains on the preceding three images',caps=[],old_spatial_fits=0,old_metric_LPs=0)
    def get(slot,key):
        pin=cfg[slot][key];path=args.input/slot/pin['name'];raw=path.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Paid input identity changed')
        if path.suffix=='.json':return json.loads(raw)
        with np.load(path,allow_pickle=False) as f:return {k:f[k] for k in f.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        path=out/name;np.savez_compressed(path,**fields);b=path.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        ctx.prec=132;oldrun=get('midpoint','summary')
        native=get('native','samples');definition=get('native','definition');ring=50;lo=1/512
        doc['prior_directed_bounds']=prior_position_bounds(oldrun,native);save()
        src,seams=ref.build.trace_table(native,1.,ring,lo)
        ax=old.left_traces(src,lo,np.array([0.,np.pi/2]),1.)
        hard=native['jets'][:ring+1,:,::o['shoulder_stride']];F=np.moveaxis(hard,1,0).reshape(6,-1,3)
        LN,_,_,kleft,_=prior.diam.fit.W.geometry(F);belt=F[0,:hard.shape[2]].copy();belt[:,2]=0.
        worku=2*np.pi*(np.arange(o['work_angles'])+.17)/o['work_angles'];worky=np.linspace(0.,1.,o['work_rows'])
        for j,seed in enumerate(o['cap_seeds']):
            cap,fit=choose_cap(ax,seed);S,H,theta,h,axis,_=cap;M=o['angle_cells']
            row=dict(cap=list(cap),hard_selection=fit,lengths=[],trials=[],final=[]);doc['caps'].append(row);save()
            raw,den,coverage=ref.phase.geom_envelope(native,cap,ring,lo,1.,M)
            row['full_angular_geometry']=archive(f'opposed-cap-{j}-all-angle-upper-envelope.npz',cap=cap,raw=raw,den=den)
            chosen=None
            for ell in o['lengths']:
                prof,st,design=ref.design(definition['controls'],native['t'][ring],cap,ell)
                record=dict(length=ell,design=design);row['lengths'].append(record)
                if design['actual_signed_mean']['strict']:save();continue
                tab=ref.phase.cells(prof,st,5,Q(1,5))
                ok,margin,_=ref.phase.certificate(tab,Q(0),Q(1042,100))
                if not ok:record['K_failed']=True;save();continue
                phase_ok,gap,offset=ref.lower_by_phase(tab,prof.bounds[1][1][0],M,raw,den,49)
                record.update(phase=phase_ok,phase_gap=gap,limiting_offset=offset,K_margin=margin);save()
                if not phase_ok:continue
                winners=[]
                for sign in (-1,1):
                    world=law.EqualLength(src,cap,lo,1.,worku,length=ell,sign=sign,order=o['work_order'],radius_window=o['radius_window'])
                    for si,p in enumerate(o['shapes']):
                        p=np.asarray(p,float);trial=dict(length=ell,sign=sign,shape=si)
                        try:
                            xx,W=world.field(p,worky);E,F1,G,k,T,J=old.measurements(W)
                            err=old.spectral(E,F1,G,prof.read(xx,st)[1]);R=np.linalg.norm(W[0],axis=-1).max()
                            ch=old.chains(W[0],H/5,9);short=ch['value'] if ch is not None else ell
                            score=max(R,H)/5*float(abs(k).max())+1.5*err.max()+3*max(0.,1-short/ell)+8*max(0.,R-1.49)+4*max(0.,-J.min())
                            trial.update(score=float(score),k=float(abs(k).max()),R=float(R),relative=float(err.max()),chain=float(short),
                                         orientation=float(J.min()),roots=world.diagnostics)
                            winners.append((float(score),si,sign))
                        except (ArithmeticError,ValueError,FloatingPointError) as ex:trial['issue']=str(ex)
                        row['trials'].append(trial)
                save()
                if winners:
                    chosen=ell,prof,st,min(winners);break
            if chosen is None:continue
            ell,prof,st,(score,si,sign)=chosen;p=np.asarray(o['shapes'][si],float)
            row.update(selected=[ell,si,sign],profile=archive(f'opposed-cap-{j}-complete-profile.npz',knots=prof.x,metric=st,cap=cap,length=ell))
            tt,uu=np.meshgrid(np.linspace(0,theta,31),2*np.pi*np.arange(100)/100,indexing='ij')
            X,N=prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            fixed=(np.vstack((F[0],belt,X.reshape(-1,3))),np.vstack((LN,LN[:len(belt)],N.reshape(-1,3))))
            K0=max(abs(kleft).max(),np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta)))
            for i,(nr,nu,shift,order) in enumerate(o['held']):
                u=2*np.pi*(np.arange(nu)+shift)/nu;y=(1-np.cos(np.linspace(0,np.pi,nr)))/2
                w=law.EqualLength(src,cap,lo,1.,u,length=ell,sign=sign,order=order,radius_window=o['radius_window'])
                try:
                    x,W=w.field(p,y);Y,inv=law.physical_arclength_grid(w,p,y,u,order+8)
                    E,F1,G,k,T,J=old.measurements(Y);err=old.spectral(E,F1,G,prof.read(y,st)[1])
                    cf=old.chains(W[0],H/5,9);cm=old.chains(Y[0],H/5,9)
                    def endpoint(k,a):
                        b=np.stack([a[ii,jj] for ii,jj in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
                        return abs(Y[:,k]-b).max(axis=(1,2)).tolist()
                    row['final'].append(dict(physical=prior.physical(W,x,u,fixed,K0),relative=float(err.max()),
                        maximum_arclength_E_error=float(abs(E-1).max()),maximum_twist=float(abs(F1/prof.read(y,st)[1][:,None]).max()),
                        nonlocal_chain_physical=cf,nonlocal_chain_material=cm,inverse=inv,roots=w.diagnostics,
                        separate_length_error=float(abs(w.lengths(p,order+11)-ell).max()),
                        endpoint_six=[endpoint(0,w.left),endpoint(-1,w.right)],
                        archive=archive(f'opposed-cap-{j}-registered-common-arclength-{i}.npz',x=x,y=y,u=u,world=W,material=Y,cap=cap,
                                      length=ell,shape=p,root_branch=sign,metric=st,knots=prof.x)))
                except (ArithmeticError,ValueError,FloatingPointError) as ex:row['final'].append(dict(issue=repr(ex),trace=traceback.format_exc()))
                save()
        doc.update(status='complete',scope='The three preceding chain neighborhood bounds use exact hard comparisons and the archived binary point arrays. The new cap search uses two finite mirror charges, then checks the full hard-boundary phase envelope and two signed shape means before measuring any new full world. All-angle closure and arclength registration of the spatial fields were sampled independently. Curvature, positive chart and complete reach still require whole-domain certification.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
