"""One new literally closed polar cap with a unit-speed waist and two cylindrical matching jets."""
from pathlib import Path
import json,sys,hashlib,time
import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import Profile

class HalfTurn:
    def __init__(self,profile,state,K,N,modes=60,samples=256,collar=.07,position=None):
        self.shape=Position(profile,state,K,N) if position is None else position;self.modes=modes;self.freq=2*np.arange(1,modes+1);self.collar=collar
        self.t=2*np.pi*np.arange(samples)/samples
        self.matrix=2*np.cos(self.freq[:,None]*self.t)/samples/self.freq[:,None]
        if getattr(self.shape,"exact_waist_derivatives",False):
            self.p1=np.zeros(modes);self.p2=np.zeros(modes);return
        ss,w,v,vy,ang,angy=self.shape.wave(np.array([0.]))
        # s'=s''=m'=m''=0 here, and U=7V, U_y=8V', U_yy=9V''.
        a,da,dda=[ch.chebval(-1,t.T) for t in self.shape.coefficients]
        cs=np.cos(2*self.shape.k*self.t);m=self.shape.mass(np.array([0.]))[0]
        J=1-7*m*(a@cs);Jy=-8*m*(da@cs);Jyy=-9*m*(dda@cs)
        if J.min()<=0:raise ArithmeticError("nonpositive waist discriminant")
        self.p1=(-.5*Jy*J**(-1.5))@self.matrix.T
        self.p2=(.75*Jy*Jy*J**(-2.5)-.5*Jyy*J**(-1.5))@self.matrix.T
    def angular(self,y,t,clamped=True):
        f=self.shape.fields(y,self.t)
        P=f["turn"]@self.matrix.T;Py=f["turny"]@self.matrix.T
        if clamped:
            z=y/self.collar;q=np.maximum(0.,1-z*z);chi=q**4;dchi=-8*z*q**3/self.collar
            a=y*chi;b=.5*y*y*chi;ay=chi+y*dchi;by=y*chi+.5*y*y*dchi
            P-=a[:,None]*self.p1+b[:,None]*self.p2;Py-=ay[:,None]*self.p1+by[:,None]*self.p2
        sin=np.sin(self.freq[:,None]*t);return P@sin,Py@sin
    def velocities(self,y,theta):
        f=self.shape.fields(y,theta);v,vy=self.angular(y,theta);r=f["r"];b=f["b"];ry=-2*y[:,None]**3/r
        by=ry*np.sqrt(f["L"])+r*f["Ly"]/(2*np.sqrt(f["L"]))
        T=1j*np.exp(1j*(theta[None,:]+v))
        return b*T,(by+1j*b*vy)*T,f
    def evaluate(self,y,nt,order,centered=False):
        """Set centered=True to use the exact horizontal half-turn origin, with no radial axis integration."""
        if centered and nt%2:raise ValueError("the half-turn midpoint requires an even angular quadrature grid")
        th=2*np.pi*np.arange(nt)/nt;nodes,weight=leggauss(order);width=2*np.pi/nt
        qth=(th[:,None]+.5*width*(1+nodes)).ravel();axis=None if centered else self.shape.axis(y,max(12,order+4));worlds=[];grams=[];seams=[];dyout=[];dtout=[]
        for ii in np.array_split(np.arange(len(y)-1),max(1,(len(y)+17)//18)):
            yy=y[ii];r=np.sqrt((1-yy)*(1+yy)*(1+yy*yy))
            vel,dvel,_=self.velocities(yy,qth);vt,_,f=self.velocities(yy,th)
            def integrate(V):
                vals=V.reshape(len(ii),nt,order)@(.5*width*weight);return np.c_[np.zeros(len(ii)),np.cumsum(vals,axis=1)]
            X=integrate(vel);Y=integrate(dvel)
            if centered:
                X-=.5*X[:,nt//2:nt//2+1];Y-=.5*Y[:,nt//2:nt//2+1]
            else:
                X+=axis[ii,None];Y+=(-2*yy**3/r*np.sqrt(f["J"][:,0]))[:,None]
            ey=4*f["m"]**2+(2*yy[:,None]**3/r[:,None])**2
            wy=np.stack((Y[:,:-1].real,Y[:,:-1].imag,f["zy"]),axis=-1);wt=np.stack((vt.real,vt.imag,f["zt"]),axis=-1)
            P=wy/np.sqrt(ey)[:,:,None];Q=wt/r[:,None,None]
            worlds.append(np.stack((X[:,:-1].real,X[:,:-1].imag,f["z"]),axis=-1));dyout.append(wy);dtout.append(wt)
            grams.append(np.stack(((P*P).sum(2)-1,(P*Q).sum(2),(Q*Q).sum(2)-1),axis=-1));seams.extend(abs(X[:,-1]-X[:,0]))
        f=self.shape.fields(np.array([1.]),th);worlds.append(np.stack((np.zeros(nt),np.zeros(nt),f["z"][0]),axis=1)[None])
        grams.append(np.zeros((1,nt,3)));dyout.append(np.full((1,nt,3),np.nan));dtout.append(np.zeros((1,nt,3)))
        X=np.concatenate(worlds);G=np.concatenate(grams);dY=np.concatenate(dyout);dT=np.concatenate(dtout)
        e=abs(.5*(G[...,0]+G[...,2]))+np.hypot(.5*(G[...,0]-G[...,2]),G[...,1]);pt=np.unravel_index(e.argmax(),e.shape)
        info=dict(shape=[len(y),nt],centered_without_axis=bool(centered),angular_gaussian_order=order,Gram=float(e.max()),Gram_components=np.max(abs(G),axis=(0,1)).tolist(),at=[float(y[pt[0]]),float(th[pt[1]])],
          latitude_position_seam_roundoff=float(max(seams)),measured_waist_radial_horizontal=float(abs(dY[0,:,:2]).max()),
          pole=X[-1,0].tolist(),waist_speed_error=float(abs(np.linalg.norm(dT[0],axis=1)-1).max()),
          conditional_reflected_chord=float(np.max(abs(abs(X[:,0,2])-abs(X[:,nt//4,2])))))
        return info,dict(y=y,theta=th,xyz=X,derivative_y=dY,derivative_theta=dT,relative_gram_error=G)
def main():
    p=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    if hashlib.sha256(p.read_bytes()).hexdigest()!="dae7b2fcc62c2c57de093a348361f73a7ddd1df74c34716b9d7f6e1b1311d078":raise ArithmeticError("wrong K20 physical state")
    with np.load(p) as f:
        K=int(f["K"]);N=int(f["N"]);z=f["state"];assert z[-1]==.09176558865438002
    family=HalfTurn(Profile(),z,K,N);start=time.perf_counter();records=[]
    for n,nt,q,shift in ((512,320,4,.316),(861,508,8,.619)):
        y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(n)+shift)/n)),1.]
        record,arrays=family.evaluate(y,nt,q);file=out/("explicit-closed-world-"+str(nt)+".npz");np.savez_compressed(file,**arrays)
        record.update(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),seconds=time.perf_counter()-start);records.append(record)
        print("EXACTLY CLOSED MATERIAL CAP",json.dumps(record,separators=(",",":")),flush=True)
    summary=dict(parent=48410831161,state=hashlib.sha256(p.read_bytes()).hexdigest(),modes=family.modes,samples=len(family.t),collar=family.collar,
       raw_waist_p1_max=float(abs(family.p1).max()),raw_waist_p2_max=float(abs(family.p2).max()),results=records)
    (out/"actual-half-turn-and-C2-waist.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
