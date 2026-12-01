"""One physical Cartesian field composed with an axial diffeomorphism on its actual implicit material."""
from functools import lru_cache
import numpy as np
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock,extra,metric
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import Ambient,cofactor
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import basis
from r938_complete_physical_observations_with_two_moving_endpoints_of_the_coherent_sphere import DesignShell

class Motion(Ambient):
    def __init__(self,base,parent_at,design,vpatch,gpatch):
        self.base=base;self.parent_at=parent_at;self.design=design
        self.vpatch=vpatch;self.gpatch=gpatch
        self.v=None;self.g=None;self.shrink=0.
    def select(self,v,g,d):
        self.v=v;self.g=g;self.shrink=float(d)
    def dilation(self,t):return 1.
    def static(self,M):
        return M,self.base.static(M),basis(M,self.vpatch,True),basis(M,self.gpatch,False)

    def coefficients(self,t):
        return np.concatenate((self.parent_at(t),extra(self.design,t)))
    def at(self,M,t,q):
        return self.base.physical(self.base.static(M),t,q)[0]
    def field(self,setup,t,cached_parent=None,grad=False):
        M,base,V,B=setup;w=clock(float(t),3);v=w@self.v;g=np.einsum('t,tkd->kd',w,self.g)
        shift=V@v
        use=np.any(shift!=0.,axis=1)
        X=M.copy();X[:,:,0]+=shift
        q=self.coefficients(t)
        if cached_parent is None:
            Y=self.base.physical(base,t,q)[0]
        else:Y=cached_parent.copy()
        F=B
        if np.any(use):
            Y[use]=self.at(X[use],t,q);F=B.copy();F[use]=basis(X[use],self.gpatch,False)
        scale=1.-self.shrink*t**3
        Y=scale*Y+F@g
        if not grad:return Y
        # At fixed material, differentiate the registered first derivatives by using
        # the original field's actual u and mixed u,coordinate second derivatives.
        active=np.any(V[:,:3]!=0.,axis=(1,2))
        dv=np.zeros((len(M),2,V.shape[2],3))
        if np.any(active):
            A=X[active]
            F0=None
            for m in (0,1):
                seeds=np.zeros_like(A);seeds[:,0]=A[:,0];seeds[:,1,0]=1.;seeds[:,2]=A[:,1+m]
                radial=scale*self.at(seeds,t,q)+basis(seeds,self.gpatch,False)@g
                if F0 is None:F0=radial[:,1]
                dv[active,m]=radial[:,4,None,:]*V[active,0,:,None]+F0[:,None,:]*V[active,1+m,:,None]
        return Y,dv,F
    @lru_cache(maxsize=2048)
    def setup_pair(self,one,two,order):
        return Ambient.setup_pair.__wrapped__(self,one,two,order)
    def shape_basis(self,setup,t):
        M,_,V,B=setup;d=V@(clock(float(t),3)@self.v)
        active=np.any(d!=0.,axis=1)
        if not np.any(active):return B
        A=M[active].copy();A[:,:,0]+=d[active]
        out=B.copy();out[active]=basis(A,self.gpatch,False)
        return out

    def pair(self,one,two,t,unused,tau,order=8,derivative=False):
        data=self.setup_pair(tuple(one),tuple(two),order)
        if data is None or data['one_material_point']:return None
        line=self.field(data['line_seeds'],t);source=self.field(data['source_seeds'],t)
        J=source[:,1].T;cof=cofactor(J);c=cof@data['nu'];cn=np.linalg.norm(c)
        if not cn>0:raise ArithmeticError('registered source tangent plane is singular')
        U=data['weights']@line[:,1]
        integral=(data['weights']*(1-data['times']))@line[:,3]
        I=float(c@integral+(J[:,0]@cof[:,0])*data['source_flux']);sq=float(U@U)
        gradients=()
        if derivative and sq>0:
            B=self.shape_basis(data['line_seeds'],t)
            sB=self.shape_basis(data['source_seeds'],t)
            grad=sB[:,1].T
            ddet=grad@cof.T;dc=np.zeros((len(grad),3,3))
            for axis in range(3):
                j,k=(axis+1)%3,(axis+2)%3
                dc+=data['nu'][axis]*(grad[:,j,None,None]*np.cross(np.eye(3),J[:,k])[None]+
                            grad[:,k,None,None]*np.cross(J[:,j],np.eye(3))[None])
            w=data['weights'];bu=w@B[:,1];bv=(w*(1-data['times']))@B[:,3]
            dI=dc@integral+bv[:,None]*c+ddet*data['source_flux']
            den=cn*sq;dden=(dc@(c/cn))*sq+2*cn*bu[:,None]*U
            gradients=[(sg*2*tau*I/den,sg*2*tau*(dI-(I/den)*dden)/den) for sg in (-1,1)]
        return gradients,dict(normalized_cofactor=(c/cn).tolist(),average_tangent_squared=sq,
                       signed_physical_projection_per_material_length_squared=I/cn)

