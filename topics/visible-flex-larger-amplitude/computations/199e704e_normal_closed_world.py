"""Reconstruct one C2 reflected sphere from a resonant waist branch, its actual Darboux caps, and a shared-jet collar."""
import argparse,hashlib,json,importlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,CubicHermiteSpline
Family=importlib.import_module('199e704e_normal_closed_gc').Family
def reflect_coeff(v):
    # Native q=0 transverse z axis, native q=pi/2 transverse y axis; the axial coordinate is even.
    f=np.fft.rfft(v,axis=-2)/v.shape[-2];k=np.arange(f.shape[-2])
    f[...,1::2,0]=0;f[...,::2,1:]=0;f[...,0]=f[...,0].real;f[...,1]=1j*f[...,1].imag;f[...,2]=f[...,2].real
    return f
def transform(H,q,k=0):
    f=np.arange(H.shape[-2]);e=np.exp(1j*q[:,None]*f);e[:,1:-1]*=2
    return np.einsum('qk,...kc->...qc',e,H*(1j*f[:,None])**k,optimize=True).real
def waist_record(B,x,gap,q):
    j=B.j
    dat=B.branch_record;L=B.ref.L+x[-1];s=dat['bvp_nodes']*L;y=dat['bvp_fields'].T;ys=dat['bvp_rate'].T/L
    di=x[:j-1];coeff=np.r_[(gap-B.lam[1:]@di)/B.lam[0],di][:,None]
    gs=CubicHermiteSpline(s,y,ys);d0=np.load(B.a.waist);L=B.ref.L;st=float(d0['arc_start']);W=x[-1]
    cuts=np.unique(np.r_[0.,st+(L-st)*np.unique(d0['radius_knots']),L,L+W]);cuts=cuts[np.r_[True,np.diff(cuts)>1.e-12]];cuts[-1]=L+W
    ra,pa,ka=B.ref.waist(cuts[:-1]);rs=BPoly.from_derivatives(cuts,[[v,-b,-v*c] for v,b,c in zip(ra,pa,ka)]+[[B.radius,-B.p,-B.radius*B.K]])
    d=coeff[:,0];phi=q.copy()
    for i in range(10):
        rho=B.r+np.cos(phi[:,None]*B.k)@d;phi-=(phi+np.sin(phi[:,None]*B.k)@(d/(B.r*B.k))-q)/(rho/B.r)
    Z=np.c_[np.ones_like(q),np.cos(phi[:,None]*B.k)];S=np.sin(phi[:,None]*B.k)
    ang=np.arange(256)*2*np.pi/256;rho=B.r+np.cos(ang[:,None]*B.k)@d;df=np.fft.rfft(-rho[:,None]*np.stack((np.cos(ang),np.sin(ang)),axis=1),axis=0)/256
    f=np.arange(len(df));cf=np.zeros_like(df);cf[1:]=df[1:]/(1j*f[1:,None]);T=np.exp(1j*phi[:,None]*f);T[:,1:-1]*=2;Y=(T@cf).real
    X=np.c_[0*q,Y];B0=np.tile([-1.,0.,0.],(len(q),1));T0=np.c_[0*q,-np.cos(phi),-np.sin(phi)];N=np.cross(B0,T0);frame=np.stack((X,B0,T0,N))
    def rates(t):
        st=gs(t);n=Z@st[:j+1];m=S@st[j+1:];K=-rs(t,2)/rs(t)
        return (K+m*m)/n,m
    def rhs(z,ee):
        X,b,T,N=z;l,m=ee;return np.stack((-b,-l[:,None]*N,-m[:,None]*N,l[:,None]*b+m[:,None]*T))
    nodes=np.unique(np.r_[s,np.linspace(0,s[-1],int(np.ceil(s[-1]/.001))+1)])
    nodes=nodes[np.r_[True,np.diff(nodes)>1.e-10]];nodes[-1]=s[-1]
    fine=getattr(B.a,'fine',0.)
    if fine:
        nodes=np.r_[np.concatenate([np.linspace(l,r,max(1,int(np.ceil((r-l)/.0013)))+1)[:-1] for l,r in zip(cuts[:-1],cuts[1:])]),cuts[-1]]
        frame=frame.astype(np.longdouble)
    H=[];prior=rates(nodes[0]);H.append(reflect_coeff(np.stack((frame[0],-frame[1],prior[0][:,None]*frame[3]))))
    for l,r in zip(nodes[:-1],nodes[1:]):
        inn=np.linspace(l,r,max(1,int(np.ceil((r-l)/fine)))+1) if fine else (l,r)
        for u,v in zip(inn[:-1],inn[1:]):
            h=v-u;mid=rates((u+v)/2);end=rates(v);a=rhs(frame,prior);b=rhs(frame+a*h/2,mid);c=rhs(frame+b*h/2,mid);d0=rhs(frame+c*h,end);frame+=h*(a+2*b+2*c+d0)/6;prior=end
        H.append(reflect_coeff(np.stack((frame[0],-frame[1],end[0][:,None]*frame[3]))))
    return nodes,np.stack(H).astype(np.complex128),rs

