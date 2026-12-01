"""Continue both observed H60 branches on their original tensor and enclose the independent exact-root cubic."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_regular_cubic_residual_and_signed_integral_on_the_true_quartic_ground import certify
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import solve_modes,install as add_third
from r935_cubic_cartesian_endpoint_diameter_and_directed_material_witnesses import verify
from r935_whole_cartesian_second_order_field_at_both_quartic_poles import install as add_second
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value,direction
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import charts,patch,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,parent,root,out,mode):
    start=time.monotonic_ns();iom=0;costs={};stack=[]
    def io(fn):
        nonlocal iom
        t=time.monotonic_ns()
        try:return fn()
        finally:iom+=time.monotonic_ns()-t
    def pay(name,fn):
        t=time.monotonic_ns();ii=iom;stack.append(0)
        try:return fn()
        finally:
            dt=time.monotonic_ns()-t-(iom-ii);inside=stack.pop()
            if stack:stack[-1]+=dt
            a=costs.setdefault(name,[0,0]);a[0]+=1;a[1]+=dt-inside
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],branch_of_experiment=mode,qualification=False,status='loading actual parents',costs=costs)
    def save():
        if not stack:
            rem='remaining new finite coefficient comparisons'
            costs[rem]=[1,max(0,time.monotonic_ns()-start-iom-sum(v[1] for k,v in costs.items() if k!=rem))]
        doc['exclusive_science_ns']=time.monotonic_ns()-start-iom
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n');f.replace(out/'summary.json')
        io(write)
    def stored(path):return io(lambda:json.loads((path/'summary.json').read_text()))
    save()
    try:
        old=stored(parent)
        if old['fixed_metric_sha256']!=cfg['metric'] or hashlib.sha256(json.dumps(old['model'],sort_keys=True,separators=(',',':')).encode()).hexdigest()!=cfg['metric']:
            raise ValueError('unexpected fixed tensor of the two incoming legs')
        if mode=='certificate':
            orig=stored(root);doc.update(H59=cfg['root_run'],H60=cfg['parent_run'],observations=[],source_scope='unique exact continuum ground root')
            def record(v):
                doc['observations'].append(v);save()
                if 'cells' in v:print('CUBIC_ENCLOSURE',v['cells'],v['whole_cubic'],v['excludes_zero'],flush=True)
            final=pay('complete directed signed cubic integration with ground-state and fourth-mode errors',
                      lambda:certify(orig,old,cfg['certificate'],record))
            doc.update(status='finite enclosure schedule complete',result=final);save()
            print('EXACT_GROUND_CUBIC',final,doc['exclusive_science_ns'],flush=True);return
        model=old['calibration'];modes=[tuple(v) for v in old['mode_labels']]
        fs=[Chebyshev(u) for u in old['second_field']['coefficients']]
        third,rep=pay('two new cubic harmonic equations and their regular Cartesian spatial fields',lambda:solve_modes(model,fs,*cfg['cubic']))
        doc.update(H60=cfg['parent_run'],fixed_metric=cfg['metric'],model=old['model'],calibration=model,mode_labels=modes,
                   second_field=old['second_field'],direct_third=rep,branches=[],old_cost_ns=old['exclusive_science_ns'])
        print('CUBIC_MODES',[(p['k'],p['eigenvalues'][:3],p['lagrange'],p['noncancelled_relative_radial_row'],p['finite_polar_table_debit']) for p in rep],flush=True)
        cache={}
        def build(i,turn):
            key=(i,turn)
            if key not in cache:
                def create():
                    C,B,R=charts(model,cfg['grids'][i],modes,turn)
                    return add_third(add_second(C,fs),third),add_third(add_second(B,fs),third),R
                cache[key]=pay('the complete true label and conjugate charts with all higher meridian columns',create)
            return cache[key]
        def total(v):
            a=[x['score'] for x in v];return max(a)+.18*np.mean(a)
        def coefficients(C):
            z=np.zeros(C.dim);w=z.copy();w[-18:-9]=np.eye(3).ravel();l=z.copy();l[-9:]=np.eye(3).ravel()
            T=C.L@C.X[:,1:3];V=C.L@C.V[:,1:3];W=C.L@(C.six(w)-C.X)[:,1:3];Z=C.L@(C.six(l)-C.X)[:,1:3]
            A=T@Z.swapaxes(1,2)+V@W.swapaxes(1,2);B=V@W.swapaxes(1,2)
            result=[]
            for t in (B+B.swapaxes(1,2),A+A.swapaxes(1,2)):
                v=np.linalg.eigvalsh(t);i=np.argmax(abs(v).max(axis=1))
                result.append(dict(peak=float(abs(v[i]).max()),label=C.labels[i],spectrum=v[i]))
            return result
        for b in old['branches']:
            if 'power_controls' not in b:continue
            sign=b['sign'];turn=float(b['chosen'][2]);cs=[build(i,turn) for i in range(2)]
            doc['complete_cartesian_cubic_comparison']=[pay('third coefficient with and without the actual cubic corrector on a new rule',
                  lambda i=i:coefficients(build(i,turn)[0])) for i in range(3)]
            org=[np.r_[np.asarray(q),np.zeros(9)] for q in b['power_controls']];d=len(org[0])
            z=np.zeros(d);w=z.copy();w[-18:-9]=np.eye(3).ravel();v=z.copy();v[-9:]=np.eye(3).ravel()
            row=dict(sign=sign,parent_updates=b['accepted'],turn=turn,candidates=[],steps=[],accepted=0);doc['branches'].append(row);save()
            best=None
            for scale in cfg['scales']:
                orig=patch(org,scale,z,z);h=orig[1][0]
                new=[p.copy() for p in orig];new[2]=h*h*w;new[3]=h**3*v
                comp=[p.copy() for p in new];comp[4]+=orig[2]+orig[3]-new[2]-new[3]
                direct=[z.copy() for _ in org];direct[1][0]=h;direct[2]=h*h*w;direct[3]=h**3*v
                for tag,p in [('restored',orig),('retained higher controls',new),('unchanged endpoint',comp),('direct cubic field',direct)]:
                    try:s=[pay('joint true physical comparison of a full new cubic candidate on two grids',
                               lambda c=c:observe(c,p,cfg['train_loads'],cfg)) for c in cs]
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                        row['candidates'].append([scale,tag,repr(ex)]);continue
                    merit=total(s);row['candidates'].append([scale,tag,merit,[a['anchor']['material_ratio_to_observed_D'] for a in s],
                        [max(t['eta'] for t in a['phases']) for a in s],[max(t['curvature_ratio'] for t in a['phases']) for a in s],
                        [min(t['ball_gap'] for t in a['phases']) for a in s]])
                    if best is None or merit<best[0]:best=(merit,tag,scale,p,s)
            if best is None:row['outcome']='no regular two-grid continuation';save();continue
            score,tag,scale,base,obs=best;E=z.copy();M=z.copy();p=base;row['selected']=[tag,scale]
            for it in range(cfg['iterations']):
                deadline=cfg['seconds']*(.5 if sign==1 else 1.)-cfg['reserve']
                if (time.monotonic_ns()-start)*1e-9>deadline:break
                jm,km=cfg['levels'][it%len(cfg['levels'])]
                ids=[i for i,(j,k,s) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(d-18,d)))
                eq=[pay('new full Cartesian normal equations on both limbs, with their common true starting configuration',
                        lambda c=c:observe(c,p,cfg['train_loads'],cfg,ix)[1]) for c in cs]
                up=pay('scaled meridian cubic and ambient Cartesian updates',lambda:direction(eq,d,ix,cfg['ridge'],cfg['trust']))
                won=False
                for l in cfg['steps']:
                    e=E+l*up[0];m=M+l*up[1];new=patch(base,1.,e,m)
                    try:s=[pay('true three-Gram, curvature, material and ordered normal ball line trials',lambda c=c:observe(c,new,cfg['train_loads'],cfg)) for c in cs]
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                        row['steps'].append([it,l,repr(ex)]);continue
                    loss=total(s);row['steps'].append([it,l,float(loss),[a['anchor']['material_ratio_to_observed_D'] for a in s]])
                    if loss<score-1e-9:
                        score,E,M,p,obs=loss,e,m,new,s;row['accepted']+=1;won=True;break
                row.update(power_controls=p,final_design=obs);save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            hc=build(2,turn);H,B,_=hc;end=value(p,1.)
            ind=pay('all physical observables at new independent labels and both actual phases',lambda:observe(hc,p,cfg['held_loads'],cfg))
            reg=pay('material weights for an independent complete two-handed witness',lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('rational global maximum diameter upper and both handedness bounds of the new cubic endpoints',
                     lambda:verify(model,modes,p,fs,third,Q(str(turn)),H,reg,cfg))
            D=Q(cert['D_initial_upper']);tau=np.nextafter(float(D/10),np.inf)
            robust=pay('held curvatures and true signed ordered balls at the upper diameter radius',lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (H,B)])
            remainder=pay('continuous-time Bernstein metric bounds at each of the paired held material samples',
                          lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
            row.update(final_design=obs,power_controls=p,held=ind,directed_material=cert,at_upper_radius=robust,whole_time_at_held_material=remainder,
                       strict_image_change_somewhere=bool(old['positive_seed']['complete'] and p[1][0]))
            save();geo=ind['phases']
            print('CUBIC_PATH',sign,row['accepted'],tag,scale,ind['anchor']['material_ratio_to_observed_D'],float(Q(cert['material_over_true_D_lower'])),
                  max(x['eta'] for x in geo),max(x['curvature_ratio'] for x in geo),min(x['ball_gap'] for x in geo),
                  max(x['finite_labels_whole_time_gram_bound'] for s0 in remainder for x in s0),flush=True)
            cache.clear()
        doc.update(status='finite physical continuation complete');save();print('CUBIC_RETURN',doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('parent','config','output'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--root',type=Path);ap.add_argument('--mode',choices=('physical','certificate'),required=True)
    a=ap.parse_args();run(json.loads(a.config.read_text()),a.parent,a.root,a.output,a.mode)
