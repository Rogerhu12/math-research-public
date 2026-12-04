"""Read the accepted axes and saved complete Cartesian position. No previous optimization or PDE is evaluated."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_enclose_every_registered_quarter_chord_between_the_two_closed_spindle_mirrors as gate
import r938_lift_both_continuous_mirror_curvatures_into_one_twice_differentiable_spindle_position as shape


def fixed_part(self,s,w,axis,D):
    zero=np.zeros(2)
    return np.stack((D[0,axis],D[1,axis],zero,D[2,axis],zero,zero))


def source_at(full,nocorner,base,s,u,known):
    source=[q.jets([s],[u])[:,0,0] for q in (base,nocorner,full)]
    terms=[source[0],source[1]-source[0],source[2]-source[1],known-source[2]]
    norms=[np.linalg.norm(q,axis=-1).tolist() for q in terms]
    return dict(s=float(s),u=float(u),components_in_order=['angular_harmonics','unextended_curvature_value','two_sided_radial_corner','two_registered_radial_port_corrections'],
                component_norms=norms,position=[x[0].tolist() for x in terms],total_six_norms=np.linalg.norm(known,axis=-1).tolist())


def main():
    ap=argparse.ArgumentParser()
    for n in ('parent','out','config'):ap.add_argument('--'+n,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',quarter=[],measurements=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        q=out/'summary.tmp';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        for f in cfg['files']:
            path=args.parent/f['name']
            with path.open('rb') as fd:ok=path.stat().st_size==f['bytes'] and hashlib.file_digest(fd,'sha256').hexdigest()==f['sha256']
            if not ok:raise ValueError('The previously paid physical input changed')
        with np.load(args.parent/cfg['files'][0]['name'],allow_pickle=False) as z:data={k:z[k].copy() for k in z}
        paid=json.loads((args.parent/cfg['files'][3]['name']).read_bytes())
        if not paid['new_axes']['finite_both_axes_passed'] or paid['new_axes']['held_max']>=1.e-12:
            raise ValueError('The paid machine-precision four-displacement solution changed')
        doc['paid_axis_at_start']={k:paid['new_axes'][k] for k in ('held_four_positions','height','terminal_turn_and_curvature_linear_error','linear_inequalities_checked')}
        width=paid['selected_width'];G=shape.MirrorLift(data,width);W=shape.MirrorLift(data,width);B=shape.MirrorLift(data,width)
        W.smooth_difference=fixed_part.__get__(W);B.width=0.
        for j in (1,2):
            with np.load(args.parent/cfg['files'][j]['name'],allow_pickle=False) as z:
                J=z['six'];s=z['s'];u=z['u'];p=z['p'];gram=z['fixed_gram']
            g=np.max(abs(np.linalg.eigvalsh(gram)-1),axis=-1)
            M={}
            for key,score in [('gram',g),('position_norm',np.linalg.norm(J[0],axis=-1)),('angular_acceleration',np.linalg.norm(J[5],axis=-1)),
                              ('radial_acceleration',np.linalg.norm(J[3],axis=-1))]:
                ids=np.unravel_index(score.argmax(),score.shape)
                M[key]=source_at(G,W,B,float(s[ids[0]]),float(u[ids[1]]),J[:,ids[0],ids[1]])
                M[key]['peak']=float(score[ids])
            port=[]
            ix=(u>=0)&(u<=np.pi/2+1.e-14);axis=np.array([-1.,1.,0.])/np.sqrt(2)
            for side in (0,-1):
                speed=np.linalg.norm(J[2,side,ix],axis=-1)
                delta=J[2,side,ix]@axis
                port.append(dict(minimum_horizontal_projection=float(min(delta)),min_angular_speed=float(min(speed)),
                    maximum_absolute_speed_defect=float(max(abs(speed-p[side]))),at=float(u[ix][delta.argmin()])))
            doc['measurements'].append(dict(layout=j,registered_port_sample=port,source_components=M));save()
        for k in cfg['operator']['depths']:
            r=gate.quarter_bounds(data,k);r['depth']=k;doc['quarter'].append(r);save()
            if r['all_quarter_chords_strictly_shorter'] or r['one_quarter_chord_strictly_too_long']:break
        doc['status']='complete'
        doc['scope']='All-span rational chord test for the two stored continuous meridians. The component and port readouts are at actual saved positions and material angles. This run does not optimize a shape or repeat any previous LP.';save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
