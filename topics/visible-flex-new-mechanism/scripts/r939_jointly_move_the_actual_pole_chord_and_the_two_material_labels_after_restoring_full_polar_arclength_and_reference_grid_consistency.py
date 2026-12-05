"""One frozen cap-compatible material metric, full material reparametrization and actual new bridge motion."""
import json,sys
from pathlib import Path
from fractions import Fraction
import numpy as np
import r939_change_the_full_arm_pose_at_fixed_pole_distance_and_fit_the_true_metric_after_two_material_coordinate_changes as joint
import r939_transfer_a_dyadic_three_dimensional_diameter_and_two_marked_endpoint_bounds_from_an_anchored_polar_triangle_net as anchor

import r939_restore_the_actual_bishop_front_and_audit_every_original_material_tensor_before_continuing_the_two_pole_sphere as audit
mod=joint.mod


def score(rows):
    return max(r['g']['max']+3.15*max(0.,*r['fixed_radius_ball'])+.58*max(0.,r['geometry']['diameters'][0]-7.25)
               +1.5*max(0.,r['geometry']['k']-1.34) for r in rows)


def save(out,data,layers):
    (out/'summary.json').write_text(json.dumps(data,indent=2,default=lambda x:x.item())+'\n')
    np.savez_compressed(out/'recover.npz',**dict({f'shape_{k}':v[0] for k,v in enumerate(layers)},
                                                **{f'coordinate_{k}':v[1] for k,v in enumerate(layers)}))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    z=[np.load(Path('rolled')/f'final-six-{i}.npz') for i in range(3)]
    mod.native.fit.f.wide.setup(cfg['actual_front'])
    pc=mod.native.b.POLE;S=mod.native.b.A/mod.native.b.el.CAP_RAD
    lbl=joint.charts.Labels(S,cfg['label_pieces'],cfg['label_degree'])
    ref=joint.charts.Reference(z[1]['s'],z[1]['u'],z[1]['one_reference'],S,pc)
    audits=[dict(name='one-grid cubic',rows=audit.check(ref,z,mod))]
    def good(x):return max(q['target_drift'] for q in x)<.036 and max(max(q['hard_empirical'],q['hard_reference']) for q in x)<1e-7
    if not good(audits[-1]['rows']):
        ref=audit.Pooled(z,S,pc)
        audits.append(dict(name='three original target grids',rows=audit.check(ref,z,mod)))
    print('TRUE_DONOR_GRIDS',json.dumps([mod.native.b.el.E,pc,S,audits]),flush=True)
    (out/'donor-check.json').write_text(json.dumps(audits,indent=2)+'\n')
    if not good(audits[-1]['rows']):raise ValueError('original hard metrics or archived reference grids disagree before optimization')
    np.savez_compressed(out/'fixed_reference.npz',radial=ref.rad,angular=ref.ang,
                        cholesky_coefficients=ref.C,S=S,POLE=pc,knots=lbl.bas.spline.t)
    layers=[];data=dict(initial=[],steps=[],final=[],target_radius=cfg['target_reach'],
       audits=audits,front=cfg['actual_front'],material_pole=pc,polar_scale=S,scope='one spline-interpolated positive tensor with exact round caps; geometry expressed on the old parameter then labels map to actual common material coordinates')
    save(out,data,layers)
    init_bounds=[]
    for iz,dat in enumerate(z):
        world=dat['world'];pp=dat['poles'];z0=anchor.cloud(pp[0]);z1=anchor.cloud(pp[-1]);d1,_=anchor.diameter(z1);_,d0=anchor.diameter(z0)
        mark=float(Fraction(d1-d0-4,2*anchor.UNIT))-1e-10
        init_bounds.append(anchor.transfer(world[0,0],world[-1,0],dat['s'],dat['u'],pp[[0,-1]],mark))
        del world
    data['source_diameter_proofs']=init_bounds;save(out,data,layers)
    print('TRUE_DONOR_DIAMETERS',json.dumps(init_bounds),flush=True)
    blocks=[joint.Block(z[i],ref,lbl,S,pc,cfg,cfg['train_time_skip']) for i in [0,1]]
    for b in blocks:
        base=b.evaluate((b.j,b.p,b.n),[]);data['initial'].append(base)
    save(out,data,layers);print('CHORD_INITIAL',json.dumps(data['initial']),flush=True)
    for stage,targets in enumerate(cfg['targets']):
        allr=[b.rows() for b in blocks]
        A=np.vstack([q[0] for q in allr]);v=np.concatenate([q[1] for q in allr]);k=np.concatenate([q[2] for q in allr])
        m=blocks[0].body.m;n=lbl.n
        tr=np.r_[np.tile(np.r_[np.full(6,cfg['rotation_box']),np.full(m-9,cfg['bridge_box']),np.full(3,cfg['chord_rotation_box'])],3),
                 np.full(6*n,cfg['label_box'])]
        raw,rr=joint.optimize(A,v,k,tr,targets)
        c=raw[:3*m].reshape(3,m);d=raw[3*m:].reshape(3,2*n)
        if np.max(abs(raw))<1e-11:
            data['steps'].append(dict(direction=rr,zero=True,trials=[],chosen=None));save(out,data,layers)
            print('CHORD_ZERO_DIRECTION',stage,json.dumps(rr),flush=True);break
        now=[b.evaluate((b.j,b.p,b.n),b.layers) for b in blocks];best=score(now);winner=None;trials=[]
        for h in cfg['amplitudes']:
            cert=lbl.rigorous_certificate(h*d)
            if not cert['positive']:
                trials.append(dict(h=h,positive_certificate=cert));continue
            fields=[b.trial(h*c,h*d) for b in blocks]
            reads=[b.evaluate(*f) for b,f in zip(blocks,fields)]
            val=score(reads);trials.append(dict(h=h,positive_certificate=cert,score=val,reads=reads))
            if val<best-1e-7 and max(r['geometry']['k'] for r in reads)<1.39 and max(r['g']['max'] for r in reads)<.265:
                best=val;winner=(h,fields)
        row=dict(direction=rr,trials=trials,chosen=None if winner is None else winner[0]);data['steps'].append(row)
        if winner is not None:
            h,field=winner;layers.append((h*c,h*d))
            for b,f in zip(blocks,field):b.accept(*f)
        save(out,data,layers)
        print('CHORD_STEP',stage,json.dumps([rr,row['chosen'],[(r['h'],round(r.get('score',-1),6),
              [[round(w['g']['max'],6),round(max(w['fixed_radius_ball']),6),round(w['geometry']['k'],6),
                round(w['geometry']['diameters'][0],5)] for w in r.get('reads',[])]) for r in trials]]),flush=True)
    del blocks
    for i,dat in enumerate(z):
        b=joint.Block(dat,ref,lbl,S,pc,cfg,1)
        for c,d in layers:b.accept(*b.trial(c,d))
        val=b.evaluate((b.j,b.p,b.n),b.layers)
        p0=b.p[0];p1=b.p[-1];z0=anchor.cloud(p0);z1=anchor.cloud(p1)
        a,_=anchor.diameter(z1);_,c=anchor.diameter(z0)
        # Subtract four coordinate rounding radii before halving the difference.
        mark=float(Fraction(a-c-4,2*anchor.UNIT))-1e-10
        enc=anchor.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],mark)
        gate=Fraction(1)
        for _,d in layers:gate*=Fraction(lbl.rigorous_certificate(d)['det_lower'])
        cap=(pc-abs(b.s))/S<.685
        hard=[];coords=[];Jall=[];gall=[]
        for t,j in zip(b.ts,b.j):
            y,u,M,G,Gs,Gu,g=lbl.all(ref,t,b.s,b.u,b.layers)
            hard.append(abs(mod.metrics(j[None])[0,cap]-g[cap]).max());coords.append(np.stack([y,u],axis=-1));Jall.append(M);gall.append(g)
        data['final'].append(dict(**val,diameter_anchor=enc,whole_time_det_lower=str(gate),
                                  exact_pole_pair_lower_on_vertices=mark,max_sampled_hard_gram=float(max(hard))))
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,s=b.s,u=b.u,times=b.ts,
                            old_coordinates_to_material=coords,material_jacobians=Jall,pulled_reference=gall,reference_here=ref.jets(b.s,b.u)[0])
        save(out,data,layers)
        print('CHORD_FINAL',i,json.dumps([val,enc,str(float(gate)),float(max(hard))]),flush=True)


if __name__=='__main__':main()
