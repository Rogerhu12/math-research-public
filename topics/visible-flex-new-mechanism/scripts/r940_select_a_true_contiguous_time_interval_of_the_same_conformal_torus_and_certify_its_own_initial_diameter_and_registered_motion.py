"""Screen real contiguous time restrictions and certify the two material endpoints of the selected one."""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from flint import arb,ctx
from affine_conformal_rows import Sheet
from end_fixed_conformal import receiver,Basis,points,SH,DEN,compiled,mapped,mix,reference,area_and_gradient
from conformal_weighted_area import actual
from interval_material_anchors import exact_parameter,coefficient_enclosure,marked,bound_end,fr
from endpoint_conformal_proof import transformed
from direct_positive_harmonic_torus import sparse_weights
from certify_complete_areas_and_material_motion import moments,gauss10,quadratic
from forward_bounds import I
from constant_area_parallel_repair import report

def distance(X,Y,w,sg,need=False):
    w=w/w.sum();A=X-w@X;B=Y-w@Y
    U,_,V=np.linalg.svd((A*w[:,None]).T@B)
    U[:,-1]*=sg*np.linalg.slogdet(U@V)[0]
    dif=A@(U@V)-B;d2=(dif*dif).sum(1);val=np.sqrt(w@d2)
    return (val,d2) if need else val

def improve(X,Y,w,sg):
    w=w.copy()/w.sum()
    for _ in range(16):
        val,d=distance(X,Y,w,sg,True);j=int(np.argmax(d))
        if d[j]<=val**2*1.00001:break
        e=np.eye(1,len(w),j)[0];fn=lambda a:-distance(X,Y,(1-a)*w+a*e,sg)
        opt=minimize_scalar(fn,bounds=(0,.45),method='bounded')
        if -opt.fun<=val+1.e-9:break
        w=(1-opt.x)*w+opt.x*e
    return distance(X,Y,w,sg),w

