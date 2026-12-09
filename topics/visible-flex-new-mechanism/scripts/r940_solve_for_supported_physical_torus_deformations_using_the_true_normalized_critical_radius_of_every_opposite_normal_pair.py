"""Use the critical inverse radius of opposite normal centers on the selected physical torus."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,fmpq,ctx
import r940_move_the_returned_full_torus_with_local_ambient_tangent_stretches_and_curvature_compensation_on_its_actual_worst_patches as base
R=.9531
D_LIMIT=9.531
OUTPUT="critical-opposite-radius-and-induced-physical-corrections-on-the-selected-full-torus"
previous_pairs=base.geometric_pairs
previous_sizes=base.exact_sizes
def opposite(X,N,p,q):
    d=X[q]-X[p];L=np.sum(d*d,axis=-1)
    a=abs(np.sum(d*(N[p]+N[q]),axis=-1))
    b2=np.sum((N[p]-N[q])**2,axis=-1)
    if np.min(L)<=0:raise ArithmeticError("coincident distinct material points")
    return (a+np.hypot(a,np.sqrt(L*b2)))/L
def critical_pairs(w,T,N,r,count=4):
    near,_=previous_pairs(w,T,N,r,count)
    X=w[:,0]
    for ratio in (.985,.965,.925,.85,.6,.3,.05):
        check=r/ratio
        A=cKDTree(X+check*N);B=cKDTree(X-check*N)
        # A strict failure at this radius appears in the two tree neighborhoods.
        # Expansion allows for rounding of the numerical tree operation.
        coo=A.sparse_distance_matrix(B,2*check*(1+4e-12),output_type="coo_matrix")
        i,j=coo.row,coo.col;mask=i!=j;i=i[mask];j=j[mask]
        if not len(i):continue
        key=np.unique(np.minimum(i,j)*len(X)+np.maximum(i,j));i,j=key//len(X),key%len(X)
        v=r*opposite(X,N,i,j);eligible=np.flatnonzero(v>=ratio+1e-9)
        if len(eligible)>=count:
            ids=eligible[np.argsort(v[eligible])[-count:][::-1]]
            return near,[(float(v[a]),int(i[a]),int(j[a]),True) for a in ids]
    raise ArithmeticError("four largest critical radii were not isolated above the search cutoff")
def derivative(w,dw,n,ids,pairs):
    out=[];dn=base.normal_load(w,dw,n);lu={int(p):j for j,p in enumerate(ids)}
    for rate,p,q,opp in pairs:
        i,j=lu[p],lu[q];d=w[j,0]-w[i,0];dd=dw[j,0]-dw[i,0];L=d@d
        if opp:
            ss=n[i]+n[j];mm=n[i]-n[j];a=abs(d@ss);sg=np.sign(d@ss);rho=rate/R
            da=sg*(dd@ss+d@(dn[i]+dn[j]));db=2*mm@(dn[i]-dn[j])
            out.append(R*(2*rho*da+db-2*rho**2*(d@dd))/(2*(rho*L-a)))
        else:
            out.append((2*R*np.sign(d@n[i])*(dd@n[i]+d@dn[i])-2*rate*(d@dd))/L)
    return np.asarray(out)
def translate(w,v,c,r):
    out=np.zeros_like(w);a=w[:,0]-c;q=np.sum(a*a,axis=1)/r**2;i=q<1
    if not i.any() or not v.any():return out
    a=a[i];q=q[i];h=w[i];T=h[:,1:3];d=2*np.einsum("pi,pai->pa",a,T)/r**2
    f=1-q;val=(1+5*q)*f**5;first=-30*q*f**4;second=-30*f**3*(1-5*q)
    b=np.empty((len(q),6));b[:,0]=val;b[:,1:3]=first[:,None]*d
    for k,(u,j) in enumerate(base.SECOND,3):
        d2=2*np.sum(T[:,u]*T[:,j]+a*h[:,k],axis=1)/r**2
        b[:,k]=first*d2+second*d[:,u]*d[:,j]
    out[i]=b[:,:,None]*v
    return out
def templates(q,w,k,j):
    C,A,B,N,r,V=q
    return base.local_field(w,C[k,j],A[k,j],B[k,j],N[k,j],r[j])+translate(w,V[k,j],C[k,j],r[j])
def sizes(q):
    C,A,B,N,r,V=q;mag,lip=previous_sizes(q[:5])
    for k,j in np.ndindex(mag.shape):
        n=base.sqrt_bound(sum(Q.from_float(float(a))**2 for a in V[k,j]))
        rad=Q.from_float(float(r[j]));mag[k,j]+=n;lip[k,j]+=5*n/(2*rad)
    return mag,lip
def skew(v):
    x,y,z=v
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def extend(w,z,t,q,reg,opp):
    C,A,B,N,r=q
    pairs=sorted(((v,k,p,j) for k,line in enumerate(opp) for v,p,j,_ in line),reverse=True)
    chosen=[]
    for _,it,i,j in pairs:
        def dist(a,b):
            return np.linalg.norm((z[a]-z[b]+.5)%1-.5)
        if all(min(dist(i,a)+dist(j,b),dist(i,b)+dist(j,a))>.06 for _,a,b in chosen):
            chosen.append((it,i,j))
            if len(chosen)==5:break
    ns=2*len(chosen);extra=(base.KNOTS,ns)
    cx=np.zeros(extra+(3,));nx=cx.copy();v=cx.copy();ma=np.zeros(extra+(3,3));mb=ma.copy()
    tim=[int(np.argmin(abs(t-k/(base.KNOTS-1)))) for k in range(base.KNOTS)]
    for k,at in enumerate(tim):
        T,G,n,II,_,_=base.shape(w[at])
        for sh,(_,i,j) in enumerate(chosen):
            d=w[at,j,0]-w[at,i,0];ell=np.linalg.norm(d);rho=opposite(w[at,:,0],n,np.array([i]),np.array([j]))[0]
            plus=n[i]+n[j];minus=n[i]-n[j];sg=np.sign(d@plus);gd=2*rho*sg*plus-2*rho*rho*d
            for side,p in enumerate((i,j)):
                f=2*sh+side;cx[k,f]=w[at,p,0];nx[k,f]=n[p]
                if ell<.5:
                    pin=T[p].T@np.linalg.inv(G[p]);S=pin@II[p]@pin.T
                    mb[k,f]=-.11*S
                else:
                    delta=(1-2*side)*gd
                    v[k,f]=.035*delta/max(np.linalg.norm(delta),1e-9)
                    gn=-(2*rho*sg*d+(1-2*side)*2*minus);gn-=n[p]*(n[p]@gn)
                    rot=.045*gn/max(np.linalg.norm(gn),1e-9)
                    ma[k,f]=skew(np.cross(n[p],rot))
    ans=tuple(np.concatenate((a,b),axis=1) for a,b in ((C,cx),(A,ma),(B,mb),(N,nx)))
    return (*ans,np.r_[r,np.full(ns,.8)],np.concatenate((np.zeros_like(C),v),axis=1)),[p for _,i,j in chosen for p in (i,j)],chosen
def fraction_float(x):
    q=Q.from_float(float(x));return arb(fmpq(q.numerator,q.denominator))
def inverse_interval(w,i,j):
    def vec(x):return [fraction_float(a) for a in x]
    def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def N(a):
        h=cross(vec(a[1]),vec(a[2]));l=dot(h,h).sqrt()
        return [v/l for v in h]
    n,m=N(w[i]),N(w[j]);d=[a-b for a,b in zip(vec(w[j,0]),vec(w[i,0]))]
    D=dot(d,d);a=abs(dot(d,[x+y for x,y in zip(n,m)]));v=[x-y for x,y in zip(n,m)]
    inv=(a+(a*a+D*dot(v,v)).sqrt())/D
    return str(inv),str(arb(fmpq(9531,10000))*inv)
def fd_contact(w,t,q,Z,s,pairs):
    hits=sorted(((a[0][0],k) for k,a in enumerate(pairs)),reverse=True)
    for _,it in hits:
        row=pairs[it][0];p,j=row[1:3];idx=np.array([p,j]);y=w[it,idx];n=base.unit(np.cross(y[:,1],y[:,2]))
        d=base.world_update(y[None],t[it:it+1],q,Z,s)[0]-y
        deriv=derivative(y,d,n,idx,[row])[0]
        if abs(deriv)<1e-8:continue
        def val(h):
            a=y+h*d;N=base.unit(np.cross(a[:,1],a[:,2]));return R*opposite(a[:,0],N,np.array([0]),np.array([1]))[0]
        return dict(phase=int(it),pair=list(map(int,idx)),derivative=float(deriv),error=float(abs((val(2e-4)-val(-2e-4))/4e-4-deriv)))
    return dict(derivative=None,nonzero_verified=False)
def run():
    ctx.prec=170
    before=json.loads(base.file("selected",".json").read_text());node=before["selected"]
    money=node["endpoint_certificate"]
    if not before["completed"] or not money["certified"] or Q(money["D0_upper"])>Q(9531,1000):
        raise ValueError("this working radius requires the selected smaller-diameter body")
    with np.load(base.file("selected",".npz")) as f:
        w=f["final_six"];h=f["final_common_two"];z=f["material"];t=f["phases"]
    base.RADIUS=R;base.geometric_pairs=critical_pairs;base.pair_grad=derivative;base.template=templates
    lr,fc,ordinary,cross=base.extrema(w,h);parent=base.stats(lr,fc,ordinary,cross)
    centers,mids,C,A,B,n,r=base.make_templates(w,h,t,z)
    q,extra,work=extend(w,z,t,(C,A,B,n,r),centers,cross);centers+=extra;F=base.density(z,mids);mag,li=sizes(q)
    ep={k:money[v] for k,v in zip(("global_D0_upper","global_material_motion_lower","global_image_motion_lower"),("D0_upper","material_lower","image_lower"))}
    def hits(W,x):
        a=sorted([(line[0][0],it,*line[0][1:3]) for it,line in enumerate(x)],reverse=True)[:6]
        return [dict(phase=int(i),p=int(j),q=int(k),rate=v,coordinate_separation=float(np.linalg.norm(W[i,j,0]-W[i,k,0])),directed_binary=inverse_interval(W[i],j,k)) for v,i,j,k in a]
    out=dict(parent_run=48246307709,r=R,D_limit=D_LIMIT,baseline=parent,critical_sites=hits(w,cross),pose_pairs=work,selected=None,trials=[])
    print("TRUE INVERSE RADIUS AT NEW PARENT",json.dumps(out),flush=True)
    write=lambda:Path(OUTPUT+".json").write_text(json.dumps(out,indent=2))
    write()
    source=getsource(base.direction).replace("9.55","D_LIMIT")
    scope=dict(base.__dict__,D_LIMIT=D_LIMIT);exec(source,scope)
    exchange=[[set(),{}] for _ in t];best=None
    for turn in range(2):
        co,ss,dm,info=scope["direction"](w,h,z,t,F,q,mag,li,ep,lr,fc,ordinary,cross,exchange)
        info["contact_FD"]=fd_contact(w,t,q,co,ss,cross);print("TRUE CONTACT VARIATION",info,flush=True)
        if "error" in info["contact_FD"] and info["contact_FD"]["error"]>1e-5:raise ArithmeticError(info)
        out.setdefault("steps",[]).append(info)
        for alpha in (1.,.5,.25,.125):
            a=alpha*co;s=alpha*ss;c=alpha*dm
            bud=base.field_size_price(q,a,s,mag,li,ep)
            if not bud["certified"] or Q(bud["D0_upper"])>Q(9531,1000):continue
            Y=base.world_update(w,t,q,a,s);H=base.change_metric(h,F,c)
            ln,kn,on,xn=base.extrema(Y,H);price=base.stats(ln,kn,on,xn)
            curvature=float(abs(base.metric_geometry(H,F)[0]).max());score=price["peak"]+.4*price["rms"]+4*max(0.,max(price[x] for x in ("focal","rolling","opposite"))-1)
            trial=dict(turn=turn,alpha=alpha,price=price,endpoint_certificate=bud,target_max_K=curvature)
            print("NORMALIZED COMPLETE PHYSICAL STEP",turn,alpha,price,flush=True)
            out["trials"].append(trial)
            for k in range(len(t)):
                exchange[k][0].update(map(int,np.r_[np.argsort(abs(ln[k]).max(axis=1))[-8:],np.argsort(kn[k].max(axis=1))[-5:]]))
                for _,i,j,isopp in on[k][:2]+xn[k][:2]:
                    X=w[k,:,0];N=base.unit(np.cross(w[k,:,1],w[k,:,2]));d=X[j]-X[i]
                    rate=R*opposite(X,N,np.array([i]),np.array([j]))[0] if isopp else 2*R*abs(d@N[i])/(d@d)
                    exchange[k][1][(i,j,isopp)]=(float(rate),i,j,isopp)
            phys=float(abs(Y-w).max());deficit=lambda q:max(q[key] for key in ("focal","rolling","opposite"))
            succeed=phys>1e-8 and curvature<1/R**2 and all(price[key]<=max(1.,parent[key])+1e-7 for key in ("focal","rolling","opposite"))
            succeed &= (price["peak"]<parent["peak"]-1e-6) or (deficit(price)<deficit(parent)-1e-5 and price["peak"]<parent["peak"]+4e-5)
            if succeed and (best is None or score<best):
                best=score;out["selected"]=dict(**trial,actual_world_change=phys,binary_contact=hits(Y,xn))
                np.savez_compressed(OUTPUT+".npz",final_six=Y,final_common_two=H,material=z,phases=t,
                      centers=q[0],linear=q[1],quadratic=q[2],normal=q[3],support=q[4],translation=q[5],
                      physical_coefficients=a,scale_increment=s,metric_coefficients=c,metric_centers=mids)
            write()
        if best is not None:break
    out["completed"]=True;write()
    print("SELECTED NORMALIZED PHYSICAL TORUS",json.dumps(out["selected"]),flush=True)
if __name__=="__main__":
    run()
