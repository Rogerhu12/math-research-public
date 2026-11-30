"""Exact Hermite endpoint repair bounds in the last span of the q20 certified tensor."""
from fractions import Fraction as F
import numpy as np

def derivatives(block,order,h):
    for j in range(order):
        block=[(len(block)-1)*(b-a)/h for a,b in zip(block,block[1:])]
    return block

def end_band(tensor,raw):
    with np.load(tensor,allow_pickle=False) as t:
        ends=t['knots'][-2:];h=F(ends[1])-F(ends[0])
        J=t['jets'][:,:,-2:];odd=list(map(int,t['odd']));even=list(map(int,t['even']))
    scale=F(10,3);r=F(3,10);target=[F(v['exact_upper']) for v in raw]
    B=[[0,0,0,1,1,1],[0,0,0,-F(2,5),-F(1,5),0],[0,0,0,F(1,20),0,0]]
    def correction(s,theta):
        # (257/256)^k >= 1+k/256+k(k-1)/(2*256²).
        angular=[1,256,2*256**2+256][theta]
        return scale**theta*angular*sum(x*h**j*max(map(abs,derivatives(b,s,h))) for j,(x,b) in enumerate(zip(target,B)))
    delta=correction(0,0);d1=correction(1,0)+correction(0,1)
    d2=correction(2,0)+2*correction(1,1)+correction(0,2)
    controls=[]
    for i in range(89):
        y0,y1=map(F,J[0,i]);d0,dend=map(F,J[1,i]);q0,q1=map(F,J[2,i])
        controls.append([y0,y0+h*d0/5,y0+2*h*d0/5+h*h*q0/20,y1-2*h*dend/5+h*h*q1/20,y1-h*dend/5,y1])
    # Exact complex Fourier coefficients of planar x+iy in each Bernstein ordinate.
    def parameter_norm(s,theta,reference=0,vertical=True):
        polys=[derivatives(v,s,h) for v in controls];upper=F(0)
        for row in zip(*polys):
            total=F(0)
            for n,k in enumerate(odd):
                pp=(row[n]+row[32+n])/2;pm=(row[n]-row[32+n])/2
                # In the uses with a reference, s-derivatives have theta=0 or 1;
                # (i k)^theta is common to both true and reference at positive k=1.
                if k==1:pp-=reference
                total+=(abs(pp)+abs(pm))*k**theta
            if vertical:
                if theta==0:total+=abs(row[64])
                total+=sum(abs(z)*m**theta for z,m in zip(row[65:],even))
            upper=max(upper,total)
        return upper
    orient=parameter_norm(1,0,-1)+scale*parameter_norm(0,1,r)
    lo,hi=1-orient,1+orient
    old2=parameter_norm(2,0)+2*scale*parameter_norm(1,1)+scale**2*parameter_norm(0,2)
    assert lo>F('.75') and hi<F('1.25')
    central=parameter_norm(0,0,r,False)+delta
    angular=parameter_norm(0,1,r,False)+correction(0,1)/scale
    horizontal_r=r-central
    angular_J=r*r-r*(central+angular)-central*angular
    eta=d1/lo
    metric=F('4.644569e-8')+(1+F('4.644569e-8'))*(2*eta+eta**2)
    normal=2*(2*hi*d1+d1**2)/(lo**2)
    curvature=(8+(d2+normal*old2)/lo**2)/(1-eta)**2
    support=F('.349')-delta-F('1.509')*normal
    v=dict(width=h,pos_correction=delta,normalized_first_correction=d1,normalized_second_correction=d2,
           old_singular_lower=lo,old_singular_upper=hi,old_second_norm=old2,normal_difference=normal,
           metric_relative_upper=metric,principal_curvature_upper=curvature,support_lower=support,
           positive_horizontal_projection=horizontal_r,positive_angular_jacobian=angular_J)
    return {k:dict(exact=str(n),decimal=float(n)) for k,n in v.items()}
