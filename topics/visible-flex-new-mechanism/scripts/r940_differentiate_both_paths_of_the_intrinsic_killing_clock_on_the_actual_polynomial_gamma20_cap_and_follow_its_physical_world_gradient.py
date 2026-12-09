"""Propagate the specified rim clock on each physical cap, differentiate both routes, and move the surface itself."""
from pathlib import Path
import numpy as np
import json
import time
from scipy.optimize import linprog
import r940_move_the_full_broader_cap_by_boundary_clamped_cartesian_disk_polynomials_and_match_its_first_three_boundary_fluxes_and_whole_radial_gram as parent

old=parent.old
repair=parent.repair
OUT="actual-seven-step-polynomial-cap-and-its-two-path-killing-response"

class AugmentedWorld(repair.Augmented):
    def pole(self,x):
        return self.base.pole(x[:self.base.n])

def inner(a,b):
    return np.sum(a*b,axis=-1)

def coefficients(v,axis,at_rim=False):
    # Same four physical Killing coefficients as the static diagnostic 3f484d92; bilinear
    # products also give analytic complex-step directional derivatives of each real coefficient.
    fs,fu,fss,fsu,fuu=np.moveaxis(v[...,1:6,:],-2,0)
    a=np.sqrt(inner(fs,fs))
    normal=np.cross(fs,fu)
    square=inner(normal,normal)
    n=normal/np.sqrt(square)[...,None]
    e=fs/a[...,None];f=np.cross(n,e)
    if at_rim:
        b=inner(fu,e);c=inner(fu,f)
        return np.stack((b,c,(b*inner(fuu,f)-c*inner(fuu,e))/(b*b+c*c)),axis=-1)
    t=(fs,fu)[axis];mixed=(fss,fsu)[axis]
    K=(inner(fss,n)*inner(fuu,n)-inner(fsu,n)**2)/square
    return np.stack((inner(t,e),inner(t,f),inner(mixed,f)/a,K),axis=-1)

def matrix(c):
    a,b,w,K=np.moveaxis(c,-1,0)
    out=np.zeros(c.shape[:-1]+(3,3),dtype=c.dtype)
    out[...,0,1]=w;out[...,0,2]=-b
    out[...,1,0]=-w;out[...,1,2]=a
    out[...,2,0]=K*b;out[...,2,1]=-K*a
    return out

def mv(a,x):return np.einsum("...ij,...j->...i",a,x)
def maps(c,h):
    L=matrix(c);I=np.eye(3);inv=np.linalg.inv(I-h*.5*L)
    return inv@(I+h*.5*L),inv

