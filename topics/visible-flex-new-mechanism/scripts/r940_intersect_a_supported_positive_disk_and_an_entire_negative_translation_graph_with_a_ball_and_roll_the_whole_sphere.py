"""Directed complete moving sphere with two true isometric material patches of opposite curvature."""
from pathlib import Path
import json, sys
import numpy as np
from scipy.special import ellipeinc
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb as A, ctx
ctx.prec=125
OUT=Path('whole');OUT.mkdir(exist_ok=True)
def rat(a,b=1):return A(a)/b
R=rat(89,200);S=rat(23,25);E=rat(3,50);Q=rat(27,500);I=A(1)
ZERO=A(0)
def box(lo,hi):
    return A((lo+hi)/2,(hi-lo)/2)
def sq(a):
    return (a**2).nonnegative_part()
def norm(a):
    return sum(sq(x) for x in a).sqrt()
def parms(t):
    return (1-t)/6+8*t,(1-t)/10+10*t,rat(9,5)+t,-rat(51,100)-rat(39,100)*t,rat(177,100)+rat(9,100)*t
def cap(t,r2,c2):
    l,mu,h,cz,b=parms(t)
    c=l+1/l;e=1-r2
    x2=r2*c2;y2=r2*(1-c2)
    z=l*x2+y2/l;d=1-c*z
    if not d>0:return None
    w=d.sqrt(); fx=32*(1-r2/3-2*z*l/3);fy=32*(1-r2/3-2*z/(3*l))
    fz=-rat(64,3)*z*(1+w+d)/(1+w)
    nx=2*w*l/e;ny=2*w/(l*e);nz=2*d/e-1
    return x2,y2,fx,fy,fz,nx,ny,nz,d
def ell(v,k,n=0):
    if n==0:
        return v*box((1-sq(k)).sqrt(),I)
    return sum((1-sq(k*(2*v*box(rat(i,n),rat(i+1,n))).sin())).sqrt() for i in range(n))*v/n
def sadd(t,x,y,n=0):
    l,mu,h,cz,b=parms(t);p=E*(2*x).sin();q=-E*(2*y).sin()
    a=(1-sq(mu*p)).sqrt();bb=(1-sq(q/mu)).sqrt();d=(1-sq(p*q)).sqrt()
    f=(S*ell(x,E*mu,n),S*ell(y,E/mu,n),-h+S*E/2*(mu*(1-(2*x).cos())-(1-(2*y).cos())/mu))
    return f,(mu*p*bb/d,a*q/(mu*d),-a*bb/d),mu*bb/a
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def posgate(t,s,v,end=False):
    l,mu,h,cz,b=parms(t);w=cap(t,Q**2*s,v)
    if w is None:return False
    x2,y2,fx,fy,fz,nx,ny,nz,d=w
    dx=fx-R*nx;dy=fy-R*ny;dz=fz-R*nz-cz
    hsup=x2*nx*dx+y2*ny*dy+nz*dz
    nh=(x2*sq(nx)+y2*sq(ny)).nonnegative_part().sqrt()
    top=-h+S*E*mu+R;beta=top-cz
    if end:return hsup-b*y2.nonnegative_part().sqrt()*ny>rat(1,4)
    if not (nz>0 and beta<0):return False
    if not sq(b)>sq(beta):return False
    sep=hsup-nh*(sq(b)-sq(beta)).sqrt()-nz*beta
    return (hsup>rat(1,50) and sep>rat(1,25) and dz+cz-top>rat(1,5)
            and sq(b)-x2*sq(dx)-y2*sq(dy)-sq(dz)>rat(1,20))
def neggate(t,x,y,star=False):
    l,mu,h,cz,b=parms(t)
    if not mu>0 or not E*mu<1 or not E/mu<1:return False
    F,N,v=sadd(t,x,y)
    off=[F[i]-R*N[i]-(cz if i==2 else 0) for i in range(3)]
    rad=sum(sq(v) for v in off)
    if not star:return sq(b)-rad>rat(1,12)
    return rad>sq(b) or dot(off,N)>rat(1,10)
