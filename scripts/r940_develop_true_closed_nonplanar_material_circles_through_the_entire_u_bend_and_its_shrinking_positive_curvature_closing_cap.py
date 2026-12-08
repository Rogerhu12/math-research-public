"""Develop actual periodic circles from the central plane around the whole right U bend and onto the shrinking closing cap."""
import json
from pathlib import Path
import numpy as np
import tube as F
class Stop(Exception):pass
def dots(a,b):return (a*b).sum(-1)
def mul(a,x):return a[:,None]*x
class Ring:
    def __init__(self,band,n):
        self.n=n;self.band=band;self.k=np.fft.fftfreq(n,1/n);self.keep=abs(self.k)<=band
        self.u=2*np.pi*np.arange(n)/n
    def d(self,x,j=1):
        return np.fft.ifft(np.fft.fft(x,axis=0)*((1j*self.k)**j*self.keep)[:,None],axis=0).real
    def initial(self,amp,phase):
        u=self.u;arg=u+.5*amp*np.sin(2*(u-phase));T=F.b*np.stack([0*u,np.cos(arg),-np.sin(arg)],-1)
        # Anti-periodicity of the planar unit tangent closes the actual curve exactly.
        v=np.fft.fft(T,axis=0);v[0]=0;v[1:]/=(1j*self.k[1:,None]);v*=self.keep[:,None]
        return np.fft.ifft(v,axis=0).real
    def params(self,s):
        if s<=F.L:
            u=self.u;A,ka,kp,i=F.trn(np.array([s]),0.)
            return F.b,0.,0.,1-F.b*ka[0]*np.cos(u),-F.b*kp[0]*np.cos(u)
        q=s-F.L;ph=F.capturn(q);v=F.CQ(q);kp=F.smooth(q/F.DC)/F.RC
        return F.b-v[1],-np.sin(ph),-np.cos(ph)*kp,np.ones(self.n),np.zeros(self.n)
    def rhs(self,s,X,jets=False,direction=None):
        f,fr,frr,m,mr=self.params(s)
        D=self.d(X);E=self.d(X,2);r=np.sqrt(dots(D,D));T=D/r[:,None];et=dots(E,T)
        R=E-mul(et,T);k=np.sqrt(dots(R,R))
        if min(r)<1e-10 or min(k)<1e-11:raise Stop(('singular_frenet',s,min(r),min(k)))
        N=R/k[:,None];B=np.cross(T,N);p=-fr*r/k
        zz=m*m-p*p
        if np.min(zz)<-2e-12:raise Stop(('cap_reality',s,float(np.min(zz)),int(np.argmin(zz))))
        v=-np.sqrt(np.maximum(zz,0.));V=self.d(mul(p,N)+mul(v,B),0)
        if not jets:return V
        if direction is not None:V=direction
        Du=self.d(V);Eu=self.d(V,2);dr=dots(T,Du);dT=(Du-mul(dr,T))/r[:,None]
        dR=Eu-mul(dots(Eu,T)+dots(E,dT),T)-mul(et,dT);dk=dots(N,dR);dN=(dR-mul(dk,N))/k[:,None]
        dB=np.cross(dT,N)+np.cross(T,dN);dp=-frr*r/k-fr*(dr/k-r*dk/k**2)
        if np.min(abs(v))<1e-10:raise Stop(('vanishing_binormal_jet',s,float(np.min(abs(v)))))
        dv=(m*mr-p*dp)/v;VV=self.d(mul(dp,N)+mul(p,dN)+mul(dv,B)+mul(v,dB),0)
        W=np.stack([X,V,D,VV,Du,E],1);Y=np.stack([V,D],1);g=Y@Y.swapaxes(-1,-2)
        cn=np.cross(V,D);cn/=np.linalg.norm(cn,axis=-1,keepdims=True);b=(W[:,3:]*cn[:,None]).sum(-1)[:,[0,1,1,2]].reshape(-1,2,2)
        v0,q0=np.linalg.eigh(g)
        if v0.min()<=0:raise Stop(('singular_real_gram',s,float(v0.min())))
        Q=(q0/np.sqrt(v0)[:,None,:])@q0.swapaxes(-1,-2);curv=np.linalg.eigvalsh(Q@b@Q)
        sc=np.stack([1/m,np.full(self.n,1/f)],-1);rel=g*sc[:,:,None]*sc[:,None,:]-np.eye(2)
        return W,float(np.max(abs(np.linalg.eigvalsh(rel)))),float(np.max(abs(curv))),float(np.min(zz)),float(np.max(abs(X[:,0]-X[:,0].mean())))
    def base(self,s):
        c=np.cos(self.u);h=np.sin(self.u);z=c*0
        if s<=F.L:
            aa,k,_,_=F.trn(np.array([s]),0);ang=aa[0]-np.pi/2;T=np.array([np.cos(ang),0.,np.sin(ang)]);N=np.array([-np.sin(ang),0.,np.cos(ang)])
            return F.center(np.array([s]),0)[0]+mul(F.b*c,N)+mul(F.b*h,np.array([0.,1.,0.])),mul(1-F.b*k[0]*c,T)
        q=s-F.L;ph=F.capturn(q);a=F.CQ(q);n=np.stack([-c,h,z],-1)
        return F.rim(0,1)+[0,0,a[0]]+(F.b-a[1])*n,np.cos(ph)*np.tile([0,0,1.],(self.n,1))-np.sin(ph)*n
    def relative(self,s,D):
        X,V=self.base(s)
        return self.rhs(s,X+D)-self.rhs(s,X)
    def physical(self,s,D):
        X,V0=self.base(s);Y=X+D;V=self.relative(s,D)+V0;W,_,_,z,planar=self.rhs(s,Y,True,V)
        R0=self.rhs(s,X,True,V0)[0];direct=F.jet(s+0*self.u,self.u,0.);W[:,3]+=direct[:,3]-R0[:,3]
        J=W[:,1:3];g=J@J.swapaxes(-1,-2);normal=np.cross(J[:,0],J[:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        B=(W[:,3:]*normal[:,None]).sum(-1)[:,[0,1,1,2]].reshape(g.shape)
        val,q=np.linalg.eigh(g);Q=(q/np.sqrt(val)[:,None,:])@q.swapaxes(-1,-2)
        f,_,_,m,_=self.params(s);scale=np.stack([1/m,np.full(self.n,1/f)],-1)
        err=float(np.max(abs(np.linalg.eigvalsh(g*scale[:,:,None]*scale[:,None,:]-np.eye(2)))))
        return W,err,float(np.max(abs(np.linalg.eigvalsh(Q@B@Q)))),z,planar
def go(amp,phase,k,steps,out):
    # Three independent angular band limits. Store the last actually reached state on every branch.
    eng=Ring(k,4*k+8);X=eng.initial(amp,phase)-eng.initial(0.,0.);s0=F.L/2;s=s0
    ends=np.unique(np.r_[np.linspace(s0,F.L,99),F.L+np.linspace(0,F.LC-.045,45),F.L+F.LC-np.geomspace(.045,.0008,24)])
    keep=[];data=[];reason='reached_last_regular_polar_circle';trial=None
    try:
        for target in ends:
            while target-s>1e-11:
                h=min(steps,(target-s),.025*max(.02,F.L+F.LC-s))
                k1=eng.relative(s,X);k2=eng.relative(s+h/2,X+h*k1/2);k3=eng.relative(s+h/2,X+h*k2/2);k4=eng.relative(s+h,X+h*k3)
                X+=h*(k1+2*k2+2*k3+k4)/6;s+=h
            W,err,curv,z,planarity=eng.physical(s,X);keep.append(W);data.append((s,err,curv,z,planarity))
            if not np.isfinite(err) or err>.15 or curv>12:raise Stop(('resolved_field_violation',s,err,curv))
    except Stop as exc:reason=str(exc)
    d=np.asarray(data);ww=np.asarray(keep)
    if len(d):
        np.savez_compressed(out/f'periodic-binormal-amp-{amp}-phase-{phase}-k-{k}.npz',s=d[:,0],checks=d[:,1:],W=ww,u=eng.u)
        row=dict(amplitude=amp,time_phase=phase,k=k,step=steps,rows=len(d),last_s=float(d[-1,0]),outer_full=float(F.L+F.LC),max_gram=float(d[:,1].max()),max_curv=float(d[:,2].max()),smallest_radicand=float(d[:,3].min()),last_center=ww[-1,:,0,:].mean(0).tolist(),reason=reason)
    else:row=dict(amplitude=amp,time_phase=phase,k=k,reason=reason)
    print('actual-periodic-curve-flow',json.dumps(row),flush=True);return row
def genuine_pole(r,u,a,phase):
    R=F.RC;h=r/R;v=u+phase;la=np.arctan2(np.sin(h)*np.cos(v),np.cos(h));beta=np.arcsin(np.sin(h)*np.sin(v));phi=R/a*la
    node,weight=np.polynomial.legendre.leggauss(32);node=(node+1)/2;weight=weight/2
    z=R*beta*(np.sqrt(1-(a/R*np.sin(beta[:,None]*node))**2)@weight)
    x=-a*np.cos(beta)*np.sin(phi);y=z;zz=a*np.cos(beta)*np.cos(phi)-a
    c=np.cos(phase);s=np.sin(phase);pole=F.marks(0)[1]
    return np.stack([c*x-s*y,s*x+c*y,zz],-1)+pole
def back(a,phase,k,steps,out):
    eng=Ring(k,4*k+8);rr=.60;start=F.L+F.LC-rr;s=start
    X=eng.d(genuine_pole(rr,eng.u,a,phase),0)-eng.base(s)[0];X=X*0 if a==F.RC else X;ends=np.unique(np.r_[np.linspace(F.L/2,F.L,99),np.linspace(F.L,start,39)])[::-1]
    keep=[];data=[];reason='reached_material_middle';plane=None;outer=None
    try:
        for dest in ends:
            while s-dest>1e-11:
                h=-min(steps,s-dest);k1=eng.relative(s,X);k2=eng.relative(s+h/2,X+h*k1/2);k3=eng.relative(s+h/2,X+h*k2/2);k4=eng.relative(s+h,X+h*k3)
                X+=h*(k1+2*k2+2*k3+k4)/6;s+=h
            W,err,curv,z,off=eng.physical(s,X);data.append((s,err,curv,z,off));keep.append(W)
            if not np.isfinite(err) or err>.15 or curv>12:raise Stop(('resolved_field_violation',s,err,curv))
        actual=W[:,0];xc=actual-actual.mean(0);val,V=np.linalg.eigh(xc.T@xc/len(X));n=V[:,0];m=eng.params(s)[3];ax=W[:,1]/m[:,None]
        plane=dict(rms=float(np.sqrt(max(0,val[0]))),max_off=float(np.max(abs(xc@n))),binormal_spread=float(np.max(np.sqrt(np.maximum(0,1-(ax@n)**2)))),plane_normal=n.tolist(),middle_center=actual.mean(0).tolist(),
                   reflected_pole_separation=float(2*abs((F.marks(0)[1]-actual.mean(0))@n)))
    except Stop as exc:reason=str(exc)
    d=np.asarray(data)
    if len(d):
        np.savez_compressed(out/f'from-the-exact-spherical-pole-a-{a}-phase-{phase}-k-{k}.npz',s=d[:,0],checks=d[:,1:],W=np.array(keep),u=eng.u,a=a,angle=phase)
    row=dict(a=a,time_phase=phase,k=k,step=steps,rows=len(d),last_s=float(d[-1,0]) if len(d) else None,middle=F.L/2,max_gram=float(d[:,1].max()) if len(d) else None,max_curv=float(d[:,2].max()) if len(d) else None,reason=reason,plane=plane)
    print('genuine-pole-to-middle',json.dumps(row),flush=True);return row
def main():
    o=Path('flow_result');o.mkdir(exist_ok=True);rows=[]
    for amp,phase in [(0.,0.),(.01,0.),(.035,0.),(.075,.42),(.12,.8)]:
        for k,dt in [(8,.009),(12,.006),(18,.004)]:rows.append(go(amp,phase,k,dt,o))
    for ratio,phase in [(1.,0.),(.99,0.),(1.01,0.),(.975,.45),(1.025,.8)]:
        for k,dt in [(8,.009),(12,.006),(18,.004)]:rows.append(back(F.RC*ratio,phase,k,dt,o))
    (o/'complete-curve-flow-outcomes.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':main()
