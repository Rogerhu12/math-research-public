"""Differentiate the contact and material data of the latitude-deformed wide image and its rotated hard disk."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.optimize import linprog
import r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims as bound
import r938_optimize_the_curvature_and_two_rolling_ball_contacts_of_a_bounded_wide_surface_on_the_registered_metric as old
import r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets as diam
import r938_redistribute_the_latitudes_of_each_true_wide_radius_sphere_and_turn_its_entire_polar_disk_in_space as warp
from r938_transport_both_wide_material_coordinates_and_the_world_tangents_on_the_frozen_two_fan_metric import Labels

def hard_window(left,l,L,S,H,cut,hi,old_error):
    def ar(x):
        f=Q(float(x));return arb(f.numerator)/arb(f.denominator)
    # The finite one-sided real Fourier convention is used by the measured lower collar.
    rows=left.controls[0][left.arc[:-1]<=np.nextafter(l*L,np.inf),:,:,2]
    if not len(rows):raise ValueError('The hard collar contains no polynomial span')
    n=rows.shape[-1];scale=2**48
    if not np.all(np.isfinite(rows)) or max(np.abs(rows).max(),1)*scale*(2*n+2)>2**62:
        raise ArithmeticError('Fixed-point upper sum exceeds the safe dyadic range')
    upper=np.ceil(scale*rows[:,:,0].real).astype(np.int64)
    for a in (rows[:,:,1:].real,rows[:,:,1:].imag):
        upper+=np.sum(np.ceil(scale*abs(a)).astype(np.int64),axis=2)
    lower_host=max(float(upper.max())/scale,.325)
    th=ar(cut)+(1-ar(hi))*ar(L)/ar(S)
    upper_cap=ar(H)-ar(S)*(1-th.cos())-arb(old_error)
    lower=np.nextafter(lower_host+.0015,np.inf);upper_bound=np.nextafter(float(upper_cap.lower())-.0045,-np.inf)
    if not 0<lower<upper_bound:raise ValueError('The donors do not expose the required physical height interval')
    return lower,upper_bound,dict(collar_maximum_height_numerator=int(upper.max()),denominator=scale,
             cutoff_lower=float(lower),entire_polar_minimum_height=str(upper_cap),cutoff_upper=float(upper_bound))

class World:
    def __init__(self,base,base_controls,shell):
        self.base=base;self.controls=base_controls;self.shell=shell;self.world=base.world
    def prepare(self,x,phi,table=None):
        return self.shell.prepare(self.base.field(x,phi,self.controls,table))
    def apply(self,data,p,columns=False):
        return self.shell.apply(data,p,columns)
    def field(self,x,phi,p,table=None):
        return self.apply(self.prepare(x,phi,table),p)

class Native:
    def __init__(self,space,x,phi):
        self.space=space;self.x=x;self.phi=phi;self.xx,self.uu=np.meshgrid(x,phi,indexing='ij')
        source=old.Native(space.base,x,phi).read(space.controls)
        self.data=space.shell.prepare(source)
    def read(self,p,diff=False):return self.space.apply(self.data,p,diff)

class Marking(Labels):
    def __init__(self,knots,modes):
        super().__init__(knots,modes)
        self.old_m=modes
        self.terms=[[(2*k,0) for k in range(modes+1)]+[(1,0),(1,1),(2,1),(3,0),(3,1)],
                    [(2*k,1) for k in range(1,modes+1)]+[(0,0),(1,0),(1,1),(2,0),(3,0),(3,1)]]
        self.na=self.n*len(self.terms[0]);self.nb=self.n*len(self.terms[1]);self.size=self.na+self.nb
    def embed(self,p):
        sep=self.n*(self.old_m+1);v=[]
        for arr,terms in zip((p[:sep],p[sep:]),self.terms):
            src=arr.reshape(self.n,-1);out=np.zeros((self.n,len(terms)));out[:,:src.shape[1]]=src;v.append(out.ravel())
        return np.concatenate(v)
    def cols(self,x,u,i,j):
        b=np.nan_to_num(self.B(x,nu=i));out=[]
        for row in self.terms:
            trig=np.stack([k**j*np.cos(k*u+(j-s)*np.pi/2) for k,s in row])
            out.append(np.einsum('ni,kn->ikn',b,trig).reshape(-1,len(x)))
        return out
    def bound(self,p):
        n=len(self.t)-6;parts=[]
        for arr,terms in zip((p[:self.na],p[self.na:]),self.terms):
            a=np.pad(arr.reshape(self.n,-1),((3,3),(0,0)))
            den=self.t[6:6+n-1]-self.t[1:n]
            d=5*np.diff(a,axis=0)/den[:,None]
            parts.append([float(abs(d).sum(axis=1).max()),float((abs(a)*np.array([k for k,s in terms])).sum(axis=1).max())])
        return float(np.linalg.norm(parts,2)),parts

def rigid(X,w,deriv=False):
    g=float(w@w);k=np.sqrt(g);a=np.sinc(k/np.pi);b=.5*np.sinc(k/(2*np.pi))**2
    U=np.cross(w,X);V=np.cross(w,U);Y=X+a*U+b*V
    if not deriv:return Y
    if g<1e-6:
        da=-1/6+g/60-g*g/1680;db=-1/24+g/360-g*g/13440
    else:da=(np.cos(k)-a)/(2*g);db=(a-2*b)/(2*g)
    J=[]
    for e,dg in zip(np.eye(3),2*w):
        Z=np.cross(e,X);J.append(dg*(da*U+db*V)+a*Z+b*(np.cross(e,U)+np.cross(w,Z)))
    return Y,np.array(J)

class Hard:
    def __init__(self,points,nlower):
        self.points=points;self.nlower=nlower
    def move(self,w):
        (X,JX),(N,JN)=[rigid(a[self.nlower:],w,True) for a in self.points]
        return (np.vstack((self.points[0][:self.nlower],X)),np.vstack((self.points[1][:self.nlower],N))),(JX,JN)

class Budget(diam.Budget):
    def __init__(self,F,C,hard,w):
        P,self.hard_var=hard.move(w);self.first=len(F[0])+hard.nlower
        super().__init__(F,C,P,0.)
    def column(self,a,j):
        i=j%self.nbase
        if i<self.first:return super().column(a,j)
        v=np.zeros((len(a),3));basis=self.hard_var[int(a is self.dN)]
        v[-3:]=basis[:,i-self.first]*(self.REF if j>=self.nbase else 1.)
        return v

def geometry(site,p,hard,diff,opt):
    ans=site.read(p,diff);F,C=ans if diff else (ans,None);B=Budget(F,C,hard,p[-3:])
    balls,br=B.balls(B.r,B.dr,opt['bounded_contact_rows']);pks=abs(B.k).max(axis=1);ii=int(pks.argmax())
    data=dict(**B.identity(),curvature=float(pks[ii]),peak=[float(site.xx.ravel()[ii]),float(site.uu.ravel()[ii])],
              peak_world=F[0,ii].tolist(),origin_radius=float(np.linalg.norm(F[0],axis=1).max()),balls=balls)
    if not diff:return data,None
    K,J,_=old.fit.W.curvature_rows(F,C);cr=[]
    for j in (0,1):
        for s in (-1,1):
            val=s*B.r*K[:,j];ids=np.argsort(-val)[:opt['bounded_curvature_rows']]
            cr.extend((val[i],s*(B.r*J[:,j,i]+K[i,j]*B.dr)) for i in ids)
    cr.append((B.r*opt['fixed_shoulder_peak'],opt['fixed_shoulder_peak']*B.dr))
    wp=opt['dynamic_ball_weight']
    return data,(F,C,cr,[(1+wp*q,wp*g) for q,g in br])

def proposal(p,labels,marking,shell,radius,sp,v,J,paths,dp,weights,steps,opt,checkpoint=None):
    F,C,cr,br=sp;ns=len(p);nl=len(labels);n=ns+nl;rows=[];rhs=[]
    def block(Y,G,i):
        Z=np.zeros((len(Y),n+4));Z[:,:G.shape[1]]=G;Z[:,n+i]=-1;rows.append(Z);rhs.append(-np.asarray(Y))
    for i,row in enumerate((cr,br)):
        if row:y,g=zip(*row);block(y,np.stack(g),i)
    value=v.ravel();G=J.reshape(len(value),n)
    block(value,G,2);block(-value,-G,2)
    sc=opt['bounded_distance_weight'];block([sc*paths['spread']],sc*dp[None,:],3)
    T=old.trust_rows(F,C,opt['bounded_trust'],opt['trust_sites'])
    T=np.pad(T,((0,0),(0,nl+4)));rows.extend((T,-T));rhs.extend((np.ones(len(T)),np.ones(len(T))))
    limits=np.r_[np.full(ns-3,steps[0]),np.full(3,steps[1]),np.full(nl,steps[2])]
    lp=linprog(np.r_[np.zeros(n),weights],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
               bounds=list(zip(-limits,limits))+[(0,None),(1,None),(0,None),(0,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    ds,dl=lp.x[:ns],lp.x[ns:n]
    if checkpoint is not None:checkpoint(ds,dl,lp.x[n:])
    jet,scale=old.fit.trust(F,np.tensordot(ds,C,axes=1),opt['bounded_trust'])
    def safe(t):
        q=shell.chart_bound(p+t*ds,radius)
        return min(q['latitude'],q['pose'])>.02 and marking.bound(labels+t*dl)[0]<opt['label_operator_bound']
    if not safe(scale):
        a,b=0.,scale
        for _ in range(37):
            t=(a+b)/2
            if safe(t):a=t
            else:b=t
        scale=a
    return ds*scale,dl*scale,dict(rows=[len(cr),len(br),2*len(value),1,2*len(T)],
          epigraph=lp.x[n:].tolist(),six_jet=jet,scale=float(scale),physical_columns=ns,material_columns=nl)
