"""Restore the four accepted mirror deformations and enclose a new common grid of physical turn times."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx

import r938_close_and_enclose_both_spindle_mirrors_after_the_radius_length_and_pole_position_change_together as source
import r938_fit_the_real_spindle_transition_times_on_the_eight_physical_endpoint_constraints as fit
mesh=fit.mesh

P=source.P;data=source.data;hard=source.hard;radial=source.radial;ar=source.ar;fr=source.fr
members=source.members
directed_terminals=source.directed_terminals

def hard_state(c,y):
    a,nodes,L,H,_=c.coordinates(y);n=len(c.raw['spans'])
    raw=dict(c.raw);raw['spans']=c.physical_spans(y).copy();raw['coefficients']=c.raw['coefficients'].copy();raw['L']=np.array(L);raw['height']=np.array(H)
    raw['coefficients'][n:3*n]=nodes[:,::2].ravel()
    template=json.loads(str(raw['rational_radius_definition']));knots,b,car,w,_=hard.expand(raw,template)
    B=F(5)/max(P.fraction(c.R_solve),P.fraction(H))
    ref,exact=mesh.joint.radius_poly.rationalize(knots,b,car,w,c.ref,a,B)
    ref.update(physical_knots=list(map(str,knots)),curvature_carriers=[list(map(str,row)) for row in car],weight=list(map(str,w)))
    full=dict(data=raw['data'],height=raw['height'],L=raw['L'],spans=np.array([float(x/knots[-1]) for x in knots]),
        long_short_carriers=np.array(car,dtype=float),weights_w=np.array(w,dtype=float),rational_radius_definition=json.dumps(ref),
        coefficients=np.r_[np.array(list(map(float,map(F,ref['a'])))),np.array(b,dtype=float).ravel()],
        exact_physical_knots=np.array(list(map(str,knots))),exact_b=np.array([list(map(str,row)) for row in b]))
    initial=list(map(F,c.ref['a']));final=list(map(F,ref['a']))
    if any((x==0 and q!=0) or x*q<0 for x,q in zip(initial,final,strict=True)):
        raise ArithmeticError('Exact physical-moment repair changed the chosen sign chamber')
    return raw,ref,full,exact


def partition(coeff,cuts):
    current=list(coeff)
    for l,r in zip(cuts[:-2],cuts[1:-1],strict=True):
        first,current=data.split_at(current,(r-l)/(1-l))
        yield first
    yield current

def new_enclosures(raw,ref,n):
    import json
    old=json.loads(str(raw['rational_radius_definition']));knots,b,c,w,_=hard.expand(raw,old)
    if knots!=list(map(F,ref['physical_knots'])) or c!=[list(map(F,v)) for v in ref['curvature_carriers']] or w!=list(map(F,ref['weight'])):raise ValueError('New radius and unchanged registered mirrors have incompatible knots')
    a=list(map(F,ref['a']));p,v=F(ref['p0']),F(ref['v0'])
    D=json.loads(str(raw['data']));T=[P.fraction(q['angle']) for q in D['ports'][0]]
    X=[[ar(P.fraction(v)) for v in q['position']] for q in D['ports'][0]]
    # The incoming concrete reflection frames use the no-full-turn continuation
    # from the convex planar waist with X_s vertical in the positive direction.
    if max(map(abs,T))>=F(1,2) or not F(85,100)<=P.fraction(raw['height'])<=F(122,100):
        raise ValueError('The two registered incoming angle lifts or pole positions changed')
    H=ar(P.fraction(raw['height']));diamlo=(2*H).lower();axis_radius_hi=ar(0)
    cells=[];shape=[]
    for j,h in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        if min(w[j:j+2])<0 or any(v[j]*v[j+1]<0 for v in c) or min(min(row[j:j+2]) for row in b)<=0:
            raise ValueError('Unisolated mirror sign change or nonpositive rate multiplier')
        rate=[P.product(P.product(w[j:j+2],z[j:j+2]),u[j:j+2]) for z,u in zip(c,b,strict=True)]
        acc=P.product(P.product(w[j:j+2],c[0][j:j+2]),P.product(c[1][j:j+2],a[j:j+2]))
        V=P.integral(acc,v,h);A=P.integral(V,p,h);v,p=V[-1],A[-1]
        for i in (0,1):
            pb=P.product(A,b[i][j:j+2]);ac=P.product(a[j:j+2],c[1-i][j:j+2])
            ac=P.product(ac,[F(1)]*(len(pb)-len(ac)+1))
            shape.extend((z,abs(t)) for z,t in zip(pb,ac,strict=True))
            shape.extend((F(1),abs(t)) for t in rate[i])
        sg=-1 if all(u[j]+u[j+1]<0 for u in c) else 1 if all(u[j]+u[j+1]>0 for u in c) else 0
        cuts={F(i,n) for i in range(n+1)}
        if a[j]*a[j+1]<0:cuts.add(a[j]/(a[j]-a[j+1]))
        cuts=sorted(cuts)
        for k,(pad,vel,ab,f0,f1) in enumerate(zip(*[partition(q,cuts) for q in (A,V,acc,*rate)],strict=True)):
            if min(ab)<0<max(ab):raise ArithmeticError('A root remained inside a certified curvature-sign cell')
            if min(pad)<=0:raise ValueError('The physical radius is nonpositive')
            boxT=[];boxX=[];ptT=[];ptX=[];dh=h*(cuts[k+1]-cuts[k])/2
            for i,f in enumerate((f0,f1)):
                theta=P.integral(f,T[i],2*dh);T[i]=theta[-1]
                l,r=P.split(theta);g,t=P.split(f);q=data.advance(X[i],l,g,dh);X[i]=data.advance(q,r,t,dh)
                ptT.append(ar(l[-1]));ptX.append(q);boxT.append(fr.bounds(theta))
                wq=[a+(-ar(dh)).union(ar(dh)) for a in q];boxX.append(wq)
                diamlo=max(diamlo,(2*fr.norm(q)).lower());axis_radius_hi=max(axis_radius_hi,fr.norm(wq).upper())
            vals=[(fr.bounds(q) for q in (pad,vel,ab)),(ar(P.split(q)[0][-1]) for q in (pad,vel,ab))]
            box,point=[tuple(group) for group in vals]
            # Use the exact coefficient signs, not the numerical width of a zero-end interval.
            active=min(ab)<0
            cells.append((j,k,knots[j]+h*(cuts[k+1]+cuts[k])/2,box,point,hard.make_state(boxX,boxT),hard.make_state(ptX,ptT),sg,active))
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ValueError('Exact radius endpoint closure changed')
    return cells,diamlo,axis_radius_hi,shape




def main():
    cli=argparse.ArgumentParser()
    for k in ('config','parent','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    now=time.perf_counter_ns();doc=dict(status='entered',old_optimizations=0,original_four_moving_mirror_steps_repeated=0,new_shoulder_or_disk_solves=0,held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-now
        file=out/'summary.tmp';file.write_text(json.dumps(doc,allow_nan=False)+'\n');file.replace(out/'summary.json')
    save()
    try:
        raw,ref,rims,Hport=members(args.parent,cfg);opt=cfg['operator'];ctx.prec=opt['precision']
        previous=json.loads((args.parent/cfg['files'][3]['as_name']).read_bytes())
        paid=previous['steps']
        if (previous['status']!='selected_geometry_and_radius_directed' or len(paid)!=4
                or [s['accepted'] for s in paid]!=[.4,.18,1.,.18]
                or not previous['strict_latitude']['physical_exclusions'].get('positive_coupled')
                or not previous['strict_latitude']['physical_exclusions'].get('positive_unsigned')):
            raise ValueError('The admitted parent geometry or its registered SE3/SO3 counterexample changed')
        doc['paid_status']={'new_programs':4,'physical_trials':sum(len(s['trials']) for s in paid),
            'newton_restorations':sum(t['feasible'] for s in paid for t in s['trials']),
            'selected_geometry_and_exact_profile':cfg['files'][1:3]}
        model0=mesh.Coordinates(raw,ref,opt,rims);doc['permanent_zero_knots']=model0.shared
        doc['exact_parent_zero_nodes']=np.flatnonzero(model0.base_sign==0).tolist()
        if len(model0.a)!=103 or not (.8969<model0.L0<.8971 and 1.2198<model0.H0<1.22):raise ValueError('Unexpected inherited meridian geometry')
        save()
        def checkpoint(y,history,selected):
            doc.update(steps=history,current=selected)
            np.savez_compressed(out/'current-joint-controls.npz',y=y,reference_height=model0.H0,reference_length=model0.L0)
            save()
        y,hist,final=fit.find(model0,opt,checkpoint)
        if not np.any(y):
            doc.update(status='no_new_complete_meridian_proposal');save();return
        raw_new,ref_new,whole,shape=hard_state(model0,y)
        if any(F(ref_new['a'][j])!=0 for j in model0.shared):raise ArithmeticError('Exact endpoint correction displaced a structural zero')
        np.savez_compressed(out/'new-two-changed-meridians-at-their-selected-length.npz',**raw_new)
        np.savez_compressed(out/'new-closed-bridge-axes-and-radius.npz',**whole)
        (out/'new-exact-radius.json').write_text(json.dumps(ref_new,allow_nan=False)+'\n')
        doc.update(selected_controls=y.tolist(),exact_working_shape=shape,
            fixed_input=dict(length=float(raw_new['L']),pole_height=float(raw_new['height']),initial_radius=float(F(ref_new['p0'])),
                final_radius=float(F(ref_new['p1'])),working_ball=max(model0.R_solve,float(raw_new['height']))))
        oldgrid=list(map(F,model0.ref['physical_knots']));newgrid=list(map(F,ref_new['physical_knots']))
        wo=list(map(F,ref_new['weight']));carrier=[list(map(F,q)) for q in ref_new['curvature_carriers']]
        doc['actual_moving_transitions']=dict(normalized_shift=float(np.max(abs(raw_new['spans']-model0.grid0))),
            physical_nodes=[dict(index=j,old=str(oldgrid[j]),new=str(x),shift=float(x-oldgrid[j]),
                turn_zero=[i for i in (0,1) if carrier[i][j]==0 or wo[j]==0])
                for j,x in enumerate(newgrid) if 0<j<len(newgrid)-1 and any(carrier[i][j]==0 or wo[j]==0 for i in (0,1))],
            acceleration_roots=[dict(cell=j,s=str(x+(newgrid[j+1]-x)*a/(a-b)))
                for j,(x,a,b) in enumerate(zip(newgrid[:-1],map(F,ref_new['a'][:-1]),map(F,ref_new['a'][1:]),strict=True)) if a*b<0])
        save()
        left,right,labels=rims
        right=[a.copy() for a in right];right[0][:,2]+=y[model0.Hcol]
        # The two numerical references now agree on the selected physical H; preserve
        # the dyadic right port actually used by this finite shooting problem.
        doc['right_position_height_shift_from_archive']=float(raw_new['height'])-Hport
        for lev in opt['held']:
            v=mesh.Grid(model0,*lev);rec=mesh.joint.summary(v,y);X,_=v.world(y,False);pp=v.profiles(y)
            name='resolved-coupled-meridians-%d.npz'%lev[0]
            np.savez_compressed(out/name,s=v.coordinates_s(y),registered_heading_radius_height=X,p_v_acc=pp)
            doc['held'].append(dict(layout=lev,field=name,**rec));save()
        sub=opt['directed_subdivisions']
        cells,dmin,axisradius,rows=new_enclosures(raw_new,ref_new,sub)
        H=P.fraction(raw_new['height']);Dmin=max(2*H,data.down(dmin));B=F(10)/Dmin
        doc['strict_latitude']=dict(cells=len(cells),D_lower=str(Dmin),curvature_budget=str(B),axis_radius_upper=str(axisradius),
            **hard.inspect(cells,rows,B));save()
        doc['strict_terminals']=directed_terminals(raw_new,ref_new,right,sub)
        runs=radial.segments(ref_new);rads=radial.radial_cells(runs,opt['meridian_enclosure_subdivisions'])
        signs={j:k for l,h,p,a,j,k in runs if j>=0}
        reg=radial.prepare([left,right],labels);pv=[(F(ref_new[k]),F(ref_new[v])) for k,v in [('p0','v0'),('p1','v1')]]
        doc['strict_registered_meridians']=radial.compare_directed(radial.reference(rads,ar(B),signs),reg,labels,pv,ar(B))
        doc['all_pointwise_latitude_margins_certified']=doc['strict_latitude']['all_signed_joint_frame_and_chord_rows_strict']
        doc['terminal_registration_within_requested_numerical_window']=doc['strict_terminals']['absolute_curve_error_upper']<opt['terminal_enclosure_window']
        doc['selected_continuation']=bool(doc['terminal_registration_within_requested_numerical_window'] and not doc['strict_latitude']['physical_exclusions'] and doc['strict_latitude']['exact_axis_shapes_strict']
            and not doc['strict_registered_meridians']['excluded_for_registered_data'])
        doc.update(status='selected_geometry_and_radius_directed',scope='The stored radius has exact physical endpoint moments. The normalized mesh changes with both actual turn curves and the same physical radius. Opposing turn junctions stay exactly zero. The directed check splits at every additional exact root of the linear acceleration factor. Numerical closure within the stated window does not assert exact closure. Curve endpoint residuals are enclosed. The meridian-frame check uses the registered finite rim positions and orthonormalized tangents. The ruled analytic receiver and negative shoulder need separate approximation-to-data bounds. Passing these necessary conditions does not establish a spatial bridge.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
