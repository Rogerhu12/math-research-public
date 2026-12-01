"""Replay the same nonlinear angular primitive on both marked legs and on independent material grids."""
import numpy as np
from r935_material_six_jets_of_the_compact_bicycle_displacements import charts
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_center_the_material_tangent_measure_of_every_true_bicycle_latitude import Samples,coefficients,correction


class Fixed:
    def __init__(self,side,Y):
        self.labels=side.labels;self.L=side.L;self.weights=side.weights;self.Y=Y
    def six(self,unused):
        return self.Y


class Grid:
    def __init__(self,old,state,g,cfg):
        model=old['meridian_model'];stages=list(map(tuple,old['stages']))
        d=old['degree'];r=old['radial_degree'];ph=old['phase_degree']
        from fractions import Fraction
        self.p=[np.array(v) for v in state['power_controls']]
        fields=state['fields']
        self.C,self.B,self.R=charts(model,g,stages,d,r,ph,self.p[0],Fraction(old['turn']),fields)
        self.sides=(self.C,self.B)
        self.angles=[np.arctan2(s.labels[s.inside,1],s.labels[s.inside,0]) for s in self.sides]
        self.sampler=Samples(np.unique(self.C.labels[self.C.inside,2]),model,stages,d,r,ph,fields,cfg['circle_nodes'])
        self.cfg=cfg;self.cache={}
        if any(np.any(q[self.sampler.original.before:]) for q in self.p[:2]):
            raise ValueError('the restored compact fields unexpectedly change the middle or its first derivative')

    def source(self,t):
        if t not in self.cache:
            self.cache[t]=(self.sampler.prepare(self.p,t),[s.six(value(self.p,t)) for s in self.sides])
        return self.cache[t]

    def at(self,t,c,cap):
        src,Y=self.source(t)
        if c[0]==0 or t==0:
            co=np.zeros(src[0].shape,complex)
            diag=dict(unchanged=True,mean_defect=0.,minimum_gain=0.,maximum_gain=0.)
        else:
            co,diag=coefficients(self.sampler,src,t,c,cap,self.cfg['balance_steps'])
        shapes=[Fixed(s,y+correction(s,co,self.sampler.k,p)) for s,y,p in zip(self.sides,Y,self.angles)]
        return shapes,diag,co

    def angular(self,t,co):
        S=self.sampler;k=S.k;n=2*S.count-1
        old=self.source(t)[0][0][0]
        freq=np.fft.fft(old,axis=1)/S.count+co[0]*(1j*k[None,:,None])
        full=np.zeros((len(S.z),n,3),complex);full[:,k%n]=freq
        yp=np.fft.ifft(full,axis=1).real*n
        signed=np.sum(yp*yp,axis=-1)/S.radius[0,:,0,0,None]**2-1
        defect=np.fft.fft(signed,axis=1)/n
        bounds=np.sum(abs(defect),axis=1)
        return dict(max_dense_angle_defect=float(np.max(abs(signed))),fourier_l1_upper_in_floating_arithmetic=float(max(bounds)),
                    radius_label=float(S.z[int(np.argmax(bounds))]),odd_samples=n)

    def observe(self,c,cap,ts,whole_upper=None,angular=False):
        ends,_,_=self.at(1.,c,cap)
        a=anchor(*ends,self.R,None,self.cfg,False);tau=.1*a['D'] if whole_upper is None else np.nextafter(float(whole_upper/10),np.inf)
        rec=[];ds=[];ag=[]
        for t in ts:
            shapes,d,co=self.at(t,c,cap);ds.append(d)
            if angular:ag.append(self.angular(t,co))
            for i,sh in enumerate(shapes):
                info=physical(sh,None,tau,self.cfg);info.update(leg=i,load=t)
                rec.append(info)
        eta=max(r['eta'] for r in rec);k=max(r['curvature_ratio'] for r in rec)
        b=min(r['ball_gap'] for r in rec);amp=a['material_ratio_to_observed_D']
        rows=[np.log1p(r['eta'])+.35*np.log1p(r['rms'])+self.cfg['curvature_weight']*max(0.,r['curvature_ratio']-1)
              +self.cfg['ball_weight']*max(0.,-r['ball_gap']) for r in rec]
        score=max(rows)+.2*np.mean(rows)+self.cfg['amplitude_weight']*max(0.,self.cfg['goal_fraction']-amp)+self.cfg['gram_weight']*eta
        return dict(score=float(score),metrics=[eta,k,b,amp],anchor=a,radius=tau,phases=rec,balance=ds,angular=ag)
