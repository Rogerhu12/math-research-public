"""Restore the independent physical focal margin of the five-step harmonic Gamma20 cap using true Cartesian two-jet controls."""
import numpy as np
import json,time
from pathlib import Path
from scipy.optimize import linprog
import r940_correct_the_real_three_gram_of_the_whole_closed_gamma20_cap_using_both_periodic_disk_dirichlet_coordinates_and_real_world_directions as old

OUT="actual-five-step-harmonic-cap-independent-focal-repair-and-joint-gram"
def wrapped(a):return (a+np.pi)%(2*np.pi)-np.pi

class Augmented:
    def __init__(self,w,centers):
        self.base=w;self.C=w.C;self.S=w.S;self.centers=centers;self.n=w.n+len(centers)
    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        out=np.zeros((len(s),len(orders),3,self.n));out[:,:,:,:self.base.n]=self.base.fields(s,u,orders)
        for nn,(cs,cu,rs,ru,aa,bb,nx,ny,nz) in enumerate(self.centers):
            seen=[]
            for v,sgx,sgz,sg in ((cu,1,1,1),(-cu,1,-1,-1),(np.pi-cu,-1,1,-1),(np.pi+cu,-1,-1,1)):
                if any(abs(wrapped(v-p))<1.e-9 for p in seen):continue
                seen.append(v);x=s-cs;y=wrapped(u-v);a=aa;b=bb*sg
                z=1-(x/rs)**2-(y/ru)**2;take=np.flatnonzero(z>0)
                if not len(take):continue
                x,y,z=x[take],y[take],z[take];t=a*x+b*y;z1=-2*x/rs**2;z2=-2*y/ru**2
                H=z**5;H1=5*z**4*z1;H2=5*z**4*z2
                H11=20*z**3*z1*z1-10*z**4/rs**2;H12=20*z**3*z1*z2;H22=20*z**3*z2*z2-10*z**4/ru**2
                funcs=(t*t*H/2,a*t*H+t*t*H1/2,b*t*H+t*t*H2/2,
                       a*a*H+2*a*t*H1+t*t*H11/2,a*b*H+a*t*H2+b*t*H1+t*t*H12/2,
                       b*b*H+2*b*t*H2+t*t*H22/2)
                n=np.array([sgx*nx,ny,sgz*nz])
                for j,q in enumerate(orders):out[take,j,:,self.base.n+nn]+=funcs[q][:,None]*n
        return out

def catalog(oldworld,geom,x):
    g=geom.values(x);X,G,N,k=geom.current;ratio=1.01*np.max(abs(k),axis=1);centers=[]
    for i in np.argsort(ratio)[::-1]:
        if ratio[i]<.964 or len(centers)>=22:break
        s=geom.ss[i];u=geom.uu[i];fold=np.arctan2(abs(np.sin(u)),abs(np.cos(u)))
        rs=min(.45,.86*s,.86*(oldworld.C.s[-1]-s));ru=.16
        if rs<.045:continue
        if any(((s-v[0])/.20)**2+((fold-np.arctan2(abs(np.sin(v[1])),abs(np.cos(v[1]))))/.064)**2<1 for v in centers):continue
        g=G[i];L=np.linalg.cholesky(g);B=np.linalg.inv(L);h=X[i,3:]@N[i]
        ii=np.array([[h[0],h[1]],[h[1],h[2]]]);v,e=np.linalg.eigh(B@ii@B.T);alpha=L@e[:,np.argmax(abs(v))]
        centers.append([float(s),float(u),float(rs),float(ru),*map(float,alpha),*map(float,N[i])])
    return np.array(centers).reshape(-1,9)

