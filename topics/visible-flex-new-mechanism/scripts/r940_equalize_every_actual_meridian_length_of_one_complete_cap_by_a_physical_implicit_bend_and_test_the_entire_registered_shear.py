"""Give the true cap meridians a single length by an implicit physical deformation on each angle."""
from pathlib import Path
import json,time
import numpy as np
import r940_move_the_actual_closed_cap_with_its_two_complete_axial_lengths_and_both_curvature_certified_radial_metric_profiles as old
base,fresh,cap=old.base,old.fresh,old.base.cap
OUT="one-world-cap-with-implicit-common-physical-length-at-every-angle"


def dot(x,y):return np.einsum("...c,...c->...",x,y)
def norm(v):return np.linalg.norm(v,axis=-1)
def scale(x,v):return x[...,None]*v

def samples(w,x,s,n):
    if 2048%n:raise ValueError("angle grid must exactly divide 2048")
    return np.concatenate([w.true_world(s[k:k+4],n,x) for k in range(0,len(s),4)])

def bumps(s,D,wide):
    ctr=D*np.array([.17,.33,.50,.67,.83]);width=np.minimum(np.minimum(ctr,D-ctr)*.90,wide*D)
    y=(s[:,None]-ctr[None,:])/width[None,:];z=np.maximum(0.,1-y*y)
    return np.stack((z**5,-10*y*z**4/width,(-10*z**4+80*y*y*z**3)/width**2),axis=1)

