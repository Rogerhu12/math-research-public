"""Proper polar tangent-frame transport, its two spatial derivatives and a two-rate spatial position projection."""
import numpy as np
from scipy.linalg import eigh,cho_factor,cho_solve
from scipy.spatial.transform import Rotation
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import inner
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def skew(w):
    z=np.zeros(w.shape[:-1]+(3,3));x,y,t=np.moveaxis(w,-1,0)
    z[...,0,1]=-t;z[...,1,0]=t;z[...,0,2]=y;z[...,2,0]=-y;z[...,1,2]=-x;z[...,2,1]=x
    return z


def axial(A):return np.stack((A[...,2,1],A[...,0,2],A[...,1,0]),axis=-1)


def invariants(y):
    T=y[:,1:3];dT=y[:,[3,4,4,5]].reshape(-1,2,2,3);g=inner(T,T);inv=np.linalg.inv(g)
    n=np.cross(T[:,0],T[:,1]);size=np.linalg.norm(n,axis=1)
    if np.min(size)<1e-10:raise ValueError('anchor requires a regular immersed physical surface')
    n/=size[:,None];h=np.einsum('naib,nb->nai',dT,n)
    dn=-h@inv@T
    return T,dT,inv,n,dn


def orientation(source,y):
    T0,dT0,inv,n0,dn0=source;T,dT,_,n,dn=invariants(y);P=T.swapaxes(1,2)@inv@T0+n[:,:,None]*n0[:,None,:]
    U,sv,Vt=np.linalg.svd(P);R=U@Vt
    if np.min(sv)<1e-8 or np.min(np.linalg.det(R))<.9999999:raise ValueError('proper polar frame has no spectral margin')
    dR=[]
    for j in range(2):
        a=dT0[:,j]@T0.swapaxes(1,2);di=-inv@(a+a.swapaxes(1,2))@inv
        dP=dT[:,j].swapaxes(1,2)@inv@T0+T.swapaxes(1,2)@(di@T0+inv@dT0[:,j])
        dP+=dn[:,j,:,None]*n0[:,None,:]+n[:,:,None]*dn0[:,j,None,:]
        H=R.swapaxes(1,2)@dP;V=Vt.swapaxes(1,2)
        t=(Vt@(H-H.swapaxes(1,2))@V)/(sv[:,:,None]+sv[:,None,:])
        dR.append(R@V@t@Vt)
    return R,np.stack(dR,axis=1)


def logframe(R,dR):
    w=Rotation.from_matrix(R).as_rotvec();t=np.linalg.norm(w,axis=1);u=t>.002
    if np.max(t)>np.pi-.035:raise ValueError('insufficient margin for a single-valued principal logarithm')
    f=np.full_like(t,1/12)+t*t/720+t**4/30240
    tmp=t[u];f[u]=(1-.5*tmp/np.tan(.5*tmp))/tmp**2
    K=skew(w);J=np.eye(3)+.5*K+f[:,None,None]*(K@K)
    a=axial(R.swapaxes(1,2)[:,None]@dR)
    return w,np.einsum('nij,naj->nai',J,a)


def exponential(pair,f):
    w,dw=pair;W=f*w;K=skew(W);t=np.linalg.norm(W,axis=1);use=t>.002
    a=.5-t*t/24+t**4/720;b=1/6-t*t/120+t**4/5040
    a[use]=.5*np.sinc(t[use]/(2*np.pi))**2;b[use]=(t[use]-np.sin(t[use]))/t[use]**3
    J=np.eye(3)-a[:,None,None]*K+b[:,None,None]*(K@K)
    R=Rotation.from_rotvec(W).as_matrix()
    return R,R[:,None]@skew(np.einsum('nij,naj->nai',J,f*dw))


def weights(s):
    return 3*s-2*s*s,2*s*s-s


def parent(nodes,acc,s):
    n=len(acc);j=min(n-1,int(s*n));t=s*n-j
    z=t**3*(10+t*(-15+6*t))
    return (1-z)*nodes[j]+z*nodes[j+1]+(z*z-z)*acc[j]


