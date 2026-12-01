"""One full closed shape with both exterior-saddle bending functions and joint curvature corrections."""
import numpy as np
from numpy.polynomial import polynomial as P
from r935_material_stadium_between_two_displaced_parallel_planar_ports import Jet,s5
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import vec_jets
from r935_global_saddle_face_spins_and_spatial_fields import World as Original, RADIUS
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import HEIGHT
from r935_two_saddle_integrals_and_full_spatial_polynomial_lifts import SCALE,acc,partial,free,polarized_metric,lift,observations


def smooth_value(t):
    z=max(0.,min(1.,t))
    return z**3*(10+z*(-15+6*z))


def knots(t,ts):
    if t<=ts[0]:return np.eye(len(ts))[0]*(t/ts[0])
    j=np.searchsorted(ts,t,side='right')-1;a=np.eye(len(ts))[min(j,len(ts)-1)]
    if j==len(ts)-1:return a
    s=smooth_value((t-ts[j])/(ts[j+1]-ts[j]))
    # Match zero first and second derivatives at every positive interior knot.
    return a*(1-s)+s*np.eye(len(ts))[j+1]


def merged_time(t,ts):
    # The first arc also ends flat at the first internal time.
    if t<=ts[0]:return np.eye(len(ts))[0]*smooth_value(t/ts[0])
    return knots(t,ts)


def pack(polys):
    shape=tuple(np.max([c.shape for p in polys for c in p],axis=0))
    co=np.zeros((*shape,3,len(polys)))
    for i,p in enumerate(polys):
        for k,c in enumerate(p):co[:c.shape[0],:c.shape[1],k,i]=c
    return co


def dmon(z,degree):
    zz=z[:,0]/SCALE
    val=P.polyvander(zz,degree);one=np.zeros_like(val);two=np.zeros_like(val)
    if degree:one[:,1:]=np.arange(1,degree+1)/SCALE*val[:,:-1]
    if degree>=2:two[:,2:]=np.arange(2,degree+1)*np.arange(1,degree)/SCALE**2*val[:,:-2]
    return np.stack((val,one*z[:,1,None],one*z[:,2,None],
                     one*z[:,3,None]+two*z[:,1,None]**2,one*z[:,4,None]+two*z[:,1,None]*z[:,2,None],
                     one*z[:,5,None]+two*z[:,2,None]**2),axis=1)


def mul(a,b):
    # Six raw material derivatives, scalar, vector or matrix-valued.
    return np.stack((a[:,0]*b[:,0],a[:,1]*b[:,0]+a[:,0]*b[:,1],a[:,2]*b[:,0]+a[:,0]*b[:,2],
                     a[:,3]*b[:,0]+2*a[:,1]*b[:,1]+a[:,0]*b[:,3],
                     a[:,4]*b[:,0]+a[:,1]*b[:,2]+a[:,2]*b[:,1]+a[:,0]*b[:,4],
                     a[:,5]*b[:,0]+2*a[:,2]*b[:,2]+a[:,0]*b[:,5]),axis=1)


def rotate(v,t,phase,side):
    angle=(1 if side==0 else -1)*t*np.pi*phase/2
    c,s=np.cos(angle),np.sin(angle)
    out=v.copy();out[:,:,0]=c*v[:,:,0]-s*v[:,:,1];out[:,:,1]=s*v[:,:,0]+c*v[:,:,1]
    return out


