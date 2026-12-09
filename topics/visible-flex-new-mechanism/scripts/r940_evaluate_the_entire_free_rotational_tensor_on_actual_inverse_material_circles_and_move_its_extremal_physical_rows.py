"""Price the best independent rotational tensor on actual inverse circles, and differentiate all active physical and registration feet."""
from pathlib import Path
import json,time
import numpy as np
from scipy.optimize import minimize_scalar
import r940_move_the_current_registered_disk_with_covariant_local_world_and_coordinate_responses_at_its_actual_spectral_and_focal_feet as local
native=local.native;parent=local.parent;prev=local.prev;old=local.old;repair=local.repair
OUT="inverse-native-circles-and-extremal-world-and-registration-derivatives"

def polar(p,S):
    r=np.linalg.norm(p,axis=1)
    if min(r)<1.e-8:raise ValueError("use the regular Cartesian pole separately")
    e=p/r[:,None];v=np.column_stack((-e[:,1],e[:,0]))
    s=S*(1-r);u=np.arctan2(p[:,1],p[:,0])
    T=np.stack((-S*e,v/r[:,None]),axis=2)
    s2=-S*native.outer(v,v)/r[:,None,None];u2=-(native.outer(e,v)+native.outer(v,e))/r[:,None,None]**2
    return s,u,T,np.stack((s2,u2),axis=-1)

def cart(raw,T,H,second):
    d=np.einsum("nij,njak->niak",T,raw[:,1:3])
    if not second:return raw[:,0],d
    ring=np.stack((np.stack((raw[:,3],raw[:,4]),axis=1),np.stack((raw[:,4],raw[:,5]),axis=1)),axis=1)
    dd=np.einsum("nia,njb,nabmk->nijmk",T,T,ring)+np.einsum("nija,namk->nijmk",H,raw[:,1:3])
    return raw[:,0],d,dd

class Atlas:
    def __init__(self,w,regions):
        self.w=w;self.regions=regions
        self.sel=np.array([j for j,z in enumerate(w.base.labels) if z[0]!=1])
        self.n=len(self.sel)+3*len(regions)
    def terms(self,p,second):
        S=self.w.S;s,u,T,H=polar(p,S);orders=(0,1,2,3,4,5) if second else (0,1,2)
        raw=self.w.base.fields(s,u,orders)[:,:,[0,2],:][:,:,:,self.sel]
        b=list(cart(raw,T,H,second));K=len(self.sel);N=len(p)
        v=np.zeros((N,2,self.n));d=np.zeros((N,2,2,self.n));v[:,:,:K]=b[0];d[:,:,:,:K]=b[1]
        if second:dd=np.zeros((N,2,2,2,self.n));dd[:,:,:,:,:K]=b[2]
        for j,(pt,C,rs) in enumerate(self.regions):
            e=pt/np.linalg.norm(pt);t=np.array([-e[1],e[0]])
            M=np.stack((np.outer(e,e),np.outer(t,t),(np.outer(e,t)+np.outer(t,e))/2))
            for a,c in ((1,1),(-1,1),(1,-1),(-1,-1)):
                R=np.array([a,c]);PP=pt*R;CC=R[:,None]*C*R[None,:];MM=M*R[None,:,None]*R[None,None,:]
                y=p-PP;cy=y@CC;g=1-np.sum(y*cy,axis=1);ids=np.flatnonzero(g>0)
                if not len(ids):continue
                z=g[ids];dg=-2*cy[ids];chi=z**5;dchi=5*z[:,None]**4*dg;Y=np.einsum("cab,nb->nac",MM,y[ids])
                A=MM.transpose(2,1,0);sl=slice(K+3*j,K+3*j+3)
                v[ids,:,sl]+=.25*chi[:,None,None]*Y
                d[ids,:,:,sl]+=.25*(dchi[:,:,None,None]*Y[:,None,:,:]+chi[:,None,None,None]*A)
                if second:
                    hchi=20*z[:,None,None]**3*native.outer(dg,dg)-10*z[:,None,None]**4*CC
                    dd[ids,:,:,:,sl]+=.25*(hchi[:,:,:,None,None]*Y[:,None,None,:,:]+dchi[:,:,None,None,None]*A[None,None,:,:,:]+dchi[:,None,:,None,None]*A[None,:,None,:,:])
        return (v,d,dd) if second else (v,d)
    def state(self,p,q,second=False):
        T=self.terms(p,second);V=p+T[0]@q;A=np.eye(2)+T[1]@q
        return (V,A,T[2]@q,T) if second else (V,A)
    def inverse(self,z,q):
        p=z.copy()
        for it in range(32):
            V,A=self.state(p,q);f=V-z;res=np.linalg.norm(f,axis=1)
            if max(res)<2.e-12:return p,max(res),it
            d=np.linalg.solve(A.swapaxes(1,2),f[:,:,None])[:,:,0]
            todo=np.flatnonzero(res>2.e-13)
            for j in range(16):
                candidate=p[todo]-2.**(-j)*d[todo]
                well=(np.linalg.norm(candidate,axis=1)<=1.00000000001)&(np.linalg.norm(candidate,axis=1)>1.e-7)
                ok=well.copy()
                if any(well):
                    new=self.state(candidate[well],q)[0]-z[todo[well]]
                    ok[well]=np.linalg.norm(new,axis=1)<res[todo[well]]
                p[todo[ok]]=candidate[ok];todo=todo[~ok]
                if not len(todo):break
            if len(todo):raise ArithmeticError("inverse failed to decrease")
        raise ArithmeticError("inverse iteration incomplete")

