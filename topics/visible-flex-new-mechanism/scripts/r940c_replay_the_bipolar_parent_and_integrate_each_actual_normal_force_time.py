"""Replay the actual closed Green return and add the three Poisson positions in material coordinates."""
import numpy as np
from r940c_one_normal_force_and_the_full_cartesian_poisson_potential import augmented_basis
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart,Candidate,trig
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class GreenReturn:
    def __init__(self,old,mer,degree,profile,mix):
        self.old=old
        for key in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,key,getattr(old,key))
        self.green=Candidate(old,mer,degree) if profile is not None else None
        if self.green is not None:self.green.set_profile(profile)
        elif mix!=0.:raise ValueError('selected Green geometry requires the saved full profile')
        self.mix=float(mix)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def shift(self,idx,j):return self.old.shift(idx,j)
    def current(self,idx,j):
        if self.green is None:return self.old.current(idx,j)
        return self.green.value(self.mix,idx,j,False)


class Position:
    @measured('C_actual_closed_normal_force_pole_regular_full_Cartesian_position_and_two_material_jets')
    def __init__(self,old,mer,degree):
        self.old=old
        for key in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,key,getattr(old,key))
        self.Y=augmented_basis(mer,chart(mer,self.names,self.material),degree);self.cache={}
    def shift(self,idx,j):return self.old.shift(idx,j)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def parts(self,q):return float(q[0])
    def set_profile(self,table):
        if table.ndim!=3 or table.shape[1:]!=(self.Y.shape[2],3):
            raise ValueError('normal-force solution and pole-regular Cartesian basis disagree')
        self.table=table;self.cache.clear()
    def value(self,gain,idx,j,new):
        base=self.old.current(idx,j)
        if gain==0.:return base
        if j not in self.cache:
            self.cache[j]=trig(self.table,2*np.pi*j/self.angles)
        return base+gain*(self.Y[self.shift(idx,j)]@self.cache[j])