class Fibers:
    def __init__(self,p,w,x,n,order,breaks):
        self.n=n;self.u=2*np.pi*np.arange(n)/n;self.D=p.D
        a,b=breaks[:-1],breaks[1:];g,h=np.polynomial.legendre.leggauss(order)
        self.s=((a+b)[:,None]/2+(b-a)[:,None]*g[None,:]/2).ravel()
        self.q=((b-a)[:,None]*h[None,:]/2).ravel();self.block=order
        self.X=samples(w,x,self.s,n);self.edge=samples(w,x,breaks,n)
        self.base=self.q@norm(self.X[:,:,1]);self.breaks=breaks
    def gradient(self,wide,maxmode):
        b=bumps(self.s,self.D,wide)
        T=scale(1/norm(self.X[:,:,1]),self.X[:,:,1])
        vec=np.einsum("s,si,suc->iuc",self.q,b[:,1],T)
        c=np.fft.rfft(vec,axis=1)/self.n;c[:,1:]*=2
        c=c[:,:maxmode+1]
        # Enforce the two exact spatial reflection symmetries. Harmonics of the x, y, z components
        # are respectively odd cosines, even cosines and odd sines.
        k=np.arange(c.shape[1])
        c[:,:,0]=c[:,:,0].real*(k%2);c[:,:,1]=c[:,:,1].real*(1-k%2)
        c[:,:,2]=1j*c[:,:,2].imag*(k%2)
        return c
    def field(self,s,wide,c):
        b=bumps(s,self.D,wide);k=np.arange(c.shape[1]);e=np.exp(1j*self.u[:,None]*k)
        a=[np.einsum("uf,ifc->iuc",e*(1j*k)**d,c).real for d in range(3)]
        return np.stack([np.einsum("si,iuc->suc",b[:,i],a[j]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=2)
    def response(self,X,V,a):
        A=a[None,:,None,None];return X+A*V
    def solve(self,V,L):
        F=self.X[:,:,1];v=V[:,:,1]
        def val(a):
            Z=F+a[None,:,None]*v;speed=norm(Z)
            if speed.min()<1.e-10:raise ArithmeticError("singular sampled radial tangent")
            return self.q@speed,self.q@(dot(Z,v)/speed)
        z=np.zeros(self.n);ell,d=val(z)
        if d.min()<=0:return None,dict(minimum_initial_length_derivative=float(d.min()))
        # Locate the right (increasing) branch of the convex length on each meridian.
        lo=z.copy();hi=z.copy();ll=ell.copy();hh=ell.copy();step=.09
        for _ in range(46):
            need=ll>L
            if np.any(need):
                q=lo-step;valq,der=val(q)
                # When this crosses the minimum, find its root before judging the trial length.
                crosses=need&(der<0)
                if crosses.any():
                    a=q.copy();b=lo.copy()
                    for j in range(24):
                        h=(a+b)*.5;_,dv=val(h);a=np.where(dv<0,h,a);b=np.where(dv<0,b,h)
                    q=np.where(crosses,(a+b)*.5,q);valq,_=val(q)
                lo=np.where(need,q,lo);ll=np.where(need,valq,ll)
                if np.any(crosses&(ll>L+5e-10)):return None,dict(largest_minimum=float(ll[crosses].max()))
            need=hh<L
            if np.any(need):
                q=hi+step;valq,_=val(q);hi=np.where(need,q,hi);hh=np.where(need,valq,hh)
            if np.max(ll-L)<1.e-10 and np.max(L-hh)<1.e-10:break
            step*=1.32
        else:return None,dict(unbracketed=True)
        for i in range(40):
            a=(lo+hi)*.5;ell,d=val(a);lo=np.where(ell<L,a,lo);hi=np.where(ell<L,hi,a)
        a=(lo+hi)*.5;v0,da=val(a)
        return a,dict(length_defect=float(np.max(abs(v0-L))),minimum_root_derivative=float(da.min()),maximum_amplitude=float(abs(a).max()))

    def jets(self,V,Ve,L,a):
        Y=self.response(self.X,V,a);E=self.response(self.edge,Ve,a)
        speed=norm(Y[:,:,1]);T=scale(1/speed,Y[:,:,1]);Tend=scale(1/norm(E[:,:,1]),E[:,:,1])
        Qa=V[:,:,1];Qt=Y[:,:,4];Ta=scale(1/speed,Qa-scale(dot(T,Qa),T));Tt=scale(1/speed,Qt-scale(dot(T,Qt),T))
        Ts=scale(1/speed,Y[:,:,3]-scale(dot(T,Y[:,:,3]),T))
        La=self.q@dot(T,Qa);Lt=self.q@dot(T,Qt)
        if min(La)<1.e-8:raise ArithmeticError("implicit branch lost regularity")
        Ltt=self.q@(dot(Tt,Qt)-dot(Ts,Y[:,:,5]))+dot(Tend[-1],E[-1,:,5])-dot(Tend[0],E[0,:,5])
        Lat=self.q@(dot(Ta,Qt)+dot(T,V[:,:,4]));Laa=self.q@dot(Ta,Qa)
        a1=-Lt/La;a2=-(Ltt+2*Lat*a1+Laa*a1**2)/La
        def lift(F,B):
            A=F.copy()
            A[:,:,2]+=a1[None,:,None]*B[:,:,0];A[:,:,4]+=a1[None,:,None]*B[:,:,1]
            A[:,:,5]+=2*a1[None,:,None]*B[:,:,2]+a2[None,:,None]*B[:,:,0]
            return A
        W=lift(Y,V);Z=lift(E,Ve)
        speed=norm(W[:,:,1]);T=scale(1/speed,W[:,:,1]);dv=dot(T,W[:,:,4])
        def prim(f):
            c=np.cumsum((self.q[:,None]*f).reshape(-1,self.block,self.n).sum(axis=1),axis=0)
            return np.vstack((np.zeros(self.n),c))
        ell=prim(speed);ellt=prim(dv)
        T=scale(1/norm(Z[:,:,1]),Z[:,:,1]);Q=dot(T,Z[:,:,2])-ellt
        J=norm(np.cross(T,Z[:,:,2]));D=np.hypot(Q,J)
        shear=abs(Q[:-1])/np.maximum(D[:-1],1.e-100)
        cs=np.linspace(.003*L,.997*L,151);defect=0.;tuple_at=None
        Jc=np.column_stack([np.interp(cs,ell[:,j],J[:,j]) for j in range(self.n)])
        Qc=np.column_stack([np.interp(cs,ell[:,j],Q[:,j]) for j in range(self.n)])
        for h in range(len(cs)):
            B=Qc[h]**2+Jc[h]**2;aa,bb=1.e-10,.999999999
            for _ in range(31):
                ep=(aa+bb)*.5
                lower=np.max((B+Qc[h]**2/ep)/(1+ep));upper=np.min((B-Qc[h]**2/ep)/(1-ep))
                if lower<=upper:bb=ep
                else:aa=ep
            if bb>defect:defect=bb;tuple_at=float(cs[h])
        return Z,W,a1,a2,dict(length=float(L),computed_angular_length_spread=float(np.ptp(ell[-1])),
            minimum_radial_speed=float(norm(W[:,:,1]).min()),minimum_transverse_over_polar=float(np.min(J[:-1]/(L-ell[:-1]))),
            maximum_shear_ratio=float(shear.max()),sampled_radial_tensor_error=float(defect),critical_common_length=tuple_at,
            amplitude_first=float(abs(a1).max()),amplitude_second=float(abs(a2).max()))

def geometry(p,w,x,H,Z,s,include_feet):
    n=Z.shape[1];ss=s[:-1];W=Z[:-1]
    sh=cap.shell(W,np.zeros((len(ss),2)),ss,p.total)
    ssf=np.repeat(ss,n);uf=np.tile(2*np.pi*np.arange(n)/n,len(ss));_,rel=base.physical_spectrum(sh,H.frame(ssf,uf))
    q={"focal":float(1.01*abs(sh["k"]).max()),"diameter":float(max(2*norm(Z[:,:,0]).max(),2*norm(p.front[1][...,11:14]).max())),
       "fixed_chart_absolute_log":float(abs(rel).max())}
    if include_feet:
        tip=float(Z[-1,0,0,1]);cl=cap.cloud(sh,W,p.total,ss,p.front[1],np.arange(n)*(2048//n),max(1,len(ss)//40),max(1,n//64),tip)
        f=cap.rolling(cl,24);q.update(ordinary=float(f[0][0][0]),opposite=float(f[1][0][0]))
    return q

def main():
    t0=time.perf_counter();p,_=base.registered.restore();H=old.radial.FullMetric(p)
    [ck]=list(Path("profiles34").rglob(old.OUT+"-checkpoint.npz"))
    with np.load(ck) as f:
        x=f["world"];H.coeff=f["circumference"];H.v=f["speed_multiplier"]
        w=fresh.ContactWorld(p,f["old_centers"],f["contacts"])
    [trial]=list(Path("meridian-trial").rglob("*of-cap-34.json"));history=json.loads(trial.read_text())
    print("PRIOR BROAD DIRECTIONS",[(q["direction"],q["trials"][:1],q["trials"][-1:]) for q in history["history"]],flush=True)
    knots=np.unique(np.r_[0.,p.d.nodes[(p.d.nodes>0)&(p.d.nodes<p.D)],p.D,p.total])
    breaks=np.unique(np.r_[knots,np.linspace(0,p.D,79),p.D+.52*(p.total-p.D)])
    grid=Fibers(p,w,x,64,4,breaks)
    rec=dict(physical_parent=48311191039,base_range=[float(grid.base.min()),float(grid.base.max())],trials=[],complete=False)
    best=None
    for width in (.25,.38,.53):
        coeff=grid.gradient(width,10);V=grid.field(grid.s,width,coeff);Ve=grid.field(breaks,width,coeff)
        for L in (5.99,6.08,6.16,6.24,6.35,6.50):
            a,info=grid.solve(V,L);row=dict(width=width,requested=L,root=info);rec["trials"].append(row)
            if a is None:continue
            Z,W,a1,a2,stats=grid.jets(V,Ve,L,a)
            geom=geometry(p,w,x,H,Z,breaks,False);row.update(movie=stats,geometry=geom)
            score=max(geom["focal"]/.998,geom["diameter"]/10.09,1+stats["sampled_radial_tensor_error"])
            if best is None or score<best[0]:best=(score,width,L,coeff,info)
    if best is not None:
        _,width,L,c,_=best
        held=Fibers(p,w,x,256,7,breaks)
        V=held.field(held.s,width,c);Ve=held.field(breaks,width,c);a,info=held.solve(V,L)
        if a is not None:
            Z,W,a1,a2,stats=held.jets(V,Ve,L,a);geom=geometry(p,w,x,H,Z,breaks,True)
            rec["held"]=dict(width=width,root=info,movie=stats,geometry=geom)
            np.savez_compressed(OUT+".npz",common_length=L,width=width,coefficients=c,angle=held.u,
                                amplitude=a,first=a1,second=a2,boundary_position=Z[0],pole=Z[-1])
        else:rec["held_branch_gap"]=info
    rec.update(complete=True,seconds=time.perf_counter()-t0);Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
    print("COMPLETE ALL ANGLES PHYSICAL LENGTH",json.dumps(rec),flush=True)
if __name__=="__main__":main()
