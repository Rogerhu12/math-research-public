"""Continue the measured 2733 sphere in its affine Cartesian controls with a frozen material angle."""
import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
import time
import traceback

import numpy as np

import r938_separate_the_finite_metric_phase_and_covariant_curvature_cones_on_the_returned_sphere as cones
import r938_separate_ordered_physical_normal_balls_on_both_reflected_halves_of_an_affine_sphere as balls

parent=cones.parent
paid,old,cart=parent.paid,parent.old,parent.cart


def grade(v,pair,eps,m):
    k=max(1.,m.radius*v['k'][0],pair['physical_pairs_above_floor'][0])
    a=math.log(k);b=math.log1p(v['phase'][0]);c=2*math.atanh(min(.99999999,eps))
    return max(a,b,c)+.18*(a+b+c),k


def full_common(groups,fields,clock,c,times,speeds):
    err=[0.,None]
    for j,(g,J) in enumerate(zip(groups,fields,strict=True)):
        q=clock.jet(c,g.t,g.th)
        V=np.stack((J[1]-J[2]*(q[1]/q[2])[...,None],J[2]/q[2][...,None]),axis=-1)
        ids=np.searchsorted(times,g.t)
        if not np.array_equal(times[ids],g.t):raise ValueError('Incomplete full common metric table')
        V=V/speeds[ids,None,None,:]
        ev=np.linalg.eigvalsh(np.swapaxes(V,-1,-2)@V)-1
        i,u,k=np.unravel_index(np.argmax(abs(ev)),ev.shape)
        if abs(ev[i,u,k])>err[0]:
            err=[float(abs(ev[i,u,k])),[j,float(g.t[i]),float(g.th[i,u]),int(k),float(ev[i,u,k])]]
    return err


