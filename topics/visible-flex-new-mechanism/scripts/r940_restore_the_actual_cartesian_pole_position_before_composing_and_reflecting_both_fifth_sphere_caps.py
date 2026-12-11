"""Literal Cartesian pole of the built upper cap, checked against its own shrinking material circles."""
import numpy as np

from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import (
    RadialAudit, at, bank)
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import position
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import cardinal
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import time_row


class CompletePole(RadialAudit):
    def pole_jet(self,t):
        V=self.W
        fiber=V.parent
        H=fiber.parent
        oracle=H.F.O
        if not hasattr(self,'original_tip'):
            pair=oracle.W.pair
            y=np.ones(1)
            xyz=position(oracle.W.p,y,np.zeros(1),0.)[0]
            # The clamped annular basis of pair.d and both material shears have
            # zero support here. The local and Cartesian position nets remain.
            a=-pair.loc/pair.width[:,None]
            bump=np.maximum(0.,1.-np.einsum('ni,ni->n',a,a))**4
            xyz+=(bump[:,None]*np.c_[np.ones(len(a)),a]).reshape(-1)@pair.dc[0]
            col=cardinal(-pair.centers[:,0])[0]*cardinal(-pair.centers[:,1])[0]
            xyz+=col@pair.c[0]
            self.original_tip=xyz
        z=self.g.ref.pole0.copy()
        z[0]=self.original_tip
        if t:
            i,s=time_row(float(t),oracle.table['time'])
            z[0]+=(1.-s)*oracle.table['pole'][i]+s*oracle.table['pole'][i+1]
        z+=bank.POLE@at(t,H.F.parent)+V.ext.pole(t,V.sigma)
        z=H.profile.transform(z[None],at(t,H.coef))
        z=fiber.field.transform(z,at(t,fiber.coef))
        return V.field.transform(z,at(t,V.coef))[0]


def check_true_disk_pole(model,pole,times):
    directions=np.array([[1.,0.],[0.,1.],[2**-.5,2**-.5]])
    theta=np.arctan2(directions[:,1],directions[:,0])/(2*np.pi)
    rows=[]
    for t in times:
        t=float(t);z=pole.pole_jet(t)
        exact_d=directions@z[1:3]
        exact_h=np.c_[directions[:,0]**2,2*np.prod(directions,axis=1),directions[:,1]**2]@z[3:]
        obs=[]
        for h in (.004,.002,.001):
            y=1.-h*h
            v=np.r_[theta,theta+.5]
            positions=model.any(t,np.c_[np.full(len(v),y),v]).z[:,0]
            a,b=np.split(positions,2)
            d=(a-b)/(2*h);mid=(a+b)/2
            obs.append((mid,d,2*(mid-z[0])/h**2))
        extrap=[(4*b-a)/3 for a,b in zip(obs[-2],obs[-1])]
        err=[float(np.max(abs(p-q)/(1.+abs(q)))) for p,q in zip(extrap,[z[0],exact_d,exact_h])]
        rows.append(dict(time=t,position=z[0].tolist(),two_pole_distance=2*abs(float(z[0,2])),
                         shrinking_circle_relative_errors=err))
        print('SAME POSITION AND POLAR TWO-JET',t,z[0].tolist(),err,flush=True)
        if not all(np.isfinite(err)) or max(err[0]/1e-7,err[1]/1e-4,err[2]/.003)>1.:
            raise ArithmeticError(('the claimed Cartesian pole does not match its own physical six-jet',rows[-1]))
    return rows
