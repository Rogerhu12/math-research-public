"""Retain a measured material support while reducing the three Gram entries and the true two-sided curvature/contact loads."""
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from r940c_restore_both_ends_and_native_contacts_of_a_returned_periodic_cartesian_family import spectra
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import (
    FiniteCones,OrderedBallCones)


class Growth:
    """Whole initial diameter is bounded for every reduced coordinate, including finite changes of F0."""
    def __init__(self,family,c,U):
        self.family=family;self.c=c;self.U=U
        self.base=family.diameter_upper(c)
        zero=family.diameter_upper(np.zeros_like(c))
        # The excess over the reference bound is a sum of seminorms of the
        # coefficients. Its value on each direction bounds its directional variation.
        self.speed=float(np.linalg.norm([max(0.,family.diameter_upper(q)-zero) for q in U.T]))
        self.cache=None

    def upper(self,q):
        if self.cache is None or not np.array_equal(self.cache[0],q):
            d,v=self.family.initial_upper_support(self.c+self.U@q)
            self.cache=(q.copy(),d,v@self.U)
        return self.cache[1:]

    def __call__(self,q):
        d,v=self.upper(q)
        return (d-self.base,v) if d>self.base else (0.,np.zeros_like(v))


def compressed(family,choices):
    # Keep real field scales. Pivot only to remove numerically duplicate proposals in this finite subspace.
    groups={}
    for name,v in choices:
        if not np.all(np.isfinite(v)):continue
        k=name.split('_')[0]
        if k not in groups:groups[k]=[]
        groups[k].append((name,v))
    raw=[]
    for j in range(3):
        raw.extend(a[j] for a in groups.values() if j<len(a))
    scale=np.r_[np.ones(family.cut),np.full(180,.15)]
    vals=[];labels=[]
    for name,v in raw:
        norm=np.max(abs(v)/scale)
        if norm<=1.e-9:continue
        vals.append(v/max(.2,norm));labels.append(name)
    if not vals:return None,[]
    U=np.stack(vals,axis=1);_,r,p=qr(U/scale[:,None],mode='economic',pivoting=True)
    d=np.abs(r.diagonal());n=min(12,int(np.sum(d>1.e-9*d[0])))
    if not n:return None,[]
    return U[:,p[:n]],[labels[j] for j in p[:n]]


def directions(family,c,choices,model):
    D,data,loads,chords=model
    U,names=compressed(family,choices)
    if U is None or not loads:return [],dict(reduced_fields=names)
    n=U.shape[1];growth=Growth(family,c,U);cap=growth.base/10;cones=[]
    for y,J,ref,g,ij in data:
        _,_,axes,L,_=spectra(y,g)
        # All rows use the same reduced physical controls, the same old tangent frame,
        # and the same whole initial diameter bound, for both orders of each true pair.
        J=J@U
        pairs={tuple(map(int,k)) for k in ij}
        pairs.update((j,i) for i,j in tuple(pairs))
        cones.append((FiniteCones(y,J,L,axes,cap,growth),OrderedBallCones(y,J,pairs,growth.base,growth)))
    def physical(x):
        high=np.full(3,-np.inf);grad=np.zeros((3,n))
        for K,B in cones:
            rows=list(K.maxima(x));v=B.maximum(x)
            if v is not None:rows.append(v)
            for k,r,dv in rows:
                if r>high[k]:high[k]=r;grad[k]=dv
        high[~np.isfinite(high)]=0.
        return high,grad
    zero=np.zeros(n);base,base_j=physical(zero)
    other=next((r for r in loads if r[1]!=loads[0][1]),None)
    out=[];reports=[]
    for m,load in enumerate([loads[0]]+([other] if other is not None else [])):
        packet=load[2];a0=packet.value(np.zeros(len(c)))[0]
        for level in (0,1):
            goal=max(0.,a0/growth.base) if level==0 else .3
            # A feasibility cut for a fixed amplitude ratio is convex: upper(initial diameter)
            # minus one balanced O(3) lower support with both Cartesian endpoints varying.
            def amplitude(x):
                d,dd=growth.upper(x);a,j=packet.value(U@x)
                return (goal*d-a)/growth.base,(goal*dd-j@U)/growth.base
            limits=np.maximum(0.,base)+(np.array([.02,.04,.01]) if level==0 else
                    .18*np.maximum(.15,abs(base))+.03)
            units=np.maximum(.01,np.maximum(0.,base))
            def quality(x):
                z,b=physical(x);a,j=amplitude(x)
                good=bool(np.all(z<=limits+2.e-9))
                loss=float(np.sum(np.maximum(0.,z)/units))
                return (not good,max(0.,float(a)-2.e-8),loss),z,b,a,j
            best=None;A=[];rhs=[];x=zero.copy()
            for it in range(15):
                v,z,b,a,j=quality(x)
                if best is None or v<best[0]:best=(v,x.copy(),z.copy(),float(a))
                # A single common shortfall variable is minimized first; the second LP
                # uses its attained outer value and then minimizes the physical epigraphs.
                for i in range(3):
                    row=np.zeros(n+4);row[:n]=b[i];row[n+i]=-1.
                    A.append(row);rhs.append(float(b[i]@x-z[i]))
                row=np.zeros(n+4);row[:n]=j;row[-1]=-1.
                A.append(row);rhs.append(float(j@x-a))
                bounds=[(-1.,1.)]*n+[(0.,v) for v in limits]+[(0.,None)]
                ob=np.zeros(n+4);ob[-1]=1.
                lp=linprog(ob,A_ub=np.stack(A),b_ub=rhs,bounds=bounds,method='highs')
                if not lp.success:break
                bounds[-1]=(0.,lp.x[-1]+1.e-8)
                ob[-1]=0.;ob[n:n+3]=1./units
                second=linprog(ob,A_ub=np.stack(A),b_ub=rhs,bounds=bounds,method='highs')
                trial=(second.x if second.success else lp.x)[:n]
                if np.max(abs(trial-x))<1.e-8:break
                x=trial
            v,z,_,a,_=quality(x)
            if v<best[0]:best=(v,x.copy(),z.copy(),float(a))
            v,x,z,a=best
            if np.any(x):out.append((f'both_ends_material_support_and_physical_cost_{m}_{level}',U@x))
            at,_=packet.value(U@x);du,_=growth.upper(x)
            reports.append(dict(time=load[1],goal=goal,base_packet_over_whole_upper=a0/growth.base,
                attained_packet_over_whole_upper=at/du,physical_outer_costs=z,allowed_costs=limits,
                reduced_controls=x,material_shortfall_scaled_by_previous_whole_upper=a))
    return out,dict(reduced_fields=names,proposals=reports,old_physical_costs=base,
                    floating_observations=True,actual_moved_initial_and_terminal=True)
