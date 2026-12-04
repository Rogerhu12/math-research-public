"""A full marked Cartesian annulus with fixed boundary jets and free interior mirrors."""
from collections import OrderedDict
import numpy as np
from scipy.interpolate import BPoly, BSpline
from scipy.linalg import lstsq
from scipy.sparse import csr_matrix, hstack, vstack, eye
from scipy.optimize import linprog
import r938_solve_the_complete_fixed_material_bridge_on_the_spindle_cut_with_strict_registered_frame_margins as prev
from r938_transport_the_two_physical_rims_without_a_short_position_collar_and_restore_the_transverse_mirror_jet import physical_weights
real=prev.real
ORD=real.ORD
Q=np.pi/2


def radial_space(L,breaks):
    edges=np.asarray(breaks)*L
    if edges[0]!=0 or edges[-1]!=L or np.min(np.diff(edges))<=0:raise ValueError('Physical radial control breaks')
    t=np.r_[[0.]*3,edges,[L]*3];n=len(t)-4
    return BSpline(t,np.eye(n)[:,3:-3],3,extrapolate=False)


def coefficient(samples,u,count):
    n=len(u);step=2*np.pi/n
    if 2*count>=n or np.max(np.abs(u-(u[0]+step*np.arange(n))))>1e-12:
        raise ValueError('A fixed full uniform angle register below Nyquist is required')
    k=np.arange(count+1)
    C=(2./n)*np.fft.rfft(samples,axis=-2)[...,:count+1,:]
    C[...,0,:]*=.5
    return C*np.exp(-1j*k*u[0])[:,None]


def parity(C):
    m=np.arange(C.shape[-2])
    ans=np.zeros_like(C);ans[...,1::2,0]=C[...,1::2,0].real
    ans[...,1::2,1]=1j*C[...,1::2,1].imag
    ans[...,::2,2]=C[...,::2,2].real
    return ans


class TwoRims:
    """A position built directly from the raw, unprojected Cartesian traces of each entire rim."""
    def __init__(self,body,L,op):
        self.body,self.L=body,L;N=op['port_fourier_nodes'];self.k=np.arange(op['port_fourier_modes']+1)
        u=2*np.pi*np.arange(N)/N
        self.C=[coefficient(d[:,0],u,len(self.k)-1) for d in body.ends(u)]
        q=op['frequency_width_scales'];wid=(L,L,op['acceleration_width'])
        self.width=[a/(1+self.k/b) for a,b in zip(wid,q,strict=True)]
        self.tail=[a/(1+len(self.k)/b) for a,b in zip(wid,q,strict=True)]
        self.cache=OrderedDict()

    def angular(self,u):
        key=u.tobytes()
        if key not in self.cache:
            d=self.body.ends(u);A=np.stack([np.exp(1j*u[:,None]*self.k)*(1j*self.k)**j for j in range(3)])
            tail=[raw-np.einsum('jum,imd->ijud',A,C,optimize=True).real for raw,C in zip(d,self.C,strict=True)]
            self.cache[key]=A,tail
            if len(self.cache)>14:self.cache.popitem(last=False)
        return self.cache[key]

    def position(self,s,u):
        A,tail=self.angular(u);out=np.zeros((6,len(s),len(u),3))
        for h,C in enumerate(self.C):
            for k in range(3):
                W=np.stack([physical_weights(t,self.L,h,k,self.width[k]) for t in s],axis=1)
                D=np.stack([prev.root.proto.radial_card(t,self.L,h,self.tail[k],k) for t in s],axis=1)
                for r,(i,j) in enumerate(ORD):
                    out[r]+=np.einsum('sm,um,md->sud',W[i],A[j],C[k],optimize=True).real
                    out[r]+=D[i,:,None,None]*tail[h][k,j]
        return out


