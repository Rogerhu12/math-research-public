"""Resume the four accepted wide collar steps in fixed-world bending and moving material coordinates."""
import argparse,json,time,traceback
from pathlib import Path
import numpy as np
import r938_continue_the_certified_wide_cylindrical_annulus_in_both_physical_rim_collars as previous
import r938_fit_the_material_radius_window_and_the_world_meridian_bending_of_the_same_cylindrical_bridge as fit

base=previous.parent
space=fit.space


def assessment(pair,B):
    def cost(row):
        m=row['material'];w=row['world']
        return (1.6*np.log1p(w['kappa']/B)+.4*np.log1p(m['kappa']/B)+np.log1p(m['gram'])+
            .75*np.log1p(m['phase'])+1.4*max(0.,row['radius']['center_ball_incompatible']['maximum'])+
            .35*sum(w['balls'])+.20*sum(m['balls']))
    return max(cost(x) for x in pair)


def guard(new,old):
    for c,b in zip(new,old,strict=True):
        for name in ('world','material'):
            p=c[name];q=b[name]
            if p['kappa']>1.003*q['kappa'] or p['min_area']<.83*q['min_area'] or p['support']<=0:return False
            if any(t>v+max(.025,.04*abs(v)) for t,v in zip(p['balls'],q['balls'],strict=True)):return False
        if c['material']['gram']>1.035*b['material']['gram']+.001 or c['material']['phase']>1.065*b['material']['phase']+.002:return False
        if c['radius']['center_ball_incompatible']['maximum']>b['radius']['center_ball_incompatible']['maximum']+.012:return False
    return True


def directional_read(w,z,D):
    t=w.op['direction_epsilon']/max(1.,np.max(abs(D))/24)
    rec={}
    for world in (False,True):
        X,V=w.s.fields(w.x,w.u,z,world);J,_,de,dp=fit.variations(w.s,w.x,w.u,z,X,V,world)
        Y,P=w.s.fields(w.x,w.u,z+t*D,world);Z,Q=w.s.fields(w.x,w.u,z-t*D,world)
        n=6 if world else 3
        ana=J[:n]@D
        actual=(Y[:n]-Z[:n])/(2*t)
        rec['physical' if world else 'material']=dict(order=n,absolute=np.max(abs(actual-ana),axis=(1,2,3)),
            relative=np.linalg.norm(actual-ana)/max(1.,np.linalg.norm(actual)))
        if not world:
            root=fit.collar.roots.read(X,w.p[:,0],w.ps,w.s.lam,w.s.radius,w.op['root_eps'])
            l,A,ok=fit.root_rows(root,V,de,dp,w.op['root_eps'],w.s.radius,w.s.lam)
            def amount(Y):
                R=fit.collar.roots.read(Y,w.p[:,0],w.ps,w.s.lam,w.s.radius,w.op['root_eps'])
                return R['window_lower']-R['ball_ceiling']
            dr=(amount(Y)-amount(Z))/(2*t);delta=A@D
            if ok.any():rec['radius_above_ball']=dict(simple=int(ok.sum()),relative=np.linalg.norm((dr-delta)[ok])/max(1.,np.linalg.norm(delta[ok])))
    rec['probe_amplitude']=t
    return rec


