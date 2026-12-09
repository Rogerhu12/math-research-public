"""Equal length and exact endpoint equations for one cap with its actual GC outer rim."""
from pathlib import Path
import json,time
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,PchipInterpolator,BSpline
from scipy.optimize import linprog
from scipy.signal import resample
from r940_put_the_wider_certified_negative_curvature_surface_into_the_complete_returned_world_and_reprice_all_real_material_tangents import prepare,edge,Added
from r940_solve_the_complete_regular_cartesian_codazzi_gauss_system_with_a_free_radial_conformal_metric_and_the_actual_full_spatial_rim import metric,radials,rim
OUT="one-actual-cap-from-the-common-unit-meridian-endpoint-equations"
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/np.maximum(norm(x)[...,None],1e-14)
def smooth(x):
    x=np.clip(x,0,1);return x**3*(10-15*x+6*x*x)
def angular(x,d):
    m=x.shape[1];freq=np.fft.rfftfreq(m,1/m)**d
    if d%2 and m%2==0:freq[-1]=0
    return np.fft.irfft(np.fft.rfft(x,axis=1)*((1j)**d*freq)[None,:,None],n=m,axis=1)
def collar(curve,clk,K):
    m=2048;u=np.arange(m)*2*np.pi/m
    ga,frame,h,q=rim(u,curve,clk,K)
    e=-frame[:,:,0];tv=frame[:,:,1];nv=frame[:,:,2];b=-q.imag;c=h-q.real
    root=np.sqrt(-K);p=(b+root)/c;v=(b-root)/c;shape=np.column_stack((p,v,e,tv,nv))
    def rhs(s,Y):
        p,v=Y[:,:2].T;e,t,n=np.split(Y[:,2:],3,axis=1);C=clk.radius*(1-kg*s-K*s*s/2);tau=clk.radius*(-kg-K*s)/C
        lam=np.sqrt(-K*clk.radius/C);cv=2*lam/(p-v);a=cv*p*v;bb=cv*(p+v)/2
        der=angular(Y[None,:,:2],1)[0]/C
        return np.column_stack((v*der[:,0]-tau*((.75+p*p)*v+.25*p),p*der[:,1]-tau*((.75+v*v)*p+.25*v),a[:,None]*n,bb[:,None]*n,-a[:,None]*e-bb[:,None]*t))
    kg=float(edge.exact.KG);s=np.linspace(0,1/24,97);ds=s[1]
    data=[-shape[:,2:5].copy()]
    for j in range(len(s)-1):
        a=rhs(s[j],shape);b=rhs(s[j]+ds/2,shape+ds*a/2);c=rhs(s[j]+ds/2,shape+ds*b/2);d=rhs(s[j+1],shape+ds*c)
        shape+=ds*(a+2*b+2*c+d)/6;data.append(-shape[:,2:5].copy())
    return ga,s,np.array(data)
def panels(L,n):
    limits=np.array([0,.04,.15,.36,L-.3,L-.075,L-1/32,L-1/64,L])
    counts=np.array([2,4,8,n,12,8,8,8])
    rr=[np.linspace(a,b,2*k+1) for a,b,k in zip(limits[:-1],limits[1:],counts)]
    x=np.r_[tuple([r[:-1] for r in rr]+[rr[-1][-1:]])]
    w=np.zeros(len(x));i=0
    for r in rr:
        k=len(r)-1;v=np.ones(k+1);v[1:-1:2]=4;v[2:-1:2]=2;w[i:i+k+1]+=v*(r[1]-r[0])/3;i+=k
    return x,w
def circum(warp,t,z):
    return t*warp*np.exp(radials(t*t,len(z))[:,0]@z)
