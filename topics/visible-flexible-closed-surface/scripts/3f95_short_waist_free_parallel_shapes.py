"""Allow independent cylindrical radial, tangential and vertical modes at frequencies 3, 6 and 9."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

sp=importlib.util.spec_from_file_location("sixfold",Path(__file__).with_name("3f95_short_waist_sixfold_parallel_refinement.py"))
S=importlib.util.module_from_spec(sp)
sp.loader.exec_module(S)
R,M,T=S.R,S.M,S.T
MODES=np.array([3.,6.,9.])
LAYOUT="waist-clamped-dz-b3-c3-b6-c6-b9-c9-dr3-dr6-dr9"


class Outer(S.Outer):
    def __init__(self,n,c,order=32):
        if np.shape(c)!=(n-1,10):
            raise ValueError(("independent shape columns",np.shape(c)))
        super().__init__(n,c,order)
        self.offsets=np.zeros((3,10))

    def curve(self,j,t):
        original,radial=self.radial_tables(j,t)
        r,z,_,b,c=original
        zero=np.zeros_like(b)
        if radial is None:
            return r,z,np.stack((b,zero,zero),axis=-1),np.stack((c,zero,zero),axis=-1),np.stack((zero,zero,zero),axis=-1)
        sign=1 if j==0 else -1
        derivative_sign=np.array([1,(-1 if j==0 else 1),1])[:,None,None]
        v=(radial@self.coeff+derivative_sign*self.offsets[:,None,:]).transpose(2,0,1)
        return (r,z+sign*v[0],np.stack((b+v[1],v[3],v[5]),axis=-1),
                np.stack((c+sign*v[2],sign*v[4],sign*v[6]),axis=-1),np.stack(v[7:10],axis=-1))

    def context(self,j,t):
        r,z,b,c,extra=self.curve(j,t)
        raw=self.ref._data(j,t)
        rr,bb,cc=[np.stack(raw[i::4]) for i in (0,2,3)]
        target=M.multiply(rr,rr)+.5*self.eps**2*(64*M.multiply(bb,bb)+9*M.multiply(cc,cc))
        av=self.integrate(r,b,c,extra,np.full((len(t),1),T/2))[:,:,0]/(T/2)
        return r,z,b,c,extra,target,av,M.multiply(M.power(target,.5),M.power(av,-1))

    def speed(self,r,b,c,extra,x,derivs=True):
        si,co=np.sin(x[...,None]*MODES),np.cos(x[...,None]*MODES)
        a=(slice(None),)+(None,)*(x.ndim-1)
        def components(i):
            p=b[i][a]*(MODES**2-1)-extra[i][a]*MODES
            h=extra[i][a]
            q=-c[i][a]*MODES
            return (np.sum(p*si,axis=-1),r[i][a]+np.sum(h*co,axis=-1),np.sum(q*si,axis=-1))
        u=components(0)
        norm=np.sqrt(sum(v*v for v in u))
        if not derivs:
            return norm
        b1,b2=components(1),components(2)
        first=sum(p*q for p,q in zip(u,b1))/norm
        second=(sum(q*q+p*z for p,q,z in zip(u,b1,b2))-first**2)/norm
        partial=(np.sum((b[0][a]*(MODES**2-1)-extra[0][a]*MODES)*MODES*co,axis=-1),
                 -np.sum(extra[0][a]*MODES*si,axis=-1),-np.sum(c[0][a]*MODES**2*co,axis=-1))
        return norm,first,second,sum(p*q for p,q in zip(u,partial))/norm

    def integrate(self,r,b,c,extra,x,derivs=True):
        values=self.speed(r,b,c,extra,x[...,None]*self.nodes,derivs)
        if not derivs:
            return x*(values@self.weights)
        return np.stack([x*(v@self.weights) for v in values[:3]])

    def build(self,j,t,angles,h,source):
        t=np.atleast_1d(np.asarray(t,float))
        angles=np.atleast_1d(np.asarray(angles,float))
        r,z,b,c,extra,g,average,sigma=self.context(j,t)
        shape=(len(t),len(angles))
        goals=np.broadcast_to(angles[None,:]-h,shape)
        turns=np.floor((goals+T/2)/T)
        small=goals-T*turns
        x=small.astype(np.result_type(small,sigma),copy=True)
        if not source:
            for _ in range(6):
                arc=self.integrate(r,b,c,extra,x,False)
                x-=(arc-small*average[0,:,None])/self.speed(r,b,c,extra,x,False)
        arc=self.integrate(r,b,c,extra,x)
        w,wv,_,wx=self.speed(r,b,c,extra,x)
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
        extra=np.stack([M.multiply(sigma,extra[:,:,i]) for i in range(len(MODES))],axis=-1)
        si,co=np.sin(x[...,None]*MODES),np.cos(x[...,None]*MODES)
        cs,ss=np.cos(x+h),np.sin(x+h)
        def world(rad,ang,up):
            return np.stack((rad*cs-ang*ss,rad*ss+ang*cs,up+np.zeros_like(cs)),axis=-1)
        def coeff(a,trig,i,factor):
            return np.sum(a[i,:,None,:]*factor*trig,axis=-1)
        def pos(i):
            return world(r[i,:,None]-coeff(b,co,i,MODES)+coeff(extra,co,i,1),coeff(b,si,i,1),z[i,:,None]+coeff(c,co,i,1))
        def angle(i):
            return world(coeff(b,si,i,MODES**2-1)-coeff(extra,si,i,MODES),r[i,:,None]+coeff(extra,co,i,1),-coeff(c,si,i,MODES))
        U,B=angle(0),angle(1)
        C=world(coeff(b,co,0,MODES*(MODES**2-1))-r[0,:,None]-coeff(extra,co,0,1+MODES**2),coeff(b,si,0,MODES**2-1)-2*coeff(extra,si,0,MODES),-coeff(c,co,0,MODES**2))
        xv,xu,xvv,xvu,xuu=[s[...,None] for s in (xv,xu,xvv,xvu,xuu)]
        return [pos(0),pos(1)+U*xv,U*xu,pos(2)+2*B*xv+C*xv**2+U*xvv,
                B*xu+C*xv*xu+U*xvu,C*xu**2+U*xuu]


def embed(c,coarse,fine):
    if fine==coarse:return c.copy()
    if fine%coarse:raise ValueError("incompatible radial partitions")
    grid=np.linspace(0.,1.,fine+1)
    knots=np.linspace(0.,1.,coarse+1)
    if not np.array_equal(grid[::fine//coarse],knots):raise ValueError("old knots are not identical")
    spline=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.pad(c,((3,3),(0,0))),5)
    for i,x in enumerate(grid[1:-1],1):
        if i%(fine//coarse):spline=spline.insert_knot(x)
    if np.any(spline.c[:3]) or np.any(spline.c[-3:]):raise ArithmeticError("two-jet clamp")
    return spline.c[3:-3].copy()


def main(args):
    with np.load(args.warm,allow_pickle=False) as f:
        if str(f["target"])!="R395-original-angular-mean-and-original-inner-marks" or R.sha(f["c"])!=args.expected:
            raise ValueError("parent identity")
        z=f["c"].copy();n=int(f["spans"]);layout=str(f["basis"])
    if layout=="waist-v-.045-1-clamped-z-b3-c3-b6-c6":
        old=S.Outer(n,z)
        c=np.column_stack((z,np.zeros((n-1,5))))
    elif layout==LAYOUT:
        old=Outer(n,z);c=z
    else:raise ValueError(layout)
    count=args.spans or n
    p=Outer(count,embed(c,n,count))
    t=np.array([.045,.109,.288,.502,.806,.951,1.])
    u=np.array([0.,.042,.37,1.938,3.167])
    agreement=max(np.max(abs(a-b)) for j in range(6) for a,b in zip(old.six(j,t,u,.347),p.six(j,t,u,.347)))
    if agreement>2e-10:raise ArithmeticError(("initial inherited shape",agreement))
    print("parent",args.expected,R.sha(p.coeff),n,count,agreement,flush=True)
    fit=[S.Mesh(p,args.rad,args.angles,.293),S.Mesh(p,args.rad+9,args.angles+13,.579)]
    test=S.Mesh(p,args.rad+34,args.angles+46,.729)
    print("start",json.dumps([m.stats(m.values()) for m in fit+[test]]),flush=True)
    old_jac=R.linearize
    R.linearize=S.linearize
    try:
        for i in range(args.steps):
            row=R.step(p,fit,2.695)
            if row is None:
                print("no accepted full shape",i+1,flush=True);break
            _,c,scores,info=row
            np.savez(args.out,c=c,spans=count,target="R395-original-angular-mean-and-original-inner-marks",basis=LAYOUT)
            print("accepted full shape",i+1,R.sha(c),json.dumps(dict(fit=scores,test=test.stats(test.values()),**info)),flush=True)
    finally:
        R.linearize=old_jac
    for nr,nu,h,off in ((61,113,0.,.236),(89,149,1.,.619),(101,179,.416,.513)):
        print("independent complete",json.dumps(M.observe(p,nr,nu,h*T/2,off)),flush=True)
    tri=2*np.pi*np.arange(3)/3
    ends=[p.six(0,[0.],tri,h)[0][0] for h in (0.,T/2)]
    radii=[np.sqrt(np.mean(R.dot(x-x.mean(axis=0),x-x.mean(axis=0)))) for x in ends]
    print("material",R.sha(p.coeff),abs(radii[1]-radii[0]),float(abs(p.coeff[:,5:]).max()),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("warm",type=Path);a.add_argument("out",type=Path)
    a.add_argument("--expected",required=True);a.add_argument("--spans",type=int,default=0)
    a.add_argument("--rad",type=int,default=43);a.add_argument("--angles",type=int,default=57)
    a.add_argument("--steps",type=int,default=8)
    main(a.parse_args())
