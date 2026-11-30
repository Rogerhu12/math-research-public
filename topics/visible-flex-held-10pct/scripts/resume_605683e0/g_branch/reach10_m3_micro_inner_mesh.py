"""Evaluate material rings of the exact R146 finite Fourier field. Only the deep axisymmetric height uses an enclosure midpoint."""
from fractions import Fraction as Q
import math
from pathlib import Path
import sys
import numpy as np
import reach10_m3_native_dn as dn

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'q20'))
from threefold_micro_connector import Connector,R,W

TENSOR='5ae2908e826c9d157629ba2d77c44913ea5f68f4dba09128900b05398f62bd9b'
BACKGROUND='991f0a18b2082d19fcd7d32fc93579e8b805e4ded08fe5a472d91c533ee40745'


def background_integral(connector,rr,rb,limits):
    ro=connector.ro;ri=ro*connector.alpha
    def outer_primitive(r):
        x=r/R
        return W*R*(15*x*x/2-6*x**4+5*x**6/3)
    if rr>=ro:return (outer_primitive(rb)-outer_primitive(rr),)*2
    total=outer_primitive(rb)-outer_primitive(ro)
    # Exactly integrate each polynomial in physical radius: w=ro*Bernstein(k).
    for a,b,co,_ in connector.cells:
        l=max(rr,ro*a);u=ro*b
        if l>=u:continue
        L=ro*(b-a);x=(l-ro*a)/L;n=len(co);v=[Q(0)]
        for c in co:v.append(v[-1]+c/n)
        phase=sum(math.comb(n,i)*(1-x)**(n-i)*x**i*z for i,z in enumerate(v))
        total+=L*ro*(v[-1]-phase)
    if rr>=ri:return total,total
    rstar=connector.h*(Q(.3)-Q(.25))
    if rr<=rstar:return total+limits[0],total+limits[1]
    # Only evaluated in the microscopic original oscillatory layers: 0<=w<=wmax.
    low=max(Q(0),limits[0]-(rr-rstar)*Q('0.0000001608021'))
    high=min(limits[1],(ri-rr)*Q('0.0000001608021'))
    if not 0<=low<=high:raise ValueError('Inconsistent microscopic background height enclosure')
    return total+low,total+high


def material_rings(archive,bg,raw_collar):
    tensor=dn.unique(archive,'inner-cartesian-tensor.npz');b=dn.unique(bg,'actual-background.json')
    integrals=dn.unique(bg,'physical-integrals.json');bs=dn.read(b)
    if (dn.hashfile(tensor)!=TENSOR or dn.hashfile(b)!=BACKGROUND or bs['integrals_sha256']!=dn.hashfile(integrals)
            or bs['whole_scaled_w_upper']>1.608021e-7):raise ValueError('Different true whole microscopic tensor or reference metric')
    with np.load(tensor,allow_pickle=False) as d:
        grid,C,H,p,m=[d[k].copy() for k in ('r','C','H','mean','m')]
    with np.load(raw_collar,allow_pickle=False) as d:
        mean=Q(float(d['coefficients'][0,0,0,2].real))
        if grid[-1]!=d['r'][0]:raise ValueError('Different mean height anchor')
    con=Connector(ro=Q(.000003));height=dn.read(integrals)['exact_background_height']
    deep=tuple(Q(height[key])*con.vertical_factor*con.h**2 for key in ('lower_exact','upper_exact'))
    if not 0<=deep[0]<=deep[1]<Q('4.825e-14'):raise ValueError('Wrong scaled native background height')
    mr=[mean]*len(grid);y=[Q(float(v)) for v in p[0]];d=[Q(float(v)) for v in p[1]]
    for j in range(len(grid)-2,-1,-1):
        h=Q(grid[j+1])-Q(grid[j])
        mr[j]=mr[j+1]-h*(y[j]+y[j+1])/2-h*h*(d[j]-d[j+1])/12
    rb=Q(grid[-1])
    def zmid(r,mu):
        a,b0=background_integral(con,Q(float(r)),rb,deep)
        return float(mu-(a+b0)/2),float((b0-a)/2)
    center,center_error=zmid(0.,mr[0])
    # Use genuine stored material knots including both ends of the last repaired
    # span. That span is drawn from its endpoints; its exact exterior endpoint is
    # emitted by the separate matched full-Fourier collar.
    sel=np.unique(np.r_[0,np.linspace(0,len(grid)-2,155,dtype=int),len(grid)-2])
    rad=grid[sel];zz=[];err=center_error
    for i in sel:
        v,e=zmid(grid[i],mr[i]);zz.append(v);err=max(err,e)
    th=np.arange(256)*2*np.pi/768;e=np.exp(1j*th)
    xy=(rad[:,None]+C[0,sel]@np.exp(1j*m[:,None]*th))*e
    Z=np.asarray(zz)[:,None]+H[0,sel]@np.cos(np.arange(1,H.shape[-1]+1)[:,None]*3*th)
    wedge=np.stack((xy.real,xy.imag,Z),axis=-1)
    # Sample additional strictly rotational material rings through the short
    # true axisymmetric transition immediately above the conservative flat part.
    rlo=np.linspace(4.99e-8,grid[0],6)[1:-1]
    Z0=[]
    for v in rlo:
        zz0,e0=zmid(v,mr[0]);Z0.append(zz0);err=max(err,e0)
    L=np.broadcast_to(rlo[:,None]*e,(len(rlo),256))
    add=np.stack((L.real,L.imag,np.broadcast_to(np.array(Z0)[:,None],L.shape)),axis=-1)
    return (np.r_[rlo,rad],np.concatenate((add,wedge)),center),dict(tensor_sha=TENSOR,background_sha=BACKGROUND,
        exact_mean_anchor=str(mean),local_pole_height_approx=center,local_pole_height_error=center_error,
        microscopic_background_height_evaluation_error=err,vertex_radii_from_actual_hermite_knots=True)
