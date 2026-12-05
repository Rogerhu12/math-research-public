"""Start at the complete verified-front world, select one common tensor and change the real movie."""
import json,sys
from pathlib import Path
from fractions import Fraction
import numpy as np
import r939_jointly_move_the_actual_pole_chord_and_the_two_material_labels_after_restoring_full_polar_arclength_and_reference_grid_consistency as previous
import r939_fit_one_positive_full_material_tensor_to_every_time_of_an_already_registered_moving_sphere_by_finite_loewner_inequalities as tensor


joint=previous.joint
mod=previous.mod


class PriorCoordinates(joint.charts.Labels):
    def __init__(self,S,n,d,z):
        super().__init__(S,n,d)
        pair=z['old_coordinates_to_material']
        jac=z['material_jacobians']
        self.original={float(t):(p[:,0],p[:,1],j) for t,p,j in zip(z['times'],pair,jac)}

    def all(self,ref,t,s,u,stages):
        y,v,J=self.original[float(t)]
        for c in stages:
            y,v,J=self.step(t,y,v,J,c)
        G,Gs,Gu=ref.jets(y,v)
        return y,v,J,G,Gs,Gu,tensor.transpose(J)@G@J


def reference(z):
    ref=previous.audit.Pooled.__new__(previous.audit.Pooled)
    ref.rad=z['radial']
    ref.ang=z['angular']
    ref.C=z['cholesky_coefficients']
    ref.S=float(z['S'])
    ref.pole=float(z['POLE'])
    ref.u0=0.
    ref.h=2*np.pi/len(ref.ang)
    return ref


def make_block(z,ref,cfg,skip):
    lbl=PriorCoordinates(ref.S,cfg['label_pieces'],cfg['label_degree'],z)
    return joint.Block(z,ref,lbl,ref.S,ref.pole,cfg,skip)


def save(out,data,ref,layers):
    (out/'summary.json').write_text(json.dumps(data,indent=2,default=lambda x:x.item())+'\n')
    np.savez_compressed(out/'fitted_reference.npz',coef=ref.coef,radial_knots=ref.rad.t,
        angular_count=ref.na,limit=ref.limit,original_radial=ref.base.rad,original_angular=ref.base.ang,
        original_cholesky=ref.base.C,S=ref.S,POLE=ref.pole)
    np.savez_compressed(out/'new_layers.npz',**{f'shape_{i}':q[0] for i,q in enumerate(layers)},
                                            **{f'coord_{i}':q[1] for i,q in enumerate(layers)})


