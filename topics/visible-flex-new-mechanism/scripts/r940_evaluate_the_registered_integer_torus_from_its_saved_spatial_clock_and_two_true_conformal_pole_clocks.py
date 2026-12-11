"""Evaluate an optional independent cubic correction to the pole of a registered integer torus."""
import numpy as np

import portable_registered_integer_world as portable
import localized_confirmed_marked_class_on_original_integer_spline as local

saved=portable.saved
reg=saved.reg


def delta(t,time,centers,den):
    if t<=time[0]:return centers[0].astype(float)/int(den)
    if t>=time[-1]:return centers[-1].astype(float)/int(den)
    j,a=reg.time_row(time,t);u=a[1];w=u*u*(3-2*u)
    return ((1-w)*centers[j]+w*centers[j+1])/int(den)


class Movie(saved.Movie):
    def __init__(self,K,ts,g,layers,extra=None):
        super().__init__(K,ts,g,layers);self.extra_pole=extra

    def extra_at(self,t):
        if self.extra_pole is None:return np.zeros(3)
        return delta(t,*self.extra_pole)

    def state(self,t):
        if self.extra_pole is None:return super().state(t)
        c=saved.fit.context_at(self.g,self.ts,t,self.layers)
        P=reg.mix(self.ts,t,self.K)/reg.DEN;mp=self.g['maps'];k,w=reg.time_row(mp['knots'],t)
        b=w@(mp['centers'][k:k+2]/int(mp['denominator']))+self.extra_at(t)
        normalized=reg.rational_jets(self.area.jets(P),b)
        jac=np.linalg.norm(np.cross(normalized[:,1],normalized[:,2]),axis=1)
        return c,P,b,np.sqrt(self.g['astar']/jac.mean())


class Section(local.Section):
    def __init__(self,movie,t,*args):
        super().__init__(movie,t,*args)
        self.pole=self.pole+movie.extra_at(t)


def load(path):
    old,view=portable.load(path);extra=None
    with np.load(path,allow_pickle=False) as z:
        if 'additive_centers' in z:
            extra=(z['additive_knots'].copy(),z['additive_centers'].copy(),int(z['additive_denominator']))
    return Movie(old.K,old.ts,old.g,old.layers,extra),view
