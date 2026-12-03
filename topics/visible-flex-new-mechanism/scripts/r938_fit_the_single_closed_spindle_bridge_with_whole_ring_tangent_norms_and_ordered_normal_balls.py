"""Change one complete registered physical annulus, using the stored negative shoulder and analytic polar disk."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.integrate import cumulative_simpson
import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as relief
import r938_initialize_the_two_true_spatial_traces_in_spherical_coordinates_and_preserve_their_cartesian_jets as seed
import r938_optimize_one_physical_bridge_against_its_two_complete_tangent_averages as fit

def archive(path,**kw):
    np.savez_compressed(path,**kw)
    with path.open('rb') as f:return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def disk_field(cap,u,H,radial):
    r=np.linspace(cap.r/(2*radial),cap.r,radial)
    k=cap.evaluate(r[:,None],u[None,:])
    out=np.stack((k['X'],-k['Xr']/cap.S,k['Xu'],k['Xrr']/cap.S**2,-k['Xru']/cap.S,k['Xuu']))
    out[0,...,2]+=H
    return out


def gridspec(d):
    nr,nu,shift,angular_shift=d
    if nu%4!=0:raise ValueError('A complete even angular grid is required')
    t=np.linspace(0,1,nr)
    if shift:t[1:-1]+=shift/(nr-1)
    u=(np.arange(nu)+angular_shift)*2*np.pi/nu
    return t,u


def worst_site(a,t,u,wantmin=False):
    values=np.asarray(a);ix=np.unravel_index(np.argmin(values) if wantmin else np.argmax(values),values.shape)
    return dict(value=float(values[ix]),t=float(t[ix[0]]),u=float(u[ix[1]]))


def true_diam_lower(W):
    """Physical lower hemisphere is the z-reflection of the same complete sampled material."""
    X=W[0];opp=np.roll(X,X.shape[1]//2,axis=1)*np.array([1.,1.,-1.])
    return float(np.max(np.linalg.norm(X-opp,axis=-1)))


def evaluate(space,x,opt,fields=False):
    W=space.state(x);r=opt['r'];g=fit.inspection(W,space.w,r)
    cloud=fit.physical_cloud(space,W,x[-1]);_,ball=fit.ball_read(cloud,r,opt['pair_rows'])
    G=np.maximum(abs(g['ev'][...,0]-1),abs(g['ev'][...,1]-1))
    K=np.max(abs(g['k']),axis=-1)
    H=space.base_pole+x[-1]
    cpeak=max(np.max(K),space.donor_k)
    fullradius=float(np.max(np.linalg.norm(cloud['X'],axis=1)))
    cap=space.pieces[1].copy();cap[0,...,2]+=x[-1]
    D=max(2*H,true_diam_lower(W),true_diam_lower(space.pieces[0]),true_diam_lower(cap))
    site=worst_site(G,space.t,space.u)
    balls=[float(j['margin']) for j in ball]
    rep=dict(height=float(H),all_actual_diameter_lower=float(D),centered_ball_radius=fullradius,
        bridge_gram=float(G.max()),metric_site=site,bridge_curvature=worst_site(K,space.t,space.u),
        whole_abs_curvature=float(cpeak),necessary_curvature_times_diameter=float(D*cpeak),
        bridge_support=worst_site(g['support'],space.t,space.u,True),min_area=float(g['area'].min()),
        complete_normal_balls=ball,cloud_size=len(cloud['X']))
    # Positive entries are independently unpaid requirements. A feasible support/ball remains feasible.
    rep['debts']=[float(G.max()),max(0.,r*cpeak-1),max(0.,-balls[0]/r),max(0.,-balls[1]/r),
                  max(0.,fullradius/opt['ball']-1),max(0.,-rep['bridge_support']['value']/r)]
    if not np.isfinite(rep['debts']).all():raise ArithmeticError('Nonfinite complete candidate')
    if fields:
        T,U,TT,TU,UU=W[1:];w=space.w
        E=g['A'];J=g['G']
        Et=2*fit.dot(T,TT)@w;Jt=2*fit.dot(U,TU)@w
        Jtt=2*(fit.dot(TU,TU)-fit.dot(UU,TT))@w
        rad=np.sqrt(J);speed=np.sqrt(E);rt=Jt/(2*rad)
        rss=((Jtt/(2*rad)-rt*rt/rad)/E-(rt*Et)/(2*E**2))
        labels=space.L*space.t
        schedule=np.column_stack((labels,cumulative_simpson(speed,x=labels,initial=0.),E,J,Et,Jt,Jtt,rt/speed,rss,-rss/rad))
        return rep,dict(material_t=labels,original_u=space.u,six=W,clock=schedule,
                         relative_eigenvalues=g['ev'],principal_curvatures=g['k'],horizontal_normal_margin=g['support'])
    return rep


def debt(rows):
    return np.max([j['debts'] for j in rows],axis=0)


def compare(old,new):
    """Use both actual complete grids and all six debts. Numerical comparison permits only roundoff."""
    A=debt(old);B=debt(new)
    if np.any(B>A+5e-9*(1+A)):return None
    if max(r['necessary_curvature_times_diameter'] for r in new)>max(r['necessary_curvature_times_diameter'] for r in old)+1e-7:
        return None
    gain=(A-B)/(1+A)
    return float(np.sum(gain)) if np.max(gain)>2e-7 else None


def selection_grids(wa,cf,cap,donor,lower,params,opts,specs,kind,linear_first=False):
    result=[]
    for k,spec in enumerate(specs):
        t,u=gridspec(spec);w=np.full(len(u),1/len(u));W,Z=donor.read(t,u,kind)
        upper=disk_field(cap,u,donor.H,max(13,len(t)//2))
        S=fit.Space(t,u,w,donor.L,W,Z,lower,upper,params,linear_first and k==0)
        S.base_pole=donor.H
        S.donor_k=max(seed.geom.measures(lower,opts['r'])['curvature_peak'],
            seed.geom.measures(upper,opts['r'])['curvature_peak'],1/(cap.S*cap.h),cap.h/cap.S)
        result.append(S)
    return result


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--config',type=Path,required=True);ap.add_argument('--parent',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    t0=time.perf_counter_ns();log=dict(status='entered',seeds=[],steps=[],new_negative_PDE=0,new_positive_PDE=0,
                                       previous_fits_repeated=0,accepted_changes=0)
    def save():
        log['inner_ns']=time.perf_counter_ns()-t0;tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(log,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        op=cfg['options'];d=cfg['design'];params=cfg['basis'];inputs=[]
        for item in cfg['files']:
            p=args.parent/item['name']
            with p.open('rb') as fd:sha=hashlib.file_digest(fd,'sha256').hexdigest()
            assert (p.stat().st_size,sha)==(item['bytes'],item['sha256']),p
            inputs.append(p)
        with np.load(inputs[0],allow_pickle=False) as a:
            cf=a['shoulder_primary_coefficients'][-1].copy();known=a['six_at_labels'].transpose(1,0,2,3).copy()
            u0=a['material_labels'].copy()
        with np.load(inputs[1],allow_pickle=False) as a:
            assert np.array_equal(u0,a['u']);left=a['left'].copy();right=a['right'].copy();H0=float(a['pole_height'])
        wa=relief.Waist(d,112);cap=seed.geom.polar.design.Spindle(d['cap_scale'],d['cap_rim'],d['spindle_h'])
        original=seed.Donor(wa,cf,cap,H0,1.5)
        _,L,R=original.traces(u0)
        with np.load(inputs[2],allow_pickle=False) as a:
            oldcf=a['shoulder_primary_coefficients'][-1];assert np.array_equal(a['material_labels'],u0)
            old_wa=relief.Waist(d,80);old_left=seed.geom.AngleRead(old_wa,u0,8192).all(oldcf)
        if cf.shape!=(3,8193,3) or known.shape[:3]!=(6,91,512):raise ValueError('The fixed 16384-angle parent is required')
        log['new_outlet_vs_previous_full_nine']=np.max(np.linalg.norm(L-left,axis=-1),axis=-1).tolist()
        z=[np.linalg.norm(old_left-left,axis=-1).max(),np.linalg.norm(R-right,axis=-1).max(),
           np.linalg.norm(known[:,-1]-np.stack([L[i,j] for i,j in seed.geom.orders]),axis=-1).max()]
        log['both_original_traces']=list(map(float,z))
        if max(z)>2e-8:raise ArithmeticError('Registered donor replay failed')
        # Keep all original rim labels attached to the bridge; only the fixed shoulder collision cloud is thinned.
        lower=known[:,:,::op['shoulder_cloud_stride']].copy();save()
        best0=None;chosen=None;bestgain=0.;xp=None
        for kind,H,length in cfg['seeds']:
            new=seed.Donor(wa,cf,cap,H,length)
            spaces=selection_grids(wa,cf,cap,new,lower,params,op,cfg['selection_grids'],kind)
            x=np.zeros(spaces[0].size)
            try:reports=[evaluate(S,x,op) for S in spaces]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                if best0 is None:raise
                log['seeds'].append(dict(kind=kind,H=H,L=length,failed=repr(err)));save();continue
            if best0 is None:
                best0=reports;chosen=(kind,H,length);xp=x
            score=compare(best0,reports)
            log['seeds'].append(dict(kind=kind,H=H,L=length,actual=reports,pareto_gain=score))
            if score is not None and score>bestgain:
                bestgain=score;chosen=(kind,H,length);xp=x
            save()
        kind,H,length=chosen;new=seed.Donor(wa,cf,cap,H,length)
        spaces=selection_grids(wa,cf,cap,new,lower,params,op,cfg['selection_grids'],kind,True)
        opt={**op,'base_height':H}
        current=[evaluate(S,xp,op) for S in spaces]
        log['chosen_seed']=dict(kind=kind,H=H,L=length);save()
        def checkpoint():
            log['frozen_candidate']=archive(out/'registered-complete-candidate.npz',controls=xp,
                donor_kind=kind,base_height=H,length=length,final_height=H+xp[-1],configuration=args.config.read_bytes().decode(),
                shoulder_sha256=cfg['files'][0]['sha256'],previous_registered_rims_sha256=cfg['files'][1]['sha256'])
        checkpoint()
        for iteration,policy in enumerate(cfg['policies']):
            weights={**op['row_weights'],**policy}
            model=fit.ConvexModel(spaces[0],xp,{**opt,'row_weights':weights})
            dx,report=model.solve()
            row=dict(iteration=iteration,weights=weights,linear=report,attempts=[],selected=0.)
            log['steps'].append(row)
            if dx is None:save();continue
            row['direction']=archive(out/f'physical-direction-{iteration}.npz',base=xp,direction=dx)
            save();best=None;gain=0.
            for fraction in op['fractions']:
                x=xp+fraction*dx
                try:reads=[evaluate(S,x,opt) for S in spaces]
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    row['attempts'].append(dict(fraction=fraction,failed=repr(err)));continue
                q=compare(current,reads);row['attempts'].append(dict(fraction=fraction,reads=reads,pareto_gain=q))
                if q is not None and q>gain:best=(x,reads,fraction);gain=q
            if best is not None:
                xp,current,row['selected']=best;log['accepted_changes']+=1;checkpoint()
            save()
        log['final_selection']=current;log['independent']=[]
        for j,S in enumerate(selection_grids(wa,cf,cap,new,known,params,op,cfg['held_grids'],kind)):
            actual,data=evaluate(S,xp,op,True)
            actual['position_file']=archive(out/f'independent-closed-bridge-{j}.npz',**data,controls=xp,
                order='X,T,U,TT,TU,UU; t physical on [0,L]',
                clock_columns='t,s_cumulative_simpson,A,G,A_t,G_t,G_tt,p_s,p_ss,K')
            log['independent'].append(actual);save()
        log['scope']='Search with two actual full-ring means; finite candidate and sampled ordered balls. No fixed-metric convergence, continuous diameter/reach, or replacement by the exact negative Cauchy outlet was certified.'
        log['status']='completed';save()
    except Exception as err:
        log.update(status='partial',exception=repr(err),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
