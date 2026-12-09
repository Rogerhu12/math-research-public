"""Localized world and chart responses at the true spectral feet of the saved native comparison."""
import json,time
from pathlib import Path
import numpy as np
import r940_move_the_actual_complete_killing_cap_with_a_regular_cartesian_material_disk_and_independent_clamped_radial_metric_coefficients as native
prev=native.prev;parent=prev.parent;repair=prev.repair;old=prev.old
OUT="actual-native-radial-cap-with-localized-world-and-material-response"

def reference(w,x,s,u):
    v=w.C.field(s,u).copy()
    for i in range(0,len(s),650):
        sl=slice(i,i+650);v[sl]+=np.einsum("njkc,c->njk",w.fields(s[sl],u[sl]),x)
    return v

def select(ev,x,q,h,n):
    ev.evaluate(x,q,h);P,Q,D,z,A,B,ap,bp,e,S,lam,V=ev.data
    score=np.max(abs(np.log(lam)),axis=1);ans=[]
    candidates=np.argsort(score)[::-1]
    for i in candidates:
        r=ev.r[i];u=ev.u[i];u=np.arctan2(abs(np.sin(u)),abs(np.cos(u)))
        if not (.025<r<.974):continue
        cos=np.cos(u);sin=np.sin(u);v=np.array([cos,sin]);w=np.array([-sin,cos])
        pt=r*v;rad=min(.215,.76*(1-r),.81*r);tang=min(.205,.76*(1-r),.84*r)
        if min(rad,tang)<.028 or any(np.linalg.norm(pt-y[0])<.62*min(rad,tang)+.35*y[2] for y in ans):continue
        C=np.outer(v,v)/rad**2+np.outer(w,w)/tang**2;ans.append((pt,C,rad))
        if len(ans)>=n:break
    return ans

def maskjet(s,u,S,p,C):
    r=1-s/S;t=np.column_stack((np.cos(u),np.sin(u)));v=np.column_stack((-np.sin(u),np.cos(u)))
    z=r[:,None]*t;z1=-t/S;z2=r[:,None]*v
    y=z-p;w=y@C;g=1-np.sum(w*y,axis=1);take=np.flatnonzero(g>0)
    if not len(take):return take,None,None
    g=g[take];cc=w[take];x=z1[take];y=z2[take];tt=t[take];vv=v[take]
    g1=-2*native.dot(cc,x);g2=-2*native.dot(cc,y)
    g11=-2*native.dot(x@C,x);g12=-2*(native.dot(x@C,y)-native.dot(cc,vv)/S)
    g22=-2*(native.dot(y@C,y)-native.dot(cc,r[take,None]*tt))
    g3=g**3;g4=g*g3;g5=g*g4
    vals=(g5,5*g4*g1,5*g4*g2,20*g3*g1**2+5*g4*g11,20*g3*g1*g2+5*g4*g12,20*g3*g2**2+5*g4*g22)
    return take,vals,(z[take],x,y,tt,vv,r[take])

