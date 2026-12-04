"""Resume the four accepted wide collar steps in fixed-world bending and moving material coordinates."""
import argparse,json,time,traceback
from pathlib import Path
import numpy as np
import hashlib
from scipy.spatial import cKDTree
import r938_redistribute_the_actual_world_meridian_bending_and_the_two_material_labels_of_the_wide_bridge as last
import r938_recenter_the_returned_world_surface_and_localize_its_bends_at_the_right_rim_and_mid_meridian as local
import r938_constrain_the_actual_right_meridian_curvature_and_the_two_ordered_spatial_ball_distances as constrained
import r938_continue_the_certified_wide_cylindrical_annulus_in_both_physical_rim_collars as previous
import r938_fit_the_material_radius_window_and_the_world_meridian_bending_of_the_same_cylindrical_bridge as fit

base=previous.parent
space=fit.space


def physical_balls(w,X):
    _,N,*_=w.spectra(X);P,n=w.cloud(X[0],N);tree=cKDTree(P);out=[]
    for sign in (-1,1):
        C=P+sign*n/w.B;dist,j=tree.query(C,k=10)
        i=np.broadcast_to(np.arange(len(P))[:,None],j.shape);d=P[j]-P[i]
        clean=(j!=i)&(np.sum(d*d,axis=-1)>1e-19)
        val=np.where(clean,1/w.B-dist,-np.inf)
        idx=np.unravel_index(np.argmax(val),val.shape)
        out.append(dict(sign=sign,penetration=float(max(0.,val[idx])),source=int(i[idx]),target=int(j[idx]),
            chord=float(np.linalg.norm(d[idx]))))
    return out


def inspect(w,z):
    report=w.read(z)
    for name,world in [('material',False),('world',True)]:
        W,_=w.s.fields(w.x,w.u,z,world);report[name]['spatial_balls']=physical_balls(w,W)
        T,U,H=W[1:4];_,N,*_=w.spectra(W);k=fit.dot(N,H)/fit.dot(T,T)
        j=np.argmax(abs(k),axis=1);ii=np.arange(len(j))
        region=w.x>=w.op['right_active_start'];ii=ii[region];i=ii[np.argmax(abs(k[ii,j[ii]]))]
        report[name]['greatest_right_meridian_normal_curvature']=dict(value=float(k[i,j[i]]),x=float(w.x[i]),angle=float(w.u[j[i]]))
        ix=int(np.argmin(abs(w.x-.993)));report[name]['at_fixed_993_mirror']=float(k[ix,0])
    return report


def assessment(pair,B):
    prior=last.assessment(pair,B)
    return prior+max(2.*sum(b['penetration'] for b in q['world']['spatial_balls']) for q in pair)


def guard(new,old):
    if not last.guard(new,old):return False
    for c,b in zip(new,old,strict=True):
        for name in ('world','material'):
            if any(x['penetration']>y['penetration']+.0015 for x,y in zip(c[name]['spatial_balls'],b[name]['spatial_balls'],strict=True)):return False
    return True


