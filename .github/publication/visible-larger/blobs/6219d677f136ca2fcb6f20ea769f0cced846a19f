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
        key=q.tobytes()
        if key not in self.cache:
            word=Words(self.w,q,self.alpha).values(self.w.z[self.side])
            self.cache[key]=Model(self.w,self.side,self.collar,q,word,self.alpha)
            if len(self.cache)>6:
                self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]

class Tile(previous.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.w=world
        self.side=side
        self.q=q
        self.v=v
        self.alpha=alpha
        self.shell=Shell(world,side,alpha)
        self.control=Words(world,q,alpha)
        self.b=SimpleNamespace(t=world.donor.values(q,alpha)[0])
        self.guide=self.words(world.z[side])

    def words(self,z):
        self.word=self.control.values(z)
        self.columns=None
        self.model=Model(self.w,self.side,self.shell.collar,self.q,self.word,self.alpha)
        return self.shell.physical(self.v,self.q,model=self.model)

    def derivatives(self):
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

class World(previous.World):
    def shell(self,side,alpha):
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
