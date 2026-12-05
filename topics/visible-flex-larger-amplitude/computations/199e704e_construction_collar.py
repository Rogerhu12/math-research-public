"""A fixed new polar collar for the 0280 sphere. Six Cartesian jets on the native grid."""
import argparse
import hashlib
import json
from math import comb, factorial
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from bbc97128_weak_cylindrical import Cap
from c9e73f4a_shape_integrals import radial
from c9e73f4a_postcompose import (AXES, CAP, MAP, PHYSICAL, SHOULDER, XYZ, BANDS_ALL, M,
    JointFixed, StreamFrame, frames, key, profiles, restored)
from c9e73f4a_native_cartesian import ORDER
from c9e73f4a_first_gram import cut

PARAMS = dict(old_reference=SHOULDER, bare_material_map=MAP, world=XYZ,
              original_world=PHYSICAL, marked_disk=CAP, collar_edge="499/500",
              transition_start="1993/2000", blend="Beta(5,5) CDF",
              transverse_curvature="1/8", transverse_ramp="half outer crescent width",
              meridian="unchanged", waist_phase="unchanged",
              transverse_threshold="sqrt((rho+integral_edge_to_1 A)^2-primary_eta^2)")
START, EDGE = 1993/2000, 499/500
FILES = dict(source='step3.json', warm='shape4.json', collar='collar.json',
             state='wide-final.json', anchor='refined-final.json', frozen='frozen-reference.json',
             guide='mixed-guide.json', harmonic='guide.json', carrier='material-transport.json',
             metadata='state-model.json')

def multiply(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
         a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
         a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))

def compose(x,y,dy,d2y):
    return np.stack((y,dy*x[1],dy*x[2],dy*x[3]+d2y*x[1]**2,
                     dy*x[4]+d2y*x[1]*x[2],dy*x[5]+d2y*x[2]**2))

def gate(v):
    t=np.clip((v-START)/(EDGE-START),0.,1.)
    # Symmetric evaluation retains order-five contact at both boundaries.
    x=np.minimum(t,1-t)
    s=x**5*(126+x*(-420+x*(540+x*(-315+70*x))))
    s=np.where(t>.5,1-s,s)
    return (s,630*t**4*(1-t)**4/(EDGE-START),
            2520*t**3*(1-t)**3*(1-2*t)/(EDGE-START)**2)

def trig(k,q,d,odd):
    phase=k[:,None]*q + np.pi*d/2
    return k[:,None]**d * (np.sin(phase) if odd else np.cos(phase))