def factor(t,station,dh,m):
    roots=np.r_[m.a,station,m.b]
    coef=np.vstack((np.zeros(2),dh,np.zeros(2)))
    j=np.clip(np.searchsorted(roots,t,side='right')-1,0,len(roots)-2)
    x=np.clip((t-roots[j])/(roots[j+1]-roots[j]),0.,1.)
    s=x**3*(10+x*(-15+6*x))
    return 1+(1-s[:,None])*coef[j]+s[:,None]*coef[j+1]


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());design=cfg['design'];op=cfg['finite']
    out=o.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',old_solves=0,old_LPs=0,old_line_searches=0,stages=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;temp=out/'summary.part'
        temp.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    def rec(name,**data):return old.record(out/(name+'.npz'),**data)
    save()
    try:
        groups,disk=paid.direct.previous(cfg['previous'],o.input,doc)
        m=paid.net.ControlNet(design);gates=parent.spatial.Collar(m,design)
        clock=parent.ac.AngularClock(m,design['angle_degree'],design['angle_cells'])
        nf=o.input/'bounded';bp=cfg['bounded']
        with np.load(paid.digest(nf,bp['state']),allow_pickle=False) as z:
            if z['left']!=m.a or z['right']!=m.b or not np.array_equal(z['radial_knots'],m.knots):
                raise ValueError('Bounded basis changed')
            donor=paid.core.Donor(m,z['controls'].copy())
        pin=cfg['joint_parent'];f=o.input/'joint_parent'
        doc0=json.loads(paid.digest(f,pin['summary']).read_bytes())
        if doc0['status']!='complete' or doc0['state']!=pin['state'] or doc0['final']['files']!=pin['maps'] or doc0['final']['clocks']!=pin['clocks']:
            raise ValueError('The measured physical sphere has changed')
        if [s['selected_fraction'] for s in doc0['coupled']]!=[.18,.065,.18]:
            raise ValueError('Different three measured spatial updates')
        with np.load(paid.digest(f,pin['state']),allow_pickle=False) as z:
            y=z['absolute_spatial'].copy();mu=z['collar_coefficients'].copy();c=z['material_clock'].copy()
            if not np.array_equal(z['radial_knots'],m.knots) or z['clock_degree']!=clock.degree or z['clock_cells']!=clock.cells or z['collar_angular_degree']!=gates.degree:
                raise ValueError('Different angular or radial basis')
            if not all(np.array_equal(z[side+'_widths'],w) for side,w in zip(('left','right'),gates.widths,strict=True)):
                raise ValueError('Different physical end windows')
        if not clock.certificate(c)['positive'] or not gates.admissible(mu):raise ValueError('Invalid inherited physical coordinates')
        with np.load(paid.digest(f,pin['clocks']),allow_pickle=False) as z:table=z['rows'].copy()
        times=table[:,0];speeds=np.sqrt(table[:,1:3]);factors=[]
        if np.any(np.diff(times)<=0) or np.min(speeds)<=0:raise ValueError('Irregular parent metric table')
        disks=[gates.parents(g,disk,design['pole_time']) for g in groups]
        v,fields=parent.physical(clock,c,gates,donor,y,mu,groups,disks,disk,cfg)
        layouts,jets,_=parent.ac.registered_maps(clock,c,groups,fields);errors=[]
        for h,g,J in zip(pin['maps'],layouts,jets,strict=True):
            with np.load(paid.digest(f,h),allow_pickle=False) as z:
                if not np.array_equal(g.t,z['t']) or not np.array_equal(g.th,z['material_theta']):raise ValueError('Changed material labels')
                errors.append([float(abs(j-z[k]).max()) for j,k in zip(J,cart.FIELDS,strict=True)])
        del jets,layouts
        if np.max(errors)>5e-8 or any(abs(v[k][0]-doc0['final'][k][0])>3e-8 for k in ('k','common','phase','flow','D_sample_lower')):
            raise ValueError('Independent layouts fail to recover the accepted state')
        doc.update(parent_state=pin['state'],five_layout_errors=errors,old_metrics=v,whole_D_bound=doc0['whole_D_bound'],
            material_clock=clock.certificate(c),cartesian_certificate=donor.certificate(y));save()
        free_fixed,tags=balls.fixed_points(groups,fields,m,disk,{**design,**op})
        for it,stage in enumerate(op['target_stages']):
            raw,t,u,st,rows=parent.joint.core_rows(groups,fields,disks,gates,m,donor,y,mu,design,v)
            order=np.array([t[np.flatnonzero(st==i)[0]] for i in range(st.max()+1)])
            if np.any(np.diff(order)<=0):raise ValueError('Physical stations not sorted')
            pp=balls.Pairs(raw,t,u,free_fixed,tags,m.radius,op)
            eps=full_common(groups,fields,clock,c,times,speeds);v0={**v,'common':eps}
            model=cones.Model(raw,t,u,st,rows,clock,c,y,v0,op,stage,dict(zip(times,speeds,strict=True)),pp)
            _,origin_pairs=pp.separate(raw,min(m.radius,1/model.K))
            score,budget=grade(v,origin_pairs,eps[0],m)
            row=dict(index=it,prior=v,frozen_common=eps,initial_ordinal_pairs=origin_pairs,old_merit=score,
                     old_thickness_budget=budget,targets=stage,exchanges=[],trials=[])
            doc['stages'].append(row);save();directions=[]
            def checkpoint(x,info):
                item=dict(info)
                if x is not None:
                    item['direction']=rec(f'finite-cone-direction-{it}-{len(row["exchanges"])}',
                        absolute_spatial=y,centered_spatial_step=x[:model.n],actual_cartesian_step=donor.increment(x[:model.n]),
                        station_t=order,relative_profile_step=x[model.n:].reshape(-1,2),clock=c,collars=mu)
                    directions.append((len(row['exchanges']),x.copy()))
                row['exchanges'].append(item);save()
            model.solve(checkpoint)
            best=None
            for ex,x in directions:
                dy=donor.increment(x[:model.n]);dh=x[model.n:].reshape(-1,2)
                for frac in op['fractions']:
                    yy,proj=donor.project(y+frac*dy);delta=yy-y
                    absolute_a=delta[donor.nb:].reshape(donor.shape)
                    xx=np.r_[delta[:donor.nb]+m.join_controls(absolute_a[...,None]*donor.C),delta[donor.nb:],frac*x[model.n:]]
                    trial=dict(exchange=ex,fraction=frac,projected_spatial_controls=proj,
                        max_absolute_projection=float(abs(delta-frac*dy).max()));row['trials'].append(trial);save()
                    try:
                        ww,ff=parent.physical(clock,c,gates,donor,yy,mu,groups,disks,disk,cfg)
                        sp=speeds*factor(times,order,frac*dh,m)
                        ee=full_common(groups,ff,clock,c,times,sp)
                        _,ps=pp.separate(model.action(xx),min(m.radius,1/model.K))
                    except (ValueError,np.linalg.LinAlgError) as e:
                        trial['failure']=repr(e);save();continue
                    sc,bu=grade(ww,ps,ee[0],m)
                    trial.update(metrics=ww,frozen_common=ee,ordered_normals=ps,merit=sc,thickness_budget=bu);save()
                    if ps['unresolved_zero_chords']>origin_pairs['unresolved_zero_chords'] or ww['flow'][0]<=0:continue
                    if bu>budget+2e-7 or sc>=score-1e-7:continue
                    if best is None or sc<best[0]:best=sc,yy,ww,ff,sp,ex,frac,frac*dh,xx
            if best is not None:
                _,y,v,fields,speeds,ex,frac,dh,xx=best
                factors.append((order.copy(),dh.copy()))
                row['selected']=[ex,frac]
                row['accepted_finite_screen']=model.separate(xx)
                row['profile_increment']=rec(f'joint-positive-meridian-profile-step-{it}',physical_times=order,
                    relative_speed_change=dh,a=m.a,b=m.b,window='quintic smootherstep between adjacent genuine stations')
            else:row['selected']=None
            row['selected_state']=parent.state(out,f'finite-cones-after-stage-{it}',y,mu,c,clock,gates)
            row['full_profile']=rec(f'finite-cones-common-profile-after-stage-{it}',t=times,speeds=speeds)
            save()
        doc['state']=parent.state(out,'finite-cones-whole-Cartesian-position-and-frozen-angle',y,mu,c,clock,gates)
        doc['profile']=rec('finite-cones-actual-shared-positive-profile',t=times,speeds=speeds,
             parent_table_sha256=pin['clocks']['sha256'],accepted_increments=len(factors))
        v,fields=parent.physical(clock,c,gates,donor,y,mu,groups,disks,disk,cfg,out)
        doc['final']=v;doc['final_frozen_common']=full_common(groups,fields,clock,c,times,speeds)
        doc['final_separated_curvature']=parent.signed_shapes(groups,fields,disks,clock,c,gates,mu,donor,y)
        doc['cartesian_certificate']=donor.certificate(y)
        doc['scope']='Working frames and normal pairs are measured on the named finite physical samples. Smooth positive profile multipliers are shared by every layout, with unit value outside the released interval. Directional angular enclosures are floating-point reads; close and unrepresented material pairs require independent continuous control.'
        doc['status']='complete';save()
    except Exception as error:
        doc.update(status='partial',exception=repr(error),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