class Observed:
    def __init__(self,prior,motion):
        self.prior=prior;self.motion=motion;M=prior.mesh.material
        self.raw=M
        # All unchanged material rows use the parent mesh's already-defined position
        # basis for its exact 3-return state. The original ambient basis for these rows
        # is only needed on an actual mapped support.
        self.setup=(M,None,basis(M,motion.vpatch,True),basis(M,motion.gpatch,False))
        self.wide=self.received(0.)
        self.view=object.__new__(DesignShell)
        self.view.mesh=prior.mesh;self.view.labels=prior.labels;self.view.near=prior.near;self.view.by=prior.by
        self.view.reference=self.wide;self.view.tau=prior.tau;self.view.ambient=motion
        self.view.parent_at=lambda t:np.empty((0,3));self.view.parent=lambda t:self.current
        self.view.bernstein=np.zeros((len(M),6,0));self.empty=np.zeros((4,0,3))

    @lru_cache(maxsize=64)
    def received(self,t):
        prior=self.prior
        return prior.ambient.dilation(t)*prior.parent(t)+prior.bernstein@extra(self.motion.design,t)

    def geometry(self,t,gradient):
        return self.motion.field(self.setup,t,self.received(t),gradient)
    def observe(self,t,gradient=False,only_gram=False):
        value=self.geometry(t,gradient)
        self.current=value[0] if gradient else value
        if only_gram:
            v,_=metric(self.wide,self.current)
            return v['maximum_operator_error'],v['least_eigenvalue']
        r,packet=self.view.evaluate(t,self.empty)
        r['registered_geometry']=True
        return r,packet,(value[1:] if gradient else None)

def rows(net,t,packet,tangent,number):
    dv,B=tangent;Y=packet['Y'];T=Y[:,1:3];W=packet['W'];Z=W@T;ev,V=np.linalg.eigh(Z@Z.transpose(0,2,1))
    vrows=[];w=clock(t,3)[1:];rad=net.prior.tau
    for side in (0,1):
        residual=ev[:,side]-1.
        for i in np.argsort(-abs(residual))[:number]:
            u=V[i,:,side]@W[i];d=u@T[i]
            jv=2*np.einsum('i,ikd,d->k',u,dv[i],d)
            jg=2*np.outer(u@B[i,1:3],d)
            sg=np.sign(residual[i])
            vrows.append((0,abs(residual[i]),w,sg*jv,sg*jg))
    # Pure registration rearranges curvature on the surface; shape updates supply
    # physical curvature rows evaluated at the same actual registered point.
    n=packet['normal'];k=packet['k'];G=packet['gram']
    ij=np.argsort(-abs(k).max(axis=1))[:number]
    for i in ij:
        dual=np.linalg.solve(G[i],T[i])
        for side in (0,1):
            a=packet['dirs'][i,:,side];vv=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
            j=np.outer(vv@(B[i,3:]-(Y[i,3:]@dual.T)@B[i,1:3]),n[i])-2*k[i,side]*np.outer(a@B[i,1:3],a@T[i])
            vrows.append((1,rad*abs(k[i,side]),w,np.zeros(dv.shape[2]),rad*np.sign(k[i,side])*j))
    P=Y[:,0]
    for score,i,j,sign in packet['ball_rows'][:number]:
        if j in net.view.by.get(i,[]):
            value=net.motion.pair(net.view.labels[i],net.view.labels[j],t,None,rad,8,True)
            if value is not None:
                for val,J in value[0]:vrows.append((2,val,w,np.zeros(dv.shape[2]),J))
            continue
        d=P[j]-P[i];sq=d@d
        if sq<=0:continue
        a=np.linalg.solve(G[i],T[i]@d);dc=B[j,0]-B[i,0]
        J=(2*rad*sign*np.outer(dc-a@B[i,1:3],n[i])-2*score*np.outer(dc,d))/sq
        vrows.append((2,score,w,np.zeros(dv.shape[2]),J))
    return vrows
