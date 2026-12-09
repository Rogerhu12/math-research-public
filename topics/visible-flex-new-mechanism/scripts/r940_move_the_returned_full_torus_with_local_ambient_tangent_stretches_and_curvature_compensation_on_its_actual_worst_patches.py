"""Continue the measured torus by compact world two-jets around genuine metric and focal extrema."""
from fractions import Fraction
from pathlib import Path
from math import isqrt
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import cKDTree

RADIUS = .955
OUT = "local-world-two-jets-on-the-actual-expanded-torus"
KNOTS = 13
SECOND = ((0, 0), (0, 1), (1, 1))
def transpose(x):
    return np.swapaxes(x, -1, -2)
def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)
def file(folder, suffix):
    matches = list(Path(folder).glob("*" + suffix))
    if len(matches) != 1:
        raise ValueError((folder, suffix, matches))
    return matches[0]
def form_entries(B):
    return np.stack((B[...,0], B[...,1], B[...,1], B[...,2]), axis=-1).reshape(B.shape[:-1]+(2,2))
def spectral(A, L):
    v,Q = np.linalg.eigh(L @ A @ transpose(L))
    return v, transpose(L) @ Q
def shape(w):
    T = w[...,1:3,:]
    G = T @ transpose(T)
    N = unit(np.cross(T[...,0,:], T[...,1,:]))
    II = form_entries(np.sum(w[...,3:6,:]*N[...,None,:], axis=-1))
    Z = np.linalg.inv(np.linalg.cholesky(G))
    val,vec = spectral(II,Z)
    return T,G,N,II,val,vec
def projection(w, dw, n):
    u,v = w[...,1,:],w[...,2,:]
    a,b = dw[...,1,:],dw[...,2,:]
    area = np.cross(u,v)
    dr = np.cross(a,v)+np.cross(u,b)
    dn = (dr-n*np.sum(dr*n,axis=-1,keepdims=True))/np.linalg.norm(area,axis=-1,keepdims=True)
    dg = dw[...,1:3,:] @ transpose(w[...,1:3,:])
    db = form_entries(np.sum(w[...,3:6,:]*dn[...,None,:]+dw[...,3:6,:]*n[...,None,:],axis=-1))
    return dg+transpose(dg),db
def contractions(mat,vec):
    return np.einsum("...ik,...ij,...jk->...k",vec,mat,vec)
def splines(t):
    x=np.clip(t,0,1)*(KNOTS-1)
    k=np.minimum(x.astype(int),KNOTS-2);v=x-k
    return k,v
def metric_geometry(H, F):
    g=H[:,0];inv=np.linalg.inv(g);D=H[:,1:3]
    Gamma=np.empty((len(g),2,2,2))
    for i in range(2):
        for j in range(2):
            C=D[:,i,:,j]+D[:,j,:,i]-D[:,:,i,j]
            Gamma[:,i,j]=np.einsum("pab,pb->pa",inv,C)/2
    def dot(i,j,a,b):
        return np.einsum("pi,pij,pj->p",Gamma[:,i,j],g,Gamma[:,a,b])
    K=(H[:,4,0,1]-.5*(H[:,5,0,0]+H[:,3,1,1])+dot(0,1,0,1)-dot(0,0,1,1))/np.linalg.det(g)
    lap=inv[:,0,0,None]*F[:,3]+2*inv[:,0,1,None]*F[:,4]+inv[:,1,1,None]*F[:,5]
    lap-=np.einsum("pij,pijk,pkc->pc",inv,Gamma,F[:,1:3])
    return K,lap
def density(z,ids):
    d=2*np.pi*(z[:,None,:]-z[ids]);w=1.6
    f=np.exp(w*(np.cos(d).sum(axis=2)-2))
    d1=-2*np.pi*w*np.sin(d)
    d2=-(2*np.pi)**2*w*np.cos(d)
    J=np.stack((f,f*d1[:,:,0],f*d1[:,:,1],f*(d1[:,:,0]**2+d2[:,:,0]),
                  f*d1[:,:,0]*d1[:,:,1],f*(d1[:,:,1]**2+d2[:,:,1])),axis=1)
    c=np.zeros((len(z),6,1));c[:,0]=1
    return np.concatenate((J,c),axis=2)