class Clock:
    def __init__(self,w,rad,nr,nu,keep_columns):
        self.nr=nr;self.nu=nu;self.w=w;self.rad=rad;self.h=w.S/nr;self.a=2*np.pi/nu
        angles=np.arange(nu)*self.a
        self.groups=[]
        stations=[(np.zeros(nu),angles,np.array([nu])),
                  (np.repeat((np.arange(nr)+.5)*self.h,nu),np.tile(angles,nr),np.array([nr,nu])),
                  (np.repeat(np.arange(1,nr)*self.h,nu),np.tile(angles+self.a/2,nr-1),np.array([nr-1,nu]))]
        for s,u,shape in stations:
            base=np.concatenate([w.C.field(s[j:j+1000],u[j:j+1000]) for j in range(0,len(s),1000)])
            fields=None
            if keep_columns:fields=np.concatenate([w.fields(s[j:j+600],u[j:j+600]) for j in range(0,len(s),600)])
            self.groups.append((s,u,tuple(shape),base,fields))
        self.weights=np.array([1/rad.c,1/rad.c,1.])

    def evaluate(self,x):
        self.current=[];cs=[]
        for k,(s,u,shape,base,B) in enumerate(self.groups):
            v=base.copy()
            for j in range(0,len(s),650):
                ss=slice(j,j+650)
                b=B[ss] if B is not None else self.w.fields(s[ss],u[ss])
                v[ss]+=np.einsum("nabc,c->nab",b,x)
            self.current.append(v)
            cs.append(coefficients(v,0 if k==1 else 1,k==0).reshape(shape+((-1),)))
        z0,cr,cu=cs
        self.Tr,self.Ir=maps(cr,self.h);self.Tu,self.Iu=maps(cu,self.a)
        self.z=np.empty((self.nr+1,self.nu,3));self.z[0]=z0
        for j in range(self.nr):self.z[j+1]=mv(self.Tr[j],self.z[j])
        v=self.z[1:-1];self.pred=mv(self.Tu,v)
        self.loop=(np.roll(v,-1,axis=1)-self.pred)*self.weights/self.a
        self.pole=(self.z[-1]-[0,0,-1])*self.weights
        return np.r_[self.loop.ravel(),self.pole.ravel()]

    def derivative(self,i):
        eps=1.e-23
        B0=self.groups[0][4][:,:,:,i]
        dz0=coefficients(self.current[0]+1j*eps*B0,1,True).imag/eps
        D=[]
        for k,axis in ((1,0),(2,1)):
            _,_,shape,_,b=self.groups[k]
            v=self.current[k]+1j*eps*b[:,:,:,i]
            D.append(matrix(coefficients(v,axis)).imag.reshape(shape+(3,3))/eps)
        R,A=D
        z=self.z;dz=np.empty_like(z);dz[0]=dz0
        for j in range(self.nr):
            dz[j+1]=mv(self.Tr[j],dz[j])+.5*self.h*mv(self.Ir[j],mv(R[j],z[j]+z[j+1]))
        u=dz[1:-1]
        pred=mv(self.Tu,u)+.5*self.a*mv(self.Iu,mv(A,z[1:-1]+self.pred))
        dl=(np.roll(u,-1,axis=1)-pred)*self.weights/self.a
        return np.r_[dl.ravel(),(dz[-1]*self.weights).ravel()]

    def report(self):
        return dict(loop_peak=float(np.max(abs(self.loop))),loop_rms=float(np.sqrt(np.mean(self.loop**2))),
                    pole_clock_range=[float(self.z[-1,:,2].min()),float(self.z[-1,:,2].max())],
                    pole_velocity=float(np.max(np.linalg.norm(self.z[-1,:,:2],axis=-1))),
                    pole_peak=float(np.max(abs(self.pole))),rim_speed_range=[float(self.z[0,:,2].min()),float(self.z[0,:,2].max())],
                    peak=float(max(np.max(abs(self.loop)),np.max(abs(self.pole)))))

def geometric_restore(w,gs,d,held,x,h):
    hist=[]
    for it in range(4):
        before=repair.dense_values(gs,x);merit=repair.merit(before)
        if merit<3.e-8:break
        aa=[repair.repair_rows(g,x,.988) for g in gs];a=np.vstack([v[0] for v in aa]);b=np.concatenate([v[1] for v in aa])
        bounds=np.r_[np.full(w.base.n,.0025),np.full(w.n-w.base.n,.18)]
        rows=np.c_[a,-np.ones(len(a))]
        res=linprog(np.r_[np.zeros(w.n),1],A_ub=rows,b_ub=b,bounds=list(zip(-bounds,bounds))+[(0,None)],method="highs")
        if not res.success:hist.append(dict(status=res.message));break
        tt=res.x[-1]
        a2=np.vstack((np.c_[a,np.zeros(len(a))],np.c_[np.eye(w.n),-bounds],np.c_[-np.eye(w.n),-bounds]))
        ref=linprog(np.r_[np.zeros(w.n),1],A_ub=a2,b_ub=np.r_[b+tt+2e-5,np.zeros(2*w.n)],bounds=list(zip(-bounds,bounds))+[(0,1.00001)],method="highs")
        dx=(ref if ref.success else res).x[:w.n];trials=[];accepted=False
        held.solve(x);m0=old.evaluation(held,h)["log_peak"]
        for k in range(9):
            fac=2.**-k;xx=x+fac*dx;ge=repair.dense_values(gs,xx)
            jc=held.solve(xx);met=old.evaluation(held,h)["log_peak"]
            ok=(repair.merit(ge)<merit-2e-7 and max(v["centered_diameter"] for v in ge)<10.10 and
                met<m0+.012 and jc["minimum_chart_det"]>0)
            if ok:
                for g,v in zip(gs,ge):v["balls"]=g.balls()
                ok=max(max(v["balls"]) for v in ge)<1
            trials.append(dict(a=fac,geometry=ge,metric=met,accepted=bool(ok)))
            if ok:x=xx;accepted=True;break
        hist.append(dict(accepted=accepted,trials=trials))
        print("CURRENT SEVEN-WORLD FOCAL REPAIR",json.dumps(hist[-1]),flush=True)
        if not accepted:break
    return x,hist