class LocalWorld:
    def __init__(self,w,x,regions):
        self.prev=w;self.base=w.base;self.C=w.C;self.S=w.S;self.fixed=x.copy()
        self.items=[];self.orig=[];self.cache={}
        for pt,C,rad in regions:
            u=np.arctan2(pt[1],pt[0]);s=w.S*(1-np.linalg.norm(pt))
            F=reference(w,x,np.array([s]),np.array([u]))[0];T=F[1:3]
            N=np.cross(T[1],T[0]);N/=np.linalg.norm(N);G=T@T.T;IG=np.linalg.inv(G)
            H=F[3:]@N;II=np.array([[H[0],H[1]],[H[1],H[2]]])
            shape=T.T@IG@II@IG@T
            t=T[0]/np.linalg.norm(T[0]);v=np.cross(N,t)
            matrices=[np.outer(t,t),np.outer(v,v),(np.outer(t,v)+np.outer(v,t))/2,-.6*shape]
            off=[np.zeros(3),np.zeros(3),np.zeros(3),.6*N]
            self.orig.append((pt.tolist(),C.tolist(),F[0].tolist(),[V.tolist() for V in matrices],[n.tolist() for n in off]))
        self.n=w.n+4*len(regions)
        for i,(pt,C,center,mats,offs) in enumerate(self.orig):
            for a,b in ((1,1),(-1,1),(1,-1),(-1,-1)):
                R=np.array([a,b]);H=np.array([a,1,b])
                Ms=np.asarray(mats)*H[None,:,None]*H[None,None,:];ofs=np.asarray(offs)*H
                self.items.append((w.n+4*i,R*pt,R[:,None]*C*R[None,:],H*center,Ms,ofs))
    def pole(self,x):return self.prev.pole(x[:self.prev.n])
    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        src=self.prev.fields(s,u)
        oldx=self.prev.n;Z=np.zeros((len(s),len(orders),3,self.n));Z[:,:,:,:oldx]=src[:,orders]
        key=(s.tobytes(),u.tobytes())
        if key in self.cache:F=self.cache[key]
        else:
            F=self.C.field(s,u)+np.einsum("njic,c->nji",src,self.fixed)
            if len(self.cache)<1500:self.cache[key]=F
        for start,p,C,center,M,off in self.items:
            ids,g,_=maskjet(s,u,self.S,p,C)
            if not len(ids):continue
            f=F[ids];Y=np.einsum("cij,nkj->nkic",M,f);Y[:,0]+=np.transpose(off-M@center)
            for j,k in enumerate(orders):
                z=g[0][:,None,None]*Y[:,k]+(g[k][:,None,None]*Y[:,0] if k else 0)
                if k==3:z+=2*g[1][:,None,None]*Y[:,1]
                if k==4:z+=g[1][:,None,None]*Y[:,2]+g[2][:,None,None]*Y[:,1]
                if k==5:z+=2*g[2][:,None,None]*Y[:,2]
                Z[ids,j,:,start:start+4]+=.25*z
        return Z

class LocalEvaluation(native.Evaluation):
    def __init__(self,w,t,n,m,regions):
        super().__init__(w,t,n,m)
        s,u,r=self.s,self.u,self.r
        local=np.zeros((len(s),3,2,3*len(regions)))
        for j,(p,C,h) in enumerate(regions):
            unit=p/np.linalg.norm(p);ort=np.array([-unit[1],unit[0]])
            mats=np.stack((np.outer(unit,unit),np.outer(ort,ort),(np.outer(unit,ort)+np.outer(ort,unit))/2))
            for a,b in ((1,1),(-1,1),(1,-1),(-1,-1)):
                R=np.array([a,b]);pp=R*p;M=mats*R[None,:,None]*R[None,None,:]
                ids,g,data=maskjet(s,u,w.S,pp,R[:,None]*C*R[None,:])
                if not len(ids):continue
                z,z1,z2,_,_,_=data;Y=np.einsum("cij,nj->nic",M,z-pp)
                ix=slice(3*j,3*j+3)
                local[ids,0,:,ix]+=.25*g[0][:,None,None]*Y
                local[ids,1,:,ix]+=-.25*w.S*(g[1][:,None,None]*Y+g[0][:,None,None]*np.einsum("cij,nj->nic",M,z1))
                local[ids,2,:,ix]+=.25*(g[2][:,None,None]*Y+g[0][:,None,None]*np.einsum("cij,nj->nic",M,z2))/r[ids,None,None]
        self.cB=np.concatenate((self.cB,local),axis=3);self.nc=self.cB.shape[3]

def direct_focal(w,x,s,u):
    f=reference(w,x,s,u)
    _,_,k,_=old.shoulder.prices(f[None])
    return 1.01*np.max(abs(k[0]),axis=1)

