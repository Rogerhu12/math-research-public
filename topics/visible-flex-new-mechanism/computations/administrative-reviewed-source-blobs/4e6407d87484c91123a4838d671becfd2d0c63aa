"""Couple full macroscopic R940C positions on their common material sphere, with true first and second derivatives."""
from copy import copy
import numpy as np
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940c_a_periodic_unit_speed_chord_and_one_hundred_eighty_spatial_material_controls import MaterialXYZ
from r940c_measured_closed_ring_requests_for_a_periodic_bend_and_a_common_spatial_field import specification


AXES=np.asarray(((1.,1.,1.),(1.,-1.,-1.),(-1.,1.,-1.),(-1.,-1.,1.)))/np.sqrt(3.)


def shape_weights(S):
    g=(S@AXES.T)*(.72/4.)
    g[:,0]+=.25
    return np.stack([prod(g[:,:,i],g[:,:,j])*(1. if i==j else 2.)
                    for i in range(4) for j in range(i,4)],axis=2)


def broaden(op,phase_turn,width_fraction,speed_factor):
    b=copy(op)
    b.width=float((1.-width_fraction)*op.width+width_fraction*.445)
    b.limit=float(np.clip(speed_factor*op.limit,.001,.985))
    b.I1=float(b.primitive(1.,1));b.I2=float(b.primitive(1.,2))
    v,w=op.v,op.w
    b.v=np.cos(phase_turn)*v+np.sin(phase_turn)*w;b.w=np.cross(b.e,b.v)
    d=b.limit**2*b.I2;b.ratio=(1.-d)/(1.+d)
    b.fraction=b.ratio*b.L/np.linalg.norm(b.x0[1]-b.x0[0])
    m=.5*(b.x1[0]+b.x1[1]);b.y1=m+b.ratio*(b.x1-m)
    b.original_orientation=op.original_orientation+phase_turn
    return b


def initial_displacement(model,q):
    if not model.initial_free:return 0.
    c=np.asarray(q).reshape(60,3)[:20].reshape(4,5,3)
    # No translation is removed. Each donor can have a different spatially varying multiplier.
    v=np.linalg.norm(c,axis=2).sum(axis=1)
    return model.D*(4. if model.protect else 1.)*float(v.max())


class Family:
    def __init__(self,branches,scale):
        if len(branches)<2:raise ValueError('the two actually measured alternative positions are required')
        self.sources=[];self.variants=[];self.D=float(scale)
        for b in branches:
            self.sources.append((b['op'],b['model'],np.asarray(b['q']).reshape(60,3)))
        for i,(op,model,q) in enumerate(self.sources):
            if op is not None:
                for angle,w,speed in ((.0,.65,.68),(.57,.28,1.)):
                    self.variants.append((i,broaden(op,angle,w,speed)))
        self.count=len(self.sources)+len(self.variants);self.cut=30*self.count
        self.size=self.cut+180
        m=self.sources[0][1]
        self.extra=MaterialXYZ(m.a,m.b,self.D,False,True)
        self.source_bounds=np.array([initial_displacement(m,q) for _,m,q in self.sources]+[0.]*len(self.variants))

    def spec(self):
        return dict(sources=[specification(o,m) for o,m,_ in self.sources],
                    variants=[(i,specification(op,self.sources[i][1])['bend']) for i,op in self.variants],
                    area_scale=self.D,source_initial_displacement_bounds=self.source_bounds,scalar_shape_columns=self.cut)

    def inherited(self,k):
        c=np.zeros(self.size)
        c[:self.cut].reshape(self.count,3,10)[k,0]=1.
        return c

    def ingredients(self,X,S,beta):
        fields=[];ambient=[]
        for op,m,q in self.sources:
            y=op.world(X,beta) if op is not None else X
            ambient.append(y)
            fields.append((y-X)+m.columns(m.fields(S),beta)@q)
        for i,op in self.variants:
            fields.append(op.world(X,beta)-ambient[i])
        h=.5*(1.-np.cos(beta))
        time=np.array((1.,h,np.sin(beta)))
        W=shape_weights(S)
        WV=(W[:,:,None,:]*time[None,None,:,None]).reshape(len(S),6,30)
        B=self.extra.columns(self.extra.fields(S),beta)
        return fields,WV,B

    def apply(self,X,S,beta,c,jacobian=False,ingredients=None):
        c=np.asarray(c).reshape(self.size)
        fields,W,B=self.ingredients(X,S,beta) if ingredients is None else ingredients
        co=c[:self.cut].reshape(self.count,30);q=c[self.cut:].reshape(60,3)
        ans=X+B@q
        for Y,p in zip(fields,co,strict=True):
            ans=ans+prod((W@p)[:,:,None],Y)
        if not jacobian:return ans
        blocks=[prod(W[:,:,None,:],y[:,:,:,None]) for y in fields]
        blocks.append((B[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(X),6,3,180))
        return ans,np.concatenate(blocks,axis=3)

    def diameter_upper(self,c):
        """Whole initial reference diameter plus the oscillation bound for this exact coefficient body."""
        c=np.asarray(c).reshape(self.size);co=c[:self.cut].reshape(self.count,3,10)
        weight=np.max(abs(co[:,0]),axis=1)
        return float(10.8+2*(weight@self.source_bounds+initial_displacement(self.extra,c[self.cut:])))

    def initial_upper_support(self,c):
        c=np.asarray(c).reshape(self.size);co=c[:self.cut].reshape(self.count,3,10)
        j=np.argmax(abs(co[:,0]),axis=1);g=np.zeros_like(co)
        g[np.arange(self.count),0,j]=2*self.source_bounds*np.sign(co[np.arange(self.count),0,j])
        q=c[self.cut:].reshape(60,3);a=q[:20].reshape(4,5,3);norm=np.linalg.norm(a,axis=2)
        i=int(np.argmax(norm.sum(axis=1)));z=np.zeros_like(a)
        z[i]=2*self.extra.D*np.divide(a[i],norm[i,:,None],out=np.zeros_like(a[i]),where=norm[i,:,None]>0)
        tail=np.zeros_like(q);tail[:20]=z.reshape(20,3)
        return self.diameter_upper(c),np.r_[g.ravel(),tail.ravel()]