RAW_FIELDS={}
def field_seed(w,x,r_curve,clk,K,rawreg,setting,n,m):
    theta=np.arange(m)*2*np.pi/m;u=theta.copy()
    for count in range(5):
        shift,du=clk.read(u);u-=(u+shift-theta)/(1+du)
    kind,length,factor=setting
    ga,ss,gct=rawreg;ga=resample(ga,m,axis=0);gc=CubicSpline(ss,resample(gct,m,axis=1),axis=0)
    if kind=="darboux":
        [f]=Path("pole-return").rglob("*.npz")
        with np.load(f) as dat:
            t=dat["t"];P=dat["world"][0].mean(axis=0);E=resample(dat["frame"][...,0],m,axis=1);z=dat["accepted_state"][-11:]
        mt,_,U,_=metric(w.H0,w.h0,w.S,clk,K,4001);C=circum(U,mt,z);warp=U*np.exp(radials(mt*mt,len(z))[:,0]@z)
        arc=cumulative_simpson(warp,x=mt,initial=0);L=arc[-1]*length;s,wg=panels(L,n)
        T=CubicSpline(PchipInterpolator(mt,arc)(t),E,axis=0)(s/length)
    else:
        old=np.linspace(0,1,361);S=np.repeat(w.S*(1-old),m);U=np.tile(u,len(old));parts=[]
        if m not in RAW_FIELDS:
            for ids in np.array_split(np.arange(len(U)),max(1,len(U)//160)):
                parts.append(edge.reference(w,x,S[ids],U[ids])[:,:2])
            RAW_FIELDS[m]=np.concatenate(parts).reshape(len(old),m,2,3)
        F=RAW_FIELDS[m];V=-w.S*F[:,:,1];arc=cumulative_simpson(norm(V),x=old,axis=0,initial=0)
        P=F[0,:,0].mean(axis=0);L=float(np.mean(arc[-1]))*length;s,wg=panels(L,n)
        T=np.stack([CubicSpline(arc[:,j],unit(V[:,j]))((s/L)*arc[-1,j]) for j in range(m)],axis=1)
    P[0]=P[2]=0
    circle=np.c_[np.cos(theta),np.sin(theta)];aa,_,bb=np.linalg.svd(circle.T@T[0],full_matrices=False);flat=circle@(aa@bb)
    # Project onto the symmetry-invariant horizontal plane and retain the rim clock.
    aa,_,bb=np.linalg.svd(circle.T@flat[:,[0,2]],full_matrices=False);flat=np.zeros((m,3));flat[:,[0,2]]=circle@(aa@bb)
    vp=smooth((s-.04)/(.30*factor));T=unit((1-vp[:,None,None])*flat[None]+vp[:,None,None]*unit(T))
    inside=L-s;hg=smooth((inside-1/64)/(1/32-1/64));take=inside<1/32+1e-10
    T[take]=unit(hg[take,None,None]*T[take]+(1-hg[take,None,None])*gc(inside[take]))
    beta=smooth((s-.04)/(.42*factor))*smooth((inside-1/32)/(.48*factor))
    return s,wg,T,beta,ga,P
def close(s,weights,T,beta,ga,P):
    m=T.shape[1];a=np.zeros((m,3));W=weights[:,None,None];B=beta[:,None,None]
    def evaluate(a,full=True):
        v=T+B*a;size=norm(v);t=unit(v);res=np.sum(W*t,axis=0)+P-ga
        if not full:return norm(res)
        f=weights[:,None]*beta[:,None]/size
        jac=np.eye(3)[None]*f.sum(axis=0)[:,None,None]-np.einsum("ij,ijk,ijl->jkl",f,t,t)
        return res,jac,t,size
    before=float(evaluate(a,False).max())
    for j in range(25):
        f,J,t,x=evaluate(a)
        if norm(f).max()<3e-11:break
        eig=np.linalg.eigvalsh(J);d=np.linalg.solve(J+1e-12*np.eye(3),-f[...,None])[...,0]
        base=norm(f);used=np.zeros(m,bool);new=a.copy()
        for h in range(15):
            candidate=a+d*(.5**h);v=evaluate(candidate,False);ok=(v<base)&~used
            new[ok]=candidate[ok];used|=ok
        a=new
    f,J,t,x=evaluate(a);Y=P+cumulative_simpson(t,x=s,axis=0,initial=0)
    return a,t,Y,dict(initial_residual=before,final_residual=float(norm(f).max()),integral_endpoint_discrepancy=float(norm(Y[-1]-ga).max()),max_correction=float(norm(a).max()),smallest_denominator=float(x.min()),lowest_jacobian=float(np.linalg.eigvalsh(J).min()),iterations=j+1)
def score(s,T,Y):
    e=slice(1,None);D=angular(Y,1);D2=angular(Y,2);A=np.sum(T*D,axis=2);C2=np.sum(D*D,axis=2)
    P=np.stack((T,D),axis=2);G=P@P.swapaxes(-1,-2);normal=unit(np.cross(T,D));ds=CubicSpline(s,T,axis=0)(s,1)
    shape=np.stack([np.sum(v*normal,axis=2) for v in (ds,angular(T,1),D2)],axis=-1);b=np.stack((shape[...,:2],shape[...,1:]),axis=2)
    inv=np.linalg.inv(np.linalg.cholesky(G[e]));principal=np.linalg.eigvalsh(inv@b[e]@inv.swapaxes(-1,-2))
    ij=np.unravel_index(abs(principal).argmax(),principal.shape)
    return A,C2,normal,dict(radial_gram_error=float(abs(norm(T)**2-1).max()),focal=float(1.01*abs(principal).max()),focal_ell_theta=[float(s[ij[0]+1]),float(2*np.pi*ij[1]/T.shape[1])],diameter_centered=float(2*norm(Y).max()),smallest_angle_sine=float(np.min(norm(np.cross(T[e],D[e]))/norm(D[e]))))
def free_radius(s,A,C2,clk,K):
    L=s[-1];pin=.04;end=L-1/64;inside=(s>pin+1e-12)&(s<end-1e-12)
    nodes=np.linspace(pin,end,41);kn=np.r_[np.full(3,pin),nodes,np.full(3,end)];dim=len(kn)-4;B=BSpline(kn,np.eye(dim),3)
    # Every span uses its exact polynomial Bernstein coordinates for C'' plus/minus Klim C.
    tau=np.linspace(0,1,4);Bz=np.column_stack(((1-tau)**3,3*tau*(1-tau)**2,3*tau*tau*(1-tau),tau**3));ib=np.linalg.inv(Bz)
    tmp=nodes[:-1,None]+np.diff(nodes)[:,None]*tau
    BB=np.einsum("ij,kjl->kil",ib,B(tmp)).reshape(-1,dim);DD=np.einsum("ij,kjl->kil",ib,B(tmp,2)).reshape(-1,dim)
    upper=np.r_[DD-.97/1.01**2*BB,-DD-.97/1.01**2*BB];sz=L-end;kg=float(edge.exact.KG);re=clk.radius*(1-kg*sz-K*sz*sz/2)
    E=np.stack([B(v,d) for v in (pin,end) for d in range(3)]);eq=[pin,1,0,re,clk.radius*(kg+K*sz),-clk.radius*K]
    M=B(s[inside]);low=.000001;hi=.99999
    def program(eps,physical):
        lo=np.sqrt(np.max((C2[inside]+A[inside]**2/eps)/(1+eps),axis=1))
        hi2=np.min((C2[inside]-A[inside]**2/eps)/(1-eps),axis=1)
        if np.any(hi2<=lo*lo):return None
        mat=np.r_[M,-M];rhs=np.r_[np.sqrt(hi2),-lo]
        if physical:mat=np.r_[mat,upper];rhs=np.r_[rhs,np.zeros(len(upper))]
        sol=linprog(np.zeros(dim),A_ub=mat,b_ub=rhs,A_eq=E,b_eq=eq,bounds=(1e-7,None),method="highs")
        return sol.x if sol.success else None
    out=[]
    for phys in (False,True):
        low=1e-6;hi=.99999;best=program(hi,phys)
        if best is None:out.append(dict(upper=None));continue
        for _ in range(21):
            mid=(low+hi)/2;a=program(mid,phys)
            if a is None:low=mid
            else:best=a;hi=mid
        rad=np.where(s<=pin,s,np.where(s>=end,clk.radius*(1-kg*(L-s)-K*(L-s)**2/2),B(s)@best))
        p=A[1:]/rad[1:,None];q=C2[1:]/rad[1:,None]**2
        D=np.sqrt((1-q)**2+4*p*p);small=np.maximum(1e-18,(1+q-D)/2);big=(1+q+D)/2
        out.append(dict(upper=float(hi),full_log_max=float(max(abs(np.log(small)).max(),abs(np.log(big)).max())),coefficients=best.tolist()))
    return out
def ball_price(s,Y,N,sh,clk):
    phi=np.arange(0,Y.shape[1],max(1,Y.shape[1]//78));rad=np.unique(np.r_[0,np.linspace(1,len(s)-1,57).astype(int)])
    cp=Y[rad[1:,None],phi[None,:]].reshape(-1,3);cn=N[rad[1:,None],phi[None,:]].reshape(-1,3)
    uv=np.arange(96)*2*np.pi/96;zz=np.linspace(0,sh.height,14,endpoint=False);g,t,_=sh.curve(sh.curve.R*np.tile(uv,len(zz)));g[:,1]+=np.repeat(zz,len(uv));up=np.zeros_like(t);up[:,1]=1
    uu,ss=np.meshgrid(uv,np.linspace(0,sh.S,55,endpoint=False));hv=sh.field(ss.ravel(),uu.ravel());hn=edge.neck.prices(hv.reshape(55,96,6,3))[1].reshape(-1,3)
    # The geometric shoulder convention is N=F_s x F_u. Here ell increases towards the rim, s towards the pole.
    ori=np.sign(np.mean(np.sum(hn[-96:]*unit(np.cross(hv[-96:,1],hv[-96:,2])),axis=1)));normal=np.r_[unit(np.cross(t,up)),hn,-ori*cn];xyz=np.r_[g,hv[:,0],cp];fee=np.abs(xyz[:,1])>1e-10;mirror=np.array([1.,-1.,1.])
    xx=np.r_[xyz,xyz[fee]*mirror];nn=np.r_[normal,normal[fee]*mirror]
    return edge.neck.sampled_balls(xx,nn,xx,nn,True)["ratios"]
def main():
    start=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();w.H0=H;w.h0=h
    [f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as z:sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0)
    dataset=collar(C,clk,K);recs=[];states=[];bestscore=1e30
    for size in (0,1):
        if size==0:settings=[(k,l,f) for k in ("darboux","physical") for l in (.99,1.,1.015) for f in (.75,1.5)]
        else:settings=[tuple(min(recs,key=lambda row:row["rank"])["setting"])]
        for setting in settings:
            m=(128,256)[size];n=(81,201)[size];s,weights,t,beta,ga,pp=field_seed(w,x,C,clk,K,dataset,setting,n,m)
            a,e,Y,row=close(s,weights,t,beta,ga,pp);A,V,N,geo=score(s,e,Y);radial=free_radius(s,A,V,clk,K)
            rank=max(geo["focal"],geo["diameter_centered"]/10.1)+(radial[1].get("full_log_max",20))
            row.update(setting=setting,grid=[len(s),m],common_length=float(s[-1]),geometry=geo,targets=radial,rank=rank)
            if size:row["sampled_positive_negative_complete_balls"]=ball_price(s,Y,N,sh,clk)
            recs.append(row)
            if size or rank<bestscore:
                bestscore=rank;np.savez_compressed(OUT+".npz",ell=s,theta=np.arange(m)*2*np.pi/m,xyz=Y,unit_meridian=e,corrections=a,beta=beta,common_pole=pp)
            Path(OUT+".json").write_text(json.dumps(dict(rows=recs,seconds=time.perf_counter()-start),separators=(",",":"),allow_nan=False))
            print("SINGLE TRUE MERIDIAN CAP PRICE",json.dumps({k:v for k,v in row.items() if k!="targets"}),flush=True)
    print("ALL ANGLES COMMON MERIDIAN ENDPOINT RESULT",json.dumps(dict(rows=recs,seconds=time.perf_counter()-start),separators=(",",":")),flush=True)
if __name__=="__main__":main()
