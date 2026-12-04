"""Fit independent polar dimensions and both complete planar mirror curves, then check the returned geometry."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_fit_both_mirror_headings_and_the_full_polar_disk_scale_under_world_normal_ball_constraints as axis

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3])
    o=cfg['operator'];rows=[];start=time.perf_counter_ns();doc=dict(status='entered',rows=rows)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        tmp=out/'pending.json';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def emit(name,x):print('NEW_LARGER_POLAR_SCALE_MIRRORS',name,json.dumps(x,allow_nan=False),flush=True)
    def write_npz(name,**kw):
        f=out/name;np.savez_compressed(f,**kw)
        return dict(name=name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    try:
        save();clouds={}
        for stride in o['cloud_strides']:
            pts=[];norm=[]
            for i in o['cloud_stations']:
                with np.load(inp/f'larger-shoulder-16384-station-{i:03}.npz') as data:
                    pts.append(data['frame'][0,::stride]);norm.append(-data['frame'][3,::stride])
            clouds[stride]=np.vstack(pts),np.vstack(norm)
        with np.load(inp/o['restart']) as f:
            raw=f['native_six_physical_jets'];u=f['u'];s=f['metric']
            # Only verify source identity at the common native mirror if that grid index is available.
            item=int(np.argmin(abs(u)));info=dict(native_angle=float(u[item]),X=raw[0,item].tolist(),P=float(s[0]),v=float(s[1]))
        assert abs(info['P']-1.1722250421807228)<2e-12
        doc['left_source']=info;save()
        for i,seed in enumerate(o['starts']):
            flip,star,*par=seed
            work=axis.Pair(o,o['work'],clouds[o['cloud_strides'][0]],bool(flip))
            p,hist=work.solve(par,bool(star))
            pre,_=work.read(p);fit,corr=axis.close_positions(work,p);post,_=work.read(fit)
            row=dict(index=i,cap_swapped=bool(flip),soft_support=bool(star),initial=par,working=pre,
                     correction=corr,returned=post,history=hist,held=[])
            rows.append(row);save()
            for k,(spec,stride) in enumerate(zip(o['held'],o['cloud_strides'][1:])):
                verify=axis.Pair(o,spec,clouds[stride],bool(flip));r,d=verify.read(fit)
                name=f'new-polar-scale-closed-mirrors-{i:02}-{k}.npz'
                r['object']=write_npz(name,parameters=fit,knots=verify.knots,controls=d['c'],x=verify.x,
                       X=d['X'],T=d['T'],N=d['N'],signed_curvature=d['K'],curvature_controls=d['kc'],
                       hard_left=verify.left,hard_right=d['tip'],new_cap_swapped=bool(flip),reach=o['reach'])
                row['held'].append(r);save()
            m=row['held'][-1];emit('candidate',dict(index=i,cap_swapped=bool(flip),parameters=m['parameters'],
                endpoint=m['absolute_position_error'],r_times_curvature=o['reach']*m['curvature_control'],
                shell=m['roof'],support=m['support'],hard=m['hard_gates'],penetrations=[y['penetration'] for y in m['balls']],
                min_vertical_speed=m['min_vertical_speed'],object=m['object']))
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