def metric(w,atlas,x,q,p,e,v,jac=False):
    s,u,T,K=polar(p,w.S)
    raw=w.fields(s,u);base=w.C.field(s,u)+raw@x
    _,F,FF=cart(base[:,:,:,None],T,K,True);F=F[...,0];FF=FF[...,0]
    _,A,AA,terms=atlas.state(p,q,True);Ai=np.linalg.inv(A);E=np.stack((e,v),axis=1)
    Z=E@Ai;P=Z@F;G=P@P.swapaxes(-1,-2)
    if not jac:return G
    _,deps=cart(raw,T,K,False)
    dP=np.einsum("nib,nbac->niac",Z,deps)
    def gram(dp):
        B=np.einsum("niac,nja->nijc",dp,P);return B+B.swapaxes(1,2)
    dg_x=gram(dP)
    dx=-np.einsum("nbi,nbc->nic",Ai,terms[0]);deltaA=terms[1]+np.einsum("njiq,njc->niqc",AA,dx)
    corr=np.einsum("njia,njc->niac",FF,dx)-np.einsum("nijc,nja->niac",deltaA,Ai@F)
    return G,dg_x,gram(np.einsum("nib,nbac->niac",Z,corr))

def fit(G):
    d=.5*np.linalg.slogdet(G)[1];mu=.5*np.log(G[:,0,0]/G[:,1,1])
    b=np.sqrt(G[:,0,0]*G[:,1,1]/np.linalg.det(G));b=np.maximum(b,1.)
    def form(k):
        a=np.arccosh(np.maximum(1.,b*np.cosh(k-mu)));hi=d+a;lo=d-a
        return (np.max(hi)-np.min(lo))/2,(np.max(hi)+np.min(lo))/2,int(np.argmax(hi)),int(np.argmin(lo))
    if np.ptp(mu)<1.e-12:k=np.mean(mu)
    else:k=minimize_scalar(lambda z:form(z)[0],bounds=(float(np.min(mu)),float(np.max(mu))),method="bounded",options={"xatol":2.e-12}).x
    error,h,i,j=form(k);return error,h,k,i,j

