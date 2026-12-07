"""Two entire nonrotational polar disks, rational relative pose, and every ordered hard gate."""
from pathlib import Path
import importlib.util
import json
import math
import sys
import numpy as np
from flint import arb,ctx
from numba import njit
ctx.prec=144
def mod(f):
    s=importlib.util.spec_from_file_location(f,Path(__file__).with_name(f+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
k=mod("r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent")
norm2=k.d2
S=1000000;L=100000000;R=375000;C=-1.05
def ri(a,b):return arb(a).union(arb(b))
def approx(v,m):
    a=round(float(v.mid())*m);b=math.ceil(float(abs(v-arb(a)/m).upper())*m)+2
    if not abs(v-arb(a)/m)<arb(b)/m:raise ArithmeticError("bad integer approximation")
    return a,b
def up(v):
    b=math.ceil(float(v.upper())*S)+2
    if not v<arb(b)/S:raise ArithmeticError("outward upper")
    return b
def lower(v):return -up(-v)
def radial():
    P,J,c=arb(0),arb(0),arb(".35")
    C2=arb("1.1025");h=arb(1)/1600
    tab=[];err=[0,0];eq=arb(4)/L;ex=arb(0)
    for j in range(1200):
        a=arb(j)/1600;b=arb(j+1)/1600
        # P<=s, P>=s-C^2s^3/6, and 0<=J=1-p<=C^2s^2/2.
        top_ratio=C2*b/(2*(1-C2*b*b/6))
        Jhi=J.upper()+h*C2*b;Phi=P.upper()+h
        chi=c.upper()*(2*top_ratio*h).exp()
        if not chi<arb(".6"):raise ArithmeticError("lost ellipticity")
        rlo=J.lower()/Phi
        rhi=top_ratio if not j else min(top_ratio,Jhi/P.lower())
        cr=ri(c.lower(),chi)
        cm,ec=approx(cr,L)
        tab.append(cm)
        # The skew generator changes by c alone. Its two rounded trigonometric
        # products and rounding of the c midpoint contribute <=8/L in spectral norm.
        bn=arb("1.65");step_err=arb("1.002")*(h*(arb(ec+8)/L)+h*h*bn*bn/2)+arb(2)/L
        ex+=h*eq+h*h*bn/2+arb(1)/L
        eq+=step_err
        P,J,c=P+h*(1-ri(J.lower(),Jhi)),J+h*ri(P.lower(),Phi)*(C2-cr*cr),c+h*2*cr*ri(rlo,rhi)
    p=1-J;B=arb("1.05")+c
    strong=arb("-1.05")-c
    d=p*strong*strong+2*c*strong
    if not (B<arb("1.52") and p>arb(".74") and d>arb(".30") and (arb(".75")*B).cos()>arb(".41")):
        raise ArithmeticError(f"Gauss cap {B} {p} {d}")
    return np.array(tab,dtype=np.int64),up(eq),up(ex),dict(P=[lower(P)/S,up(P)/S],p=[lower(p)/S,up(p)/S],
          c=[lower(c)/S,up(c)/S],positive_gauss_numerator=lower(d)/S,peak_shape=up(B)/S,
          min_K=lower(C2-c*c)/S,world_rotation_error=up(eq)/S,world_position_error=up(ex)/S)
def pose():
    w,x,y,z=[5363966,-8437649,-113545,-145128]
    den=w*w+x*x+y*y+z*z
    rows=[[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
          [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
          [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]]
    Q=np.array([[(v*L+den//2)//den for v in row] for row in rows],dtype=np.int64)
    return Q,np.array([7601,2170633,-1171403],dtype=np.int64)
def receiver():
    cs,eq,ex,rep=radial()
    vals=np.array([[approx(f(arb(j)*2*arb.pi()/512),L)[0] for j in range(512)]
                   for f in [lambda v:v.cos(),lambda v:v.sin(),lambda v:(2*v).cos(),lambda v:(2*v).sin()]])
    co,si,a2,b2=vals
    T=np.stack((co,si,0*co),axis=-1);E=np.stack((-si,co,0*co),axis=-1)
    N=np.stack((0*co,0*co,0*co+L),axis=-1);X=np.zeros_like(T);points=[];normals=[]
    Q,t=pose()
    for i in range(1201):
        if i%8==0:
            points.append(k.rounded_div(k.rounded_div(X@Q.T,L),100)+t)
            normals.append(k.rounded_div(k.rounded_div(N@Q.T,L),100))
        if i==1200:break
        nu=-105000000-k.rounded_div(cs[i]*a2,L)
        m=k.rounded_div(cs[i]*b2,L)
        den=1600*L
        X,T,E,N=(X+k.rounded_div(T,1600),T+k.rounded_div(nu[:,None]*N,den),
                 E+k.rounded_div(m[:,None]*N,den),N-k.rounded_div(nu[:,None]*T+m[:,None]*E,den))
    X=np.stack(points);N=np.stack(normals)
    # Entire Voronoi cells, including the true cut.  The global P bound .69 is
    # checked above; the factor is valid on every polar layer by monotonicity.
    if rep['P'][1]>=.69:raise ArithmeticError("azimuth speed")
    ds=2501;du=6140
    ell=ds+(690000*du+S-1)//S+3
    epos=np.full(X.shape[:2],ex+ell+8,np.int64)
    enorm=np.full(X.shape[:2],eq+(1520000*ell+S-1)//S+8,np.int64)
    return X.reshape(-1,3),N.reshape(-1,3),epos.ravel(),enorm.ravel(),rep
@njit
def check(x,y,ex,ey,tree,idx,threshold,upper):
    counts=np.zeros(3,np.int64);sample=-1
    for i in range(len(x)):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1
        while sp:
            sp-=1;n=tree[stack[sp]];d=0
            for j in range(3):
                if upper:t=max(abs(x[i,j]-n[j]),abs(x[i,j]-n[j+3]))
                else:t=max(0,n[j]-x[i,j],x[i,j]-n[j+3])
                d+=t*t
            lim=threshold-ex[i] if upper else threshold+ex[i]
            if (upper and d<lim*lim) or (not upper and d>lim*lim):counts[0]+=1;continue
            if n[6]:
                stack[sp]=n[7];stack[sp+1]=n[8];sp+=2;continue
            for v in range(n[7],n[8]):
                j=idx[v];diff=x[i]-y[j];d=norm2(diff)
                lim=threshold-ex[i]-ey[j] if upper else threshold+ex[i]+ey[j]
                if (upper and d<lim*lim) or (not upper and d>lim*lim):counts[1]+=1
                else:counts[2]+=1;sample=i
    return counts,sample
@njit
def tangent(a,ae,b,be,tr,boxes,ids,threshold):
    bad=0;sample=-1;counts=np.zeros(2,np.int64)
    for i in range(a.shape[1]):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1
        while sp:
            sp-=1;nid=stack[sp];node=tr[nid];prune=False
            for h in range(2):
                for q in range(2):
                    v=a[h,i];box=boxes[q,nid];dd=0
                    for j in range(3):
                        t=max(0,box[j]-v[j],v[j]-box[j+3]);dd+=t*t
                    if dd>(threshold+ae[i])**2:prune=True
            if prune:counts[0]+=1;continue
            if node[6]:
                stack[sp]=node[7];stack[sp+1]=node[8];sp+=2;continue
            for jj in range(node[7],node[8]):
                j=ids[jj];best=0
                for h in range(2):
                    for q in range(2):best=max(best,norm2(a[h,i]-b[q,j]))
                if best<=(threshold+ae[i]+be[j])**2:bad+=1;sample=i
                else:counts[1]+=1
    return counts,bad,sample
def shifted(x,n,ex,en,i):
    return x+k.rounded_div(i*R*n,S),ex+k.ceildiv(abs(i)*R*en,S)+2
def main(inp,out,job):
    dest=Path(out);dest.mkdir(exist_ok=True,parents=True)
    old,nrad,_=k.recover(inp,32800,25300)
    X,N,dx,dn,rr=receiver()
    x,n,ex,en=old[:,:3],-old[:,3:6],old[:,12],old[:,13]
    job=int(job);result=dict(job=job,receiver=rr)
    if job==0:
        # For each tree the floating splitter only chooses its partition.
        # Exact integer bounds and actual leaf points do all pricing.
        for i,j,threshold,upper in [(0,0,1180000,False),(-1,-1,3700000-2*R,True)]:
            a,ae=shifted(x,n,ex,en,i);b,be=shifted(X,N,dx,dn,j)
            tr,ids=k.tree(b,be);c,example=check(a,b,ae,be,tr,ids,threshold,upper)
            result[str((i,j))]=[c.tolist(),int(example)]
    elif job==1:
        for i,j in [(-1,0),(1,0),(0,-1),(0,1),(1,-1),(-1,1)]:
            a,ae=shifted(x,n,ex,en,i);b,be=shifted(X,N,dx,dn,j)
            tr,ids=k.tree(b,be);c,example=check(a,b,ae,be,tr,ids,R*(abs(i)+abs(j))+40000,False)
            result[str((i,j))]=[c.tolist(),int(example)]
    else:
        aa=[];bb=[]
        for sg in [-1,1]:
            av,ae=shifted(x,n,ex,en,sg);bv,be=shifted(X,N,dx,dn,sg);aa.append(av);bb.append(bv)
        a,b=np.stack(aa),np.stack(bb)
        tr,ids=k.tree(X,dx);boxes=np.empty((2,len(tr),6),np.int64)
        for nid in range(len(tr)-1,-1,-1):
            node=tr[nid]
            if node[6]:
                boxes[:,nid,:3]=np.minimum(boxes[:,node[7],:3],boxes[:,node[8],:3])
                boxes[:,nid,3:]=np.maximum(boxes[:,node[7],3:],boxes[:,node[8],3:])
            else:
                g=ids[node[7]:node[8]]
                boxes[:,nid,:3]=np.min(b[:,g]-be[g][None,:,None],axis=1)
                boxes[:,nid,3:]=np.max(b[:,g]+be[g][None,:,None],axis=1)
        counts,bad,exi=tangent(a,ae,b,be,tr,boxes,ids,4*R+40000)
        result["tangent"]=[counts.tolist(),int(bad),int(exi)]
        np.savez_compressed(dest/"complete-positive-lower-directed-cell-enclosures.npz",X=X,N=N,position_error=dx,normal_error=dn,
                           rational_quaternion=np.array([5363966,-8437649,-113545,-145128]),center_microunits=np.array([7601,2170633,-1171403]))
    (dest/f"strict-real-two-disk-{job}.json").write_text(json.dumps(result,indent=2)+"\n")
    print("TWO_POSITIVE_DIRECTED",json.dumps(result),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