class Project:
    @measured('B11_recover_proper_material_mid_and_end_frames_and_two_noncommuting_generator_fields')
    def __init__(self,atlas,nodes,acc):
        self.a=atlas;self.nodes=nodes;self.acc=acc;Y=atlas.Y;self.source=invariants(Y)
        P,dP=orientation(self.source,Y+atlas.delta(parent(nodes,acc,.5)))
        Q,dQ=orientation(self.source,Y+atlas.delta(nodes[-1]))
        self.w=logframe(P,dP)
        Pt=P.swapaxes(1,2);second=Q@Pt
        self.z=logframe(second,dQ@Pt[:,None]+Q[:,None]@dP.swapaxes(2,3))
        A=Y[:,0]-np.mean(Y[:,0],axis=0)
        _,_,axes=np.linalg.svd(A,full_matrices=False)
        self.axes=axes;self.x=A;self.meridian=axes[0];self.L=atlas.L
        T,H,inv,_,_=self.source
        Gamma=np.einsum('naid,njd->naij',H,T)@inv[:,None]
        self.gamma=Gamma
        self.H=H-np.einsum('naij,njd->naid',Gamma,T)
        self.T=T
        ev,W=eigh(atlas.B[0].T@atlas.B[0]/len(Y))
        keep=ev>max(1e-14,ev[-1]*1e-9);M=W[:,keep]/np.sqrt(ev[keep]);self.M=M
        B=[b@M for b in atlas.B];BT=np.stack(B[1:3],axis=1);self.BT=atlas.L@BT
        BH=np.stack(B[3:],axis=1)[:,[0,1,1,2]].reshape(len(Y),2,2,-1)
        BH-=np.einsum('naij,njk->naik',Gamma,BT)
        self.BH=self.white_h(BH)
        self.first=self.BT.reshape(-1,M.shape[1]);self.second=self.BH.reshape(-1,M.shape[1])
        self.fact={}
    def white_h(self,H):
        return np.einsum('nai,nbj,nijk->nabk',self.L,self.L,H)
    def region(self,axis,shift):
        L=self.a.D;h=np.tanh((self.x@self.meridian/L-shift)*3.8)
        dh=(1-h*h)[:,None]*(self.T@self.meridian)*(3.8/L)
        return h[:,None]*axis,dh[:,:,None]*axis
    def rates(self,amp,k1,k2):
        s=self.region(self.axes[1],.12);t=self.region(self.axes[2],-.13)
        return tuple(amp*v+k1*a for v,a in zip(self.w,s,strict=True)),tuple(amp*v+k2*a for v,a in zip(self.z,t,strict=True))
    def evaluate(self,s,param):
        a1,a2=weights(s);scale,k1,k2,ell,blend=param
        P,dP=exponential(self.rates_cached[0],a1);Q,dQ=exponential(self.rates_cached[1],a2)
        R=Q@P;dR=dQ@P[:,None]+Q[:,None]@dP
        expected=self.T@R.swapaxes(1,2)
        skewed=np.einsum('naij,nbj->nabi',dR,self.T)
        raw_curl=skewed[:,0,1]-skewed[:,1,0]
        # The symmetric covariant Hessian uses the spatial derivative of the same rotation.
        expected_H=np.einsum('nij,nabj->nabi',R,self.H)+.5*(skewed+skewed.swapaxes(1,2))
        coeff=parent(self.nodes,self.acc,s);z=self.a.Y+self.a.delta(coeff)
        T=z[:,1:3];H=z[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('naij,njd->naid',self.gamma,T)
        e1=(self.L@(expected-T)).reshape(-1,3);e2=self.white_h(expected_H-H).reshape(-1,3)
        k=(ell*self.a.D)**2
        if ell not in self.fact:
            norm=len(T);S=self.first.T@self.first+k*(self.second.T@self.second)+1e-7*norm*np.eye(self.first.shape[1])
            self.fact[ell]=cho_factor(S)
        delta=cho_solve(self.fact[ell],self.first.T@e1+k*(self.second.T@e2))
        out=coeff+blend*self.M@delta
        curl=np.linalg.norm(raw_curl,axis=1)/np.sqrt(np.linalg.det(self.a.h))
        return out,dict(curl_rms=float(np.mean(curl**2)**.5),max_curl=float(curl.max()),
                        projected_first_rms=float(np.mean((self.first@delta-e1)**2)**.5),
                        projected_Hessian_rms=float(np.mean((self.second@delta-e2)**2)**.5))
    @measured('B11_position_projection_at_the_actual_time_with_complete_two_material_frame_derivatives')
    def path(self,ts,param):
        self.rates_cached=self.rates(*param[:3])
        ans=[]
        for s in ts:
            if s==0:ans.append((np.zeros_like(self.nodes[0]),dict(initial_metric_exact=True)))
            else:ans.append(self.evaluate(float(s),param))
        return ans
