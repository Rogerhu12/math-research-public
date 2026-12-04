"""An endpoint tangent test on already enclosed geodesic clocks and true registered world frames."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_test_tilted_material_geodesics_between_the_two_registered_spindle_rims_at_exact_angular_offsets as ray

mer=ray.mer
ar=mer.ar


def unit(x):
    n=np.linalg.norm(x)
    if n<1e-14:raise ValueError('Indeterminate supporting direction')
    return x/n


def ideal_split(a,b,L,B):
    return np.clip(.5+(a-b)/(2*B*L),0.,1.)


def propose(D,T0,T1,L,B):
    # Floating directions select supporting half-spaces. Every recorded gap below is evaluated in Arb.
    w=unit(D);allw=[w]
    for _ in range(7):
        a,b=np.arccos(np.clip([w@T0,w@T1],-1.,1.))
        split=ideal_split(a,b,L,B);t0,t1=L*split,L*(1-split)
        grad=D.copy()
        for k,t,v in ((a,t0,T0),(b,t1,T1)):
            if np.sin(k)>1e-9:
                grad-=(np.cos(max(0.,k-B*t))-np.cos(k))/(B*np.sin(k))*v
        if np.linalg.norm(grad)<1e-10:break
        nxt=unit(grad)
        if np.linalg.norm(nxt-w)<1e-7:break
        w=nxt;allw.append(w)
    return allw


def loss(a,t,B):
    # a is a certified lower angular distance, t a lower duration and B an upper curvature.
    z=max(ar(0),(a-B*t).upper())
    return ((a-a.sin())-(z-z.sin()))/B


def upper_angle_dot(theta):
    return max(ar(-1),min(ar(1),theta.upper())).acos().lower()


def inspect(tilt,L,B,count):
    best={};minlt=L.lower();Bu=B.upper()
    def record(key,gap,j,w,split,aux):
        lo=gap.lower()
        if key not in best or lo>best[key][0]:
            best[key]=(lo,dict(start=j,arrival=(j+count)%len(tilt[0][0]),offset=count,
                support=[float(v) for v in w],split=float(split),lower=str(lo),upper=str(gap.upper()),**aux))
    for j,((p,F0),(q,F1)) in enumerate(zip(tilt[0][0],tilt[1][0],strict=True)):
        D=q-p;t0=F0[:,1];t1=F1[:,1]
        d=np.array([float(v.mid()) for v in D]);a0=np.array([float(v.mid()) for v in t0]);a1=np.array([float(v.mid()) for v in t1])
        for idx,w in enumerate(propose(d,a0,a1,float(L.mid()),float(B.mid()))):
            v=np.array(mer.hard.unit(mer.vector(w)),dtype=object);c0=upper_angle_dot(t0@v);c1=upper_angle_dot(t1@v)
            split=float(ideal_split(float(c0.mid()),float(c1.mid()),float(L.mid()),float(B.mid())))
            x=ar(F.from_float(split));val=v@D-L
            lg=loss(c0,x*minlt,Bu);rg=loss(c1,(1-x)*minlt,Bu)
            aux=dict(chord_direction=bool(idx==0),left_angle_lower=str(c0),right_angle_lower=str(c1),
                bare_projected_chord=str(val),left_turn_loss_lower=str(lg.lower()),right_turn_loss_lower=str(rg.lower()))
            record('both_ends',val+lg+rg,j,w,split,aux)
            record('left_alone',val+loss(c0,minlt,Bu),j,w,1.,aux)
            record('right_alone',val+loss(c1,minlt,Bu),j,w,0.,aux)
        ang=upper_angle_dot(t0@t1)
        record('two_tangents',ang-B*L,j,d,0.,dict(angle_lower=str(ang)))
    return {k:v[1] for k,v in best.items()}


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());out=o.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='enter',repeated_clairaut_roots=0,repeated_reference_integrals=0,old_LP=0,tests=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        ctx.prec=cfg['operator']['precision'];paths=[]
        for row in cfg['files']:
            f=o.parent/row.get('as_name',row['name'])
            with f.open('rb') as h:
                if f.stat().st_size!=row['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=row['sha256']:
                    raise ValueError('Wrong retained object '+row['name'])
            paths.append(f)
        with np.load(paths[0],allow_pickle=False) as f:
            u=f['material_u'].copy();left=mer.asarrays(f['full_shoulder_nine'])
        with np.load(paths[1],allow_pickle=False) as f:
            ref=json.loads(str(f['rational_radius_definition']));H=F.from_float(float(f['height']))
        with np.load(paths[2],allow_pickle=False) as f:
            right=mer.asarrays(f['nine'])
            if not np.array_equal(f['u'],u):raise ValueError('Different right material angles')
        saved=json.loads(paths[3].read_bytes())
        if (saved['status']!='tilted_rims_compared' or F(saved['pole_height'])!=H or
            saved['material_radius_sha256']!=hashlib.sha256(json.dumps(ref,sort_keys=True).encode()).hexdigest()):
            raise ValueError('Different stored geodesics')
        B=5/ar(H);pv=[(F(ref[k]),F(ref[v])) for k,v in [('p0','v0'),('p1','v1')]];ports=mer.prepare([left,right],u)
        for off in saved['stages'][-1]['offsets']:
            if not off.get('cases'):continue
            k=off['steps'];cl,ch=map(F,off['bracket']['positive_bracket']);c=ar(cl).union(ar(ch))
            G=ray.tilted_ports(ports,k,c if k>0 else -c,pv)
            L=arb(off['cases'][0]['clock']['L'])
            if not L>0:raise ValueError('Invalid stored tilted path length')
            read=inspect(G,L,B,k);win=arb(read['both_ends']['lower']).lower()
            doc['tests'].append(dict(offset=k,length=str(L),witnesses=read,
                both_ends_exclude=bool(win>0),position_half_allowance=str((win/4).lower()) if win>0 else None,
                tangent_angle_half_allowance=str((win/(2*L)).lower()) if win>0 else None));save()
        doc.update(status='tilted_tangent_budgets_checked',strict_exclusion=any(v['both_ends_exclude'] for v in doc['tests']),
            scope='Actual two saved position and normalized end-frame traces and the original certified arrival brackets. A failure applies for every choice of the positive-curvature signs and Spin lift. True hard-data transfer is conditional on the stated position and tangent allowances.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
