"""True complete closed-sphere position fields from positive tetrahedral material weights and time Bernstein coefficients."""
from math import comb
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import symmetric_pull,fixed_connection
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def weights(S,axes,sharp):
    ap=S@axes.T;ap[:,0]-=1.;ap*=sharp
    E=np.stack([chain(e,np.exp,np.exp,np.exp) for e in ap.transpose(2,0,1)],axis=2)
    z=E.sum(axis=2)
    return prod(E,chain(z,lambda a:1./a,lambda a:-1./a**2,lambda a:2./a**3)[:,:,None])


class FullWeights:
    def __init__(self,axes,sharp,degree,clock_degree,D):
        self.axes=np.array(axes);self.sharp=float(sharp);self.degree=int(degree);self.clock_degree=int(clock_degree);self.D=float(D)
        if self.axes.shape!=(4,3) or np.linalg.matrix_rank(self.axes[1:]-self.axes[0])!=3:
            raise ValueError('four independent material control directions are required for the logarithmic inverse')
        if min(self.degree,self.clock_degree)<1:raise ValueError('positive material and temporal degrees required')
        self.exponents=[(i,j,k,self.degree-i-j-k) for i in range(self.degree+1) for j in range(self.degree+1-i)
                        for k in range(self.degree+1-i-j)]
        self.n=len(self.exponents);self.count=self.clock_degree*self.n
    def spec(self):return dict(axes=self.axes,sharpness=self.sharp,degree=self.degree,clock_degree=self.clock_degree,D=self.D)
    def field(self,S):
        w=weights(S,self.axes,self.sharp);one=np.zeros(S.shape[:2]);one[:,0]=1.;powers=[]
        for j in range(4):
            items=[one]
            for _ in range(self.degree):items.append(prod(items[-1],w[:,:,j]))
            powers.append(items)
        field=[]
        for alpha in self.exponents:
            y=one.copy();degree=self.degree
            for a,p in zip(alpha,powers,strict=True):
                y=comb(degree,a)*prod(y,p[a]);degree-=a
            field.append(y)
        return np.stack(field,axis=2)
    def temporal(self,t):
        z=clock(t);n=self.clock_degree
        return np.array([comb(n,i)*z**i*(1.-z)**(n-i) for i in range(1,n+1)])
    def at_time(self,A,t):
        k=self.temporal(t)
        return (self.D*A[:,:,None,:]*k[None,None,:,None]).reshape(len(A),6,self.count)
    def apply(self,X,field,t,c,derivative=False):
        co=self.temporal(t)@c.reshape(self.clock_degree,-1)
        result=X+self.D*(field@co.reshape(self.n,3))
        if not derivative:return result
        J=self.at_time(field,t)[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]
        return result,J.reshape(len(X),6,3,3*self.count)
    def end(self,pair_f,source,c,initial,ratio,mode):
        if mode=='free':return np.array(c,copy=True),dict(mode=mode)
        y=self.apply(source,pair_f,1.,c)[:,0];d=y[1]-y[0];length=float(np.linalg.norm(d))
        target=initial+2.*ratio*self.D if mode=='expand' else initial-2.*ratio*self.D
        if target<0.:return None,dict(negative_contracted_length=target)
        if (mode=='contract' and length<=target) or (mode=='expand' and length>=target):
            return np.array(c,copy=True),dict(mode=mode,target=target,actual=length)
        axis=np.array(d,copy=True) if length>1.e-11*self.D else source[1,0]-source[0,0]
        if np.linalg.norm(axis)==0.:return None,dict(undefined_spatial_axis=True)
        axis/=np.linalg.norm(axis);v=self.D*(pair_f[1,0]-pair_f[0,0]);q=v@v
        if q<1.e-23*self.D**2:return None,dict(unresolved_material_rank=q)
        out=np.array(c,copy=True);out[-self.n:]+=(v/q)[:,None]*(target*axis-d)
        z=self.apply(source,pair_f,1.,out)[:,0]
        return out,dict(mode=mode,target=target,actual=float(np.linalg.norm(z[1]-z[0])),terminal_translation_response=q)


