"""One new whole-band pose fit to the two leg distance windows and both endpoint tangent planes."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import r938_insert_a_true_constant_speed_nonround_cylinder_between_two_registered_polar_rims_and_compute_its_separation_cost as core


class WindowSearch:
    def __init__(self,c,points,normals,hard,poly,r):
        self.c,self.hard,self.poly,self.r=c,hard,poly,r
        self.points=points;self.normals=normals
        n=len(points[0]);self.u=2*np.pi*np.arange(n)/n
        self.marks=np.arange(n)
        self.angles=np.asarray([(i+j)%n for j in self.marks for i in self.marks]).reshape(n,n)

    def shape(self,x):
        c=self.c
        R=Rotation.from_rotvec(x[3:6]).as_matrix()@c.R
        return c.center+x[:3],R,*x[6:9]

    def losses(self,d,rays,N,other):
        # Each shortest surface geodesic can spend at least half its chord on each end.
        alpha=np.arcsin(np.clip(abs(np.sum(rays*N[:,None],axis=-1)),0.,1.))
        beta=np.arcsin(np.clip(abs(np.sum(rays*other[None,:],axis=-1)),0.,1.))
        loss=0.
        for p in (alpha,beta):
            z=np.maximum(p-d/(2*self.r),0.)
            loss=loss+self.r*((p-np.sin(p))-(z-np.sin(z)))
        return loss

    def read(self,x):
        center,R,P,b,e=self.shape(x);axis=R[:,2];r=self.r
        G,T,_=core.section(self.u+self.c.phase,e,P)
        local=np.c_[G.real,G.imag,np.zeros(len(G))]
        outward=np.c_[T.imag,-T.real,np.zeros(len(T))]/P
        n=outward@R.T;xyz=center+local@R.T
        metrics=[]
        for i in (0,1):
            V=xyz+(i-.5)*b*axis;X=self.points[i]
            diff=V[None]-X[:,None];d=np.linalg.norm(diff,axis=-1)
            rays=diff/np.maximum(d[...,None],1e-12)
            estimate=d+self.losses(d,rays,self.normals[i],n)
            label=min(float(estimate[self.marks[None,:],(sign*self.angles)%len(X)].max(axis=1).min()) for sign in (-1,1))
            near=float(d.min());t=near/(2*r)
            # Linear continuation is used only in the pose objective past the short-chord radius.
            U=2*r*np.arcsin(min(t,.998))+max(t-.998,0.)*2*r/.063
            gap=np.min((X-center)@axis)*(2*i-1)-b/2 if i else -np.max((X-center)@axis)-b/2
            metrics.append((label,U,float(gap)))
        Y,N=self.hard;Y=(Y-center)@R;N=N@R
        normals=outward[:,:2];horiz=local[:,:2]
        tube=[]
        for sg in (-1,1):
            for fixed,oval in ((Y,horiz+sg*r*normals),(Y+sg*r*N,horiz),
                               (Y+sg*r*N,horiz-sg*r*normals)):
                distances=np.hypot(cdist(fixed[:,:2],oval),np.maximum(abs(fixed[:,2])-b/2,0.)[:,None])
                required=2*r if fixed is not Y and oval is not horiz else r
                tube.append(float(distances.min()-required))
        qi=self.poly.q[::13];f=qi@R;bound=np.max(horiz@f[:,:2].T,axis=0)+P*np.pi/len(G)*np.linalg.norm(f[:,:2],axis=1)
        room=float(np.min(self.poly.u[::13]-self.poly.b[::13]-qi@center-bound-b/2*abs(f[:,2])))
        return np.asarray(metrics),tube,room

    def cost(self,x):
        m,t,room=self.read(x)
        deficit=m[:,0]-m[:,1]
        return (3*np.maximum(deficit+.025,0).sum()+.13*max(deficit)
                +1.8*max(0.,.026-min(t))+2.*max(0.,.045-min(m[:,2]))+2.8*max(0.,.005-room)
                +.035*np.sum(x[:6]**2)+.05*(x[6]-self.c.P)**2)

    def choose(self,budget,initial,seed):
        c=self.c
        ranges=[(-.19,.19),(-.19,.19),(-.26,.26),(-.40,.40),(-.40,.40),(-1.03,1.03),
                (.65,1.11),(.085,.34),(.008,.195)]
        sol=minimize(self.cost,np.r_[initial,c.P,seed,c.e],method='Powell',bounds=ranges,
                     options=dict(maxfev=budget,xtol=.0012,ftol=.0003))
        center,R,P,b,e=self.shape(sol.x)
        matrix,q=core.rational_rotation(R);v=b/(c.s1-c.s0)
        out=core.Cylinder(np.rint(center*2**28)/2**28,matrix,q,float(e),float(P),c.phase,c.s0,c.s1,float(v))
        m,t,room=self.read(sol.x)
        return out,dict(fitted=[*center,P,b,e],rotation_vector=sol.x[3:6].tolist(),
                 calls=int(sol.nfev),objective=float(sol.fun),proposal_legs=m.tolist(),hard_proposal=t,slab_proposal=room)
