"""Continuum self-boundary distance controls on the same deep mixed-curvature sphere."""
import json,sys
import numpy as np
from flint import arb as A
from pathlib import Path
import base
import deep
from deep import rat,box,sq,norm,dot,parms,up,neg,spin
O=A(0);I=A(1);Q=rat(27,500);R=rat(93,200);rho=rat(464,1000);S=rat(23,25);E=rat(3,50);M=10**8
def lower(v):
    n=int(np.floor(float(v.lower())*M))-2
    if not rat(n,M)<v:raise ArithmeticError('integer lower proposal')
    return n
def upper(v):
    n=int(np.ceil(float(v.upper())*M))+2
    if not rat(n,M)>v:raise ArithmeticError('integer upper proposal')
    return n
def section(s,v,_):
    x2,y2,fx,fy,fz,nx,ny,nz,d=base.cap(O,Q**2*s,v)
    l,m,h,cz,b=parms(O);nh=(x2*sq(nx)+y2*sq(ny)).nonnegative_part().sqrt()
    sup=x2*fx*nx+y2*fy*ny+(fz-cz)*nz-R
    for r,z in [(rat(173,100)*rat(81,100),-rat(220,100)),(I,-rat(165,100))]:
        if not sup-r*nh-(z-cz)*nz>rat(1,40):return False
    return True
def curve_turn():
    q=Q;l,m,h,cz,b=parms(O);C=l+1/l
    for j in range(256):
        u=A.pi()*2*box(rat(j,256),rat(j+1,256));c=u.cos();s=u.sin()
        xi=[q*c,q*s];v=[-q*s,q*c];w=[-q*c,-q*s];T=[l,1/l]
        z=sum(T[k]*sq(xi[k]) for k in (0,1));z1=2*sum(T[k]*xi[k]*v[k] for k in (0,1))
        z2=2*sum(T[k]*(sq(v[k])+xi[k]*w[k]) for k in (0,1))
        e=1-q*q/3
        a=[32*((e-2*z*T[k]/3)*v[k]-2*z1*T[k]*xi[k]/3) for k in (0,1)]
        b2=[32*((e-2*z*T[k]/3)*w[k]-4*z1*T[k]*v[k]/3-2*z2*T[k]*xi[k]/3) for k in (0,1)]
        if not a[0]*b2[1]-a[1]*b2[0]>rat(3,2):raise ValueError('projected disk curvature',j)
def dispatch_sections():
    curve_turn()
    l,m,h,cz,b=parms(O)
    for r,z in [(rat(173,100)*rat(81,100),-rat(220,100)),(I,-rat(165,100))]:
        if not(r*r+(z-cz)**2<b*b and z>-h+S*E*m+R):raise ValueError('plane slice')
    if not (sq(rat(19,100)*rat(173,100))+rat(1,5)**2<R**2):raise ValueError('physical disk offsets')
    return dict(support_boxes=deep.split2(section),curvature_boxes=256,upper_projection_radius=1.73,
                upper_barrier_z=-2.40,lower_projection_radius=1,lower_barrier_z=-1.65)
def sites(which):
    if which=='upper':
        n=2048
        pos=[up(O,Q**2,2*A.pi()*rat(i,n))[0] for i in range(n)]
        return pos,None
    n=1024;pos=[];material=[]
    for j in range(n):
        side,k=divmod(j,256);f=rat(2*k,256)-1;u=rat(18,25);v=rat(3,4)
        x,y=[(u*f,-v),(u,v*f),(-u*f,v),(-u,-v*f)][side]
        # All vertices of the projected lower rectangle are axis-aligned
        # before the one initial rotation. High-order point values give a
        # convenient independent lower check for every planar boundary edge.
        pos.append(neg(O,x,y,1024)[0]);material.append((x,y))
    return pos,material
def same(which):
    p,xy=sites(which);n=len(p)
    path=np.zeros(n+1,dtype=np.int64);zz=np.zeros(n,dtype=np.int64)
    for i,a in enumerate(p):
        b=p[(i+1)%n];path[i+1]=path[i]+lower(norm([x-y for x,y in zip(a[:2],b[:2])]))
        zz[i]=round(float(a[2].mid())*M)
        if not abs(a[2]-rat(int(zz[i]),M))<rat(1,M):raise ValueError('z rounding')
    if which=='upper':
        cap=lambda k:64*Q*(A.pi()*rat(k,n)).sin()*(1-Q**2*(2+(2*A.pi()*rat(k,n)).cos())/3)
        U=np.array([upper(cap(k)) for k in range(n)],dtype=np.int64)
        dl=upper(32*Q*(1-Q**2)*A.pi()/n)
    else:
        # Coordinates are exact multiples of 1/6400 (or use an enclosing
        # coordinate scaled by 10^8); subtracting two endpoints costs 2 units.
        mxy=np.array([[round(float(v.mid())*M) for v in row] for row in xy],dtype=np.int64)
        if any(not abs(v-rat(int(mxy[i,k]),M))<rat(1,M) for i,row in enumerate(xy) for k,v in enumerate(row)):raise ValueError('material rounding')
        dl=upper(S*rat(3,4)/256)
    inj=lower(A.pi()*rho);far=0;near=0;minimum=10;label=None
    for i in range(n):
        js=np.arange(i,n);j=js-i
        if which=='upper':control=U[j]
        else:
            dx=np.abs(mxy[js]-mxy[i])+2
            # Fixed outward factor 0.922 exceeds S sqrt(1+e²). A standard
            # scaled root is bounded by verifying the resulting integer square.
            sqr=np.sum(dx*dx,axis=1);root=np.ceil(np.sqrt(sqr)).astype(np.int64)+1
            if np.any(root*root<sqr):raise ValueError('integer planar norm')
            control=(922*root+999)//1000
        close=control+2*dl<inj;near+=int(close.sum());far+=int((~close).sum())
        if np.all(close):continue
        J=js[~close];arc=path[J]-path[i];arc=np.minimum(arc,path[-1]-arc)
        dz=np.maximum(np.abs(zz[J]-zz[i])-2,0);lhs=arc*arc+dz*dz
        need=control[~close]+4*dl;eps=int(M//2000)
        if np.any(lhs<=(need+eps)**2):
            s=int(np.argmin(lhs-(need+eps)**2));raise ValueError((which,i,int(J[s]),int(lhs[s]),int(need[s])))
        zzgap=np.sqrt(lhs)/M-need/M;k=int(np.argmin(zzgap))
        if zzgap[k]<minimum:minimum=float(zzgap[k]);label=(i,int(J[k]))
    return dict(boundary=which,number_of_material_stations=n,near_pairs=near,far_pairs=far,minimum_certified_far_surplus=.0005,
                minimum_at_sample_after_continuous_prices=minimum,worst_labels=label,one_endpoint_arc_upper=dl/M)
def main():
    which=sys.argv[1];row=dispatch_sections() if which=='sections' else same(which)
    print(json.dumps(row,indent=2));out=Path('whole');out.mkdir(exist_ok=True)
    (out/('self-distance-'+which+'.json')).write_text(json.dumps(row,indent=2))
if __name__=='__main__':main()
