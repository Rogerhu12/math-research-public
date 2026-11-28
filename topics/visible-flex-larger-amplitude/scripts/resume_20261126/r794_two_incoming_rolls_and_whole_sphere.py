#!/usr/bin/env python3
"""One C2 periodic physical field on all genuine R787 charts, including both complete R794 incoming rolls."""
import numpy as np
from scipy.interpolate import CubicSpline
import r792_rectifying_central_cylinder_and_complete_closed_shoulders as base
import r794_negative_cells_and_full_central_shooting as neg
import r794_degenerate_gauss_codazzi_and_spatial_march as pde
import r794_two_clock_restoration_and_four_complete_panels as clocks
from r742_tilted_disk_two_jets import J,cap_s7,unary,gather
g=neg.g
COUNT=((144,21,24),(256,33,40),(448,49,64))

def window(j,a,b,width):
    return cap_s7((j-a+width)/width)*cap_s7((b+width-j)/width)

def plates(s,o):
    P=neg.rib.domain(o)[0];v=np.mod(s.v,P);j=unary(s,v,1.,0.)
    x=g.m.flat_material_s(np.array([-1.,.30]),order=o)
    return window(j,x[0],x[1],.032),window(j,P-x[1],P-x[0],.032)

def first_two(poly,z):
    x=np.polynomial.polynomial.polyval(z.v,poly)
    p=np.polynomial.polynomial.polyder(poly);q=np.polynomial.polynomial.polyder(p)
    return unary(z,x,np.polynomial.polynomial.polyval(z.v,p),np.polynomial.polynomial.polyval(z.v,q))

class Tensor:
    def __init__(self,s,u,val):
        self.s=s;self.u=u;val[-1]=val[0]
        vs=CubicSpline(s,val,axis=0,bc_type="periodic")(s,1)
        vu=CubicSpline(u,val,axis=1)(u,1)
        vsu=CubicSpline(u,vs,axis=1)(u,1)
        self.terms=((val,vu),(vs,vsu))
    def eval(self,s,u):
        S=unary(s,np.mod(s.v,self.s[-1]),1.,0.);U=unary(u,np.clip(u.v,0.,self.u[-1]),1.,0.)
        i=np.clip(np.searchsorted(self.s,S.v,side="right")-1,0,len(self.s)-2)
        j=np.clip(np.searchsorted(self.u,U.v,side="right")-1,0,len(self.u)-2)
        ds=self.s[i+1]-self.s[i];du=self.u[j+1]-self.u[j]
        x=(S-self.s[i])/ds;y=(U-self.u[j])/du
        def weights(t,delta):
            v=first_two([1.,0.,-3.,2.],t)
            return ((v,1-v),(delta*first_two([0.,1.,-2.,1.],t),delta*first_two([0.,0.,-1.,1.],t)))
        h,k=weights(x,ds),weights(y,du);ans=[J(np.zeros_like(x.v)) for _ in range(3)]
        for a in range(2):
            for b in range(2):
                mat=self.terms[a][b]
                for di in range(2):
                    for dj in range(2):
                        w=h[a][di]*k[b][dj];row=mat[i+di,j+dj]
                        for c in range(3):ans[c]=ans[c]+row[:,c]*w
        return ans

