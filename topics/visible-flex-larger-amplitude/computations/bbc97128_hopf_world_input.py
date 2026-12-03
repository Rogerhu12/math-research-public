"""Extract the genuine crossed cap and planar waist on the same true normalized-angle and arclength coordinates."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,PchipInterpolator
from bbc97128_fixed_clock import primitive
from bbc97128_smooth_waist_metric import Smooth,END
from bbc97128_crossed_cap_body import SLOTS

TAU=2*np.pi
def periodic(u,values,v):
    return CubicSpline(np.r_[u,TAU],np.concatenate([values,values[...,0:1]],axis=-1),axis=-1,bc_type='periodic')(v)
def grid(nodes):
    x=np.unique(nodes)
    return x[np.r_[True,np.diff(x)>1.e-12]]
def source(raw,ref,nr,nu):
    g=Smooth(ref,512);L=raw.l
    w0,r0=g.at(0.);layers=np.geomspace(.18/(nu//2),.24,20)
    t=grid(np.r_[np.linspace(0.,1.,nr+1),np.linspace(0.,1.,raw.j+1),END,.45,layers*r0/(L*np.sqrt(w0)),1-layers*ref.rho/L,
                       1-np.array([0.,.04,.13,.33,.67,1.])*ref.rho/L])
    fine=grid(np.r_[t,np.linspace(0.,1.,8*nr+1)])
    values=np.array([g.at(s) for s in fine]);speed=np.sqrt(values[:,0]);rad=values[:,1]
    idx=np.array([np.argmin(abs(fine-x)) for x in t]);s=cumulative_simpson(L*speed,x=fine,initial=0.)[idx]
    y=cumulative_simpson(L*speed/rad,x=fine,initial=0.)[idx];r=rad[idx];a=speed[idx]
    gjet=np.array([g.radial(x) for x in t]);rp=gjet[:,1]/a
    def curvature(h):
        out=[]
        for i,q in enumerate(t):
            if q<=END:
                z=g.arc.at(q)/g.S
                out.append(-np.polynomial.polynomial.polyval(z,g.dd)/r[i]);continue
            if q==1.:out.append(0.);continue
            hh=min(h,(1-q)/2,q/2)
            v=[np.sqrt(g.at(q+j*hh)[0]) for j in [-2,-1,1,2]]
            al=(v[0]-8*v[1]+8*v[2]-v[3])/(12*hh*L)
            out.append(-(gjet[i,2]-gjet[i,1]*al/a[i])/(r[i]*a[i]**2))
        return np.array(out)
    K=curvature(1.e-5);Kcheck=curvature(2.e-5)
    v=TAU*np.arange(nu)/nu;th=TAU*np.arange(max(1024,2*nu))/max(1024,2*nu)
    all_h=[];all_d=[];all_b=[];ends=[]
    for i,ti in enumerate(t):
        v0=raw.at([ti],th,0,1)[:,0];su=raw.at([ti],th,1,1)[:,0]/L
        w=np.linalg.norm(v0,axis=0);wl=(v0*su).sum(0)/w;rw=w.mean()
        uv=th+primitive(w)/rw;uv-=uv[0]
        inv=PchipInterpolator(np.r_[uv,TAU],np.r_[th,TAU])(v)
        h=periodic(th,(primitive(wl)-(wl.mean()/rw)*primitive(w))/w,inv)
        X,S,V,A,B,C=[raw.at([ti],inv,k,j)[:,0]/L**k for k,j in SLOTS];sw=np.linalg.norm(V,axis=0)
        N=np.cross(S.T,V.T).T;N/=np.linalg.norm(N,axis=0)
        dot=lambda Q:np.einsum('ij,ij->j',N,Q)
        aa=(dot(A)-2*h*dot(B)+h*h*dot(C))/a[i]**2
        cc=(rw/(r[i]*sw))**2*dot(C);bb=(rw/(a[i]*r[i]*sw))*(dot(B)-h*dot(C))
        all_h.append((aa+cc)/2);all_d.append((aa-cc)/2);all_b.append(bb)
        if i in (0,len(t)-1):
            F=np.stack((((S-h*V)/a[i]).T,((rw/(r[i]*sw))*V).T,N.T),axis=2)
            ends.append((X.T,F,np.stack((aa,bb,cc))))
    return dict(t=t,s=s,y=y,r=r,rprime=rp,K=K,H=np.array(all_h),d=np.array(all_d),b=np.array(all_b),
                X0=ends[0][0],F0=ends[0][1],capX=ends[1][0],capF=ends[1][1],II0=ends[0][2],capII=ends[1][2],
                max_radial_Gauss_FD_change=float(max(abs(K-Kcheck))),rthird_waist=float(6*g.coeff[3]/g.S**3),
                expected_one_sided_Hy=-3*g.coeff[3]/(g.S**3*ends[0][2][2]))