def discover(g,x,number=13):
    g.values(x);f=g.current[3];score=1.01*np.max(abs(f),axis=1);items=[]
    for i in np.argsort(score)[::-1]:
        u=np.arctan2(abs(np.sin(g.uu[i])),abs(np.cos(g.uu[i])))
        s=g.ss[i]
        if s<=.0001 or s>=g.W.S-.0005:continue
        if any(abs(s-ss)<.060 and abs(u-uu)<.07 for ss,uu in items):continue
        items.append((s,u))
        if len(items)==number:break
    s,u=np.array(items).T;ds=.012;du=np.pi/g.n
    offs=np.array([(a,b) for a in (-1,0,1) for b in (-1,0,1)])
    for j in range(11):
        rr=np.clip(s[:,None]+ds*offs[:,0],1.e-5,g.W.S-.0002)
        vv=np.clip(u[:,None]+du*offs[:,1],0,np.pi/2)
        sc=direct_focal(g.W,x,rr.ravel(),vv.ravel()).reshape(rr.shape);idx=np.argmax(sc,axis=1);rows=np.arange(len(s))
        s,u=rr[rows,idx],vv[rows,idx];ds*=.61;du*=.61
    return s,u,direct_focal(g.W,x,s,u)

def append_stations(g,s,u):
    # T has an angular component in the open quadrant; the two mirror symmetries give the other three.
    g.ss=np.r_[g.ss,s];g.uu=np.r_[g.uu,u]
    g.X=np.concatenate((g.X,g.W.C.field(s,u)))
    g.raw_indices=np.arange(len(g.ss))
    g.coarse=np.r_[g.coarse,np.arange(len(g.ss)-len(s),len(g.ss))]

def true_pricing(train,held,gs,x,q,h):
    m=train.evaluate(x,q,h);v=held.evaluate(x,q,h);k=train.target.curvature(h)[0]
    ge=repair.dense_values(gs,x)
    return m,v,k,ge