def change_metric(H,F,co):
    f=F@co;e=np.exp(f[:,0]);out=np.empty_like(H);out[:,0]=e[:,None,None]*H[:,0]
    for i in range(2):
        out[:,i+1]=e[:,None,None]*(H[:,i+1]+f[:,i+1,None,None]*H[:,0])
    for ij,(i,j) in enumerate(SECOND,3):
        out[:,ij]=e[:,None,None]*(H[:,ij]+f[:,i+1,None,None]*H[:,j+1]+f[:,j+1,None,None]*H[:,i+1]+(f[:,ij]+f[:,i+1]*f[:,j+1])[:,None,None]*H[:,0])
    return out
def top_sites(values,z,count,minimum,already=()):
    ans=list(already); wanted=len(ans)+count
    for p in np.argsort(values)[::-1]:
        delta=(z[p]-z[ans]+.5)%1-.5 if ans else []
        if ans and np.min(np.linalg.norm(delta,axis=1))<minimum:continue
        ans.append(int(p))
        if len(ans)==wanted:break
    return ans
def make_templates(w,h,t,z):
    L=np.linalg.inv(np.linalg.cholesky(h[:,0]))
    T,G,N,II,c,_=shape(w)
    g,_=spectral(G,L)
    s=np.max(abs(np.log(g)),axis=(0,2))
    pair=.5*np.max(np.log(g).max(axis=0)-np.log(g).min(axis=0),axis=1)
    ids=top_sites(s,z,9,.06);ids=top_sites(pair,z,3,.045,ids)
    bend=top_sites(RADIUS*np.max(abs(c),axis=(0,2)),z,8,.055)
    centers=ids+bend
    ks=[int(np.argmin(abs(t-j/(KNOTS-1)))) for j in range(KNOTS)]
    if np.max(abs(t[ks]-np.linspace(0,1,KNOTS)))>1e-10:raise ValueError("missing world knots")
    ns=len(centers);C=np.zeros((KNOTS,ns,3));A=np.zeros((KNOTS,ns,3,3));B=A.copy();normal=C.copy()
    radii=np.r_[np.full(len(ids),1.05),np.full(len(bend),.65)]
    for k,m in enumerate(ks):
        for j,p in enumerate(centers):
            C[k,j]=w[m,p,0];normal[k,j]=N[m,p]
            pin=T[m,p].T@np.linalg.inv(G[m,p]);S=pin@II[m,p]@pin.T
            if j<len(ids):
                Q=pin@h[p,0]@pin.T+np.outer(normal[k,j],normal[k,j])
                eig,frame=np.linalg.eigh(Q)
                A[k,j]=(frame*np.clip(np.sqrt(eig)-1,-.15,.15))@frame.T
                B[k,j]=A[k,j]@S+S@A[k,j]
            else:
                B[k,j]=-.07*S
    return centers,ids,C,A,B,normal,radii
def local_field(w,c,A,B,n,r):
    out=np.zeros_like(w);d=w[:,0]-c;q=np.sum(d*d,axis=1)/r**2;inside=q<1
    if not np.any(inside):return out
    y=w[inside];v=d[inside];q=q[inside]
    U=y[:,1:3];Q1=2*np.einsum("pi,pai->pa",v,U)/r**2
    Q2=np.stack([2*np.sum(U[:,i]*U[:,j]+v*y[:,k],axis=1)/r**2 for k,(i,j) in enumerate(SECOND,3)],axis=1)
    bb=1-q;b0=bb**5;b1=-5*bb**4;b2=20*bb**3
    Bw=v@B.T;l=v@A.T+.5*np.sum(v*Bw,axis=1)[:,None]*n
    l1=U@A.T+np.einsum("pai,pi->pa",U,Bw)[:,:,None]*n
    z=np.zeros_like(y);z[:,0]=b0[:,None]*l
    z[:,1:3]=b0[:,None,None]*l1+(b1[:,None]*Q1)[:,:,None]*l[:,None]
    for k,(i,j) in enumerate(SECOND,3):
        l2=y[:,k]@A.T+(np.sum(y[:,k]*Bw,axis=1)+np.sum((U[:,i]@B.T)*U[:,j],axis=1))[:,None]*n
        z[:,k]=b0[:,None]*l2+(b1*Q1[:,i])[:,None]*l1[:,j]+(b1*Q1[:,j])[:,None]*l1[:,i]+(b1*Q2[:,k-3]+b2*Q1[:,i]*Q1[:,j])[:,None]*l
    out[inside]=z
    return out
