"""Continuous initial-value enclosures for the pointwise R518 body integral.

Each output angle represents a full interval in the Mobius coordinate. The
backward characteristic is enclosed from that whole interval to the turn.
The small auxiliary scalar shift has its full locked range.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,ballstack,dot_matrix,root_table
from r508_material_inner import J,pol
from root_density_derivatives import diff

T0=.00002
CWIDTH=8.960e-11

def directed_hull(x):
    a,b=x.hull()
    return np.nextafter(a,-np.inf),np.nextafter(b,np.inf)

def angular_matrix(coefficients,order,grid,cs,N,rad):
    n=np.arange(len(coefficients[0].c));ix=(n[:,None]*grid[None,:])%N
    tr=cs[order%2]
    a=tr.c[ix]; b=tr.r[ix]+np.minimum(2.,rad*n[:,None])*(1+1e-13)+1e-299
    return dot_matrix(ballstack(coefficients),Ball(a,b))

def eval_jets(i,Z,mat,t,root,eps,side):
    h=Ball(Z.times[i+1])-Ball(Z.times[i])
    tau=t*eps+root;d=tau-Z.times[i]; x=d/h
    if np.min(x.a[0].c-x.a[0].r)<0 or np.max(x.a[0].c+x.a[0].r)>1:
        raise ValueError("root neighborhood crosses a scalar panel")
    width=Ball(6.)-Ball(5.05);out=[]
    for col in mat:
        cf=[col.at(j+2) for j in range(6)]
        P=pol([b/(j+1) for j,b in enumerate(cf)],x)*d+col.at(1)
        V=(pol([b/((j+1)*(j+2)) for j,b in enumerate(cf)],x)*d+col.at(1))*d+col.at(0)
        if side:
            V=V+((tau-6.)*width/140+(width*width)/280)*col.at(8)-(width*width)*col.at(9)/2520
            P=P+width*col.at(8)/140
        out.append((V,P,pol(cf,x)))
    return out

def projected(rootrow,trace,Z,side,grid,N,cs,rad,interval,perturb=None,details=False):
    eps=1-2*side
    t=J(Ball.endpoints(*interval),1.)
    root=Ball.endpoints(*rootrow['root'])
    i,cf=trace
    vals=[angular_matrix(field,order,grid,cs,N,rad) for order,field in enumerate(cf)]
    vpq=eval_jets(i,Z,vals,t,root,eps,side)
    if perturb is not None:
        vpq=perturb(vpq)
    inc=lambda a: J(*[Ball.endpoints(*z) for z in rootrow[a]])
    raw=[Ball.endpoints(*z) for z in rootrow['kap']]
    w,u,k=inc('w'),inc('u'),inc('k')
    kap=J(*raw[:3]); kp=J(raw[1],2*raw[2],3*raw[3])
    (v,p,q),(va,pa,qa),(vaa,paa,_),(vaaa,_,_)=vpq
    W=2*(v+Ball(0.,CWIDTH))-(p*p+va*va)/(w*w)
    C=(vaa+u*p)/(w*w)-1;M=(pa-u*va)/(w*w);S=(q-u*p)/(w*w)-1
    Ca=(vaaa+u*pa)/(w*w);Ma=(paa-u*vaa)/(w*w);Sa=(qa-u*pa)/(w*w)
    det=S*C-M*M;det_a=Sa*C+S*Ca-2*M*Ma
    Wa=-2*(p*M+va*C)
    U=p*det/(C*W); U_a=(pa*det+p*det_a)/(C*W)-U*(Ca/C+Wa/W)
    m=eps*(u*S/C+U-p*k/(w*w*C)); g=2*U-u
    rt=kap.sqrt();a=rt.recip()/32;h=eps*g+kp/(2*kap)
    F=det-k*W/(w*w)
    P=-(w*w)*(2*k*W/(w*w)+3*F)/(C*W*rt*2)
    qi=W.sqrt()/((-C)*w)
    L=rt*(Wa/W)*(Wa/W)*qi*qi/8
    # k=0 at the true endpoint. These individual root quantities are
    # enclosed on a box containing that point and the characteristic tube.
    f0=-2*a/3;d1=a*(4*eps*g+1.5*kp/kap)
    m0=eps*(u*S/C+U)
    ma0=eps*(u*(Sa/C-S*Ca/(C*C))+U_a)
    f1=2*(m0*f0-d1); f1a=2*(ma0*f0-8*eps*a*U_a)
    speed0=(-M/C).a[0]; sp=Ball.endpoints(0.,np.nextafter(np.sqrt(interval[1]),np.inf))*rt.a[0]*qi.a[0]
    b=eps*(speed0-sp)
    ah=a*h
    # Common derivative hulls; a.a[2] is one half of a''.
    G=2*(a.a[2]+4*ah.a[1]+4*(a*h*h).a[0]-P.a[0]-(t*L).a[0]
         -f0.a[0]*m.a[1]-b*f1a.a[0]-m.a[0]*f1.a[0])
    if details:
        return G,b,m.a[0],f1.a[0],f1a.a[0]
    return G,b,m.a[0]

def trace_coefficients(Z,root):
    i=int(np.searchsorted(Z.times,root.c))-1
    v,p,h,acc=Z.data(i); base=[v,p,*acc,Z.ca,Z.cb];cf=[base]
    for order in range(3):
        cf.append([diff(z,order%2==1) for z in cf[-1]])
    return i,cf

def root_only(row,side):
    # Strict decimal enclosures from the Q160 physical root/mean receipts.
    # Each literal has an extra ulp of outward rounding below.
    w,u,kc=(
      ((1.0019709582258165,1.0019709582258178),
       (.0446682938080739,.0446682938080740),
       [(-20.53739404097074,-20.53739404097071),(115.57079941707238,115.57079941707245),
        (.9245616998883408,.9245616998883415),(100.83834806894280,100.83834806894292)]),
      ((1.5927925183504471,1.5927925183504536),
       (.3895506599545687,.3895506599545690),
       [(2.273511263543080,2.273511263543084),(47.85963066403657,47.85963066403661),
        (0.,0.),(0.,0.)]))[side]
    BallE=lambda a:Ball.endpoints(np.nextafter(a[0],-np.inf),np.nextafter(a[1],np.inf))
    eps=1-2*side;W,U=BallE(w),BallE(u);K=[BallE(a) for a in kc]
    H=lambda arr:[[float(x) for x in directed_hull(a)] for a in arr]
    return dict(root=row['root'],w=H([W,eps*W*U,W*U*U*.5]),
                u=H([U,Ball(0.),-K[0]*.5]),k=H([Ball(0.),eps*K[0],K[1]]),
                kap=H([-(eps**(n+1))*c for n,c in enumerate(K)]))

def bound(Z,row,side,N=8192):
    cs=root_table(N);root=Ball.endpoints(*row['root'])
    trace=trace_coefficients(Z,root)
    # The Mobius derivative dy/dtheta is less than 7.53. Verify
    # the assumed speed on the actual tube before using it.
    gain=7.53;speed_limit=4.
    width=np.nextafter(np.pi/N+gain*speed_limit*T0+1e-14,np.inf)
    start=np.nextafter(np.pi/N+1e-14,np.inf)
    err=0.;maxm=0.;maxb=0.;Gsize=0.
    for j in range(0,N,128):
        cell=np.arange(j,min(N,j+128))
        G,b,m=projected(row,trace,Z,side,cell,N,cs,width,(0.,T0))
        G0,_,_=projected(root_only(row,side),trace,Z,side,cell,N,cs,start,(0.,0.))
        M=float(np.max(m.mag()));B=float(np.max(b.mag()))
        if B>=speed_limit:raise ValueError("increase and verify the characteristic tube")
        # exp(M*T0)-1 <= (M*T0)/(1-M*T0).
        z=M*T0*(1+1e-13)
        if z>=1:raise ValueError("mass enclosure")
        e=np.max((G-G0).mag())+z/(1-z)*np.max(G.mag())
        err=max(err,float(e*np.sqrt(T0))*(1+1e-13)+1e-295)
        maxm=max(maxm,M);maxb=max(maxb,B);Gsize=max(Gsize,float(np.max(G.mag())))
    return dict(N=N,T0=T0,side=side,maxSpeed=maxb,maxMass=maxm,maxSource=Gsize,
                errorInBMinusSqrtT0G0=err)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path)
    p.add_argument('--nodes',type=int,default=8192);a=p.parse_args()
    Z=Scalar(a.input/'meta.json',a.input/'jets.bin')
    roots=json.loads((a.input/'roots.json').read_text())
    print(json.dumps([bound(Z,r,i,a.nodes) for i,r in enumerate(roots)],indent=2))
