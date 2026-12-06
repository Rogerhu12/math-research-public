"""Sharpen every unresolved spatial gate using the actual hard spherical disk on a directed material net."""
from fractions import Fraction
from pathlib import Path
import json
import math
import sys
import time
import numpy as np
from flint import ctx
import r940_enclose_the_positive_time_spindle_points_through_the_ordered_energy_steps_and_all_moving_cap_protected_spatial_source_groups as old

ex=old.ex
scale=1<<25


def ibox(v):
    lo,hi=old.pre.output_box(v)
    a=[math.floor(Fraction(x)*scale) for x in lo];b=[math.ceil(Fraction(x)*scale) for x in hi]
    if max(map(abs,a+b))>8*scale:raise ArithmeticError('Integer square safety range')
    return np.asarray(a,np.int64),np.asarray(b,np.int64)


def cap_coordinates(pose,alpha,nr,na):
    # Centered at the instantaneous upper pole. The positive intrinsic orthogonal directions
    # (eta,psi) have a spherical disk of radius alpha independent of its world yaw.
    cross=[pose.beta[(j+1)%3]*pose.axis[(j+2)%3]-pose.beta[(j+2)%3]*pose.axis[(j+1)%3] for j in range(3)]
    pi=old.prior.arb.pi();u=[(2*pi*i/na).cos() for i in range(na)]
    v=[(2*pi*i/na).sin() for i in range(na)]
    lower=[];upper=[];inner=[];cache={}
    for i in range(nr+1):
        r=alpha*i/nr;ca,sa=r.cos(),r.sin()
        for k in (range(1) if i==0 else range(na)):
            key=(i,min(k% (na//2),(-k)%(na//2)))
            eta=(sa*u[k]).asin()
            if key not in cache:
                # Use an absolute argument at the exact symmetric quadrant representative.
                z=(sa*(2*pi*key[1]/na).cos()).asin()
                cache[key]=old.pre.elliptic(z,pose.h,n=80)
            a=cache[key]
            if k>na//4 and k<3*na//4:a=-a
            ph=(sa*v[k]/ca).atan()/pose.h;ce=eta.cos();ss=pose.S*pose.h
            q=[pose.S*a*pose.axis[l]+ss*ce*ph.sin()*cross[l]+ss*(ce*ph.cos()-1)*pose.beta[l] for l in range(3)]
            l,h=ibox(q);lower.append(l);upper.append(h);inner.append(bool(r<=ex(.722)))
    cover=pose.S*alpha/(2*nr)+pose.S*alpha.sin()*pi/na
    fill=math.ceil(Fraction(old.pre.output_box([cover])[1][0])*scale)+2
    return np.array(lower),np.array(upper),np.array(inner),fill


def ceiling_int(x):
    return math.ceil(Fraction(old.pre.output_box([x])[1][0])*scale)


def floor_int(x):
    return math.floor(Fraction(old.pre.output_box([x])[0][0])*scale)


def gates(stage,t,pose,stats):
    lo,hi,inside,gcover=cap_coordinates(pose,ex(.732),80,256)
    if not .722<float(stage.support.p.raw.right.alpha)<=.732:raise ArithmeticError('Physical disk radius changed')
    pole=list(pose.pole);result=[]
    for left,center,right,coeff,op,fields in stage.closed_records:
        a=old.activation(t,left,center,right)
        if a==0:continue
        cv=ex(op['S'])*ex(op['cut'])/(2*29)+ex(op['S'])*abs(ex(op['cut']).sin())*old.pre.hull(ex(np.pi),old.prior.arb.pi())/192
        pad=ex(op['pad']);slop=ex(1.e-12);begin=list(pole)
        P0,P1=ibox(begin);absolute0=lo+P0;absolute1=hi+P1
        for f,value in zip(fields,coeff,strict=True):
            if value==0:continue
            mode=f.mode;C,e,v,r=old.vec(f.C),old.vec(f.e),old.vec(f.v),ex(f.r)
            if mode<=2:
                l,h=ibox(C)
                below=np.maximum(0,np.maximum(absolute0-h,l-absolute1));lb=(below*below).sum(axis=1).min()
                far=np.maximum(np.abs(absolute0-h),np.abs(absolute1-l))
                ub=(far[inside]**2).sum(axis=1).min()
                big=ceiling_int(r+cv+2*pad+slop)+gcover;small=floor_int(r+pad-slop)
                if int(lb)>big*big:gate=ex(1)
                elif small>0 and int(ub)<small*small:gate=ex(0)
                else:gate=old.pre.hull(ex(0),ex(1))
            else:
                z=ex(f.interval[1])
                if np.min(absolute0[:,2])-gcover>ceiling_int(z+cv+2*pad+slop):gate=ex(1)
                elif np.min(absolute1[inside,2])<floor_int(z+pad-slop):gate=ex(0)
                else:gate=old.pre.hull(ex(0),ex(1))
            key='on' if gate==1 else 'off' if gate==0 else 'undecided';stats['gates'][key]+=1
            if gate==0:continue
            strength=ex(value)*a*gate
            result.append((mode,C,e,v,r,f.interval,strength,gate))
            if mode==3:
                if e[2]!=0:raise ArithmeticError('A cap translation is not horizontal')
                pole=old.add(pole,old.scale(strength,e))
    return result


def move(X,fields,stats):
    for row in fields:
        k=stats['active_closed_source'];X=old.after_cover(X,[row],stats)
        if stats['active_closed_source']>k and not row[-1]==1:stats['genuine_possible_fractional_gates']+=1
    return X


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=176
    params=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=old.pre.original.movie.Movie(params,src)
    rows=json.loads((src/'actual-spindle-point-boxes-after-implicit-midpoint-flows-and-guarded-middle-frame-fields.json').read_text())
    outdata=[]
    for rec in rows:
        j=rec['index'];t=M.ts[j];_,chain,_=old.pre.original.map_nodes(M,j);stage=chain[18];pose=old.flow.translated_pose(chain,t)
        stats=dict(gates=dict(on=0,off=0,undecided=0),inactive_midpoint=0,genuine_midpoint_steps=0,directed_root_contractions=0,
            axis_operations=0,active_local_steps=0,active_closed_source=0,active_undecided_guard=0,genuine_possible_fractional_gates=0)
        plan=old.before_cover(stage,pose,ex(t));f=gates(stage,ex(t),pose,stats)
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:nom=z['level_18_X']
        pts=[]
        for row in rec['points_by_original_material_seed']:
            q=row['boxes'][-1];X=[old.pre.hull(ex(float.fromhex(l)),ex(float.fromhex(h))) for l,h in zip(q['lower'],q['upper'],strict=True)]
            X=old.flow.move(X,plan,pose,stats);X=move(X,f,stats)
            b=old.pre.record(X,nom[row['id']]);b['level']=18;pts.append(dict(id=row['id'],boxes=[b]))
        result=dict(index=j,time=t,levels=[18],counts=stats,points_by_original_material_seed=pts,max_error=max(p['boxes'][0]['error_upper_display'] for p in pts))
        outdata.append(result)
        (out/'actual-directed-spindle-positions-after-all-source-collar-groups-with-the-complete-cap-net.json').write_text(json.dumps(outdata))
        print('REGISTERED_CAP_NET_STAGE_EIGHTEEN',json.dumps({k:v for k,v in result.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,groups=[{k:v for k,v in r.items() if k!='points_by_original_material_seed'} for r in outdata])))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
