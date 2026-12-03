"""Target true angle and normal curvature on both sides of the narrowing cap layer."""
import numpy as np
from scipy.optimize import brentq
from bbc97128_cap_order_three import Profile,quint
from bbc97128_weak_cylindrical import SLOTS

def boundary_angles(cap,x):
    lo=np.arccos((cap.eta+cap.ramp)/cap.rho);hi=np.arccos(cap.eta/cap.rho)
    def data(u):
        s=np.sin(u);c=np.cos(u);v,w,_=quint(np.clip((cap.rho*c-cap.eta)/cap.ramp,0,1))
        return s*s*v,2*s*c*v-s**3*(cap.rho/cap.ramp)*w
    end=hi-(hi-lo)*1e-4
    if not (data(lo)[1]>0 and data(end)[1]<0):raise ArithmeticError('cap transition did not bracket the interior maximum')
    peak=brentq(lambda u:data(u)[1],lo,end,xtol=1e-15)
    V=data(peak)[0];out=[0.,lo,hi,peak,np.pi/2]
    for q in [.25,1.,4.]:
        b=q*x*x
        if b>=V:continue
        for a,c in [(0.,peak),(peak,hi)]:
            out.append(brentq(lambda u:data(u)[0]-b,a,c,xtol=6e-16))
    return np.unique(out)

def layer_audit(raw,ref):
    cap=ref.endcap;profile=Profile(ref,2048);N,W=np.polynomial.legendre.leggauss(10);rows=[]
    for x in [1e-6,1e-4,.001,.003,.01,.03,.10,.25,.55,.8]:
        d=cap.rho*x;t=1-d/raw.l;x=(raw.l*(1-t))/cap.rho;special=boundary_angles(cap,x)
        if hasattr(raw.endcap,'transverse'):
            sec=raw.endcap.transverse;R=cap.rho+d
            uz=np.arccos(cap.eta/R);uy=np.arcsin(sec.eta/R)
            special=np.unique(np.r_[special,np.pi/2-boundary_angles(sec,x),np.linspace(uy,uz,9)])
        edges=np.unique(np.r_[np.linspace(0,np.pi/2,49),special]);dl=np.diff(edges);uu=(edges[:-1,None]+.5*dl[:,None]*(1+N)).ravel()
        V=raw.at([t],uu,0,1)[:,0];SV=raw.at([t],uu,1,1)[:,0]/raw.l;w=np.linalg.norm(V,axis=0)
        wq=np.stack((w,np.sum(V*SV,axis=0)/w)).reshape(2,len(dl),len(W))
        I=np.column_stack((np.zeros(2),np.cumsum(.5*dl*(wq@W),axis=1)));radius,rl=I[:,-1]*2/np.pi
        u=special;X,S,V,SS,SV,VV=[raw.at([t],u,a,b)[:,0]/raw.l**a for a,b in SLOTS]
        w=np.linalg.norm(V,axis=0);N0=np.cross(V.T,S.T).T;area=np.linalg.norm(N0,axis=0);N0/=area
        dot=lambda a,b:np.sum(a*b,axis=0)
        e,r=profile.at(t);ix=np.searchsorted(edges,u);h=(I[1,ix]-(rl/radius)*I[0,ix])/w;P=S-h*V
        A=dot(P,P)/e-1;B=radius*dot(P,V)/(r*np.sqrt(e)*w);C=(radius/r)**2-1
        spec=abs((A+C)/2)+np.hypot((A-C)/2,B)
        E,F,G=dot(S,S),dot(S,V),dot(V,V);l,m,n=dot(SS,N0),dot(SV,N0),dot(VV,N0)
        H=(l*G-2*m*F+n*E)/(2*area**2);K=(l*n-m*m)/area**2;pc=abs(H)+np.sqrt(np.maximum(0,H*H-K))
        j=int(pc.argmax());rows.append(dict(d=float(d),target_count=len(u),kappa=float(pc[j]),angle_at_kappa=float(u[j]),
             normalized_ABC=[float(max(abs(A))),float(max(abs(B))),float(abs(C))],spectral=float(max(spec)),
             minimum_support=float(min(dot(X,N0))),minimum_area_ratio=float(min(area)/(r*np.sqrt(e)))))
    checks=[];low=Profile(ref,1024)
    for d in [.004,.015,.04,.07]:
        t=1-d/ref.l;h=8e-5;v=profile.radial(t)
        r=[np.linalg.norm(ref.at([1-(d+i*h)/ref.l],profile.u,0,1)[:,0],axis=0).mean() for i in [-2,-1,0,1,2]]
        fd=(-r[0]+16*r[1]-30*r[2]+16*r[3]-r[4])/(12*h*h)
        checks.append(dict(d=d,rll=float(v[2]),fd_rll=float(fd),difference=float(abs(fd-v[2])),
                           angle_1024_to_2048=float(abs(v[2]-low.radial(t)[2]))))
    return dict(directed_angles=rows,radius_second_derivative_checks=checks)
