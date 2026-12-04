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
    C=parent.whole.unique_rims(J,phi,False);sel=[]
    for i,b in ((0,0),(1,0),(0,1)):
        fields=[]
        for d in range(3):
            v=[]
            for k,z in enumerate(C[i][:,d]):
                v.append(acb(float(z.real),float(z.imag))*acb(0,k)**b if b else acb(float(z.real),float(z.imag)))
            fields.append(acb_poly(v))
        sel.append(fields)
    P=[]
    for j in range(n):
        e=acb(0,2*arb.pi()*j/n).exp()
        X,T,V=[[p(e).real for p in fields] for fields in sel]
        N=cross(V,T);h=sum(y**2 for y in N).sqrt()
        if not h>0:raise ArithmeticError('A hard finite rim lost its normal')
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
        definite=[('lower and upper fixed finite shoulder rims',exact_rim(uu,left,opt['rim_angles'])),
                  ('lower and upper fixed finite rotated disk rims',exact_rim(uu,right,opt['rim_angles']))]
        # The poles and the opposite mirror also directly witness the diameter for these hypotheses.
        H=Q.from_float(float(cfg['model']['height']))+Q.from_float(cert['height_shift'])
        pole=([Q(0),Q(0),H],[Q(0),Q(0),Q(1)],[Q(0)]*3,[Q(0)]*3)
        definite.append(('two fixed poles',[pole,*reflect([pole])]))
        groups=[('frozen mirror integrals',[v for a in curves for v in a]),*definite]
        dl={k:2*max(gate.lower_norm(v[0],v[2]) for v in c) for k,c in groups}
        # The upper and lower truly specified mirror curves have opposite positions by
        # horizontal half-turn and z-reflection. Each finite rim has the same statement
        # up to its numerical Fourier parity; certify the actual far pair in the rim itself.
        for k,rows in definite[:2]:
            m=len(rows)//2
            actual=[]
            for j,a in enumerate(rows[:m]):
                b=rows[m+(j+m//2)%m]
                actual.append(gate.lower_norm([v-u for u,v in zip(a[0],b[0],strict=True)],
                                       [u+v for u,v in zip(a[2],b[2],strict=True)]))
            dl[k]=max(actual)
        scale=10**8
        trunc=lambda q:Q(q.numerator*scale//q.denominator,scale)
        invariant=trunc(max(2*H,dl['frozen mirror integrals']))/10
        finite=trunc(max(dl.values()))/10
        working=Q('0.30505');radii=list(dict.fromkeys([invariant,finite,working]))
        d.update(physical_length=cert['exact_length'],reference=cfg['hard']['field'],diameter_lower={k:str(v) for k,v in dl.items()},
            actual_radius_from_frozen_mirror_and_poles=str(invariant),actual_radius_including_finite_registered_rims=str(finite),
            requested_stronger_radius=str(working),fixed_arc_intervals=1<<opt['level'])
        save()
        def archive_rows(name,rows):
            import hashlib
            path=out/name;path.write_text(json.dumps(rows,allow_nan=False)+'\n')
            return dict(name=name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        fixed=gate.balls(curves,definite,radii)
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