class Return:
    def __init__(self,old,rims,op):
        self.raw=rims;self.op=op;self.L=rims.L;self.m=np.arange(op['modes']+1)
        self.s=np.asarray(old['s']);u0=np.asarray(old['u'])
        idx=np.flatnonzero(np.min(abs(u0[:,None]-np.arange(4)[None,:]*Q),axis=1)>1.e-12)
        u=u0[idx];t=self.s
        X=np.asarray(old['six'])[[0,1,3]][:,:,idx]
        R=rims.position(t,u)[[0,1,3]]
        C=coefficient(X-R,u,len(self.m)-1)
        self.endpoint_error=np.max(abs(C[:,[0,-1]]),axis=(1,2,3)).tolist()
        self.omitted=np.max(abs(C-parity(C)),axis=(1,2,3)).tolist()
        C=parity(C);C[:,[0,-1]]=0.
        self.hermite=BPoly.from_derivatives(t,np.moveaxis(C,0,1))
        self.spline=radial_space(self.L,op['smooth_breaks']);self.fits={}
        B=[self.spline(t,nu=i) for i in range(3)];cell=np.diff(t)
        w=np.sqrt(np.r_[cell[0]/2,(cell[:-1]+cell[1:])/2,cell[-1]/2]/self.L)
        for scale in op['radial_scales']:
            if scale==0:continue
            # The fit ignores the failed source's second derivative in the objective.
            # The new pole-free radial basis already vanishes through order two at both rims.
            A=np.vstack((w[:,None]*B[0],scale*w[:,None]*B[1],scale**2*w[:,None]*B[2]))
            data=np.concatenate((C[0],scale*C[1],np.zeros_like(C[0])))
            dst=data*np.tile(w,3)[:,None,None]
            co,_,rank,_=lstsq(A,dst.reshape(len(dst),-1),lapack_driver='gelsd')
            if rank!=A.shape[1]:raise ValueError('A released meridian smoothing basis lost rank')
            self.fits[scale]=co.reshape(A.shape[1],len(self.m),3)

    def position(self,s,u,angular,radial):
        out=self.raw.position(s,u)
        F=np.exp(1j*u[:,None]*self.m[None,:]) * np.exp(-.5*(angular*self.m)**2)[None,:]
        for i in range(3):
            C=self.hermite(s,nu=i) if radial==0 else np.einsum('sr,rmc->smc',self.spline(s,nu=i),self.fits[radial])
            for j in range(3-i):
                r=ORD.index((i,j));out[r]+=np.einsum('smc,um->suc',C,F*(1j*self.m)**j,optimize=True).real
        return out


class Released(real.FixedMaterial):
    """Reflection-equivariant positions. No value, speed or curvature is clamped on an interior mirror."""
    def __init__(self,s,u,p,W,bsp,mode,donors,H):
        self.s,self.u,self.p,self.base,self.H=s,u,p,W,H
        self.rad=np.stack([bsp(s,nu=i) for i in range(3)]);m=np.arange(mode)
        k=np.stack((2*m+1,2*m+1,2*m),axis=1);phase=u[:,None,None]*k[None]
        self.ang=np.stack([np.stack((np.cos(phase[:,:,0]+j*Q),np.sin(phase[:,:,1]+j*Q),
                                    np.cos(phase[:,:,2]+j*Q)),axis=-1)*k**j for j in range(3)])
        self.unknown_shape=(self.rad.shape[2],mode,3);self.n=int(np.prod(self.unknown_shape))
        self.static_X,self.static_N=donors

    def surface(self,y):
        W=self.base.copy();co=y.reshape(self.unknown_shape)
        for k,(i,j) in enumerate(ORD):
            W[k]+=np.einsum('sr,rmc,umc->suc',self.rad[i],co,self.ang[j],optimize=True)
        return W

    def rows(self,ids,weight):
        ix,iu=np.divmod(np.asarray(ids,dtype=int),len(self.u))
        m=np.zeros((len(ix),*self.unknown_shape))
        for k,(i,j) in enumerate(ORD):
            if np.any(weight[:,k]):
                m+=np.einsum('nr,nmc,nc->nrmc',self.rad[i,ix],self.ang[j,iu],weight[:,k],optimize=True)
        return m.reshape(len(ix),self.n)


def peaks(rep):
    if not rep.get('regular'):return np.full(4,np.inf)
    return np.maximum(0.,[max(v['value'] for v in rep['metric']),max(v['value'] for v in rep['curvature']),
        max(v['maximum'] for v in rep['signed_balls']),rep['maximum_radius']['value']])


def direction(layouts,z,op,R,trust):
    keys=('metric','curvature','balls','sphere');n=len(z);S=[];v=[];means=[];stats={}
    for name,grid in layouts:
        r,sys,_=grid.inspect(z,R,True,op)
        if not r.get('regular'):return None,dict(status='nonregular')
        A,b,t=sys;M=np.zeros((len(b),4))
        for i,tag in enumerate(t):M[i,keys.index(tag)]=-1.
        S.append(hstack((csr_matrix(A*trust),csr_matrix(M),csr_matrix((len(b),n)))))
        v.append(-b);means.append(peaks(r));stats[name]={k:t.count(k) for k in keys}
    A0=eye(n);Z=csr_matrix((n,4));S.extend((hstack((A0,Z,-A0)),hstack((-A0,Z,-A0))))
    v.extend([np.zeros(n)]*2);old=np.max(means,axis=0);d=np.array(op['peak_offsets'])
    w=np.array(op['weights'])/(d+old)
    ans=linprog(np.r_[np.zeros(n),w,np.full(n,op['regularization']/n)],A_ub=vstack(S,format='csr'),
        b_ub=np.concatenate(v),bounds=[(-1.,1.)]*n+[(0.,None)]*4+[(0.,1.)]*n,method='highs')
    rec=dict(status=ans.message,rows_by_layout=stats,physical_columns=n,current=old.tolist(),epigraph=None)
    if not ans.success:return None,rec
    rec['epigraph']=ans.x[n:n+4].tolist();rec['objective']=float(ans.fun)
    return trust*ans.x[:n],rec
