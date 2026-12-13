"""R924 prescribed core and matching geometry joined to the true R932 nonplanar turns."""
from collections import OrderedDict
from types import SimpleNamespace
import numpy as np
import prescribed_exit_material_torus as previous
from continuous_dwell_cartesian_position import Words
from nonplanar_dwell_position import Model,extra

control,tc=previous.control,previous.tc

def size(sp):
    sides,r,a,t,c=previous.size(sp)
    return sides,r+extra(sp),a,t,c

def lift(z,sp):
    out=np.zeros(size(sp))
    old=sp["previous_normal_modes_per_turn"]
    new=sp["normal_modes_per_turn"]
    n=z.shape[1]-5*old
    a,t=z.shape[2:4]
    out[:,:n,:a,:t]=z[:,:n]
    offset=out.shape[1]-5*new
    for arc in range(5):
        begin=n+arc*old
        dest=offset+arc*new
        out[:,dest:dest+old,:a,:t]=z[:,begin:begin+old]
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