def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_linear_programs=0,previous_fractions=0,previous_boundary_enclosures=0,
        initial_replay=[],stages=[],held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0
        f=out/'summary.tmp';f.write_text(json.dumps(base.plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,k):
        record=cfg[group][k];f=a.input/group/record['name']
        if base.ident(f)!=record:raise ValueError('Parent member does not match: '+group+'/'+f.name)
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as p:return {key:p[key].copy() for key in p.files}
    def write(name,**kw):
        f=out/name;np.savez_compressed(f,**kw);return base.ident(f)
    save()
    try:
        paid=read('selected','summary');sel=read('selected','controls');old=read('chart','summary')
        definition=read('chart','definition');original=read('reference','field');H=read('hard','field')
        if (paid['status']!='complete' or paid['selected_controls']!=cfg['selected']['controls'] or
             [step['selected'] for step in paid['steps']]!=[0.,.5,.24,.24,.24] or not paid['selected_certificate']['passed']
             or paid['source']['definition']!=cfg['chart']['definition'] or old['source']['state']!=cfg['reference']['field']
             or old['source']['radius_input']!=cfg['hard']['field']):raise ValueError('Different curvature or register anchor')
        hard=np.stack((H['hard_left'],H['hard_right_rotated']))
        g=previous.restore(definition,sel,original,hard);g.dyadic_source_deviation=max(old['source']['source_projection_gap'])
        axes=base.ref.RadiusAndAxes(definition['meridians'],g.L,original['physical'][0],definition['source_knots'],
            definition['W'],definition['Q'],definition['gate'],cfg['negative_curvature_blend'],cfg['sign_scale'],*op['reference_quadrature'])
        g.ref=base.Integral(axes);op['pole_height']=old['source']['pole_height']
        surface=space.Surface(g,sel['C'],paid['selected_certificate'],op);z=np.zeros(surface.n);B=5/surface.radius
        doc['source']=dict(accepted=cfg['selected']['controls'],registered_definition=cfg['chart']['definition'],
            reference=cfg['reference']['field'],hard=cfg['hard']['field'],pole_height=op['pole_height'],
            left_shoulder_focal_witness=paid['source']['retained_shoulder_focal'],target_curvature=B,length=surface.L,
            columns=[q.n for q in surface.F],exact_radius=paid['selected_certificate']['physical_ball_radius_exact'])
        for j in range(2):
            tag='held'+str(j);snap=read('selected',tag)
            if paid['held'][j]['file']!=cfg['selected'][tag]:raise ValueError('Parent map not bound to saved controls')
            x,u=snap['x'],snap['u'];W,_=surface.jets(x,u,z);p=axes.at(x)[1]
            d=np.max(np.linalg.norm(W-snap['X'],axis=-1),axis=(1,2));dp=float(np.max(abs(p[0]-snap['p'])))
            if np.max(d)>2e-7 or dp>2e-11:raise ValueError('Different zero shape or physical label continuation')
            doc['initial_replay'].append(dict(file=cfg['selected'][tag],cartesian_six_difference=d,reference_difference=dp))
            save()
        workers=[fit.Layout(surface,axes,hard,op,*op[key],shift) for key,shift in [('work',.147),('guard',.361)]]
        def read_both(z):return [w.read(z) for w in workers]
        current=read_both(z);doc['initial']=current
        def state():
            doc['selected']=write('actual-world-bending-and-material-coordinate-controls.npz',z=z,parent=sel['C'],t=g.t,
                shape_knots=surface.F[0].rad.x,label_knots=surface.F[1].rad.x)
            doc['selected_domain']=surface.ordered(z);doc['work_and_guard']=current;save()
        state()
        for i in range(op['stages']):
            row=dict(index=i,trials=[]);doc['stages'].append(row);save()
            D,model=fit.proposal(workers[0],z,i)
            row['model']=model;row['direction']=write('bending-and-labels-direction-%d.npz'%i,parent=z,direction=D)
            save()
            row['differential']=directional_read(workers[0],z,D);save()
            best=(assessment(current,B),z,current,0.)
            # Full values below the strict global order threshold get a separate
            # held reading. A uniform rescaling is only a line search.
            limits=[1.,1.,float(surface.cert['azimuth'])]
            caps=[]
            for k,(family,idx,limit) in enumerate(zip(surface.F,surface.parts,limits,strict=True)):
                old_size=family.exact_bound(z[idx],ds=int(k==1),du=int(k==2))
                delta_size=family.exact_bound(D[idx],ds=int(k==1),du=int(k==2))
                if delta_size:caps.append(float((space.rational(limit)-old_size)/delta_size))
            safe=min(1.,.92*min(caps)) if caps else 1.
            raw=surface.ordered(z+D);row.update(full_proposed_domain=raw,conservative_admissible_scale=safe)
            for amp in sorted({float(q)*(1. if raw['passed'] else safe) for q in op['fractions']},reverse=True):
                c=z+amp*D;gate=surface.ordered(c);t=dict(amplitude=amp,domain=gate);row['trials'].append(t)
                if gate['passed']:
                    try:
                        mm=read_both(c);cost=assessment(mm,B);ok=guard(mm,current)
                        t.update(actual=mm,score=cost,guards=ok)
                        if ok and cost<best[0]-1e-8:best=(cost,c,mm,amp)
                    except (np.linalg.LinAlgError,FloatingPointError,ValueError) as err:t['evaluation_error']=repr(err)
                save()
            _,z,current,row['accepted']=best;state()
            if row['accepted']==0 and i>0:break
        for j in range(2):
            rep,x,u,W=base.snap(surface,axes,z,hard,B,op,j);physical,_=surface.fields(x,u,z,True)
            w=fit.Layout(surface,axes,hard,op,*op['held'][j],.337+j*.1);extra=w.read(z)
            E,II,normal,area,lo,hi,ks,support=base.cart.geometry(physical,axes.at(x)[1][0,:,None],B)
            rep.update(independent_pair=extra,fixed_world_peak=previous.principal_site(physical,axes.at(x)[1][0],x,u,B),
                file=write('held-world-and-material-bridge-%d.npz'%j,x=x,u=u,material=W,world=physical,p=axes.at(x)[1][0],
                world_kappa=ks,world_area=area,world_support=support))
            doc['held'].append(rep);save()
        doc['scope']='The new position changes in world coordinates. Both material labels also vary. Exact rational bounds preserve the closed-rim two-jets, open annulus, strict coordinate order and the previously fixed centered ball. Full physical bending and normal balls are independently measured at immutable azimuths. The Gram, phase, radius window and formal second-form branches are material-site readings. The candidate is a finite map of the stored rim spectra. Continuous reach and common metric of a closed moving surface remain open.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
