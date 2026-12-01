"""Material-level cofactor tests for measured coherent jets or outward interval-valued input matrices."""
from fractions import Fraction as Q
import numpy as np
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import (
    material_point,level,dyad,hinge2)
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,W
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root

def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def transpose(a):return list(map(list,zip(*a,strict=True)))
def mv(a,x):return [dot(b,x) for b in a]
def mm(a,b):
    t=transpose(b)
    return [[dot(row,col) for col in t] for row in a]
def cofactor(a):
    c=transpose(a)
    return transpose([cross(c[(j+1)%3],c[(j+2)%3]) for j in range(3)])
def scale(a,v):return [[v*x for x in row] for row in a]
def plus(a,b):return [[x+y for x,y in zip(left,right,strict=True)] for left,right in zip(a,b,strict=True)]
def eigsign(n,B):
    ns=dot(n,n);tr=sum(B[i][i] for i in range(3))
    return ns*tr-dot(n,mv(B,n)),dot(n,mv(cofactor(B),n))

def invariants(J,H,ref,nu,hf,tau,lower,upper):
    # H[k][i][j] is the true i,j material Hessian of the k-th physical coordinate.
    C=cofactor(J);n=mv(C,nu);det=dot(transpose(J)[0],transpose(C)[0])
    if any(isinstance(x,Box) for x in n):
        cn2=sum(x.sq() for x in n);cn=root(cn2.clip(0.,np.inf))
    else:cn2=dot(n,n);cn=np.sqrt(cn2)
    G=mm(transpose(J),J);g0=mm(transpose(ref),ref)
    h=[[sum(n[k]*H[k][i][j] for k in range(3))-det*hf[i][j] for j in range(3)] for i in range(3)]
    return dict(immersion_squared=cn2,lower_stretch=eigsign(nu,plus(G,scale(g0,-lower))),
        upper_stretch=eigsign(nu,plus(scale(g0,upper),scale(G,-1))),
        positive_normal=eigsign(nu,plus(scale(G,cn),scale(h,-tau))),
        negative_normal=eigsign(nu,plus(scale(G,cn),scale(h,tau))))

def hull(x,y):
    a,b=float(x),float(y)
    if Q.from_float(a)>x:a=np.nextafter(a,-np.inf)
    if Q.from_float(b)<y:b=np.nextafter(b,np.inf)
    return Box(a,b)

def level_box(bounds):
    intervals=[tuple(map(dyad,b)) for b in bounds]
    nu=[];hf=[]
    for i,cut in enumerate((dyad(L)/2,dyad(W))):
        a,b=intervals[i]
        def first(z):return ((z>0)-(z<0))*hinge2(abs(z)-cut)[1]
        lo=Q(0) if a<=0<=b else min(abs(a),abs(b))
        nu.append(hull(first(a),first(b)))
        # Inside the transition the derivative of hinge'' with respect to z/sigma
        # equals 60*z^2*(1-z)^2. Hence these endpoint enclosures cover the cell.
        hf.append(hull(hinge2(lo-cut)[2],hinge2(max(abs(a),abs(b))-cut)[2]))
    a,b=intervals[2];nu.append(hull(2*a,2*b));hf.append(Box(2.))
    return nu,[[hf[i] if i==j else Box(0.) for j in range(3)] for i in range(3)]

def tensor(y):
    J=np.stack((y[0,1],y[0,2],y[1,2]),axis=1)
    H=np.empty((3,3,3))
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        H[:,i,i]=y[k,3];H[:,i,j]=y[k,4];H[:,j,i]=y[k,4];H[:,j,j]=y[k,5]
    return J,H

def measured(model,label,t,q,tau,lower=1.-1.e-6,upper=1.+1.e-6):
    _,point,point_error=material_point(tuple(label));f,nu,dd=level(point)
    M=np.zeros((3,6,3));M[:,0]=list(map(float,point))
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        M[k,1,i]=1.;M[k,2,j]=1.
    base=model.static(M);Y,_=model.physical(base,t,q);J,H=tensor(Y);ref,_=tensor(base[1])
    n=np.asarray(nu,float);hf=np.diag(np.asarray(dd,float))
    gates=invariants(J,H,ref,n,hf,tau,lower,upper)
    return dict(material_label=list(label),physical_time=1.-t,level_residual=str(f),coordinate_radius=str(point_error),
        operator_band=[lower,upper],finite_principal_and_strain_tests={k:np.asarray(v).tolist() for k,v in gates.items()},
        whole_material_box=False)
