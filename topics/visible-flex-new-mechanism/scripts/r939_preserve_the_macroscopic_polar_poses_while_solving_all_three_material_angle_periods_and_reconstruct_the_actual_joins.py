"""Keep both physical pole positions and solve the three conjugate-angle periods on their returned whole annuli."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear
import r939_change_each_physical_radius_and_the_shared_material_tensor_by_the_actual_period_derivatives_of_all_three_ruled_cap_bridges as operator
fld=operator.fld
original=fld.original

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();opt=cfg['period_fit'];ret=cfg['weighted_return']
    doc=dict(status='recovering the most recent real position and tensor fields',source_run=ret['run'],steps=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**d):
        f=args.out/name;np.savez_compressed(f,**d);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    def read(slot,k):
        pin=cfg[slot][k];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Wrong archived geometry')
        with np.load(p,allow_pickle=False) as ar:return dict(ar)
    write()
    try:
        n=read('native','samples');ring=cfg['shifted']['ring']
        old=np.moveaxis(n['jets'][:ring+1:2,:,::max(1,len(n['u'])//92)],1,0).reshape(6,-1,3)
        oldN=original.S.parent.diam.fit.W.geometry(old)[0];hard=[];systems=[]
        for j in range(3):
            a=read('bridge_return','hard'+str(j));hard.append((np.vstack((old[0],a['X'])),np.vstack((oldN,a['N']))))
        for lay in range(2):
            W=[read('weighted_return',f'f{j}_{lay}') for j in range(3)]
            rr=read('weighted_return',f'g{lay}');s,u=rr['s'],rr['u']
            if any(not np.array_equal(s,a['s']) or not np.array_equal(u,a['u']) for a in W):raise ValueError('Two material grids were interchanged')
            systems.append(operator.Trial(s,u,cfg['ruled_motion']['free_length'],[a['W'] for a in W],rr['G'],opt))
        sys=systems[0];p=np.zeros(sys.count);r,J,stats=sys.evaluate(p,True)
        doc['starting']=stats;doc['parameters']=p.tolist();write()
        rng=np.random.default_rng(26752)
        for key,mask in [('common_metric',np.arange(sys.count)>=3*sys.nrad),('physical_radii',np.arange(sys.count)<3*sys.nrad)]:
            d=rng.normal(size=sys.count)*mask;d/=np.linalg.norm(d);eps=1e-7
            plus=sys.evaluate(p+eps*d,False)[0];minus=sys.evaluate(p-eps*d,False)[0]
            ref=(plus-minus)/(2*eps);gap=float(np.max(abs(J@d-ref))/max(1.,np.max(abs(ref))))
            doc.setdefault('initial_directional_errors',{})[key]=gap;write()
            if gap>4e-4:raise ArithmeticError('Measured variational period/eikonal Jacobian differs')
        history=[p.copy()];base_cost=float(r@r/2)
        for step in range(opt['steps']):
            r,J,stats=sys.evaluate(p,True);base=float(r@r/2)
            bounds=sys.budget;limit=opt['step_fraction']*bounds
            A=np.vstack((J,np.diag(.055/bounds)))
            raw=lsq_linear(A,np.r_[-r,np.zeros(sys.count)],bounds=(np.maximum(-limit,-bounds-p)-1e-11,np.minimum(limit,bounds-p)+1e-11),tol=1e-10)
            outcome=[];accepted=False
            for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                q=np.clip(p+scale*raw.x,-bounds,bounds)
                try:rv,_,st=sys.evaluate(q,False)
                except ValueError as e:
                    outcome.append(dict(scale=scale,issue=str(e)));continue
                cost=float(rv@rv/2);outcome.append(dict(scale=scale,cost=cost,periods=[z['period'] for z in st]))
                if cost<base-1e-10:
                    p=q;history.append(p.copy());accepted=True;break
            doc['steps'].append(dict(step=step,old=base,attempts=outcome,accepted=accepted))
            doc['parameters']=p.tolist();write()
            if not accepted:break
        doc['history_file']=save('complete-spatial-radius-and-common-tensor-steps.npz',values=np.asarray(history));write()
        reduced=[(a[::5],b[::5]) for a,b in hard];proposals=[];best=None
        labels=sorted(set((0,len(history)//2,len(history)-1)))
        for j in labels:
            c=history[j];q,_,info=sys.evaluate(c,False);coeff=None
            for amp in opt['amplitudes']:
                Y,metrics,coeff=sys.physical(c,amp,coeff=coeff)
                small=[y[:,::2,::3] for y in Y]
                peaks=[float(abs(original.S.parent.diam.fit.W.geometry(y.reshape(6,-1,3))[3]).max()) for y in small]
                balls=[max(original.small_balls(y,h,opt['radius'])) for y,h in zip(small,reduced)]
                gap=float(original.material_chord_gaps(small,reduced,opt['radius']).max())
                err=max(float(np.max(abs(np.log(z['full_relative_spectrum'])))) for z in metrics)
                score=1.2*np.linalg.norm(q)+err+.28*max(peaks)*opt['radius']+4*max(balls)+4*gap
                row=dict(state=j,amp=amp,objective=float(score),periods=[w['period'] for w in info],strain=err,k=peaks,balls=balls,chord=gap)
                proposals.append(row)
                if best is None or score<best[0]:best=(score,j,amp,coeff)
        doc['physical_candidates']=proposals;doc['outputs']=[]
        # Retain the solved period fields and the separately selected physical object even when they differ.
        for kind,j,amp in [('lowest_period_eikonal_cost',len(history)-1,opt['period_amplitude']),('combined_physical_score',best[1],best[2])]:
            c=history[j];coeff=None;record=dict(kind=kind,step=j,amp=amp,layouts=[]);doc['outputs'].append(record)
            for lay,system in enumerate(systems):
                try:
                    Y,zz,coeff=system.physical(c,amp,coeff=coeff)
                    _,_,measure=system.evaluate(c,False)
                except ValueError as ex:
                    record['layouts'].append(dict(layout=lay,failed=str(ex)));write();continue
                G,_=system.reference(c,False);gh=save(f'{kind}-shared-tensor-{lay}.npz',G=G.reshape(system.s.shape+(2,2)),s=system.s,u=system.u)
                row=dict(layout=lay,metric=gh,period_eikonal=measure,worlds=[])
                record['layouts'].append(row)
                for ph,y in enumerate(Y):
                    ps=fld.metrics(y,hard[ph],opt['radius'])
                    ps['peak_at']=[float(system.s.ravel()[ps['peak_site']]),float(system.u.ravel()[ps['peak_site']])]
                    row['worlds'].append(dict(physical=ps,material=zz[ph],field=save(f'{kind}-registered-bridge-{ph}-{lay}.npz',W=y,s=system.s,u=system.u)))
                row['chord']=float(original.material_chord_gaps(Y,hard,opt['radius']).max());write()
        doc['status']='complete';doc['scope']='Common tensors and radius fields in different designs are different. These are finite, independently evaluated smooth trial fields at three phases, with exact physical boundary positions retained and no vertical change of the caps. Holding the exact weighted linear solution in the full continuum, or the complete tube and the metric at every time, requires separate evidence.';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
