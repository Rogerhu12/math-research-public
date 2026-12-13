"""Original R942 words, with two independent R950 straight-interval coordinates per lip."""
from collections import OrderedDict
from types import SimpleNamespace
import numpy as np
import prescribed_exit_material_torus as previous
from continuous_dwell_cartesian_position import Words
from null_moment_straight_interval_position import Model,extra
import symmetric_tail_dwell_torus as original

control,tc=previous.control,previous.tc

def size(sp):
    sides,r,a,t,c=previous.size(sp)
    return sides,r+extra(sp),a,t,c

def lift(z,sp):
    out=np.zeros(size(sp))
    old=original.lift(z[:,:-2],sp)
    out[:,:-2]=old
    angular,temporal=z.shape[2:4]
    out[:,-2:,:angular,:temporal]=z[:,-2:]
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
