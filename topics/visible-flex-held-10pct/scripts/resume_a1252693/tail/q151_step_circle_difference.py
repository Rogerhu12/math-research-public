"""Compare two genuine finite-core RK roots on all material radii using their common C2 height definition."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from q151_core_hull import fup,read,sha,span_bounds,up


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('lower-circles','upper-circles','lower-deep','upper-deep','lower-cut','upper-cut','lower-binding','upper-binding','lower-collar','upper-collar','out'):
        p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--predecessor',type=Path)
    a=p.parse_args()
    deep=[read(v) for v in (a.lower_deep,a.upper_deep)]
    for key in ('field','metric','fixed_cuff_bounds','exact_cut_B','registration_L_bounds','rotational_through_bounds'):
        assert deep[0][key]==deep[1][key],key
    data=[];packets=[];cuts=[];work_scales=[];work_terminals=[]
    for d,folder,cut,binding,collar in zip(deep,(a.lower_circles,a.upper_circles),(a.lower_cut,a.upper_cut),
            (a.lower_binding,a.upper_binding),(a.lower_collar,a.upper_collar),strict=True):
        pkt=read(folder/'return.json');nf=folder/'computational-circles.npz'
        assert pkt['input']['state']==d['source_state'] and sha(nf)==pkt['all_circles_sha256']==d['scientific_inputs']['circles']
        assert sha(binding)==pkt['input']['binding']==d['scientific_inputs']['binding']
        assert sha(collar/'return.json')==pkt['input']['collar']==d['scientific_inputs']['collar']
        bind=read(binding);assert bind['annulus_sha256']==d['field'] and bind['annulus_geometry']==d['metric']
        native_h=F(bind['h']);native_r=F(d['root_work_radius'])
        lo,hi=map(F,d['registration_L_bounds'])
        # These are exact identities from the producing hull, before any float conversion.
        assert F(d['outer_common_frame']['ri_lower'])==lo*native_h*native_r
        assert F(d['outer_common_frame']['ri_upper'])==hi*native_h*native_r
        rot=native_h*F(read(collar/'terminal/circles.json')['next_radius'])
        assert list(map(F,d['rotational_through_bounds']))==[lo*rot,hi*rot]
        work_scales.append(native_h);work_terminals.append(rot)
        cr=read(cut.with_name('return.json'));assert cr['saved_root']==d['source_state'] and cr['field']==d['field'] and cr['metric']==d['metric']
        assert cr['verified'] and sha(cut)==cr['boundary_sha256'] and max(cr['root_blocks'].values())<1e-9
        with np.load(cut) as zz:cuts.append({k:zz[k].copy() for k in ('U','P','J','physical_second')})
        with np.load(nf) as f:data.append(f['nodes'].copy())
        packets.append(pkt)
    assert deep[0]['source_state']!=deep[1]['source_state'] and packets[0]['stages']==packets[1]['stages'] and packets[0]['modes']==packets[1]['modes']
    assert data[0][:,:2].tobytes()==data[1][:,:2].tobytes() and cuts[0]['U'].tobytes()==cuts[1]['U'].tobytes()
    n,m=packets[0]['stages'],packets[0]['modes'];assert data[0].shape==data[1].shape==(n+1,3*m+4)
    assert work_scales[0]==work_scales[1] and work_terminals[0]==work_terminals[1]
    h,rot=work_scales[0],work_terminals[0];L0=F(deep[0]['registration_L_bounds'][0])
    zeros=([F(0)]*m,[F(0)]*m,[F(0)]*m,F(0),F(0));knots=[(rot,zeros)]
    for x,y in zip(data[0][::-1],data[1][::-1],strict=True):
        v=[F(b)-F(a) for a,b in zip(x[2:],y[2:])]
        knots.append((h*F(x[1]),([h*z for z in v[:m]],v[m:2*m],[z/h for z in v[2*m:3*m]],v[-2],v[-1]/h)))
    vals=dict(height_over_r_squared=F(0),gradient_over_r=F(0),hessian=F(0));signed=F(0)
    for (lo,left),(hi,right) in zip(knots,knots[1:]):
        U,_,P,H,mean,hvv=span_bounds(lo,hi,left,right);dd=hi-lo
        vals['height_over_r_squared']=max(vals['height_over_r_squared'],(abs(signed)+dd*mean+H)/(L0*lo**2))
        vals['gradient_over_r']=max(vals['gradient_over_r'],(U+P)/(L0*lo))
        vals['hessian']=max(vals['hessian'],hvv/L0)
        signed+=dd*((left[3]+right[3])/2+dd*(left[4]-right[4])/12)
    norms={k:up(v) for k,v in vals.items()}
    result=dict(field=deep[0]['field'],metric=deep[0]['metric'],stages=n,modes=m,identical_physical_circles=True,
            roots=[z['source_state'] for z in deep],normalized_entire_C2_height_difference={k:fup(v) for k,v in norms.items()},
            exact_bounds={k:str(v) for k,v in norms.items()},original_native_h=str(h),original_work_terminal=str(rot),
            source_binding_sha256=[sha(a.lower_binding),sha(a.upper_binding)],
            cut_max_component_changes={k:float(np.max(abs(cuts[1][k]-cuts[0][k]))) for k in ('P','J','physical_second')},
            scope='Continuous normalized difference of the two measured finite Hermite height fields on the same registered physical disk. The outer derivative differences are componentwise binary64 diagnostics.')
    if a.predecessor:
        prev=read(a.predecessor)
        assert prev['field']==result['field'] and prev['metric']==result['metric'] and prev['roots'][1]==result['roots'][0]
        result['successive_bound_decreased']={k:v<F(prev['exact_bounds'][k]) for k,v in norms.items()}
        result['predecessor_sha256']=sha(a.predecessor)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)


if __name__=='__main__':main()