def repair_rows(geom,x,target=.987):
    v,G,n,k=geom.current;ratio=1.01*np.max(abs(k),axis=1);nang=geom.n
    # Exchange the current worst true foot in each sector and radial block as well as all upper order statistics.
    raw=np.arange(len(v));sector=(raw//nang//9)*(nang//8+2)+(raw%nang)//8
    order=np.lexsort((-ratio,sector));ix=order[np.r_[True,np.diff(sector[order])!=0]]
    idx=np.unique(np.r_[ix,np.argsort(ratio)[-1800:],raw[::max(1,len(v)//1400)]])
    v=v[idx];g=G[idx];n=n[idx];L=np.linalg.inv(np.linalg.cholesky(g));b=np.einsum("njc,nc->nj",v[:,3:],n)
    ii=np.empty_like(g);ii[:,0,0]=b[:,0];ii[:,0,1]=ii[:,1,0]=b[:,1];ii[:,1,1]=b[:,2];p=[]
    for sign in (-1,1):
        val,w=np.linalg.eigh(L@(target*g+sign*1.01*ii)@L.swapaxes(-1,-2));p.append((sign,val[:,0],np.einsum("nij,ni->nj",L,w[:,:,0])))
    rhs=np.r_[p[0][1],p[1][1]];out=np.empty((len(rhs),geom.W.n));N=len(idx)
    for head in range(0,N,650):
        end=min(N,head+650);sl=slice(head,end);W=v[sl];ns=n[sl];a,b=W[:,1],W[:,2];cross=np.linalg.norm(np.cross(b,a),axis=1)
        basis=geom.W.fields(geom.ss[idx[sl]],geom.uu[idx[sl]])
        for j in range(geom.W.n):
            dv=basis[:,:,:,j];dg=2*old.herm(dv[:,1:3]@W[:,1:3].swapaxes(-1,-2))
            dn=np.cross(dv[:,2],a)+np.cross(b,dv[:,1]);dn=(dn-old.dot(dn,ns)[:,None]*ns)/cross[:,None]
            h=np.einsum("njc,nc->nj",dv[:,3:],ns)+np.einsum("njc,nc->nj",W[:,3:],dn)
            dib=np.empty_like(dg);dib[:,0,0]=h[:,0];dib[:,0,1]=dib[:,1,0]=h[:,1];dib[:,1,1]=h[:,2]
            for k,(sign,val,ww) in enumerate(p):
                w=ww[sl];out[k*N+head:k*N+end,j]=-np.einsum("ni,nij,nj->n",w,target*dg+sign*1.01*dib,w)
    return out,rhs

def dense_values(geoms,x,balls=False):
    vals=[]
    for g in geoms:
        v=g.values(x)
        if balls:v["balls"]=g.balls()
        vals.append(v)
    return vals

def merit(ge):
    return max(max(z["focal"] for z in ge)-.994,
               max(z["centered_diameter"] for z in ge)-10.095,0.)

def main():
    start=time.perf_counter();w,S,r=old.load_world()
    [f]=list(Path("actual-five").rglob(old.OUT+".npz"))
    with np.load(f) as z:x0=z["world"];h=z["radial"]
    g0=old.Geometry(w,S,256);g0.values(x0);cr=catalog(w,g0,x0);del g0
    w=Augmented(w,cr);x=np.r_[x0,np.zeros(len(cr))];shape=old.Disk(w,r,42,72);val=old.Disk(w,r,70,128)
    gs=[old.Geometry(w,S,n) for n in (144,256)];pd=dense_values(gs,x,True)
    initial=dict(geometry=pd,chart=val.solve(x),metric=old.evaluation(val,h));X=x.copy();H=h.copy();hist=[]
    for it in range(7):
        ge=dense_values(gs,x);z=merit(ge);val.solve(x);before=old.evaluation(val,h)
        if z<=0:break
        blocks=[repair_rows(y,x) for y in gs];A=np.vstack([b[0] for b in blocks]);b=np.concatenate([b[1] for b in blocks])
        bodies=np.r_[np.full(w.base.n,.003),np.full(len(cr),.22)]
        # Minimum shared focal slack, then minimum normalized physical motion with the attained slack fixed.
        nc=w.n;rows=np.c_[A,-np.ones(len(A))]
        res=linprog(np.r_[np.zeros(nc),1],A_ub=rows,b_ub=b,bounds=list(zip(-bodies,bodies))+[(0,None)],method="highs")
        if not res.success:raise ArithmeticError("physical phase I "+res.message)
        m=res.x[-1];rows=np.vstack((np.c_[A,np.zeros(len(A))],np.c_[np.eye(nc),-bodies],np.c_[-np.eye(nc),-bodies]))
        res2=linprog(np.r_[np.zeros(nc),1],A_ub=rows,b_ub=np.r_[b+m+3.e-5,np.zeros(2*nc)],
                     bounds=list(zip(-bodies,bodies))+[(0,1.00001)],method="highs")
        dx=res2.x[:nc] if res2.success else res.x[:nc];trials=[];accepted=False
        for k in range(8):
            alpha=2.**-k;Y=x+alpha*dx;zz=dense_values(gs,Y);new=merit(zz);jc=val.solve(Y);met=old.evaluation(val,h)
            ok=new<z-2e-6 and max(v["centered_diameter"] for v in zz)<10.10 and met["log_peak"]<before["log_peak"]+.012 and jc["minimum_chart_det"]>0
            if ok:
                for v,o in zip(zz,gs):v["balls"]=o.balls()
                ok=max(max(v["balls"]) for v in zz)<1
            trials.append(dict(alpha=alpha,geometry=zz,metric=met["log_peak"],ok=bool(ok)))
            if ok:x=Y;accepted=True;break
        hist.append(dict(stage="geometry",iteration=it,linear_slack=m,accepted=accepted,trials=trials));print("PHASE I",json.dumps(hist[-1]),flush=True)
        if not accepted:break
    repair=dense_values(gs,x,True);val.solve(x);repair_metric=old.evaluation(val,h)
    if merit(repair)==0:
        for it in range(4):
            gs[0].values(x);shape.solve(x);val.solve(x);b0=old.evaluation(shape,h);b1=old.evaluation(val,h)
            dx,dh,p=old.step(shape,gs[0],h);trials=[];accepted=False
            for k in range(10):
                a=2.**-k;Y=x+a*dx;HH=h+a*dh;geom=dense_values(gs,Y)
                jc=shape.solve(Y);jd=val.solve(Y);e=old.evaluation(shape,HH);ee=old.evaluation(val,HH)
                ok=max(g["focal"] for g in geom)<.999 and max(g["centered_diameter"] for g in geom)<10.095 and e["log_peak"]<b0["log_peak"] and ee["log_peak"]<b1["log_peak"]
                if ok:
                    for gg,o in zip(geom,gs):gg["balls"]=o.balls()
                    ok=max(max(gg["balls"]) for gg in geom)<1 and min(jc["minimum_chart_det"],jd["minimum_chart_det"])>0
                trials.append(dict(alpha=a,geometry=geom,metric=e["log_peak"],held=ee["log_peak"],ok=bool(ok)))
                if ok:x,h=Y,HH;accepted=True;break
            hist.append(dict(stage="metric",iteration=it,predicted=p,accepted=accepted,trials=trials));print("PHYSICAL WORLD AND GRAM",json.dumps(hist[-1]),flush=True)
            if not accepted:break
    held=old.Disk(w,r,88,160);jc=held.solve(x);rv=old.evaluation(held,h)
    last=old.Geometry(w,S,213);world=last.values(x);world["balls"]=last.balls()
    report=dict(complete=True,parent=48322954829,initial=initial,physical_focal_supports=len(cr),history=hist,repair_geometry=repair,repair_metric=repair_metric,
                independent_88x160_chart=jc,independent_88x160_gram=rv,independent_213_angle_geometry=world,seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    np.savez_compressed(OUT+".npz",world=x,radial=h,centers=cr,parent_world=X,parent_radial=H,material=held.state[12],tri=held.T,source_t=held.t,source_u=held.theta)
    print("ACTUAL REPAIRED COMPLETE HARMONIC CAP",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
