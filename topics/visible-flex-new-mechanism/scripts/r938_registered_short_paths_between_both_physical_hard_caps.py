"""Hard-cap orientation and explicit comparison paths in the selected reference's entire metric."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import field,layout,EXT,R,EPS
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import norm
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import rotation_differential,time_basis

class Paths:
    def __init__(self,order,na):
        k0,k1,k2,k3,end=layout();last=end-1
        cuts=np.unique([EXT,k0,k0+EPS,k1-EPS,k1,k2,k2+EPS,k3-EPS,k3,last,
                        k1+(k2-k1)/32,k2-(k2-k1)/32])
        s=np.unique(np.concatenate([np.linspace(a,b,max(2,int(np.ceil((b-a)/.06))+1))
                                    for a,b in zip(cuts[:-1],cuts[1:])]))
        p=np.arange(na)*2*np.pi/na
        self.s=s;self.p=p;v,w=np.polynomial.legendre.leggauss(order)
        v=(v+1)/2;w=w/2;d=np.diff(s);a=np.arange(na)
        redges=np.empty((len(d),na));aedges=np.empty((len(s),na))
        for i0 in range(0,len(d),8):
            ds=d[i0:i0+8];ts=s[i0:i0+len(ds),None]+ds[:,None]*v
            Y=field(ts.ravel(),p,0.);speed=norm(Y[:,:,1]).reshape(len(ds),order,na)
            redges[i0:i0+len(ds)]=np.einsum('r,rki,k->ri',ds,speed,w)
        pp=p[:,None]+(2*np.pi/na)*v
        for i0 in range(0,len(s),8):
            Y=field(s[i0:i0+8],pp.ravel(),0.)
            speed=norm(Y[:,:,2]).reshape(len(Y),na,order)
            aedges[i0:i0+len(Y)]=(2*np.pi/na)*np.einsum('rik,k->ri',speed,w)
        ids=np.arange(len(s)*na).reshape(len(s),na)
        fr=np.r_[ids[:-1].ravel(),ids.ravel()];to=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
        vals=np.r_[redges.ravel(),aedges.ravel()];sz=ids.size
        graph=coo_matrix((np.r_[vals,vals],(np.r_[fr,to],np.r_[to,fr])),shape=(sz,sz)).tocsr()
        self.length=dijkstra(graph,directed=False,indices=a)[:,-na:];self.hard={}
    def read(self,t,q,tau):
        if t not in self.hard:
            z=field(np.array([EXT,self.s[-1]]),self.p,t);cv=np.cross(z[:,:,1],z[:,:,2])
            self.hard[t]=z[:,:,0],cv/norm(cv)[:,:,None]
        (P,B),(N,M)=self.hard[t];x=np.tensordot(time_basis(t),q[:,-2:],axes=1)
        rot,J=rotation_differential(x[0]);A=P@rot.T+x[1];nf=N@rot.T
        delta=B[None,:,:]-A[:,None,:];dist=norm(delta);direction=delta/np.maximum(1.e-15,dist[:,:,None])
        def debit(h):
            angle=np.arcsin(np.clip(abs(h),0,1));rem=np.maximum(angle-dist/(2*tau),0.)
            return tau*(angle-np.sin(angle)-rem+np.sin(rem))
        dot1=np.einsum('ijk,ik->ij',direction,nf);dot2=np.einsum('ijk,jk->ij',direction,M)
        normal_debt=debit(dot1)+debit(dot2)
        excess=dist+normal_debt-np.sqrt(1+2.e-6)*self.length
        # The two opposed interior/exterior centers have disjoint radius-tau balls.
        c1=2*tau-norm((A-tau*nf)[:,None,:]-(B+tau*M)[None,:,:])
        c2=2*tau-norm((A+tau*nf)[:,None,:]-(B-tau*M)[None,:,:])
        i,j=np.unravel_index(np.argmax(excess),excess.shape)
        return np.stack((excess,c1,c2)),dict(upper_angle=float(self.p[i]),lower_angle=float(self.p[j]),
            endpoint_chord=float(dist[i,j]),endpoint_tangent_debt=float(normal_debt[i,j]),
            path_quadrature=float(self.length[i,j]),length_excess=float(excess[i,j]),
            worst_opposite_center_overlaps=[float(c1.max()),float(c2.max())])
