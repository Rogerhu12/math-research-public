"""Directed material witnesses for a physical H88 two-axis Cartesian trajectory.

Every time coefficient uses a rational projective half angle. The original
middle and recovered fields use their saved binary coefficients as reals.
All angular, polar and affine elementary operations enclosing the selected
point positions use rational intervals. The four-by-four Davenport bounds
then address both components of O(3), with one common set of material labels
per component at the same physical time.
"""
from fractions import Fraction as Q
from math import atan2,cos,pi,sin,isqrt
import numpy as np
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    I,F,midpoint_sin_cos,ceiling_sqrt,squared_lower,SCALE)


def add(a,b):
    return [x+y for x,y in zip(a,b,strict=True)]


def sub(a,b):
    return [x-y for x,y in zip(a,b,strict=True)]


def scale(s,a):
    return [s*x for x in a]


def matrix(a,M):
    return [sum(a[i]*F(M[i,j]) for i in range(3)) for j in range(3)]


def cross(c,a):
    return [c[(i+1)%3]*a[(i+2)%3]-c[(i+2)%3]*a[(i+1)%3] for i in range(3)]


def half_angle(theta):
    c,s=cos(theta/2),sin(theta/2)
    inverse=abs(c)<abs(s)
    x=Q(round((c/s if inverse else s/c)*2**27),2**27)
    powers=[x**(3-i) for i in range(4)] if inverse else [x**(i+1) for i in range(4)]
    sin2=(1 if inverse else x*x)/(1+x*x)
    sin_theta=2*x/(1+x*x)
    return inverse,x,[p/(1+x*x)**2 for p in powers],sin2,sin_theta


class Values:
    def __init__(self,model,axes,modes,field):
        self.model=model;self.axes=axes;self.modes=modes;self.field=field
        self.count=len(modes)+3*len(field)
        self.bodies={};self.radials={};self.trigs={}
        zero=np.zeros(1+3*self.count);self.X=self.body('middle',[zero])
        v=zero.copy();v[0]=1.;self.V=self.body('velocity',[v])
        w=zero.copy();i=1+3*len(modes);w[i:i+9]=np.eye(3).ravel();self.W=self.body('second',[w])

    def body(self,key,power):
        self.bodies[key]=Body(self.model,self.axes,self.modes,self.field,power)
        return key

    def field_body(self,key,co):
        return self.body(key,[np.r_[0.,np.asarray(co,float).ravel()]])

    def point(self,key,z,turn):
        body=self.bodies[key];r=(key,z)
        if r not in self.radials:self.radials[r]=body.radial(z,z)
        t=(body.maxk,turn)
        if t not in self.trigs:self.trigs[t]=[midpoint_sin_cos(turn,k,Q(0)) for k in range(1+body.maxk)]
        return body.position(self.radials[r],self.trigs[t])


class Trajectory:
    def __init__(self,world,seed,coefficients,changes,active,gauge):
        self.values=Values(world.model,world.axis,world.modes,world.fields)
        v=self.values
        self.seed=seed;self.spin=list(map(F,gauge['rigid_spin']));self.alpha=F(gauge['scale'])
        self.rate=list(map(F,gauge.get('rigid_rate',[0.,0.,0.])));self.third=len(coefficients)==6
        self.affine={}
        for i in range(1,len(coefficients)):
            v.field_body(('fit',i),coefficients[i][:-3])
            self.affine[i]=coefficients[i][-3:]
        for i,c in enumerate(changes):
            u=np.zeros((v.count,3));u[active]=c;v.field_body(('free',i),u)
        if seed['parent_branch'] is not None:
            v.body('true_power',world.powers(seed['parent_branch']))

    def at(self,z,turn,weights,sin2,sin_theta):
        v=self.values;X=v.point(v.X,z,turn)
        W=sub(v.point(v.V,z,turn),X)
        V=add(scale(self.alpha,W),cross(self.spin,X))
        def fitted(i):
            return add(sub(v.point(('fit',i),z,turn),X),matrix(X,self.affine[i]))
        if self.seed['retain_second_initial_proposal']:
            W2=sub(v.point(v.W,z,turn),X)
            A=add(add(scale(2*self.alpha**2,W2),scale(2*self.alpha,cross(self.spin,W))),
                  cross(self.spin,cross(self.spin,X)))
            A=add(A,cross(self.rate,X))
            second=scale(2,A)
        else:second=fitted(1)
        third=fitted(4) if self.third else [I(0) for _ in range(3)]
        even=fitted(5) if self.third else [I(0) for _ in range(3)]
        if self.seed['parent_branch'] is None:end=fitted(3)
        else:
            other=self.seed['opposite'];t=turn+Q(1,2) if other else turn
            end=sub(v.point('true_power',z,t),v.point(v.X,z,t))
            if other:end=[-end[0],-end[1],end[2]]
            end=sub(scale(F(self.seed['endpoint_gain']),end),even)
        Y=add(X,scale(2*weights[0],V))
        for i,a in enumerate((second,fitted(2),end)):
            Y=add(Y,scale(weights[i+1],a))
        Y=add(add(Y,scale(sin_theta**3,third)),scale(sin2**3,even))
        a=(3+z)/8;den=1+a*sin2
        clocks=weights[1:]+[sin_theta**3,sin2**3,sin2**2*sin_theta/den,(2*sin2**3/den)*I(1+a).sqrt()]
        for i,k in enumerate(clocks):
            Y=add(Y,scale(k,sub(v.point(('free',i),z,turn),X)))
        return X,Y


def certificate(world,seed,coefficients,changes,active,gauge,chart,observation,D):
    body=Trajectory(world,seed,coefficients,changes,active,gauge)
    final=observation['material_witness'];inverse,s,weights,sin2,sin_theta=half_angle(final['theta'])
    labels=chart.labels;rows=[];cache={}
    for component in final['components']:
        xp=[];yp=[];tags=[];errors=[];w=list(map(F,component['weights']));mass=sum(w)
        if mass<=0 or min(w)<0:raise ValueError('registration weights must be nonnegative with positive mass')
        w=[wi/mass for wi in w]
        for i in component['indices']:
            n=labels[int(i)]
            z=max(-Q(1),min(Q(1),F(n[2])));t=Q(round(atan2(n[1],n[0])/(2*pi)*2**28),2**28)
            tag=(z,t)
            if tag not in cache:cache[tag]=body.at(z,t,weights,sin2,sin_theta)
            xx,yy=cache[tag]
            for pos,dst in ((xx,xp),(yy,yp)):
                dst.append([(a.a+a.b)/2 for a in pos])
            errors.append(sum(ceiling_sqrt(sum(((a.b-a.a)/2)**2 for a in pos)) for pos in (xx,yy)))
            tags.append([str(z),str(t)])
        e=max(errors);val=squared_lower(xp,yp,w,int(component['parity']))
        lo=max(Q(0),Q(isqrt(val.numerator*SCALE**2//val.denominator),SCALE)-e)
        rows.append(dict(parity=component['parity'],lower=str(lo),endpoint_error=str(e),
                         rational_material_labels=tags,probability=list(map(str,w))))
    low=min(Q(r['lower']) for r in rows)
    return dict(half_angle_coordinate='cot' if inverse else 'tan',rational_coordinate=str(s),
                supplied_floating_phase=final['theta'],two_handed=rows,
                material_lower=str(low),whole_initial_diameter_upper=str(D),material_over_true_D_lower=str(low/D),
                strict_material_threshold_met=bool(low>=Q(3,10)*D),whole_metric_or_reach_verified=False)