def template(q,w,k,j):
    C,A,B,N,r=q
    return local_field(w,C[k,j],A[k,j],B[k,j],N[k,j],r[j])
def sqrt_bound(q):
    q=Fraction(q);den=2**96
    a=isqrt((q.numerator*den*den)//q.denominator)
    return Fraction(a+1,den) if a*a*q.denominator<q.numerator*den*den else Fraction(a,den)
def exact_sizes(q):
    _,A,B,N,r=q;mag=np.empty(A.shape[:2],object);lip=mag.copy()
    for k,j in np.ndindex(mag.shape):
        def norm(x):
            return sqrt_bound(sum(Fraction.from_float(float(v))**2 for v in x.flat))
        rad=Fraction.from_float(float(r[j]))
        an,bn=norm(A[k,j]),norm(B[k,j])*norm(N[k,j])
        mag[k,j]=rad*an/5+Fraction(7,200)*rad**2*bn
        lip[k,j]=an+rad*bn/2
    return mag,lip
def field_size_price(q,Z,s,mag,lip,ep):
    c=np.array([[Fraction.from_float(float(a)) for a in row] for row in Z],dtype=object)
    ss=[Fraction.from_float(float(v)) for v in s]
    D=Fraction(ep["global_D0_upper"]);M=Fraction(ep["global_material_motion_lower"]);E=Fraction(ep["global_image_motion_lower"])
    bound=(mag*np.abs(c)).sum(axis=1)
    L=(lip*np.abs(c)).sum(axis=1)+np.abs(ss)
    if ss[-1]!=0:raise ValueError("terminal scaling is constrained to zero")
    d=(1+ss[0])*D+2*bound[0]
    mat=M-bound[0]-bound[-1]-abs(ss[0])*D/2
    image=E-bound[-1]-(d-D)/2
    return dict(D0_upper=str(d),material_lower=str(mat),image_lower=str(image),ambient_Lip_upper=str(max(L)),
                endpoint_displacements=[str(bound[0]),str(bound[-1])],certified=bool(d<=Fraction(191,20) and mat>=3*d/10 and image>0 and max(L)<1))
def geometric_pairs(w,T,N,r,count=4):
    X=w[:,0];tree=cKDTree(X)
    pairs=tree.query_pairs(2*r/.95,output_type="ndarray")
    i,j=pairs.T;a=X[j]-X[i];d2=np.sum(a*a,axis=1)
    if np.any(d2<1e-20):raise ArithmeticError("distinct panel points require an explicit coincidence check")
    def panel(i,j,v):
        z=2*r*abs(np.einsum("ij,ij->i",v,N[i]))/d2
        id=np.argpartition(z,-count)[-count:];id=id[np.argsort(z[id])[::-1]]
        return [(float(z[g]),int(i[g]),int(j[g]),False) for g in id]
    near=panel(i,j,a)+panel(j,i,-a)
    plus=X+r*N;minus=X-r*N
    dist,idx=cKDTree(minus).query(plus,k=2)
    pick=(idx[:,0]==np.arange(len(X))).astype(int);at=np.arange(len(X));targets=idx[at,pick];rate=2*r/dist[at,pick]
    ids=np.argsort(rate)[-count:][::-1]
    opp=[(float(rate[i]),int(i),int(targets[i]),True) for i in ids]
    return sorted(near,reverse=True)[:count],opp
def extrema(w,H):
    T,G,N,B,K,U=shape(w)
    L=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    e,_=spectral(G,L);lr=np.log(e)
    c=RADIUS*np.abs(K);ordinary=[];cross=[]
    for t in range(len(w)):
        n,o=geometric_pairs(w[t],T[t],N[t],RADIUS)
        ordinary.append(n);cross.append(o)
    return lr,c,ordinary,cross
def stats(lr,c,o,x):
    mx=lambda a:list(map(int,np.unravel_index(a.argmax(),a.shape)))
    return dict(peak=float(abs(lr).max()),rms=float(np.sqrt(np.mean(lr**2))),focal=float(c.max()),
        rolling=max(a[0][0] for a in o),opposite=max(a[0][0] for a in x),worst_log=mx(abs(lr)),worst_focal=mx(c),
        phase_pair_log_floor=float(.5*np.max(lr.max(axis=0)-lr.min(axis=0))))
def normal_load(w,dw,n):
    q=np.cross(dw[:,1],w[:,2])+np.cross(w[:,1],dw[:,2])
    return (q-n*np.sum(q*n,axis=1,keepdims=True))/np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1,keepdims=True)
