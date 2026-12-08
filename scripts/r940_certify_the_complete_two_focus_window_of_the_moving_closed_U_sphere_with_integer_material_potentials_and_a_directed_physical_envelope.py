"""Recheck the archived U sphere potentials and the whole physical two-focus envelope in directed arithmetic."""
import json, math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
ctx.prec=128
Q=10**10
pi=arb.pi()
def aq(n,d=1):return arb(n)/d
B=aq(11,10);delta=aq(4,100);R=aq(55,100);dc=aq(1,2);L=pi*B/2+delta;C=pi*R/2+dc/2
def unitpoly(x,primitive):
    mid=float(x.mid())
    if abs(mid)<1e-15:return arb(0, '1e-13')
    if abs(mid-1)<1e-15:return (x-aq(1,2) if primitive else arb(1))+arb(0,'1e-13')
    if mid<0:return arb(0)
    if mid>1:return x-aq(1,2) if primitive else arb(1)
    return x**4*(aq(5,2)+x*(x-3)) if primitive else x**3*(10+x*(6*x-15))
def angle(x):
    if float((x-L/2).mid())<=0:return delta*unitpoly(x/delta,True)/B
    return pi/2-delta*unitpoly((L-x)/delta,True)/B
def capangle(x):return dc*unitpoly(x/dc,True)/R
def endpoints(fun,length,lipschitz,n):
    h=length/n;zero=arb(0);X=zero;Y=zero;out=[]
    for i in range(n+1):
        # Component error per subinterval of the rectangle midpoint rule for an L-Lipschitz integrand.
        err=lipschitz*i*h*h/4
        out.append((X+arb(0,err.upper()),Y+arb(0,err.upper()),fun(i*h)))
        if i<n:
            a=fun((2*i+1)*h/2);X+=h*a.cos();Y+=h*a.sin()
    return out
def iupper(z):
    v=math.ceil(float(z.upper())*Q)+3
    assert z < aq(v,Q)
    return v
def ilower(z):
    v=math.floor(float(z.lower())*Q)-3
    assert aq(v,Q)<z
    return v
def envelope():
    be=endpoints(angle,L,1/B,1024);ce=endpoints(capangle,C,1/R,1024)
    d=be[-1][0];height,b=ce[-1][:2]
    # At the two ends of the time interval the corresponding world positions,
    # at fixed segment fraction and material angle, determine every intermediate position by affine interpolation.
    peak=0
    for it in [0,1]:
        leg=R+(1-it)*aq(31,20);h=it*aq(31,10);pole=d+h/2;zp=d+leg+height
        rows=[]
        # Use the right half. From the central straight to the right cap the angle varies from zero to pi/2.
        for j in range(129):rows.append((h*j/256,arb(0),arb(0),arb(1),b))
        for x,z,a in be[::8]:rows.append((h/2+x,z,-a.sin(),a.cos(),b))
        for j in range(129):rows.append((pole,d+leg*j/128,arb(-1),arb(0),b))
        for x,z,_ in ce[::8]:rows.append((pole,d+leg+x,arb(-1),arb(0),b-z))
        for x,z,nx,nz,rad in rows:
            r1=x-pole;r2=x+pole;dz=z-zp
            A1=r1*r1+dz*dz+rad*rad;A2=r2*r2+dz*dz+rad*rad
            B1=2*rad*(r1*nx+dz*nz);B2=2*rad*(r2*nx+dz*nz)
            for j in range(64):
                lo=aq(j-32,32);hi=lo+aq(1,32)
                s1=max(iupper(A1+B1*lo),iupper(A1+B1*hi),0)
                s2=max(iupper(A2+B2*lo),iupper(A2+B2*hi),0)
                # Ceiling of sqrt(x/Q) in units 1/Q.
                v=math.isqrt(Q*s1)+math.isqrt(Q*s2)+2;peak=max(v,peak)
    # One half spatial station spacing on each segment, both chord distances, unit-speed walk along a fixed angle.
    # Tube axial speed <=1+b/B<1.52, cap meridian speed=1.
    margin=max(iupper(aq(152,100)*L/128),iupper(aq(152,100)*aq(21,10)/128),iupper(C/128),iupper(aq(31,10)/256))
    assert peak+margin<95*Q//10,(peak,margin)
    return dict(angular_axial_nodes_upper_Q=peak,continuous_spatial_margin_Q=margin,continuous_bound_Q=peak+margin)
def exact_mesh(j,cols):
    la=R+aq(31,20)*(1-aq(j+1,12));lm=aq(31,10)*j/12
    ns,nb=(12,16) if cols==21 else (18,24)
    pos=[arb(0)];blocks=[]
    for leng,n,elbow in [(la,ns,0),(L,nb,1),(lm,ns,0),(L,nb,1),(la,ns,0)]:
        if float(leng.mid())==0:continue
        local=[leng*k/n for k in range(n+1)]
        if elbow:local+= [delta/2,delta,L-delta,L-delta/2]
        local=sorted(local,key=lambda z:float(z.mid()));base=pos[-1]
        for a,b in zip(local[:-1],local[1:]):
            ds=b-a
            if abs(float(ds.mid()))<1e-13:continue
            if elbow:
                vals=[unitpoly(x/delta,False)*unitpoly((L-x)/delta,False)/B for x in [a,b]]
                kl=max(0,min(ilower(v) for v in vals));ku=max(iupper(v) for v in vals)
            else:kl=ku=0
            blocks.append((ilower(ds),kl,ku));pos.append(base+b)
    return pos,blocks
def verify(j,path):
    data=np.load(path);V=data['phi'].astype(np.int64);N,n=V.shape;P,blocks=exact_mesh(j,n)
    assert N==len(P) and np.all(V[0]==V[0,0]) and np.all(V[-1]==V[-1,0])
    # Establish the physical material labels of the frozen vertex data.
    assert max(abs(float(x.mid())-y) for x,y in zip(P,data['axis']))<2e-10
    dv=F(ilower(pi/(n-1)),Q)*F(55,100);mx=F(0)
    for k in range(n-1):
        cu=F(iupper((pi*k/(n-1)).cos()),Q)
        for i,(ds,kl,ku) in enumerate(blocks):
            m=1-max(F(55,100)*F(kl,Q)*cu,F(57,100)*F(ku,Q)*cu)
            dx=F(ds,Q)*m
            a,b,c,d=map(int,(V[i,k],V[i+1,k],V[i,k+1],V[i+1,k+1]))
            for gx,gy in [(b-a,d-b),(d-c,c-a)]:
                norm=(F(gx,10**8)/dx)**2+(F(gy,10**8)/dv)**2
                mx=max(mx,norm)
    ell=F(1003,1000)
    assert mx<ell*ell
    val=max(int(V[i,-1])+int(V[N-1-i,-1])-2*int(V[0,0]) for i in range(N))
    low=F(2*ilower(C),Q)+F(val,10**8)/ell
    assert low>F(967,100), (j,float(low))
    return dict(interval=j,triangles=2*(N-1)*(n-1),max_gradient_squared_upper=float(mx)+1e-12,lower_num=low.numerator,lower_den=low.denominator)
def main():
    result=Path('result');result.mkdir(exist_ok=True)
    rows=[verify(j,next(Path('frozen').rglob('material-calibration-%02d.npz'%j))) for j in range(12)]
    out=dict(scale=Q,upper=envelope(),twelve_independent_potentials=rows)
    print('directed_two_focus',json.dumps(out),flush=True)
    (result/'all-continuous-phase-directed-distance-windows.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':main()
