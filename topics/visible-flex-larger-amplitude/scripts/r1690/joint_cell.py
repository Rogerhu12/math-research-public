"""Joint physical shape and dihedral cell fit with an explicitly shared material tensor."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import two_modes as prev

tau=2*np.pi
def lagrange(t):
    return np.array([2*(t-.5)*(t-1),4*t*(1-t),2*t*(t-.5)])
def project(T):
    # Orthogonal projection onto all joint D8 material tensors on the common grid.
    m=T.mean(axis=0)
    z=np.fft.rfft(m,axis=-1)
    z[...,np.arange(z.shape[-1])%8!=0]=0
    z[[0,2]]=z[[0,2]].real
    z[1]=1j*z[1].imag
    return T-np.fft.irfft(z,n=T.shape[-1],axis=-1)[None]

class Cell:
    def __init__(self,mother,order,nx,nq,times,A,weights,tag):
        self.m=mother.m;self.t=np.asarray(times);self.q=tau*np.arange(nq)/nq
        self.nq=nq;self.wx=weights
        self.x=np.unique(np.r_[np.linspace(0,2.55,nx),np.linspace(2.55,6.,nx//2),
                               np.linspace(6.,14.,nx//2)])
        self.geo=mother.data(self.x);r=self.geo['r'];u=self.geo['u']
        self.E=(-u*r)**2+(prev.L*r*r)**2;self.G=r*r
        self.scale=np.stack((self.E,np.sqrt(self.E*self.G),self.G))
        self.angle=self.t*np.pi/8
        self.time_weights=np.array([lagrange(t) for t in self.t])
        self.shape=[];self.J=[]
        indices=list(range(0,15 if tag=='broad' else 11,2))
        indices+=list(range(self.m-4,self.m+5,2))+[2*self.m]
        for j in sorted(set(indices)):
            b=prev.Basis(self.geo,j,False,order)
            if j==0:
                keep=np.r_[np.arange(b.n),np.arange(2*b.n,3*b.n)]
                b.val=b.val[:,keep];b.dx=b.dx[:,keep];b.dq=b.dq[:,keep]
            self.J.append(j);self.shape.append([b.val,b.dx,b.dq])
        self.blocks=[];self.slices={};self.total=0
        for it in range(3):
            for h,j in enumerate(self.J):
                width=self.shape[h][0].shape[1]
                width2=width*(1+(it==1 and j>0))
                sl=slice(self.total,self.total+width2)
                self.blocks.append((it,h,j,sl,width))
                self.slices[it,h]=sl;self.total+=width2
        self.cuts=[]
        # R at q=0 minus R at q=pi/2 on the input is fixed at its full baseline value.
        # Preserve the high modal radial coefficient at the waist at each interpolation node.
        for it in range(3):
            rows=[np.zeros(self.total) for k in range(3)]
            for jt,h,j,sl,width in self.blocks:
                if jt!=it:continue
                fac=1 if j==0 else 2
                row=self.shape[h][0][0,:,0].real*fac
                if it==0:
                    rows[0][sl.start:sl.start+width]=(1-np.cos(j*np.pi/2))*row
                if j==self.m:
                    rows[1][sl.start:sl.start+width]=row
                    if sl.stop-sl.start>width:
                        rows[2][sl.start+width:sl.stop]=row
            self.cuts.extend(r for r in rows if np.linalg.norm(r)>1e-12)
        C=np.array(self.cuts)
        self.C=C;self.R=C.T@np.linalg.pinv(C@C.T)
        self.raw=[];self.raw_shape=[]
        scale=.36/self.m**2
        for t,ang in zip(self.t,self.angle):
            X,Y=prev.raw(self.geo,self.q-ang,np.pi/2*np.sin(np.pi*t),scale)
            self.raw.append([v+A*w for v,w in zip(X,Y)])
        self.raw=np.array(self.raw)
    def feasible(self,v):
        return v-self.R@(self.C@v)
    def fields(self,v,which):
        v=self.feasible(v)
        nt,nx,nq=len(self.t),len(self.x),self.nq
        z=np.zeros((nt,len(which),nx,nq//2+1,3),complex)
        for it,h,j,sl,w in self.blocks:
            c=v[sl][:w]
            if sl.stop-sl.start>w:c=c+1j*v[sl][w:]
            phase=self.time_weights[:,it]*np.exp(-1j*j*self.angle)
            for k,iderv in enumerate(which):
                f=np.einsum('xab,a->xb',self.shape[h][iderv],c)
                z[:,k,:,j,:]+=phase[:,None,None]*f[None]
        return nq*np.fft.irfft(z,n=nq,axis=3)
    def back(self,grad,which):
        z=np.fft.rfft(grad,axis=3)
        out=np.zeros(self.total)
        for it,h,j,sl,w in self.blocks:
            ans=np.zeros(w,complex)
            factor=1 if j==0 else 2
            phase=self.time_weights[:,it]*np.exp(1j*j*self.angle)
            for k,iderv in enumerate(which):
                f=np.einsum('t,txb->xb',phase,z[:,k,:,j,:])
                ans+=factor*np.einsum('xab,xb->a',self.shape[h][iderv].conj(),f)
            out[sl.start:sl.start+w]=ans.real
            if sl.stop-sl.start>w:out[sl.start+w:sl.stop]=ans.imag
        return self.feasible(out)
    def states(self,v,with_xyz=False):
        which=[0,1,2] if with_xyz else [1,2]
        f=self.raw[:,which]+self.fields(v,which)
        U,V=f[:,-2],f[:,-1]
        T=np.stack((prev.dot(U,U),prev.dot(U,V),prev.dot(V,V)),axis=1)
        return f,T
    def residual(self,v):
        f,T=self.states(v)
        return project(T/self.scale[None,:,:,None]).ravel(),f
    def operator(self,f):
        U,V=f[:,-2],f[:,-1];nt,nx,nq=U.shape[:3]
        scales=self.scale[None,:,:,None]
        def mv(w):
            pert=self.fields(w,[1,2]);du,dv=pert[:,0],pert[:,1]
            T=np.stack((2*prev.dot(U,du),prev.dot(U,dv)+prev.dot(V,du),2*prev.dot(V,dv)),axis=1)
            return project(T/scales).ravel()
        def rmv(y):
            g=project(np.asarray(y).reshape(nt,3,nx,nq))/scales
            g=g[...,None]
            du=2*g[:,0]*U+g[:,1]*V;dv=g[:,1]*U+2*g[:,2]*V
            return self.back(np.stack([du,dv],axis=1),[1,2])
        return LinearOperator((nt*3*nx*nq,self.total),matvec=mv,rmatvec=rmv,dtype=float)
    def audit(self,v):
        f,T=self.states(v,True);p=f[:,0]
        E,F,G=T[0];det=E*G-F*F
        if det.min()<=0:raise ValueError('rank loss in actual input metric')
        def compare(t):
            a,b,c=t
            z=c/G;off=(b-F*z)/np.sqrt(det)
            xx=(G*a-2*F*b+F*F*c/G)/det
            return .5*abs(xx+z-2)+np.hypot(.5*(xx-z),off)
        rows=[float(compare(t).max()) for t in T]
        rotated=np.roll(T[0],self.nq//8,axis=-1)
        symmetry=float(compare(rotated).max())
        norm0=float(2*np.max(np.linalg.norm(p[0],axis=-1)))
        high=abs(np.fft.rfft(p[0,0,:,0])[self.m])*2/self.nq
        sample=2*np.max(np.linalg.norm(p,axis=-1),axis=(1,2))
        union=float(np.max(np.abs(project(T/self.scale[None,:,:,None]))))
        # Oriented normal, principal curvature, and polar support in the physical world frame.
        # Azimuth differentiation uses both the Fourier generator and the rotating-frame generator.
        U,V=f[:,1],f[:,2]
        def azimuth(W):
            k=np.arange(self.nq//2+1)
            z=np.fft.rfft(W,axis=2)*((1j*k)[None,None,:,None])
            dw=np.fft.irfft(z,n=self.nq,axis=2)
            dw[...,0]-=W[...,1];dw[...,1]+=W[...,0]
            return dw
        normal=np.cross(V,U)
        normal/=np.linalg.norm(normal,axis=-1)[...,None]
        a=prev.dot(normal,np.gradient(U,self.x,axis=1,edge_order=2))
        b=prev.dot(normal,azimuth(U));c=prev.dot(normal,azimuth(V))
        et,ft,gt=T[:,0],T[:,1],T[:,2]
        dett=et*gt-ft*ft
        if np.min(dett)<=0:raise ValueError('rank loss in a sampled moving surface')
        H=(a*gt-2*b*ft+c*et)/(2*dett)
        K=(a*c-b*b)/dett
        curve=abs(H)+np.sqrt(np.maximum(0,H*H-K))
        support=prev.dot(normal,p)
        return dict(max_abs_curvature_sample=curve.max(axis=(1,2)).tolist(),
                    max_abs_curvature_through_x8=curve[:,self.x<=8].max(axis=(1,2)).tolist(),
                    min_support_sample=support.min(axis=(1,2)).tolist(),
                    min_normalized_rank=np.min(dett/(self.E*self.G)[None,:,None],axis=(1,2)).tolist(),
                    times=self.t.tolist(),sampled_twice_initial_radius=norm0,
                    material_witness_ratio_sample=.664/norm0,all_time_gram=rows,
                    D8_initial_gram=symmetry,sampled_twice_radius_each_phase=sample.tolist(),
                    high_waist_coefficient=float(high),all_projected_rows=union)
def main():
    tag=os.environ['CELL_WORD']
    m=38;lam=.015427137810255242
    mother=prev.Mother(m,lam,False)
    order,nx,nq,maximum,inner=(7,23,160,13,35) if tag=='compact' else (10,34,192,18,48)
    times=np.array([0.,.25,.5,.75,1.])
    fit=Cell(mother,order,nx,nq,times,.332,None,tag)
    audit=Cell(mother,order,2*nx+1,2*nq,np.linspace(0,1,11),.332,None,tag)
    p=np.zeros(fit.total);history=[];op=None
    for it in range(maximum+1):
        residual,f=fit.residual(p)
        score=np.linalg.norm(residual);worst=float(np.max(abs(residual)))
        row=dict(iteration=it,l2=float(score),max=worst);history.append(row)
        print('CELL_PROGRESS',json.dumps(row),flush=True)
        if it==maximum:break
        op=fit.operator(f)
        if it==0:
            rng=np.random.default_rng(1901)
            v=rng.normal(size=op.shape[1]);y=rng.normal(size=op.shape[0])
            a=np.dot(op@v,y);b=np.dot(v,op.rmatvec(y))
            adj=abs(a-b)/max(1,abs(a),abs(b));row['adjoint_audit']=float(adj)
            if adj>2e-9:raise ValueError('linearized adjoint audit')
        dx=lsmr(op,-residual,damp=.045,atol=2e-7,btol=2e-7,maxiter=inner)[0]
        step=min(1.,.13/max(np.max(abs(dx)),1e-12))
        while step>1/512:
            v=fit.feasible(p+step*dx);trial,_=fit.residual(v)
            if np.linalg.norm(trial)<score:
                p=v;row['step']=float(step);break
            step/=2
        if step<=1/512:
            row['stop']='frozen line-search guard';break
    result=dict(word=tag,primary=m,lambda_value=lam,physical_amplitude=.332,
                train=[order,nx,nq,maximum,inner],source_overlap=mother.check,
                controls=fit.total,iterations=history,world=audit.audit(p))
    Path('common_cell.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    np.savez_compressed('common_cell.npz',control=p)
    print('PHYSICAL_CELL',json.dumps(result['world'],allow_nan=False),flush=True)
if __name__=='__main__':main()
