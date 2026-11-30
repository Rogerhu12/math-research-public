"""Moving-center tilted disks, with physical Cartesian jets and three-frame mesh replay."""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.special import comb


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


base=load('3f95_strong_tilted_circle_seed')
KEYS,L,END=base.KEYS,base.L,base.END
jets=base.jets


class Mark:
    def __init__(self,path):
        self.path=Path(path)
        self.sha=hashlib.sha256(self.path.read_bytes()).hexdigest()
        data=json.loads(self.path.read_text())
        self.B,self.A,self.f=[float(Fraction(data['physical'][k])) for k in ('beta','center','frequency')]
        self.target_B=float(Fraction(data['physical']['target']))
        self.n,self.m=data['n'],data['m']
        c=np.asarray(data['coefficients']).reshape(-1)
        split=(self.n+1)*(self.m+1)
        self.ca=c[:split].reshape(self.n+1,self.m+1)
        self.ch=c[split:].reshape(self.n+1,self.m)

    def coordinates(self,s,u,phase):
        x=np.minimum(s,1.)**2
        v=u-phase-np.pi/2
        m=self.m
        b=np.eye(self.n+1)
        ctrl=np.zeros((self.n+5,self.n+1))
        for j in range(self.n+1):
            ctrl[j+1]=b[j]*comb(self.n,j)/comb(self.n+4,j+1)
        rv=[]
        for derivative in range(3):
            deg=len(ctrl)-1
            bval=np.concatenate([comb(deg,i)*x**i*(1-x)**(deg-i) for i in range(len(ctrl))],axis=1)
            rv.append(bval@ctrl)
            ctrl=(len(ctrl)-1)*np.diff(ctrl,axis=0)
        def bundle(c,k,odd):
            cos,sin=np.cos(k[:,None]*v),np.sin(k[:,None]*v)
            tv=[sin,k[:,None]*cos,-k[:,None]**2*sin] if odd else [cos,-k[:,None]*sin,-k[:,None]**2*cos]
            terms=[rv[a]@c@tv[b] for a,b in KEYS]
            # Convert the x-derivatives into physical radial derivatives.
            p,px,pu,pxx,pxu,puu=terms
            return p,2*s*px,pu,2*px+4*x*pxx,2*s*pxu,puu
        a,ar,au,arr,aru,auu=bundle(self.ca,np.arange(m+1),False)
        h,hr,hu,hrr,hru,huu=bundle(self.ch,np.arange(1,m+1),True)
        return s*(1+a),u+h,(1+a+s*ar,hr,s*au,1+hu,2*ar+s*arr,au+s*aru,s*auu,hrr,hru,huu)

    def center_derivative(self,r):
        x=r*r
        beta,bp,_=base.profile(r,self.B)
        arg=2*np.pi*self.f*x
        w0=-3*x*(1-x)**2
        amp=self.A*w0*np.cos(arg)
        ap=self.A*(-6*r*(1-x)*(1-3*x)*np.cos(arg)-w0*4*np.pi*self.f*r*np.sin(arg))
        return (-amp*np.sin(beta),amp*np.cos(beta),
                -ap*np.sin(beta)-amp*bp*np.cos(beta),ap*np.cos(beta)-amp*bp*np.sin(beta))

    def evaluate(self,s,u,phase=0.,cartesian=False,keys=KEYS):
        s=np.atleast_1d(s)[:,None]
        u=np.atleast_1d(u)[None,:]
        rr,theta,J=self.coordinates(s,u,phase)
        P,V,W,A,B,D=base.paired(rr,theta,self.B,False,phase)
        r=np.minimum(rr,1.)
        x=r[...,None]+(1-r[...,None])*(base.ga+1)/2
        y,z,_,_=self.center_derivative(x)
        cy=-(1-r)/2*np.sum(base.gw*y,axis=-1)
        cz=-(1-r)/2*np.sum(base.gw*z,axis=-1)
        dy,dz,ddy,ddz=self.center_derivative(r)
        def rotate(y,z):
            return np.stack([-y*np.sin(phase),y*np.cos(phase),z],axis=-1)
        P=P+rotate(cy,cz)
        V=V+rotate(dy,dz)
        A=A+rotate(ddy,ddz)
        i,j,k,l,a,b,c,d,e,f=[val[...,None] for val in J]
        result={(0,0):P,(1,0):i*V+j*W,(0,1):k*V+l*W,
                (2,0):i*i*A+2*i*j*B+j*j*D+a*V+d*W,
                (1,1):i*k*A+(i*l+j*k)*B+j*l*D+b*V+e*W,
                (0,2):k*k*A+2*k*l*B+l*l*D+c*V+f*W}
        return [result[key] if cartesian else base.rotate(result[key],-u,'z') for key in keys]


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('field',type=Path)
    parser.add_argument('--mesh',type=Path)
    args=parser.parse_args()
    mark=Mark(args.field)
    def ev(s,u):return mark.evaluate(s,u,phase=.43,cartesian=True)
    u=np.linspace(.02,4.66,23)
    s=np.array([.015,.381,.899,1.1])
    step=1e-5
    P,V,W,A,B,D=ev(s,u)
    dr=[(a-b)/(2*step) for a,b in zip(ev(s+step,u),ev(s-step,u))]
    du=[(a-b)/(2*step) for a,b in zip(ev(s,u+step),ev(s,u-step))]
    err=max(float(np.max(abs(v-w))) for v,w in ((dr[0],V),(dr[1],A),(dr[2],B),(du[0],W),(du[1],B),(du[2],D)))
    assert err<1e-7
    report=dict(jet_difference=err,field=mark.sha,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if args.mesh:
        mesh=load('3f95_strong_tilted_circle_meshes')
        mesh.load=lambda name: __import__('sys').modules[__name__]
        report['meshes']=mesh.main(args.field,args.mesh)
    print(json.dumps(report,sort_keys=True))