def sweep(fun,one):
    # Unit variables have dyadic endpoints, including all material edges and both times.
    stack=[((0,1,1),(0,1,1),(0,1,1),0)];count=0;deep=0
    while stack:
        *dimensions,depth=stack.pop();deep=max(deep,depth);count+=1
        args=[box(rat(a,d),rat(b,d)) for a,b,d in dimensions]
        if one=='top':ok=fun(*args)
        elif one=='end':ok=fun(1-args[0]/50,args[1],args[2],True)
        elif one=='square':ok=fun(args[0],rat(18,25)*args[1],rat(3,4)*args[2])
        else:ok=fun(args[0],3*args[1],3*args[2],True)
        if ok:continue
        if depth>=72:raise ValueError((one,dimensions))
        j=depth%3;a,b,d=dimensions[j]
        for r in ((2*a,a+b,2*d),(a+b,2*b,2*d)):
            ds=dimensions.copy();ds[j]=r;stack.append((*ds,depth+1))
    return dict(boxes=count,depth=deep)
def signed_marks():
    def marks(t):
        f=[]
        for v in (I,ZERO):
            x2,y2,fx,fy,fz,*_=cap(t,Q**2,v)
            f.append([x2.sqrt()*fx,y2.sqrt()*fy,fz])
        g,_,_=sadd(t,rat(18,25),rat(3,4),512)
        sign=1 if t==0 else -1
        f.extend([[sign*g[0],sign*g[1],g[2]],[sign*g[0],-sign*g[1],g[2]]])
        return f
    f,g=marks(ZERO),marks(I);weight=[rat(1,8)]*2+[rat(3,8)]*2
    m=[sum(w*v[2] for w,v in zip(weight,fg)) for fg in (f,g)]
    cs=[sum(w*x[j]*y[j] for w,x,y in zip(weight,f,g))-(m[0]*m[1] if j==2 else 0) for j in range(3)]
    rms=(sum(w*(dot(x,x)+dot(y,y)) for w,x,y in zip(weight,f,g))-sum(sq(a) for a in m)-2*sum(abs(v) for v in cs)).sqrt()
    if not rms>rat(161,100):raise ValueError(('eight marked material points',rms))
    return {'eight_mark_O3':str(rms),'covariance_diagonal':[str(v) for v in cs]}
def integral(n):
    # Integrals over the *whole* two retained material domains, evaluated at both endpoints.
    out=[[A(0) for j in range(4)] for k in range(2)]
    for i in range(n):
        r=Q*box(rat(i,n),rat(i+1,n))
        x=rat(18,25)*box(rat(i,n),rat(i+1,n))
        for j in range(n):
            u=A.pi()/2*box(rat(j,n),rat(j+1,n));v=sq(u.cos());r2=sq(r)
            xx,yy,*_=cap(ZERO,r2,v);eta=1-r2
            ca,cb=[cap(t,r2,v) for t in (ZERO,I)]
            l,k=rat(1,6),rat(8)
            tr=((l/k+k/l)*eta-2*l*k*xx-2*yy/(l*k))/(ca[-1]*cb[-1]).sqrt()
            gd=4/eta**2*(2-tr)*r*Q*2*A.pi()/n**2
            def ch(c):
                x2,y2,fx,fy,fz,nx,ny,nz,d=c
                return x2*fx*nx+y2*fy*ny+(fz+rat(7,10))*nz
            for a,val in enumerate((I,ch(ca)+ch(cb),ca[-2],cb[-2])):out[0][a]+=gd*val
            y=rat(3,4)*box(rat(j,n),rat(j+1,n));p=E*(2*x).sin();q=-E*(2*y).sin()
            fa,na,va=sadd(ZERO,x,y);fb,nb,vb=sadd(I,x,y)
            gd=(2*E)**2*(2*x).cos()*(2*y).cos()*(va/vb+vb/va-2)/(1-sq(p*q)).sqrt()**3*4*rat(18,25)*rat(3,4)/n**2
            hs=dot(fa,na)+dot(fb,nb)+rat(7,10)*(na[2]+nb[2])
            for a,val in enumerate((I,hs,na[2],nb[2])):out[1][a]+=gd*val
    if not(out[0][1]<-rat(12,5) and out[1][1]>rat(18,5) and out[0][1]+out[1][1]>rat(1,2)
           and out[0][2]+out[1][2]<-rat(5,2) and out[0][3]+out[1][3]<-rat(5,2)):
        raise ValueError(str(out))
    return [[str(x) for x in row] for row in out]
