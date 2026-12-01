"""One registered exact-reference sphere at every phase of a periodic physical Cartesian step."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import metric_reference
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import CAP,R as BEND_RADIUS
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def marked_positions_and_jets(names,material):
    Z=metric_reference(names,material)
    # The original metric reader only used derivatives. Use the physical C carrier for the marked disk's positions as well.
    Z[names=='upper-disk',0,2]+=1.24-(CAP+BEND_RADIUS)
    return Z


@measured('R940C_actual_reference_position_and_both_whitened_spatial_tangents_at_all_registered_pose_knots')
def pose_knots(d,D,count=20):
    n=d.angles
    available=np.array(sorted(d.parent_phases))
    if len(available)>=3:
        js=available[np.unique(np.linspace(0,len(available),min(count,len(available)),endpoint=False,dtype=int))]
    else:
        js=np.unique(np.rint(np.arange(count)*n/count).astype(int)%n)
    if js[0]!=0 or len(js)<3:raise ValueError('incomplete sample circle for registered poses')
    ix=np.unique(np.r_[np.linspace(0,d.n-1,780,dtype=int),d.hot]).astype(int)
    ref=marked_positions_and_jets(d.names,d.material)
    rotations=[];translations=[];measures=[]
    for j in js:
        mid=d.shift(ix,int(j));Z=ref[mid];Y=d.base(ix,int(j))
        g=d.target(ix,int(j),False);L=np.linalg.inv(np.linalg.cholesky(g))
        P=L@Z[:,1:3];T=L@Y[:,1:3]
        gram=P@P.swapaxes(1,2)
        if np.max(abs(gram-np.eye(2)))>1.e-5:
            raise ArithmeticError('the registered exact reference is not on the material chart of this observation')
        x=Z[:,0].mean(axis=0);y=Y[:,0].mean(axis=0)
        C=(Z[:,0]-x).T@(Y[:,0]-y)+(.16*D)**2*np.einsum('nic,nid->cd',P,T)
        u,sv,vt=np.linalg.svd(C)
        orient=np.ones(3);orient[-1]=np.sign(np.linalg.det(u@vt));R=(u*orient)@vt
        b=y-x@R;rotations.append(R.T);translations.append(b)
        measures.append(dict(j=int(j),position_rms=float(np.sqrt(np.mean(np.sum((Z[:,0]@R+b-Y[:,0])**2,axis=1)))),
                             tangent_frobenius_rms=float(np.sqrt(np.mean(np.sum((P@R-T)**2,axis=(1,2)))))))
    R=np.stack(rotations);b=np.stack(translations)
    # q and -q represent the same rotation. This construction stores a real fixed log on each interval.
    delta=Rotation.from_matrix(np.roll(R,-1,axis=0)@R.swapaxes(1,2)).as_rotvec()
    if np.max(abs(Rotation.from_rotvec(delta).as_matrix()@R-np.roll(R,-1,axis=0)))>2.e-12:
        raise ArithmeticError('stored rotations and their finite closing increments disagree')
    return js.astype(float)*2*np.pi/n,R,b,delta,measures


class RegisteredReference:
    def __init__(self,knots,R,b,delta,locked,repair,recovery):
        self.knots=np.asarray(knots);self.R=np.asarray(R);self.b=np.asarray(b);self.delta=np.asarray(delta)
        self.locked=bool(locked);self.repair=repair;self.recovery=np.asarray(recovery)
        # These sizes only set the neighborhood stencil of the physical observation gallery.
        self.width=repair.width;self.clock=repair.clock;self.fixed_initial=bool(locked)
        self.centres=[];self.phases=np.array([])

    def pose(self,beta):
        t=float(beta%(2*np.pi));k=max(0,int(np.searchsorted(self.knots,t,side='right')-1))
        h=(k+1)%len(self.knots);end=self.knots[h] if h else 2*np.pi
        u=(t-self.knots[k])/(end-self.knots[k]);s=u**3*(10.+u*(-15.+6.*u))
        R=Rotation.from_rotvec(s*self.delta[k]).as_matrix()@self.R[k]
        return R,(1.-s)*self.b[k]+s*self.b[h]

    names=('reference','broad_repair','sphere_x','sphere_y','sphere_z','P2_sphere_z',
           'sin_beta_x','sin_beta_y','one_minus_cos_beta')

    @staticmethod
    def _component(S,v,beta):
        from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import times
        one=np.zeros(S.shape[:2]);one[:,0]=1.
        return ((v[0]+v[8]*(1.-np.cos(beta)))*one+(v[2]+v[6]*np.sin(beta))*S[:,:,0]
            +(v[3]+v[7]*np.sin(beta))*S[:,:,1]+v[4]*S[:,:,2]
            +.5*v[5]*(3*times(S[:,:,2],S[:,:,2])-one))

    @staticmethod
    def _times(w,v):
        out=v*w[:,0,None,None];out[:,1:3]+=w[:,1:3,None]*v[:,0,None]
        out[:,3:]+=w[:,3:,None]*v[:,0,None]
        out[:,3]+=2*w[:,1,None]*v[:,1]
        out[:,4]+=w[:,1,None]*v[:,2]+w[:,2,None]*v[:,1]
        out[:,5]+=2*w[:,2,None]*v[:,2]
        return out

    def physical_delta(self,d,indices,j,coef,base=None):
        clock=2*np.pi*j/d.angles;amplitude=.5*(1.-np.cos(clock)) if self.locked else 1.
        if not amplitude:return np.zeros((len(indices),6,3))
        if not hasattr(d,'exact_reference_table'):
            d.exact_reference_table=marked_positions_and_jets(d.names,d.material)
        mid=d.shift(indices,j);v=np.asarray(coef)
        if v.shape!=(len(self.names),):raise ValueError('wrong number of registered reference and broad spatial coefficients')
        q=np.zeros((len(indices),6,3))
        if v[0] or np.any(v[2:]):
            R,b=self.pose(clock);target=d.exact_reference_table[mid]@R.T;target[:,0]+=b
            delta=target-(d.base(indices,j) if base is None else base)
            if np.any(v[2:]):
                q=self._times(self._component(d.sphere[mid],v,clock),delta)
            else:q=v[0]*delta
        if v[1]:
            aux=getattr(d,'repair_grid',None)
            if aux is not None and aux.kernel is self.repair and aux.coef is self.recovery and j in aux.correction_phases:
                delta=aux.correction_table[1][aux.correction_phases[j],mid]
            else:
                delta=self.repair.value(d.sphere[mid],clock,self.recovery)
            q+=v[1]*delta
        return amplitude*q

    def zero_positions(self,d,indices,coef,base):
        if self.locked:return np.zeros((len(indices),3))
        if not hasattr(d,'exact_reference_table'):
            d.exact_reference_table=marked_positions_and_jets(d.names,d.material)
        R,b=self.pose(0.);v=np.asarray(coef);n=d.sphere[indices,0]
        w=v[0]+v[2]*n[:,0]+v[3]*n[:,1]+v[4]*n[:,2]+.5*v[5]*(3*n[:,2]**2-1.)
        q=w[:,None]*(d.exact_reference_table[indices,0]@R.T+b-base[:,0])
        if v[1]:q+=v[1]*self.repair.position(n,0.,self.recovery)
        return q
