"""Evaluate broad Cartesian fields and the two retained peak repairs at the same physical point."""
from collections import OrderedDict
import numpy as np
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Space,ExactSpace,LEFT,RIGHT,SPAN
from r937_correct_the_two_certified_curvature_peaks_by_spatial_neighbor_averages import gallery_map
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense
from r937_polish_the_two_retained_neighbor_displacements_and_witness_the_actual_diameter import points


class SpatialDictionary:
    def __init__(self,bands,basis):
        self.bands=bands
        self.w=bands.w
        self.cap,self.original=bands.collapsed()
        self.cap.bank=bands.bank
        self.spline=Space(self.cap,basis)
        self.cache=OrderedDict()

    def band_basis(self,t,p):
        key=(t.shape,t.tobytes(),p.tobytes())
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        z=self.bands.basis(t,p)
        if len(t)<=256:
            self.cache[key]=z
            if len(self.cache)>72:self.cache.popitem(last=False)
        return z

    def columns(self,t,p,kind):
        return np.column_stack((self.band_basis(t,p)[:,kind],self.spline.columns(t,p,kind)))

    def all_columns(self,t,p):
        return np.concatenate((self.band_basis(t,p),np.stack([self.spline.columns(t,p,i) for i in range(6)],axis=1)),axis=2)


class Coupled:
    def __init__(self,dictionary,q):
        self.dictionary=dictionary
        self.cap=dictionary.cap
        self.w=dictionary.w
        self.b=dictionary.spline.b
        self.q=np.asarray(q,float).reshape(6+self.b.size,3)
        if not np.isfinite(self.q).all():raise ArithmeticError('nonfinite spatial control')

    def with_q(self,q):return Coupled(self.dictionary,q)

    def columns(self,t,p,i):return self.dictionary.columns(t,p,i)

    def basis(self,t,p):return self.dictionary.all_columns(t,p)

    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        dims=t.shape;t=t.ravel();p=p.ravel()
        result=[]
        for lo in range(0,len(t),192):
            a=t[lo:lo+192];b=p[lo:lo+192]
            result.append(self.cap.field(a,b)+self.basis(a,b)@self.q)
        return np.concatenate(result).reshape(*dims,6,3)

    def collapsed(self):
        physical,exact=self.dictionary.bands.with_q(self.q[:6]).collapsed()
        physical.bank=self.dictionary.bands.bank
        S=Space(physical,self.b,self.q[6:])
        return S,ExactSpace(exact,S)


class PhysicalSurvey:
    def __init__(self,S,labels):
        self.labels=labels;self.t,self.p=points(labels)
        self.base=[];self.columns=[]
        for lo in range(0,len(labels),128):
            a=self.t[lo:lo+128];b=self.p[lo:lo+128]
            self.base.append(S.cap.field(a,b))
            self.columns.append(S.basis(a,b))
        self.base=np.concatenate(self.base);self.columns=np.concatenate(self.columns)
        self.mapping=gallery_map(self.t)

    def dense(self,S,r):
        return Dense((self.t,self.p),self.base+self.columns@S.q,self.mapping,r)


class Registered:
    """The same closed spatial image at the actual inverse material labels."""
    def __init__(self,field,chart):
        self.field_source=field;self.chart=chart
        self.w=field.w;self.cap=field.cap

    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        shape=t.shape;t=t.ravel();p=p.ravel();out=[]
        for start in range(0,len(t),192):
            a=t[start:start+192];b=p[start:start+192]
            u=a.copy();v=b.copy()
            active=(a>LEFT)&(a<RIGHT)
            if np.any(active):u[active],v[active]=self.chart.inverse(a[active],b[active])
            Y=np.asarray(self.field_source.field(u,v)).copy()
            if np.any(active):
                xx,pp=u[active],v[active];B=self.chart.b
                xy,J=self.chart.field(xx,pp)
                if max(np.max(abs(xy[:,0]-a[active])),np.max(abs(xy[:,1]-b[active])))>1e-9:
                    raise ArithmeticError('closed replay missed a registered label')
                y=(xx-LEFT)/SPAN;qa,qb=self.chart.q
                U=lambda i,j:B.columns(y,pp,i,j)@qa
                z=y+U(0,0);zt=(1+U(1,0))/SPAN;zp=U(0,1)
                ztt=U(2,0)/SPAN**2;ztp=U(1,1)/SPAN;zpp=U(0,2)
                V=lambda i,j:B.columns(z,pp,i,j)@qb
                vz=V(1,0);vzz=V(2,0);vzp=V(1,1)
                h0=np.stack((ztt,ztp,ztp,zpp),axis=1).reshape(-1,2,2)*SPAN
                tt=vzz*zt**2+vz*ztt;tp=vzz*zt*zp+vzp*zt+vz*ztp
                aa=vzz*zp**2+2*vzp*zp+V(0,2)+vz*zpp
                h1=np.stack((tt,tp,tp,aa),axis=1).reshape(-1,2,2);H=np.stack((h0,h1),axis=1)
                D=np.linalg.inv(J)
                T=np.einsum('nki,nkc->nic',D,Y[active,1:3],optimize=True)
                X=Y[active][:,[3,4,4,5]].reshape(-1,2,2,3)
                K=X-np.einsum('nakl,nac->nklc',H,T,optimize=True)
                second=np.einsum('nki,nlj,nklc->nijc',D,D,K,optimize=True)
                Y[active,1]=T[:,0];Y[active,2]=T[:,1];Y[active,3]=second[:,0,0]
                Y[active,4]=second[:,0,1];Y[active,5]=second[:,1,1]
            out.append(Y)
        return np.concatenate(out).reshape(*shape,6,3)


def verify_registered_second(field,chart):
    reader=Registered(field,chart)
    t=LEFT+SPAN*np.array([.11987,.26931,.37813,.51971,.64621,.76379,.89377])
    p=2*np.pi*np.array([.271,.356,.884,.177,.759,.633,.412])
    center=reader.field(t,p);result=[]
    for seed in (93751,93779):
        v=np.random.default_rng(seed).normal(size=(len(t),2))
        v/=np.linalg.norm(v,axis=1)[:,None]
        v[:,0]*=SPAN
        aux=np.stack((v[:,0,None]*center[:,3]+v[:,1,None]*center[:,4],
                      v[:,0,None]*center[:,4]+v[:,1,None]*center[:,5]),axis=1)
        errors=[]
        for h in (2.e-6,5.e-7,1.25e-7):
            plus=reader.field(t+h*v[:,0],p+h*v[:,1])[:,1:3]
            minus=reader.field(t-h*v[:,0],p-h*v[:,1])[:,1:3]
            errors.append(float(np.linalg.norm((plus-minus)/(2*h)-aux)/max(1.,np.linalg.norm(aux))))
        result.append(dict(seed=seed,step_sizes=[2e-6,5e-7,1.25e-7],errors=errors,
                           passed=np.isfinite(errors).all() and min(errors)<4.e-4))
    return result