def main():
    mode=sys.argv[1]
    if mode in ('top','end','square','star'):
        z=sweep(posgate if mode in ('top','end') else neggate,mode)
    elif mode=='integral':z={'signed_rows_unweighted_weighted_N0z_N1z':integral(96),'origin_z':'-7/10'}
    elif mode=='marks':
        rs=S*(1-E**2)*(1-E**4).sqrt()/(20*E);nm=E*(100+rat(1,100)).sqrt()
        if not(rs>rat(763,1000) and (rs+R)>rat(186,100)*nm and S*rat(4,5)*3-R*nm>rat(186,100)):raise ValueError('global graph constants')
        z=dict(signed_marks(),rolling_saddle=str(rs),horizontal_normal=str(nm))
    else:z=world(float(mode))
    (OUT/('complete-sphere-'+mode+'.json')).write_text(json.dumps(z,indent=2))
    print(json.dumps(z,indent=2),flush=True)

def uvgrid(n,m):
    u=np.arange(m)*2*np.pi/m
    v=np.arange(1,n)*np.pi/n
    a,b=np.meshgrid(v,u,indexing='ij')
    direction=np.column_stack([(np.sin(a)*np.cos(b)).ravel(),(np.sin(a)*np.sin(b)).ravel(),np.cos(a).ravel()])
    direction=np.vstack(([0,0,1],direction,[0,0,-1]))
    rings=1+np.arange((n-1)*m).reshape(n-1,m);later=np.roll(rings,-1,axis=1)
    face=np.vstack((np.column_stack((np.zeros(m,int),rings[0],later[0])),
       np.column_stack((rings[:-1].ravel(),rings[1:].ravel(),later[1:].ravel())),
       np.column_stack((rings[:-1].ravel(),later[1:].ravel(),later[:-1].ravel())),
       np.column_stack((np.full(m,len(direction)-1,int),later[-1],rings[-1]))))
    return direction,face
def cap_np(rr,uu,l):
    xx=rr*np.cos(uu);yy=rr*np.sin(uu);c=l+1/l
    z=l*xx**2+yy**2/l;e=1-rr**2;d=1-c*z;w=np.sqrt(d)
    F=np.stack([32*xx*(1-rr**2/3-2*z*l/3),32*yy*(1-rr**2/3-2*z/(3*l)),-64/3*z*(1+w+d)/(1+w)],axis=-1)
    N=np.stack([2*w*l*xx/e,2*w*yy/(l*e),2*d/e-1],axis=-1)
    return F,N
def snp(xy,m,h,rot):
    x,y=xy.T;p=.06*np.sin(2*x);q=-.06*np.sin(2*y)
    a=np.sqrt(1-(m*p)**2);b=np.sqrt(1-(q/m)**2);d=np.sqrt(1-(p*q)**2)
    F=.92*np.column_stack((ellipeinc(2*x,(m*.06)**2)/2,ellipeinc(2*y,(.06/m)**2)/2,
                               .03*(m*(1-np.cos(2*x))-(1-np.cos(2*y))/m)))
    N=np.column_stack((m*p*b,a*q/m,-a*b))/d[:,None]
    F[:,:2]=F[:,:2]@rot.T;N[:,:2]=N[:,:2]@rot.T;F[:,2]-=h
    return F,N