def assess(reads):
    return max(r['g']['max']+.1*r['g']['rms']+9*max(0.,*r['fixed_radius_ball'])+
        1.7*max(0.,r['geometry']['k']-1.30)+.4*max(0.,r['geometry']['diameters'][0]-7.223) for r in reads)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    parent=Path('corrected')
    previous.mod.native.fit.f.wide.setup(.048)
    base=reference(np.load(parent/'fixed_reference.npz'))
    assert abs(base.pole-mod.native.b.POLE)<1e-10 and abs(base.S-mod.native.b.A/mod.native.b.el.CAP_RAD)<1e-12
    src=[np.load(parent/f'final-six-{i}.npz') for i in range(3)]
    ref=tensor.Correction(base,cfg['reference_radial'],cfg['reference_angular'])
    frames=[]
    data=dict(parent=cfg['corrected_run'],gate='one common positive tensor; two old material shears recovered at every node',
              old_reference=[],reference_fit=[],stages=[],frozen_reference=[],final=[])
    for index,z in enumerate(src):
        w=z['world'];I=mod.metrics(w);del w
        U=z['old_coordinates_to_material'];J=z['material_jacobians'];gg=z['pulled_reference'];worst=0.;init=0.
        hard=(base.pole-abs(z['s']))/base.S<.65
        for t in range(len(I)):
            y,v=U[t].T;T=J[t]
            G=base.jets(y,v)[0]
            computed=tensor.transpose(T)@G@T
            err=abs(computed-gg[t]).max()
            worst=max(worst,float(err))
            H=np.linalg.inv(np.linalg.cholesky(gg[t]))
            init=max(init,float(abs(np.linalg.eigvalsh(H@I[t]@tensor.transpose(H))-1).max()))
            if abs(computed[hard]-I[t,hard]).max()>1e-8:
                raise ValueError(('incorrect hard metric',index,t))
            if index<2:
                frames.append(tensor.frame(ref,y,v,T,I[t]))
        data['old_reference'].append(dict(mesh=index,original_peak=init,pulled_component_error=worst))
        if worst>1e-8:
            raise ValueError(('wrong prior tensor',index,worst))
        del I,U,J,gg
    save(out,data,ref,[])
    print('RESTORED_ALL_FIVE',json.dumps(data['old_reference']),flush=True)
    data['reference_initial']=tensor.extremes(frames,ref.coef)
    history=tensor.fit(ref,frames,cfg['reference_levels'])
    data['reference_fit']=history
    data['reference_final']=tensor.extremes(frames,ref.coef)
    data['reference_uniform_ratio']=[1-2*ref.limit,1+2*ref.limit]
    save(out,data,ref,[])
    print('ONE_COMMON_FORM',json.dumps([data['reference_initial'],data['reference_final'],
          [[a['target'],a['chosen'],a['slack'],a['rows']] for a in history],float(abs(ref.coef).max())]),flush=True)
    del frames
    for i,z in enumerate(src):
        b=make_block(z,ref,cfg,1)
        data['frozen_reference'].append(b.evaluate((b.j,b.p,b.n),[]))
        del b
    save(out,data,ref,[])
    print('FROZEN_GEOMETRY',json.dumps(data['frozen_reference']),flush=True)
    blocks=[make_block(z,ref,cfg,cfg['train_time_skip']) for z in src[:2]]
    layers=[]
    for st,target in enumerate(cfg['targets']):
        rows=[b.rows() for b in blocks]
        A=np.vstack([x[0] for x in rows]);v=np.concatenate([x[1] for x in rows]);k=np.concatenate([x[2] for x in rows])
        b=blocks[0];m=b.body.m;n=b.lbl.n
        tr=np.r_[np.tile(np.r_[np.full(6,cfg['rotation_box']),np.full(m-9,cfg['bridge_box']),np.full(3,cfg['chord_rotation_box'])],3),
                 np.full(6*n,cfg['label_box'])]
        raw,result=joint.optimize(A,v,k,tr,target)
        c=raw[:3*m].reshape(3,m);d=raw[3*m:].reshape(3,2*n)
        if np.max(abs(raw))<1e-10:
            data['stages'].append(dict(direction=result,zero=True));save(out,data,ref,layers)
            print('ZERO_NEW_SHAPE',st,result,flush=True);break
        init=[b.evaluate((b.j,b.p,b.n),b.layers) for b in blocks]
        score=assess(init);winner=None;trials=[]
        for h in cfg['amplitudes']:
            cert=blocks[0].lbl.rigorous_certificate(h*d)
            if not cert['positive']:
                trials.append(dict(h=h,det=cert));continue
            proposed=[b.trial(h*c,h*d) for b in blocks]
            rr=[b.evaluate(*x) for b,x in zip(blocks,proposed)]
            value=assess(rr)
            trials.append(dict(h=h,score=value,read=rr,det=cert))
            if value<score-1e-7 and max(max(r['fixed_radius_ball']) for r in rr)<.00015:
                winner=(h,proposed);score=value
        if winner is not None:
            h,worlds=winner;layers.append((h*c,h*d))
            for b,w in zip(blocks,worlds):b.accept(*w)
        data['stages'].append(dict(direction=result,selected=None if winner is None else winner[0],trials=trials))
        save(out,data,ref,layers)
        print('NEW_SHAPE',st,json.dumps([result,data['stages'][-1]['selected'],[[a['h'],a.get('score')] for a in trials]]),flush=True)
        if winner is None:break
    del blocks
    prior_meta=json.loads((parent/'summary.json').read_text())
    for i,z in enumerate(src):
        b=make_block(z,ref,cfg,1)
        for c,d in layers:
            b.accept(*b.trial(c,d))
        vals=b.evaluate((b.j,b.p,b.n),b.layers)
        gate=Fraction(prior_meta['final'][i]['whole_time_det_lower'])
        for _,d in layers:gate*=Fraction(b.lbl.rigorous_certificate(d)['det_lower'])
        anchor=previous.anchor;z0=anchor.cloud(b.p[0]);z1=anchor.cloud(b.p[-1])
        d1,_=anchor.diameter(z1);_,d0=anchor.diameter(z0)
        mark=float(Fraction(d1-d0-4,2*anchor.UNIT))-1e-10
        endpoints=anchor.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],mark)
        coords=[];jacs=[];gs=[];err=0.
        cap=(base.pole-abs(b.s))/base.S<.65
        for t,j in zip(b.ts,b.j):
            s,u,J,G,Gs,Gu,g=b.lbl.all(ref,t,b.s,b.u,b.layers)
            coords.append(np.stack([s,u],-1));jacs.append(J);gs.append(g)
            err=max(err,float(abs(mod.metrics(j[None])[0,cap]-g[cap]).max()))
        data['final'].append(dict(**vals,whole_time_det_lower=str(gate),hard_error=err,endpoint_transfer=endpoints))
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,s=b.s,u=b.u,times=b.ts,
                   old_coordinates_to_material=coords,material_jacobians=jacs,pulled_reference=gs)
        save(out,data,ref,layers)
        print('FINAL_NEW_FORM',i,json.dumps([vals,float(gate),err,endpoints]),flush=True)


if __name__=='__main__':main()