class Sphere(base.Sphere):
    def __init__(self,arcs,word,ph,order,idx,refined):
        super().__init__(arcs,word,ph,order);self.collar={};self.rows=[]
        n,k,nu=COUNT[idx];extra=1 if not refined else 2;P=neg.rib.domain(order)[0]
        cells=[(a.side,c) for a in arcs for c in a.regions]
        rings=np.arange(n*extra)*P/(n*extra)
        local=[np.linspace(c[1],c[2],(k-1)*extra+1) for _,c in cells]
        sx=g.m.flat_material_s(np.array([-1.04,-1.032,-1.,.30,.332,.34]),order=order)
        sc=np.unique(np.r_[0.,np.mod(np.r_[rings,sx,P-sx,*local],P),P])
        sc=np.r_[sc[:-1][np.diff(sc)>1.e-12],P]
        u=np.unique(np.r_[np.linspace(0,pde.WIDTH,nu*extra+1),.012,.024,.048,.096,pde.WIDTH]);u=np.r_[u[:-1][np.diff(u)>2e-13],u[-1]];self.us=u
        for sign in (1,-1):
            j,c,R,raw=pde.rigid(sc,u,sign,self)
            for (side,cell),s0 in zip(cells,local):
                name,a,b,lo,hi=cell;st=np.mod(s0,P)
                pos=np.array([np.argmin(abs(sc-v)) for v in st])
                v,rec=pde.march(name,s0,u,sign,self)
                # The exact argument has open stationary margins; finite reflected/transported
                # perturbations here are kept in the margins and their observed edge price is reported.
                w=cap_s7(J((s0-a)/(lo-a)))*cap_s7(J((b-s0)/(b-hi)))
                raw[:,pos]+=w.v[None,:,None]*(v-raw[:,pos])
                self.rows.append(rec)
            aa,bb=np.meshgrid(sc,u)
            old=self.panels("preband"+("+" if sign==1 else "-"),aa,bb)[...,0,:]
            diff=raw-old
            # A C2 entrance correction, regardless of discrete end-shooting or PDE error.
            # On the true four plates the field below retains their exact repaired scalar clocks.
            # Set normalized entrance values by a one-sided continuation of the first nonzero sample.
            data=np.zeros_like(diff);data[1:]=diff[1:]/u[1:,None,None]**3;data[0]=data[1]
            self.collar[sign]=Tensor(sc,u,np.transpose(data,(1,0,2)))
    def panels(self,chart,a,b):
        f=super().evaluate(chart,a,b)
        if not self.ph or chart=="cylinder" or chart.startswith("cap"):return f
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float));shape=a.shape;s=J(a.ravel(),s=1.);v=J(b.ravel(),a=1.)
        u=v+g.E if chart.startswith("round") else v
        sign=1 if chart.endswith("+") else -1;top,low=plates(s,self.o)
        old=g.meridians(u,self.ph,self.o);new=clocks.normalized_meridians(u,self.ph,self.o)
        # On the terminal collar a nonzero clock solve residual must not break the true shared cap rim.
        # The native uncorrected end and derivative residuals remain in the clock report.
        fade=1-cap_s7((u-(g.E+.86*g.OLD_L))/(.12*g.OLD_L))
        vals=[y-x for x,y in zip(old,new)];pg,dg,pb,db=vals
        dy=sign*(top*(pg if sign==1 else pb)+low*(pb if sign==1 else pg))
        dz=-top*(dg if sign==1 else db)+low*(db if sign==1 else dg)
        return f+gather((J(np.zeros_like(u.v)),fade*dy,fade*dz),len(u.v)).reshape(shape+(6,3))
    def evaluate(self,chart,a,b):
        # During construction the incident cylinder depends only on the central rectifying model.
        f=self.panels(chart,a,b)
        if not self.ph or not chart.startswith("preband") or not self.collar:return f
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float));shape=a.shape;af,bf=a.ravel(),b.ravel()
        sign=1 if chart.endswith("+") else -1
        sel=np.flatnonzero((bf>=0)&(bf<pde.WIDTH))
        if not len(sel) or sign not in self.collar:return f
        sj=J(af[sel],s=1.);vj=J(bf[sel],a=1.);top,low=plates(sj,self.o)
        gate=(1-top-low)*(vj*vj*vj)*(1-cap_s7((vj-.096)/(pde.WIDTH-.096)))
        xyz=self.collar[sign].eval(sj,vj);a0=f.reshape(-1,6,3).copy()
        a0[sel]+=gather(tuple(gate*h for h in xyz),len(sel));return a0.reshape(shape+(6,3))
