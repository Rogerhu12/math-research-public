"""Fit a finite physical displacement to both moving material endpoints and the measured spatial jets."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from r940c_true_reference_pose_and_diameter_separation_on_both_moving_spatial_endpoints import separated_pairs,ImageChord,MaterialChord
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import (
    FiniteCones,OrderedBallCones)
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import both_directions,MaterialSupport
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def spatial_columns(B):
    return (B[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(B),6,3,3*B.shape[2])


class InitialDiameterChange:
    """A common translation cancels. Use every supplied initial scalar position row without a dense XYZ tensor."""
    def __init__(self,rows):
        self.phi=np.asarray(rows)
        self.speed=float(np.sqrt(3.)*np.linalg.norm(np.ptp(self.phi,axis=0)))
        self.last=None;self.last_value=None
    def __call__(self,c):
        if self.last is not None and np.array_equal(c,self.last):return self.last_value
        co=c.reshape(60,3);u=self.phi@co
        high=u.argmax(axis=0);low=u.argmin(axis=0);t=np.arange(3)
        w=u[high,t]-u[low,t];v=float(np.linalg.norm(w))
        g=(self.phi[high]-self.phi[low]).T*(w/v) if v else np.zeros_like(co)
        self.last_value=(v,g.ravel());self.last=np.array(c,copy=True)
        return self.last_value


@measured('C_measured_all_phase_full_gram_shape_operator_and_both_moving_endpoints_in_180_cartesian_controls')
def directions(records,material,diameter_scalar,D,amplitude,trust,improve_curvature,model):
    # records are true native spatial jets, the exact material g, its reference jets, scalar spatial columns,
    # and the independently selected ordered pairs in the same local array.
    X,Y,B0,B1=material
    DX,DY=spatial_columns(B0),spatial_columns(B1);n=DX.shape[-1]
    if n!=180:raise ValueError('the complete spatial field needs 180 common Cartesian coefficients')
    gain=InitialDiameterChange(diameter_scalar) if np.any(diameter_scalar) else None
    weights,loads=both_directions(X[:,0],Y[:,0],D)
    supports=[MaterialSupport(w,back,X[:,0],Y[:,0],DX[:,0],DY[:,0]) for back,w in weights if np.any(w)]
    physical=[];M=np.zeros((60,60));rhs=np.zeros((60,3));records0=[]
    for y,g,ref,B,pairs in records:
        E,k,pr,L,N=spectra(y,g);Z=spatial_columns(B)
        cones=FiniteCones(y,Z,L,pr,.1*D,gain)
        both=set((int(i),int(j)) for i,j in pairs if i!=j)
        both|={(j,i) for i,j in list(both)}
        balls=OrderedBallCones(y,Z,both,D,gain)
        physical.append((cones,balls))
        T,H,L,W,G,eta,kap=select_frame(y,ref,g,D)
        target=np.minimum(4.,np.max(abs(E),axis=1))
        bending=np.maximum(0.,np.minimum(3.,.1*D*np.max(abs(k),axis=1))-.82)
        wt=np.sqrt((.18+target+3.*bending)/len(y))
        for A,b,fac in ((L@B[:,1:3],T,1.),(W@(B[:,3:]-G@B[:,1:3]),H,.055*D)):
            a=(A*wt[:,None,None]*fac).reshape(-1,60);v=(b*wt[:,None,None]*fac).reshape(-1,3)
            M+=a.T@a;rhs+=a.T@v
        records0.append((eta,kap))
    scale=np.maximum(.016,np.sqrt(M.diagonal()));F=cho_factor(M/scale[:,None]/scale[None,:]+.045**2*np.eye(60),lower=True)
    step=(cho_solve(F,rhs/scale[:,None])/scale[:,None]).ravel()
    offers=[('metric_and_two_curvatures',step.reshape(60,3))]
    dual=[]
    images=[ImageChord(material,model,p) for p in separated_pairs(Y[:,0],3)]
    chords=[MaterialChord(material,p) for p in separated_pairs(X[:,0],3)]
    choices=[('unloaded',None,None)]+[('material_'+str(j),u,None) for j,u in enumerate(supports)]
    choices.extend(('contract_material_chord_'+str(j),b,None) for j,b in enumerate(chords))
    for j,image in enumerate(images):
        if j==0:choices.append(('aligned_image_chord',None,image))
        choices.append(('image_and_material_'+str(j),chords[(j+1)%len(chords)] if chords else (supports[j%len(supports)] if supports else None),image))
    for branch,load,image in choices:
        def values(c):
            for cones,balls in physical:
                yield from cones.maxima(c)
                r=balls.maximum(c)
                if r is not None:yield r
            if load is not None:
                value,dv=load.value(c);gd,grad=gain(c) if gain is not None else (0.,np.zeros(n))
                yield 3,(amplitude*(D+gd)-value)/D,(amplitude*grad-dv)/D
            if image is not None:
                value,grad=image.support(c,D)
                yield 3,value,grad
        rows=[];rr=[];phase=np.zeros(n);trace=[];best=None
        limits=[(0.,None),(-.04,None),(-1.e-6,None),(0.,None)]
        obj=np.r_[np.zeros(n),1.,5. if improve_curvature else 2.5,26.,1.6,np.full(n,.012/n)]
        # Keep an L1 tie-break relative to the jointly fitted first/second-jet direction.
        for i in range(n):
            for sign in (-1.,1.):
                r=np.zeros(2*n+4);r[i]=sign;r[n+4+i]=-1.;rows.append(r)
                rr.append(sign*np.clip(step[i],-trust,trust))
        for turn in range(13):
            vv=list(values(phase))
            sel={}
            for k,val,grad in vv:
                if k not in sel or sel[k][0]<val:sel[k]=(val,grad)
            recorded=[sel[k][0] if k in sel else 0. for k in range(4)]
            actual=float(np.dot(obj[n:n+4],np.maximum(recorded,[0.,-.04,-1.e-6,0.])))
            if turn and (best is None or actual<best[0]):best=actual,phase.copy()
            trace.append(recorded)
            for k,val,grad in vv:
                if val<sel[k][0]-.03*max(.002,abs(sel[k][0])):continue
                r=np.zeros(2*n+4);r[:n]=grad;r[n+k]=-1.;rows.append(r);rr.append(float(grad@phase-val))
            result=linprog(obj,A_ub=np.stack(rows),b_ub=rr,bounds=[(-trust,trust)]*n+limits+[(0.,None)]*n,method='highs')
            if not result.success:break
            nxt=result.x[:n]
            if np.max(abs(nxt-phase))<=1.e-8:
                phase=nxt;break
            phase=nxt
        vals={}
        for k,val,grad in values(phase):vals[k]=max(vals.get(k,-np.inf),val)
        actual=float(np.dot(obj[n:n+4],np.maximum([vals.get(k,0.) for k in range(4)],[0.,-.04,-1.e-6,0.])))
        if best is None or actual<best[0]:best=actual,phase.copy()
        name='finite_cones_'+branch
        offers.append((name,best[1].reshape(60,3)))
        dual.append(dict(branch=name,material_chord_indices=[load.i,load.j] if isinstance(load,MaterialChord) else None,image_chord_indices=None if image is None else [image.i,image.j],cone_readings=trace,best_active_cost=best[0],separation_rounds=len(trace)))
    return offers,dict(initial_metric_and_curvatures=records0,material_loads=loads,finite_constraints=dual,
                       conditional_initial_diameter_change_on_material_design=gain is not None,
                       continuous_curvature_metric_or_material_certified=False)
