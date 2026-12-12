"""Reconstruct both endpoints and the whole five-stage bridge after its nine shortest-path trees were changed."""
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb, ctx
import r940_certify_the_actual_six_material_witnesses_of_the_fourth_spherical_shape_and_its_nine_layer_full_positive_clock as four
import r940_change_the_entire_spherical_distance_signature_by_differentiating_every_shortest_path_tree_and_the_physical_metric as shape
core,cert,cal,tube,dy=four.core,four.cert,four.cal,four.tube,four.dy
register,unit,length=four.register,four.unit,four.length
material_chart,transferred_chart,clock_fields=four.material_chart,four.transferred_chart,four.clock_fields
physical_stages,all_time_radius=four.physical_stages,four.all_time_radius

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    def get(name):return np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz');last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
    fourth=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
    clock=get('genuine-positive-registration-of-the-entire-landmark-matched-spherical-movie.npz')
    model=core.fit.bank.old.Actual(root,cfg);base=core.make_base(root,model)
    old_record=json.loads((root/'original-six-step-geometry'/'directed-two-ends-and-the-positive-polynomial-material-map.json').read_text())
    old_chart=transferred_chart(model,get('frozen-full-tensor-parallel-physical-and-material-movie.npz'),old_record)
    stages,profiles=physical_stages(first,last,route,peak,fourth)
    fifth=get('whole-nine-true-distance-tree-and-physical-gram-correction-of-the-fifth-spherical-layer.npz')
    sq=fifth['normalizations'];tt=fifth['time']
    if sq.shape!=(25,2) or not np.array_equal(tt,np.linspace(0.,1.,25)) or min(sq[:,0])<=0:
        raise ValueError('fifth normalization nodes')
    h=fifth['coeff'];vectors=fifth['directions'];ends=fifth['time_ends']
    R0=arb('0.70997645');inradius,hist=all_time_radius(stages,peak,profiles,R0)
    last_mass=[]
    for i,t in enumerate((0.,1.)):
        keep=ends==t
        g=cert.Gaussian(fifth['centers'][keep],h[keep,None]*vectors[keep],float(fifth['width']))
        g.a=[cert.scaled(cert.vdy(v),dy(x)) for x,v in zip(h[keep],vectors[keep])]
        g.mass=sum(length(v).upper() for v in g.a)
        g.lip=(-arb(1)/2).exp()*g.mass/g.var.sqrt();g.hess=g.mass/g.var
        stages[i].append((g,dy(sq[0 if not i else -1,0]),dy(sq[0 if not i else -1,1])))
        last_mass.append(g.mass)
    middle=arb(0)
    for x,v,t in zip(h,vectors,ends):
        if t not in (0,1):
            tau=dy(t)
            middle+=abs(dy(x)).upper()*length(cert.vdy(v)).upper()/(4*tau*(1-tau))
    mass=max(last_mass)+middle
    width=dy(float(fifth['width']));lip=(-arb(1)/2).exp()*mass/width
    hess=mass/width**2
    if not lip<1:raise ArithmeticError('fifth ambient orientation')
    raw_radius=(1-lip)**2/((1+lip)/inradius+hess)
    maxoff=max(abs(dy(q)).upper() for q in sq[:,1]);mins=min(dy(s).lower() for s in sq[:,0])
    R=mins*(raw_radius-maxoff)
    apply,bounds,proj_error=clock_fields(clock)
    charts=[material_chart(model,j) for j in (0,1)]
    points=[[],[]];err=arb(0)
    for raw,proposal in zip(clock['witness_initial'],clock['witness_terminal']):
        a=unit(cert.vdy(raw));b=apply(a)
        err=max(err,length(cert.plus(b,unit(cert.vdy(proposal)),-1)).upper())
        for i,v in enumerate((a,b)):
            ray=charts[i](v)
            # Compare the interval harmonic convention against the numerical material chart before accepting.
            ref=model.model.site(float(i),np.array([[float(z.mid()) for z in v]]))[1][0]
            if max(abs(float(ray[k].mid())-ref[k]) for k in range(3))>1e-9:raise ArithmeticError('harmonic chart convention')
            points[i].append(cert.endpoint(base[i],ray,stages[i]))
    amps=[tube.initial.price.signed(points[0],points[1],clock['witness_weights'],sg) for sg in (1,-1)]
    newR=R
    parent=register.Physical(root,cfg,fourth)
    def world(t,q):
        S=shape.parent_sample(parent,t,q,np.ones(len(q)))
        F=register.select.mover.WorldFields(S[0],fifth['centers'],float(fifth['width']))
        h0=np.where(ends==t,h,0.)[:,None]*vectors
        return register.select.peakfit.material_price((S[0],S[1]),F,h0,sq[0 if t==0 else -1])[0]
    q=register.select.bank.old.lat.loop.joint.sphere(4)[0];chord=[]
    for i in (0,1):
        X=world(float(i),q);a,b=core.fit.farthest(X)
        pt=[cert.endpoint(base[i],charts[i](unit(cert.vdy(v))),stages[i]) for v in q[[a,b]]]
        chord.append(length(cert.plus(pt[0],pt[1],-1)))
    rep=dict(signed=[cal.lower(a) for a in amps],radius=cal.lower(newR) if newR>0 else None,stage_radii=hist,raw_fifth_radius=cal.lower(raw_radius),max_fifth_parallel=cal.upper(maxoff),fifth_mass_lip_hess=[cal.upper(x) for x in (mass,lip,hess)],clock_bounds=bounds,
             exact_clock_to_saved_chord=cal.upper(err),projective_endpoint_repair=proj_error,original_positive_chart_lower_and_rounding_loss=old_chart,
             diameter_chords=[cal.lower(z) for z in chord],audits=[])
    print('DIRECTED FIFTH WORLD SIX TRUE MARKS BOTH RIGID SIGNS',json.dumps(rep),flush=True)
    for level in cfg['levels']:
        final_map,scale,parallel=stages[0][-1]
        raw_stages=stages[0][:-1]+[(final_map,arb(1),arb(0))]
        Draw,rec=core.exactly_cover(base[0],raw_stages,level,cfg['direction_net'],R0)
        D=scale*(Draw+2*abs(parallel))
        rec['raw_final_gaussian_diameter_upper']=cal.upper(Draw)
        rec['diameter_upper']=cal.upper(D)
        rec['outer_parallel_position_allowance']=cal.upper(scale*2*abs(parallel))
        rec['unmarked_lower']=cal.lower((chord[1]-D)/2);rec['signed_margins']=[cal.lower(a-3*D/10) for a in amps]
        rep['audits'].append(rec)
        (out/'directed-all-nine-tree-fifth-world-diameter-and-six-true-material-witnesses.json').write_text(json.dumps(rep,indent=2)+'\n')
        print('DIRECTED FIFTH-WORLD WHOLE INITIAL DIAMETER',json.dumps(rec),flush=True)
        if rec['unmarked_lower']>0 and min(rec['signed_margins'])>0 and cal.upper(D)<cfg.get('diameter_goal',1e20):break
if __name__=='__main__':main()