class Collar:
    def __init__(self, folder):
        args=SimpleNamespace(**{k:folder/v for k,v in FILES.items()})
        for name,digest in [('axial-local.npz',MAP),('physics-2.npz',PHYSICAL),
                            ('state-2.npz',XYZ),('frozen-reference.json',SHOULDER),
                            ('cap-frozen.json',CAP)]:
            if key(folder/name)!=digest: raise ValueError('wrong fixed input '+name)
        self.g,self.ch,_=restored(args)
        with np.load(folder/'axial-local.npz',allow_pickle=False) as st:
            self.f=JointFixed(self.g,self.ch,st['coordinates'],st)
        with np.load(folder/'state-2.npz',allow_pickle=False) as st:self.z=st['coefficients'].copy()
        self.integral=self.f.ref.antiderivative()
        self.primary=self.g.endcap
        self.outer=float(self.radius(np.array([EDGE]))[0])
        self.transverse_eta=np.sqrt((self.outer-self.primary.eta)*(self.outer+self.primary.eta))
        self.second=Cap(self.outer,self.transverse_eta,
                        self.primary.eta**2/(2*(self.outer+self.transverse_eta)),1/8)
        guide=self.ch.guide
        while not hasattr(guide,'spline'):guide=guide.guide
        self.guide=guide

    def radius(self,v):
        return self.ch.rho+self.ch.L*(1-v)+self.integral(1.)[1]-self.integral(v)[...,1]

    def newprofiles(self,v):
        """A,R,Av,Rv in the fixed new metric; arbitrary shapes including scalar inputs."""
        v=np.asarray(v,dtype=float);shape=v.shape;flat=v.reshape(-1)
        A,R,Av,Rv=profiles(self.f,flat,True)
        sel=flat>START
        if np.any(sel):
            rad=self.radius(flat[sel]);h,hp,_=gate(flat[sel])
            Rv[sel]=Rv[sel]+hp*(rad-R[sel])+h*(-A[sel]-Rv[sel])
            R[sel]=R[sel]+h*(rad-R[sel])
        return tuple(x.reshape(shape) for x in (A,R,Av,Rv))

    def newphysical(self,t,u):
        """Return the native six world jets and inverse target-normalized material coframe."""
        _,X,_,W,_=self.evaluate(np.atleast_1d(t),np.atleast_1d(u))
        return X,W

    def endpoint_chart(self,t,q):
        # Near the cap all waist gates/axial columns vanish. Rebuild the true
        # spline/Fourier map including the actual material transport product.
        ch=self.ch; f=self.f; guide=self.guide
        if min(t)<.98:raise ValueError('polar chart only')
        spline=guide.spline
        delta=np.array([radial(self.g,t,q,i,j)-radial(ch.transport.anchor,t,q,i,j) for i,j in ORDER])
        states=[]
        for field,(basis,coeff,k) in enumerate([
                (ch.V,f.c[:ch.nv],ch.k),(ch.Q,f.c[ch.nv:ch.nv+ch.nq],ch.k[1:])]):
            correction=coeff.reshape(-1,len(k))
            vals=[]; carriers=[]
            for i,j in ORDER:
                a=spline(t,i)[:,field].copy()
                for o,width in enumerate((.18,.045,.0035)):
                    p=[(1-t)**0, t-1, (t-1)**2][o]
                    derivatives=[p]
                    for l in (1,2):
                        derivatives.append(factorial(o)/factorial(o-l)*(t-1)**(o-l) if l<=o else np.zeros_like(t))
                    ga=cut(1-t,0,width)
                    scalar=sum(comb(i,l)*(-1)**l*ga[l]*derivatives[i-l] for l in range(i+1))
                    a-=scalar[:,None]*guide.ends[1][o][field]/factorial(o)
                g=a@trig(guide.k,q,j,field)
                vals.append(g+(basis(t,i)@correction)@trig(k,q,j,field))
                carriers.append(ch.transport.sp(t,i)[:,field]@trig(ch.transport.k,q,j,field))
            w=np.array(vals)+multiply(np.array(carriers),delta)
            w[0]+=t[:,None] if field==0 else q
            w[1 if field==0 else 2]+=1.
            states.append(w)
        return states

    def developed(self,s,q):
        y=multiply(s,compose(q,-np.sin(q[0]),-np.cos(q[0]),np.sin(q[0])))
        z=multiply(s,compose(q,np.cos(q[0]),-np.sin(q[0]),-np.cos(q[0])))
        X=np.stack((np.zeros_like(y),y,z),axis=-1)
        X[0,...,0]=self.g.p
        for axis,coord,model in [(2,z,self.primary),(1,y,self.second)]:
            a,b,c,*_=model.values(coord[0])
            for component,slot in [(0,0),(axis,2)]:
                X[...,component]+=compose(coord,a[slot],b[slot],c[slot])
        return X

    def evaluate(self,t,u):
        X,W,P=frames(self.f,t,u)
        parent=StreamFrame(t,u,X,W,BANDS_ALL,M).full(self.z)
        new=parent.copy(); Wnew=W.copy()
        selected=P[...,0].max(axis=1)>START
        if not np.any(selected):return parent,new,W,Wnew,P
        v,q=self.endpoint_chart(t[selected],u)
        vo,qo,A,R=P[selected].transpose(2,0,1)
        if max(np.max(abs(v[0]-vo)),np.max(abs(q[0]-qo)))>2e-12:raise ValueError('material value mismatch')
        original=np.linalg.inv(W[selected])
        test=np.stack((v[1]*A,v[2]*A,q[1]*R,q[2]*R),axis=-1).reshape(original.shape)
        if np.max(abs(test-original))>5e-11:raise ValueError('material jet mismatch')
        dA=self.f.ref(v[0],1)[...,1]
        rad=self.radius(v[0]); s=compose(v,rad,-A,-dA)
        Y=self.developed(s,q); h=compose(v,*gate(v[0]))
        new[:,selected]=parent[:,selected]+multiply(h[...,None],Y-parent[:,selected])
        Rnew=R+h[0]*(rad-R)
        Wnew[selected,...,:,1]*=(R/Rnew)[...,None]
        return parent,new,W,Wnew,P

def audit(model, grids):
    records=[]
    for name,t,u in grids:
        rec=dict(grid=name,native_grid=[len(t),len(u)])
        for i in range(0,len(t),4):
            tt=t[i:i+4];old,new,W,Wn,P=model.evaluate(tt,u)
            eo,ko,_=StreamFrame.values(old,W);en,kn,rn=StreamFrame.values(new,Wn)
            for label,data in [('parent_gram',np.max(abs(eo),axis=0)),('new_gram',np.max(abs(en),axis=0)),
                    ('new_curvature',kn),('new_radius',rn),('new_curvature_on_modified',np.where(P[...,0]>START,kn,0)),
                    ('new_gram_on_transition',np.where((P[...,0]>START)&(P[...,0]<EDGE),np.max(abs(en),axis=0),0)),
                    ('new_gram_on_flat',np.where(P[...,0]>=EDGE,np.max(abs(en),axis=0),0))]:
                ind=np.unravel_index(np.argmax(data),data.shape)
                val=float(data[ind])
                if label not in rec or val>rec[label][0]:rec[label]=[val,float(tt[ind[0]]),float(u[ind[1]])]
        records.append(rec);print(json.dumps(rec),flush=True)
    return records

def main():
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('--whole',action='store_true')
    a=p.parse_args();m=Collar(a.folder)
    ident=hashlib.sha256(json.dumps(PARAMS,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    print(json.dumps(dict(fixed_design=PARAMS,parameter_sha256=ident,extended_radius=m.outer,
                          transverse_eta=m.transverse_eta)),flush=True)
    t=np.unique(np.r_[np.linspace(.9963,1.,43),.9991,EDGE,START])
    u=np.unique(np.r_[np.linspace(0,np.pi/2,97),163*np.pi/512])
    grids=[('edge-endpoints',t,u),('edge-offset',t[:-1]+.37*np.diff(t),u[:-1]+.43*np.diff(u))]
    if a.whole:
        from c9e73f4a_axial_cartesian import original_grid
        x,y=original_grid(m.g,m.ch);grids.append(('whole-shoulder',np.unique(np.r_[x,t]),np.unique(np.r_[y,u])))
    audit(m,grids)
if __name__=='__main__':main()