def pair_proof(K,ts,f,c,ix,chart,origin,sel,xyz,weights,astar):
    ids=sel;ends=[K[i] for i in ids];times=[float(ts[i]) for i in ids]
    b=[exact_parameter(origin,t) for t in times]
    end=[bound_end(P,v) for P,v in zip(ends,b)];dis=[r[0] for r in end];areas=[r[2] for r in end]
    sl=(areas[0][0]/areas[1][1]).sqrt().lower();su=(areas[0][1]/areas[1][0]).sqrt().upper()
    scales=[[(astar[0]/a[1]).sqrt().lower(),(astar[1]/a[0]).sqrt().upper()] for a in areas]
    marks=[coefficient_enclosure(chart,c,ix,f,t) for t in times];q=points((25,29));res=[]
    for k,(sg,w) in enumerate(zip((1,-1),weights)):
        ws=sparse_weights(xyz[0],xyz[1],w);active=np.flatnonzero(ws>1.e-13)
        stations=[[marked(P,q[j],*m,bp) for j in active] for P,m,bp in zip(ends,marks,b)]
        A,B,C=quadratic(*stations,dict(labels=list(range(len(active))),weights=ws[active].tolist(),sign=sg))
        if C/B<sl:v=A+B*sl**2-2*C*sl
        elif C/B>su:v=A+B*su**2-2*C*su
        else:v=A-C*C/B
        res.append(dict(lower=str((v.sqrt()/dis[0]).lower()) if v>0 else '0',labels=active.tolist(),weights=ws[active].tolist()))
    if end[1][3]*sl>dis[0]:image=scales[0][0]*(end[1][3]*sl-dis[0])/2
    elif end[0][3]>su*dis[1]:image=scales[0][0]*(end[0][3]-su*dis[1])/2
    else:image=arb(0)
    return dict(indices=list(map(int,ids)),times=times,signed=res,raw_diameter_upper=list(map(str,dis)),raw_diameter_lower=[str(r[3]) for r in end],
                areas=[list(map(str,a)) for a in areas],scale=[list(map(str,a)) for a in scales],
                physical_initial_upper=str((dis[0]*scales[0][1]).upper()),physical_image_lower=str(image.lower()),
                raw_diameter_over_sqrt_initial_area=str((dis[0]/areas[0][0].sqrt()).upper()))

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n);K,ts,origin,old_end=actual()
    f,source,_,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    gs=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    ix=int(a['shear_parent']);chart=dict(layers=u['clock_layers'],nodes=u['clock_nodes'],denominator=int(u['denominator']))
    BA=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(source[0]/DEN,BA)
    q=points((49,55),.619);qm=points((25,29))
    H=reference(source,f,float(gs['section']),c['time'],c['chart'][ix]/int(c['chart_denominator']),q,
                gs['layers']/int(gs['denominator']),astar,BA)[0]
    small=(23,27);hp=Basis(points(small),*SH,1)
    g=dict(f=f,c=c,ix=ix,chart=chart,q=q,Hinv=np.linalg.inv(np.linalg.cholesky(H)),maps=origin,
           BA=BA,BG=Basis(points((41,45),.34),*SH,2),BH=hp,hgrid=small,fun=compiled(),
           D=float(arb(old_end['initial_physical_diameter']).upper()),astar=astar)
    candidates=np.unique([np.argmin(abs(ts-y)) for y in np.r_[np.linspace(0,1,65),ts[:6],ts[-6:],ts[[139,140,141]]]])
    # Each endpoint is an actual saved spline knot; only the true conformal parameter and charts are interpolated.
    XYZ=[];ds=[];ener=[];mvals=[]
    for j in candidates:
        t=ts[j];P=K[j]/DEN;st=Sheet(P,t,g);z=st.shape(np.zeros(5),True)
        y,_=mapped(qm,t,f,c,ix,chart);X=Basis(y,*SH,0).jets(P)[:,0];b=st.b
        w=1-2*X@b+(b@b)*(X*X).sum(1);Y=(X-(X*X).sum(1)[:,None]*b)/w[:,None]
        x=st.wa[:,0];v=1-2*x@b+(b@b)*(x*x).sum(1)
        area=(np.linalg.norm(np.cross(st.wa[:,1],st.wa[:,2]),axis=1)/v**2).mean()
        XYZ.append(Y*np.sqrt(astar/area));ds.append(z[2].max());ener.append(z[3]);mvals.append(z[0].max())
    XYZ=np.array(XYZ);ds=np.asarray(ds);ener=np.asarray(ener);mvals=np.asarray(mvals)
    diam=ds*(g['D']/ds[0]);tt=ts[candidates];held=origin['held'];oldprice=origin['prices']
    ep=np.maximum(1-oldprice[:,0],oldprice[:,1]-1)
    rows=[]
    wbase=u['weights']
    for a0 in range(len(tt)):
        for a1 in range(len(tt)):
            if a0==a1 or {a0,a1}=={0,len(tt)-1}:continue
            left,right=sorted((a0,a1));oldmask=(held>=tt[left])&(held<=tt[right])
            e=max(mvals[left:right+1].max(),ep[oldmask].max(initial=0.))
            h=np.ptp(ener[left:right+1])
            per=[distance(XYZ[a0],XYZ[a1],ww,sign)/diam[a0] for ww,sign in zip(wbase,(1,-1))]
            if min(per)>.271:rows.append([a0,a1,e,h,*per])
    if not rows:raise ArithmeticError('no real contiguous time interval in initial motion screen')
    rows=np.asarray(rows);short=np.argsort(rows[:,2]+.75*rows[:,3]+7*np.maximum(0,.304-rows[:,4:].min(1)))[:72]
    outrows=[];sets=[]
    for j in short:
        a,b=rows[j,:2].astype(int);ans=[improve(XYZ[a],XYZ[b],ww,sg) for ww,sg in zip(wbase,(1,-1))]
        sv=np.asarray([x[0] for x in ans])/diam[a]
        outrows.append([a,b,*rows[j,2:4],*sv]);sets.append([x[1] for x in ans])
    outrows=np.asarray(outrows);criteria=outrows[:,2]+.75*outrows[:,3]+15*np.maximum(0,.304-outrows[:,4:].min(1))
    i=int(np.argmin(criteria));a,b=outrows[i,:2].astype(int)
    proof=pair_proof(K,ts,f,c,ix,chart,origin,candidates[[a,b]],XYZ[[a,b]],sets[i],moments(I(source[0]/DEN),gauss10(),2))
    denold=(arb(old_end['raw_diameter'])/arb(old_end['raw_area'][0][0]).sqrt()).lower()
    fits=arb(proof['raw_diameter_over_sqrt_initial_area'])<=denold
    oldrow=[float(max(ep.max(),mvals.max())),float(np.ptp(ener))]
    print('actual selected interior time endpoints, proper/improper bound at new diameter, image lower, inherited raw tube threshold',proof['times'],[r['lower'] for r in proof['signed']],proof['physical_initial_upper'],proof['physical_image_lower'],fits,oldrow,outrows[i],flush=True)
    np.savez_compressed(o/'actual_contiguous_time_pair_candidates_and_shapes_on_the_eighty_over_256_conformal_family.npz',samples=candidates,time=tt,diameter_estimate=diam,energy=ener,fixed_error=mvals,initial_pairs=rows,final_pairs=outrows,selected=i,weights=sets[i])
    report(o,'interior_physical_endpoints_and_verified_material_motion_on_a_contiguous_submovie_of_the_released_conformal_torus.json',
           dict(original_metrics=oldrow,original_real_world=old_end['initial_physical_diameter'],selected_finite=outrows[i].tolist(),
                diameter_below_original_cover_threshold=bool(fits),original_threshold=str(denold),
                directed_new_endpoints=proof,initial_pairs=len(rows),optimized_pairs=len(outrows)))
if __name__=='__main__':main()
