"""Return a compact squared transverse displacement to zero; transfer value and slope only on the broad physical scale."""
import numpy as np
import r938_join_the_two_wide_rims_over_true_spatial_transverse_distance_and_two_integrated_curvature_moments as F

def normal_jet(rim,q):
    N=rim.frame(q)[3];v=np.zeros_like(N[0])
    return np.stack((N[0],v,N[1],v,v,N[2]))

def scalar_height_difference(rim,y,q):
    f=rim.charts(y,q,True)-rim.charts(y,q,False)
    n=normal_jet(rim,q);dot=F.dot
    return np.stack((dot(f[0],n[0]),dot(f[1],n[0]),dot(f[2],n[0])+dot(f[0],n[2]),
        dot(f[3],n[0]),dot(f[4],n[0])+dot(f[1],n[2]),dot(f[5],n[0])+2*dot(f[2],n[2])+dot(f[0],n[5])))

def linear(y,a,b):
    zero=np.zeros_like(y)
    return np.stack((a[0]+y*b[0],b[0],a[1]+y*b[1],zero,b[1],a[2]+y*b[2]))

class MomentReturn(F.CollarGraph):
    def __init__(self,rim,core,extent):
        super().__init__(rim,core,extent);self.values={}
    def slope_and_height(self,q):
        missing=np.array(sorted(set(float(v) for v in q)-self.values.keys()))
        if len(missing):
            t=self.rim.sign*max(.12*self.core,4e-7)
            f=scalar_height_difference(self.rim,np.zeros_like(missing),missing)[[0,2,5]]
            g=scalar_height_difference(self.rim,np.full_like(missing,t),missing)[[0,2,5]]
            for key,v,w in zip(missing,f.T,((g-f)/t).T):self.values[float(key)]=(v,w)
        return np.stack([self.values[float(k)] for k in q],axis=2)
    def profile(self,d):
        short=d<=self.core
        t,dt,ddt=super().profile(d)
        if np.any(~short):
            j=np.flatnonzero(~short);extent=self.extent-self.core;x=(d[j]-self.core)/extent
            # J=t^2/2 and J' at the end of the initial acceleration.
            radius,slope,_=super().profile(np.array([self.core]))
            a=float(radius[0]**2/2);b=float(radius[0]*slope[0])*extent
            v0=a;v1=6*a+b;v2=21*a+6*b
            value=v0+v1*x+v2*x*x;root=np.sqrt(2*value)
            ds=(v1+2*v2*x)/root;dds=2*v2/root-ds**2/root
            y=1-x
            t[j]=y**3*root
            dt[j]=(-3*y*y*root+y**3*ds)/extent
            ddt[j]=(6*y*root-6*y*y*ds+y**3*dds)/extent**2
        return t,dt,ddt
    def graph(self,y,q):
        r=self.rim;sg=r.sign;d=sg*y
        if min(d)<-5e-9:raise ValueError('Transverse-distance reversal at the hard mouth')
        near=d<=self.core/4;far=d>=self.extent;mid=~(near|far);out=np.empty((6,len(y),3))
        if near.any():out[:,near]=r.charts(y[near],q[near],True)
        if far.any():out[:,far]=r.charts(y[far],q[far],False)
        if mid.any():
            z=y[mid];u=q[mid];p=d[mid];t,dt,ddt=self.profile(p);a=sg*t
            value,slope=self.slope_and_height(u)
            diff=scalar_height_difference(r,a,u)-linear(a,value,slope)
            ff=diff.copy();ff[1]=diff[1]*dt;ff[3]=diff[3]*dt*dt+diff[1]*sg*ddt;ff[4]=diff[4]*dt
            # Transfer the two low-order discrepancies on the broad return; no division by core^2.
            w,dw,ddw=F.smooth((p/self.extent-.2)/.8);zero=np.zeros_like(w)
            cut=np.stack((1-w,-dw*sg/(.8*self.extent),zero,-ddw/(.8*self.extent)**2,zero,zero))
            ff+=F.product(cut,linear(z,value,slope)[:,:,None])[:,:,0]
            out[:,mid]=r.charts(z,u,False)+F.product(ff,normal_jet(r,u))
        g,e,E,N=r.frame(q);den=F.dot(e[0],g[1])-F.dot(e[1],out[0]-g[0]);direct=F.dot(np.cross(out[2],out[1]),N[0])
        r.report['minimum_signed_world_projection']=min(r.report['minimum_signed_world_projection'],float(min(direct)))
        r.report['maximum_projection_identity_error']=max(r.report.get('maximum_projection_identity_error',0.),float(max(abs(den-direct))))
        r.report['maximum_distance_from_centerline']=max(r.report.get('maximum_distance_from_centerline',0.),float(max(np.linalg.norm(out[0]-g[0],axis=1))))
        return out
