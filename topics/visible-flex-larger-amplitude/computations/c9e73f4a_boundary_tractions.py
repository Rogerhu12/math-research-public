"""Shape derivatives of fixed physical boundary test potentials and conjugate streams."""
import numpy as np
from c9e73f4a_boundary_forcing import modes,apply_form
from c9e73f4a_shape_integrals import radial
from c9e73f4a_knot_release import radial_bump

def work(g,src,span,select):
    n=len(select);nu=len(np.unique(src[1]));slots=src.reshape(11,-1,nu)
    tt=slots[0,:,0];u=slots[1,0];row=np.zeros((n,g.dim));energy=np.zeros(n)
    if not np.all(slots[0]==tt[None,:].T) or not np.all(slots[1]==u):raise ValueError('nonrectangular quadrature')
    k=g.kk;ang=np.cos(u[:,None]*k);angu=-np.sin(u[:,None]*k)*k
    for i in range(0,len(tt),4):
        t=tt[i:i+4];ss=slots[:,i:i+4];z,theta,st,su,at,au=ss[2:8].reshape(6,-1)
        hs=[];ht=[]
        for first,odd,dual,k0,vec,value in select:
            m,v,*_=modes(span,k0,odd,z,theta);ds,da=m@vec,v@vec
            if dual:ds,da=-da,ds
            hs.append(ds*st+da*at);ht.append(ds*su+da*au)
        h_t=np.array(hs).T.reshape(len(t),nu,n);h_u=np.array(ht).T.reshape(len(t),nu,n)
        w=np.sqrt(ss[8]*ss[10]-ss[9]**2)
        raw=g.base.at(t,u);s0=g.base.at(t,u,1,0);v0=g.base.at(t,u,0,1)
        f=radial(g,t,u,0,0);S=s0*f+raw*radial(g,t,u,1,0);V=v0*f+raw*radial(g,t,u,0,1)
        e=(S*S).sum(0);h=(V*V).sum(0);m=(V*S).sum(0);det=e*h-m*m;area=np.sqrt(det)
        stv=(h[:,:,None]*h_t-m[:,:,None]*h_u)/det[:,:,None]
        suv=(e[:,:,None]*h_u-m[:,:,None]*h_t)/det[:,:,None]
        norm=h_t*stv+h_u*suv;dw=(w*area)[:,:,None]
        energy+=(norm*dw).sum(axis=(0,1))
        E=dw*(.5*(h/det)[:,:,None]*norm-stv**2)
        F=dw*(-(m/det)[:,:,None]*norm-2*stv*suv)
        G=dw*(.5*(e/det)[:,:,None]*norm-suv**2)
        dot=lambda x,y:(x*y).sum(0)[:,:,None]
        Z=2*E*dot(S,s0)+F*(dot(S,v0)+dot(V,s0))+2*G*dot(V,v0)
        Zt=2*E*dot(S,raw)+F*dot(V,raw);Zu=F*dot(S,raw)+2*G*dot(V,raw)
        radial0=g.sp(np.clip(t,g.base.pinned,1.))*g.scale
        radial1=g.sp(np.clip(t,g.base.pinned,1.),1)*g.scale
        radial0[t<=g.base.pinned]=0;radial1[t<=g.base.pinned]=0
        def collect(weight,angles,basis):
            angular=np.einsum('tuf,uk->tfk',weight,angles,optimize=True)
            return np.einsum('ti,tfk->fik',basis,angular,optimize=True).reshape(n,-1)
        row[:,:g.ordinary]+=collect(Z,ang,radial0)+collect(Zt,ang,radial1)+collect(Zu,angu,radial0)
        for j,center in enumerate(g.release.centers):
            H=g.release.ratios[j]*g.release.h;mask=abs(t-center)<H
            if not any(mask):continue
            x=t[mask]-center;cb=radial_bump(x,g.release.h,H,0);cd=radial_bump(x,g.release.h,H,1)
            k1=g.base.release_k;c1=g.base.release_coefficients[j]
            v=c1@np.cos(k1[:,None]*u);dv=-(c1*k1)@np.sin(k1[:,None]*u)
            rows=(Z[mask]*cb[:,None,None]+Zt[mask]*cd[:,None,None])*v[None,:,None]+Zu[mask]*cb[:,None,None]*dv[None,:,None]
            row[:,g.ordinary+j]+=rows.sum(axis=(0,1))
    return energy,row

def witness_rows(g,ch,c,order=5,nmode=5):
    out,src,allm=apply_form(g,ch,c,order,nmode);picked=[]
    for sector in [(0,0),(0,1),(1,0),(1,1)]:
        candidates=[m for m in allm if m[:2]==sector]
        picked.append(min(candidates,key=lambda m:m[-1]))
    energy,rows=work(g,src,out['span'],picked)
    predicted=np.array([m[-1] for m in picked])
    if max(abs(energy-predicted))>5e-11:raise ArithmeticError('different physical trial energies')
    return 1-energy,-rows,out,src,picked
