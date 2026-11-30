"""Continue a space equator with the prescribed meridian speed and prescribed speed of each parallel."""
from pathlib import Path
import argparse
import importlib.util
import json
import numpy as np
from scipy.integrate import solve_ivp

sp=importlib.util.spec_from_file_location("fshape",Path(__file__).with_name("3f95_short_waist_free_parallel_shapes.py"))
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
R=F.R


class Flow:
    def __init__(self,body,angles,modes):
        self.body=body;self.angles=angles;self.modes=modes
        self.x=np.arange(angles)*2*np.pi/angles
        self.k=np.fft.fftfreq(angles)*angles
        self.keep=(abs(self.k)<=modes+1)[:,None]
        self.X0=body.build(5,[1.],self.x,0.,True)[0][0]
        r,z,b,c,h,g,av,scale=body.context(5,np.array([1.]))
        self.label_speed=body.speed(r,b,c,h,self.x[None,:],False)[0]/av[0,0]

    def d(self,x):
        return np.fft.ifft(np.fft.fft(x,axis=0)*(1j*self.k)[:,None]*self.keep,axis=0).real

    def project(self,x):
        return np.fft.ifft(np.fft.fft(x,axis=0)*self.keep,axis=0).real

    def metric(self,v):
        raw=self.body.ref._data(5,np.array([v]))
        r,z,b,c=[np.array([float(x[0]) for x in raw[i::4]]) for i in range(4)]
        eps=self.body.eps**2/2
        e=r[1]**2+z[1]**2+eps*(10*b[1]**2+c[1]**2)
        ev=2*(r[1]*r[2]+z[1]*z[2]+eps*(10*b[1]*b[2]+c[1]*c[2]))
        g=r[0]**2+eps*(64*b[0]**2+9*c[0]**2)
        gv=2*(r[0]*r[1]+eps*(64*b[0]*b[1]+9*c[0]*c[1]))
        gvv=2*(r[1]**2+r[0]*r[2]+eps*(64*(b[1]**2+b[0]*b[2])+9*(c[1]**2+c[0]*c[2])))
        f=np.sqrt(g);fp=gv/(2*f)
        return e,ev,f,fp,(gvv-2*fp**2)/(2*f)

    def stage(self,v,y,full=False):
        X=self.X0+y.reshape(self.angles,3)
        U=self.d(X);speed=np.linalg.norm(U,axis=1)[:,None]
        T=U/speed
        W=self.d(T);p=np.linalg.norm(W,axis=1)[:,None]
        N=W/p;B=np.cross(T,N)
        e,ev,f,fp,fpp=self.metric(v)
        a=-fp*self.label_speed[:,None]/p
        rad=e-a**2
        if p.min()<.03 or rad.min()<1e-7:
            raise ArithmeticError(("singular front",v,p.min(),rad.min()))
        b=np.sqrt(rad)
        V=self.project(a*N+b*B)
        if not full:return V.ravel()
        M=self.d(V);C=self.d(U)
        Tv=(M-T*np.sum(T*M,axis=1)[:,None])/speed
        Wv=self.d(Tv);pv=np.sum(N*Wv,axis=1)[:,None]
        Nv=(Wv-pv*N)/p;Bv=np.cross(Tv,N)+np.cross(T,Nv)
        av=-fpp*self.label_speed[:,None]/p-a*pv/p
        bv=(ev-2*a*av)/(2*b)
        A=self.project(av*N+a*Nv+bv*B+b*Bv)
        g=f*f*self.label_speed**2
        E=np.sum(V*V,axis=1);G=np.sum(U*U,axis=1);mixed=np.sum(U*V,axis=1)
        n=np.cross(V,U);n/=np.linalg.norm(n,axis=1)[:,None]
        k,h,m=[np.sum(x*n,axis=1) for x in (A,M,C)]
        det=E*G-mixed**2
        tr=(G*k-2*mixed*h+E*m)/det
        dis=np.maximum(0.,tr**2-4*(k*m-h*h)/det)
        a0=E/e-1;b0=mixed/np.sqrt(e*g);c0=G/g-1
        peak=(abs(a0+c0)+np.hypot(a0-c0,2*b0))/2
        return (X,V,A),dict(v=v,gram=float(peak.max()),K=float(np.max((abs(tr)+np.sqrt(dis))/2)),
             tangent_turn=float(p.min()),radicand=float(rad.min()),truncated_speed=float(np.max(abs(V-(a*N+b*B)))))

    def run(self,args):
        v=1.;y=np.zeros_like(self.X0).ravel()
        coords=[];jets=[];audit=[]
        for target in np.linspace(1.,args.end,args.stations):
            if target<v:
                try:
                    sol=solve_ivp(self.stage,(v,target),y,method="DOP853",rtol=3e-10,atol=2e-12,max_step=args.max_step)
                except ArithmeticError as err:
                    print("stopped",*err.args,flush=True);break
                if not sol.success:
                    print("stopped",sol.message,flush=True);break
                y=sol.y[:,-1];v=target
            J,stats=self.stage(v,y,True)
            print("station",json.dumps(stats),flush=True)
            if stats["K"]>args.limit:break
            coords.append(v);jets.append(np.fft.rfft(J,axis=1)[:,:self.modes+2,:]/self.angles);audit.append(stats)
        if args.out and len(coords)>1:
            np.savez(args.out,v=np.array(coords[::-1]),coef=np.array(jets[::-1]),target="R395-original-angular-mean-and-original-inner-marks",
                parent=R.sha(self.body.coeff),modes=self.modes,samples=self.angles)
        print("end",json.dumps(dict(modes=self.modes,retained=coords[-1] if coords else None,stations=len(coords),max_gram=max(v["gram"] for v in audit) if audit else None)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("parent",type=Path);p.add_argument("--expected",required=True);p.add_argument("--samples",type=int,default=240)
    p.add_argument("--modes",type=int,default=30);p.add_argument("--end",type=float,default=.82)
    p.add_argument("--stations",type=int,default=37);p.add_argument("--max-step",type=float,default=.001)
    p.add_argument("--limit",type=float,default=2.699);p.add_argument("--out",type=Path)
    o=p.parse_args()
    if o.samples<4*(o.modes+1):raise ValueError("angular resolution")
    with np.load(o.parent,allow_pickle=False) as f:
        if str(f["target"])!="R395-original-angular-mean-and-original-inner-marks" or str(f["basis"])!=F.LAYOUT or R.sha(f["c"])!=o.expected:
            raise ValueError("parent identity")
        model=F.Outer(int(f["spans"]),f["c"].copy())
    Flow(model,o.samples,o.modes).run(o)
