"""Independent positive residual material maps near the two narrow hard collars."""
from fractions import Fraction

import numpy as np
from scipy.interpolate import BSpline

from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Basis,Chart,LEFT,RIGHT,SPAN,mesh,pullback


class CollarBasis(Basis):
    def __init__(self):
        super().__init__(12,3)
        knots=np.unique(np.r_[self.x,
            .0015,.003,.005,.008,.011,.016,.025,.04,.064,.09,
            .915,.945,.968,.979,.988,.994,.997,.9985])
        self.x=np.r_[[0.]*3,knots,[1.]*3]
        self.count=len(self.x)-4
        self.cols=BSpline(self.x,np.eye(self.count)[:,4:-4],self.k,extrapolate=False)
        self.shape=(self.count-8,len(self.freq))
        self.size=int(np.prod(self.shape))


class Refined:
    def __init__(self,old,post):
        self.old=old;self.post=post;self.q=post.q;self.b=post.b
        self.floors=old.floors+post.floors
        self.old_identity=not np.any(old.q)

    def with_q(self,q):
        return Refined(self.old,Chart(self.b,q))

    def field(self,t,p,variation=False):
        if self.old_identity:return self.post.field(t,p,variation)
        initial,B=self.old.field(t,p)
        moved=self.post.field(initial[:,0],initial[:,1],variation)
        xy,J=moved[:2]
        A=J@B
        if not variation:return xy,A
        dx,dJ=moved[2:]
        return xy,A,dx,np.einsum('naiq,nij->najq',dJ,B,optimize=True)

    def inverse(self,t,p):
        mid=self.post.inverse(t,p)
        return mid if self.old_identity else self.old.inverse(*mid)

    def reader(self,S):
        from r937_global_cartesian_and_retained_peak_columns_at_one_material_state import Registered
        return Registered(S if self.old_identity else Registered(S,self.old),self.post)


def interval_map(chart,t,p):
    from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull,wave,PI
    q=Fraction.from_float;b=chart.b;k=list(map(q,b.x));zero=interval(0)
    def span_value(knots,coeff,d,domain):
        pieces=[]
        for j in range(d,len(coeff)):
            left=max(domain.lo,knots[j]);right=min(domain.hi,knots[j+1])
            if left>right or knots[j]>=knots[j+1]:continue
            v=coeff[j-d:j+1].copy();x=hull(left,right)
            for r in range(1,d+1):
                for u in range(d,r-1,-1):
                    i=j-d+u;w=knots[i+d+1-r]-knots[i]
                    a=(x-knots[i])/w
                    v[u]=(1-a)*v[u-1]+a*v[u]
            pieces.append(v[-1])
        if domain.lo<0 or domain.hi>1:pieces.append(zero)
        if not pieces:raise ArithmeticError('empty real B-spline interval')
        return hull(min(v.lo for v in pieces),max(v.hi for v in pieces))
    def channels(co,domain):
        az=[(interval(1),zero)]
        for n in range(1,b.modes+1):
            c,s=wave(p.lo,p.hi,n);az.extend(((c,-n*s),(s,n*c)))
        rows=np.pad(co.reshape(b.shape),((4,4),(0,0)))
        val=[sum((q(float(v))*z[0] for v,z in zip(row,az,strict=True) if v),zero) for row in rows]
        der=[sum((q(float(v))*z[1] for v,z in zip(row,az,strict=True) if v),zero) for row in rows]
        dc=[(u-v)*(Fraction(3)/(k[i+4]-k[i+1])) for i,(v,u) in enumerate(zip(val[:-1],val[1:],strict=True))]
        return span_value(k,val,3,domain),span_value(k[1:-1],dc,2,domain),span_value(k,der,3,domain)
    y=(t-q(LEFT))/q(SPAN);u,uy,up=channels(chart.q[0],y)
    angle,vz,vp=channels(chart.q[1],y+u)
    point=t+q(SPAN)*u
    A=((1+uy,q(SPAN)*up),(vz*(1+uy)/q(SPAN),1+vp+vz*up))
    return point,p+angle/(2*PI),A

def composite_pullback(chart,t,p):
    from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull
    from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import FROZEN,T
    from r937_directed_two_open_collars_and_frozen_target import tensor_data
    if chart.old_identity:
        t,p=interval(t),interval(p)
        A0=((interval(1),interval(0)),(interval(0),interval(1)))
    else:t,p,A0=interval_map(chart.old,interval(t),interval(p))
    point,_,A1=interval_map(chart.post,t,p)
    B=[[sum((A1[i][k]*A0[k][j] for k in (0,1)),interval(0)) for j in (0,1)] for i in (0,1)]
    edges=sorted({point.lo,point.hi}|{v for v in mesh() if point.lo<v<point.hi})
    parts=list(zip(edges[:-1],edges[1:],strict=True)) if len(edges)>1 else [(point.lo,point.hi)]
    e=[tensor_data(FROZEN,'bridge' if (lo+hi)/2<T else 'return',lo,hi)[0] for lo,hi in parts]
    G=[hull(min(x[i].lo for x in e),max(x[i].hi for x in e)) for i in range(3)]
    return B,G




