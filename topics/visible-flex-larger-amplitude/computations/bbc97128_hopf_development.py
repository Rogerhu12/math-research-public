"""Independently develop each true material meridian, and compare its world grid with the Gauss and Codazzi transfer."""
import numpy as np
from scipy.interpolate import BPoly

def angular(A,order=1):
    N=A.shape[0];k=np.arange(N//2+1);v=(1j*k)**order
    if order%2 and N%2==0:v[-1]=0
    return np.fft.irfft(np.fft.rfft(A,axis=0)*v.reshape((-1,)+(1,)*(A.ndim-1)),n=N,axis=0)
def hat(v):
    z=np.zeros(len(v));x,y,w=v.T
    return np.stack((z,-w,y,w,z,-x,-y,x,z),axis=1).reshape(-1,3,3)
def exp_integral(w,h):
    W=hat(w);Q=W@W;n=np.linalg.norm(w,axis=1);z=n*h
    c1=h*np.sinc(z/np.pi);c2=.5*h*h*np.sinc(z/(2*np.pi))**2
    c3=np.full_like(n,h**3/6);ok=abs(z)>.001;c3[ok]=(z[ok]-np.sin(z[ok]))/n[ok]**3
    I=np.eye(3)
    return I+c1[:,None,None]*W+c2[:,None,None]*Q,(h*I+c2[:,None,None]*W+c3[:,None,None]*Q)[:,:,0]
def audit(data,a,b,c,substeps=4):
    s,r,rp,K=[data[k] for k in ['s','r','rprime','K']]
    X=data['X0'].copy();F=data['F0'].copy();N=len(X);e1=np.array([1.,0.,0.]);e2=np.roll(e1,1)
    rr=BPoly.from_derivatives(s,np.stack((r,rp,-K*r),axis=1))
    state=np.zeros((2,2,N,3))
    if 'initial_transfer' in data:state[:]=data['initial_transfer'][None,:,:,:]
    peak_direct=0.;peak_focal=0.;support=np.inf;radius=0.;minarea=np.inf;xx=None
    fft_error=np.zeros(2);transfer_gram=np.zeros(2);max_codazzi=np.zeros(2);cap_jet=None;worst=None
    au=np.array([angular(x) for x in a]);bu=np.array([angular(x) for x in b])
    for i in range(len(s)):
        FT=F.transpose(0,2,1);E=F[:,:,0];T=F[:,:,1];normal=F[:,:,2]
        xu=angular(X);xuu=angular(X,2);vs=angular(E)
        d=np.einsum('nij,nj->ni',FT,xu)-r[i]*e2
        Q=FT@angular(F);vr=np.column_stack(((Q[:,2,1]-Q[:,1,2])/2,(Q[:,0,2]-Q[:,2,0])/2,(Q[:,1,0]-Q[:,0,1])/2))
        vr-=np.stack((r[i]*c[i],-r[i]*b[i],np.full(N,rp[i])),axis=1)
        for m in range(2):
            fft_error[m]=max(fft_error[m],abs(state[m,0]-vr).max(),abs(state[m,1]-d).max())
            z=state[m,1];bb=z[:,0]/r[i];cc=2*z[:,1]/r[i]+(z*z).sum(1)/r[i]**2
            transfer_gram[m]=max(transfer_gram[m],np.max(abs(cc)/2+np.hypot(cc/2,bb)))
        j=np.einsum('ni,ni->n',E,xu)/r[i];q=np.sum(xu*xu,axis=1)/r[i]**2-1
        spec=abs(q)/2+np.hypot(q/2,j);m=spec.argmax()
        if spec[m]>peak_direct:peak_direct=spec[m];worst=[int(i),int(m)]
        V=np.cross(E,xu);ar=np.linalg.norm(V,axis=1);minarea=min(minarea,float((ar/r[i]).min()))
        NN=V/np.maximum(ar[:,None],1.e-15);support=min(support,float(np.min(-np.sum(X*NN,axis=1))));radius=max(radius,np.linalg.norm(X,axis=1).max())
        g12=(E*xu).sum(1);g22=(xu*xu).sum(1);det=ar*ar
        aa=(NN*normal).sum(1)*a[i];bm=(NN*vs).sum(1);cn=(NN*xuu).sum(1)
        half=(aa*g22-2*bm*g12+cn)/(2*np.maximum(det,1.e-25));g=(aa*cn-bm*bm)/np.maximum(det,1.e-25)
        peak_focal=max(peak_focal,float(np.max(abs(half)+np.sqrt(np.maximum(0.,half*half-g)))))
        if i==len(s)-1:
            xx=[X,E,xu,a[i,:,None]*normal,vs,xuu];break
        ds=s[i+1]-s[i];dt=ds/substeps
        def coefficient(q):
            gw=(1-q)*a[i]+q*a[i+1];gm=(1-q)*b[i]+q*b[i+1];gn=(1-q)*c[i]+q*c[i+1]
            u=s[i]+q*ds;rad=float(rr(u));dr=float(rr(u,1));kg=-float(rr(u,2))/rad
            w=np.stack((gm,-gw,np.zeros(N)),axis=1);G=gw*gn-gm*gm-kg
            c1=(1-q)*bu[i]+q*bu[i+1]-rad*(c[i+1]-c[i])/ds+dr*(gw-gn)
            c2=-(1-q)*au[i]-q*au[i+1]+rad*(b[i+1]-b[i])/ds+2*dr*gm
            force=np.zeros((2,N,3));force[:,:,2]=-rad*G;force[1,:,0]=c1;force[1,:,1]=c2
            max_codazzi[:]=np.maximum(max_codazzi,[max(abs(c1)),max(abs(c2))]);return w,force
        def der(y,co):
            w,f=co;z=np.empty_like(y);z[:,0]=np.cross(y[:,0],w)+f
            z[:,1]=np.cross(y[:,1],w)+np.cross(y[:,0],e1);return z
        for k in range(substeps):
            z0,zh,z1=[coefficient(q/substeps) for q in (k,k+.5,k+1)]
            k1=der(state,z0);k2=der(state+.5*dt*k1,zh);k3=der(state+.5*dt*k2,zh);k4=der(state+dt*k3,z1)
            state+=dt*(k1+2*k2+2*k3+k4)/6
            exp,I=exp_integral(zh[0],dt);X+=np.einsum('nij,nj->ni',F,I);F=F@exp
    target=data['capX'];frame=data['capF'];ac,bc,cc=data['capII'];q1=frame[:,:,0];q2=frame[:,:,1];n=frame[:,:,2]
    left=X-X.mean(0);right=target-target.mean(0);cov=left.T@right+r[-1]**2*np.einsum('nij,nkj->ik',F,frame)
    U,_,V=np.linalg.svd(cov);U[:,-1]*=np.linalg.det(U@V);Q=U@V;shift=X.mean(0)-target.mean(0)@Q.T
    jets=[target,q1,r[-1]*q2,ac[:,None]*n,rp[-1]*q2+r[-1]*bc[:,None]*n,-r[-1]*rp[-1]*q1+r[-1]**2*cc[:,None]*n]
    errors=[]
    for i,(v,t) in enumerate(zip(xx,jets)):
        delta=v-t@Q.T-(shift if i==0 else 0.);errors.append(float(np.max(np.linalg.norm(delta,axis=1))))
    return dict(world_gram=float(peak_direct),world_gram_peak_index=worst,min_area_ratio=minarea,actual_shoulder_curvature=float(peak_focal),
                doubled_sampled_shoulder_radius=float(2*radius),support_with_waist_origin=float(support),one_rigid_cap_six=errors,
                transfer_Gram_G_only_and_full=transfer_gram.tolist(),transfer_frame_position_difference_to_direct=fft_error.tolist(),
                interpolated_Codazzi_C1_C2=max_codazzi.tolist(),meridian_substeps=substeps)
