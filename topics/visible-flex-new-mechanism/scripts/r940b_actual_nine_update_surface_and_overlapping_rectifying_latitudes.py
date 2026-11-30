"""Recover the nine-update B shell and register multiple neighboring Frenet strips on the actual tube."""
import numpy as np
from scipy.interpolate import BPoly,PPoly,BSpline
from scipy.spatial.transform import Rotation
from scipy.linalg import lstsq
from r940b_finite_rectifying_circles_and_complete_fixed_material_transition_jets import Donor,Sewn,smooth,scalar,L
from r940b_sew_actual_rectifying_tube_circles_and_compare_the_full_original_metric import World
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit_scale(t,nu=0):
    return np.zeros_like(t) if nu else np.ones_like(t)


@measured('B_restore_two_actual_sewn_Cauchy_banks_from_their_stored_polynomials')
def receive(f):
    current,data=restore(f)
    for it in range(2):
        key=str(it);controls=data['rectify_control_'+key];bank=[]
        for j,desc in enumerate(data['rectify_rule_'+key]):
            k=key+'_'+str(j);t,n,v,scaled,core,span=desc
            a=Donor.__new__(Donor);a.tstar=t;a.scaled=bool(scaled);a.dscale=unit_scale
            a.coeff=data['rectify_donor_spectrum_'+k];values=data['rectify_provenance_'+k]
            a.center=values[:3];a.sign,a.a,a.vmax=values[3:]
            for attr in ('g','W','q','ell','clock'):
                marker=attr+'_'+k;C=PPoly if attr=='clock' else BPoly
                setattr(a,attr,C(data['rectify_'+attr+'_co_'+k],data['rectify_'+attr+'_knots_'+k]))
            a.qmax=float(np.max(abs(a.q.c)))
            bank.append(Sewn(a,core,span))
        if len(bank)!=len(controls) or len(bank)!=12:raise ValueError('incomplete stored spatial bank')
        current=World(current,bank,controls)
    return current,data


def skew_vectors(a):
    v=np.zeros((len(a),3,3));identity=np.eye(3)
    for i in range(3):v[:,:,i]=np.cross(identity[i],a)
    return v


