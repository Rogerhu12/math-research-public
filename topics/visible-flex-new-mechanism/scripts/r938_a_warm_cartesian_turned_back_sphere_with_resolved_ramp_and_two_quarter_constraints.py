"""One warm Cartesian sphere, original and widened moving turn, and derivative-resolved entrance and exit bands."""
import numpy as np
from r938_widening_only_the_moving_turn_on_the_same_scale_four_reference import world,shoulder_angle
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import (
    Sphere,reference,basis,field,layout,coordinates,constant,compose,prod,smooth_jet,ball_table)
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S

def blend(times,values,t):
    j=min(max(0,int(np.searchsorted(times,t,side='right')-1)),len(times)-2)
    f=S((t-times[j])/(times[j+1]-times[j]))
    return (1-f)*values[j]+f*values[j+1]

def gaussian(z):
    v=z[:,0];e=np.exp(-v*v/2)
    return compose(z,e,-v*e,(v*v-1)*e)

def labels(state,independent):
    rows=state['selected']+state['independent']
    labels=[]
    for r in rows:
        labels.extend([r['gram_peak'][0],r['minimum'][0],r['curvature'][1],r['balls'][1],r['balls'][2],r['component'][0]])
    a,p=.42083333333333334,2.825622381636813
    offsets=[(0,0),(.002,0),(-.002,0),(0,.006),(0,-.006),(.009,.018),(-.009,-.018)]
    if independent:offsets.extend([(.0017,.0033),(-.0017,-.0033),(.0043,-.0081),(-.0043,.0081)])
    labels.extend([[a+ds,p+dp] for ds,dp in offsets])
    return sorted(set(tuple(map(float,x)) for x in labels if x[0]!='pole'))

def paired(extra):
    by_s={}
    for s,p in extra:by_s.setdefault(s,[]).append(p)
    cache={}
    for s,ps in by_s.items():
        values=field(np.array([s]),np.array(ps),0.)[0]
        cache.update({(s,p):v for p,v in zip(ps,values)})
    return np.stack([cache[x] for x in extra])

def refined_reference(nr,na,state,kind,independent):
    s,p,F,w0=reference(nr,na);k3=layout()[3]
    labels0={(float(a),float(b)):i for i,(a,b) in enumerate(zip(s[:-2],p[:-2]))}
    extra=[]
    def include(pair):
        if pair in labels0:return labels0[pair]
        i=len(s)-2+len(extra);labels0[pair]=i;extra.append(pair);return i
    w=w0 if kind=='old' else [include((k3-7/32,0.)),include((k3-7/32,np.pi)),w0[2]]
    for a,b in labels(state,independent):
        if (a,b) in labels0:continue
        # The original observation is retained as the material representative when two
        # independently generated grids round the same registration a few ulps apart.
        existing=np.array(list(labels0))
        if np.any((abs(existing[:,0]-a)<2e-13)&(abs(existing[:,1]-b)<2e-13)):continue
        include((a,b))
    if extra:
        new=paired(extra)
        s=np.r_[s[:-2],[v[0] for v in extra],s[-2:]]
        p=np.r_[p[:-2],[v[1] for v in extra],p[-2:]]
        F=np.concatenate((F[:-2],new,F[-2:]))
    return s,p,F,w0,w,extra

class WarmSphere(Sphere):
    def __init__(self,nr,na,donor,kind,independent=False):
        self.s,self.p,self.f,w0,self.w,self.added=refined_reference(nr,na,donor,kind,independent)
        self.kind=kind;self.old_ts=np.asarray(donor['time_nodes']);self.old_q=np.asarray(donor['node_coefficients'])
        self.coords=coordinates(self.f);U,H,_=self.coords
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        X,Y,Z=np.moveaxis(self.f,-1,0);rs=constant(self.s);rs[:,1]=1.
        c=constant(np.ones(len(rs)))
        self.keep=c-prod(smooth_jet((constant(-.19)-X)/.22),smooth_jet((rs-constant(layout()[3]))/.18))
        self.old_B=basis(self.f,self.s,w0)
        self.base_B=self.old_B if kind=='old' else basis(self.f,self.s,self.w)
        cardinal=[]
        for i in self.w:
            delta=[x-constant(x[i,0]) for x in (X,Y,Z)]
            norm2=sum(prod(d,d) for d in delta)/(.23**2)
            e=np.exp(-norm2[:,0]/2)
            cardinal.append(prod(self.keep,compose(norm2,e,-e/2,e/4)))
        L=np.stack(cardinal,axis=2);self.L=L@np.linalg.inv(L[self.w,0])
        self.warm_adjustment=self.old_B[self.w,0]@self.old_q[-1]
        if kind!='old':self.old_B=self.null(self.old_B)
        self.static=[]
        # Each scalar multiplies an independent free Cartesian vector. The turn at
        # both ends has its narrow and broad physical scales represented explicitly.
        eps=.05 if kind=='wide' else 1/256
        radius=.275 if kind=='wide' else .28
        for middle in (-.4+eps/2,-.4+radius*np.pi+eps/2):
            for width in (eps,.045,.15,.36):
                g=gaussian((U-constant(middle))/width)
                for a in (c,Y,H,prod(Y,H)):self.static.append(prod(self.keep,prod(g,a)))
        self.static=self.null(np.stack(self.static,axis=2))
        self.windows=[self.keep,prod(self.keep,H),prod(self.keep,Y),
            prod(self.keep,smooth_jet((U-constant(-.50))/.25)),
            prod(self.keep,smooth_jet((constant(.57)-U)/.25))]
        self.nvar=self.base_B.shape[-1]+self.static.shape[-1]+2*len(self.windows)
        self.cache=None;self.primitives={};self.phase=None
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
    def null(self,B):
        return B-self.L@B[self.w,0]
    def select(self,t):
        if self.phase==t:return
        self.phase=float(t);self.cache=None
        U=world(self.f,float(t),self.kind,self.coords)
        warm=self.old_B@blend(self.old_ts,self.old_q,t)
        self.primitives={t:U+warm}
        # The exact six jets of the full transition, including its second spatial
        # derivative, provide low-dimensional cancellation directions at every time.
        diff=self.f-U
        fields=np.stack([prod(v,diff[:,:,j]) for v in self.windows for j in (0,2)],axis=2)
        self.b=np.concatenate((self.base_B,self.static,self.null(fields)),axis=2)
