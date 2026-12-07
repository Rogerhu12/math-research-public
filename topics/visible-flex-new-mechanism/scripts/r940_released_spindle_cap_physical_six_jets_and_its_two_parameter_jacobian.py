"""Exact shared-metric spindle and rigid-height columns on the original 1.38 cutoff.

Station order is the complete upper/lower native world row flattening followed
by bottom and top pole. All values are displacements from the registered .51
reference. The height parameter is an increment from the registered cap height.
"""
import os
import numpy as np
from numpy.polynomial.legendre import leggauss


def _product(a,b):
    a,b=np.broadcast_arrays(a,b)
    y=a*b[...,0,None]+b*a[...,0,None]
    y[...,0]=a[...,0]*b[...,0]
    y[...,3]+=2*a[...,1]*b[...,1]
    y[...,4]+=a[...,1]*b[...,2]+a[...,2]*b[...,1]
    y[...,5]+=2*a[...,2]*b[...,2]
    return y


def _unary(a,value,first,second):
    y=a*first[...,None];y[...,0]=value
    y[...,3]+=second*a[...,1]**2
    y[...,4]+=second*a[...,1]*a[...,2]
    y[...,5]+=second*a[...,2]**2
    return y


class ReleasedSpindleCaps:
    def __init__(self, cache):
        src=np.load(cache) if isinstance(cache,(str,bytes,os.PathLike)) else cache
        self.stations=int(src["all_station_count"])
        self.active=np.asarray(src["spindle_station_ids"],dtype=np.int64)
        self.lookup=np.full(self.stations,-1,dtype=np.int64)
        self.lookup[self.active]=np.arange(len(self.active))
        self.latitude=np.asarray(src["material_latitude_six"],dtype=float)
        self.longitude=np.asarray(src["material_longitude_six"],dtype=float)
        self.cutoff=np.asarray(src["true_rho_cutoff_six"],dtype=float)
        self.sign=np.asarray(src["physical_y_reflection_sign"],dtype=float)
        self.R=float(src["spindle_R"]);self.h0=float(src["reference_aspect"])
        self.reference_height=float(src["reference_height_shift"])
        self.qa,self.qw=leggauss(24)
        if len(self.active)!=len(np.unique(self.active)):raise ValueError("duplicate material cap stations")
        self.maximum_regular_aspect=1/np.max(np.abs(np.sin(self.latitude[:,0])))
        self.reference,_=self._field(self.h0,np.arange(len(self.active)))

    def _field(self,h,i):
        if not (0<h<self.maximum_regular_aspect):raise ValueError("aspect is outside the regular positive spindle branch")
        la=self.latitude[i];th=self.longitude[i];R=self.R
        a=la[:,0];cb=np.cos(a);sb=np.sin(a);q=np.sqrt(1-(h*sb)**2)
        ca=_unary(la,cb,-sb,-cb)
        b=th/h;u=b[:,0];si=np.sin(u);co=np.cos(u)
        sinb=_unary(b,si,co,-si);cosb=_unary(b,co,-si,-co)
        phase=_product(ca,cosb);phase[:,0]-=1.
        X=h*R*_product(ca,sinb);Y=h*R*phase
        vv=a[:,None]*(1+self.qa)/2;sv=np.sin(vv);rr=np.sqrt(1-(h*sv)**2)
        zvalue=R*a/2*(rr@self.qw)
        Z=_unary(la,zvalue,R*q,-R*h*h*sb*cb/q)
        # Derivatives at fixed material latitude and longitude. They carry two
        # native spatial derivatives, including both regular Cartesian poles.
        dX=R*_product(ca,sinb-_product(b,cosb))
        dY=R*(phase+_product(ca,_product(b,sinb)))
        dz=-R*h*a/2*((sv*sv/rr)@self.qw)
        dZ=_unary(la,dz,-R*h*sb*sb/q,-R*h*(2*sb*cb/q+h*h*sb**3*cb/q**3))
        out=np.stack([X,Y,Z],axis=-1);dh=np.stack([dX,dY,dZ],axis=-1)
        out[:,:,1]*=self.sign[i,None];dh[:,:,1]*=self.sign[i,None]
        return out,dh

    def evaluate(self,aspect,height_delta=0.,stations=None):
        idx=np.arange(self.stations) if stations is None else np.asarray(stations,dtype=np.int64).reshape(-1)
        if idx.size and (idx.min()<0 or idx.max()>=self.stations):raise IndexError("invalid whole-sphere station")
        flat=self.lookup[idx];valid=flat>=0;i=flat[valid]
        result=np.zeros((len(idx),6,3));aspect_column=np.zeros_like(result);height_column=np.zeros_like(result)
        if not len(i):return result,aspect_column,height_column
        value,dvalue=self._field(float(aspect),i);w=self.cutoff[i]
        actual=value-self.reference[i]
        ht=np.zeros_like(actual);ht[:,:,1]=w*self.sign[i,None]
        for k in range(3):
            result[valid,:,k]=_product(w,actual[:,:,k])
            aspect_column[valid,:,k]=_product(w,dvalue[:,:,k])
        height_column[valid]=ht
        result+=float(height_delta)*height_column
        return result,aspect_column,height_column

    def jvp(self,aspect,height_delta,d_aspect,d_height,stations=None):
        _,a,b=self.evaluate(aspect,height_delta,stations)
        return float(d_aspect)*a+float(d_height)*b
