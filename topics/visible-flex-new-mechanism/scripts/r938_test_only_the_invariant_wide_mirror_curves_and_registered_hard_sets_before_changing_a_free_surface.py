"""Read the immutable curve and disk/shoulder subsets independently of a free-bridge trial."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import time
import traceback
import numpy as np
from flint import acb,acb_poly,arb,ctx
import r938_fit_independent_mirror_meridians_and_evaluate_a_complete_quarter_turned_wide_sphere as parent
import r938_enclose_free_latitude_turn_losses_and_signed_normal_ball_witnesses_on_the_fixed_wide_mirror_arcs as gate


def arb_box(x):
    center=Q.from_float(float(x.mid()));a=arb(center.numerator)/center.denominator
    radius=abs(x-a);scale=1<<48;n=int(float(radius.upper())*scale)+2
    if not radius<arb(n)/scale:raise ArithmeticError('Physical point rounding failed')
    return center,Q(n,scale)


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def reflect(P):
    sign=[1,1,-1]
    return [([a*s for a,s in zip(X,sign,strict=True)],[a*s for a,s in zip(N,sign,strict=True)],e,d) for X,N,e,d in P]


def exact_rim(phi,J,n):
    # This is the same single finite Fourier representation of X and X_s as the hard primary.
    # X_u follows by exact multiplication by ik for every angular coefficient.
    C=parent.whole.unique_rims(J,phi,False)
    roots=[acb(0,2*arb.pi()*i/n).exp() for i in range(n)]
    fields=[]
    for i,b in ((0,0),(1,0),(0,1)):
        row=[]
        for d in range(3):
            c=[]
            for k,z in enumerate(C[i][:,d]):
                real=arb(float(z.real));imag=arb(float(z.imag))
                c.append((-k*imag,k*real) if b else (real,imag))
            row.append(c)
        fields.append(row)
    P=[]
    for j in range(n):
        def value(c):
            return sum((a*roots[(j*k)%n].real-b*roots[(j*k)%n].imag
                        for k,(a,b) in enumerate(c)),arb(0))
        X,T,V=[[value(c) for c in row] for row in fields]
        N=cross(V,T)
        lo=sum(max(arb(0),abs(t).lower())**2 for t in N).sqrt().lower()
        hi=sum(abs(t).upper()**2 for t in N).sqrt().upper()
        h=lo.union(hi)
        if not lo>0:raise ArithmeticError('Unresolved hard-rim normal at angle index '+str(j))
        aa=[arb_box(z) for z in X];bb=[arb_box(z/h) for z in N]
        P.append(([a[0] for a in aa],[b[0] for b in bb],[a[1] for a in aa],[b[1] for b in bb]))
    return P+reflect(P)


def conditional_cloud(J,pe,ne):
    P=[]
    X,T,U=J[:3];n=np.cross(U,T);n/=np.linalg.norm(n,axis=-1)[...,None]
    if not np.all(np.isfinite(n)):raise ArithmeticError('Invalid supplied sample')
    for x,y in zip(X.reshape(-1,3),n.reshape(-1,3),strict=True):
        P.append((list(map(gate.h.dyadic,x)),list(map(gate.h.dyadic,y)),[pe]*3,[ne]*3))
    return P+reflect(P)


def main():
    pa=argparse.ArgumentParser()
    for n in ('config','input','out'):pa.add_argument('--'+n,type=Path,required=True)
    args=pa.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    clk=time.perf_counter_ns();d=dict(status='entered',new_free_maps=0,old_optimizations_repeated=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-clk
        tmp=out/'writing.tmp';tmp.write_text(json.dumps(d,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def file(k,n):return parent.old.checked(args.input/k,cfg[k][n])
    save()
    try:
        ctx.prec=115
        failed=json.loads(file('failed','summary').read_bytes())
        if failed['status']!='partial' or failed['exception']!="ArithmeticError('A hard finite rim lost its normal')" or failed.get('signed_fixed_balls'):
            raise ValueError('Different partial hard-rim entry')
        d['restored_run']=cfg['failed']['run']
        old=json.loads(file('winner','summary').read_bytes());hard=json.loads(file('hard','summary').read_bytes())
        if hard['new_reference']!=cfg['hard']['field'] or hard['parent']!=old['field']:
            raise ValueError('The fixed hard radius and paid mirror pair do not agree')
        with np.load(file('hard','field'),allow_pickle=False) as z:
            cert=json.loads(str(z['certificate']));left=z['hard_left'].copy();right=z['hard_right_rotated'].copy()
        with np.load(file('winner','field'),allow_pickle=False) as z:
            uu=z['starting_native_u'].copy();oc=json.loads(str(z['certificate']))
        if not cert['passed'] or cert['original_f']!=oc['rational_f'] or cert['exact_length']!=oc['exact_length']:
            raise ValueError('Changed fixed meridians or unscreened shared radius')
        opt=cfg['invariant_gate']
        curves,pairs=gate.fixed_arcs(dict(left=old['physical_left']),cert,opt['level'])
        def archive_rows(name,rows):
            import hashlib
            path=out/name
            path.write_text(json.dumps(rows,allow_nan=False,default=str)+'\n')
            return dict(name=name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        d['mirror_and_metric_checkpoint']=archive_rows('directed-fixed-mirror-and-radius-boxes.json',
                                                       dict(curves=curves,radius_position_slope_acceleration=pairs))
        H=Q.from_float(float(cfg['model']['height']))+Q.from_float(cert['height_shift'])
        pole=([Q(0),Q(0),H],[Q(0),Q(0),Q(1)],[Q(0)]*3,[Q(0)]*3)
        poles=('two fixed poles',[pole,*reflect([pole])])
        dl={'two fixed poles':2*H,'frozen mirror integrals':2*max(gate.lower_norm(v[0],v[2]) for a in curves for v in a)}
        scale=10**8
        trunc=lambda q:Q(q.numerator*scale//q.denominator,scale)
        invariant=trunc(max(dl.values()))/10
        working=Q('0.30505');early=list(dict.fromkeys((invariant,working)))
        d.update(physical_length=cert['exact_length'],reference=cfg['hard']['field'],
                 actual_radius_from_frozen_mirror_and_poles=str(invariant),requested_stronger_radius=str(working),
                 fixed_arc_intervals=1<<opt['level'])
        save()
        fixed=gate.balls(curves,[poles],early)
        d['early_mirror_and_pole_balls']=archive_rows('early-mirror-and-pole-balls.json',fixed)
        d['early_strongest']=[max((v for v in fixed if v['r']==str(r)),key=lambda a:a['lower_float']) for r in early]
        save()
        hard_rims=[]
        for name,field in [('fixed finite shoulder rims',left),('fixed finite rotated disk rims',right)]:
            label='lower and upper '+name;rows=exact_rim(uu,field,opt['rim_angles']);m=len(rows)//2
            actual=[]
            for j,v in enumerate(rows[:m]):
                w=rows[m+(j+m//2)%m]
                actual.append(gate.lower_norm([b-a for a,b in zip(v[0],w[0],strict=True)],
                                              [a+b for a,b in zip(v[2],w[2],strict=True)]))
            dl[label]=max(actual);hard_rims.append((label,rows))
            d.setdefault('hard_rim_box_checkpoints',[]).append(archive_rows('rim-normal-boxes-'+str(len(hard_rims))+'.json',rows))
            save()
        finite=trunc(max(dl.values()))/10
        radii=list(dict.fromkeys((invariant,finite,working)))
        if finite not in early:fixed.extend(gate.balls(curves,[poles],[finite]))
        fixed.extend(gate.balls(curves,hard_rims,radii,include_mirrors=False))
        d.update(diameter_lower={k:str(v) for k,v in dl.items()},actual_radius_including_finite_registered_rims=str(finite))
        d['signed_fixed_balls']=archive_rows('fixed-both-sided-ball-witnesses.json',fixed)
        d['strongest_fixed']=[max((v for v in fixed if v['r']==str(r) and pred(v['kind'])),key=lambda v:v['lower_float'])
            for r in radii for pred in (lambda k:' to axis ' in k and k.startswith('axis'),lambda k:('rim' in k or 'poles' in k))]
        save()
        d['turn_losses']=[]
        for r in radii:
            z=gate.support_probes(curves,pairs,1/r,opt['turn_stride'])
            rows=z.pop('rows',[])
            name='fixed-latitude-turn-witnesses-'+str(len(d['turn_losses']))+'.json'
            path=out/name;path.write_text(json.dumps(rows,allow_nan=False)+'\n')
            import hashlib
            z['witness_file']=dict(name=name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            z['radius']=str(r);z['integrated_transverse_shape']=gate.transverse_frame(curves,pairs,1/r)
            d['turn_losses'].append(z);save()
        with np.load(file('prefix','field'),allow_pickle=False) as z:
            J=z['jets'][:69:opt['prefix_station_stride'],:,: :opt['prefix_angle_stride']].transpose(1,0,2,3)
        with np.load(file('disk','field'),allow_pickle=False) as z:
            zm={k:z[k].copy() for k in ('arc','coefficients','rim','ext_linear','clip_start','series','c','P','W')}
        angles=np.arange(opt['disk_angles'])*2*np.pi/opt['disk_angles'];op=cfg['model']
        disk=np.stack([parent.axes.reoriented(parent.parent.original_disk(zm,t,angles,op['T']),True,cert['height_shift'])
                       for t in np.linspace(op['B'],op['T']-.005,opt['disk_radii'])],axis=1)
        pe=Q(opt['conditional_position_box']);ne=Q(opt['conditional_normal_box'])
        cloud=[('conditional original prefix points',conditional_cloud(J,pe,ne)),
               ('conditional complete positive disk samples',conditional_cloud(disk,pe,ne))]
        conditional=[]
        for i in range(2):
            for name,Y in cloud:
                for label,X,W in [('outgoing',curves[i],Y),('incoming',Y,curves[i])]:
                    for r in radii:
                        seeds=gate.candidates(X,W,r)
                        m,j,k= max((gate.upper_margin(X[j],W[k],r),j,k) for _,j,k in seeds)
                        conditional.append(dict(axis=i,direction=label,donor=name,radius=str(r),source_index=j,target_index=k,
                            conditional_penetration_lower=str(m),lower_float=float(m),positive=bool(m>0)))
        d.update(status='complete',conditional_sample_comparisons=archive_rows('conditional-donor-witnesses.json',conditional),
            strongest_conditional=[max((v for v in conditional if v['radius']==str(r)),key=lambda v:v['lower_float']) for r in radii],
            conditional_box_bounds=[str(pe),str(ne)],
            scope='The necessary evaluations concern frozen unit-speed mathematical mirror integrals and fixed polar positions. The finite Fourier rims give separate hard-donor hypotheses. The remaining old stored grids enter only through the explicit position and normal box hypotheses. A positive rational penetration or a positive rigorous loss rules out the stated combination of fixed data and radius. An unresolved or negative witness on this finite selection makes no global passing claim. No free-position trials have been repeated.')
        save()
    except Exception as exc:
        d.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
