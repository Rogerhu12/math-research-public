"""Finite principal-curvature cones on the actual strip supports of the coupled R937 solve."""
import numpy as np
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import square_envelope
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT

class ShellCorners:
    def __init__(self,space,observers,radius):
        rings=np.unique(np.r_[*[z.t for z in observers],.051875,.3005013020833333,.34772668087121206,.408125,.41106209590517245,
            *[float(l)+(float(r)-float(l))*np.array([.075,.17,.30,.43,.57,.70,.83,.925])
              for l,r in space.g.intervals]])
        rings=rings[(rings>LEFT)&(rings<RIGHT)]
        p=np.arange(27)*(2*np.pi/27);tt,pp=np.meshgrid(rings,p,indexing='ij')
        pp=(pp+.35*np.sin(np.arange(len(rings)))[:,None])%(2*np.pi)
        self.labels=np.column_stack((tt.ravel(),pp.ravel()));self.tau=float(radius)
        scalar=[];jac=[];frame=[];df=[];limit=[]
        for labels in np.array_split(self.labels,max(1,(len(self.labels)+95)//96)):
            t,p=labels.T;Y=space.field(t,p);B=space.basis(t,p)
            for y,z in zip(Y,B,strict=True):
                # Expand the real 80 scalar functions into their three independent
                # physical axes in exactly the same order as q.reshape(-1).
                cols=np.einsum('ik,ab->iakb',z,np.eye(3)).reshape(6,3,-1)
                h=square_envelope(y,cols)
                scalar.append(h['corners']);jac.append(h['dir']);frame.append(h['frame']);df.append(h['dframe'])
                limit.append(max(abs(h['k'])))
        self.old=np.asarray(scalar);self.dy=np.asarray(jac);self.G=np.asarray(frame);self.dG=np.asarray(df)
        self.prior=np.array(limit);self.cap=np.maximum(1.,self.tau*self.prior)
        self.rho=.94+.06*np.minimum(1.,self.tau*self.prior)
        self.n=self.dG.shape[-1]

    def cuts(self,step,number=16):
        x=step[:self.n];m=step.size+1;out=[];rhs=[]
        F=self.G+np.einsum('nijk,k->nij',self.dG,x)
        ev,U=np.linalg.eigh(F);v=U[:,:,0];floor=self.rho-ev[:,0]
        ix=np.argsort(floor)[-number:]
        f=-np.einsum('ni,nijk,nj->nk',v[ix],self.dG[ix],v[ix],optimize=True)
        A=np.zeros((len(ix),m));A[:,:self.n]=f;out.append(A);rhs.append(f@x-floor[ix])
        corners=self.old+np.einsum('nabk,k->nab',self.dy,x,optimize=True)
        size=np.linalg.norm(corners,axis=2);debt=self.tau*size-(self.cap*self.rho**2)[:,None]
        for j in range(4):
            ix=np.argsort(debt[:,j])[-number:]
            f=self.tau*np.einsum('ni,nik->nk',corners[ix,j]/np.maximum(size[ix,j,None],1.e-30),self.dy[ix,j],optimize=True)
            A=np.zeros((len(ix),m));A[:,:self.n]=f;out.append(A);rhs.append(f@x-debt[ix,j])
        i,j=np.unravel_index(np.argmax(debt),debt.shape)
        return out,rhs,dict(max_frame_deficit=float(floor.max()),max_corner_deficit=float(debt[i,j]),
                             worst_material=self.labels[i].tolist(),corner=int(j),raw_sites=len(floor))