def composite_witness(S,field,C,M,t,p):
    from scipy.linalg import eigh
    from r894_certified_mass_energy_on_registered_tangent_boxes import interval
    point=Fraction.from_float(float(t));turn=Fraction.from_float(float(p/(2*np.pi)))%1
    t=np.asarray([float(point)]);p=np.asarray([float(turn)*2*np.pi])
    P=pullback(C,M,t,p,actual=True)[0];T=S.field(t,p)[0,1:3]
    ev,ax=eigh(T@T.T,P);at=int(np.argmax(abs(ev-1)));d=[Fraction.from_float(float(x)) for x in ax[:,at]]
    X=field.directed(point,turn);A,g=composite_pullback(C,point,turn)
    v,w=[row[0]*d[0]+row[1]*d[1] for row in A]
    nominal=g[0]*v.sq()+2*g[1]*v*w+g[2]*w.sq()
    if nominal.lo<=0:raise ArithmeticError('directional target unresolved')
    z=sum(((x*d[0]+y*d[1]).sq() for x,y in zip(X[1],X[2],strict=True)),interval(0))/nominal-1
    return dict(material_raw_t_turn=list(map(str,(point,turn))),direction_t_angle=list(map(str,d)),
                signed_relative_error=[str(z.lo),str(z.hi)],absolute_lower=str(max(Fraction(0),z.lo,-z.hi)))


def signed_coupled(grid,S,C,M,fixed):
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pullback
    from r937_alternate_genuine_two_dimensional_registration_and_cartesian_shape_at_the_original_metric import space_jac
    q=C.q.size
    ix=np.unique(np.linspace(0,len(fixed['ids'])-1,35,dtype=int))
    ids=fixed['ids'][ix];v=fixed['v'][ix];sg=fixed['sign'][ix]
    t,p=grid.t[ids],grid.p[ids]
    T=grid.Y[ids,1:3]+grid.columns[ids]@S.q
    P,dP=pullback(C,M,t,p,True,True);dH=space_jac(S,t,p,T)
    take=lambda data:np.einsum('ni,nij...,nj->n...',v,data,v,optimize=True)
    l=take(T@T.swapaxes(1,2))/take(P)
    J=sg[:,None]*np.column_stack((-l[:,None]*take(dP),take(dH)))/take(P)[:,None]
    checks=[]
    for seed in (9372901,9372902):
        d=np.random.default_rng(seed).normal(size=J.shape[1]);d/=np.linalg.norm(d)
        an=J@d;err=[]
        for step in (1.e-6,2.5e-7):
            values=[]
            for z in (-step,step):
                chart=C.with_q(C.q+z*d[:q].reshape(C.q.shape))
                U=T+z*(grid.columns[ids]@d[q:].reshape(S.q.shape))
                G=pullback(chart,M,t,p,actual=True)
                values.append(sg*(take(U@U.swapaxes(1,2))/take(G)-1))
            delta=(values[1]-values[0])/(2*step)
            err.append(float(np.linalg.norm(delta-an)/max(1.,np.linalg.norm(an))))
        checks.append(dict(seed=seed,steps=[1.e-6,2.5e-7],errors=err,passes=min(err)<3.e-4 and np.isfinite(err).all()))
    return checks




def verify_composed_reader(reader):
    t=LEFT+SPAN*np.array([.11987,.26931,.37813,.51971,.64621,.76379,.89377])
    p=2*np.pi*np.array([.271,.356,.884,.177,.759,.633,.412])
    center=reader.field(t,p);result=[]
    for seed in (93751,93779):
        v=np.random.default_rng(seed).normal(size=(len(t),2))
        v/=np.linalg.norm(v,axis=1)[:,None]
        v[:,0]*=SPAN
        aux=np.stack((v[:,0,None]*center[:,3]+v[:,1,None]*center[:,4],
                      v[:,0,None]*center[:,4]+v[:,1,None]*center[:,5]),axis=1)
        errors=[]
        for h in (2.e-6,5.e-7,1.25e-7):
            plus=reader.field(t+h*v[:,0],p+h*v[:,1])[:,1:3]
            minus=reader.field(t-h*v[:,0],p-h*v[:,1])[:,1:3]
            errors.append(float(np.linalg.norm((plus-minus)/(2*h)-aux)/max(1.,np.linalg.norm(aux))))
        result.append(dict(seed=seed,step_sizes=[2e-6,5e-7,1.25e-7],errors=errors,
                           passed=np.isfinite(errors).all() and min(errors)<4.e-4))
    return result
