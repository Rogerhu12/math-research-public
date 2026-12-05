"""Certify the new complete cap receiver and read three genuine joined sphere families on the material and physical grids."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_measure_two_positive_control_net_families_on_both_grafts_and_the_entire_moving_polar_openings_after_imposing_global_initial_size as audit
from r939_join_the_true_wide_waist_to_a_closed_positive_horizontal_axis_receiver_without_extending_the_material_disk_across_an_unneeded_low_latitude import Rounded
from r939_close_the_true_polar_material_disk_just_beyond_its_registered_latitude_by_a_positive_meridian_radius_and_recover_the_complete_horizontal_sections import Receiver

op=audit.op
finite=audit.finite

def certificate():
    ctx.prec=100
    S=arb(11)/10;v=arb(836)/1000;b=arb(32)/100;d=arb(45)/10000;e=arb(22)/1000
    def get(h):
        s=h*v.sin();c=(1-s*s).sqrt();a=S*h*v.cos();A=(h*v.cos())**2
        R=S*c/A.sqrt();D1=S*(h*h-1)/A**arb('1.5');D2=-3*S*(h*h-1)*c/A**arb('2.5')
        maxR=R+abs(D1)*d+abs(D2)*d*d/2
        low=a-b*c-(maxR-b)*d
        dx=(maxR-b)*d*c/s+a*e/(1-e*e).sqrt()
        return low,dx,c,s,a
    bounds=[]
    for i in range(512):
        h=arb(69)/100+(arb(31)/100)*(arb(i)+arb('0.5','0.5'))/512
        n,dx,c,s,a=get(h)
        if not (n>0 and S*h*v.cos()>b and c>d+e):raise ArithmeticError('Uniform positive closure condition did not separate')
        bounds.append([float(n.lower()),float(dx.upper())])
    h=arb(69)/100;H=arb(139)/100;B=S*h
    n,dx,c,s,a=get(h)
    xmax=S*(v-h*h*(v/4-(2*v).sin()/8))
    # Bound every added center using monotonicity of its meridian radius and its radial coordinate.
    xmaxcenter=xmax-b*s+dx;zmaxcenter=H-B+a-b*c
    radius=(xmaxcenter**2+zmaxcenter**2).sqrt()+b
    # Over original |latitude|<=v the squared upper bound is convex in latitude squared.
    ux=S-b*h*v.sin()/v
    qz=B*(1-v.cos())/v**2-b*h*h/(1+c)
    original=max((H-b).upper(),((ux*v)**2+(H-b-qz*v*v)**2).sqrt().upper())+b
    weak=(B*B-(arb(82)/100-H+B)**2).sqrt()
    full=max(radius.upper(),original.upper())
    if not (full<arb(15)/10 and weak<arb(74)/100 and xmaxcenter+b<arb(108)/100):
        raise ArithmeticError(f'Initial true receiver dimensions failed: {full}, {weak}, {xmaxcenter+b}')
    # Original, unaltered cap material |v|<=q includes all angular phases. Both gauges are identities there.
    q=arb(83)/100
    cap=max(H.upper(),((S*q)**2+(H-B*(1-q.cos()))**2).sqrt().upper())
    capy=B*(q/h).sin()
    return dict(time_cells=512,minimum_excess_closing_mass=min(x[0] for x in bounds),
        max_extra_center_axial_travel=max(x[1] for x in bounds),initial_total_radius_upper=float(full.upper()),
        initial_receiver_maximum_abs_x=float((xmaxcenter+b).upper()),initial_halfwidth_above_z_point82=float(weak.upper()),
        initial_original_material_radius=float(cap),initial_original_material_halfwidth=float(capy.upper()),
        all_meridian_and_circle_radii_lower=.32)

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    arg=p.parse_args();cfg=json.loads(arg.config.read_bytes());q=cfg['rounded_receiver'];arg.out.mkdir(exist_ok=True)
    tick=time.perf_counter_ns();doc=dict(status='begin',candidates=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-tick;(arg.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**arr):
        path=arg.out/name;np.savez_compressed(path,**arr);bb=path.read_bytes()
        return dict(name=name,bytes=len(bb),sha256=hashlib.sha256(bb).hexdigest())
    def read(slot,key):return op.prior.before.read(arg.input/slot,cfg[slot][key])
    try:
        doc.update(certificate=certificate(),status='new receiver certified');write()
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        old1=read('physical_return','controls');old2=read('finite_return','controls');L=finite.Labels()
        for i,settings in enumerate(q['variants']):
            D=dict(parameters=settings,world=[],material=[],held=[]);doc['candidates'].append(D);initial={}
            for j,t in enumerate(q['times']):
                ww,lab,_=F.field(t);body=ww.body;w=audit.weights(t)
                opt=dict(q,lower_collar=settings['shoulder_depth'],upper_collar=settings['cap_depth'])
                S=Rounded(body,opt,t,settings);S.o['upper_collar']=S.right_width
                ix,arr=audit.inspect(S,n,q['world_radial'],q['world_angle'],.389)
                ix.update(file=save(f'rounded-family-world-{i}-{j}.npz',**arr),positive_closing_amplitude=S.receiver.extra)
                D['world'].append(ix);write()
                if t in q['mat_times']:
                    frame=dict(time=t,layouts=[])
                    for v,(nx,nu,offset) in enumerate(((39,53,.0),(51,65,.317))):
                        xx=np.unique(np.r_[0.,(np.arange(nx)+.47)/nx,1.,.0005,.0031,.013,.96,.981,.996,.9996])
                        x,u=np.meshgrid(xx,2*np.pi*(np.arange(nu)+offset)/nu,indexing='ij')
                        W,ch=finite.actual(S,lab,[w@a for a in old1['labels']],[w@a for a in old2['labels']],L,x,u)
                        G=op.prior.base.earlier.gram(W);A=op.prior.area(W,x)
                        if t==0.:initial[v]=(G,A)
                        Q=op.prior.base.earlier.relative(initial[v][0],W)
                        uu=u[0];ell=body.L;conv=np.array([1.,ell,1.,ell*ell,ell,1.])[:,None,None]
                        la=F.wide.raw(np.full(len(uu),F.wide.ta),uu+body.beta)
                        rb=body.cap.upper(np.full(len(uu),ell),uu,ell)
                        frame['layouts'].append(dict(relative=Q,area_ratio=A/initial[v][1],chart=ch,
                            hard=[np.max(abs(W[:,k]-V*conv),axis=(1,2)).tolist() for k,V in ((0,la),(-1,rb))],
                            file=save(f'rounded-family-mat-{i}-{j}-{v}.npz',W=W,G=G,x=x,u=u)))
                    D['material'].append(frame);write()
                if t in q['held_times']:
                    y,ar=audit.inspect(S,n,q['world_radial']+15,q['world_angle']+17,.643)
                    y['file']=save(f'rounded-family-held-{i}-{j}.npz',**ar);D['held'].append(y);write()
            D['status']='complete';write()
        doc.update(status='complete',scope='The fixed material disk and its new complete revolved receiver have a continuous-time radius bound. The sampled free collars, diameter, both ball directions, and full material metrics refer to these actual new glued bodies.');write()
    except BaseException as exc:doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()
