"""Choose real Cartesian cap shapes using the entire first three boundary flux vectors and a free radial tensor."""
from pathlib import Path
import json
import time
import numpy as np
from numpy.polynomial import Polynomial, Chebyshev
from scipy.optimize import linprog
import r940_repair_the_actual_five_world_step_harmonic_cap_at_the_independent_focal_stations_before_releasing_its_whole_gram_again as repair

old=repair.old
OUT="actual-physical-gamma20-new-polynomial-world-multiple-boundary-flux-and-metric"

class Half:
    def __init__(self,world,x):
        self.world=world
        self.x=x
        self.s=world.C.s
        self.S=world.S

    def field(self,s,u):
        values=self.world.C.field(s,u).copy()
        for start in range(0,len(s),1200):
            sl=slice(start,start+1200)
            values[sl]+=np.einsum("nijc,c->nij",self.world.fields(s[sl],u[sl]),self.x)
        return values

class DiskPolynomials:
    """One Cartesian polynomial for every mode, regular at the pole and fixed to second order at the seam."""
    def __init__(self,cap):
        self.C=cap
        self.S=cap.S
        self.labels=[]
        self.poly=[]
        t=Polynomial([0,1])
        grid=np.linspace(0.,1.,151)
        for axis in (0,1,2):
            for m in ((0,2,4,6) if axis==1 else (1,3,5,7)):
                for band in range(4):
                    cheb=Chebyshev.basis(band).convert(kind=Polynomial)
                    p=(1-t*t)**3*t**m*cheb(2*t*t-1)
                    norm=max(max(abs(p(grid))),max(abs(p.deriv()(grid)))/self.S*.36,
                             max(abs(p.deriv(2)(grid)))/self.S**2*.12,.012*m*m*max(abs(p(grid))))
                    p=p/norm
                    self.labels.append((axis,m,band,float(norm)))
                    self.poly.append((p,-p.deriv()/self.S,p.deriv(2)/self.S**2))
        self.n=len(self.labels)

    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        t=1-s/self.S
        out=np.zeros((len(t),len(orders),3,self.n))
        for k,((axis,m,band,norm),ps) in enumerate(zip(self.labels,self.poly)):
            cs=np.cos(m*u);sn=np.sin(m*u)
            theta=(sn,m*cs,-m*m*sn) if axis==2 else (cs,-m*sn,-m*m*cs)
            radial=[p(t) for p in ps]
            for j,order in enumerate(orders):
                a,b=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[order]
                out[:,j,axis,k]=radial[a]*theta[b]
        return out

    def pole(self,x):
        """Actual Cartesian pole jets. Old half-reference is exactly planar near the pole."""
        cb=self.C.world.C
        e=float(cb.flat)*self.S
        tx=e;tz=e;pxx=0.;pzz=0.
        for k,((axis,m,_,_),ps) in enumerate(zip(self.labels,self.poly)):
            p=ps[0]
            if axis==0 and m==1:tx+=x[k]*p.deriv()(0)
            if axis==2 and m==1:tz+=x[k]*p.deriv()(0)
            if axis==1 and m in (0,2):
                pxx+=x[k]*p.deriv(2)(0)
                pzz+=x[k]*p.deriv(2)(0)*(1 if m==0 else -1)
        return dict(pole_immersion=float(min(tx,tz)),pole_focal=float(1.01*max(abs(pxx)/tx**2,abs(pzz)/tz**2)))

