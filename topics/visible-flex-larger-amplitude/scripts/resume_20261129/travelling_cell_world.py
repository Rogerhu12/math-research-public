"""Independent physical quadrature of the frozen single-cell family, with true complete rim routing."""
import numpy as np
import ruled_closed_core as rc
import ruled_closed_lip_geometry as geom
import travelling_cell_unit_tangent as tc


class World:
    def __init__(self,sp,family,design,z,level=1.):
        self.sp=sp;self.family=family;self.design=design;self.z=z
        self.height=design["height"];self.radial_q=max(8,round(sp["radial_quadrature"]*level))
        self.step=sp["angular_difference"]/level;self.vstep=.000015/level
        self.donor=tc.Donor(max(80,round(sp["director_divisions"]*level)))
        # Existing primitive for the exact upper core. Its reflection is not
        # used. The lower copy is that same core translated by exactly -.40.
        self.guide=geom.Guide(self.donor,height=self.height,translated=True)
        self.max_root=0.;self.min_root_singular=1e6

    def grid(self,side,local,qs,alpha):
        e=(1,-1)[side];t=local if side==0 else 1-local
        v,vt,vtt=tc.clock(t)
        h=self.step;dv=self.vstep
        v0=np.maximum(0.,v-dv);v1=np.minimum(tc.L,v+dv)
        vs=np.r_[v,v0,v1];a=len(v)
        qq=np.concatenate([qs+j*h for j in (-2,-1,0,1,2)]);n=len(qs)
        p=tc.Beam(self,side,qq,alpha,vs,self.radial_q)
        self.max_root=max(self.max_root,p.error);self.min_root_singular=min(self.min_root_singular,p.minimum_singular)
        f=p.pos[:a].reshape(a,5,n,3);u=p.tangent[:a].reshape(a,5,n,3)
        c=2;f0=f[:,c];v0t=u[:,c];fx=e*vt[:,None,None]*v0t
        fpp=(-f[:,4]+16*f[:,3]-30*f[:,2]+16*f[:,1]-f[:,0])/(12*h*h)
        fp=(f[:,0]-8*f[:,1]+8*f[:,3]-f[:,4])/(12*h)
        fxp=e*vt[:,None,None]*(u[:,0]-8*u[:,1]+8*u[:,3]-u[:,4])/(12*h)
        ss=(p.tangent[2*a:,c*n:(c+1)*n]-p.tangent[a:2*a,c*n:(c+1)*n])/(v1-v0)[:,None,None]
        ss[(v<1e-14)|(v>tc.L-1e-14)]=0.
        fxx=vtt[:,None,None]*v0t+vt[:,None,None]**2*ss
        return np.stack((f0,fx,fp,fxx,fxp,fpp),axis=2)

    def chart(self,piece,local,psi,alpha):
        x,q=np.broadcast_arrays(np.asarray(local),np.asarray(psi));sh=x.shape
        if piece in (0,2):return geom.chart(self.guide,piece,x,q,alpha)
        xx=x.ravel();pp=q.ravel();ux,ix=np.unique(xx,return_inverse=True);uq,iq=np.unique(pp,return_inverse=True)
        side=(piece-1)//2
        if len(ux)*len(uq)>max(4096,4*len(xx)):
            arr=[]
            for i in range(0,len(xx),24):
                use=slice(i,i+24);f=self.grid(side,xx[use],pp[use],alpha)
                arr.append(f[np.arange(len(xx[use])),np.arange(len(xx[use]))])
            return np.concatenate(arr).reshape(sh+(6,3))
        out=np.empty((len(ux),len(uq),6,3))
        for i in range(0,len(uq),12):out[:,i:i+12]=self.grid(side,ux,uq[i:i+12],alpha)
        return out[ix,iq].reshape(sh+(6,3))

    def read(self,x,psi,alpha):
        x,psi=np.broadcast_arrays(np.asarray(x),np.asarray(psi));sh=x.shape;x=np.mod(x.ravel(),4.)
        q=psi.ravel();o=np.empty((len(x),6,3))
        for j in range(4):
            mask=np.floor(x).astype(int)==j
            if np.any(mask):o[mask]=self.chart(j,x[mask]-j,q[mask],alpha)
        return o.reshape(sh+(6,3))
