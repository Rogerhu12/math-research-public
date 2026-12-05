"""Apply and verify joint physical and material steps on the five bounded-turn polar joins."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from flint import ctx
import r939_fit_the_whole_five_phase_polar_motion_to_one_meridian_length_profile_after_limiting_the_planar_turn_and_repairing_both_rim_collars as parent
import r939_solve_for_the_schur_lapse_angular_speed_and_shear_of_five_moving_waists_under_real_curvature_ball_and_full_rim_distance_constraints as fit
core=fit.core;earlier=parent.earlier;prev=parent.prev


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['joint_schur'];cfgturn=cfg['velocity_motion']
    L=cfgturn['length'];times=cfgturn['times'];r=.2997;ctx.prec=128;start=time.perf_counter_ns()
    args.out.mkdir(exist_ok=True);doc=dict(status='restoring the five bounded-turn position splines',source_run=cfg['velocity_return']['run'],steps=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        p=cfg[slot][key];raw=args.input/slot/p['name'];d=raw.read_bytes()
        assert len(d)==p['bytes'] and hashlib.sha256(d).hexdigest()==p['sha256']
        with np.load(raw,allow_pickle=False) as f:return dict(f)
    def save(name,**arrays):
        z=args.out/name;np.savez_compressed(z,**arrays);d=z.read_bytes()
        return dict(name=name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest())
    def cached(world,t):
        cache={}
        def base(s,u):
            a=np.ascontiguousarray(s);b=np.ascontiguousarray(u);key=(a.tobytes(),b.tobytes())
            if key in cache:return cache[key]
            W=earlier.finite_field(world,s,u)
            Y=prev.join.radial_image(W,np.zeros(3),1.488+.57*earlier.fields.smooth(t),.0105)[0]
            if len(s)<3100:
                if len(cache)>21:cache.pop(next(iter(cache)))
                cache[key]=Y
            return Y
        return base
    write()
    try:
        n=read('native','samples');ring=cfg['shifted']['ring'];table,_=prev.S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        models=[];hard=[];ends=[];grids=earlier.layouts(L,cfgturn)
        for j,t in enumerate(times):
            h=read('quarter_return','terminal'+str(j));hh=read('quarter_return','marked'+str(j))
            coef=read('velocity_return','coef'+str(j));e=earlier.fields.RuledEnd(t,h,2)
            def lo(s,u,b=t*np.pi/2):
                a=s.ravel();v=(u.ravel()+b)%(2*np.pi)
                return np.concatenate([table(1/512+a[i:i+64],v[i:i+64]) for i in range(0,len(a),64)],axis=1).reshape((6,)+s.shape+(3,))
            world=parent.turns.Whole(lo,e.upper,L,cfgturn,coef)
            models.append(core.Model(cached(world,t),L,o,t));hard.append((hh['X'],hh['N']));ends.append((lo,e.upper))
        grid=lambda a,b,shift:np.meshgrid(L*np.linspace(0,1,a),2*np.pi*(np.arange(b)+shift)/b,indexing='ij')
        sw,uw=grid(*o['work'],.03);sr,ur=grid(*o['paths'],.03)
        small=[(X[::4],N[::4]) for X,N in hard]
        prob=fit.Problem(models,small,times,sw,uw,sr,ur,r,o);K=models[0].size;C=np.zeros(4*K)
        s,u=sw.ravel()[7::19],uw.ravel()[7::19];model=models[2];x=np.zeros(K);rng=np.random.default_rng(193942)
        d=rng.normal(size=K);d/=np.linalg.norm(d);step=3e-7
        W,J=model.field(s,u,x,True);plus=model.field(s,u,x+step*d);minus=model.field(s,u,x-step*d)
        dif=(plus[1:3]-minus[1:3])/(2*step);est=np.einsum('k,kjni->jni',d,J)
        doc['tangent_fd_error']=float(abs(dif-est).max());write()
        if doc['tangent_fd_error']>3e-5:raise ArithmeticError('The complete spatial and two-label tangent derivative disagrees')
        zero,groups=prob.rows(C,False);doc['initial_work']=zero;write()
        last=zero
        for j,q in enumerate(o['passes']):
            linear,groups=prob.rows(C,True);weight=np.asarray(q['weight'])
            direction,rec=fit.direction(C,groups,weight,q['step'])
            rec.update(index=j,trials=[],accepted=0.)
            if direction is not None:
                score=fit.score(last,r,weight);new=None
                for amp in (1.,.5,.25,.125):
                    test=C+amp*direction
                    limits=[models[0].bounds(z) for z in test.reshape(4,K)]
                    if any(v[0]>=.80 or min(v[1:])<.22 for v in limits):
                        rec['trials'].append(dict(amplitude=amp,guard=limits));continue
                    value,_=prob.rows(test,False);sco=fit.score(value,r,weight)
                    rec['trials'].append(dict(amplitude=amp,score=sco,log_peak=value['log_peak'],k=max(value['curvature']),ball=max(value['ball'])))
                    if sco<score-1e-7:score=sco;new=(test,value);rec['accepted']=amp
                if new is not None:C,last=new
            doc['steps'].append(rec);doc['last_work']=last;write()
        doc['controls']=save('full-four-time-bernstein-physical-and-label-controls.npz',C=C.reshape(4,K),times=times)
        doc['layouts']=[]
        for l,(s,u) in enumerate(grids):
            Y=[];G0=[];row=dict(physical=[],forms=[])
            for j,(model,t) in enumerate(zip(models,times)):
                c=core.bernstein(t)@C.reshape(4,K);orig=model.physical(s.ravel(),u.ravel(),c).reshape((6,)+s.shape+(3,))
                one=model.field(s,u,c);Y.append(one)
                h=earlier.energy.metrics(orig,hard[j],r);actual=earlier.energy.metrics(one,hard[j],r)
                actual['geometry_layout']=h
                actual['hard_jet_error']=[np.max(abs(one[:,0]-ends[j][0](s[0],u[0])),axis=(1,2)).tolist(),
                      np.max(abs(one[:,-1]-ends[j][1](s[-1],u[-1],L)),axis=(1,2)).tolist()]
                actual['registered_field']=save(f'changed-schur-complete-{j}-{l}.npz',W=one,s=s,u=u)
                row['physical'].append(actual);G0.append(fit.diagonalize(one.reshape(6,-1,3),None)[1])
            g,ev=earlier.reference(Y);vv=np.stack(G0);ang=vv.max(axis=0)-vv.min(axis=0)
            row.update(common=save(f'changed-schur-common-material-tensor-{l}.npz',G=g,s=s,u=u),
                full_relative_peak=float(abs(ev-1).max()),eigen_ranges=[[float(z.min()),float(z.max())] for z in ev],
                schur_spread=ang.max(axis=1).tolist(),chord_gap=float(prev.material_chord_gaps(Y,hard,r).max()))
            sp,up=grid(22+6*l,84+40*l,.39+.22*l)
            routes=[]
            for model,t in zip(models,times):
                c=core.bernstein(t)@C.reshape(4,K);W=model.physical(sp.ravel(),up.ravel(),c).reshape((6,)+sp.shape+(3,))
                routes.append(core.distance_paths(W,None,o['short_reach']))
            upper=np.stack([v[0] for v in routes]);lower=np.stack([v[1] for v in routes]);bare=np.stack([v[2] for v in routes])
            row['free_rim_paths']=save(f'one-free-rim-path-for-each-starting-mark-{l}.npz',u=up[0],upper=upper,lower=lower,euclidean=bare)
            row['rim_gap']=float(np.max(lower.max(axis=0)-upper.min(axis=0)))
            row['plain_gap']=float(np.max(bare.max(axis=0)-upper.min(axis=0)))
            doc['layouts'].append(row);write()
        doc['status']='complete';doc['scope']='All true spatial updates, both triangular material maps, and independent-layout first forms and normal balls are measured on the finite five moving frames. The rim directional lower values minimize over a finite terminal circle sample. No interval-certified exclusion or all-time rolling tube is inferred.';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
