#!/usr/bin/env python3
"""R815 finite common-pose central construction: two actual scalar roots and the complete half-arc."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly,PchipInterpolator
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from r742_tilted_disk_two_jets import J,unary
from r808_balanced_two_caps_and_whole_graph import material
from r810_preloaded_central_and_full_sewing import reference

A=2.9999
D=.30
EY=np.array([0.,1.,0.])

def clock(x):
    v=np.clip(x,0.,1.);inside=(x>0)&(x<1)
    return v**3*(10+v*(-15+6*v)),np.where(inside,30*v*v*(1-v)**2,0.),np.where(inside,60*v*(1-v)*(1-2*v),0.)

def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/np.maximum(norm(x),1e-15)[...,None]

def unit_frame(T,B):
    T=unit(T);B=unit(B-np.sum(B*T,axis=-1)[...,None]*T)
    return np.stack((T,B,np.cross(B,T)),axis=-1)

@lru_cache(maxsize=12)
def mat_arc(o,count,pre):
    Q=material.quarter(o);sb=material.arc(np.arccos(-A/3),o);q=np.linspace(Q,sb,count+1)
    if pre:
        from r809_prebent_polynomial_waist_cap_guide_and_cauchy_coefficients import initial
        x=1.18-initial(o).profiles[1].x;x=np.unique(x[(x>0)&(x<A)])
        q=np.sort(np.r_[q,material.arc(np.arccos(-x/3),o)]);q=q[np.r_[True,np.diff(q)>2e-10]]
    F=reference(q,o,pre);v=F[:,1];speed=norm(v);speedp=np.sum(v*F[:,2],axis=1)/speed
    g,w=material.rule(o);h=np.diff(q);z=q[:-1,None]+h[:,None]*(1+g)/2
    d=h*(norm(reference(z,o,pre)[...,1,:])@w)/2;rr=np.r_[0.,np.cumsum(d)]
    mapq=BPoly.from_derivatives(q,list(zip(rr,speed,speedp)))
    inv=PchipInterpolator(rr,q);return Q,sb,rr[-1],mapq,inv

class Half:
    def __init__(self,g,count,pre,angle_hint=None):
        self.guide=g;self.o=g.order;self.count=count;self.pre=pre
        self.Q,self.sb,self.S,self.mapq,self.inverse=mat_arc(self.o,count,pre)
        self.u=np.array([np.cos(g.phi),-np.sin(g.phi),0.]);self.plane=np.eye(3)-2*np.outer(self.u,self.u);self.d=g.d
        self.wref=np.r_[reference(np.asarray(self.sb),self.o,pre)[0]]
        def data(r):
            v=reference(self.inverse(r),self.o,pre);t=unit(v[...,1,:]);n=np.cross(EY,t)
            k=np.sum(n*v[...,2,:],axis=-1)/norm(v[...,1,:])**2
            return t,k
        self.data=data
        # The signed frame ODE uses the actual reference curvature, sampled on its own material knots.
        rg=np.unique(np.r_[np.linspace(0,D,65),self.S-np.linspace(0,D,65),np.linspace(0,self.S,count+1)])
        root_x=3*np.sqrt((27-np.sqrt(369))/36);root_r=float(self.mapq(material.arc(np.arccos(-root_x/3),self.o)))
        rg=np.unique(np.r_[rg,root_r]);kk=data(rg)[1];kk[np.argmin(abs(rg-root_r))]=0.
        self.kref=PchipInterpolator(rg,kk);self.nmid=np.array([np.sin(g.phi),np.cos(g.phi),0.])
        tR=data(self.S)[0];self.UM=unit_frame(self.u,self.nmid);self.UR=unit_frame(tR,EY)
        def ramp(h,left):
            init=self.UM if left else self.UR
            def rhs(r,y):
                k=self.kref(r);eta=h*clock(np.asarray((r if left else self.S-r)/D))[0]
                return (y.reshape(3,3)@np.array([[0,0,-k],[0,0,k*eta],[k,-k*eta,0.]])).ravel()
            start,end=(0.,D) if left else (self.S,self.S-D)
            return solve_ivp(rhs,(start,end),init.ravel(),method='DOP853',rtol=2e-11,atol=2e-12,dense_output=True)
        def sample(sol,r):
            v=sol.sol(np.asarray(r).ravel()).T.reshape(np.shape(r)+(3,3));return unit_frame(v[...,0],v[...,1])
        def endpair(h):
            l,r=ramp(h,True),ramp(h,False)
            a,b=sample(l,D),sample(r,self.S-D);da=a[:,1]+h*a[:,0];db=b[:,1]+h*b[:,0]
            return np.dot(self.u,db-da),l,r,a,b,da,db
        self.bracket=[float(endpair(z)[0]) for z in (-.4,0.)]
        self.h=brentq(lambda z:endpair(z)[0],-.4,0.,xtol=4e-14) if g.phase else 0.
        gap,self.ml,self.rr,fa,fb,da,db=endpair(self.h);self.axis=unit(db)
        da=unit(da-self.u*np.dot(self.u,da));db=unit(db-self.u*np.dot(self.u,db))
        spin=np.arctan2(np.dot(self.u,np.cross(da,db)),np.dot(da,db));self.align=Rotation.from_rotvec(spin*self.u).as_matrix()
        self.fa=self.align@fa;self.fb=fb;self.sqrt=np.hypot(1.,self.h)
        a0=unit(self.fa[:,0]-self.axis*np.dot(self.fa[:,0],self.axis))
        b0=unit(self.fb[:,0]-self.axis*np.dot(self.fb[:,0],self.axis))
        theta=np.arctan2(np.dot(self.axis,np.cross(a0,b0)),np.dot(a0,b0))
        pitch=lambda r:np.arctan2(data(r)[0][...,2],data(r)[0][...,0])
        pA=pitch(D);pB=pitch(self.S-D);ref=pA-pB
        hint=ref if angle_hint is None else angle_hint
        self.angle=theta+2*np.pi*round(float((hint-theta)/(2*np.pi)))
        self.delta=self.angle-self.sqrt*ref
        inf_x=3*np.sqrt((27-np.sqrt(369))/36);inf_s=material.arc(np.arccos(-inf_x/3),self.o)
        self.ri=float(self.mapq(inf_s));self.new_inf=self.ri-.241*abs(self.h)
        q=np.unique(np.r_[np.linspace(D,self.S-D,count+1),self.ri,D+.01,self.ri-.01,self.ri+.01,self.S-D-.01])
        gq,wt=material.rule(self.o);step=np.diff(q);rs=q[:-1,None]+step[:,None]*(1+gq)/2;zwt=step[:,None]*wt/2
        def cut(x,lo,hi):return clock((x-lo)/.01)[0]*clock((hi-x)/.01)[0]
        chiang=cut(rs,D,self.S-D);kq=self.kref(rs)
        def angle_cost(mu):return self.sqrt*np.sum(zwt*kq*np.exp(mu*chiang*kq))-self.angle
        lo,hi=-1.,1.
        while angle_cost(lo)>0:lo*=2.
        while angle_cost(hi)<0:hi*=2.
        self.mu=brentq(angle_cost,lo,hi,xtol=1e-13) if g.phase else 0.
        turn=self.sqrt*np.sum(zwt*kq*np.exp(self.mu*chiang*kq),axis=1)
        theta_nodes=np.r_[0.,np.cumsum(turn)]
        def core(r):
            r=np.asarray(r);idx=np.clip(np.searchsorted(q,r,side='right')-1,0,len(q)-2)
            wid=r-q[idx];local=q[idx][...,None]+wid[...,None]*(1+gq)/2
            kk=self.kref(local);inc=self.sqrt*wid/2*np.sum(wt*kk*np.exp(self.mu*cut(local,D,self.S-D)*kk),axis=-1)
            angle=theta_nodes[idx]+inc;rot=Rotation.from_rotvec((angle[...,None]*self.axis).reshape(-1,3)).as_matrix().reshape(r.shape+(3,3))
            k=self.kref(r);return rot@self.fa,k*np.exp(self.mu*cut(r,D,self.S-D)*k)
        self.core=core;self.ramp_sample=sample;nodes=q
        fs=core(rs)[0][...,0]@self.u
        def cutoff(x):
            return np.where(x<self.ri,cut(x,D,self.ri),cut(x,self.ri,self.S-D))
        chi=cutoff(rs);sel=rs<self.ri
        deltas=(self.new_inf-self.ri,self.ri-self.new_inf)
        mass=[np.sum((zwt*chi)[mask])+d for mask,d in zip((sel,~sel),deltas)]
        def density(lam,at,value,cc):
            result=1-cc
            for i,mask in enumerate((sel,~sel)):
                choose=(at<self.ri) if i==0 else (at>=self.ri)
                shift=float(np.max(fs[mask]) if lam>=0 else np.min(fs[mask]))
                den=np.sum((zwt*chi)[mask]*np.exp(lam*(fs[mask]-shift)))
                result[choose]+=cc[choose]*mass[i]*np.exp(lam*(value[choose]-shift))/den
            return result
        wr=lambda x:sample(self.rr,x)[...,0];wl=lambda x:(self.align@sample(self.ml,x))[...,0]
        r1=(1+gq)*D/2;rampint=D/2*((wr(self.S-r1)+wl(r1)).T@wt)
        target=A*np.cos(g.phi)-np.dot(g.d,self.u)/2
        def eq(lam):return np.dot(rampint,self.u)+np.sum(zwt*fs*density(lam,rs,fs,chi))-target
        lo,hi=-1.,1.
        while eq(lo)>0:lo*=2.
        while eq(hi)<0:hi*=2.
        self.lam=brentq(eq,lo,hi,xtol=2e-13) if g.phase else 0.
        dens=density(self.lam,rs,fs,chi);rr=D+np.r_[0.,np.cumsum(np.sum(zwt*dens,axis=1))];rr[-1]=self.S-D
        wnode=density(self.lam,nodes,core(nodes)[0][...,0]@self.u,cutoff(nodes))
        kcore=core(nodes)[1]/wnode
        nm=max(15,count//7);left=np.linspace(0.,D,nm+1);right=np.linspace(self.S-D,self.S,nm+1)
        def increments(x,func):
            dh=np.diff(x);xx=x[:-1,None]+dh[:,None]*(1+gq)/2
            return dh[:,None]*np.einsum('ijk,j->ik',func(xx),wt)/2
        inc=np.vstack((increments(left,wl),np.sum(zwt[...,None]*dens[...,None]*core(rs)[0][...,0],axis=1),increments(right,wr)))
        pos=np.vstack((np.zeros(3),np.cumsum(inc,axis=0)));pos+=self.wref-pos[-1]
        knots=np.r_[left[:-1],rr[:-1],right]
        frames=np.concatenate((self.align@sample(self.ml,left[:-1]),core(nodes[:-1])[0],sample(self.rr,right)))
        k=np.r_[self.kref(left[:-1]),kcore[:-1],self.kref(right)]
        tt,bb,nn=[frames[...,i] for i in range(3)];ee,ep,epp=self.eta(knots)
        ruler=bb+ee[:,None]*tt;self.gamma=BPoly.from_derivatives(knots,list(zip(pos,tt,k[:,None]*nn)))
        self.ruler=BPoly.from_derivatives(knots,list(zip(ruler,ep[:,None]*tt,epp[:,None]*tt+(ep*k)[:,None]*nn)))
        self.stats={'axis_bracket':self.bracket,'ruling_slope':self.h,'axis_residual':float(gap),'core_angle':self.angle,
            'density_multiplier':self.lam,'signed_turn_multiplier':self.mu,'original_inflection':self.ri,'new_directrix_inflection':self.new_inf,
            'both_central_zero_line_max_excess':self.new_inf+.241*abs(self.h)-self.ri,'angle_root_residual':float(angle_cost(self.mu)),'position_root_residual':float(eq(self.lam)),'center_plane_error':float(np.dot(self.u,pos[0])-np.dot(g.d,self.u)/2),
            'outer_frame_error':float(np.linalg.norm(frames[-1]-self.UR)),
            'min_regression_denominator_bound':1-.241*abs(self.h)*1.875/D,'minimum_density_node':float(np.min(wnode)),
            'max_native_abs_principal':float(np.max(abs(k)*(1+ee**2)/np.maximum(1-.241*abs(ep),1e-12)))}
    def eta(self,r):
        r=np.asarray(r);z=np.minimum(r,self.S-r);sg=np.where(r<=self.S/2,1.,-1.)
        e,d,dd=clock(z/D);return self.h*e,self.h*d*sg/D,self.h*dd/D**2
