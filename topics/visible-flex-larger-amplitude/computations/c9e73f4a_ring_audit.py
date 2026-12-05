"""Audit the literal two-ended Cartesian C2 world with only two source rings of frames in memory."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from scipy.signal import resample
from numpy.polynomial import Polynomial
from c9e73f4a_true_volterra import dot,box,base_cap
def angular_jets(val,nq):
    """Evaluate one real source trigonometric interpolant and its first two derivatives on any uniform output grid."""
    ns=val.shape[2]
    if nq>=ns:
        out=resample(val,nq,axis=2);fc=np.fft.rfft(out,axis=2);k=np.fft.rfftfreq(nq,d=1/nq)[:,None]
        return np.stack([out,np.fft.irfft(1j*k*fc,n=nq,axis=2),np.fft.irfft(-k*k*fc,n=nq,axis=2)])
    modes=np.arange(-(ns//2),(ns+1)//2)
    fc=np.fft.fftshift(np.fft.fft(val,axis=2),axes=2)
    if ns%2==0:
        # The real source interpolant has a cosine at Nyquist, split equally between its signed frequencies.
        fc[:,:,0]*=.5;fc=np.concatenate([fc,fc[:,:,:1]],axis=2);modes=np.r_[modes,ns//2]
    out=[]
    for derivative in range(3):
        folded=np.zeros((*val.shape[:2],nq,val.shape[3]),dtype=complex)
        for start in range(0,len(modes),nq):
            freq=modes[start:start+nq]
            folded[:,:,freq%nq,:]+=fc[:,:,start:start+nq,:]*((1j*freq)**derivative)[:,None]
        out.append((nq/ns)*np.fft.ifft(folded,axis=2).real)
    return np.stack(out)
def audit_world(m,z,angles=369,outangles=519,sub=3,mesh=None,coeff=None,weights=None,collector=None,cart=None):
    b=m.body;s=m.s;r=m.r;q=np.arange(angles)*2*np.pi/angles;u=np.arange(outangles)*2*np.pi/outangles
    p0,ce,left,right=b.ends(q);H,B,_=m.values(m.fields(z),q)
    H+=box((s[:,None]-.8*s[-1])/(.2*s[-1]))*(ce[0]-H[-1])[None,:]
    A=H/r[:,None];B=B/r[:,None]**2
    grid=CubicSpline(s,np.stack([B,-A],axis=-1),axis=0);del B,H
    d=np.diff(s);g=np.sqrt(3)/6;ga=grid(s[:-1]+(.5-g)*d);gb=grid(s[:-1]+(.5+g)*d);del grid
    def step(i,O,X):
        for a,b in ((.25+g,.25-g),(.25-g,.25+g)):
            w=d[i]*(a*ga[i]+b*gb[i]);W=np.column_stack([w,0*w[:,0]]);n=np.linalg.norm(w,axis=1)
            e=np.zeros_like(W);e[:,0]=.5*d[i];Q=np.cross(W,e)
            C=np.where(n<.001,1/6-n*n/120,(1-np.sinc(n/np.pi))/np.maximum(n*n,1e-25))
            tr=e+(.5*np.sinc(n/(2*np.pi))**2)[:,None]*Q+C[:,None]*np.cross(W,Q)
            X=X+(O@tr[:,:,None])[:,:,0];O=O@Rotation.from_rotvec(W).as_matrix()
        return O,X
    O,X=left
    for i in range(len(d)):O,X=step(i,O,X)
    G=O[0]@right[0][0].T;c=X[0]-G@right[1][0]
    if coeff is not None:
        from c9e73f4a_cartesian_weld import pose
        twist,tr=pose(coeff);G=twist@G;c=twist@c+tr
    # Raw right relative to left is constant along each material ray. Compose its full spatial frame/translation with the one fixed seam alignment.
    Q=(G@right[0])@O.transpose(0,2,1);V=right[1]@G.T+c-(Q@X[...,None])[:,:,0]
    ex=np.array([1.,0,0]);wl=b.w.base(angles)[0];wq=b.w.base(outangles);ez=np.broadcast_to(ex,wq[0].shape);zero=0*ez
    poly=Polynomial([0,1])
    cards=[1-10*poly**3+15*poly**4-6*poly**5,poly-6*poly**3+8*poly**4-3*poly**5,.5*poly**2*(1-poly)**3]
    ts=np.linspace(0,1,sub);basis=np.array([[[p.deriv(i)(t) for p in cards] for i in range(3)] for t in ts]);hi=.72*s[-1];lo=.32*s[-1]
    def jets(i,O,X):
        tt=s[i];cc=base_cap(b,tt,q);xo=(Q@X[...,None])[:,:,0]+V;oo=Q@O
        cl=np.stack([X-wl-tt*ex,O[...,0]-ex,A[i,:,None]*O[...,2]],axis=0)
        cr=np.stack([xo-cc[0]@G.T-c,oo[...,0]-cc[1]@G.T,A[i,:,None]*oo[...,2]-cc[3]@G.T],axis=0)
        if i in (0,len(s)-1):
            e=cl if i==0 else cr;weld.append(float(abs(e).max()));e[:]=0.
        return angular_jets(np.stack([cl,cr]),outangles),float(np.linalg.norm(xo-X,axis=1).max())
    O,X=left;weld=[];prev,ret=jets(0,O,X);peak=curv=diam=0.;mind=np.inf;support=[np.inf,-np.inf];rings=[]
    for i in range(len(d)):
        O,X=step(i,O,X);nex,ray=jets(i+1,O,X);ret=max(ret,ray)
        for j,t in enumerate(ts):
            x=s[i]+d[i]*t;v=np.clip((x-lo)/(hi-lo),0,1);w=box(v);dw=30*v*v*(1-v)**2/(hi-lo);dd=60*v*(1-v)*(1-2*v)/(hi-lo)**2
            l=[wq[0]+x*ez,ez,wq[1],zero,zero,wq[2]];rr=[y@G.T for y in base_cap(b,x,u)];rr[0]+=c
            for k1,(ds,du) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                p=d[i]**(np.arange(3)-ds)*basis[j,ds];qq=d[i]**(np.arange(3)-ds)*basis[-1-j,ds]*(-1.)**(np.arange(3)+ds)
                a=np.einsum('k,mkuv->muv',p,prev[du])+np.einsum('k,mkuv->muv',qq,nex[du]);l[k1]=l[k1]+a[0];rr[k1]=rr[k1]+a[1]
            if coeff is not None:
                ww=[v[0] for v in weights(np.array([x]),u,coeff)];D=[h-a for a,h in zip(l,rr)];vals=[h.copy() for h in l]
                for k0,terms in enumerate([[(0,0,1)],[(0,1,1),(1,0,1)],[(0,2,1),(2,0,1)],[(0,3,1),(1,1,2),(3,0,1)],[(0,4,1),(1,2,1),(2,1,1),(4,0,1)],[(0,5,1),(2,2,2),(5,0,1)]]):
                    for ew,ewd,ee in terms:vals[k0]+=ee*(ww[ew]@D[ewd][...,None])[:,:,0]
                XX,T,U,P,Y,Z=vals
            else:
                XX,T,U,P,Y,Z=[a+w*(h-a) for a,h in zip(l,rr)]
                T+=dw*(rr[0]-l[0]);P+=2*dw*(rr[1]-l[1])+dd*(rr[0]-l[0]);Y+=dw*(rr[2]-l[2])
            if cart is not None:
                vv=cart(x,u);XX,T,U,P,Y,Z=[h+v for h,v in zip((XX,T,U,P,Y,Z),vv)]
            if collector is not None and (j<len(ts)-1 or i==len(d)-1):collector(x,XX,T,U,P,Y,Z)
            E,F,H=dot(T,T),dot(T,U),dot(U,U);n=np.cross(T,U);d0=dot(n,n)
            if np.any(d0<=0) or not np.all(np.isfinite(d0)):raise ArithmeticError('world rank')
            n/=np.sqrt(d0[...,None]);h0,bb,h1=dot(P,n),dot(Y,n),dot(Z,n);me=(H*h0-2*F*bb+E*h1)/(2*d0)
            kap=abs(me)+np.sqrt(np.maximum(0,me**2-(h0*h1-bb*bb)/d0));rad=b.radial(x);e=E-1;h=H/rad**2-1;op=.5*(abs(e+h)+np.hypot(e-h,2*F/rad))
            peak=max(peak,float(op.max()));curv=max(curv,float(kap.max()));diam=max(diam,float(2*np.linalg.norm(XX,axis=1).max()));supp=dot(n,XX);mind=min(mind,float(d0.min()));support=[min(support[0],float(supp.min())),max(support[1],float(supp.max()))]
            if mesh is not None and (j==0 or i==len(d)-1 and j==len(ts)-1):rings.append(XX.copy())
        prev=nex
    cap,_,kap=b.cap.polar(b.g.p,np.linspace(0,b.rho,65),u);cap=cap.transpose(1,2,0)@G.T+c;curv=max(curv,float(abs(kap).max()));diam=max(diam,float(2*np.linalg.norm(cap,axis=-1).max()))
    if mesh is not None:
        center=wq[0].copy();center[:,0]=0.;upper=np.concatenate(([center],rings,cap[-2::-1]));lower=upper[:0:-1].copy();lower[:,:,0]*=-1
        np.savez_compressed(mesh,world=np.concatenate([lower,upper]),theta=u,bridge_s=s,radii=m.r,cap_radii=np.linspace(0,b.rho,65),pose_R=G,pose_translation=c)
    return dict(world_Gram=peak,kD=curv*diam,D_bound_sample=diam,waist_ratio=float(b.mark/diam),support_range=support,min_area_squared=mind,true_end_weld=weld,frame_position_return=ret,source_angles=angles,evaluation_angles=outangles,points_per_interval=sub)