def saddle_height(horizontal,m,h,rot):
    target=horizontal@rot
    xy=target/.92;ident=np.eye(2)
    for _ in range(9):
        F,N=snp(xy,m,h,ident);A=F-.445*N;g=A[:,:2]-target
        if np.max(np.abs(g))<2e-11:break
        jac=[]
        for j in range(2):
            u,v=snp(xy+ident[j]*1e-6,m,h,ident);jac.append(((u-.445*v-A)[:,:2])/1e-6)
        a,b=jac;det=a[:,0]*b[:,1]-a[:,1]*b[:,0]
        xy-=np.column_stack((b[:,1]*g[:,0]-b[:,0]*g[:,1],-a[:,1]*g[:,0]+a[:,0]*g[:,1]))/det[:,None]
    F,N=snp(xy,m,h,ident);A=F-.445*N
    if np.max(np.abs(A[:,:2]-target))>1e-8:raise ValueError('inverse saddle')
    return A[:,2]
def core_radial(d,t):
    l=(1-t)/6+8*t;m=.1+9.9*t;h=1.8+t;cz=-.51-.39*t;b=1.77+.09*t
    rot=np.array([[np.cos(np.pi*t),-np.sin(np.pi*t)],[np.sin(np.pi*t),np.cos(np.pi*t)]])
    center=np.array([0.,0.,cz])
    rr,uu=np.meshgrid(np.linspace(0,.054,49),np.arange(384)*2*np.pi/384,indexing='ij')
    F,N=cap_np(rr.ravel(),uu.ravel(),l);sup=np.sum((F-.445*N-center)*N,axis=1)
    ratio=np.concatenate([np.max(w@((N/sup[:,None]).T),axis=1) for w in np.array_split(d,max(1,len(d)//120))])
    hi=1/np.maximum(ratio,1/b)
    X=center+hi[:,None]*d
    mask=X[:,2]<saddle_height(X[:,:2],m,h,rot)
    v=d[mask];a=np.zeros(len(v));c=hi[mask].copy()
    for _ in range(34):
        mid=(a+c)/2;X=center+mid[:,None]*v
        above=X[:,2]>=saddle_height(X[:,:2],m,h,rot)
        a=np.where(above,mid,a);c=np.where(above,c,mid)
    hi[mask]=(a+c)/2
    return center+hi[:,None]*d,center
def correspond_tri(V,F,x,tree):
    _,near=tree.query(x,k=24)
    tri=V[F[near]]
    def mul(a,b):return np.sum(a*b,axis=-1)
    A,B,C=tri[:,:,0],tri[:,:,1],tri[:,:,2]
    P=x[:,None,:];U=B-A;Vv=C-A;N=np.cross(U,Vv);n2=mul(N,N)
    na=mul(P-A,N)/n2
    proj=P-na[...,None]*N
    w=proj-A;s=mul(np.cross(w,Vv),N)/n2;tt=mul(np.cross(U,w),N)/n2
    dd=np.where((s>=0)&(tt>=0)&(s+tt<=1),na*na*n2,np.inf)
    foot=proj.copy()
    for z1,z2 in ((A,B),(B,C),(C,A)):
        k=z2-z1;ab=np.clip(mul(P-z1,k)/mul(k,k),0,1);v=z1+ab[...,None]*k;v2=mul(P-v,P-v)
        use=v2<dd;foot=np.where(use[...,None],v,foot);dd=np.minimum(dd,v2)
    nxt=np.argmin(dd,axis=1);i=np.arange(len(x))
    return np.sqrt(dd[i,nxt]),foot[i,nxt]
def whole_mesh(t,n,m):
    di,face=uvgrid(n,m);K,center=core_radial(di,t)
    tree=cKDTree(K[face].mean(axis=1));rr=np.linalg.norm(K-center,axis=1)+.445
    for _ in range(7):
        X=center+rr[:,None]*di
        qq=[correspond_tri(K,face,X[p],tree) for p in np.array_split(np.arange(len(di)),max(1,len(di)//256))]
        ds=np.concatenate([q[0] for q in qq]);foot=np.vstack([q[1] for q in qq]);nn=(X-foot)/ds[:,None]
        err=ds-.445
        if np.max(np.abs(err))<1e-9:break
        rr-=err/np.maximum(.1,np.sum(nn*di,axis=1))
    return X,nn,face,K,di,float(np.max(np.abs(err)))
def world(t):
    X,N,f,K,di,err=whole_mesh(t,72,144)
    l=(1-t)/6+8*t;m=.1+9.9*t;h=1.8+t
    rot=np.array([[np.cos(np.pi*t),-np.sin(np.pi*t)],[np.sin(np.pi*t),np.cos(np.pi*t)]])
    rr,uu=np.meshgrid(np.linspace(0,.054,65),np.arange(256)*2*np.pi/256,indexing='ij')
    pos,pn=cap_np(rr,uu,l)
    x,y=np.meshgrid(np.linspace(-.72,.72,65),np.linspace(-.75,.75,65),indexing='ij')
    mat=np.column_stack((x.ravel(),y.ravel()));neg,sn=snp(mat,m,h,rot)
    np.savez_compressed(OUT/'new-complete-mixed-curvature-sphere.npz',world=X,outward=N,faces=f,core=K,
       radial_sphere_gauge=di,positive_xyz=pos,positive_normal=pn,positive_material_r=rr,positive_material_u=uu,
       saddle_material_xy=mat,saddle_xyz=neg,saddle_out=sn,phase=t)
    report=dict(phase=t,vertices=len(X),faces=len(f),euler=len(X)-len(f)//2,maximum_radius_equation_error=err,
       core_mesh_gauge='sphere directions from moving center; mesh chords approximate analytic core',
       normal_radius=.445,D_bound=2*(1.77+.09*t+.445))
    if t==0:
        # Physical sampled paths between fixed true materials. Endpoint attachment is recorded.
        circle=np.arange(64)*2*np.pi/64;per=np.vstack((np.column_stack((np.linspace(-.72,.72,17),np.full(17,-.75))),
           np.column_stack((np.full(16,.72),np.linspace(-.75,.75,17)[1:])),np.column_stack((np.linspace(.72,-.72,17)[1:],np.full(16,.75))),
           np.column_stack((np.full(15,-.72),np.linspace(.75,-.75,17)[1:-1]))))
        def hard(q):
            r=np.array([[np.cos(np.pi*q),-np.sin(np.pi*q)],[np.sin(np.pi*q),np.cos(np.pi*q)]])
            return np.vstack((cap_np(np.full(64,.054),circle,(1-q)/6+8*q)[0],snp(per,.1+9.9*q,1.8+q,r)[0]))
        A=hard(0);dx,ii=cKDTree(X).query(A)
        ed=np.unique(np.sort(np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]])),axis=1),axis=0)
        a,b=ed.T;ds=np.linalg.norm(X[a]-X[b],axis=1)
        G=coo_matrix((np.tile(ds,2),(np.r_[a,b],np.r_[b,a])),(len(X),len(X))).tocsr()
        dd=dijkstra(G,directed=False,indices=ii)[:,ii]+dx[:,None]+dx[None,:]
        mx=np.zeros_like(dd);when=np.zeros_like(dd)
        for q in np.linspace(0,1,65):
            A=hard(q);g=np.linalg.norm(A[:,None]-A,axis=2)
            when=np.where(g>mx,q,when);mx=np.maximum(mx,g)
        a,b=np.unravel_index(np.argmax(mx-dd),dd.shape)
        report.update(sampled_path_excess=float((mx-dd)[a,b]),extremal_labels=[int(a),int(b)],
                      sampled_path=float(dd[a,b]),largest_future_chord=float(mx[a,b]),time_of_future_chord=float(when[a,b]))
        np.savez_compressed(OUT/'two-hard-boundaries-all-initial-paths-to-all-future-chords.npz',dist=dd,ever=mx,
              when=when,nearest_initial_world_vertex=ii,endpoint_attachment=dx,circle=circle,square=per)
    return report
if __name__=='__main__':main()
