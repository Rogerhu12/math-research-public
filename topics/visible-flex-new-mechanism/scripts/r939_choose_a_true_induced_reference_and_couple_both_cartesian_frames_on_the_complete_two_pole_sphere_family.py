"""A fixed actual reference-time immersion defines each candidate metric on the entire original material sphere."""
import json,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
import r939_move_a_real_reference_frame_and_all_other_spindle_sphere_frames_with_one_integrable_spatial_field as field
import r939_transfer_a_dyadic_three_dimensional_diameter_and_two_marked_endpoint_bounds_from_an_anchored_polar_triangle_net as anchor

mod=field.mod


def save(out,report,layers):
    (out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda v:v.item())+'\n')
    vals={}
    for i,(sites,x) in enumerate(layers):
        for k,v in sites.items():vals[f'{i}_{k}']=v
        vals[f'{i}_coefficients']=x
    np.savez_compressed(out/'physical_steps.npz',**vals)


def score(rows):
    return max(r['metric']['max']+.08*r['metric']['rms']+8*max(0.,*r['balls'])+
               2.0*max(0.,r['geometry']['k']-1.314)+.45*max(0.,r['geometry']['diameters'][0]-7.25) for r in rows)


def check_response(b,tref):
    ir=np.argmin(abs(b.ts-tref));it=0 if ir!=0 else len(b.ts)-1
    j0=b.j[ir];jt=b.j[it]
    g=mod.metrics(j0[None])[0];_,L,Q=mod.read(jt[None],g)
    ii,kk=np.unravel_index(np.argmax(abs(L[0]-1)),L[0].shape)
    v=Q[0,ii,:,kk]
    c=np.random.default_rng(383174).uniform(-.3,.3,(4,b.body.m))
    hs=1e-4
    def velocity(i,j):
        model=b.body;model.tau=b.ts[i];model.pieces(j,b.p[i])
        z=model.columns(np.array([ii]))
        vel=np.einsum('pnmj,m->pnj',z,field.time(b.ts[i])@c)
        return v[0]*vel[1,0]+v[1]*vel[2,0]
    def tangent(j):return v[0]*j[1,ii]+v[1]*j[2,ii]
    dr=velocity(ir,j0);dt=velocity(it,jt);R=tangent(j0);T=tangent(jt)
    lam=(T@T)/(R@R)
    deriv=2*(T@dt-lam*(R@dr))/(R@R)
    def function(delta):
        X=b.body.move(jt,b.p[it],b.n[it],b.ts[it],delta*c)[0]
        Y=b.body.move(j0,b.p[ir],b.n[ir],b.ts[ir],delta*c)[0]
        A=tangent(X);B=tangent(Y);return (A@A)/(B@B)
    fd=(function(hs)-function(-hs))/(2*hs)
    return dict(native_site=int(ii),time=float(b.ts[it]),analytic=float(deriv),central=float(fd),error=float(abs(fd-deriv)))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    mod.native.fit.f.wide.setup(.048)
    assert abs(mod.native.b.POLE-6.925201382626209)<1e-9
    z=[np.load(Path('newtensor')/f'final-six-{i}.npz') for i in range(3)]
    report=dict(source=cfg['source_run'],reference_candidates=[],stages=[],initial=[],final=[],derivative_checks=[],
       material='the original common native s,u at every time; using the old independently fitted coordinates would be a different physical correspondence')
    layers=[]
    full=[field.Block(dat,cfg,1) for dat in z[:2]]
    for t in cfg['reference_candidates']:
        rr=[]
        for b in full:
            g=b.reference(t);h=mod.read(b.j,g)[0]
            rr.append(dict(peak=h['max'],rms=h['rms']))
        report['reference_candidates'].append(dict(time=t,read=rr))
    tref=min(report['reference_candidates'],key=lambda q:max(r['peak'] for r in q['read']))['time']
    report['reference_time']=tref
    print('TRUE_REFERENCE_CANDIDATES',json.dumps([tref,report['reference_candidates']]),flush=True)
    save(out,report,layers);del full
    for data in z:
        b=field.Block(data,cfg,1)
        report['initial'].append(b.evaluate((b.j,b.p,b.n),tref));del b
    save(out,report,layers)
    print('INDUCED_START',json.dumps(report['initial']),flush=True)
    blocks=[field.Block(dat,cfg,cfg['train_time_skip']) for dat in z[:2]]
    for st in range(cfg['stages']):
        sites=field.hotspots(blocks[0],tref,cfg['physical_centers'],cfg['widths'])
        for b in blocks:b.init_moves(sites)
        if st==0:
            check=check_response(blocks[0],tref)
            report['derivative_checks'].append(check);save(out,report,layers)
            print('TRUE_FRAME_DERIVATIVE',json.dumps(check),flush=True)
            if check['error']>1e-6:raise ValueError('actual reference and material derivative mismatch')
        batches=[b.rows(tref) for b in blocks]
        A=np.vstack([q[0] for q in batches]);v=np.concatenate([q[1] for q in batches]);k=np.concatenate([q[2] for q in batches])
        m=blocks[0].body.origin_m
        trust=np.tile(np.r_[np.full(6,.025),np.full(m-9,.028),np.full(3,.012),
                            np.tile(np.r_[np.full(6,.027),np.full(3,.015)],len(sites['widths']))],4)
        now=[b.evaluate((b.j,b.p,b.n),tref) for b in blocks]
        target=[max(.03,max(r['metric']['max'] for r in now)-cfg['improvements'][st]),1.293,0,1.325,7.228]
        raw,result=field.joint.optimize(A,v,k,trust,target);c=raw.reshape(4,-1)
        winner=None;best=score(now);trials=[]
        if abs(c).max()>1e-10:
            for h in cfg['amplitudes']:
                w=[b.trial(h*c) for b in blocks]
                rr=[b.evaluate(x,tref) for b,x in zip(blocks,w)];val=score(rr)
                trials.append(dict(amplitude=h,score=val,reads=rr))
                if val<best-1e-7 and max(max(r['balls']) for r in rr)<.00020:
                    best=val;winner=(h,w)
        if winner is not None:
            h,w=winner;layers.append((sites,h*c))
            for b,f in zip(blocks,w):b.accept(f)
        item=dict(direction=result,target=target,trials=trials,center_labels=sites['native_labels'].tolist(),
                  selected=winner[0] if winner else None)
        report['stages'].append(item);save(out,report,layers)
        print('MOVING_REFERENCE',st,json.dumps([result,item['selected'],[[a['amplitude'],a['score']] for a in trials]]),flush=True)
        if winner is None:break
    del blocks
    for i,dat in enumerate(z):
        b=field.Block(dat,cfg,1)
        for sites,c in layers:
            b.init_moves(sites);b.accept(b.trial(c))
        R=b.evaluate((b.j,b.p,b.n),tref)
        p0,p1=b.p[0],b.p[-1]
        d1,_=anchor.diameter(anchor.cloud(p1));_,d0=anchor.diameter(anchor.cloud(p0))
        mark=float(Fraction(d1-d0-4,2*anchor.UNIT))-1e-10
        R['endpoint']=anchor.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],mark)
        R['native_position_change']=float(np.linalg.norm(b.j[:,0]-dat['world'][:,0],axis=-1).max())
        R['per_time_peak']=[mod.read(j[None],b.reference(tref))[0]['max'] for j in b.j]
        report['final'].append(R)
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,
                   s=b.s,u=b.u,times=b.ts,reference=b.reference(tref),reference_time=tref)
        save(out,report,layers)
        print('INDUCED_END',i,json.dumps(R),flush=True)


if __name__=='__main__':main()