def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_linear_programs=0,previous_fractions=0,previous_boundary_enclosures=0,
        initial_replay=[],stages=[],held=[],old_separated_least_squares=0,old_separated_amplitudes=0)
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
        prior_file=Path(__file__).resolve().parents[1]/cfg['prior_config']['path'];prior_data=prior_file.read_bytes()
        if hashlib.sha256(prior_data).hexdigest()!=cfg['prior_config']['sha256']:raise ValueError('Different parent control basis')
        former=json.loads(prior_data)['fit'];moved=read('bending','summary');state0=read('bending','controls')
        if (moved['status']!='complete' or len(moved['stages'])!=3 or sum(len(v['trials']) for v in moved['stages'])!=15
            or any(v['accepted']==0 for v in moved['stages']) or moved['source']['accepted']!=cfg['selected']['controls']
            or moved['selected']!=cfg['bending']['controls'] or not moved['selected_domain']['passed']
            or not np.array_equal(state0['t'],g.t) or not np.array_equal(state0['parent'],sel['C'])):
            raise ValueError('Could not identify all three accepted physical bends')
        anchor=space.Surface(g,sel['C'],paid['selected_certificate'],former)
        surface=local.Recentered(anchor,state0['z'],moved['selected_domain'],op);z=np.zeros(surface.n);B=5/surface.radius
        doc['source']=dict(accepted_bending=cfg['bending']['controls'],older_anchor=cfg['selected']['controls'],registered_definition=cfg['chart']['definition'],
            reference=cfg['reference']['field'],hard=cfg['hard']['field'],pole_height=op['pole_height'],
            left_shoulder_focal_witness=paid['source']['retained_shoulder_focal'],target_curvature=B,length=surface.L,
            columns=[q.n for q in surface.F],exact_radius=paid['selected_certificate']['physical_ball_radius_exact'])
        for j in range(2):
            tag='held'+str(j);snap=read('bending',tag)
            if moved['held'][j]['file']!=cfg['bending'][tag]:raise ValueError('Different material or world map')
            x,u=snap['x'],snap['u'];p=axes.at(x)[1][0]
            dif={}
            for key,world in [('material',False),('world',True)]:
                W,_=surface.fields(x,u,z,world)
                dif[key]=np.max(np.linalg.norm(W-snap[key],axis=-1),axis=(1,2))
            if max(np.max(v) for v in dif.values())>2e-7 or np.max(abs(p-snap['p']))>2e-11:raise ValueError('Physical or material zero chart changed')
            doc['initial_replay'].append(dict(file=cfg['bending'][tag],six_differences=dif,reference=float(np.max(abs(p-snap['p'])))))
            save()
        workers=[fit.Layout(surface,axes,hard,op,*op[key],shift) for key,shift in [('work',.147),('guard',.361)]]
        def read_both(z):return [inspect(w,z) for w in workers]
        current=read_both(z);doc['initial']=current
        def state():
            doc['selected']=write('accepted-recentered-right-meridian-and-middle-label-controls.npz',z=z,anchor=state0['z'],parent=sel['C'],t=g.t)
            doc['selected_domain']=surface.ordered(z);doc['work_and_guard']=current;save()
        state()
        for i in range(op['stages']):
            row=dict(index=i,trials=[]);doc['stages'].append(row);save()
            D,model=constrained.direction(workers[0],z,i)
            row['model']=model
            if D is None:
                save();continue
            row['direction']=write('local-physical-and-coordinate-direction-%d.npz'%i,parent=z,direction=D)
            save()
            row['differential']=last.directional_read(workers[0],z,D);save()
            best=(assessment(current,B),z,current,0.)
            # Full values below the strict global order threshold get a separate
            # held reading. A uniform rescaling is only a line search.
            caps=[]
            for k,(family,idx,room) in enumerate(zip(surface.F,surface.parts,surface.room(z),strict=True)):
                size=family.exact_bound(D[idx],ds=int(k==1),du=int(k==2))
                if size:caps.append(float(room/size))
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
            w=fit.Layout(surface,axes,hard,op,*op['held'][j],.337+j*.1);extra=inspect(w,z)
            E,II,normal,area,lo,hi,ks,support=base.cart.geometry(physical,axes.at(x)[1][0,:,None],B)
            rep.update(independent_pair=extra,fixed_world_peak=previous.principal_site(physical,axes.at(x)[1][0],x,u,B),
                file=write('held-local-meridian-world-and-material-%d.npz'%j,x=x,u=u,material=W,world=physical,p=axes.at(x)[1][0],
                world_kappa=ks,world_area=area,world_support=support))
            doc['held'].append(rep);save()
        doc['scope']='The new chart is centered on the selected physical bend. The compact windows change the physical position and both labels. The signed meridian normal curvature and two sampled ball-center distances have their own epigraphs. Exact rational bounds preserve the closed-rim two-jets, open annulus, strict coordinate order and the previously fixed centered ball. Full physical bending and normal balls are independently measured at immutable azimuths. The Gram, phase, radius window and formal second-form branches are material-site readings. The candidate is a finite map of the stored rim spectra. Continuous reach and common metric of a closed moving surface remain open.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