def main():
    start=time.perf_counter();base,sh,rad=old.load_world()
    [f]=list(Path("current").rglob(native.OUT+".npz"))
    with np.load(f) as z:
        x0=z["world"];q0=z["material"];h=z["target"].copy();R=z["previous_radial"];a=z["base_parent"];c=z["base_centers"];oldcent=z["centers"]
    poly=parent.DiskPolynomials(parent.Half(repair.Augmented(base,c),a));sw=prev.AugmentedWorld(poly,oldcent)
    target=native.Target(rad,R,sw.S);coarse=native.Evaluation(sw,target,67,132)
    regions=select(coarse,x0,q0,h,13);del coarse
    w=LocalWorld(sw,x0,regions);x=np.r_[x0,np.zeros(w.n-len(x0))];q=np.r_[q0,np.zeros(3*len(regions))]
    d=LocalEvaluation(w,target,57,104,regions);held=LocalEvaluation(w,target,89,152,regions)
    gs=[parent.WorldGeometry(w,sh,n) for n in (169,239)]
    s0,u0,k0=discover(gs[-1],x)
    for g in gs:append_stations(g,s0,u0)
    first=held.evaluate(x,q,h);geom0=repair.dense_values(gs,x,True)
    print("FULL NATIVE COMPRESSED SPECTRAL AND GEOMETRY FEET",json.dumps(dict(material=first,geom=geom0,continuous_search_points=np.c_[s0,u0,k0].tolist())),flush=True)
    # The strictly geometric stage keeps the whole comparison/physical macro and only accepts a smaller physical violation.
    rep=[]
    for it in range(3):
        ge=repair.dense_values(gs,x);before=max(max(v["focal"] for v in ge)-.9940,max(v["centered_diameter"] for v in ge)-10.094,0.)
        if before<2e-7:break
        ab=[repair.repair_rows(g,x,.989) for g in gs];A=np.vstack([v[0] for v in ab]);bb=np.concatenate([v[1] for v in ab])
        lim=np.r_[np.full(w.prev.base.n,.0020),np.full(w.prev.n-w.prev.base.n,.13),np.full(w.n-w.prev.n,.022)]
        from scipy.optimize import linprog
        rr=linprog(np.r_[np.zeros(w.n),1],A_ub=np.c_[A,-np.ones(len(A))],b_ub=bb,bounds=list(zip(-lim,lim))+[(0,None)],method="highs")
        if not rr.success:break
        mm=rr.x[-1];AA=np.vstack((np.c_[A,np.zeros(len(A))],np.c_[np.eye(w.n),-lim],np.c_[-np.eye(w.n),-lim]))
        rr2=linprog(np.r_[np.zeros(w.n),1],A_ub=AA,b_ub=np.r_[bb+mm+1.e-5,np.zeros(2*w.n)],bounds=list(zip(-lim,lim))+[(0,1.000001)],method="highs")
        dx=(rr2 if rr2.success else rr).x[:-1];ok=False;trials=[]
        for j in range(9):
            a1=2.**-j;Y=x+a1*dx;vv=repair.dense_values(gs,Y);m=held.evaluate(Y,q,h)
            score=max(max(z["focal"] for z in vv)-.994,max(z["centered_diameter"] for z in vv)-10.094,0.)
            ok=score<before-3.e-7 and m["log_peak"]<first["log_peak"]+.008
            if ok:
                ss,uu,ks=discover(gs[-1],Y);score=max(score,max(ks)-.994);ok=score<before-3.e-7
                for g in gs:append_stations(g,ss,uu)
            trials.append(dict(a=a1,merit=score,metric=m,accepted=bool(ok)))
            if ok:x=Y;break
        rep.append(dict(trials=trials,success=bool(ok)))
        if not ok:break
    hist=[]
    for it in range(9):
        dm,vm,kk,gg=true_pricing(d,held,gs,x,q,h);d0,status=native.direction(d,gs[-1],x,q,h,True)
        if d0 is None:hist.append(dict(status=status,accepted=False));break
        dx,dq,dh,pred=d0;trials=[];ok=False
        for j in range(11):
            step=2.**-j;X=x+step*dx;Q=q+step*dq;H=h+step*dh
            try:m,v,K,G=true_pricing(d,held,gs,X,Q,H)
            except (ValueError,np.linalg.LinAlgError):continue
            ok=(m["log_peak"]<dm["log_peak"]-1.e-7 and v["log_peak"]<vm["log_peak"]-1.e-7 and min(m["minimum_chart_det"],v["minimum_chart_det"])>.045 and
                max(abs(z) for z in K.values())<.963/1.01**2 and max(z["centered_diameter"] for z in G)<10.0985 and max(z["focal"] for z in G)<.9998)
            peak=None
            if ok:
                ss,uu,ks=discover(gs[-1],X);peak=float(max(ks));ok=peak<.9999
                for g in gs:append_stations(g,ss,uu)
            if ok:
                G=repair.dense_values(gs,X,True);ok=max(max(vv["balls"]) for vv in G)<1
            trials.append(dict(step=step,metric=v,curvature=K,geometry=G,local_search=peak,accepted=bool(ok)))
            if ok:x,q,h=X,Q,H;break
        hist.append(dict(predicted=pred,accepted=bool(ok),trials=trials))
        print("NATIVE DISK LOCAL WORLD AND TRUE MOVING CONTACT EXCHANGE",json.dumps(hist[-1]),flush=True)
        if not ok:break
    fine=LocalEvaluation(w,target,119,204,regions);met=fine.evaluate(x,q,h)
    final=parent.WorldGeometry(w,sh,281);g=final.values(x);g["balls"]=final.balls();ss,uu,kk=discover(final,x,19)
    report=dict(parent=48334128394,initial=first,original_focal_hotspots=np.c_[s0,u0,k0].tolist(),initial_geom=geom0,
        rep=rep,hist=hist,regions=len(regions),world=w.n,material=len(q),target=target.n,final=met,geometry=g,
        final_focal_hotspots=np.c_[ss,uu,kk].tolist(),curvature=target.curvature(h)[0],seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",world=x,material=q,target=h,reference_world=x0,previous_radial=R,centers=oldcent,
        regions=np.array([[*pt,*C.ravel(),rs] for pt,C,rs in regions]),world_affine_fields=json.dumps(w.orig),base_parent=a,base_centers=c,polynomial_labels=poly.labels)
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("FULL REGULAR CARTESIAN ATLAS AND COVARIANT PHYSICAL DISK STEPS",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