def pair_grad(w,dw,n,ids,pairs):
    ans=[]
    dn=normal_load(w,dw,n);where={int(p):k for k,p in enumerate(ids)}
    for rate,p,q,is_opp in pairs:
        i,j=where[p],where[q];a=w[j,0]-w[i,0];da=dw[j,0]-dw[i,0]
        if is_opp:
            b=-a+RADIUS*(n[i]+n[j]);db=-da+RADIUS*(dn[i]+dn[j])
            ans.append(-rate*(b@db)/(b@b))
        else:
            h=a@n[i];ans.append((2*RADIUS*np.sign(h)*(da@n[i]+a@dn[i])-2*rate*(a@da))/(a@a))
    return np.asarray(ans)
def world_update(w,t,q,c,s):
    out=w.copy();ks,frac=splines(t)
    if not np.any(c) and not np.any(s):return out
    for it,(k,u) in enumerate(zip(ks,frac)):
        for j,g in ((k,1-u),(k+1,u)):
            if g==0:continue
            out[it]+=g*s[j]*w[it]
            for b in np.flatnonzero(c[j]!=0):
                out[it]+=g*c[j,b]*template(q,w[it],j,b)
    return out
def direction(w,H,z,t,fields,q,mag,li,ep,lr,fc,ordinary,cross,exchange):
    ns=mag.shape[1];nZ=KNOTS*ns;nF=fields.shape[-1];n=nZ+KNOTS+nF+2
    S=slice(nZ,nZ+KNOTS);D=slice(S.stop,S.stop+nF);tau=n-2;geom=n-1
    matrices=[];values=[];ks,frac=splines(t)
    def extrema_ids(a,b,count):return np.unique(np.r_[np.argsort(a)[:count],np.argsort(b)[-count:]])
    for it,(k,u) in enumerate(zip(ks,frac)):
        pairs=ordinary[it][:3]+cross[it][:2]
        pairs+=list(exchange[it][1].values())
        mid=np.unique(np.r_[extrema_ids(lr[it,:,0],lr[it,:,1],18),np.argsort(fc[it].max(axis=1))[-10:],
            [p for row in pairs for p in row[1:3]],list(exchange[it][0])]).astype(int)
        Y=w[it,mid];T,G,N,II,cur,V=shape(Y)
        ev,U=spectral(G,np.linalg.inv(np.linalg.cholesky(H[mid,0])))
        count=2*len(mid);m=3*count+len(pairs)
        J=np.zeros((m,n));val=np.r_[np.log(ev).ravel(),-np.log(ev).ravel(),RADIUS*np.abs(cur).ravel(),[a[0] for a in pairs]]
        def col(yy):
            dg,db=projection(Y,yy,N)
            dl=contractions(dg,U)/ev
            dk=contractions(db,V)-cur*contractions(dg,V)
            return np.r_[dl.ravel(),-dl.ravel(),(RADIUS*np.sign(cur)*dk).ravel(),pair_grad(Y,yy,N,mid,pairs)]
        for knot,a in ((k,1-u),(k+1,u)):
            if a==0:continue
            for j in range(ns):
                J[:,knot*ns+j]=a*col(template(q,Y,knot,j))
            J[:,nZ+knot]=a*col(Y)
        f=np.repeat(fields[mid,0],2,axis=0)
        J[:count,D]=-f;J[count:2*count,D]=f;J[:2*count,tau]=-1;J[2*count:,geom]=-1
        val[2*count:]-=1.
        matrices.append(sparse.csr_matrix(J));values.append(-val)
    nc=nF
    def single(ids,coeff,right):
        v=np.zeros((1,n));v[0,ids]=coeff;matrices.append(sparse.csr_matrix(v));values.append([right])
    for k in range(KNOTS):
        single(np.arange(k*ns,(k+1)*ns),np.asarray(li[k],float),.55)
    D0=float(Fraction(ep["global_D0_upper"]));motion=float(Fraction(ep["global_material_motion_lower"]))
    single(np.r_[np.arange(ns),nZ],np.r_[2*np.asarray(mag[0],float),D0],9.55-D0-1e-9)
    single(np.r_[np.arange(ns),np.arange(nZ-ns,nZ),nZ],np.r_[np.asarray(mag[0],float),np.asarray(mag[-1],float),-D0/2],motion-3*9.55/10-1e-9)
    K,lap=metric_geometry(H,fields);lim=max(.955**-2,abs(K).max()+2e-10)
    for sign in (1,-1):
        B=-.5*sign*lap-lim*fields[:,0]
        matrices.append(sparse.hstack((sparse.csr_matrix((len(z),D.start)),sparse.csr_matrix(B),sparse.csr_matrix((len(z),2))),format="csr"));values.append(lim-sign*K)
    mat=sparse.vstack(matrices,format="csr");rhs=np.concatenate(values)
    target=np.zeros(n);target[tau]=1.;target[geom]=8.;target[:nZ]=.0004/nZ
    bounds=[(0,.8)]*nZ+[(-.004,0)]+[(-.004,.012)]*(KNOTS-2)+[(0,0)]+[(-.025,.025)]*nF+[(0,None)]*2
    sol=linprog(target,A_ub=mat,b_ub=rhs,bounds=bounds,method="highs",options={"time_limit":240.})
    if sol.x is None:raise ArithmeticError((sol.status,sol.message,mat.shape))
    print("TWO-JET LP",sol.status,mat.shape,mat.nnz,sol.x[tau],sol.x[geom],flush=True)
    return sol.x[:nZ].reshape(KNOTS,ns),sol.x[S],sol.x[D],dict(status=sol.status,peak_prediction=float(sol.x[tau]),geometric_slack=float(sol.x[geom]),rows=mat.shape[0],nnz=mat.nnz)
