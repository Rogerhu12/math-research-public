"""The R912 full connector with two positive material maps, Cartesian changes and both real boundary jets."""
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r885_complete_named_scientific_operands import aid
from r912_displaced_circular_meridian_and_folded_sheet import (
    DRIFT,T,TRIM,END,A,H,FRONT,R,HARD,RIM,TOP,core,connector,disk,splitpoints)
from r912_original_three_component_material_on_the_whole_connector import NAME,all_gram,material_box

SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def labels(nr,na,parent):
    return ([('R896',0,0,0)] if parent else [])+[('field',i,j,k) for i in range(nr+1)
              for j in range(-na,na+1) for k in range(5)]

def cheb(i,x):
    a=lift(1.)
    if i==0:return a
    b=x
    for _ in range(1,i):a,b=b,2*x*b-a
    return b

def six(Y,shape,gr=0):
    z=np.zeros(shape)
    return np.stack([np.stack([lift(v).at(i,j,gr)+z for v in Y],axis=-1)
                     for i,j in SIX],axis=-2)

def grid(n,ind):
    y=.5*(1-np.cos(np.pi*np.linspace(0.,1.,n)))
    if ind:y[1:-1]+=.1*np.sin(np.pi*y[1:-1])/(n-1)
    edges=splitpoints()
    return np.unique(np.concatenate([np.r_[a,(a+(b-a)*y)[1:-1],b] for a,b in zip(edges[:-1],edges[1:],strict=True)]))

def anchors():
    k=splitpoints()
    return np.unique(np.r_[k,(k[1:]+k[:-1])/2.,T+.002,T+.008,T+.016,
                              .02,.075,.14,.3,.52,.68,.79])

def native_inverse(f,lo,hi,target):
    for _ in range(53):
        mid=(lo+hi)*.5;left=f(mid)<target
        lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
    return (lo+hi)*.5

class Field:
    def __init__(self,names,q,b,old=None):
        if len(names)!=len(q) or len(set(map(tuple,names)))!=len(q):raise ValueError('inconsistent R912 coefficients')
        self.old=old;self.b=float(b);self.transfer=0.;self.terms=[[] for _ in range(5)]
        for (kind,i,j,k),val in zip(names,q,strict=True):
            if kind=='R896':
                self.transfer=float(val)
                if self.transfer and self.old is None:raise ValueError('missing actual retained donor')
            elif kind=='field' and 0<=k<=4:
                if val:self.terms[k].append((i,j,float(val)))
            else:raise ValueError('unknown physical direction')
        self.floor=(1-.022*sum(abs(v)*(12+2*i*i) for i,j,v in self.terms[3]),
                    1-.035*sum(abs(v*j) for i,j,v in self.terms[4]))
        if min(self.floor)<=.1:raise ValueError('complete material orientation budget lost')

    def basis(self,v,p,k):
        if not self.terms[k]:return lift(0.)
        total=lift(0.);x=2*v-1
        for i,j,amp in self.terms[k]:
            sn,cs=(abs(j)*p).sincos()
            total=total+amp*cheb(i,x)*(sn if j<0 else cs)
        return 64*(v*(1-v))**3*total

    def read(self,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        if np.any(tt<0) or np.any(tt>END):raise ValueError('material point outside the whole connector')
        x=variable(tt,(1,0,0));ang=variable(pp,(0,1,0))
        v0=x/END;v=v0+.022*self.basis(v0,ang,3)
        th=ang+.035*self.basis(v,ang,4);raw=END*v
        # Endpoint material labels are exact in the mathematical two-triangle construction.
        raw=Jet(coefficients={**raw.c,(0,0,0):np.where(tt==0.,0.,np.where(tt==END,END,raw.value))})
        Y=list(connector(raw,th,self.b))
        for k in range(3):Y[k]=Y[k]+.07*self.basis(v,th,k)
        if self.transfer:
            moving,ref=self.old;w=64*(v*(1-v))**3*self.transfer
            m,r=moving.raw(v,th),ref.raw(v,th)
            Y=[z+w*(a-b) for z,a,b in zip(Y,m,r,strict=True)]
        arr=six(Y,tt.shape);area=np.linalg.norm(np.cross(arr[...,2,:],arr[...,1,:]),axis=-1)
        if np.any(area<=0) or not np.all(np.isfinite(arr)):raise ArithmeticError('connector immersion failed')
        return dict(six=arr,raw_t=raw.value,theta=th.value,area=area,chart_lower=self.floor)

    def physical_marks(self,t,theta):
        x,p=np.broadcast_arrays(np.asarray(t,float)/END,np.asarray(theta,float))
        if self.terms[4]:
            pad=1.+.035*sum(abs(a) for i,j,a in self.terms[4])
            ph=native_inverse(lambda az:az+.035*self.basis(lift(x),lift(az),4).value,p-pad,p+pad,p)
        else:ph=p.copy()
        if self.terms[3]:
            v=native_inverse(lambda v0:v0+.022*self.basis(lift(v0),lift(ph),3).value,
                             np.zeros_like(x),np.ones_like(x),x)
        else:v=x.copy()
        return np.where(x==0.,0.,np.where(x==1.,END,END*v)),ph

def arc_columns(row,step,slope):
    z=row.copy();step=np.asarray(step);slope=np.asarray(slope)
    z[...,1,:]=row[...,1,:]/step[...,None]
    z[...,3,:]=(row[...,3,:]-slope[...,None]*z[...,1,:])/step[...,None]**2
    z[...,4,:]=row[...,4,:]/step[...,None]
    return z

def seam_debit(field,p):
    p=np.asarray(p,float);pp=variable(p,(0,1,0))
    R0=six(core(variable(np.full_like(p,FRONT),(1,0,0)),pp),p.shape)
    first=field.read(np.zeros_like(p),p)['six'];last=field.read(np.full_like(p,END),p)['six']
    t=variable(np.zeros_like(p),(1,0,0));q=RIM-t
    plane=six(disk(q,pp,field.b),p.shape)
    def speed(row):
        du=row[...,1,:]
        v=np.linalg.norm(du,axis=-1);a=np.sum(du*row[...,3,:],axis=-1)/v
        return v,a
    left=arc_columns(R0,*speed(R0))
    def at_edge(t0):
        ref=six(connector(variable(np.full_like(p,t0),(1,0,0)),variable(np.pi/2,(0,1,0)),0.),p.shape)
        return speed(ref)
    return np.stack((arc_columns(first,*at_edge(0.))-left,arc_columns(last,*at_edge(END))-plane))

class World:
    def __init__(self,book,identity,old,b=.004):
        self.book=book;self.identity=identity;self.old=old;self.b=b
    def tag(self,par):return [self.identity,list(map(list,par[0])),aid(par[1]),self.b]
    def field(self,par):return Field(*par,self.b,self.old)
    def read(self,par,t,p):
        key=[self.tag(par),aid(t),aid(p)]
        return self.book.unit('R912_complete_registered_world_six',key,lambda:self.field(par).read(t,p))
    def scored(self,par,t,p):
        val=self.read(par,t,p)
        # Never run a charged target primitive from inside a second charged unit.
        target=material_box(self.book,t)
        key=[self.tag(par),aid(t),aid(p),NAME]
        score=self.book.unit('R912_three_original_material_gram_components',key,lambda:all_gram(val['six'],target))
        return val,score
