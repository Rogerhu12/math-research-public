"""All three physical Grams on each time interval of a finite exact-position Cayley orbit."""
import numpy as np
from r940b_energy_preserving_reduced_exact_form_rotations_on_the_returned_B11_positions import spectral_norm
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import (
    geometry,label,spectra,sites,registration,measured)


def size(A):
    return np.sqrt(np.sum(A*A,axis=(-2,-1)))


class SpatialRows:
    @measured('B11_same_six_integrable_spatial_response_fields_for_each_reduced_Cayley_generator')
    def __init__(self,a,model):
        self.atlas=a;self.m=model;self.base=[a.Y+a.delta(q) for q in model.nodes]
        self.gradient=a.L@np.stack([a.B[j]@model.lift for j in (1,2)],axis=1)
        self.psinorm=size(self.gradient)
        self.tangent=[a.L@v[:,1:3] for v in self.base]

    def read(self,path,t):
        j,u=self._time(t)
        _,S,dc=path.geometric((j+u)/self.m.segments)
        raw=(1-u)*self.base[j]+u*self.base[j+1]
        return raw@S+self.atlas.delta(self.m.lift@dc)

    def _time(self,t):
        from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import step_info
        return step_info(self.m.segments+1,t)

    def gram(self,path,z,j):
        _,S,dc=path.geometric(z);s=self.m.segments*z-j
        return ((1-s)*self.tangent[j]+s*self.tangent[j+1])@S+self.gradient@dc

    def second(self,path,j):
        # Derivatives here are in the segment fraction, before its smooth endpoint clock.
        m=self.m;P0,P1=m.P[j:j+2];low=min(np.linalg.eigvalsh(P0)[0],np.linalg.eigvalsh(P1)[0])
        r=np.sqrt(low);smax=np.sqrt(max(np.linalg.eigvalsh(P0)[-1],np.linalg.eigvalsh(P1)[-1]))
        Sd=np.linalg.norm(P1-P0)/(2*r);Sdd=Sd*Sd/r
        Q0=m.from0+m.fromq@m.nodes[j];Q1=m.from0+m.fromq@m.nodes[j+1]
        Q=max(np.linalg.norm(Q0),np.linalg.norm(Q1));Qd=np.linalg.norm(Q1-Q0)
        c=Q*smax;cd=Qd*smax+Q*Sd;cdd=2*Qd*Sd+Q*Sdd
        z=(j+1)/m.segments;g=abs(path.gain);n=m.segments
        U0=min(2.,g*z*path.a.norm+g*z*z*path.b.norm)
        Ud=g*(path.a.norm+2*z*path.b.norm)/n
        Udd=2*g*path.b.norm/n**2+Ud*Ud
        Dt=size(self.tangent[j+1]-self.tangent[j]);T=np.maximum(size(self.tangent[j]),size(self.tangent[j+1]))
        return (2*Dt*Sd+T*Sdd)+self.psinorm*(Udd*c+2*Ud*cd+U0*cdd)

    @measured('B11_all_finite_material_labels_whole_time_Gram_by_secants_and_exact_second_derivative_budgets')
    def envelope(self,path,parts):
        peak=-1.;where=None;remainder=0.
        for j in range(self.m.segments):
            error=self.second(path,j)/(8*parts**2);remainder=max(remainder,float(error.max()))
            lo=self.gram(path,j/self.m.segments,j)
            for k in range(1,parts+1):
                hi=self.gram(path,(j+k/parts)/self.m.segments,j)
                e0=np.linalg.eigvalsh(lo@lo.swapaxes(1,2));e1=np.linalg.eigvalsh(hi@hi.swapaxes(1,2))
                ds=size(hi-lo);a=np.minimum(e0[:,0],e1[:,0])-.25*ds*ds;b=np.maximum(e0[:,-1],e1[:,-1])
                cap=np.maximum(b-1,1-a)+2*np.sqrt(b)*error+error**2
                i=int(np.argmax(cap))
                if cap[i]>peak:
                    peak=float(cap[i]);where=dict(segment=j,interval=(k-1,k,parts),material=label(self.atlas.g,int(self.atlas.ids[i])))
                lo=hi
        return peak,where,remainder

    @measured('B11_actual_nonpolynomial_Cayley_positions_full_two_sign_normal_contacts_and_both_chiralities')
    def measure(self,path,D,contacts,count,complete=True,parts=6):
        a=self.atlas;keep=sites(a.g,730) if complete else np.arange(len(a.ids))
        if complete and (len(a.ids)!=a.g.n or np.any(a.ids!=np.arange(a.g.n))):raise ValueError('incomplete physical rule')
        rows=[];point=-1.;kap=-1.;ball=-np.inf;lo=hi=0.;bad=None
        for t in np.linspace(0,1,count):
            y=self.read(path,t);eig,K,_,_,N=spectra(y,a.h);err=np.max(abs(eig),axis=1);cur=np.max(abs(K),axis=1)*.1*D
            i=int(np.argmax(err));k=int(np.argmax(cur))
            p=label(a.g,int(a.ids[i]));c=label(a.g,int(a.ids[k]));z=dict(t=float(t),point_metric=float(err[i]),point_curvature=float(cur[k]),material_curvature_peak=c,material_metric_peak=p)
            if err[i]>point:point=float(err[i]);ip=(float(t),p)
            if cur[k]>kap:kap=float(cur[k]);ic=(float(t),c)
            if complete:
                hit,_=geometry(a.g,y,D);z['raw_pair']=hit
                for _,i,k,sign in contacts:
                    v=y[k,0]-y[i,0];raw=float(2*.1*D*sign*(N[i]*a.g.orientation[i])@v-v@v)
                    if raw>hit['defect']:hit=dict(source=label(a.g,i),target=label(a.g,k),sign=sign,defect=raw,kind='carried')
                z['registered_pair']=hit;z['ordered_ball']=float(hit['defect'])
                if hit['defect']>ball:ball=float(hit['defect']);bad=(float(t),hit)
            if t:
                reg=registration(a.Y[keep,0],y[keep,0],22 if complete else 10);z.update(lower=reg['lower'],finite_upper=reg['finite_upper'])
                lo=max(lo,reg['lower']);hi=max(hi,reg['finite_upper'])
            rows.append(z)
        eta,site,e=self.envelope(path,parts)
        if not np.isfinite([eta,point,kap,lo,hi]+([ball] if complete else [])).all():raise ArithmeticError('nonfinite geometry')
        if point>eta+1.e-8:raise ArithmeticError('actual point above continuous-time secant bound')
        return dict(eta=eta,point_eta=point,time_Gram_peak=site,point_metric_peak=ip,curvature=kap,curvature_site=ic,
            ball=ball if complete else None,ball_site=bad,lower=lo,finite_upper=hi,lower_over_sampled_D=lo/D,sampled_D=D,n_labels=len(a.ids),
            phases=rows,whole_time_tangent_secant_remainder_max=e,time_secant_count_per_interval=parts,
            continuous_spatial_metric_verified=False,whole_reach_verified=False)
