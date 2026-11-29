#!/usr/bin/env python3
"""R815 actual closed central/cap boundary traces and two separately loaded physical shoulder stress spaces."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import native
from r810_preloaded_central_and_full_sewing import guide_at
import r813_signed_band_metric_and_material_frames as geo
from r813_global_stress_and_eight_shear_constraints import Band,derivatives,strain,Search
from r815_full_phase_finite_axis_and_density_center import clock
from r815_whole_width_rectifying_middle import Middle

class Boundary:
    def __init__(self,g,cells,pre,angle_hint=None):
        self.g=g;self.o=g.order;self.pre=pre;self.mid=Middle(g,cells,pre,angle_hint)
    def signed(self,s,w):
        s,w=np.broadcast_arrays(np.asarray(s,float),np.asarray(w,float));sh=s.shape;s=s.ravel();w=w.ravel()
        F=geo.full_jets(s,w,self.o,self.pre,self.g);central=abs(w)<=material.B
        if np.any(central):F[central]=self.mid.field(s[central],w[central])
        ix=np.flatnonzero((abs(w)>material.B)&(abs(w)<material.B+.045))
        if len(ix):
            s0=s[ix];a=w[ix];u=abs(a)-material.B;sg=np.sign(a)
            h,hp,hpp=clock(u/.045);hp=-hp*sg/.045;hpp=-hpp/.045**2;h=1-h
            d=self.mid.field(s0,a)-self.g.field('center',s0,a)
            out=d*h[:,None,None];out[:,2]+=hp[:,None]*d[:,0];out[:,4]+=hp[:,None]*d[:,1]
            out[:,5]+=2*hp[:,None]*d[:,2]+hpp[:,None]*d[:,0];F[ix]+=out
        return F.reshape(sh+(6,3))
    def field(self,ch,s,u):
        if ch=='center':return self.mid.field(s,u)
        if ch.startswith(('disk','normal')):return self.g.field(native(ch),s,u)
        sign=1 if ch.endswith('+') else -1
        return self.signed(s,sign*(material.B+u))*np.array([1,1,sign,1,sign,1])[None,:,None]

def shear(F):
    l,m,n=np.moveaxis(geo.second(F),-1,0);a,b,c,U=geo.frame(F)
    return (b*c*(l-n)+(c*c-b*b)*m)/np.hypot(b,c)

def center_moments(boundary,edges,o):
    x,w=material.rule(o);r=material.B*x;out=[]
    for lo,hi in edges:
        values=[]
        for s in (lo,hi):values.append(shear(boundary.mid.field(s+np.zeros_like(r),r)))
        out.append(material.B*np.sum(w*(values[1]-values[0])))
    return np.array(out)

def cap_H_lip(boundary,band):
    g=boundary.g;s=band.x;o=band.o;H=np.zeros(2);lip=np.zeros(2)
    for side in (-1,1):
        F=geo.full_jets(s,np.full_like(s,side*geo.W),o,band.pre,g);a=geo.frame(F)[0];l=geo.second(F)[...,0]
        for k,(lo,hi) in enumerate(band.edges):
            sel=(s>=lo)&(s<=hi);H[k]+=side*np.sum((band.sw*a*l)[sel])
    for k,(lo,hi) in enumerate(band.edges):lip[k]=geo.lip_flux(g,hi,o,band.pre)-geo.lip_flux(g,lo,o,band.pre)
    return H,lip

class Shoulder:
    project=Band.project
    project_all=Band.project_all
    spatial_stress=Band.spatial_stress
    def __init__(self,o,ns,nw,pre,sign):
        self.o=o;self.pre=pre;self.sign=sign
        sn,wn,self.edges=geo.axes(o,ns,nw);self.sn=sn;self.wn=wn=wn[sign*wn>=material.B-2e-13]
        xs,sw,si,st,sh=geo.quad_axis(sn,geo.cap_clock_rays(o,pre))
        breaks=geo.radial_breaks();yw,ww,wi,wt,wh=geo.quad_axis(wn,breaks[(breaks>=wn[0])&(breaks<=wn[-1])])
        self.x,self.y=xs,yw;self.sw=sw;self.si=si;self.st=st
        S,W=np.meshgrid(xs,yw,indexing='ij');self.S=S;self.W=W
        F=geo.full_jets(S,W,o,pre);a,b,c,U=geo.frame(F);g,dg=derivatives(F);self.I0=geo.second(F)
        self.sd=np.sqrt(sw[:,None]*ww[None,:]*a*c);self.sig0=geo.stress(self.I0);self.K=self.I0[...,0]*self.I0[...,2]-self.I0[...,1]**2
        nsv,nwv=len(sn)-1,len(wn);self.nv=nsv*nwv;cols=np.arange(3*S.size).reshape(S.shape+(3,));rr=[];cc=[];val=[]
        for i in (0,1):
            for j in (0,1):
                p=st if i else 1-st;q=wt if j else 1-wt
                N=p[:,None]*q;Ns=((2*i-1)/sh)[:,None]*q;Nw=p[:,None]*((2*j-1)/wh)
                addr=((si[:,None]+i)%nsv)*nwv+wi[None,:]+j
                for k in (0,1):
                    E=strain(k,N,Ns,Nw,g,dg,a,b,c)*self.sd[...,None]
                    rr.append(np.broadcast_to((2*addr+k)[...,None],E.shape).ravel());cc.append(cols.ravel());val.append(E.ravel())
        B=coo_matrix((np.concatenate(val),(np.concatenate(rr),np.concatenate(cc))),shape=(2*self.nv,cols.size)).tocsr()
        self.B=B;self.solve=splu((B@B.T).tocsc());D=[]
        for lo,hi in self.edges:
            inside=(S>=lo)&(S<=hi);regional=geo.weights(W)[1 if sign<0 else 3]
            for weight,wp in ((np.ones_like(W),np.zeros_like(W)),regional):
                G=g[...,2];N=-weight/np.sqrt(G);Ns=.5*weight*dg[0][...,2]/G**1.5
                Nw=-wp/np.sqrt(G)+.5*weight*dg[1][...,2]/G**1.5
                D.append((inside[...,None]*self.sd[...,None]*strain(1,N,Ns,Nw,g,dg,a,b,c)).ravel())
        self.D=np.stack(D);self.DP=self.project(self.D.T);H=self.D@self.DP
        self.singular=np.linalg.svd(H,compute_uv=False);self.M=self.DP@np.linalg.inv(H)
    def loads(self,ob):
        rhs=np.zeros((self.nv,2));caps=np.zeros(4)
        for k,w0 in enumerate((self.wn[0],self.wn[-1])):
            w=np.full_like(self.x,w0);z=ob.signed(self.x,w);ref=geo.full_jets(self.x,w,self.o,self.pre)
            a,b,c,U=geo.frame(ref);l,m,_=np.moveaxis(geo.second(z),-1,0);sg=(-1,1)[k]
            ts=-sg*m*a;tw=sg*(l*c-m*b);density=self.sw*a;jend=(0,len(self.wn)-1)[k]
            for j in (0,1):
                idx=((self.si+j)%(len(self.sn)-1))*len(self.wn)+jend;q=(self.st if j else 1-self.st)*density
                np.add.at(rhs[:,0],idx,q*ts);np.add.at(rhs[:,1],idx,q*tw)
            for h,(lo,hi) in enumerate(self.edges):
                use=(self.x>=lo)&(self.x<=hi);caps[2*h]+=np.sum((-tw*density/np.hypot(b,c))[use])
        return rhs.ravel(),caps
    def seed(self,ob,old,increment):
        b,c=self.loads(ob);b0,c0=old;rhs=b-b0;moment=increment+c-c0
        a=self.B.T@self.solve.solve(rhs);y=a+self.M@(moment-self.D@a)
        return y,(rhs,moment,c-c0,increment)
    def report(self,y,info,old):
        return {'weak_increment_error':float(np.max(abs(self.B@y-info[0]))),'four_seed_increments':info[3],
            'four_weak_increments':self.D@y-info[2],'moment_gram_singular_values':self.singular,
            'base_quadrature_weak_error':float(np.max(abs(self.B@(self.sig0*self.sd[...,None]).ravel()-old[0])))}

class SideSearch(Search):
    def __init__(self,b,f,nr):
        self.band=b;self.f=f;self.nr=nr;t=b.x*(2*np.pi/b.sn[-1]);x=np.outer(t,np.arange(1,f+1))
        self.A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x)];self.C=np.polynomial.chebyshev.chebvander(2*(b.y-b.wn[0])/(b.wn[-1]-b.wn[0])-1,nr-1)
        self.nmode=(2*f+1)*nr*3;self.size=self.nmode+4
    def prolong(self,x,old):
        u=np.zeros(self.size)
        if x is None:return u
        src=x[:old.nmode].reshape(2*old.f+1,old.nr,3);dst=u[:self.nmode].reshape(2*self.f+1,self.nr,3)
        ix=np.r_[0:old.f+1,self.f+1:self.f+1+old.f];dst[ix,:old.nr]=src;u[-4:]=x[-4:]
        return u
