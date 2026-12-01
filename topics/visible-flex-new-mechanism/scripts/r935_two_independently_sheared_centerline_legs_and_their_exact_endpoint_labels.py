"""Compose genuine compact shears on the two native projective legs and retain the inherited diameter and contact labels."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt

import numpy as np

from r935_finite_curvature_and_contacts_of_a_positive_stretch_centerline import State
from r935_the_whole_loaded_diameter_of_the_positive_stretch_bend import GuardedEndpoint
from r935_explicit_historical_material_charts_for_all_three_real_centerlines import recover
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,SCALE,squared_lower,ceiling_sqrt
from r935_compact_physical_shear_with_curvature_and_ordered_partner_step_polynomials import shape,mapped_point,clock,frame_at


class Native:
    def __init__(self,c,x):
        self.X=x;self.L=c.L;self.labels=c.labels;self.weights=c.weights
    def six(self,q):return self.X


class Scene:
    def __init__(self,world,grid,model,p,pose):
        self.world=world;self.grid=grid;self.shape=model,p,pose
        self.base={}
        self.indices=[{tuple(z):i for i,z in enumerate(c.labels)} for c in grid[:2]]
    def at(self,leg,t,layers):
        k=leg,t
        if k not in self.base:self.base[k]=State(self.grid[leg],*self.shape,t).X
        y=self.base[k]
        for s in layers:
            if s['leg']==leg:y=shape(y,s,leg,t)
        return y
    def values(self,legs,times):
        return {(i,t):self.at(i,t,legs) for i in (0,1) for t in times}
    def site(self,row,key):
        return self.indices[row['leg']][tuple(row[key])]


def restore_named(w,old,prior):
    # H90 provided all three original centerline paths. H94 retained five newer native paths with whole_radius.
    orig=list(prior['branches'])+[dict(held=v['held'],at_whole_D=v['whole_radius']) for v in old['branches']]
    g,ts,ind= recover(w,dict(branches=orig))
    return g,ts,ind


def targeted(scene,layers,req,tau):
    cache={}
    keep=[]
    for row in req:
        leg,t=row['leg'],row['load'];tag=leg,t
        if tag not in cache:
            y=scene.at(leg,t,layers);T=y[:,1:3];I=T@T.swapaxes(1,2)
            n=np.cross(T[:,0],T[:,1]);ar=np.linalg.norm(n,axis=1)
            if ar.min()<1.e-13:raise ValueError('singular inherited material')
            n/=ar[:,None];A=scene.grid[leg].L@T
            L=np.linalg.inv(np.linalg.cholesky(I))
            b=np.einsum('nkd,nd->nk',y[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
            k=np.linalg.eigvalsh(L@b@L.swapaxes(1,2))
            e=np.linalg.eigvalsh(A@A.swapaxes(1,2))
            cache[tag]=y[:,0],n,k,e
        x,n,k,e=cache[tag];i=row['source'];j=row['target'];v=x[j]-x[i];d=v@v/tau**2
        if d<1.e-20:raise ValueError('two historical material partners coincide')
        a=n[i]@v;bb=-n[j]@v
        values=[d+2*a/tau,d-2*a/tau,d+2*bb/tau,d-2*bb/tau]
        idx=row['curvature_material'];gg=[e[k] for k,_ in row['gram_materials']]
        keep.append(dict(leg=leg,load=t,original_branch=row['old_branch'],scope=row['scope'],
                original_tau=row['old_tau'],original_curvature=row['old_curvature_ratio'],
                current_principal=k[idx],curvature_ratio=tau*max(abs(k[idx])),spectra=gg,
                eta=max(float(np.max(abs(z-1))) for z in gg),ball_gaps=values,ball_gap=min(values),
                curvature_material=idx,material_source=i,material_target=j,
                gram_materials=[v for v,_ in row['gram_materials']]))
    return keep


def observe(scene,layers,times,cfg,whole=None):
    g=scene.grid
    ends=[Native(g[i],scene.at(i,1.,layers)) for i in (0,1)]
    ax=anchor(*ends,g[2],None,cfg,False)
    tau=(np.nextafter(float(whole/10),np.inf) if whole is not None else .1*ax['D'])
    rows=[]
    for t in times:
        for leg in (0,1):
            y=Native(g[leg],scene.at(leg,t,layers))
            b=physical(y,None,tau,cfg)
            if b['closest_distinct_sample']<1.e-10:raise ValueError('two distinct sampled labels coincide')
            rows.append(dict(leg=leg,load=t,**b))
    return dict(tau=tau,anchor=ax,phases=rows,metrics=[max(x['eta'] for x in rows),max(x['curvature_ratio'] for x in rows),
                            min(x['ball_gap'] for x in rows),ax['material_ratio_to_observed_D']])


def labeled_bounds(w,p,pose,layers,C,reg,parent_D):
    ref=GuardedEndpoint(w,p,pose)
    expense=Q(0)
    for s in layers:
        if s['leg']!=0 or s['fixed_end']:continue
        mu=F(s['time']);r=F(s['time_radius'])
        a=abs(F(s['step']))*max(Q(0),1-((1-mu)/r)**2)**3/mu**2
        B=s['matrix'];op=max(sum(abs(F(v)) for v in row) for row in B)
        # 2 sup of the quadratic compact bump. In 0<=v<=1, v(1-v)^3<=27/256.
        expense+=a*F(s['radius'])**2*op*Q(27,256)
    D=parent_D+expense
    result=[]
    for comp in reg['components']:
        wts=[F(v) for v in comp['weights']];wts=[v/sum(wts) for v in wts]
        xx=[];yy=[];err=Q(0);labs=[]
        for j in comp['indices']:
            n=C.labels[j];z=max(Q(-1),min(Q(1),F(n[2])))
            t=Q(round(atan2(n[1],n[0])*2**30/(2*pi)),2**30);labs.append([str(z),str(t)])
            pair=[ref.point(z,t),ref.point(z,t-Q(1,2))]
            for leg in (0,1):
                for s in layers:
                    if s['leg']==leg:pair[leg]=mapped_point(pair[leg],s,leg)
            err=max(err,sum(ceiling_sqrt(sum(((b.b-b.a)/2)**2 for b in row)) for row in pair))
            for vec,arr in zip(pair,(xx,yy)):arr.append([(a.a+a.b)/2 for a in vec])
        low=squared_lower(xx,yy,wts,comp['parity'])
        y=max(Q(0),Q(isqrt(low.numerator*SCALE**2//low.denominator),SCALE)-err)
        result.append(dict(parity=comp['parity'],weights=list(map(str,wts)),labels=labs,lower=str(y),box_error=str(err)))
    return dict(diameter_upper=str(D),original_initial_diameter_upper=str(parent_D),additional_diameter_upper=str(expense),
                material_bounds=result,lower_ratio=str(min(Q(v['lower']) for v in result)/D))
