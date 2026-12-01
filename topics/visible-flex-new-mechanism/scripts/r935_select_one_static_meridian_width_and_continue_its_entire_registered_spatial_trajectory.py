"""Choose an actual fixed isometric-bending meridian width and continue its full spatial path from real fields."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import install as install_cubic
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import split,regular,full_charts,measure
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,system,increment
from r935_diameters_and_ordered_normal_balls_for_the_whole_scaled_meridian import verify,axis_geometry,sixth_gap
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,m,parent,out):
    t0=time.monotonic_ns();io_ns=0;costs={};stack=[]
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(name,fn):
        t=time.monotonic_ns();before=io_ns;stack.append(0)
        try:return fn()
        finally:
            dt=time.monotonic_ns()-t-(io_ns-before);inside=stack.pop()
            if stack:stack[-1]+=dt
            v=costs.setdefault(name,[0,0]);v[0]+=1;v[1]+=dt-inside
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],native_angular_order=m,qualified=False,continuous_qualification=False,status='restoring signed spatial source')
    def save():
        if not stack:
            rest='other real decisions and comparisons on reported paths'
            costs[rest]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(v[1] for k,v in costs.items() if k!=rest))]
        doc.update(costs=costs,exclusive_science_ns=time.monotonic_ns()-t0-io_ns)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads((parent/'summary.json').read_text()))
        src=cfg['parents'][str(m)]
        if old['fixed_metric_sha256']!=src['metric']:raise ValueError('unexpected parent material')
        third_fields=None
        if m==2:
            late=io(lambda:json.loads((parent/'latest-summary.json').read_text()))
            if late['fixed_metric']!=src['metric'] or late['H60']!=src['run'] or late['mode_labels']!=old['mode_labels']:
                raise ValueError('mismatched complete twofold cubic control state')
            if [v['k'] for v in late['direct_third']]!=[2,6]:raise ValueError('missing saved cubic harmonic')
            third_fields=[[Chebyshev(co) for co in v['actual_cartesian_polynomials']] for v in late['direct_third']]
            doc.update(latest_control_source=cfg['latest_twofold'],latest_cost_ns=late['exclusive_science_ns'],
                       restored_harmonics=late['direct_third'])
            raw=old['radial_fourth_particular']
            model={**old['calibration'],'m':m}
            part=dict(W=raw['fourth_angular_particular'],order=raw['order'],quad=raw['fit_quad'],check=raw['check_quad'])
            paths=[(s['sign'],s['accepted'],s['turn'],s['power_controls']) for s in late['branches'] if 'power_controls' in s]
            positive=bool(old['positive_seed']['complete'])
        else:
            model=old['calibrations'][-1];part=old['particular']
            paths=[(1,old['accepted'],old['selected'][1],old['power_controls'])]
            positive=old['positive_first_meridian']['positive']
        if model['m']!=m or not paths:raise ValueError('missing native angular source functions')
        paths=[(s,paid,t,[np.asarray(q,dtype=float) for q in poly]) for s,paid,t,poly in paths]
        if any(np.any(p[0]) or not p[1][0] or np.any(p[1][1:]) for _,_,_,p in paths):raise ValueError('wrong midpoint motion or material basis')
        modes=[tuple(v) for v in old['mode_labels']];doc.update(actual_parent=src,source_cost_ns=old['exclusive_science_ns'],mode_labels=modes)
        minus,plus,sp=pay('one new signed secondary solve, affine aspect fields, quadratic cubic coefficients',lambda:split(model,part))
        doc.update(aspect_stress=sp,static_trials=[],status='new spatial width design')
        if m==2:
            l,r=map(Q,cfg['true_twofold_bracket'])
            doc['true_sixth_even_gap']=pay('rational codimension-one sixth-harmonic coercivity at the true enclosed ground',
                       lambda:sixth_gap(l,r,cfg['gap_cells']))
        abc=sp['coefficients_inverse_squared_constant_squared'];vals=set(cfg['widths']);dynamic=[]
        for x in sp['positive_measured_aspects']:
            if cfg['design_interval'][0]<=x<=cfg['design_interval'][1]:vals.add(x);dynamic.append(x)
        if abc[0]*abc[2]>0:
            minimum=(abc[0]/abc[2])**.25
            if cfg['design_interval'][0]<=minimum<=cfg['design_interval'][1]:vals.add(float(minimum))
        vals=sorted(float(x) for x in vals if abs(x-1)>1e-8)
        rr={}
        def fields(ell):
            if ell not in rr:
                mod={**model,'aspect':float(ell)};co=minus/ell+ell*plus
                fit=pay('physical radial polynomials at a static proposed width',lambda:regular(mod,{'W':co},cfg['polar_degree']))
                third=pay('fresh independent signed cubic reading at a proposed material',lambda:measure(mod,co,cfg['cubic_check']))
                rr[ell]=(mod,fit,third)
            return rr[ell]
        def installed(mod,grid,modes,turn,fs):
            C,B,R=full_charts(mod,grid,modes,turn,fs)
            if third_fields is not None:
                install_cubic(C,third_fields);install_cubic(B,third_fields)
            return C,B,R
        nend=18 if third_fields is not None else 9
        secondary=slice(-nend,-nend+9 if nend>9 else None)
        choices=[]
        for ell in vals:
            mod,(fs,rad),third=fields(ell)
            for si,(sign,num,turn,p0) in enumerate(paths):
                ch=pay('complete spatial world at the proposed width with native label registration',lambda:installed(mod,cfg['grids'][0],modes,turn,fs))
                for scale in cfg['initial_loads']:
                    ori=dilate(p0,scale);h=ori[1][0];direct=[q.copy() for q in ori];w=np.zeros_like(ori[0]);w[secondary]=np.eye(3).ravel()
                    direct[2]=h*h*w;direct[3]+=ori[2]-direct[2]
                    for tag,p in [('native controls',ori),('direct secondary with same endpoint',direct)]:
                        try:ans=pay('actual new meridian, its full moving geometry, O3 material amplitude and both spatial legs',
                                    lambda:observe(ch,p,cfg['design_loads'],cfg))
                        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                            doc['static_trials'].append([ell,sign,scale,tag,repr(ex)]);continue
                        am=ans['anchor'];ps=ans['phases'];val=ans['score']+cfg['cubic_preference']*np.log1p(abs(third['cubic_stresses'][0]))
                        rec=[ell,sign,scale,tag,float(val),am['D'],am['material_ratio_to_observed_D'],max(i['eta'] for i in ps),
                             max(i['curvature_ratio'] for i in ps),min(i['ball_gap'] for i in ps),third['cubic_stresses'][0]]
                        doc['static_trials'].append(rec);choices.append((float(val),ell,si,scale,tag,p))
        if not choices:doc.update(status='no finite width yielded regular physical observations');save();return
        # Confirm several genuinely different widths on two design rules before choosing the material once.
        starts=sorted(choices,key=lambda x:x[0]);finalists=[]
        for value0 in starts:
            if all(v[1]!=value0[1] for v in finalists):finalists.append(value0)
            if len(finalists)>=cfg['finalists']:break
        high=[]
        for _,ell,si,scale,tag,p in finalists:
            mod,(fs,_),th=fields(ell);turn=paths[si][2];obs=[]
            for i in range(2):
                c=pay('fresh independent prefreeze material charts',lambda i=i:installed(mod,cfg['grids'][i],modes,turn,fs))
                try:obs.append(pay('two-grid prefreeze physical observations',lambda:observe(c,p,cfg['train_loads'],cfg)))
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):break
            if len(obs)==2:
                score=max(x['score'] for x in obs)+.18*np.mean([x['score'] for x in obs])
                high.append((score+cfg['cubic_preference']*np.log1p(abs(th['cubic_stresses'][0])),ell))
        if not high:doc.update(status='all new widths failed the independent prefreeze check');save();return
        ell=min(high)[1];mod,(fs,rad),th=fields(ell);b=Q.from_float(mod['b']);L=Q.from_float(ell)
        form=dict(surface='(ell*sqrt(b+(1-b)z^2)*nx,ell*sqrt(b+(1-b)z^2)*ny,z)',b=mod['b_hex'],ell=ell.hex())
        digest=hashlib.sha256(json.dumps(form,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        mid=axis_geometry(b,L,None,0);Dmid=Q(mid['diameter_upper'])
        middle=[pay('complete meridian sphere and both rolling signs at the true middle diameter normalization',
                  lambda t=t:axis_geometry(b,L,t*Dmid,cfg['cover_budget'])) for t in map(Q,cfg['initial_radius_fractions'])]
        doc.update(fixed_metric_sha256=digest,model=form,calibration=mod,radial_field=rad,selected_cubic=th,middle_diameter=mid,
                   independent_width_comparison=high,initial_radius_tests=middle,branches=[],status='new material frozen for both entire loaded legs')
        save()
        print('WIDTH_SELECTED',m,digest,ell,abc,sp['positive_measured_aspects'],th['cubic_stresses'],float(Dmid),
              [(x['tau'],x['sphere_cover'],x['remaining']) for x in middle],doc.get('true_sixth_even_gap'),flush=True)
        for si,(sign,num,turn,p0) in enumerate(paths):
            candidates=[v for v in starts if v[1]==ell and v[2]==si]
            if not candidates:continue
            cs=[pay('new fixed charts for both conjugate legs',lambda i=i:installed(mod,cfg['grids'][i],modes,turn,fs)) for i in range(2)]
            best=None
            for _,_,_,scale,tag,p in candidates[:cfg['per_branch']]:
                try:o=[pay('actual initialization on both design grids',lambda c=c:observe(c,p,cfg['train_loads'],cfg)) for c in cs]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                val=max(v['score'] for v in o)+.18*np.mean([v['score'] for v in o])
                if best is None or val<best[0]:best=(val,tag,scale,p,o)
            if best is None:continue
            score,tag,scale,p,obs=best;row=dict(sign=sign,parent_steps_on_other_metric=num,turn=turn,first=[tag,scale],
                accepted=0,steps=[],initial_new_material_observations=obs);doc['branches'].append(row);dim=len(p[0])
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)*1e-9>cfg['seconds']*(si+1)/len(paths)-cfg['reserve']:break
                jm,km=cfg['levels'][it%len(cfg['levels'])]
                ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(dim-nend,dim)))
                mats=[pay('shared load-dilation, diameter, full Cartesian and two-leg geometry differential',
                           lambda c=c:system(c,p,cfg['train_loads'],cfg,ix)) for c in cs]
                dr,up=pay('one common load and whole-space physical direction',lambda:increment(mats,dim,ix,cfg))
                won=False
                for alpha in cfg['steps']:
                    new=dilate(p,1+alpha*dr);new[3]=new[3]+alpha*(up[0]+up[1]);new[4]=new[4]-alpha*up[1]
                    try:o=[pay('newly loaded complete two-body trajectory with fresh Gram and physical observables',
                               lambda c=c:observe(c,new,cfg['train_loads'],cfg)) for c in cs]
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                        row['steps'].append([it,alpha,repr(ex)]);continue
                    val=max(x['score'] for x in o)+.18*np.mean([x['score'] for x in o])
                    row['steps'].append([it,alpha,dr,val,[x['anchor']['material_ratio_to_observed_D'] for x in o]])
                    if val<score-1e-9:score,p,obs=val,new,o;row['accepted']+=1;won=True;break
                row.update(power_controls=p,final_design=obs);save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            hc=pay('independent full shifted material grids and complete endpoint geometry',lambda:installed(mod,cfg['grids'][2],modes,turn,fs))
            H,B,_=hc;end=value(p,1.)
            held=pay('all independent loads of both real spatial wings',lambda:observe(hc,p,cfg['held_loads'],cfg))
            reg=pay('two material registrations for outward endpoint enclosures',
                    lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('whole-space upper initial diameter and two O3 material witnesses on the new fixed descriptor',
                     lambda:verify(mod,modes,p,fs,Q(str(turn)),H,reg,cfg,third_fields))
            D=Q(cert['D_initial_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('independent finite rolling and curvature at the conservative true-D radius',lambda:[[physical(c,value(p,t),tau,cfg)
                         for t in cfg['held_loads']] for c in (H,B)])
            bounds=pay('full-time polynomial metric at every independently sampled material label',
                       lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
            row.update(power_controls=p,final_design=obs,held=held,directed_material=cert,at_upper_radius=geo,whole_time_at_held_material=bounds,
                       strict_image_change_somewhere=bool(positive and L*L*2*(1-2*b)<2*m*m and p[1][0]))
            save();ps=held['phases']
            print('WIDTH_PATH',m,sign,row['accepted'],p[1][0],held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
                  float(Q(cert['material_over_true_D_lower'])),max(x['eta'] for x in ps),max(x['curvature_ratio'] for x in ps),min(x['ball_gap'] for x in ps),
                  max(x['finite_labels_whole_time_gram_bound'] for t in bounds for x in t),flush=True)
        doc.update(status='static selection and real fixed-metric path schedule complete');save()
        print('WIDTH_RETURN',m,digest,doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',required=True,type=int,choices=(2,3))
    for arg in ('parent','output','config'):p.add_argument('--'+arg,required=True,type=Path)
    args=p.parse_args();run(json.loads(args.config.read_text()),args.order,args.parent,args.output)
