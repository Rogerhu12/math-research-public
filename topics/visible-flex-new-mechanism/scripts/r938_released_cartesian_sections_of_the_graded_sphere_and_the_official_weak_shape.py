"""Complete graded sphere, true horizontal layers and free three-dimensional positions of both witnesses."""
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,prod
from fractions import Fraction
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import (
    Sphere,basis,smooth_jet,layout,ball_table)
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import lift_nodes
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import gaussian
from r938_one_weakly_bent_reference_and_its_polynomial_planar_velocity_fields import template,surface,LEFT,RIGHT,RAMP

from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S,MARKS
from r938_arclength_on_nested_turning_curves_and_the_complete_cartesian_second_jet import field as graded
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def sqchord(pair):
    return sum((Fraction.from_float(float(u))-Fraction.from_float(float(v)))**2 for u,v in zip(*pair))

class GradedSphere(Sphere):
    def __init__(self,nr,na,hot,donor,independent=False):
        self.mode='nested'
        self.donor_times=np.asarray(donor[0]);self.donor_q=np.asarray(donor[1]);self.parent_fields={}
        rs,angles=lift_nodes(nr,na);k3=layout()[3]
        rs=np.unique(np.r_[rs,k3-5/32,k3,.42083333333333334,1.1237862870096171,1.6286796236979553])
        angles=np.unique(np.r_[angles,0.,np.pi,2.825622381636813,2.8161021960881785])
        s,p=np.meshgrid(rs,angles,indexing='ij')
        points=[(.42083333333333334+v,2.825622381636813+w) for v,w in (
            (.002,.005),(-.002,-.005),(.006,-.014),(-.006,.014))]
        if independent:points += [(.4222,2.8295),(.418,2.8181)]
        old=np.column_stack((s.ravel(),p.ravel()))
        for lbl in hot:
            if lbl[0]=='pole':continue
            x,y=lbl
            if min(np.max(abs(old-[x,y]),axis=1))<5e-13:continue
            if not any(max(abs(float(x)-a),abs(float(y)-b))<5e-13 for a,b in points):points.append((x,y))
        self.s=np.r_[s.ravel(),[a for a,b in points],0.,layout()[4]]
        self.p=np.r_[p.ravel(),[b for a,b in points],0.,0.]
        self.w=[int(np.flatnonzero((self.s==a)&(self.p==b))[0]) for a,b in
                ((k3-5/32,0.),(k3-5/32,np.pi),(k3,0.))]
        self.raw=template(self.s,self.p)
        self.f,self.g=surface(self.raw,0.,False)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        self.dh=self.raw[:,1:3,2]
        self.old=basis(self.raw,self.s,self.w)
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
        self.nvar=self.old.shape[-1]+self.static.shape[-1]+8*len(self.section)+6
        self.transfer_mask=one-smooth_jet((H-constant(.05))/.80)
        self.initial_weak=self.f.copy()
        self.initial_compensation=self.initial_weak-graded(self.raw,0.,self.mode)[0]
        self.initial_numeric_difference=float(abs(self.initial_compensation).max())
        self.f=self.initial_weak.copy()
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.upper=(self.raw[:,0,2]+1>=.85)
        for mark in MARKS[:2]:
            x,y=mark[:2];mr=layout()[4]-np.hypot(x,y);mp=np.arctan2(y,x)%(2*np.pi)
            if not hasattr(self,'marks'):self.marks=[]
            self.marks.append(int(np.argmin(abs(self.s-mr)+abs(self.p-mp))))
        self.initial_center_chord=sqchord(self.f[self.marks,0])
        self.emitted_tolerance=.2696

    def null(self,b):return b-self.L@b[self.w,0]

    def select(self,t):
        if self.phase==t:return
        self.phase=float(t);self.cache=None
        key=(self.mode,float(t))
        if key not in self.packets:self.packets[key]=graded(self.raw,t,self.mode)
        X,turns,self.inverse_error=self.packets[key]
        X=self.initial_weak if t==0 else X+(1.-S(t))*self.initial_compensation
        self.primitives={t:X}
        delta=self.f-X;profiles=[delta[:,:,0],delta[:,:,2],*turns]
        fields=np.stack([prod(f,p) for f in self.section for p in profiles],axis=2)
        # At t=1 only the difference between the two material displacements is fixed.
        # Their common translation, the lower tip and the complete upper cap all have free spatial columns.
        common=self.L[:,:,0]+self.L[:,:,1]
        relative=(self.L[:,:,0]-self.L[:,:,1])*(1.-S(t))
        positions=np.stack((common,self.L[:,:,2],relative),axis=2)
        if t not in self.parent_fields:
            old,ideal,directions=surface(self.raw,t,True)
            dq=self.initial_weak-old
            functions=[dq[:,:,0],dq[:,:,2],*directions]
            last=self.null(np.stack([prod(f,m) for f in self.section for m in functions],axis=2))
            c=blend(self.donor_times,self.donor_q,t)
            i=self.old.shape[-1];j=i+self.static.shape[-1]
            if c.shape!=(j+last.shape[-1],3):raise ValueError('donor angular-section basis mismatch')
            motion=self.old@c[:i]+self.static@c[i:j]+last@c[j:]
            self.parent_fields[t]=self.null(np.stack([prod(self.transfer_mask,motion[:,:,k]) for k in range(3)],axis=2))
        self.b=np.concatenate((self.old,self.static,self.null(fields),positions,self.parent_fields[t]),axis=2)
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        Y,_,_,_,E,*_=packet
        row['D_gap_lower']=max(0.,row['D']-2.696)/2
        row['new_reference_top_diameter']=2.696
        row['horizontal_inverse_two_jet_residual']=self.inverse_error
        row['initial_two_primitive_max_difference']=self.initial_numeric_difference
        row['actual_upper_cap_gram_peak']=float(abs(E[self.upper]-1.).max())
        v=(self.W@self.dh[...,None])[:,:,0]
        n=np.linalg.norm(v,axis=1);i=n>1e-8
        u=np.column_stack((-v[i,1],v[i,0]))/n[i,None]
        direction=np.einsum('ni,nij->nj',u,self.W[i])
        speed=np.einsum('ni,nij->nj',direction,Y[i,1:3])
        row['true_horizontal_layer_squared_speed_error']=float(abs(np.sum(speed**2,axis=1)-1).max())
        ix,jx,tip=self.w
        disp=Y[:,0]-self.primitives[self.phase][:,0]
        row.pop('marked_fixed_error',None)
        row['quarter_positions_common_displacement']=((disp[ix]+disp[jx])/2).tolist()
        row['quarter_relative_displacement_error']=float(np.linalg.norm(disp[ix]-disp[jx]))
        row['lower_tip_free_displacement']=disp[tip].tolist()
        gap=sqchord(Y[self.marks,0])-self.initial_center_chord
        row['two_distinguished_centers_squared_chord_change_binary']=str(gap)
        return row,packet