def direction(cl,d,g,x,h):
    y=cl.evaluate(x);g.values(x);d.solve(x)
    idx=np.unique(np.r_[np.argsort(abs(y))[-1450:],np.arange(0,len(y),max(1,len(y)//1200)),
                      np.arange(len(y)-3*cl.nu,len(y))]);v=y[idx]
    Jc=np.stack([cl.derivative(i)[idx] for i in range(g.W.n)],axis=1)
    res=d.residual(h);val,Q=np.linalg.eigh(res);n=len(val)
    cells=np.unique(np.r_[np.argsort(np.max(abs(val),axis=1))[-800:],np.arange(0,n,max(1,n//1000))])
    idx2=np.tile(cells,2);e=np.concatenate((Q[cells,:,0],Q[cells,:,1]))
    g0=np.einsum("ni,nij,nj->n",e,res[idx2],e)
    Jg=np.stack([np.einsum("ni,nij,nj->n",e,d.derivatives(i,h)[idx2],e) for i in range(g.W.n)],axis=1)
    Jg=np.c_[Jg,-d.rad.b(d.state[10][idx2])]
    a,b=g.linear();ar,br=old.radconstraint(d.rad,h)
    k=g.W.n;nr=d.rad.n;Jc=np.c_[Jc,np.zeros((len(v),nr))]
    rows=np.vstack((np.c_[Jc,-np.ones(len(v)),np.zeros(len(v))],np.c_[-Jc,-np.ones(len(v)),np.zeros(len(v))],
                    np.c_[Jg,np.zeros(len(g0)),-np.ones(len(g0))],np.c_[-Jg,np.zeros(len(g0)),-np.ones(len(g0))],
                    np.c_[a,np.zeros((len(a),nr+2))],np.c_[np.zeros((len(ar),k)),ar,np.zeros((len(ar),2))]))
    term=np.max(abs(y));metric=np.max(abs(val))
    bounds=[(-.06,.06)]*g.W.base.n+[(-.14,.14)]*(k-g.W.base.n)+[(-.11,.11)]*nr+[(0,None),(0,1.006*metric)]
    out=linprog(np.r_[np.zeros(k+nr),.51/max(term,1.e-6),.49/max(metric,1.e-6)],A_ub=rows,b_ub=np.r_[-v,v,-g0,g0,b,br],bounds=bounds,method="highs")
    if not out.success:return None,out.message
    return (out.x[:k],out.x[k:k+nr],out.x[-2:].tolist()),out.message

def main():
    start=time.perf_counter();base,sh,rad=old.load_world()
    [f]=list(Path("polynomial-world").rglob(parent.OUT+".npz"))
    with np.load(f) as z:q=z["base_parent"];cent=z["base_centers"];x0=z["coefficients"];h=z["radial"].copy()
    poly=parent.DiskPolynomials(parent.Half(repair.Augmented(base,cent),q))
    parentgeo=parent.WorldGeometry(poly,sh,239);pargeom=parentgeo.values(x0)
    loc=repair.catalog(poly,parentgeo,x0);del parentgeo
    w=AugmentedWorld(poly,loc);x=np.r_[x0,np.zeros(len(loc))]
    gs=[parent.WorldGeometry(w,sh,n) for n in (162,239)]
    d=old.Disk(w,rad,44,80);held=old.Disk(w,rad,69,128)
    cl=Clock(w,rad,55,56,True);cc=Clock(w,rad,101,104,False)
    before=cc.evaluate(x);initial=cc.report()
    cl.evaluate(x);v=np.random.default_rng(73801).normal(size=w.n);v/=np.linalg.norm(v)
    ana=sum(m*cl.derivative(j) for j,m in enumerate(v));ep=3.e-7
    plus=cl.evaluate(x+ep*v);minus=cl.evaluate(x-ep*v)
    dif=float(np.max(abs(ana-(plus-minus)/(2*ep))))
    cl.evaluate(x);coarse=cl.report()
    x,rep=geometric_restore(w,gs,d,held,x,h)
    def price(X,H):
        cc.evaluate(X);jc=held.solve(X)
        return dict(clock=cc.report(),metric=old.evaluation(held,H),chart=jc,flux=parent.BoundaryResponse(held).price())
    after=price(x,h);hist=[]
    if repair.merit(repair.dense_values(gs,x))<3.e-8:
        for it in range(4):
            oldprice=price(x,h);work,msg=direction(cl,d,gs[1],x,h);trials=[];accepted=False
            if work is None:hist.append(dict(accepted=False,status=msg));break
            dx,dh,pred=work;oldcost=oldprice["clock"]["peak"];oldlog=oldprice["metric"]["log_peak"]
            for k in range(10):
                a=2.**-k;xx=x+a*dx;hh=h+a*dh;gg=repair.dense_values(gs,xx);rr=price(xx,hh)
                cost=.51*rr["clock"]["peak"]/oldcost+.49*rr["metric"]["log_peak"]/oldlog
                ok=(cost<1-1e-6 and rr["metric"]["log_peak"]<1.008*oldlog and rr["clock"]["peak"]<1.004*oldcost and
                    rr["chart"]["minimum_chart_det"]>0 and max(y["focal"] for y in gg)<.9998 and
                    max(y["centered_diameter"] for y in gg)<10.098 and min(y["pole_immersion"] for y in gg)>0)
                if ok:
                    for g,y in zip(gs,gg):y["balls"]=g.balls()
                    ok=max(max(y["balls"]) for y in gg)<1
                trials.append(dict(a=a,cost=cost,geometry=gg,held=rr,accepted=bool(ok)))
                if ok:x,h=xx,hh;accepted=True;break
            hist.append(dict(accepted=accepted,pred=pred,trials=trials))
            print("TRUE WORLD KILLING AND METRIC JOINT",json.dumps(hist[-1]),flush=True)
            if not accepted:break
    check=Clock(w,rad,151,156,False);check.evaluate(x);fine=old.Disk(w,rad,90,168);fc=fine.solve(x)
    dense=parent.WorldGeometry(w,sh,283);g=dense.values(x);g["balls"]=dense.balls()
    report=dict(parent=48330170898,parent_geometry=pargeom,coarse_parent=coarse,independent_parent=initial,
        full_world_clock_derivative_fd=dif,new_local_two_jet_supports=len(loc),repair=rep,after_repair=after,history=hist,
        independent_clock=check.report(),independent_metric=old.evaluation(fine,h),independent_flux=parent.BoundaryResponse(fine).price(),
        independent_chart=fc,geometry=g,seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",world=x,radial=h,centers=loc,physical_polynomials=poly.labels,base_parent=q,base_centers=cent,
                        clock=check.z,angular_return=check.loop,pole=check.pole,material=fine.state[12],tri=fine.T)
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("COMPLETE DIFFERENTIATED TWO-ROUTE CLOCK ON CHANGED GAMMA20 CAP",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
