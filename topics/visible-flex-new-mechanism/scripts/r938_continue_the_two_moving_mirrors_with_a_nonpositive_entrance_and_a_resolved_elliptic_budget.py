"""Move the saved positive-chamber curves while protecting a complete nonpositive entrance."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_parameterize_a_signed_wide_radius_by_two_nonnegative_fields_on_changed_cartesian_mirrors as chamber
import r938_restore_the_moved_wide_mirrors_to_the_diameter_budget_and_fit_the_structurally_signed_radius as prior
from r938_reconstruct_the_physical_length_and_gauss_signs_of_a_returned_wide_mirror_pair_without_refitting import curvature_numerator,product,split
plane=chamber.plane
bisect_controls=chamber.bisect_controls


def smooth_gate(x,ends):
    t=np.clip((np.asarray(x)-ends[0])/(ends[1]-ends[0]),0.,1.)
    return t**3*(10.+t*(-15.+6*t))


class Released(chamber.ChangingPair):
    def __init__(self,oldmodel,paid_y,nodes,options):
        self.E=oldmodel.E.copy();self.opt=options
        self.original_extra=oldmodel.original_extra+paid_y[-1]
        self.original_height=oldmodel.original_height+paid_y[-2]
        self.degree=int(options['position_degree']);self.m=self.degree-5
        self.sign=oldmodel.sign;self.ng=4*self.m+2
        self.center=[];self.ray=[]
        old_delta=paid_y[:-2].reshape(2,oldmodel.m,2)
        for i in (0,1):
            c=oldmodel.center[i].copy()
            c[3:-3]+=old_delta[i];c[:,1]+=paid_y[-2]*oldmodel.shift
            self.center.append(plane.elevate(c,self.degree));self.ray.append(plane.elevate(oldmodel.ray[i],self.degree))
        self.shift=plane.elevate(np.r_[np.zeros(3),np.ones(3)][:,None],self.degree).ravel()
        self.knots=oldmodel.knots.copy();self.ncoef=oldmodel.ncoef;self.nr=oldmodel.nr
        self.Bs=BSpline(self.knots,np.eye(self.ncoef),3,extrapolate=False)
        self.collar=np.array(nodes,dtype=float)
        if not 0<self.collar[0]<self.collar[1]<.5:raise ValueError('Invalid nonpositive entrance')
    def elliptic_gate(self,x):
        return smooth_gate(x,self.collar)

    def prepare(self,y,layout):
        n,order,npan,gorder=layout;quad=plane.Arclength(npan,gorder)
        cc=[a.copy() for a in self.center];cy=y[:-2].reshape(2,self.m,2)
        for i in range(2):
            cc[i][3:-3]+=cy[i];cc[i][:,1]+=y[-2]*self.shift
        L,curves,roots=quad.common(cc,self.ray,self.original_extra+y[-1],self.opt['smooth_max'])
        g,w=leggauss(order);g=(1+g)/2;w=w/2
        edge=np.unique(np.r_[np.arange(n+1)/n,getattr(self,'extra_points',[]),self.collar,self.knots])
        edge=np.r_[0.,edge[(edge>1.e-10)&(edge<1-1.e-10)],1.]
        edge=edge[np.r_[True,np.diff(edge)>1e-12]];n=len(edge)-1
        dx=np.diff(edge);nodes=(edge[:-1,None]+dx[:,None]*g).ravel();x=np.r_[edge,nodes]
        axes=[quad.evaluate(c,L,x) for c in curves]
        f=np.stack([v['curvature'] for v in axes]);F=f[0]*f[1]
        # Normalization is positive. Therefore f0*f1 <= 0 gives p_ss >= 0
        # for every pair of nonnegative spline fields, over the continuous band.
        signed=F/np.hypot(F,self.opt['sign_scale'])
        polarity=np.prod([smooth_gate(-fi,[0.,self.opt['negative_curvature_blend']]) for fi in f],axis=0)
        gate=self.elliptic_gate(x)*polarity;end=np.array([0,n]);fe=F[end]
        if gate[n]!=1.:raise ValueError('The right rim must lie in the full negative-sign chamber')
        if min(fe)<=0:raise ValueError('The two stored positive end products changed')
        ze=self.E[[2,5]]/fe
        if ze[0]<0:raise ValueError('The hard left rim cannot enter the selected nonpositive-curvature collar')
        we=np.maximum(ze/signed[end],0)+self.opt['endpoint_bias'];we[0]=ze[0]/signed[0]
        qe=we*signed[end]-ze;qe[0]=0.
        coeff=self.Bs(x);inside=coeff[:,1:-1]
        fixed=(coeff[:,[0,-1]]@we)*signed-(coeff[:,[0,-1]]@qe)*gate
        Z=np.column_stack((fixed,inside*signed[:,None],-inside*gate[:,None]));acc=F[:,None]*Z
        h=L*dx[:,None];AQ=acc[n+1:].reshape(n,order,-1)
        dv=h*np.einsum('j,ijk->ik',w,AQ)
        vv=np.vstack((np.zeros(acc.shape[1]),np.cumsum(dv,axis=0)));vv[:,0]+=self.E[1]
        dp=h*vv[:-1]+h*h*np.einsum('j,ijk->ik',w*(1-g),AQ)
        pp=np.vstack((np.zeros(acc.shape[1]),np.cumsum(dp,axis=0)));pp[:,0]+=self.E[0]
        for d in axes:
            for k in ('position','normal','tangent','curvature','original_parameter'):d[k]=d[k][:n+1]
        full=np.stack((pp,vv,acc[:n+1]),axis=1)
        pieces=[bisect_controls(c,self.opt['position_subdivision']) for c in curves]
        hull=np.concatenate([np.linalg.norm(s,axis=2).max(axis=1) for s in pieces])
        return dict(length=L,normalized_stations=edge,controls=np.stack(curves),roots=roots,n=n,meridians=axes,height=self.original_height+y[-2],
                    coefficients=full,Z=Z[:n+1],radius_control_maxima=hull,positive_endpoint_W=we,positive_endpoint_Q=qe,
                    normalized_product=signed[:n+1],elliptic_gate=gate[:n+1],factors=f[:,:n+1],final_moment_matrix=full[-1,:2,:])


class Restoration(prior.Stage):
    def evaluate(self,g,z):
        self.nstates+=1
        s=self.model.state(g,z);x=g['normalized_stations'];s['normalized_stations']=x
        rr,d=prior.space.rows(s,self.hard,g['height'],self.r0)
        B=d['B'];P,V,acc=s['physical'].T;f0,f1=[a['curvature'] for a in s['meridians']]
        dx=np.diff(x)*s['length'];spent=np.r_[0.,np.cumsum(dx*(abs(V[:-1])+abs(V[1:]))/2.)]
        jl,jr=self.hard['angular_curvature_moments']
        lo=np.maximum(jl-B*spent,jr-B*(spent[-1]-spent));hi=np.minimum(jl+B*spent,jr+B*(spent[-1]-spent))
        active=(acc<0)&(f0*f1>0)
        low=np.where(active&(f0>0),-acc/B,-B*P);high=np.where(active&(f0<0),acc/B,B*P)
        rr['two_rim_Codazzi_interval']=(np.maximum(low,lo)-np.minimum(high,hi))/np.maximum(1.,P*B)
        rr['complete_mirror_control_radii']=g['radius_control_maxima']/self.opt['origin_bound']-1.
        rr['protected_curvature_and_actual_diameter']=np.array([self.hard['fixed_prefix_peak']*d['diameter_sample_lower']/10.-1])
        d['hard_origin_prefix_excess']=max(0.,max(rr['complete_mirror_control_radii']),rr['protected_curvature_and_actual_diameter'][0])
        d['spatial_subset_radius_upper_float']=float(max(g['radius_control_maxima']))
        d['physical_cap_vertical_shift']=g['height'];d['endpoint_moment_error']=s['moment_gap'].tolist()
        right=self.raw_right.copy();right[0,:,2]+=g['height']-self.hard['old_shift']
        def ev(ss):
            return [np.interp(ss/s['length'],x,v) for v in (np.maximum(P,.03),acc,f0,f1)]
        for mode in (False,True):
            R=prior.rim.clock(ev,x*s['length'],3,B,mode)
            rep=prior.rim.compare(R,self.left,right,self.u,self.model.E[[0,3]],self.model.E[[1,4]],B)
            name='definite' if mode else 'general'
            for tag in ('same_label_chord_excess','full_frame_and_displacement_excess','ordinary_SO3_excess'):
                rr[name+'_meridian_'+tag]=np.array([rep[tag]['maximum']])
            rr[name+'_meridian_common_Spin']=np.array([min(v['maximum'] for v in rep['signed_common_choice_excess'])])
        B=self.B0;delta=self.opt['curvature_margin'];margin=self.opt['radius_margin']
        for i,a in enumerate(s['meridians']):
            rr['target_bend_'+str(i)]=abs(a['curvature'])/(B-delta)-1.
            f=s['meridians'][1-i]['curvature']
            rr['target_transverse_'+str(i)]=abs(s['z_on_nodes']*f)/((B-delta)*np.maximum(.03,s['physical'][:,0]))-1.
        rr['target_origin']=g['radius_control_maxima']/(self.opt['origin_bound']-margin)-1.
        # The frame must improve whenever another part of the previous design improves.
        main=max([0.,*map(abs,s['moment_gap']),*[float(np.max(v)) for v in rr.values()]])
        d['joint_defect']=main
        d['hard_error']=max([0.,*abs(s['moment_gap']),*[max(v) for k,v in rr.items() if k in prior.HARD or k.startswith('target_')]])
        d['remaining_frame_error']=max([0.,*[max(v) for k,v in rr.items() if k not in prior.HARD and not k.startswith('target_')]])
        d['meridian_speed_lower']=[v['min_speed'] for v in s['meridians']]
        d['arc_inverse_error']=[v['max_arc_residual'] for v in s['meridians']]
        active=np.flatnonzero(s['physical'][:,2]<0.)
        spl=np.split(active,np.flatnonzero(np.diff(active)>1)+1)
        d['sampled_positive_gauss_groups']=[[int(k[0]),int(k[-1])] for k in spl if len(k)]
        return s,rr,d


def report(rr,det):
    most=sorted(((k,float(np.max(v)),int(np.argmax(v))) for k,v in rr.items()),key=lambda a:-a[1])
    return dict(joint=det['joint_defect'],families=most[:14],D_lower=det['diameter_sample_lower'],
               control_radius=det['spatial_subset_radius_upper_float'],moments=det['endpoint_moment_error'],
               physical_balls=det['normal_ball_witnesses'],entrance_and_other_positive_groups=det['sampled_positive_gauss_groups'],
               arclength_inversion=det['arc_inverse_error'],minimum_sampled_speeds=det['meridian_speed_lower'])


def plan(stage,y,z,g,rows,detail,trust,settings):
    m=stage.model;opt=stage.opt;names=list(rows);which={}
    for k,v in rows.items():
        take=22 if (k.startswith('target') or 'positive' in k or 'column' in k) else 8
        inds=np.r_[np.argmax(v),np.argsort(v)[-take:],np.arange(0,len(v),max(1,len(v)//12))]
        which[k]=np.unique(inds.astype(int))
    def rv(rs):return np.concatenate([rs[k][v] for k,v in which.items()])
    residual=rv(rows);n=len(y)+len(z);A=np.empty((len(residual),n));eq=np.empty((2,n))
    for i in range(n):
        step=3.e-6 if i<m.ng else 3.e-5
        dy=np.zeros_like(y);dz=np.zeros_like(z)
        if i<m.ng:dy[i]=step
        else:dz[i-m.ng]=step
        aa=[]
        for direction in (1.,-1.):
            gp=stage.geometry(y+direction*dy) if i<m.ng else g
            ss,rr,_=stage.evaluate(gp,z+direction*dz);aa.append((rv(rr),ss['moment_gap']))
        A[:,i]=(aa[0][0]-aa[1][0])/(2*step);eq[:,i]=(aa[0][1]-aa[1][1])/(2*step)
    scales=np.r_[np.full(m.ng-2,opt['cartesian_trust']),opt['height_trust'],opt['extra_trust'],np.full(m.nr,opt['radial_trust'])]*trust
    lo=np.r_[np.full(m.ng-2,-opt['cartesian_limit']),opt['height_shift_range'][0]-m.original_height,
             opt['extra_range'][0]-m.original_extra,np.zeros(m.nr)]-np.r_[y,z]
    hi=np.r_[np.full(m.ng-2,opt['cartesian_limit']),opt['height_shift_range'][1]-m.original_height,
             opt['extra_range'][1]-m.original_extra,np.full(m.nr,opt['multiplier_max'])]-np.r_[y,z]
    bounds=list(zip(np.maximum(lo,-scales),np.minimum(hi,scales),strict=True))+[(0,None)]
    c=np.r_[np.zeros(n),1.];ep=-np.ones(len(residual))
    # Prevent a stricter radius or local directional target from buying deterioration of the main frame.
    stop=np.concatenate([np.full(len(ii),k in ('complete_mirror_control_radii','protected_curvature_and_actual_diameter')) for k,ii in which.items()])
    cap=max(0.,float(detail['hard_origin_prefix_excess'])*.75)
    mat=np.vstack((np.column_stack((A,ep)),np.column_stack((A[stop],np.zeros(stop.sum())))))
    rhs=np.r_[-residual,cap-residual[stop]];equality=np.column_stack((eq,np.zeros(2)))
    res=linprog(c,A_ub=mat,b_ub=rhs,A_eq=equality,b_eq=-np.array(detail['endpoint_moment_error']),bounds=bounds,method='highs')
    if not res.success:
        rhs[len(residual):]=max(0.,detail['hard_origin_prefix_excess'])-residual[stop]
        res=linprog(c,A_ub=mat,b_ub=rhs,A_eq=equality,b_eq=-np.array(detail['endpoint_moment_error']),bounds=bounds,method='highs')
    return (res.x[:n] if res.success else None,dict(success=bool(res.success),message=res.message,
              objective=float(res.fun) if res.success else None,rows=len(rhs),columns=n))


def rational_curves(controls,R,depth):
    RR=Q.from_float(float(R));B=Q(5)/RR
    measured=[]
    for c in controls:
        C=[[Q.from_float(float(t)) for t in p] for p in c]
        deriv=[[len(C[:-1])*(b-a) for a,b in zip(l,r,strict=True)] for l,r in zip(C[:-1],C[1:],strict=True)]
        dx,dy=map(list,zip(*deriv,strict=True));sp=[a+b for a,b in zip(product(dx,dx),product(dy,dy),strict=True)]
        det=curvature_numerator(c);power=product(product(sp,sp),sp);curv=product(det,det)
        curv=product(curv,[Q(1)]*(len(power)-len(curv)+1))
        def lower(v):
            rows=[v]
            for _ in range(depth):rows=[q for w in rows for q in split(w)]
            return min(map(min,rows))
        x,y=map(list,zip(*C,strict=True))
        radius=lower([RR*RR-a-b for a,b in zip(product(x,x),product(y,y),strict=True)])
        cap=lower([B*B*a-b for a,b in zip(power,curv,strict=True)])
        measured.append(dict(B=str(B),R=str(RR),radius_squared_lower=str(radius),curvature_polynomial_lower=str(cap),
                             origin_strict=radius>0,curvature_strict=cap>0,depth=depth))
    return measured
