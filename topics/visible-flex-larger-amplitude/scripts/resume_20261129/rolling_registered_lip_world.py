"""The two complete physical area-root shells, augmented by true shape words and a marked rolling registration."""
import numpy as np
import area_registered_lip_world as previous
from calibrated_rolling_physical_modes import Shape
from rolling_true_lip_map import FrozenMap
from harmonic_lip_material_flow import pull_jet

control=previous.control
size,lift=previous.size,previous.lift

class Prior:
    def __init__(self,w):self.w=w
    def __getattr__(self,k):return getattr(self.w,k)
    def chart(self,piece,x,q,t):return previous.World.chart(self.w,piece,x,q,t)

class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.,material_level=None,graph=None,targets=None,rolling=None):
        super().__init__(sp,family,design,z,level,material_level,graph,None)
        src=Shape(self.base.origin,self.base.patches,sp)
        self.base.origin=src
        for p in self.base.patches:p.origin=src
        object.__setattr__(self,"rolling_maps",{});object.__setattr__(self,"rolling_failures",{})
        object.__setattr__(self,"prior_area",Prior(self))
        if rolling is not None:self.install_rolling_words(rolling)
        if targets is not None:self.freeze_area(targets)
    def install_rolling_words(self,words):
        if words.shape!=self.base.origin.words.shape:raise ValueError("wrong actual rolling physical word shape")
        self.base.origin.words=np.asarray(words).copy()
        self.base.roots.clear();self.base.root_failures.clear()
        self.area_maps.clear();self.area_errors.clear();self.area_initial.clear()
        self.material_cache.clear();self.registration_reports.clear();self.registration_failures.clear()
        self.harmonic.initial={}
        self.rolling_maps.clear();self.rolling_failures.clear()
    def rolling_map(self,side,t):
        key=side,float(t)
        if key in self.rolling_failures:raise ArithmeticError(self.rolling_failures[key])
        if key not in self.rolling_maps:
            try:self.rolling_maps[key]=FrozenMap(self,side,t)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                self.rolling_failures[key]=str(exc);raise
        return self.rolling_maps[key]
    def chart(self,piece,x,q,t):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));sh=x.shape
        if piece in (0,2) or not t or not self.base.enabled:return self.base.chart(piece,x,q,t)
        xx=x.ravel();qq=q.ravel();side=(piece-1)//2;band=self.sp["registration_open_collar"]
        direct=(xx<=band)|(xx>=1-band);j=np.empty((len(xx),6,3))
        if np.any(direct):j[direct]=self.base.chart(piece,xx[direct],qq[direct],t)
        ids=np.flatnonzero(~direct)
        if len(ids):
            r=self.rolling_map(side,t)
            for begin in range(0,len(ids),768):
                sub=ids[begin:begin+768];st=r.jet(xx[sub],qq[sub]);p=st[0]
                j[sub]=pull_jet(self.base.chart(piece,p[:,0],p[:,1],t),st)
        return j.reshape(sh+(6,3))

def lift_shape(previous_words,w):
    a=np.zeros_like(w.base.origin.words)
    if previous_words is not None:a[:,:previous_words.shape[1],:]=previous_words
    return a