class Extended(Original):
    def __init__(self,cfg,parent,original_q,polys,centers):
        self.cfg={**cfg,'D_upper':cfg['certified_initial_diameter_upper']};self.parent=parent;self.oq=original_q.copy();self.Wlabels=parent.Wlabels
        self.polys=polys;self.coeff=[pack(p) for p in polys];self.centers=centers
        self.nt=len(cfg['direct_fit_times']);self.nv=2*len(cfg['null_degrees'])
        self.pairs=[(i,j) for i in range(self.nv) for j in range(i,self.nv)]
        self.np=self.nv+len(self.pairs)+self.nt;self.n_orig=parent.dim
        self.n_local=6*len(centers)
        self.dim=self.n_orig+2*self.np+self.n_local;self.leading=0
        sizes=[]
        for c in self.coeff:
            # L1 coefficients bound the magnitude over the whole normalized box.
            sizes.extend(cfg['poly_trust']/np.maximum(.3,np.sum(abs(c),axis=(0,1,2))))
        self.scales=np.r_[parent.scales,sizes,np.full(self.n_local,cfg['local_trust'])]
        self.phase=1 if parent.kind=='spin' else parent.par[3];self.mcache={}

    def time(self,t):
        return np.r_[np.full(self.nv,t),np.full(len(self.pairs),t*t),merged_time(t,self.cfg['direct_fit_times'])]

    def geo(self,u,p):
        key=u.tobytes(),p.tobytes()
        if key in self.mcache:return self.mcache[key]
        pre,X,_=self.parent.basis(u,p)
        x,y,z=vec_jets(pre)
        w=s5((HEIGHT-z)*(1/(2*HEIGHT)));w=np.stack(w.six(),axis=1)
        one=np.zeros_like(w);one[:,0]=1.
        xyz=pre.copy()
        for m,sign in ((u<=2.,1.),(u>=3.,-1.)):
            xyz[m,:,2]=0.;xyz[m,0,2]=sign*HEIGHT
        a,b,c=vec_jets(xyz);local=[]
        for pt,rad in self.centers:
            v=((a-pt[0])*(a-pt[0])+(b-pt[1])*(b-pt[1])+(c-pt[2])*(c-pt[2]))*(1/rad**2)
            z0=np.maximum(1-v.v,0.);h=v.chain(z0**4,-4*z0**3,12*z0**2)
            local.append(np.stack(h.six(),axis=1))
        co=self.coeff
        nx=max(c0.shape[0] for c0 in co);ny=max(c0.shape[1] for c0 in co)
        dx=dmon(pre[:,:,0],nx-1)[:,:,:,None];dy=dmon(pre[:,:,1],ny-1)[:,:,None,:]
        mon=mul(dx,dy)
        loc=np.stack(local,axis=2) if local else np.zeros((len(u),6,0))
        if len(self.mcache)>14:self.mcache.clear()
        self.mcache[key]=((one-w,w),mon,loc);return self.mcache[key]

    def six(self,u,p,t,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        oq=self.oq+q[:self.n_orig]
        if der:
            Y,d0=self.parent.six(u,p,t,oq,True)
            d=np.zeros((*Y.shape,self.dim));d[:,:,:,:self.n_orig]=d0
        else:Y=self.parent.six(u,p,t,oq)
        if t==0:return (Y,d) if der else Y
        W,mon,loc=self.geo(u,p);Y=Y.copy()
        rates=self.time(t)
        for i,co in enumerate(self.coeff):
            a=self.n_orig+i*self.np;b=a+self.np
            m=mon[:,:,:co.shape[0],:co.shape[1]].reshape(len(u)*6,-1);wh=W[i]
            if der:
                v=(m@co.reshape(m.shape[1],-1)).reshape(len(u),6,3,self.np)
                field=rotate(mul(wh[:,:,None,None],v),t,self.phase,i)*rates
                d[:,:,:,a:b]=field;Y+=field@q[a:b]
            else:
                c=(co@(rates*q[a:b])).reshape(m.shape[1],3)
                v=(m@c).reshape(len(u),6,3);Y+=rotate(mul(wh[:,:,None],v),t,self.phase,i)
        j=self.n_orig+2*self.np
        if self.n_local:
            local_q=q[j:].reshape(2,-1,3)
            Y+=loc@(t*local_q[0]+4*t*(1-t)*local_q[1])
            if der:
                for ix,rate in enumerate((t,4*t*(1-t))):
                    a=j+ix*3*len(self.centers)
                    for k in range(3):d[:,:,k,a+k:a+3*len(self.centers):3]=rate*loc
        return (Y,d) if der else Y

    def compensation(self,direction):
        # Exact t^2 coefficients of the quadratic right inverse for a simultaneous first bending.
        d=direction.copy()
        for i in range(2):
            a=self.n_orig+i*self.np
            z=d[a:a+self.nv]
            d[a+self.nv:a+self.nv+len(self.pairs)]=[(1 if k==l else 2)*z[k]*z[l] for k,l in self.pairs]
        return d


def prepare(cfg,parent,pq,grids,centers):
    """Fit arrays from actual paid tangent samples, then store all common global polynomial coefficients."""
    f=free(cfg['null_degrees']);pairs=[(i,j) for i in range(len(f)) for j in range(i,len(f))]
    zero=np.zeros((1,1));quadratic=[lift(*polarized_metric(f[i],f[j]),zero,zero) for i,j in pairs]
    pol=[list(f)+list(quadratic) for _ in range(2)];reports=[]
    for t in cfg['direct_fit_times']:
        pts=[[],[]];errors=[[],[]]
        for g in grids:
            q=g.interior
            y=parent.six(g.u[q],g.p[q],t,pq)[:,1:3];E=y@y.swapaxes(1,2)-g.target[q]
            J=g.X[q,1:3,:2]
            for side,mask in enumerate((g.u[q]<=2,g.u[q]>=3)):
                ok=mask&(abs(np.linalg.det(J))>cfg['chart_floor'])
                ids=np.flatnonzero(ok);ji=np.linalg.inv(J[ids])
                es=ji@E[ids]@ji.swapaxes(1,2)
                pts[side].append(g.X[q[ids],0,:2]);errors[side].append(es[:,[0,0,1],[0,1,1]])
        for side in range(2):
            src,r=observations(np.vstack(pts[side]),np.vstack(errors[side]),cfg['fit_degree'])
            pol[side].append(src);reports.append(dict(time=t,face=side,**r))
    return Extended(cfg,parent,pq,pol,centers),reports