def finite_check(w,h,t,q,co,s):
    it=len(t)//3;p=np.arange(0,w.shape[1],31)
    y=w[it,p];T,G,N,II,c,V=shape(y)
    L=np.linalg.inv(np.linalg.cholesky(h[p,0]));ev,U=spectral(G,L)
    step=world_update(y[None],t[it:it+1],q,co,s)[0]-y
    dg,db=projection(y,step,N)
    dlog=contractions(dg,U)/ev
    dk=contractions(db,V)-c*contractions(dg,V)
    def val(sign):
        _,gg,_,_,cc,_=shape(y+sign*1e-4*step);ee,_=spectral(gg,L);return np.log(ee),cc
    a,b=val(1),val(-1)
    nonrepeat=np.ptp(c,axis=1)>1e-5;fixed=np.ptp(np.log(ev),axis=1)>1e-5
    return [float(abs((a[0]-b[0])[fixed]/2e-4-dlog[fixed]).max()),float(abs((a[1]-b[1])[nonrepeat]/2e-4-dk[nonrepeat]).max())]
def main():
    origin=json.loads(file("physical",".json").read_text());reg=json.loads(file("common",".json").read_text())
    if reg.get("accepted_mode")!="target_only" or not origin["complete"] or not origin["best"]:
        raise ValueError("require exactly the returned physical torus and its selected target-only correction")
    with np.load(file("common",".npz")) as d:
        w=d["final_six"];h=d["final_common_two"];z=d["material"];t=d["phases"]
    if w.shape!=(241,2125,6,3) or h.shape!=(2125,6,2,2):raise ValueError(("changed material bank",w.shape,h.shape))
    ep=origin["best"]["directed_endpoints"]
    centers,metric_ids,C,A,B,n,r=make_templates(w,h,t,z)
    q=(C,A,B,n,r);F=density(z,metric_ids);mag,li=exact_sizes(q)
    lr,fc,ordinary,cross=extrema(w,h);parent=stats(lr,fc,ordinary,cross)
    if abs(parent["peak"]-reg["free_smooth_density_on_unmoved_parent"]["peak"])>1e-8:
        raise ValueError(("the reconstructed input metric differs",parent))
    print("GENUINE AMBIENT BASIS",centers,parent,flush=True)
    exchange=[[set(),{}] for _ in t];baseline=max(parent["focal"],parent["rolling"],parent["opposite"])
    result=dict(source_world=48241234598,source_common=48244742795,baseline=parent,centers=centers,physical_radii=list(r),trials=[],directions=[],selected=None)
    def register(c2,l2,o2,x2):
        for j in range(len(t)):
            ix=np.argsort(np.max(abs(l2[j]),axis=1))[-6:];iy=np.argsort(c2[j].max(axis=1))[-5:]
            exchange[j][0].update(map(int,np.r_[ix,iy]))
            # Linearize every new pair at the parent, including its sign and its native normal.
            N=unit(np.cross(w[j,:,1],w[j,:,2]));X=w[j,:,0]
            for _,a,b,o in [*o2[j][:2],*x2[j][:2]]:
                delta=X[b]-X[a]
                if o:
                    val=2*RADIUS/np.linalg.norm(-delta+RADIUS*(N[a]+N[b]))
                else:
                    val=2*RADIUS*abs(delta@N[a])/(delta@delta)
                exchange[j][1][(a,b,o)]=(float(val),a,b,o)
    def write():
        Path(OUT+".json").write_text(json.dumps(result,indent=2))
    best=None;write()
    for turn in range(2):
        Z,S,D,meta=direction(w,h,z,t,F,q,mag,li,ep,lr,fc,ordinary,cross,exchange)
        meta["true_joint_derivative_errors"]=finite_check(w,h,t,q,Z,S)
        if max(meta["true_joint_derivative_errors"])>2e-5:raise ArithmeticError(("world tangent/focal variation",meta))
        result["directions"].append(meta);write()
        for alpha in (1.,.5,.25,.125):
            cc=alpha*Z;ss=alpha*S;dd=alpha*D
            money=field_size_price(q,cc,ss,mag,li,ep)
            if not money["certified"]:
                result["trials"].append(dict(turn=turn,alpha=alpha,endpoint_certificate=money));continue
            y=world_update(w,t,q,cc,ss);hnew=change_metric(h,F,dd)
            l2,c2,o2,x2=extrema(y,hnew);p=stats(l2,c2,o2,x2)
            K,_=metric_geometry(hnew,F);km=float(abs(K).max())
            entry=dict(turn=turn,alpha=alpha,actual=p,endpoint_certificate=money,held_abs_K=km)
            result["trials"].append(entry);write();print("ACTUAL WORLD TWO-JET",turn,alpha,p,km,flush=True)
            if alpha>=.5:register(c2,l2,o2,x2)
            physical=float(abs(y-w).max());geom=max(p["focal"],p["rolling"],p["opposite"])
            better=physical>1e-8 and all(p[key]<=max(1.,parent[key])+3e-7 for key in ("focal","rolling","opposite")) and km<1/RADIUS**2
            better &= (p["peak"]<parent["peak"]-1e-6 and geom<=baseline+1e-7) or (geom<baseline-2e-5 and p["peak"]<=parent["peak"]+5e-5)
            score=(p["peak"]+3*max(0.,geom-1),p["rms"])
            if better and (best is None or score<best):
                best=score
                result["selected"]=dict(**entry,nonzero_world_jet=physical,max_world_coefficient=float(abs(cc).max()))
                np.savez_compressed(OUT+".npz",final_six=y,final_common_two=hnew,material=z,phases=t,
                    centers=C,world_linear=A,world_quadratic=B,world_normal=n,radii=r,
                    selected_material_indices=centers,positive_physical_coefficients=cc,similarity_increment=ss,
                    metric_centers=metric_ids,log_density_coefficients=dd)
                write()
        if best is not None:break
    result["completed"]=True;write()
    print("FINISHED LOCAL WORLD",json.dumps(dict(parent=parent,selected=result["selected"],directions=result["directions"])),flush=True)
if __name__=="__main__":
    main()