def select_frame(Y,X,h,D):
    L=np.linalg.inv(np.linalg.cholesky(h));W=symmetric_pull(L);G=fixed_connection(X,h)
    T=Y[:,1:3];A=L@T;H=W@(Y[:,3:]-G@T);Kref=np.prod(spectra(X,h)[1],axis=1)
    cap=.976/(.1*D);e,k,dirs,_,N=spectra(Y,h)
    U,_,V=np.linalg.svd(A,full_matrices=False);B=U@V
    I=T@T.swapaxes(1,2);C=np.linalg.inv(np.linalg.cholesky(I))
    II=(Y[:,3:]@N[:,:,None])[:,:,0];sh=C@II[:,[0,1,1,2]].reshape(-1,2,2)@C.swapaxes(1,2)
    ev,E=np.linalg.eigh(sh);rot=B@(C@T).swapaxes(1,2);q=(rot@E*np.clip(ev,-cap,cap)[:,None,:])@(rot@E).swapaxes(1,2)
    HH=q.reshape(-1,4)[:,[0,1,3],None]*N[:,None,:];mask=abs(Kref)<=cap**2
    if np.any(mask):
        B[mask],HH[mask],_,_=frame_target(A[mask],H[mask],Kref[mask],cap,.035*D,1)
    return B-A,HH-H,L,W,G,float(np.max(abs(e))),float(.1*D*np.max(abs(k)))


@measured('B0_common_multitime_Bernstein_weight_jets_approximating_the_full_fixed_metric_and_principal_pair_targets')
def proposed(model,records,q,pair_f,pair_x,initial,mode,ratio):
    normal=np.zeros((model.count,model.count));right=np.zeros((model.count,3));extrema=[]
    for t,X,X0,h,F,extra in records:
        if t==0.:continue
        Y=model.apply(X,F,t,q);a,b,L,W,G,eta,bend=select_frame(Y,X0,h,model.D);K=model.at_time(F,t)
        J=L@K[:,1:3];H=W@(K[:,3:]-G@K[:,1:3])
        # Emphasize the same physical sites found by the unprojected full relative Gram and both signed curvatures.
        e,curv,_,_,_=spectra(Y,h);pi=np.max(abs(e),axis=1);ck=.1*model.D*np.max(abs(curv),axis=1)
        wt=np.sqrt((.18+np.minimum(3.,pi)+3.*np.minimum(2.5,np.maximum(0.,ck-.85))+extra)/len(F))
        for mat,tar,factor in ((J,a,1.),(H,b,.043*model.D)):
            Z=(mat*(wt*factor)[:,None,None]).reshape(-1,model.count);rhs=(tar*(wt*factor)[:,None,None]).reshape(-1,3)
            normal+=Z.T@Z;right+=Z.T@rhs
        extrema.append((float(t),eta,bend))
    s=np.maximum(np.sqrt(normal.diagonal()),.04);M=normal/s[:,None]/s[None,:]+.045**2*np.eye(len(s))
    factor=cho_factor(M,lower=True);change=cho_solve(factor,right/s[:,None])/s[:,None]
    trial=q+change;v=np.zeros(model.count);v[-model.n:]=model.D*(pair_f[1,0]-pair_f[0,0])
    z=model.apply(pair_x,pair_f,1.,trial)[:,0];d=z[1]-z[0];length=float(np.linalg.norm(d))
    m=initial+2.*ratio*model.D if mode=='expand' else initial-2.*ratio*model.D
    if mode!='free' and m>=0. and ((mode=='contract' and length>m) or (mode=='expand' and length<m)) and length>1.e-12*model.D:
        response=cho_solve(factor,v/s)/s;comp=v@response
        if comp>0.:trial+=response[:,None]*((m/length-1.)*d)/comp
    return trial,dict(compacted_tensor_columns=model.count,current_phase_extrema=extrema,
        unconstrained_terminal_length=length,terminal_single_pointwise_target=m,
        physical_spatial_change_rms=float(np.sqrt(np.mean((trial-q)**2))))
