"""Extended arithmetic for unfinished height roots, with tiny-tail evaluation of the same finite-center support."""
import numpy as np
import r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates as E
import r938_scalar_support_jets_and_periodic_curve_tools as J
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import vals
from r938_true_height_material_clock_on_the_retained_fixed_smooth_support import HeightCoordinates

LD=np.longdouble
class PreciseSupport(E.FixedSupport):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);self.centers_extended=self.centers.astype(LD)
        if np.finfo(LD).eps>=1e-18:raise ArithmeticError('This worker has no extended floating arithmetic')
        self.precision_report=dict(epsilon=float(np.finfo(LD).eps),maximum_retained_centers=0,
            minimum_discarded_logit_gap=1e30,maximum_discarded_mass_bound=0.,calls=0)
    def small_model(self,n):
        # All centers still define the support. This is a numerical evaluation
        # with an explicit exponentially small discarded Gibbs mass estimate.
        scores=np.asarray(n,dtype=float)@self.centers.T
        imax=int(np.argmax(scores));margin=1e-12;keep=scores>=scores[imax]-200*self.temp-margin
        if not np.all(keep):
            gap=(scores[imax]-float(scores[~keep].max())-2*margin)/self.temp
            self.precision_report['minimum_discarded_logit_gap']=min(self.precision_report['minimum_discarded_logit_gap'],gap)
            self.precision_report['maximum_discarded_mass_bound']=max(self.precision_report['maximum_discarded_mass_bound'],float(len(scores)*np.exp(-gap)))
        C=self.centers_extended[keep];base=self.centers_extended[imax]
        self.precision_report['maximum_retained_centers']=max(self.precision_report['maximum_retained_centers'],len(C))
        self.precision_report['calls']+=1
        model=E.FixedSupport(self.rims,C,LD(self.r),LD(self.temp),1)
        def weights(nn):
            q=(nn@(C-base).T)/LD(self.temp);q-=q.max(axis=1)[:,None]
            p=np.exp(q);total=p.sum(axis=1);p/=total[:,None]
            m=base+p@(C-base);entropy=np.log(total)-np.sum(p*q,axis=1)
            return p,m,LD(self.r)+LD(self.temp)*entropy
        model.weights=weights
        return model
    def normal_jets(self,a,u):
        N,_=self.normal(np.asarray(a,dtype=LD),np.asarray(u,dtype=LD))
        return np.stack([vals(N,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def first(self,a,u):
        Q=self.normal_jets(a,u);X=[];Xa=[]
        for k in range(len(a)):
            n=Q[0,k:k+1];v=Q[1,k:k+1];model=self.small_model(n[0])
            p,m,f=model.weights(n);C=model.centers
            z=(v@C.T-E.dot(m,v)[:,None])/model.temp
            w=p*z;mv=w@C-w.sum(axis=1)[:,None]*m;fv=-E.dot(mv,n)
            X.append(m+f[:,None]*n);Xa.append(mv+fv[:,None]*n+f[:,None]*v)
        return np.concatenate(X),np.concatenate(Xa)
    def geometry(self,a,u,c=None,full=True):
        if np.asarray(a).dtype!=np.dtype(LD) and np.asarray(u).dtype!=np.dtype(LD):
            return super().geometry(a,u,c,full)
        a,u=np.broadcast_arrays(np.atleast_1d(a),np.atleast_1d(u));Q=self.normal_jets(a,u);parts=[]
        for k in range(len(a)):
            model=self.small_model(Q[0,k]);parts.append(model.from_normal_jets(Q[:,k:k+1]))
        return None,None,np.concatenate(parts,axis=1)

class RecoveredHeightCoordinates(HeightCoordinates):
    def __init__(self,raw,hard,rims,cfg,calibration,anchors,initial_report):
        self.raw,self.hard,self.rims=raw,hard,rims;self.width=float(calibration['width']);self.batch=cfg['evaluation_batch']
        self.calibration_angles=calibration['u'];self.calibration_values=calibration['values']
        self.calibration=J.interp(self.calibration_angles,self.calibration_values)
        self.cache=[{},{}];self.report=initial_report.copy()
        self.report.update(restored_anchor_rows=0,maximum_extended_height_residual=0.,
            maximum_height_derivative=0.,extended_roots=0,failed_height_roots=[])
        for z in anchors:
            u=z['original_u']
            for side in range(2):
                W,a,b=[z[key+'_'+str(side)] for key in ('position_six','radial_six','angle_six')]
                for k,q in enumerate(u):self.cache[side][float(q)]=(W[:,k],a[:,k],b[:,k])
            self.report['restored_anchor_rows']+=len(u)
    def geometry(self,x,u):
        H,B,a=self.coordinates(x,u);H=H.astype(LD);B=B.astype(LD);a=a.astype(LD)
        lower=np.full(len(a),LD('-.2'));upper=np.full(len(a),LD('1.2'))
        fl=self.raw.first(lower,B[0])[0][:,2]-H[0];fu=self.raw.first(upper,B[0])[0][:,2]-H[0]
        if np.any(fl>0)|np.any(fu<0):raise ValueError('Extended height bracket misses the actual target')
        a=np.clip(a,lower,upper);X,Xa=self.raw.first(a,B[0])
        for it in range(70):
            residual=X[:,2]-H[0];pending=abs(residual)>LD('8e-14')
            if not pending.any():break
            if min(Xa[:,2])<=0:raise ValueError('The extended height derivative is not positive')
            lower=np.where(residual<0,a,lower);upper=np.where(residual>=0,a,upper)
            trial=a-residual/Xa[:,2];inside=(trial>lower)&(trial<upper)
            trial=np.where(inside,trial,(lower+upper)/2);ids=np.flatnonzero(pending)
            a[ids]=trial[ids];X[ids],Xa[ids]=self.raw.first(a[ids],B[0,ids])
        residual=X[:,2]-H[0];worst=int(np.argmax(abs(residual)))
        self.report['maximum_extended_height_residual']=max(self.report['maximum_extended_height_residual'],float(abs(residual).max()))
        self.report['maximum_height_derivative']=max(self.report['maximum_height_derivative'],float(Xa[:,2].max()))
        self.report['maximum_height_iterations']=max(self.report['maximum_height_iterations'],it+1)
        self.report['extended_roots']+=len(a)
        if max(abs(residual))>LD('3e-12'):
            self.report['failed_height_roots'].append(dict(a=str(a[worst]),phi=str(B[0,worst]),target=str(H[0,worst]),
                residual=str(residual[worst]),derivative=str(Xa[worst,2]),lower=str(lower[worst]),upper=str(upper[worst])))
            raise ValueError('Extended support height root remains unresolved: '+str(self.report['failed_height_roots'][-1]))
        W=self.raw.geometry(a,B[0])[2]
        self.report['minimum_height_derivative']=min(self.report['minimum_height_derivative'],float(W[1,:,2].min()))
        A=[a,(H[1]-W[2,:,2]*B[1])/W[1,:,2],(H[2]-W[2,:,2]*B[2])/W[1,:,2]]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            rhs=H[k]-W[3,:,2]*A[i]*A[j]-W[4,:,2]*(A[i]*B[j]+B[i]*A[j])-W[5,:,2]*B[i]*B[j]-W[2,:,2]*B[k]
            A.append(rhs/W[1,:,2])
        A=np.stack(A);det=A[1]*B[2]-A[2]*B[1]
        self.report['minimum_coordinate_jacobian']=min(self.report['minimum_coordinate_jacobian'],float(det.min()))
        return None,None,np.asarray(F.compose(W,A,B),dtype=float)
