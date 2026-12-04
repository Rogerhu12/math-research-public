"""Solve new geometry and radius from the saved moved mirrors, and certify the selected endpoints and frames."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx
import r938_move_the_spindle_mirrors_and_two_registered_rims_on_a_variable_length_and_one_common_polynomial_radius as model
import r938_compare_the_two_registered_spindle_rims_on_every_meridian_of_the_103_coefficient_radius as radial

move=model.move;hard=move.hard;P=hard.P;ar=hard.ar;data=hard.data;fr=hard.fr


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
        for k,(pad,vel,ab,f0,f1) in enumerate(zip(*[data.divide(q,n) for q in (A,V,acc,*rate)],strict=True)):
            if min(pad)<=0:raise ValueError('The physical radius is nonpositive')
            boxT=[];boxX=[];ptT=[];ptX=[];dh=h/(2*n)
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
            cells.append((j,k,knots[j]+(2*k+1)*dh,box,point,hard.make_state(boxX,boxT),hard.make_state(ptX,ptT),sg,active))
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ValueError('Exact radius endpoint closure changed')
    return cells,diamlo,axis_radius_hi,shape




def members(folder,cfg):
    for pin in cfg['files']:
        f=folder/pin.get('as_name',pin['name'])
        with f.open('rb') as fd:
            if f.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:
                raise ValueError('The saved exact register or a hard rim changed')
    with np.load(folder/cfg['files'][0]['name'],allow_pickle=False) as z:
        labels=z['material_u'].copy();left=radial.asarrays(z['full_shoulder_nine'])
        i=np.flatnonzero(z['selected_p']==.55)
        if len(i)!=1 or len(labels)!=512:raise ValueError('Wrong physical widened rim or material angles')
        right=radial.asarrays(z['all_nine_at_selected_radii'][i[0]]);H0=float(z['height'])
    with np.load(folder/cfg['files'][1]['name'],allow_pickle=False) as z:
        ref=json.loads(str(z['rational_radius_definition']));height=float(z['height'])
    with np.load(folder/cfg['files'][2]['name'],allow_pickle=False) as z:raw={k:z[k].copy() for k in z.files}
    if float(raw['height'])!=height:raise ValueError('The pole height differs between the two paid curve formats')
    right[0]=right[0].copy();right[0][:,2]+=height-H0
    return raw,ref,(left,right,labels),H0


def hard_state(c,y):
    a,nodes,L,H,_=c.coordinates(y);n=len(c.raw['spans'])
    raw=dict(c.raw);raw['coefficients']=c.raw['coefficients'].copy();raw['L']=np.array(L);raw['height']=np.array(H)
    raw['coefficients'][n:3*n]=nodes[:,::2].ravel()
    template=json.loads(str(raw['rational_radius_definition']));knots,b,car,w,_=hard.expand(raw,template)
    B=F(5)/max(P.fraction(c.R_solve),P.fraction(H))
    ref,exact=model.radius_poly.rationalize(knots,b,car,w,c.ref,a,B)
    ref.update(physical_knots=list(map(str,knots)),curvature_carriers=[list(map(str,row)) for row in car],weight=list(map(str,w)))
    full=dict(data=raw['data'],height=raw['height'],L=raw['L'],spans=np.array([float(x/knots[-1]) for x in knots]),
        long_short_carriers=np.array(car,dtype=float),weights_w=np.array(w,dtype=float),rational_radius_definition=json.dumps(ref),
        coefficients=np.r_[np.array(list(map(float,map(F,ref['a'])))),np.array(b,dtype=float).ravel()],
        exact_physical_knots=np.array(list(map(str,knots))),exact_b=np.array([list(map(str,row)) for row in b]))
    return raw,ref,full,exact


def directed_terminals(raw,ref,target,n):
    template=json.loads(str(raw['rational_radius_definition']));knots,b,car,w,_=hard.expand(raw,template)
    z=move.directed_ends(knots,b,car,w,raw,n)
    # For the registered finite right rim, the principal atan2 of actual T
    # has the inherited no-full-turn continuation at both mirrors.
    angles=[]
    for i,j in ((0,0),(1,len(target[0])//4)):
        X,T,U=[np.asarray(t[j]) for t in target]
        t=[ar(P.fraction(x)) for x in T]
        if not t[2]>0:raise ValueError('Right port angle has left its inherited open branch')
        angles.append([(t[i]/t[2]).atan(),ar(P.fraction(X[i])),ar(P.fraction(X[2]))])
    diff=[[q-v for q,v in zip(a,f,strict=True)] for a,f in zip(z,angles,strict=True)]
    return dict(exact_radius_terminal_moments=True,individual_differences=[[str(a) for a in row] for row in diff],
        absolute_curve_error_upper=max(float(abs(t).upper()) for row in diff for t in row))


def main():
    cli=argparse.ArgumentParser()
    for k in ('config','parent','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    now=time.perf_counter_ns();doc=dict(status='entered',old_optimizations=0,new_shoulder_or_disk_solves=0,held=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-now
        file=out/'summary.tmp';file.write_text(json.dumps(doc,allow_nan=False)+'\n');file.replace(out/'summary.json')
    save()
    try:
        raw,ref,rims,Hport=members(args.parent,cfg);opt=cfg['operator'];ctx.prec=opt['precision']
        previous=json.loads((args.parent/cfg['files'][3]['as_name']).read_bytes())
        prior_meridians=json.loads((args.parent/cfg['files'][4]['as_name']).read_bytes())
        if len(previous['steps'])!=6 or not previous['directed']['physical_exclusions'].get('positive_unsigned') or prior_meridians['stages'][-1]['excluded_even_with_unrestricted_interior_mirror_turns']:
            raise ValueError('The actual starting curves or the complete-hard-rim decision changed')
        model0=model.Coordinates(raw,ref,opt,rims)
        if len(model0.a)!=103 or not (model0.L0==float(F('.885')) and 1.205<model0.H0<1.207):raise ValueError('Unexpected inherited meridian geometry')
        def checkpoint(y,history,selected):
            doc.update(steps=history,current=selected)
            np.savez_compressed(out/'current-joint-controls.npz',y=y,reference_height=model0.H0,reference_length=model0.L0)
            save()
        y,hist,final=model.find(model0,opt,checkpoint)
        if not np.any(y):
            doc.update(status='no_new_complete_meridian_proposal');save();return
        raw_new,ref_new,whole,shape=hard_state(model0,y)
        np.savez_compressed(out/'new-two-changed-meridians-at-their-selected-length.npz',**raw_new)
        np.savez_compressed(out/'new-closed-bridge-axes-and-radius.npz',**whole)
        (out/'new-exact-radius.json').write_text(json.dumps(ref_new,allow_nan=False)+'\n')
        doc.update(selected_controls=y.tolist(),exact_working_shape=shape,
            fixed_input=dict(length=float(raw_new['L']),pole_height=float(raw_new['height']),initial_radius=float(F(ref_new['p0'])),
                final_radius=float(F(ref_new['p1'])),working_ball=max(model0.R_solve,float(raw_new['height']))))
        save()
        left,right,labels=rims
        right=[a.copy() for a in right];right[0][:,2]+=y[model0.Hcol]
        # The two numerical references now agree on the selected physical H; preserve
        # the dyadic right port actually used by this finite shooting problem.
        doc['right_position_height_shift_from_archive']=float(raw_new['height'])-Hport
        for lev in opt['held']:
            v=model.Grid(model0,*lev);rec=model.summary(v,y);X,_=v.world(y,False);pp=v.profiles(y)
            name='resolved-coupled-meridians-%d.npz'%lev[0]
            np.savez_compressed(out/name,s=v.b.ss*float(raw_new['L'])/model0.L0,registered_heading_radius_height=X,p_v_acc=pp)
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
        doc['selected_continuation']=bool(not doc['strict_latitude']['physical_exclusions'] and doc['strict_latitude']['exact_axis_shapes_strict']
            and not doc['strict_registered_meridians']['excluded_for_registered_data'])
        doc.update(status='selected_geometry_and_radius_directed',scope='The stored radius has exact physical endpoint moments. Curve endpoint residuals are enclosed. The meridian-frame check uses the registered finite rim positions and orthonormalized tangents. The ruled analytic receiver and negative shoulder need separate approximation-to-data bounds. Passing these necessary conditions does not establish a spatial bridge.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
