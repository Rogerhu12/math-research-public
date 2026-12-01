"""A whole-space Gaussian velocity whose value and two spatial derivatives match three moving frames."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_three_physical_fibre_translations_of_true_material_constellations import label_positions
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


SECOND=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
MATERIAL_SECOND=((1,1),(1,2),(2,2))


def polynomial_basis(z):
    z=np.asarray(z)
    values=np.r_[1.,z,[z[i]*z[j]/(2 if i==j else 1) for i,j in SECOND]]
    first=np.zeros((3,10));first[:,1:4]=np.eye(3)
    second=np.zeros((3,3,10))
    for k,(i,j) in enumerate(SECOND,4):
        first[i,k]=z[j];first[j,k]=z[i]
        second[i,j,k]=second[j,i,k]=1.
    return values,first,second


def gaussian_functionals(z):
    value,gradient,hessian=polynomial_basis(z)
    base=np.exp(-.5*z@z)
    jac=gradient-z[:,None]*value
    a=[]
    for i,j in SECOND:
        a.append(hessian[i,j]-z[i]*gradient[j]-z[j]*gradient[i]+(z[i]*z[j]-float(i==j))*value)
    return base*np.vstack((value,jac,a))


def skew(axis):
    x,y,z=axis
    return np.array(((0.,-z,y),(z,0.,-x),(-y,x,0.)))


def field_at(y,stage,width):
    # Differentiate the single Cartesian position formula. All rows share the same ODE clock.
    centres,coef=stage
    total=np.zeros_like(y)
    for centre,C in zip(centres,coef,strict=True):
        p=y[:,0]-centre
        z=p/width
        r2=np.einsum('ni,ni->n',z,z)
        k=np.exp(-.5*r2)
        H=np.empty((3,3,3))
        for j,(a,b) in enumerate(SECOND):H[a,b]=H[b,a]=C[4+j]
        b=C[1:4]
        grad=np.einsum('ni,ijd->njd',z,H)+b
        val=C[0]+.5*(z@b+np.einsum('ni,nid->nd',z,grad))
        d=y[:,1:]/width
        zz=np.einsum('ni,nji->nj',z,d)
        dp=np.einsum('nki,nid->nkd',d,grad)
        v=np.empty_like(y);v[:,0]=val
        v[:,1:3]=dp[:,:2]-zz[:,:2,None]*val[:,None,:]
        for row,(a,b0) in enumerate(MATERIAL_SECOND,3):
            i=a-1;j=b0-1
            d2p=dp[:,row-1]+np.einsum('ni,ijd,nj->nd',d[:,i],H,d[:,j])
            dd=np.einsum('ni,ni->n',d[:,i],d[:,j])
            v[:,row]=d2p-zz[:,i,None]*dp[:,j]-zz[:,j,None]*dp[:,i]+(zz[:,i]*zz[:,j]-zz[:,row-1]-dd)[:,None]*val
        total+=k[:,None,None]*v
    return total


class MovingFrames:
    def __init__(self,body,path,labels,ratio,width,bow,angle,tilt,twist,steps=8,slow=True):
        self.labels=list(labels);self.slow_start=bool(slow);self.steps=int(steps)
        self.X0=label_positions(body,labels,path,0.)
        self.X1=label_positions(body,labels,path,1.)
        v=self.X1[1]-self.X1[0];self.L=float(np.linalg.norm(v));self.e=v/self.L
        self.L0=float(np.linalg.norm(self.X0[1]-self.X0[0]));self.target=float(ratio)*self.L0
        self.o=np.mean(self.X1,axis=0)
        v=np.eye(3)[np.argmin(abs(self.e))];v=v-(v@self.e)*self.e;v/=np.linalg.norm(v)
        self.v=np.cos(angle)*v+np.sin(angle)*np.cross(self.e,v)
        self.w=np.cross(self.e,self.v);self.width=float(width*self.L)
        self.bow=float(bow*self.L);self.tilt=float(tilt);self.twist=float(twist)
        self.cache={};self.maximum_collocation_error=0.;self.maximum_condition=0.
        if min(self.width,self.target,self.L)<=0.:raise ValueError('the moving handles need positive separation and width')
        self.info=dict(kind='three moving three-dimensional Gaussian frames',labels=labels,
            initial_donor_length=self.L0,actual_terminal_donor_length=self.L,target_terminal_length=self.target,
            width=self.width,bow=self.bow,angle=angle,cap_tilt=tilt,opposed_spin=twist,
            steps=self.steps,endpoint_displacement_lower_on_exact_flow=.5*abs(self.L0-self.target),
            exact_continuous_world_flow_is_diffeomorphic=True,continuous_shell_reach_verified=False,
            numerical_map_uses_the_same_fixed_steps_for_positions_and_both_native_derivative_orders=True,
            first_geometric_speed_unchanged=self.slow_start,source_pair=self.X1)

    def handles(self,u):
        delta=self.target-self.L;length=self.L+u*delta
        centre=np.array([self.o-.5*length*self.e,self.o+.5*length*self.e,self.o+u*self.bow*self.v])
        vel=np.array([-.5*delta*self.e,.5*delta*self.e,self.bow*self.v])
        omega=[]
        for sign in (1.,-1.):
            # Angular velocity of R_w(sign*u*tilt) R_e(sign*u*twist).
            rot=Rotation.from_rotvec(sign*u*self.tilt*self.w)
            omega.append(sign*self.tilt*self.w+sign*self.twist*rot.apply(self.e))
        omega.append(np.zeros(3))
        return centre,vel,np.asarray(omega)

    def stage(self,u):
        u=float(u)
        if u in self.cache:return self.cache[u]
        centre,vel,omega=self.handles(u);m=3;rhs=np.zeros((m,10,3))
        for j in range(m):
            rhs[j,0]=vel[j]
            rhs[j,1:4]=self.width*skew(omega[j]).T
        matrix=np.block([[gaussian_functionals((p-q)/self.width) for q in centre] for p in centre])
        cond=float(np.linalg.cond(matrix))
        coeff=np.linalg.solve(matrix,rhs.reshape(10*m,3))
        error=float(np.max(abs(matrix@coeff-rhs.reshape(10*m,3)))/(1.+np.max(abs(rhs))))
        self.maximum_condition=max(self.maximum_condition,cond)
        self.maximum_collocation_error=max(self.maximum_collocation_error,error)
        if not np.isfinite(cond+error) or error>2.e-8:
            raise ArithmeticError('unresolved physical moving-frame interpolation, residual '+str(error))
        ans=(centre,coeff.reshape(m,10,3))
        self.cache[u]=ans
        return ans

    def advance(self,Y,t,steps):
        t=float(t)
        z=t**3*(10.+t*(-15.+6.*t))
        u=z*z if self.slow_start else z
        if u==0.:return Y
        h=u/steps
        y=Y.copy()
        for l in range(steps):
            left=self.stage(l*h);mid=self.stage((l+.5)*h);right=self.stage((l+1)*h)
            k1=field_at(y,left,self.width)
            k2=field_at(y+.5*h*k1,mid,self.width)
            k3=field_at(y+.5*h*k2,mid,self.width)
            k4=field_at(y+h*k3,right,self.width)
            y+=(h/6.)*(k1+2*k2+2*k3+k4)
        return y

    def apply(self,Y,t,indices=()):
        x=self.advance(Y,t,self.steps)
        rec=dict(rate_collocation_relative_error=self.maximum_collocation_error,
                 largest_interpolation_matrix_condition=self.maximum_condition)
        if len(indices) and t==1.:
            ii=np.asarray(indices,int)
            centre,_,_=self.handles(1.);errs=[]
            for j in range(2):
                sign=1.-2*j
                R=Rotation.from_rotvec(sign*self.tilt*self.w)*Rotation.from_rotvec(sign*self.twist*self.e)
                true=Y[ii[j]].copy();true[0]=centre[j];true[1:]=R.apply(true[1:])
                errs.append([float(np.max(abs(x[ii[j],sl]-true[sl]))) for sl in (slice(0,1),slice(1,3),slice(3,6))])
            rec.update(terminal_label_position_tangent_Hessian_errors=errs,
                       actual_terminal_chord=float(np.linalg.norm(x[ii[1],0]-x[ii[0],0])))
        if not np.isfinite(x).all():raise ArithmeticError('non-finite Gaussian flow position or derivatives')
        return x,rec
