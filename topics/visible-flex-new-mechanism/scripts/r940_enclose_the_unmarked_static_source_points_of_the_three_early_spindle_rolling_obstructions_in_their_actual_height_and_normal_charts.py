"""Place sixteen witness seeds on the analytic pre-motion surface using interval support geometry."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_certify_only_new_children_of_the_remaining_initial_spindle_cells_with_saved_native_stations_and_restricted_bernstein_blossoms as directed


class EnclosedSource(Exception):
    def __init__(self,X):
        self.X=X


def halt_before_initial_only_contractions(state,*args,**kw):
    # The positive-time motion uses this bounded surface. The later radial map and
    # four compact support corrections on the static reference are not in this parent.
    raise EnclosedSource(state[0])


def sq_error(box,point):
    return sum(max(abs(Q(float(lo))-Q(float(v))),abs(Q(float(hi))-Q(float(v))))**2
               for lo,hi,v in zip(box.l[0],box.h[0],point,strict=True))


def transfer(cfg,src,out,test,n,unused):
    tic=time.perf_counter();rows=[]
    probe=directed.probe;p=directed.p
    meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    lo=p.q(meta['domain_lo'])
    clocks=[(p.q(meta['normalized_d']),p.q(meta['normalized_fade']))]
    clocks += [(p.q(z),p.q(f)) for z,f in meta['released_options']['clocks']]
    hi=lo+max(2*z+f for z,f in clocks)
    probe.rank.radial_frame=halt_before_initial_only_contractions
    for j in cfg['anchors']:
        table=json.loads((src/f'upstream-position-obstruction-ancestry-and-material-chart-definitions-{j}.json').read_text())
        charts=table['source_charts']
        def inner(name):return f'inner_{charts.index(name)}_'
        no_ball=inner('parent_18.initial.world.eval');old_source=inner('parent_18.initial.eval')
        moved=inner('parent_30.motion.eval')
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as data:
            q=data['material'];X=data[no_ball+'X'];N=data[no_ball+'N'];target=data[old_source+'X'];motion=data[moved+'X']
        records=[];nangle=1<<cfg['normal_angle_bits']
        for i,(position,normal,old) in enumerate(zip(X,N,target,strict=True)):
            z=Q(float(position[2]));az=np.asarray(normal[:2]).copy()
            if az@position[:2]<0:az=-az
            angle=float(np.arctan2(az[1],az[0]))%(2*np.pi)
            a=int(np.floor(angle*nangle/(2*np.pi)))%nangle
            row=dict(id=i,material=[v.hex() for v in q[i]],z=str(z),normal_turn=str(Q(2*a+1,2*nangle)),
                     nominal_N=normal.tolist(),nominal_after_gauge=position.tolist(),nominal_after_bounded=old.tolist(),
                     nominal_after_hard_motion=motion[i].tolist())
            if not lo<=z<=hi:
                row.update(enclosed=False,reason='outside the certified lower support chart')
            else:
                try:
                    test(z,z,np.array([a],dtype=np.int64),nangle,True)
                except EnclosedSource as solved:
                    b=solved.X
                    if not np.isfinite(b.l).all() or not np.isfinite(b.h).all() or np.any(b.l>b.h):
                        raise ArithmeticError('Invalid coordinate enclosure')
                    e=sq_error(b,old);m=sq_error(b,motion[i])
                    # An exact definition at the chosen z and direction suffices for unmarked reach.
                    row.update(enclosed=True,position_lower=[float(v).hex() for v in b.l[0]],
                         position_upper=[float(v).hex() for v in b.h[0]],squared_error_to_static=str(e),
                         error_upper_display=float(np.nextafter(np.sqrt(float(e)),np.inf)),
                         maximum_width=float(np.max(b.h[0]-b.l[0])),
                         first_motion_is_identity_if_below_both_gates=Q(float(b.h[0,2]))<min(Q(float(.12)),Q(float(.126))),
                         squared_error_to_first_motion_if_identity=str(m))
                except (ArithmeticError,ValueError) as error:
                    row.update(enclosed=False,reason=str(error))
                else:raise RuntimeError('The geometry probe failed to reach the physical-source stage')
            records.append(row)
        rows.append(dict(index=j,rows=records))
        (out/'actual-static-source-point-enclosures-for-original-spindle-obstructions.json').write_text(json.dumps(rows,allow_nan=False))
        print('REGISTERED_DIRECTED_ORIGINAL_POINTS',json.dumps(dict(index=j,points=len(records),true_source_points=sum(y['enclosed'] for y in records),
              z=[min(float(Q(y['z'])) for y in records),max(float(Q(y['z'])) for y in records)],
              error_max=max((y['error_upper_display'] for y in records if y['enclosed']),default=None),
              width_max=max((y['maximum_width'] for y in records if y['enclosed']),default=None),
              first_motion_identity=sum(y.get('first_motion_is_identity_if_below_both_gates',False) for y in records),
              unresolved=[y['reason'] for y in records if not y['enclosed']])),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(anchors=[dict(index=a['index'],enclosed=sum(r['enclosed'] for r in a['rows'])) for a in rows],
                                                   elapsed_after_setup=time.perf_counter()-tic),allow_nan=False))


def main(cfg,src,out):
    p=directed.probe
    p.Tensor=directed.ContractedTensor
    p.LiveNative=directed.previous.rec.Direct
    directed.previous.joint.native_quadratic=directed.previous.rec.point_quadratic
    p.TwoEndedSigned=directed.SavedStation
    p.angular=directed.previous.original_angles
    with np.load(src/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz') as z:
        directed.station_archive={k:z[k] for k in z.files}
    p.main(cfg,src,out,transfer)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
