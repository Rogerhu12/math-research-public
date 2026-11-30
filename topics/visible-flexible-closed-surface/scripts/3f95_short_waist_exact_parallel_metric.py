"""Normalize physical parallel lengths and register their arclengths against the fixed R395 metric."""
from pathlib import Path
import hashlib
import importlib.util
import json

import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


P = module("3f95_strong_waist_cooriented_full_seed")
J = module("3f95_short_waist_rolled_equatorial_chart").D.X.J
PERIOD = np.pi/3


def multiply(a, b):
    return np.stack((a[0]*b[0], a[1]*b[0]+a[0]*b[1],
                     a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def power(a, p):
    derivative = p*a[0]**(p-1)
    return np.stack((a[0]**p, derivative*a[1],
                     derivative*a[2] + p*(p-1)*a[0]**(p-2)*a[1]**2))


class Outer(P.Outer):
    def __init__(self, order=24):
        super().__init__()
        self.ref = J.Waist()
        nodes, weights = np.polynomial.legendre.leggauss(order)
        self.nodes, self.weights = (nodes+1)/2, weights/2

    def integral(self, m, x):
        """Integral to x and its first two derivatives in the elliptic parameter m."""
        sine = np.sin(3*x[...,None]*self.nodes)**2
        speed = np.sqrt(1+m[...,None]*sine)
        return np.stack((x*(speed @ self.weights),
                         x*((sine/(2*speed)) @ self.weights),
                         -x*((sine**2/(4*speed**3)) @ self.weights)))

    def coefficients(self, j, t):
        return P.coefs(self, j, t)

    def parameters(self, j, t):
        r, z, a, b, c = self.coefficients(j, t)
        raw = self.ref._data(j,t)
        rr, bb, cc = [np.stack(raw[i::4]) for i in (0,2,3)]
        g = multiply(rr,rr) + (.5*self.eps**2)*(64*multiply(bb,bb)+9*multiply(cc,cc))
        m = multiply(64*multiply(b,b)+9*multiply(c,c), power(r,-2))
        avg = self.integral(m[0], np.full(t.shape, PERIOD))/PERIOD
        mean = np.stack((avg[0], avg[1]*m[1], avg[2]*m[1]**2+avg[1]*m[2]))
        scale = multiply(power(g,.5),power(multiply(r,mean),-1))
        return r,z,a,b,c,m,avg,scale

    def coordinates(self, m, avg, goals):
        turns = np.floor((goals+PERIOD/2)/PERIOD)
        local = goals-turns*PERIOD
        x = local.astype(np.result_type(local, m), copy=True)
        for _ in range(6):
            integ = self.integral(m, x)[0]
            speed = np.sqrt(1+m*np.sin(3*x)**2)
            x -= (integ-local*avg[0])/speed
        i = self.integral(m,x)
        f = i[0]/avg[0]
        fm = (i[1]-f*avg[1])/avg[0]
        fmm = (i[2]-2*fm*avg[1]-f*avg[2])/avg[0]
        sine = np.sin(3*x)**2
        speed = np.sqrt(1+m*sine)
        fx = speed / avg[0]
        fxm = (sine/(2*speed)-fx*avg[1])/avg[0]
        fxx = 1.5*m*np.sin(6*x)/(speed*avg[0])
        if np.max(abs(f-local))>8e-14:
            raise ArithmeticError("The parallel arclength inverse failed to converge")
        return turns*PERIOD+x, fm, fmm, fx, fxm, fxx

    def six(self, j, t, u, theta=0., mark=True):
        t = np.atleast_1d(np.asarray(t,float))
        u = np.atleast_1d(np.asarray(u,float))
        r,z,a,b,c,m,avg,scale = self.parameters(j,t)
        r,a,b,c = [multiply(s,scale)[:,:,None] for s in (r,a,b,c)]
        z = z[:,:,None]
        m,avg = m[:,:,None],avg[:,:,None]
        goals = np.broadcast_to(u[None,:]-theta,(len(t),len(u)))
        xi, fm, fmm, fx, fxm, fxx = self.coordinates(m[0],avg,goals)
        qt = fm*m[1]
        qtt = fmm*m[1]**2+fm*m[2]
        qtx = fxm*m[1]
        xt,xu = -qt/fx,1/fx
        xtt = -(qtt+2*qtx*xt+fxx*xt**2)/fx
        xtu = -(qtx+fxx*xt)*xu/fx
        xuu = -fxx*xu**2/fx
        cu,su = np.cos(xi+theta),np.sin(xi+theta)
        ct,st = np.cos(3*xi),np.sin(3*xi)
        def xyz(rad, ang, up):
            return np.stack((rad*cu-ang*su,rad*su+ang*cu,up+np.zeros_like(cu)),axis=-1)
        def pos(i):
            return xyz(r[i]+a[i]*ct,b[i]*st,z[i]+c[i]*ct)
        def angle(i):
            return xyz((-3*a[i]-b[i])*st,r[i]+(a[i]+3*b[i])*ct,-3*c[i]*st)
        U,B = angle(0),angle(1)
        C = xyz(-r[0]-(10*a[0]+6*b[0])*ct,-(10*b[0]+6*a[0])*st,-9*c[0]*ct)
        xt,xu,xtt,xtu,xuu = [s[...,None] for s in (xt,xu,xtt,xtu,xuu)]
        out = [pos(0),pos(1)+U*xt,U*xu,
               pos(2)+2*B*xt+C*xt**2+U*xtt,
               B*xu+C*xt*xu+U*xtu,C*xu**2+U*xuu]
        return P.mark_jets(j,u,out) if mark and j in (1,4) else out


def observe(parent, n, nu, h, offset):
    angle = (np.arange(nu)+offset)*2*np.pi/nu
    angle = np.unique(np.r_[angle,0.,2*np.pi/3,4*np.pi/3])
    top = {"gram": 0., "E": 0., "F": 0., "G": 0., "K": 0., "radius": 0., "equator": 0.}
    for j in range(6):
        t = np.unique(np.r_[0.,1.,.02,.045,.21,.5,.806,.955,(np.arange(n)+offset)/n])
        if j in (1,4):
            fine = (np.array([1.007,1.009,1.01,1.011,1.013,1.02])-1)/parent.flat
            t = np.unique(np.r_[t, fine if j==4 else 1-fine])
        X,V,U,A,B,C = parent.six(j,t,angle,h)
        e,g = parent.target(j,t)
        e = np.repeat(e[:,None],len(angle),axis=1)
        g = np.repeat(g[:,None],len(angle),axis=1)
        f = np.zeros_like(e)
        dot = lambda v,w: np.sum(v*w,axis=-1)
        if j in (1,4):
            original = P.Outer.six(parent,j,t,angle,0.,True)
            bare = P.Outer.six(parent,j,t,angle,0.,False)
            for d,i,k in ((e,1,1),(f,1,2),(g,2,2)):
                d += dot(original[i],original[k])-dot(bare[i],bare[k])
        l = 1/np.sqrt(e)
        sm = 1/np.sqrt(g-f*f/e)
        p = V*l[...,None]
        q = (U-V*(f/e)[...,None])*sm[...,None]
        er,fr,gr = dot(p,p)-1,dot(p,q),dot(q,q)-1
        err = .5*(abs(er+gr)+np.hypot(er-gr,2*fr))
        normal = np.cross(V,U)
        area = np.linalg.norm(normal,axis=-1)
        normal /= area[...,None]
        L,M,N = dot(normal,A),dot(normal,B),dot(normal,C)
        E,F,G = dot(V,V),dot(V,U),dot(U,U)
        trace = (G*L-2*F*M+E*N)/area**2
        det = (L*N-M**2)/area**2
        K = (abs(trace)+np.sqrt(np.maximum(0.,trace**2-4*det)))/2
        for name,values in (("gram",err),("E",abs(er)),("F",abs(fr)),("G",abs(gr)),
                            ("K",K),("radius",np.linalg.norm(X,axis=-1))):
            ix = np.unravel_index(np.argmax(values), values.shape)
            if values[ix]>top[name]:
                top[name] = float(values[ix])
                top[name+"_at"] = [j,float(t[ix[0]]),float(angle[ix[1]])]
        if j in (0,5):
            top["equator"] = max(top["equator"],float(np.max(err[0 if j==0 else -1])))
    return top


def checks(p):
    fine = Outer(34)
    t = np.array([.147,.273,.481,.829])
    u = np.array([.041,.491,1.724])
    d = 2e-6
    fd = order = 0.
    for j in range(6):
        reference = fine.six(j,t,u,.317)
        current = p.six(j,t,u,.317)
        order = max(order,max(np.max(abs(x-y)) for x,y in zip(reference,current)))
        left = p.six(j,t-d,u,.317)
        right = p.six(j,t+d,u,.317)
        a = p.six(j,t,u-d,.317)
        b = p.six(j,t,u+d,.317)
        for x,y,v in ((right[0],left[0],current[1]),(b[0],a[0],current[2]),
                      (right[1],left[1],current[3]),(b[1],a[1],current[4]),(b[2],a[2],current[5])):
            fd = max(fd,np.max(abs((x-y)/(2*d)-v)))
    if fd>5e-6 or order>1e-9:
        raise ArithmeticError((fd,order))
    return dict(six_jet_central_test=fd,quadrature_24_vs_34=order)


if __name__=="__main__":
    p = Outer()
    print("checks",json.dumps(checks(p)),flush=True)
    for n,nu,frac,offset in ((43,79,0.,.317),(53,93,1.,.631),(71,119,.41,.739),(89,151,.717,.489)):
        row = observe(p,n,nu,frac*PERIOD,offset)
        print("actual",json.dumps(dict(n=n,nu=nu,h=frac*PERIOD,**row)),flush=True)
    _,_,_,_,_,_,_,scale = p.parameters(0,np.array([0.]))
    tri = 2*np.pi*np.arange(3)/3
    ends = [p.six(0,[0.],tri,h)[0][0] for h in (0.,PERIOD)]
    radii = [np.sqrt(np.mean(np.sum((e-e.mean(axis=0))**2,axis=1))) for e in ends]
    print("material", json.dumps(dict(equator_scale=float(scale[0,0]),three_point_rms=abs(radii[1]-radii[0]),
          target="R395-original-angular-mean-and-original-inner-marks",
          source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())),flush=True)