def cap_record(B,x,q,nr):
    cap=B.disc;h=x[B.j-1:2*B.j-1];sol=cap.solve(h)
    from numpy.polynomial import Polynomial
    poly=[Polynomial([0.]) for _ in range(B.j+1)]
    for z,(k,b) in zip(h,cap.edge):poly[k]+=z*b
    for z,(k,b) in zip(sol['u'],cap.basis):poly[k]+=z*b
    D=[(f,f.deriv(),f.deriv(2)) for f in poly];ang=2*np.arange(B.j+1)[:,None]*q;co=np.cos(ang);si=np.sin(ang);az=(2*np.arange(B.j+1))[:,None];r=B.radius;p=B.p;W=cap.ell
    def rates(v):
        z=v*v;lam=W/(1+cap.a*z);t=-2*cap.a*v/(1+cap.a*z);dl=lam*t
        if v==0:
            l0=cap.d+2*(D[0][1](0.)+D[1][1](0.)*co[1])/W**2;m=-2*D[1][1](0.)*si[1]/W**2
            return lam,dl,l0,m
        a0=(1-cap.a*z)/(1+cap.a*z)*cap.d*lam*lam;g0=cap.d*W**2*v/(1+cap.a*z)**2
        y,g,dd=np.array([(f(z),fp(z),fpp(z)) for f,fp,fpp in D]).T[:,:,None]
        aa=a0+np.sum(((2-2*v*t)*g+4*z*dd)*co,axis=0);bb=np.sum((-2*az*g+az*(1/z+t/v)*y)*si,axis=0)
        G=g0+np.sum(2*v*g*co,axis=0);J=np.sum(-az*y*si/v,axis=0);nz=np.sqrt(1-(G*G+J*J)/lam**2)
        return lam,dl,aa/(lam*lam*nz),bb/(lam*lam*nz)
    z=np.zeros_like(q);o=np.ones_like(q);c=np.cos(q);s=np.sin(q)
    F=np.array([z,z,z,c,s,z,-s,c,z,z,z,o]).reshape(4,3,-1).transpose(0,2,1)
    def rhs(f,w):
        lam,dl,l,m=w;X,b,T,N=f;return lam*np.stack((b,l[:,None]*N,m[:,None]*N,-l[:,None]*b-m[:,None]*T))
    def jet(f,rt):
        A,dA,l,m=rt;v=np.stack((f[0],A*f[1],dA*f[1]+A*A*l[:,None]*f[3]))
        return reflect_coeff(v[...,[2,1,0]]*np.array([1,-1,1]))
    pts=np.linspace(0.,1.,nr+1);h=1./nr;w=rates(0.);H=[jet(F,w)]
    H[0][0]=0;H[0][1,2:]=0;H[0][1,0]=0;H[0][2,3:]=0;H[0][2,1]=0
    for lo,hi in zip(pts[:-1],pts[1:]):
        m=rates((lo+hi)/2);e=rates(hi);a=rhs(F,w);b=rhs(F+a*h/2,m);c=rhs(F+b*h/2,m);d=rhs(F+c*h,e);F+=h*(a+2*b+2*c+d)/6;w=e;H.append(jet(F,w))
    return pts,np.stack(H),w[0],w[1],sol['residual']
def run(a):
    data=np.load(a.branch);x=data['x'];a.modes=int(data['modes']);a.radial=int(data['radial']);a.R=float(data['R']);a.p=float(data['p']);gap=float(data['gap'])
    a.rootlo=.42;a.roothi=.69;B=Family(a);q=2*np.pi*np.arange(a.angles)/a.angles
    if 'bvp_fields' in data:
        B.branch_record=data
        B.disc=importlib.import_module('199e704e_spherical_dirichlet').PolarDisk(-2*np.sqrt((1-a.p)/(1+a.p)),a.R,K=B.j,nr=int(data['cap_order']),angular=B.ng+1)
    nodes,H,R=waist_record(B,x,gap,q);v,C,A,Av,res=cap_record(B,x,q,a.cap_stations)
    C[:,0,0,0]+=H[-1,0,0,0].real-C[-1,0,0,0].real
    end=np.stack((C[-1,0],-C[-1,1]/A,(C[-1,2]-Av*C[-1,1]/A)/A**2))
    delta=end-H[-1];X=transform(delta,q);ix=np.searchsorted(nodes,nodes[-1]-a.collar)
    start=nodes[ix];width=nodes[-1]-start
    corr=BPoly.from_derivatives([start,nodes[-1]],[[0*delta[0]]*3,[*delta]])
    for i in range(ix,len(nodes)):
        for k in range(3):H[i,k]+=corr(nodes[i],k)
    H[-1]=end
    rawseam=[float(np.linalg.norm(row,axis=-1).max()) for row in (X[0],X[1],transform(delta[0],q,1),X[2],transform(delta[1],q,1),transform(delta[0],q,2))]
    out=dict(meridional=nodes,waist_center_jet=H,radial_knots=R.x,radial_controls=R.c,disk_radial=v,disk_jet=C,disk_ell=B.disc.ell,disk_a=B.disc.a,macro=gap,raw_seam=rawseam,collar=width,state_sha=hashlib.sha256(a.branch.read_bytes()).hexdigest())
    np.savez_compressed(a.out,**out);print(json.dumps(dict(sphere=hashlib.sha256(a.out.read_bytes()).hexdigest(),waist=gap,seam=rawseam,cap_Darboux=res,collar=width)),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 for n in ('waist','branch','out'):p.add_argument(n,type=Path)
 for k,d in (('cap-order',7),('angles',256),('cap-stations',280)):p.add_argument('--'+k,type=int,default=d)
 p.add_argument('--fine',type=float,default=0.);p.add_argument('--collar',type=float,default=.12);run(p.parse_args())
