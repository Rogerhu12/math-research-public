"""A truly new frozen metric on a weakly turned initial sphere. Section shapes and all turn jets are free."""
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,prod
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import (
    Sphere,basis,smooth_jet,layout,ball_table)
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import lift_nodes
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import gaussian
from r938_one_weakly_bent_reference_and_its_polynomial_planar_velocity_fields import template,surface,LEFT,RIGHT,RAMP

class WeakSphere(Sphere):
    def __init__(self,nr,na,independent=False):
        rs,angles=lift_nodes(nr,na);k3=layout()[3]
        rs=np.unique(np.r_[rs,k3-5/32,k3,.42083333333333334,1.1237862870096171,1.6286796236979553])
        angles=np.unique(np.r_[angles,0.,np.pi,2.825622381636813,2.8161021960881785])
        s,p=np.meshgrid(rs,angles,indexing='ij')
        points=[(.42083333333333334+v,2.825622381636813+w) for v,w in (
            (.002,.005),(-.002,-.005),(.006,-.014),(-.006,.014))]
        if independent:points += [(.4222,2.8295),(.418,2.8181)]
        self.s=np.r_[s.ravel(),[a for a,b in points],0.,layout()[4]]
        self.p=np.r_[p.ravel(),[b for a,b in points],0.,0.]
        self.w=[int(np.flatnonzero((self.s==a)&(self.p==b))[0]) for a,b in
                ((k3-5/32,0.),(k3-5/32,np.pi),(k3,0.))]
        self.raw=template(self.s,self.p)
        self.f,self.g=surface(self.raw,0.,False)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        self.du=self.raw[:,1:3,0]
        self.old=basis(self.raw,self.s,self.w)
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.phase=None;self.cache=None;self.primitives={};self.packets={}
        U,Y,Z=np.moveaxis(self.raw,-1,0);H=Z+constant(1.);rs=constant(self.s);rs[:,1]=1.
        one=constant(np.ones_like(self.s))
        self.keep=one-prod(smooth_jet((constant(-.19)-U)/.22),smooth_jet((rs-constant(k3))/.18))
        R=[]
        for i in self.w:
            dif=[x-constant(x[i,0]) for x in (U,Y,Z)]
            norm2=sum(prod(x,x) for x in dif)/.23**2
            from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import compose
            d=np.exp(-norm2[:,0]/2);R.append(prod(self.keep,compose(norm2,d,-d/2,d/4)))
        L=np.stack(R,axis=2);self.L=L@np.linalg.inv(L[self.w,0])
        self.section=[self.keep,prod(self.keep,Y),prod(self.keep,H),
                      prod(self.keep,prod(Y,H)),prod(self.keep,prod(Y,Y)),prod(self.keep,prod(H,H))]
        pulses=[]
        for edge in (LEFT+RAMP/2,RIGHT-RAMP/2):
            for width in (RAMP,.033,.14,.36):
                g=gaussian((U-constant(edge))/width)
                pulses.extend(prod(g,f) for f in self.section[:4])
        self.static=self.null(np.stack(pulses,axis=2))
        self.nvar=self.old.shape[-1]+self.static.shape[-1]+8*len(self.section)
    def null(self,b):return b-self.L@b[self.w,0]
    def select(self,t):
        if self.phase==t:return
        self.phase=float(t);self.cache=None
        if t not in self.packets:self.packets[t]=surface(self.raw,t,True)
        base,ideal,turns=self.packets[t];self.primitives={t:base}
        δ=self.f-base
        modes=[δ[:,:,0],δ[:,:,2],*turns]
        changes=np.stack([prod(f,m) for f in self.section for m in modes],axis=2)
        self.b=np.concatenate((self.old,self.static,self.null(changes)),axis=2)
        gram=base[:,1:3]@base[:,1:3].transpose(0,2,1)
        self.identity_error=float(abs(self.W@(gram-ideal)@self.W.transpose(0,2,1)).max())
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        row['new_reference_top_diameter']=2.696
        row['D_gap_lower']=max(0.,row['D']-2.696)/2
        row['raw_rank_one_tensor_binary_max_component']=self.identity_error
        return row,packet
