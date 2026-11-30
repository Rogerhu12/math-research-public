"""Add genuine sixfold transverse shape modes while preserving the target length of every parallel."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np


def module(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(obj)
    return obj


R=module("3f95_short_waist_parallel_metric_refinement")
M=R.M
MODES=np.array([3.,6.])
T=2*np.pi/3


class Outer(R.Outer):
    def __init__(self,n,c,order=24):
        super().__init__(n,c)
        x,w=np.polynomial.legendre.leggauss(order)
        self.nodes,self.weights=(x+1)/2,w/2
        self.offsets=np.zeros((3,5))

    def radial_tables(self,j,t):
        # The old clamped scalar and two threefold channels use exactly the old grid.
        original,radial=self.cached.get((j,t.tobytes()),(None,None))
        if original is None:
            original=M.P.coefs(self,j,t)
            if j in (0,5):
                v,sign=(1-t,-1) if j==0 else (t,1)
                x=(v-.045)/.955
                radial=np.stack([self.basis(x.clip(0,1),d)[:,3:-3]*(sign/.955)**d for d in range(3)])
                radial[:,(x<0)|(x>1),:]=0.
            self.cached[(j,t.tobytes())]=original,radial
        return original,radial

    def curve(self,j,t):
        original,radial=self.radial_tables(j,t)
        r,z,_,b,c=original
        zero=np.zeros_like(b)
        if radial is None:
            return r,z,np.stack((b,zero),axis=-1),np.stack((c,zero),axis=-1),None
        # Offsets perturb local physical v-jets only for sparse Jacobian assembly.
        sign=1 if j==0 else -1
        derivative_sign=np.array([1,(-1 if j==0 else 1),1])[:,None,None]
        corr=radial@self.coeff+derivative_sign*self.offsets[:,None,:]
        dz,b3,c3,b6,c6=corr.transpose(2,0,1)
        return r,z+sign*dz,np.stack((b+b3,b6),axis=-1),np.stack((c+sign*c3,sign*c6),axis=-1),radial

    def context(self,j,t):
        r,z,b,c,_=self.curve(j,t)
        raw=self.ref._data(j,t)
        r0,b0,c0=[np.stack(raw[i::4]) for i in (0,2,3)]
        g=M.multiply(r0,r0)+.5*self.eps**2*(64*M.multiply(b0,b0)+9*M.multiply(c0,c0))
        # Speed is even in xi and has period 2pi/3, including the new m=6 channel.
        integ=self.integrate(r,b,c,np.full((len(t),1),T/2))[:,:,0]
        average=integ/(T/2)
        sigma=M.multiply(M.power(g,.5),M.power(average,-1))
        return r,z,b,c,g,average,sigma

    def speed(self,r,b,c,x,derivs=True):
        sin=np.sin(x[...,None]*MODES)
        ndim=x.ndim
        cond=(slice(None),)+(None,)*(ndim-1)
        def amp(i):
            vs=b[i][cond]*(MODES**2-1)
            ws=-c[i][cond]*MODES
            return r[i][cond],np.sum(vs*sin,axis=-1),np.sum(ws*sin,axis=-1)
        r0,v,w=amp(0)
        root=np.sqrt(r0*r0+v*v+w*w)
        if not derivs:
            return root
        rv,av,bv=amp(1)
        rtt,att,btt=amp(2)
        first=(r0*rv+v*av+w*bv)/root
        second=(rv**2+r0*rtt+av**2+v*att+bv**2+w*btt-first**2)/root
        cos=np.cos(x[...,None]*MODES)
        ax=np.sum(b[0][cond]*((MODES**2-1)*MODES)*cos,axis=-1)
        bx=-np.sum(c[0][cond]*MODES**2*cos,axis=-1)
        return root,first,second,(v*ax+w*bx)/root

    def integrate(self,r,b,c,x,derivs=True):
        values=self.speed(r,b,c,x[...,None]*self.nodes,derivs)
        if not derivs:
            return x*(values@self.weights)
        return np.stack([x*(val@self.weights) for val in values[:3]])

    def build(self,j,t,angles,h,source):
        t=np.atleast_1d(np.asarray(t,float))
        angles=np.atleast_1d(np.asarray(angles,float))
        r,z,b,c,g,average,sigma=self.context(j,t)
        shape=(len(t),len(angles))
        goals=np.broadcast_to(angles[None,:]-h,shape)
        turns=np.floor((goals+T/2)/T)
        small=goals-T*turns
        x=small.astype(np.result_type(small,sigma),copy=True)
        if not source:
            for _ in range(6):
                arc=self.integrate(r,b,c,x,False)
                x-=(arc-small*average[0,:,None])/self.speed(r,b,c,x,False)
        arc=self.integrate(r,b,c,x)
        w,wv,_,wx=self.speed(r,b,c,x)
        a=average[:,:,None]
        q=arc[0]/a[0]
        qv=(arc[1]-q*a[1])/a[0]
        qvv=(arc[2]-2*qv*a[1]-q*a[2])/a[0]
        qx=w/a[0]
        qxv=(wv-qx*a[1])/a[0]
        qxx=wx/a[0]
        if not source and np.max(abs(q-small))>1e-13:
            raise ArithmeticError("inverse arc residual")
        xv,xu=-qv/qx,1/qx
        xvv=-(qvv+2*qxv*xv+qxx*xv**2)/qx
        xvu=-(qxv+qxx*xv)*xu/qx
        xuu=-qxx*xu**2/qx
        x=x+turns*T
        b=np.stack([M.multiply(sigma,b[:,:,i]) for i in range(len(MODES))],axis=-1)
        c=np.stack([M.multiply(sigma,c[:,:,i]) for i in range(len(MODES))],axis=-1)
        r=M.multiply(sigma,r)
        si,co=np.sin(x[...,None]*MODES),np.cos(x[...,None]*MODES)
        cs,ss=np.cos(x+h),np.sin(x+h)
        def world(rad,ang,up):
            return np.stack((rad*cs-ang*ss,rad*ss+ang*cs,up+np.zeros_like(cs)),axis=-1)
        def coeff(a,trig,i,factor):
            return np.sum(a[i,:,None,:]*factor*trig,axis=-1)
        def pos(i):
            return world(r[i,:,None]-coeff(b,co,i,MODES),coeff(b,si,i,1),z[i,:,None]+coeff(c,co,i,1))
        def angle(i):
            return world(coeff(b,si,i,MODES**2-1),r[i,:,None],-coeff(c,si,i,MODES))
        U,B=angle(0),angle(1)
        C=world(coeff(b,co,0,MODES*(MODES**2-1))-r[0,:,None],coeff(b,si,0,MODES**2-1),-coeff(c,co,0,MODES**2))
        xv,xu,xvv,xvu,xuu=[s[...,None] for s in (xv,xu,xvv,xvu,xuu)]
        return [pos(0),pos(1)+U*xv,U*xu,pos(2)+2*B*xv+C*xv**2+U*xvv,
                B*xu+C*xv*xu+U*xvu,C*xu**2+U*xuu]

    def six(self,j,t,u,theta=0.,mark=True):
        out=self.build(j,t,u,theta,False)
        return M.P.mark_jets(j,u,out) if mark and j in (1,4) else out


class Mesh(R.Mesh):
    def values(self):
        _,v,u,a,b,c=self.parent.build(5,self.t,self.u,0.,True)
        E,F,G=R.dot(v,v),R.dot(v,u),R.dot(u,u)
        normal=np.cross(v,u)
        normal/=np.sqrt(R.dot(normal,normal))[...,None]
        return E,F,G,R.dot(normal,a),R.dot(normal,b),R.dot(normal,c)


def linearize(p,meshes):
    actual=[m.values() for m in meshes]
    rays=[m.curvature_rays(v) for m,v in zip(meshes,actual)]
    ref=np.concatenate([m.residual(v).reshape(-1,3) for m,v in zip(meshes,actual)])
    k0=np.concatenate([m.curvature_values(v,r) for m,v,r in zip(meshes,actual,rays)])
    pair=[]
    for m,r in zip(meshes,rays):
        _,radial=p.radial_tables(5,m.t)
        rows=np.repeat(radial,len(m.u),axis=1)
        idx=np.concatenate([q[0] for q in r])
        pair.append((rows,rows[:,idx,:]))
    nr,nc=p.coeff.shape
    J=np.zeros((*ref.shape,nr,nc))
    K=np.zeros((len(k0),nr,nc))
    try:
        for i in range(3):
            for k in range(nc):
                p.offsets=np.zeros((3,nc),complex)
                p.offsets[i,k]=1e-20j
                jtab=[];ktab=[]
                for m,r,(mr,mk) in zip(meshes,rays,pair):
                    v=m.values()
                    z=m.residual(v).reshape(-1,3).imag/1e-20
                    w=m.curvature_values(v,r).imag/1e-20
                    jtab.append(z[:,:,None]*mr[i,:,None,:])
                    ktab.append(w[:,None]*mk[i])
                J[:,:,:,k]+=np.concatenate(jtab)
                K[:,:,k]+=np.concatenate(ktab)
    finally:
        p.offsets=np.zeros((3,nc))
    J,K=J.reshape(*ref.shape,-1),K.reshape(len(k0),-1)
    base=p.coeff
    probe=np.random.default_rng(3521).normal(size=base.shape)*.001
    try:
        allrows=[]
        for h in (1e-5,-1e-5):
            p.coeff=base+h*probe
            v=[m.values() for m in meshes]
            allrows.append((np.concatenate([m.residual(z).reshape(-1,3) for m,z in zip(meshes,v)]),
                            np.concatenate([m.curvature_values(z,r) for m,z,r in zip(meshes,v,rays)])))
    finally:
        p.coeff=base
    errors=[float(abs((a-b)/2e-5-j@probe.ravel()).max()) for a,b,j in zip(*allrows,(J,K))]
    if max(errors)>2e-5:
        raise ArithmeticError(("local versus full true position derivatives",errors))
    return ref,k0,J,K,errors


def main(o):
    with np.load(o.warm,allow_pickle=False) as f:
        z=f["c"]
        assert str(f["target"])=="R395-original-angular-mean-and-original-inner-marks" and R.sha(z)==o.expected
        layout=str(f["basis"])
        if layout=="waist-v-.045-1-clamped-z-b-c":
            c=np.column_stack((z,np.zeros((len(z),2))))
        elif layout=="waist-v-.045-1-clamped-z-b3-c3-b6-c6":
            c=z
        else:raise ValueError(layout)
        n=int(f["spans"])
    p=Outer(n,c)
    if layout.endswith("z-b-c"):
        old=R.Outer(n,z)
        t=np.array([.145,.501,.807,.965])
        u=np.array([.21,.709,2.012,3.979])
        a=old.six(5,t,u,.41);b=p.six(5,t,u,.41)
        agreement=max(float(np.max(abs(x-y))) for x,y in zip(a,b))
        if agreement>2e-10:raise ArithmeticError(("reconstructed parent six jets",agreement))
        print("inherited",o.expected,R.sha(c),agreement,flush=True)
    fit=[Mesh(p,o.rad,o.angles,.319),Mesh(p,o.rad+7,o.angles+9,.621)]
    test=Mesh(p,o.rad+23,o.angles+25,.239)
    old_linearize=R.linearize
    R.linearize=linearize
    try:
        print("expanded initial",json.dumps([m.stats(m.values()) for m in fit+[test]]),flush=True)
        for i in range(o.steps):
            row=R.step(p,fit,2.695)
            if row is None:
                print("no accepted actual ray",i+1,flush=True)
                break
            _,c,scores,info=row
            np.savez(o.out,c=c,spans=n,target="R395-original-angular-mean-and-original-inner-marks",
                     basis="waist-v-.045-1-clamped-z-b3-c3-b6-c6")
            print("accepted sixth",i+1,R.sha(c),json.dumps(dict(fit=scores,test=test.stats(test.values()),**info)),flush=True)
    finally:
        R.linearize=old_linearize
    for n,nu,h,off in ((51,97,0.,.312),(77,131,1.,.244),(101,171,.731,.419)):
        print("independent complete",json.dumps(M.observe(p,n,nu,h*T/2,off)),flush=True)
    u=2*np.pi*np.arange(3)/3
    radii=[]
    for h in (0.,T/2):
        y=p.six(0,[0.],u,h)[0][0]
        radii.append(np.sqrt(np.mean(R.dot(y-y.mean(axis=0),y-y.mean(axis=0)))))
    print("material",R.sha(p.coeff),abs(radii[0]-radii[1]),float(abs(p.coeff[:,3:]).max()),flush=True)


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("warm",type=Path)
    a.add_argument("out",type=Path)
    a.add_argument("--expected",required=True)
    a.add_argument("--rad",type=int,default=37)
    a.add_argument("--angles",type=int,default=47)
    a.add_argument("--steps",type=int,default=8)
    main(a.parse_args())
