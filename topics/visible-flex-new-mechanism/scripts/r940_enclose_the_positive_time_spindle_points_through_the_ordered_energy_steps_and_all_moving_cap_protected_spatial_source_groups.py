"""Enclose the stage-18 ordered fields and the original 105 cap-protected groups."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from flint import ctx
import r940_enclose_the_actual_implicit_midpoint_and_guarded_spatial_flows_on_the_sixteen_traced_spindle_material_points as flow

pre,prior,ex=flow.pre,flow.prior,flow.ex
dot,add,sub,scale,vec=flow.dot,flow.add,flow.sub,flow.scale,flow.vec


def activation(t,a,b,c):
    l,m,r=ex(float(a)),ex(float(b)),ex(float(c))
    if t==m:return ex(1)
    if t<=l or t>=r:return ex(0)
    return prior.step(t,l,m) if t<m else 1-prior.step(t,m,r)


def locals_from(rec,co,n,op):
    result=[]
    for C,e,v,r in zip(*(rec[k] for k in ('centers','normals','tangents','radii')),strict=True):
        if co[n]!=0:result.append(('local',(vec(C),vec(e),vec(v),ex(r),co[n],1,2,op)))
        n+=1
    for C,e,r,m in zip(*(rec[k] for k in ('strain_center','strain_axis','strain_radius','strain_steps')),strict=True):
        if co[n]!=0:result.append(('local',(vec(C),vec(e),vec(e),ex(r),co[n],int(m),1,op)))
        n+=1
    if n!=len(co):raise ValueError('The whole ordered source coefficient list was not consumed')
    return result


def before_cover(stage,pose,t):
    out=[]
    for rec in stage.groups:
        op=json.loads(str(rec['op_json'].item()));a=prior.period_time(*op['time_activation'],t)
        if a==0:continue
        co=scale(a,vec(rec['coeff']));n=(len(op['knots'])-2)*(2*op['modes']+1);q=0
        it=int(rec['iteration']);theta=ex(float(rec['theta']))
        for k,(angle,tilt) in enumerate(((theta,ex((-1)**it*.32)),(pre.hull(theta+ex(1.27),ex(float(rec['theta'])+1.27)),ex((-1)**it*.77)))):
            newop=op if k==0 else dict(op,lower=op['second_lower'])
            if any(w!=0 for w in co[q:q+n]):
                out.append(('flow',flow.Midpoint(angle,tilt,pose,newop,co[q:q+n],int(rec['steps'][k]))))
            q+=n
        out.extend(locals_from(rec,co,q,op))
        z=a*ex(float(rec['area_correction']))
        if z!=0:out.append(('dilate',(ex(op['lower']),pose.ceiling(op),z)))
    for rec in stage.records:
        a=activation(t,rec['left'],rec['anchor'],rec['right'])
        if a==0:continue
        op=json.loads(str(rec['op_json'].item()))
        out.extend(locals_from(rec,scale(a,vec(rec['coeff'])),0,op))
    return out


def minimum_height(pose):
    # Intrinsic polar angle .732 contains the entire registered .723 disk.
    # For the untilted cap the vertical drop is bounded by S(1-cos(a))/h.
    # Tilting the polar normal adds at most the tangential projection of S*a.
    z=pose.beta[2]
    if not z>0 or z>1+ex(1.e-12):raise ArithmeticError('The pole is not an upper normal')
    a=ex(.732)
    horizontal=prior.norm(pose.beta[:2])
    return pose.pole[2]-pose.S*(1-a.cos())/pose.h-pose.S*a*horizontal


def stage_groups(stage,t,pose):
    pole=list(pose.pole)
    base_z=minimum_height(pose);table=[]
    for left,center,right,coeff,op,fields in stage.closed_records:
        a=activation(t,left,center,right)
        if a==0:continue
        rad=ex(op['S'])*ex(op['cut'])
        extent=pose.S*ex(.732)
        if ex(op['S'])!=pose.S or not ex(op['cut'])<=ex(.732):raise ArithmeticError('The hard-disk extent changed')
        roundoff=ex(1.e-13)
        cover=rad/(2*29)+ex(op['S'])*abs(ex(op['cut']).sin())*pre.hull(ex(np.pi),prior.arb.pi())/192
        pad=ex(op['pad']);old_pole=list(pole);batch=[]
        for f,v in zip(fields,coeff,strict=True):
            if v==0:continue
            C,e,w,r=vec(f.C),vec(f.e),vec(f.v),ex(f.r);mode=f.mode
            if mode<=2:
                # Distance to the entire true cap is bounded by both its height
                # separation and its intrinsic-radius ball around the pole.
                low=max(ex(0),(base_z-C[2]).lower(),(prior.norm(sub(old_pole,C))-extent).lower())
                high=prior.norm(sub(old_pole,C))
                if low>=r+cover+2*pad+roundoff:gate=ex(1)
                elif high<=r+cover+pad-roundoff:gate=ex(0)
                else:gate=pre.hull(ex(0),ex(1))
            else:
                lo,hi=map(ex,f.interval)
                if base_z>=hi+cover+2*pad+roundoff:gate=ex(1)
                elif old_pole[2]<=hi+cover+pad-roundoff:gate=ex(0)
                else:gate=pre.hull(ex(0),ex(1))
            if gate==0:continue
            strength=ex(v)*a*gate
            batch.append((mode,C,e,w,r,f.interval,strength,gate))
            # Every cap point is in the constant part when this translation
            # is active. It has zero vertical component exactly. Other modes
            # fix these cap points by the squared-distance guard or upper stop.
            if mode==3:
                if e[2]!=0:raise ArithmeticError('A nominal cap translation changed its height')
                pole=add(pole,scale(strength,e))
        table.extend(batch)
    return table


def after_cover(X,table,counters):
    for mode,C,e,w,r,bounds,a,gate in table:
        if mode<=2:
            d=sub(X,C);b=prior.pos(1-dot(d,d)/r**2)
            if b==0:continue
            s=dot(d,w);val=(r*r if mode==0 else (r*s if mode==1 else s*s/2))*b**5
        else:
            b=prior.step(X[2],*map(ex,bounds))
            val=b if mode==3 else 4*b*(1-b)*dot(X,w)
        if val==0:continue
        X=add(X,scale(a*val,e))
        counters['active_closed_source']+=1
        if gate!=1:counters['active_undecided_guard']+=1
    return X


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=176
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=pre.original.movie.Movie(pc,src);ans=[]
    rows=json.loads((src/'actual-spindle-point-boxes-after-implicit-midpoint-flows-and-guarded-middle-frame-fields.json').read_text())
    for group in rows:
        j=group['index'];t=M.ts[j];tt=ex(t);_,chain,_=pre.original.map_nodes(M,j)
        stage=chain[18];pose=flow.translated_pose(chain,t)
        if len(stage.groups)!=8 or len(stage.records)!=15 or len(stage.closed_records)!=105:
            raise ArithmeticError('The inherited three source lists changed')
        plans=before_cover(stage,pose,tt);closed=stage_groups(stage,tt,pose);outpts=[]
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:nom=z['level_18_X']
        count=dict(inactive_midpoint=0,genuine_midpoint_steps=0,directed_root_contractions=0,axis_operations=0,active_local_steps=0,
                   active_closed_source=0,active_undecided_guard=0)
        for item in group['points_by_original_material_seed']:
            i=item['id'];bb=item['boxes'][-1]
            X=[pre.hull(ex(float.fromhex(a)),ex(float.fromhex(b))) for a,b in zip(bb['lower'],bb['upper'],strict=True)]
            X=flow.move(X,plans,pose,count);X=after_cover(X,closed,count)
            rec=pre.record(X,nom[i]);rec['level']=18
            outpts.append(dict(id=i,boxes=[rec]))
        data=dict(index=j,time=t,levels=[18],counts=count,implicit_and_joined_operations=len(plans),
                  cap_protected_operations=len(closed),points_by_original_material_seed=outpts,
                  max_error=max(p['boxes'][0]['error_upper_display'] for p in outpts))
        ans.append(data)
        (out/'actual-directed-spindle-positions-after-all-source-collar-groups.json').write_text(json.dumps(ans,allow_nan=False))
        print('REGISTERED_DIRECTED_COMPLETE_COLLAR_GROUPS',json.dumps({k:v for k,v in data.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,
        results=[{k:v for k,v in d.items() if k!='points_by_original_material_seed'} for d in ans]),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