class Atlas:
    def __init__(self,donors,cuts,padding):
        self.donors=donors;self.cuts=np.asarray(cuts);self.padding=padding
        n=len(donors)
        # Nonnegative cubic partition with full overlap; the first/last Greville carriers lie on the seam.
        self.kn=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3]
        self.partition=BSpline(self.kn,np.eye(n),3,extrapolate=False)
        self.rotation=np.tile(np.eye(3),(n,1,1));self.motion=np.zeros((n,3));self.angle=np.zeros(n)
        self.width=np.maximum(.35,3*np.gradient(np.array([v.tstar for v in donors])))

    def weights(self,t):
        a,b=self.cuts[[0,-1]];lo,hi=self.padding;inside=(t>a)&(t<b);tt=np.clip(t,a,b)
        P,Pt,Ptt=[self.partition(tt,nu=i)*inside[:,None] for i in range(3)]
        u,ut,utt=smooth((t-a)/lo);v,vt,vtt=smooth((b-t)/hi)
        w=u*v;dt=ut*v/lo-u*vt/hi
        dd=utt*v/lo**2-2*ut*vt/(lo*hi)+u*vtt/hi**2
        return P*w[:,None],Pt*w[:,None]+P*dt[:,None],Ptt*w[:,None]+2*Pt*dt[:,None]+P*dd[:,None]

    def donor(self,j,t,p):
        src=self.donors[j];A=src.six(t,p+self.angle[j],self.width[j]);A[:,0]-=src.center
        A=A@self.rotation[j].T;A[:,0]+=src.center+self.motion[j]
        return A

    def field(self,k,t,p,Y):
        out=np.zeros_like(Y)
        if k!='tube':return out
        B,Bt,Btt=self.weights(t)
        for j in range(len(self.donors)):
            use=(abs(B[:,j])+abs(Bt[:,j])+abs(Btt[:,j]))>0
            if not np.any(use):continue
            D=self.donor(j,t[use],p[use])-Y[use]
            a,b,c=B[use,j,None],Bt[use,j,None],Btt[use,j,None]
            out[use]+=a[:,None]*D
            out[use,1]+=b*D[:,0];out[use,3]+=2*b*D[:,1]+c*D[:,0]
            out[use,4]+=b*D[:,2]
        return out

    def tangent(self,i,Y):
        J=np.zeros((len(Y),3,3,7))
        J[:,0,:,:3]=np.eye(3);J[:,0,:,3:6]=skew_vectors(Y[:,0]-self.donors[i].center-self.motion[i])
        J[:,1,:,3:6]=skew_vectors(Y[:,1]);J[:,2,:,3:6]=skew_vectors(Y[:,2])
        J[:,:,:,6]=Y[:,[2,4,5]]
        return J

    @measured('B_neighboring_intrinsic_strips_actual_position_latitude_and_transverse_closure')
    def align(self,w,regular):
        n=len(self.donors);rad=np.array([a.tstar for a in self.donors]);angle=np.arange(47)*2*np.pi/47
        # Three angularly shifted same-label seams for adjacent pairs. Each seam compares
        # genuine spatial positions, both tangent vectors and the true parent on the same circle.
        obs=[]
        for i in range(n-1):
            for v in (.28,.5,.72):
                p=angle+(.06*v);t=np.full_like(p,rad[i]*(1-v)+rad[i+1]*v)
                obs.append((i,i+1,t,p,w.six('tube',t,p),.9))
        for i in range(n):
            p=angle+.021;t=np.full_like(p,rad[i])
            obs.append((i,None,t,p,w.six('tube',t,p),1.8 if i in (0,n-1) else regular))
        def model(with_j):
            A=[];e=[];s=np.array([1.,.37,.33])[None,:,None]
            for i,j,t,p,old,weight in obs:
                y=self.donor(i,t,p);z=old if j is None else self.donor(j,t,p)
                e.append((weight*s*(y[:,:3]-z[:,:3])).ravel())
                if with_j:
                    rows=np.zeros((len(t),3,3,n,7))
                    rows[:,:,:,i,:]=self.tangent(i,y)
                    if j is not None:rows[:,:,:,j,:]=-self.tangent(j,z)
                    A.append((weight*s[:,:,:,None,None]*rows).reshape(-1,n*7))
            return np.concatenate(e),np.vstack(A) if with_j else None
        history=[]
        for it in range(5):
            b,A=model(True);before=np.linalg.norm(b)
            lam=np.tile([2.,2.,2.,6.,6.,6.,4.],n)
            d=lstsq(np.vstack((A,np.diag(lam))),np.r_[-b,np.zeros(n*7)],lapack_driver='gelsy')[0].reshape(n,7)
            size=max(1.,np.max(np.linalg.norm(d[:,:3],axis=1))/.18,np.max(np.linalg.norm(d[:,3:6],axis=1))/.11,np.max(abs(d[:,6]))/.15);d/=size
            rot=self.rotation.copy();motion=self.motion.copy();phase=self.angle.copy();ok=False
            for gain in (1.,.45,.16):
                self.rotation=Rotation.from_rotvec(gain*d[:,3:6]).as_matrix()@rot
                self.motion=motion+gain*d[:,:3];self.angle=phase+gain*d[:,6]
                b1,_=model(False);after=np.linalg.norm(b1)
                if after<before-1.e-7:
                    history.append(dict(iteration=it,before=float(before),after=float(after),gain=gain));ok=True;break
            if not ok:self.rotation,self.motion,self.angle=rot,motion,phase;break
        return history

    def dump(self,arr,prefix):
        arr[prefix+'cuts']=self.cuts;arr[prefix+'padding']=np.array(self.padding)
        arr[prefix+'rotation']=self.rotation;arr[prefix+'motion']=self.motion;arr[prefix+'angle']=self.angle
        arr[prefix+'width']=self.width
        for j,d in enumerate(self.donors):
            a=prefix+'donor_'+str(j)+'_';arr[a+'c']=d.coeff
            arr[a+'info']=np.r_[d.center,d.tstar,d.scaled,d.sign,d.a,d.vmax]
            for name in ('g','W','q','ell','clock'):
                obj=getattr(d,name);arr[a+name+'_knots']=obj.x;arr[a+name+'_coefficients']=obj.c


@measured('B_choose_actual_nine_update_peak_latitudes_and_all_overlapping_material_strips')
def banks(world):
    result=[];info=[]
    for cuts in ([.03,.64,1.63,2.60,3.75,4.77,5.78,6.46],
                 [.03,.40,1.04,1.67,2.31,2.92,3.58,4.22,4.79,5.43,5.99,6.46]):
        knots=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3];n=len(knots)-4
        center=np.array([np.sum(knots[j+1:j+4])/3 for j in range(n)])
        for modes,vary,scaled,pad,anchor in ((4,.55,False,.80,.28),(7,1.,True,1.12,.42)):
            try:
                donors=[]
                for t in center:
                    try:d=Donor(world,float(t),modes,vary,scaled,n=160)
                    except ValueError:d=Donor(world,float(t),2,.45,scaled,n=160)
                    donors.append(d)
                raw=Atlas(donors,cuts,(pad,pad));fixed=Atlas(donors,cuts,(pad,pad))
                trace=fixed.align(world,anchor)
            except (ValueError,ArithmeticError) as exc:
                info.append(dict(cuts=cuts,modes=modes,reason=str(exc)));continue
            for field,method in ((raw,'source frames'),(fixed,'shared seam poses')):
                result.append(field);info.append(dict(index=len(result)-1,cuts=cuts,
                    donor_materials=[a.info for a in donors],seam_trace=trace if field is fixed else [],method=method))
    return result,info
