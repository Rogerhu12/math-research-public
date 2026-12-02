"""Differentiate the one frozen angular mean metric and compare physical II on actual fields."""
import argparse
import numpy as np
from monotone_closed import physical_spline,PARS,waves,J,profile
from monotone_fixed import FixedChart,Grid,gate,EXPECTED,Q
from monotone_refine import raise_space,row_state


def jets(y):
    B,d,k=PARS
    u=2*np.pi*(y if y<=.5 else y-.5)
    sn,cs=np.sin(u),np.cos(u)
    ph,ell,v=profile(y,PARS)
    acc=6*np.pi*(1-2*y)
    factor=1.
    logd=0.
    if y<=.5:
        factor=np.exp(sn*sn*(B+cs*cs))
        logd=4*np.pi*sn*cs*(B+cs*cs-sn*sn)
    else:
        acc+=(2*np.pi)**2*(d*(6*sn*cs*cs-3*sn**3)+k*(6*sn*cs**3-10*sn**3*cs))
    ellp=.1*v*acc*factor/np.hypot(v,.5)+ell*logd
    return ph,ell,v,ellp


def metric_jet(field,y):
    u=field.u
    r,z=field.rz(y)
    ph,ell,pp,ellp=jets(y)
    rp=ell*np.sin(ph)
    rpp=ellp*np.sin(ph)+ell*np.cos(ph)*pp
    zpp=ellp*np.cos(ph)-ell*np.sin(ph)*pp
    w,wp=gate(y)
    t=np.clip((y-.32)/.14,0,1)
    wpp=60*t*(1-t)*(1-2*t)/.14**2
    if w==0:
        return ell**2,2*ell*ellp,r,rp,rpp
    from monotone_closed import shell_row
    x,xy,xu,xyy,xyu,xuu=shell_row(field.sp,PARS,Q,y,u,r,z,field.win)
    # Replace the mean-shell scalar speed derivative by its analytic value.
    approx=(profile(y+1e-7,PARS)[1]-profile(y-1e-7,PARS)[1])/2e-7
    xyy+=np.array([(ellp-approx)*np.sin(ph),0,(ellp-approx)*np.cos(ph)])
    cf2=field.sp(y,nu=2)*np.array([Q]*3+[Q*Q]*3)
    yy=waves(cf2,u,0)+[rpp,0,zpp]
    cut=np.clip(y/.4,0,1)
    d2=-60*cut*(1-cut)*(1-2*cut)/.16
    xyyu=waves(cf2,u,1)+J(yy)+d2*field.win[1]
    dot=lambda a,b:np.sum(a*b,axis=1)
    v=np.linalg.norm(xu,axis=1)
    vp=dot(xu,xyu)/v
    vpp=(dot(xyu,xyu)+dot(xu,xyyu)-vp**2)/v
    sequence=np.column_stack((v,vp,vpp))
    a,ap,app=sequence.mean(axis=0)
    hats=np.fft.rfft(sequence,axis=0)/field.n
    hats[0]=0
    hats[1:]/=(1j*field.k[1:,None])
    primitive=np.fft.irfft(hats*field.n,n=field.n,axis=0)
    primitive-=primitive[0].copy()
    S,Sp,Spp=(primitive+u[:,None]*[a,ap,app]).T
    U=S/a
    Uy=(Sp-ap*U)/a
    K=(Sp-ap*U)/v
    Kp=(Spp-app*U-ap*Uy-K*vp)/v
    A=xy-K[:,None]*xu
    Ay=xyy-Kp[:,None]*xu-K[:,None]*xyu
    Eo=np.mean(dot(A,A)*v)/a
    Eop=np.mean(2*dot(A,Ay)*v+dot(A,A)*vp)/a-Eo*ap/a
    E=(1-w)*ell**2+w*Eo
    Ep=(1-w)*2*ell*ellp+w*Eop+wp*(Eo-ell**2)
    G=(1-w)*r*r+w*a*a
    Gp=(1-w)*2*r*rp+2*w*a*ap+wp*(a*a-r*r)
    Gpp=2*(1-w)*(rp**2+r*rpp)+2*w*(ap**2+a*app)+4*wp*(a*ap-r*rp)+wpp*(a*a-r*r)
    rad=np.sqrt(G)
    radp=Gp/(2*rad)
    return E,Ep,rad,radp,(Gpp/2-radp**2)/rad


def curv(field,y):
    E,Ep,a,ap,app=metric_jet(field,y)
    return -app/(a*E)+ap*Ep/(2*a*E**2)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--meridian',type=int,default=601)
    p.add_argument('--angular',type=int,default=83)
    a=p.parse_args()
    ar=np.load(a.start);m=int(ar['modes'])
    spans=len(np.unique(ar['knots']))-1
    sp,_=physical_spline(PARS,output=True)
    b,ctrl=raise_space(a.start,spans,m)
    f=FixedChart(sp,768)
    grid=Grid(f,b,spans,m,9,a.angular,.317,.731)
    ys=np.unique(np.r_[(np.arange(a.meridian)+.231)/a.meridian,.5,.759765625,.875,
                       np.arange(.755,.766,.00025),np.arange(.496,.504,.00025)])
    u=grid.u
    w=f.window(u)
    eva=np.exp(1j*u[:,None]*f.k[None,:])
    eva[:,1:-1]*=2
    grid.y=ys
    grid.rad=[b(ys,nu=j)[:,3:-3] for j in range(3)]
    grid.data=[f.reference(y,u,w,eva) for y in ys]
    conflict=[]
    kgerr=[]
    for i,y in enumerate(ys):
        kg=curv(f,y)
        z=row_state(grid,i,ctrl)
        eig1,eig2=z['k1'],z['k2']
        # Positive target K implies one common definite branch around each connected parallel.
        gain=max(min(eig1.min(),eig2.min()),min(-eig1.max(),-eig2.max()))
        if kg>.001 and gain<0:
            conflict.append((float(y),float(kg),float(gain),float(np.min(eig1*eig2)),float(np.max(eig1*eig2))))
        kgerr.append((float(np.max(abs(eig1*eig2-kg))),float(y),float(kg)))
        if min(abs(y-np.array([.5,.759765625,.875])))<1e-12:
            print('latitude y Kg IIyy IIuu realK',y,kg,z['l'].min(),z['l'].max(),z['c'].min(),z['c'].max(),
                  np.min(eig1*eig2),np.max(eig1*eig2),flush=True)
    print('sampled positive K branch conflicts',len(conflict),'worst twelve',sorted(conflict,key=lambda q:q[2])[:12])
    print('largest actual Gauss error',max(kgerr))


if __name__=='__main__':
    main()
