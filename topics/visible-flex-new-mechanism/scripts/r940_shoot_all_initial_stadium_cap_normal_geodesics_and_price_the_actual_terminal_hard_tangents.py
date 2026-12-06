"""Recover an entire initial metric foot map from saved real six-jets.

Chart order is (y,s). The ODE is integrated once per grid, from the top
product collar to the known negative-curvature hard rim. The two endpoint
prices use the original material labels and the actual shifted terminal hard
frame. This is a converged numerical evaluation of the separately proved
global return map.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.interpolate import CubicSpline

SEAMS=np.array([.30,.34,.94,.98,1.22,1.34])

def format_grid(path):
    with np.load(path) as z:y=z['y'];s=z['s'];jj=z['jets']
    # Use one common copy of each repeated C2 interface. Never interpolate
    # Christoffel derivatives across a piecewise-clock third-derivative seam.
    ind=np.flatnonzero((np.r_[True,np.diff(y)>1.e-7]) & (y>=.30-1.e-8) & (y<=1.34+1.e-8))
    y=y[ind].copy()
    for q in SEAMS:
        i=np.argmin(abs(y-q))
        if abs(y[i]-q)>2.e-7:raise ValueError(('missing interface',q,y[i]))
        y[i]=q
    data=np.empty((len(y),len(s),9))
    for i,idx in enumerate(ind):
        x=jj[idx];A=x[:,1];B=x[:,2]
        E=np.einsum('ij,ij->i',A,A);F=np.einsum('ij,ij->i',A,B);G=np.einsum('ij,ij->i',B,B)
        det=E*G-F*F
        if det.min()<=0:raise ValueError('reference lost rank')
        data[i,:,:3]=np.stack((E,F,G),axis=1)
        for k in range(3):
            h=x[:,3+k];h1=np.einsum('ij,ij->i',A,h);h2=np.einsum('ij,ij->i',B,h)
            data[i,:,3+k]=(G*h1-F*h2)/det
            data[i,:,6+k]=(E*h2-F*h1)/det
    return y,s,data

def polar(a,u,L):
    n=len(a);v=np.remainder(u,L)*(n/L);j=np.floor(v).astype(int);w=(v-j)[:,None]
    l=a[(j-1)%n];c=a[j%n];r=a[(j+1)%n];rr=a[(j+2)%n]
    k1=(r-l)*.5;k2=l-2.5*c+2*r-.5*rr;k3=.5*(rr-l)+1.5*(c-r)
    val=c+w*(k1+w*(k2+w*k3))
    ds=(k1+w*(2*k2+3*w*k3))*(n/L)
    return val,ds

def shoot(y,s,all_data,nshoot,skip,grid_factor):
    L=len(s)*(s[1]-s[0])
    labels=np.arange(nshoot)*L/nshoot
    # Columns are s,p=ds/dy, elapsed length, ds/dlabel, dp/dlabel.
    U=np.zeros((nshoot,5));U[:,0]=labels;U[:,3]=1.
    for lo,hi in list(zip(SEAMS[:-1],SEAMS[1:]))[::-1]:
        iy=np.flatnonzero((y>=lo)&(y<=hi))
        use=np.unique(np.r_[iy[::skip],iy[-1]])
        rows=all_data[use,::skip];yy=y[use]
        spl=CubicSpline(yy,rows,axis=0)
        def rhs(t,z):
            a,du=polar(spl(t),z[:,0],L)
            p=z[:,1];k=z[:,3];h=z[:,4]
            gg=p[:,None]*a[:,3:6]-a[:,6:9]
            gp=p[:,None]*du[:,3:6]-du[:,6:9]
            f=gg[:,0]+2*p*gg[:,1]+p*p*gg[:,2]
            fs=gp[:,0]+2*p*gp[:,1]+p*p*gp[:,2]
            fp=a[:,3]+2*p*a[:,4]+p*p*a[:,5]+2*gg[:,1]+2*p*gg[:,2]
            l=np.sqrt(a[:,0]+2*p*a[:,1]+p*p*a[:,2])
            return np.stack((p,f,-l,h,fs*k+fp*h),axis=1)
        for i in range(len(yy)-1,0,-1):
            steps=max(grid_factor,int(np.ceil((yy[i]-yy[i-1])/(.004*skip))))
            dt=(yy[i-1]-yy[i])/steps
            for j in range(steps):
                t=yy[i]+dt*j
                a=rhs(t,U);b=rhs(t+dt/2,U+dt*a/2)
                c=rhs(t+dt/2,U+dt*b/2);d=rhs(t+dt,U+dt*c)
                U+=dt*(a+2*b+2*c+d)/6
    return labels,U,L

def norm(v):return np.linalg.norm(v,axis=-1)
def unit(v):return v/norm(v)[:,None]

def main(args):
    yy,ss,data=format_grid(args.reference)
    s0,c,L=shoot(yy,ss,data,512,2,1)
    s1,f,L=shoot(yy,ss,data,1024,1,2)
    diff=np.max(abs(f[::2]-c),axis=0)
    with np.load(args.current) as z:
        st=z['s'];jet=z['six'][0];normal=z['N'][0]
    P=polar(jet[:,0],f[:,0],L)[0];dy=polar(jet[:,1],f[:,0],L)[0];ds=polar(jet[:,2],f[:,0],L)[0]
    T=unit(dy+f[:,1,None]*ds)
    N=unit(polar(normal,f[:,0],L)[0])
    A=polar(data[0,:,:3],f[:,0],L)[0]
    invspeed=1/np.sqrt(A[:,0]+2*f[:,1]*A[:,1]+f[:,1]**2*A[:,2])
    r=.946345;xi=np.sqrt((1-1e-6)/(1+1e-6));length=f[:,2]
    def angle(a):
        bmax=length/xi;cmin=xi*(a+length)
        sh=(np.cosh((a+bmax)/r)-np.cosh(cmin/r))/(2*np.sinh(a/r)*np.sinh(xi*length/r))
        return 2*np.arcsin(np.sqrt(np.maximum(0,sh)))
    ah=angle(.15);ap=angle(.10);bb=length/xi
    center=P+length[:,None]*T
    err=4*r*(1-np.cos(bb/(2*r)))+2*bb*np.sin(ah/2)+bb-length
    args.out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(args.out/'entire-initial-cap-normal-foot-map-and-terminal-rays.npz',
        upper_s=s1,hard_s=f[:,0]%L,hard_s_lift=f[:,0],ds_dy=f[:,1],U=length,
        jac=f[:,3],slope_jac=f[:,4],hard_out_dy=invspeed,terminal_hard_position=P,
        terminal_hard_normal=N,terminal_hard_forward=T,terminal_receiver_ball_center=center,
        terminal_receiver_ball_radius=err,hard_hinge_angle=ah,cap_hinge_angle=ap,
        coarse_s=s0,coarse_state=c,fine_state=f,period=L)
    out=dict(grid=[len(yy),len(ss)],shoot=[len(c),len(f)],period=L,
        U=[min(length),max(length)],hard_dy=[min(invspeed),max(invspeed)],
        foot_derivative=[min(f[:,3]),max(f[:,3])],max_label_drift=max(abs(f[:,0]-s1)),
        max_hard_angle=max(ah),max_cap_angle=max(ap),max_position_radius=max(err),
        forward_refinements=diff.tolist(),axes=[f[i,:].tolist() for i in [0,256,512,768]])
    print('ACTUAL_WHOLE_GEODESIC_FOOT',json.dumps(out))
    (args.out/'actual-foot-summary.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--reference',type=Path,required=True);pa.add_argument('--current',type=Path,required=True)
    pa.add_argument('--out',type=Path,required=True);main(pa.parse_args())