class WorldGeometry(old.Geometry):
    def __init__(self,w,shoulder,n):
        super().__init__(w,shoulder,n)
        cut=w.C.s[-1]
        r=np.linspace(cut,w.S,39,endpoint=False)[1:]
        s=np.repeat(r,n);u=np.tile(np.arange(n)*2*np.pi/n,len(r))
        for i,j,di,dj in ((198,48,3.5/16,1.5/8),(198,79,2.5/16,.5/8)):
            a=w.C.s[i]+di*(w.C.s[i+1]-w.C.s[i])
            b=2*np.pi*(j+dj)/256
            s=np.r_[s,[a]*4];u=np.r_[u,b,-b,np.pi-b,np.pi+b]
        offset=len(self.ss)
        self.ss=np.r_[self.ss,s];self.uu=np.r_[self.uu,u]
        self.X=np.concatenate((self.X,w.C.field(s,u)))
        self.raw_indices=np.arange(len(self.ss))
        self.coarse=np.r_[self.coarse,offset+np.arange(0,len(s),max(1,n//8))]

    def values(self,x):
        report=super().values(x);report.update(self.W.pole(x))
        report["focal"]=max(report["focal"],report["pole_focal"])
        k=self.current[3]
        ind=int(np.argmax(np.max(abs(k),axis=1)))
        report["worst_focal_s_u"]=[float(self.ss[ind]),float(self.uu[ind])]
        return report

class BoundaryResponse:
    def __init__(self,d):
        self.d=d;P,G,I,mass,self.factor=d.state[:5]
        self.A=mass[:,None,None]*I
        self.target=[];self.norm=[];self.degree=(1,2,3)
        th=2*np.pi*np.arange(d.nu)/d.nu;h=2*np.pi/d.nu
        W=np.zeros((len(d.t),2*len(self.degree)))
        for k,m in enumerate(self.degree):
            trace=np.column_stack((np.cos(m*th),np.sin(m*th)))
            W[d.free:,2*k:2*k+2]=trace
            self.target.append(np.sin(m*h)*trace)
            self.norm.extend([m*h,m*h])
        self.target=np.column_stack(self.target);self.norm=np.array(self.norm)
        def gradient(Y):return np.einsum("nab,nac->nbc",d.basis,Y[d.T])
        rhs=self.scatter(self.A,gradient(W))
        W[:d.free]=self.factor.solve(-rhs[:d.free]);self.dw=gradient(W)
        self.flux=self.scatter(self.A,self.dw)[d.free:]
        self.err=(self.flux-self.target)/self.norm

    def scatter(self,A,grad):
        d=self.d
        b=d.mass[:,None,None]*np.einsum("nai,nij,njk->nak",d.basis,A,grad)
        result=np.zeros((len(d.t),grad.shape[-1]))
        np.add.at(result,d.T.ravel(),b.reshape(-1,grad.shape[-1]))
        return result

    def derivative(self,index):
        d=self.d;P,G,I,mass=d.state[:4]
        dp=d.dP[:,:,:,index];dg=2*old.herm(dp@P.swapaxes(-1,-2))
        da=mass[:,None,None]*(I*(old.tr(I@dg)/2)[:,None,None]-I@dg@I)
        load=self.scatter(da,self.dw)
        y=np.zeros_like(load);y[:d.free]=self.factor.solve(-load[:d.free])
        dy=np.einsum("nab,nac->nbc",d.basis,y[d.T])
        return (load[d.free:]+self.scatter(self.A,dy)[d.free:])/self.norm

    def price(self):
        return dict(peak=float(np.max(abs(self.err))),rms=float(np.sqrt(np.mean(self.err**2))),
            degree_peak=[float(np.max(abs(self.err[:,2*j:2*j+2]))) for j in range(len(self.degree))])

def direction(d,b,g,x,h):
    k=d.world.n;m=d.rad.n;Jb=np.stack([b.derivative(i).ravel() for i in range(k)],axis=1)
    r=d.residual(h);val,Q=np.linalg.eigh(r);n=len(val)
    indices=np.unique(np.r_[np.argsort(np.max(abs(val),axis=1))[-1250:],np.arange(0,n,max(1,n//1900))])
    idx=np.tile(indices,4)
    e=np.concatenate((Q[indices,:,0],Q[indices,:,1],np.tile([2**-.5,2**-.5],(len(indices),1)),
                     np.tile([2**-.5,-2**-.5],(len(indices),1))))
    v=np.einsum("ni,nij,nj->n",e,r[idx],e)
    Jg=np.stack([np.einsum("ni,nij,nj->n",e,d.derivatives(i,h)[idx],e) for i in range(k)],axis=1)
    Jg=np.c_[Jg,-d.rad.b(d.state[10][idx])]
    a,bb=g.linear();ha,hb=old.radconstraint(d.rad,h)
    def block(cols,rad,flux,metric):
        return np.c_[cols,rad,flux*np.ones(len(cols)),metric*np.ones(len(cols))]
    Z=np.zeros((len(Jb),m));R=b.err.ravel()
    rows=np.vstack((block(Jb,Z,-1,0),block(-Jb,Z,-1,0),
        np.c_[Jg,np.zeros(len(Jg)),-np.ones(len(Jg))],np.c_[-Jg,np.zeros(len(Jg)),-np.ones(len(Jg))],
        block(a,np.zeros((len(a),m)),0,0),block(np.zeros((len(ha),k)),ha,0,0)))
    rhs=np.r_[-R,R,-v,v,bb,hb]
    scale=np.r_[np.max(abs(R)),np.max(abs(val))]
    obj=np.r_[np.zeros(k+m),.63/max(scale[0],1e-5),.37/max(scale[1],1e-5)]
    res=linprog(obj,A_ub=rows,b_ub=rhs,bounds=[(-.095,.095)]*k+[(-.18,.18)]*m+[(0,None),(0,1.008*scale[1])],method="highs")
    if not res.success:return None,res.message
    return (res.x[:k],res.x[k:k+m],res.x[-2:]),res.message

def main():
    start=time.perf_counter();base,sh,rad=old.load_world()
    [f]=list(Path("actual-eight").rglob(repair.OUT+".npz"))
    with np.load(f) as z:q=z["world"]*.5;cent=z["centers"];h=z["radial"].copy()
    w=DiskPolynomials(Half(repair.Augmented(base,cent),q));x=np.zeros(w.n)
    d=old.Disk(w,rad,44,80);held=old.Disk(w,rad,71,132);geom=WorldGeometry(w,sh,162)
    d.solve(x);h=old.optimize_rad(d,h)
    def price(mesh,X,H):
        info=mesh.solve(X);return dict(chart=info,metric=old.evaluation(mesh,H),flux=BoundaryResponse(mesh).price())
    initial=price(held,x,h);before=price(d,x,h);ge=geom.values(x);ge["balls"]=geom.balls()
    print("TRUE HALF WORLD WITH THREE BOUNDARY FLUXES",json.dumps(dict(fit=before,held=initial,geometry=ge)),flush=True)
    vec=np.random.default_rng(6403).normal(size=w.n);vec/=np.linalg.norm(vec);eps=2.e-6
    b=BoundaryResponse(d);ana=sum(z*b.derivative(i) for i,z in enumerate(vec))
    d.solve(x+eps*vec);plus=BoundaryResponse(d).err;d.solve(x-eps*vec);minus=BoundaryResponse(d).err
    fd=float(np.max(abs((plus-minus)/(2*eps)-ana)));hist=[]
    for it in range(7):
        before=price(d,x,h);prior=price(held,x,h);g0=geom.values(x)
        y,msg=direction(d,BoundaryResponse(d),geom,x,h);trials=[]
        if y is None:
            hist.append(dict(iteration=it,status=msg,accepted=False));break
        dx,dh,pred=y;accepted=False
        for j in range(11):
            a=2.**-j;X=x+a*dx;H=h+a*dh;fr=price(d,X,H);hr=price(held,X,H)
            def cost(res,ref):
                return .63*res["flux"]["peak"]/ref["flux"]["peak"]+.37*res["metric"]["log_peak"]/ref["metric"]["log_peak"]
            values=geom.values(X)
            ok=(cost(fr,before)<1-1e-6 and cost(hr,prior)<1-1e-6 and
                hr["metric"]["log_peak"]<=1.009*prior["metric"]["log_peak"] and hr["flux"]["peak"]<=1.002*prior["flux"]["peak"] and
                values["focal"]<.9997 and values["centered_diameter"]<10.095 and values["pole_immersion"]>0 and
                min(fr["chart"]["minimum_chart_det"],hr["chart"]["minimum_chart_det"])>0)
            if ok:
                values["balls"]=geom.balls();ok=max(values["balls"])<1
            trials.append(dict(alpha=a,geometry=values,fit_cost=cost(fr,before),held_cost=cost(hr,prior),
                               flux=hr["flux"],metric=hr["metric"]["log_peak"],accepted=bool(ok)))
            if ok:x,h=X,H;accepted=True;break
        hist.append(dict(iteration=it,accepted=accepted,predicted=pred.tolist(),trials=trials))
        print("ACTUAL DISK POLYNOMIALS AND WHOLE RIM FLUX STEP",json.dumps(hist[-1]),flush=True)
        if not accepted:break
    final=price(held,x,h);fine=old.Disk(w,rad,96,180);check=price(fine,x,h)
    saved=fine.state[12].copy();gg=WorldGeometry(w,sh,239);geo=gg.values(x);geo["balls"]=gg.balls()
    report=dict(complete=True,parent=48324299863,parent_amplitude="1/2",controls=w.n,radial_controls=rad.n,
        finite_difference_max=fd,initial=initial,final=final,independent=check,geometry=geo,history=hist,seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",coefficients=x,radial=h,labels=np.array(w.labels),base_parent=q,base_centers=cent,
                        harmonic=fine.state[11],registered=saved,tri=fine.T,material_t=fine.t,material_u=fine.theta)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("COMPLETE MULTIFREQUENCY HARMONIC RESPONSE OF A CHANGED PHYSICAL CAP",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
