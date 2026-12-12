"""Apply opposite Gauss supports across a seam protected by its actual one-dimensional normal energy."""
import numpy as np
from scipy.spatial import cKDTree
import shared_support_differential_on_two_true_gauss_sheets as support


class Cut:
    def __init__(self,axis,offset,intervals=36,cover_order=8,padding=.064):
        self.axis,self.offset=axis,offset
        self.intervals,self.order,self.padding=intervals,cover_order,padding

    def strips(self,s):
        q=[]
        for offset in (self.offset,(self.offset+.5)%1.):
            z=np.empty((len(s),2));z[:,self.axis]=offset;z[:,1-self.axis]=s
            q.append(z)
        return np.concatenate(q)

    def signs(self,q):
        return np.where((q[:,self.axis]-self.offset)%1.<.5,1.,-1.)

    def bounds(self,raw,order=None):
        k=self.intervals
        centers=raw(self.strips((np.arange(k)+.5)/k))[2]
        u,w=np.polynomial.legendre.leggauss(self.order if order is None else order)
        nodes=((np.arange(k)[:,None]+(u+1)/2)/k).ravel()
        dn=raw(self.strips(nodes))[3][:,1-self.axis]
        energy=(dn*dn).sum(1).reshape(2*k,len(w))@w/(2*k)
        return centers,np.sqrt(np.maximum(0.,energy/(2*k)))


def multiply(m,g,H,ix,v,a,b):
    old=m[ix];gg=g[ix].copy()
    H[ix]=v[:,None,None]*H[ix]+old[:,None,None]*b+gg[:,:,None]*a[:,None,:]+a[:,:,None]*gg[:,None,:]
    g[ix]=v[:,None]*gg+old[:,None]*a;m[ix]=old*v


class SignedFeatures(support.Features):
    def __init__(self,n,raw,axes,degree,landmarks,cut,cover):
        super().__init__(n,axes,degree,landmarks)
        front=cKDTree(n)
        for center,r in zip(*cover):
            far=(r+2*cut.padding)**2;near=(r+cut.padding)**2
            ix=np.asarray(front.query_ball_point(center,np.sqrt(far)),dtype=int)
            if not len(ix):continue
            ss=2.-2*(n[ix]@center)
            low=ss<=near
            if np.any(low):
                take=ix[low];self.m[take]=0.;self.mg[take]=0.;self.mh[take]=0.
            inside=(ss>near)&(ss<far);ix=ix[inside]
            if not len(ix):continue
            x=(ss[inside]-near)/(far-near);e=-2*center/(far-near)
            v=x**4*(35.-84*x+70*x*x-20*x**3)
            d=140*x**3*(1-x)**3;d2=420*x*x*(1-x)**2*(1-2*x)
            multiply(self.m,self.mg,self.mh,ix,v,d[:,None]*e,d2[:,None,None]*np.outer(e,e))
        sign=cut.signs(raw);self.m*=sign;self.mg*=sign[:,None];self.mh*=sign[:,None,None]


def choose_cut(events,phase):
    cells=[]
    for e in events:
        P=phase(e['time'])
        for item in e['regular_sheet_pairs']:
            q,_=P.map(np.asarray(item['material']))
            cells.append((q,float(min(3.,item['fixed_defect']))+.05))
    candidates=[(axis,j/12) for axis in (0,1) for j in range(6)]
    def price(a):
        c=Cut(*a);v=[]
        for q,w in cells:
            x=(q[:,c.axis]-c.offset)%1
            margin=np.minimum(abs(x-.5),np.minimum(x,1-x)).min()
            if c.signs(q)[0]!=c.signs(q)[1]:v.append(w*min(1.,margin/.05))
        return sum(v)
    scores=[price(a) for a in candidates];k=int(np.argmax(scores))
    return Cut(*candidates[k]),dict(candidates=candidates,score=scores,pairs=len(cells))
