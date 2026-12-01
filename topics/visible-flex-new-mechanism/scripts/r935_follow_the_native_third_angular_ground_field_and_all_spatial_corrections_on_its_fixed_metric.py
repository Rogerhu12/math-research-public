"""Select the third angular ground mode once and continue both conjugate legs on its actual fixed quartic."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import labels
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_threefold_ground_field_and_its_forced_sixth_harmonic_on_the_complete_sphere import calibration,second,regular,install
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,rotations,patch,observe
from r935_one_registered_quartic_time_path_and_its_finite_corrections import direction,value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,combine,basis
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import positive_certificate
from r935_certify_the_two_conjugate_threefold_endpoints_and_the_diameter_of_the_actual_first_image import verify
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import cover
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,out):
    start=time.monotonic_ns();io_ns=0;cost={};stack=[]
    def io(f):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(key,f):
        t=time.monotonic_ns();stack.append(0)
        try:return f()
        finally:
            elapsed=time.monotonic_ns()-t;inside=stack.pop()
            if stack:stack[-1]+=elapsed
            row=cost.setdefault(key,[0,0]);row[0]+=1;row[1]+=elapsed-inside
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],status='new third-mode material selection',calibrations=[],qualified=False,continuous_qualification=False)
    def save():
        rem='remaining whole-field comparisons and candidate selections'
        cost[rem]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for k,v in cost.items() if k!=rem))]
        doc.update(exclusive_science_ns=sum(v[1] for v in cost.values()),costs=cost)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            f.replace(out/'summary.json')
        io(write)
    save()
    try:
        for n,q in cfg['calibrations']:
            model=pay('new third angular ground calibration',lambda:calibration(3,n,q,cfg['bisections']))
            doc['calibrations'].append(model);save()
        m=model['m'];b=Q.from_float(model['b'])
        material=dict(P='(1-z^2)*(b+(1-b)*z^2)',position='(sqrt(U)*nx,sqrt(U)*ny,z) on the complete unit material sphere',
                      b=model['b_hex'])
        digest=hashlib.sha256(json.dumps(material,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        doc.update(model=material,fixed_metric_sha256=digest,status='new fixed metric in use')
        cp=combine([F(v) for v in model['A']],basis(len(model['A']),'L'))
        if any(cp[1::2]):raise ValueError('third-mode radial polynomial has odd powers')
        positive=pay('rational positive meridian seed at all polar and interior points',
                     lambda:positive_certificate(cp[::2],cfg['certificate_cells']))
        doc['positive_first_meridian']=positive
        probes=[]
        for tau in cfg['initial_radii']:
            r=pay('complete rational two-bearing rolling test on the newly selected initial model',lambda:cover(b,b,Q(tau),cfg['initial_cover']))
            probes.append(r);doc['axisymmetric_midpoint_radius_tests']=probes;save()
        part=pay('inhomogeneous even sixth harmonic and actual third-order twofold-of-phase stress channels',
                 lambda:second(model,*cfg['second']))
        fs,description=pay('single regular sixfold Cartesian second field with its own vertical primitive',lambda:regular(model,part,cfg['polar_degree']))
        doc.update(particular=part,radial_cartesian=description)
        modes=[(j,k,i) for k in range(cfg['max_angle']+1) for j in range(cfg['max_radial']+1) for i in range(1 if k==0 else 2)]
        doc['mode_labels']=modes
        cache={}
        def obtain(rule,turn):
            key=(rule,turn)
            if key not in cache:
                def create():
                    p,w=labels(*cfg['grids'][rule]);rot=rotations(turn)
                    return install(model,p,w,modes,fs),install(model,p@rot,w,modes,fs),rot
                cache[key]=pay('both label systems on the new rotated metric and the physical Cartesian jets',create)
            return cache[key]
        chart=obtain(0,cfg['turns'][0])[0];dim=chart.dim
        z=np.zeros(dim);v=z.copy();v[0]=1;w=z.copy();w[-9:]=np.eye(3).ravel()
        doc['seed_rows']=[]
        for i in range(3):
            c=obtain(i,cfg['turns'][0])[0]
            def read():
                T=c.L@c.X[:,1:3];V=c.L@c.V[:,1:3];W=c.L@(c.six(w)-c.X)[:,1:3]
                rows=[T@V.swapaxes(1,2)+V@T.swapaxes(1,2),V@V.swapaxes(1,2)+T@W.swapaxes(1,2)+W@T.swapaxes(1,2)]
                ans=[]
                for x in rows:
                    spec=np.linalg.eigvalsh(x);j=int(np.argmax(abs(spec).max(axis=1)))
                    ans.append(dict(peak=float(abs(spec[j]).max()),label=c.labels[j],eigenvalues=spec[j]))
                return ans
            doc['seed_rows'].append(pay('independent first and second tensor defects at actual material points',read))
        print('THREEFOLD_SEED',digest,model['b_hex'],[r['peak'] for r in doc['seed_rows'][-1]],part['even_double_mode_eigenvalues'],part['cubic_stresses'],
              [(r['tau'],r['whole_initial_reach'],r['remaining']) for r in probes],positive['positive'],flush=True)
        save()
        def total(obs):
            scores=[d['score'] for d in obs]
            return max(scores)+.17*np.mean(scores)
        trials=[];ranked=[];doc['initial_trials']=trials
        for h in cfg['positive_amplitudes']:
            p=[z.copy(),h*v,h*h*w,z.copy(),z.copy()]
            for turn in cfg['turns']:
                try:r=pay('all three first forms and both oriented rolling tests at candidate conjugate legs and loads',
                           lambda:observe(obtain(0,turn),p,cfg['select_loads'],cfg))
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    trials.append(dict(h=h,turn=turn,error=repr(ex)));continue
                a=r['anchor'];pp=r['phases']
                item=dict(h=h,turn=turn,merit=r['score'],D=a['D'],material_over_sampled_D=a['material_ratio_to_observed_D'],
                          eta=max(x['eta'] for x in pp),curvature=max(x['curvature_ratio'] for x in pp),ball=min(x['ball_gap'] for x in pp))
                trials.append(item);ranked.append((r['score'],h,turn,p))
        save()
        best=None
        for _,h,turn,p in sorted(ranked,key=lambda x:x[0])[:cfg['finalists']]:
            try:obs=[pay('two-grid whole geometry and two-handed labeled amplitude',lambda i=i:observe(obtain(i,turn),p,cfg['train_loads'],cfg)) for i in range(2)]
            except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            score=total(obs)
            if best is None or score<best[0]:best=(score,h,turn,p,obs)
        if best is None:doc['status']='no regular candidate on design grids';save();return
        score,h,turn,base,obs=best
        doc.update(accepted=0,steps=[],selected=[h,turn],initial_design=obs,status='finite spatial continuation')
        for k0 in [k0 for k0 in cache if k0[1]!=turn]:del cache[k0]
        E=z.copy();M=z.copy();p=base;save()
        cs=[obtain(i,turn) for i in range(2)]
        for it in range(cfg['iterations']):
            if (time.monotonic_ns()-start)*1e-9>cfg['seconds']-cfg['reserve']:break
            jmax,kmax=cfg['levels'][it%len(cfg['levels'])]
            sel=[i for i,(j,k,t) in enumerate(modes) if j<=jmax and k<=kmax]
            ix=np.array([0]+[1+3*i+a for i in sel for a in range(3)]+list(range(dim-9,dim)))
            eq=[pay('coupled full Cartesian updates for both material coordinates and the moving original diameter',
                    lambda c=c:observe(c,p,cfg['train_loads'],cfg,ix)[1]) for c in cs]
            u=pay('whole-body finite spatial coefficient solution',lambda:direction(eq,dim,ix,cfg['ridge'],cfg['trust']))
            changed=False
            for l in cfg['steps']:
                e=E+l*u[0];mid=M+l*u[1];candidate=patch(base,1.,e,mid)
                try:s=[pay('both signed physical balls, curvature and Gram on each finite actual trial',
                           lambda c=c:observe(c,candidate,cfg['train_loads'],cfg)) for c in cs]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    doc['steps'].append([it,l,repr(ex)]);continue
                loss=total(s)
                doc['steps'].append([it,l,float(loss),[d['anchor']['material_ratio_to_observed_D'] for d in s],
                    [max(x['eta'] for x in d['phases']) for d in s],[max(x['curvature_ratio'] for x in d['phases']) for d in s],
                    [min(x['ball_gap'] for x in d['phases']) for d in s]])
                if loss<score-1.e-9:
                    score,E,M,p,obs=loss,e,mid,candidate,s;doc['accepted']+=1; changed=True;break
            doc.update(power_controls=p,final_design=obs);save()
            if not changed and it%len(cfg['levels'])==len(cfg['levels'])-1:break
        hc=obtain(2,turn);H,B,_=hc;end=value(p,1.)
        held=pay('separate rotated full-body grids across the actual two legs',lambda:observe(hc,p,cfg['held_loads'],cfg))
        reg=pay('two corresponding-material registrations for interval proposals',
                lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
        cert=pay('rational diameter of the whole actual first image and material witnesses of both handednesses',
                 lambda:verify(model,modes,p,fs,Q(str(turn)),H,reg,cfg))
        D=Q(cert['D_initial_upper'])
        geo=pay('independent finite rolling and curvature at a radius dominating the whole initial diameter',
                lambda:[[physical(c,value(p,t),np.nextafter(float(D/10),np.inf),cfg) for t in cfg['held_loads']] for c in (H,B)])
        bounds=pay('continuous time tensor enclosure at each independent material label',
                  lambda:[[polynomial_bound(c,p,a,bb) for a,bb in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
        doc.update(power_controls=p,final_design=obs,independent=held,directed_material=cert,independent_at_upper_radius=geo,
                   finite_labels_unbroken_time=bounds,strict_image_change_somewhere=bool(h and positive['positive']),
                   status='finite two-leg schedule completed')
        save()
        pp=held['phases']
        print('THREEFOLD_END',doc['accepted'],h,turn,held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
              float(Q(cert['material_over_true_D_lower'])),max(x['eta'] for x in pp),max(x['curvature_ratio'] for x in pp),min(x['ball_gap'] for x in pp),
              max(a['finite_labels_whole_time_gram_bound'] for si in bounds for a in si),doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted at retained checkpoint',exception=repr(ex));save();raise


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True,type=Path);ap.add_argument('--output',required=True,type=Path)
    a=ap.parse_args();run(json.loads(a.config.read_text()),a.output)
