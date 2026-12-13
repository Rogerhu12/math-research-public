"""Two physical polynomial cores, real native collars, prescribed Hermite rims and the R905 material primitive."""
from collections import OrderedDict
import continuous_dwell_material_torus as parent
from prescribed_exit_cartesian_shoulders import Shoulder

control=parent.control
size,lift=parent.size,parent.lift
tc=parent.tc
from types import SimpleNamespace
import numpy as np
from continuous_dwell_cartesian_position import Words
from prescribed_exit_dwell_position import Model


class Shell(parent.Shell):
    def model(self,q):
        key=q.tobytes()
        if key not in self.cache:
            word=Words(self.w,q,self.alpha).values(self.w.z[self.side])
            self.cache[key]=Model(self.w,self.side,self.collar,q,word)
            if len(self.cache)>6:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]

class Tile(parent.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.w=world;self.side=side;self.q=q;self.v=v;self.alpha=alpha
        self.shell=Shell(world,side,alpha);self.control=Words(world,q,alpha)
        self.b=SimpleNamespace(t=world.donor.values(q,alpha)[0])
        self.guide=self.words(world.z[side])
    def words(self,z):
        self.word=self.control.values(z);self.columns=None
        self.model=Model(self.w,self.side,self.shell.collar,self.q,self.word)
        return self.shell.physical(self.v,self.q,model=self.model)
    def derivatives(self):
        if self.columns is not None:return self.columns
        n=len(self.word);nq=len(self.q);h=1.e-24
        # Each group is an independent constant material-word perturbation.
        # All groups use original physical collars, central coefficients and phase.
        group=np.repeat(np.arange(n),nq);q=np.tile(self.q,n)
        shifted=[type(v)(np.tile(v.v,n)+1j*h*(group==j),np.tile(v.d,n),np.tile(v.dd,n))
                 for j,v in enumerate(self.word)]
        model=Model(self.w,self.side,self.shell.collar,q,shifted)
        central=(self.v>self.w.edge)&(self.v<control.L-self.w.edge)
        l=self.v[central]-self.w.edge
        cur=model.read(np.repeat(l,len(q)),np.tile(np.arange(len(q)),len(l)))
        col=cur.imag.reshape(len(l),n,nq,6,3)/h
        self.columns=np.zeros((n,len(self.v),nq,6,3))
        self.columns[:,central]=np.swapaxes(col,0,1)
        return self.columns


class World(parent.World):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.target_shoulders=OrderedDict()

    def shell(self,side,alpha):
        if self.cache_words is not self.z:
            self.cache.clear();self.cache_words=self.z
        key=side,float(alpha)
        if key not in self.cache:
            self.cache[key]=Shell(self,side,alpha)
            if len(self.cache)>8:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]

    def collar(self,side,phase):
        key=side,float(phase)
        if key not in self.target_shoulders:
            self.target_shoulders[key]=Shoulder(self,side,float(phase),super().collar)
            if len(self.target_shoulders)>12:self.target_shoulders.popitem(last=False)
        self.target_shoulders.move_to_end(key)
        return self.target_shoulders[key]


# Dwell models differ in their word maps and in whether the complex step
# must inherit the base column of the current solution.
def cached_dwell_model(Words, Model, self,q):
    key=q.tobytes()
    if key not in self.cache:
        word=Words(self.w,q,self.alpha).values(self.w.z[self.side])
        self.cache[key]=Model(self.w,self.side,self.collar,q,word,self.alpha)
        if len(self.cache)>6:
            self.cache.popitem(last=False)
    self.cache.move_to_end(key)
    return self.cache[key]


def initialize_dwell_tile(Shell, Words, self,world,side,q,v,alpha,Ds):
    self.w=world
    self.side=side
    self.q=q
    self.v=v
    self.alpha=alpha
    self.shell=Shell(world,side,alpha)
    self.control=Words(world,q,alpha)
    self.b=SimpleNamespace(t=world.donor.values(q,alpha)[0])
    self.guide=self.words(world.z[side])


def load_dwell_words(Model, self,z):
    self.word=self.control.values(z)
    self.columns=None
    self.model=Model(self.w,self.side,self.shell.collar,self.q,self.word,self.alpha)
    return self.shell.physical(self.v,self.q,model=self.model)


def dwell_columns_from_base(Model, control, self):
    if self.columns is not None:
        return self.columns
    n=len(self.word)
    h=1.e-24
    central=(self.v>self.w.edge)&(self.v<control.L-self.w.edge)
    l=self.v[central]-self.w.edge
    self.columns=np.zeros((n,len(self.v),len(self.q),6,3))
    for start in range(0,n,4):
        ids=np.arange(start,min(start+4,n))
        group=np.repeat(ids,len(self.q))
        q=np.tile(self.q,len(ids))
        shifted=[type(v)(np.tile(v.v,len(ids))+1j*h*(group==j),np.tile(v.d,len(ids)),
                        np.tile(v.dd,len(ids))) for j,v in enumerate(self.word)]
        model=Model(self.w,self.side,self.shell.collar,q,shifted,self.alpha,column_base=self.model)
        res=model.read(np.repeat(l,len(q)),np.tile(np.arange(len(q)),len(l)))
        col=res.imag.reshape(len(l),len(ids),len(self.q),6,3)/h
        for off,wordid in enumerate(ids):
            self.columns[wordid,central]=col[:,off]
    return self.columns


def dwell_columns(Model, control, self):
    if self.columns is not None:
        return self.columns
    n=len(self.word)
    h=1.e-24
    central=(self.v>self.w.edge)&(self.v<control.L-self.w.edge)
    l=self.v[central]-self.w.edge
    self.columns=np.zeros((n,len(self.v),len(self.q),6,3))
    for start in range(0,n,4):
        ids=np.arange(start,min(start+4,n))
        group=np.repeat(ids,len(self.q))
        q=np.tile(self.q,len(ids))
        shifted=[type(v)(np.tile(v.v,len(ids))+1j*h*(group==j),np.tile(v.d,len(ids)),
                        np.tile(v.dd,len(ids))) for j,v in enumerate(self.word)]
        model=Model(self.w,self.side,self.shell.collar,q,shifted,self.alpha)
        res=model.read(np.repeat(l,len(q)),np.tile(np.arange(len(q)),len(l)))
        col=res.imag.reshape(len(l),len(ids),len(self.q),6,3)/h
        for off,wordid in enumerate(ids):
            self.columns[wordid,central]=col[:,off]
    return self.columns


def cached_dwell_shell(Shell, self,side,alpha):
    if self.cache_words is not self.z:
        self.cache.clear()
        self.cache_words=self.z
    key=side,float(alpha)
    if key not in self.cache:
        self.cache[key]=Shell(self,side,alpha)
        if len(self.cache)>8:
            self.cache.popitem(last=False)
    self.cache.move_to_end(key)
    return self.cache[key]
