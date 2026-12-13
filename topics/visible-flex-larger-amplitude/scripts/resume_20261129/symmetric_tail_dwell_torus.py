"""R924 prescribed core and matching geometry with every R932 and R942 turn mode."""
from collections import OrderedDict
from types import SimpleNamespace
import numpy as np
import prescribed_exit_material_torus as previous
from continuous_dwell_cartesian_position import Words
from symmetric_tail_dwell_position import Model,extra

control,tc=previous.control,previous.tc

def size(sp):
    sides,r,a,t,c=previous.size(sp)
    return sides,r+extra(sp),a,t,c

def lift(z,sp):
    out=np.zeros(size(sp))
    old_counts=(sp["previous_normal_modes_per_turn"],sp["previous_symmetric_modes_per_turn"])
    new_counts=(sp["normal_modes_per_turn"],sp["symmetric_modes_per_turn"])
    n=z.shape[1]-5*sum(old_counts)
    out_prefix=out.shape[1]-5*sum(new_counts)
    angular,temporal=z.shape[2:4]
    out[:,:n,:angular,:temporal]=z[:,:n]
    prior=n
    nxt=out_prefix
    for old,new in zip(old_counts,new_counts):
        for arc in range(5):
            begin=prior+arc*old
            dest=nxt+arc*new
            out[:,dest:dest+old,:angular,:temporal]=z[:,begin:begin+old]
        prior+=5*old
        nxt+=5*new
    return out

class Shell(previous.Shell):
    def model(self,q):
        return previous.cached_dwell_model(Words, Model, self,q)

class Tile(previous.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        return previous.initialize_dwell_tile(Shell, Words, self,world,side,q,v,alpha,Ds)

    def words(self,z):
        return previous.load_dwell_words(Model, self,z)

    def derivatives(self):
        return previous.dwell_columns(Model, control, self)

class World(previous.World):
    def shell(self,side,alpha):
        return previous.cached_dwell_shell(Shell, self,side,alpha)