def ring(w,atlas,x,q,r,theta,der=False):
    e=np.column_stack((np.cos(theta),np.sin(theta)));v=np.column_stack((-e[:,1],e[:,0]));z=r*e
    p,res,ni=atlas.inverse(z,q);G=metric(w,atlas,x,q,p,e,v);error,h,k,i,j=fit(G)
    row=dict(r=float(r),peak=float(error),scale=float(h),anisotropy=float(k),inverse=float(res),iterations=int(ni),max_min_angles=[float(theta[i]),float(theta[j])])
    if not der:return row
    D=np.diag(np.exp(-.5*np.array([h+k,h-k])))
    lo,ee=np.linalg.eigh(D@G@D);ls=np.log(lo)
    active=np.unique(np.r_[np.where(ls[:,1]>error-1e-5)[0],np.where(ls[:,0]<-error+1e-5)[0],i,j])
    G,J,Q=metric(w,atlas,x,q,p[active],e[active],v[active],True)
    eig,vec=np.linalg.eigh(D@G@D);vec=D@vec
    def rays(z):return np.einsum("nia,nijc,nja->nac",vec,z,vec)/eig[:,:,None]
    Y=np.concatenate((rays(J),rays(Q)),axis=-1)
    row["active"]=active.tolist();row["lambdas"]=eig.tolist()
    # A common scalar and anisotropy remain available on each circle. Repeated roots require a complete PSD constraint to certify feasibility.
    B=np.einsum("nia,ij,nja->na",vec,np.diag(np.exp([h+k,h-k])*[1,-1]),vec)
    return row,Y,B,p[active],e[active],v[active]

def read():
    b,sh,rad=old.load_world()
    [f]=list(Path("latest").rglob(local.OUT+".npz"))
    with np.load(f) as z:
        a=z["base_parent"];c=z["base_centers"];sw=prev.AugmentedWorld(parent.DiskPolynomials(parent.Half(repair.Augmented(b,c),a)),z["centers"])
        rs=z["regions"];regions=[(v[:2],v[2:6].reshape(2,2),v[6]) for v in rs]
        w=local.LocalWorld(sw,z["reference_world"],regions)
        return w,Atlas(w,regions),sh,native.Target(rad,z["previous_radial"],w.S),z["world"],z["material"],z["target"]

def main():
    start=time.perf_counter();w,A,sh,H,x,q,h=read()
    theta=np.linspace(0,np.pi/2,73);rs=np.unique(np.r_[np.linspace(.006,.98,67),.987,.995,1.])
    table=[ring(w,A,x,q,r,theta) for r in rs];ind=np.argsort([o["peak"] for o in table])[-10:][::-1]
    degrees=[];audit=[]
    for ii in ind[:5]:
        row,Y,B,p,e,v=ring(w,A,x,q,rs[ii],theta,True)
        rng=np.random.default_rng(240+int(ii));dx=rng.normal(size=len(x));dq=rng.normal(size=len(q));den=np.linalg.norm(np.r_[dx,dq]);dx/=den;dq/=den
        z=rs[ii]*e;D=np.diag(np.exp(-.5*np.array([row["scale"]+row["anisotropy"],row["scale"]-row["anisotropy"]])))
        costs=[];delta=2.e-7
        for sig in (1,-1):
            xx=x+sig*delta*dx;qq=q+sig*delta*dq;pp=A.inverse(z,qq)[0];G=metric(w,A,xx,qq,pp,e,v);costs.append(np.log(np.linalg.eigvalsh(D@G@D)))
        pred=Y@np.r_[dx,dq];err=abs((costs[0]-costs[1])/(2*delta)-pred);eig=np.asarray(row["lambdas"])
        simple=eig[:,1]-eig[:,0]>1.e-5;audit.append(float(max(err[simple].ravel(),default=0)));degrees.append(row)
    report=dict(fixed_physical_family=True,angular_quadrants_use_both_reflections=True,radii=len(rs),angular=len(theta),checked_eigen_derivative=audit,
                max_inverse=float(max(t["inverse"] for t in table)),max_iterations=int(max(t["iterations"] for t in table)),
                worst_ten=[table[i] for i in ind],peak=float(max(t["peak"] for t in table)),seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",radii=rs,theta=theta,cost=np.array([t["peak"] for t in table]),log_scale=np.array([t["scale"] for t in table]),log_anisotropy=np.array([t["anisotropy"] for t in table]))
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("WHOLE INVERSE MATERIAL ROTATIONS AND FULL PHYSICAL FUNCTIONAL CHECK",json.dumps(report),flush=True)
if __name__=="__main__":main()
