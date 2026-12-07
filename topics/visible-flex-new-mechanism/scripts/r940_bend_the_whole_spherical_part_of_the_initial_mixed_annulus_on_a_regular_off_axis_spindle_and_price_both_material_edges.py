"""Whole initial spherical side of the mixed body as one exactly isometric non-round spindle patch."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.special import ellipeinc
import chart
from chart import J,j,ds,sn,cs,rt,at,arrays,add,scale
from flint import arb
import area
from deep import rat,box
out=Path('spindles');out.mkdir(exist_ok=True)
def enclose_arc():
    # Arcs B(u) cover the entire upper edge monotonically in world azimuth.
    todo=[(0,0)];count=0;maxdepth=0
    while todo:
        i,d=todo.pop();count+=1;maxdepth=max(maxdepth,d);h=arb.pi()/(2*(1<<d))
        try:
            u=box(i*h,(i+1)*h);P,B,N,D=area.upper(arb(0),area.J(u,1))
            x,y,z=area.vv(B);rho=(x*x+y*y).nonnegative_part().sqrt()
            ok=(z<rat(-1,10) or y>rho/10) and (z<0 or z<y)
        except (ValueError,ZeroDivisionError):ok=False
        if ok:continue
        if d>30:raise ValueError((i,d))
        todo.extend([(2*i,d+1),(2*i+1,d+1)])
    k=rat(183,200);c=rat(39,400);a=rat(463,200)
    r=a*k*c/(1-k*k*(1-c*c)).sqrt()
    assert r>rat(49,100)
    return dict(boxes=count,depth=maxdepth,globally_completed_surface_reach_lower=str(r),angle_branch='|phi|<3*pi/4',min_material_cosine='>1/10')
def embed(x,k,tilt=0):
    # Coordinate axis inside the upper hole. The certified family uses tilt=0.
    co,si=np.cos(tilt),np.sin(tilt);X=x[0]*co+x[1]*si;Y=x[1]*co-x[0]*si;Z=x[2]
    c=rt(Y*Y+Z*Z);v=at(X,c);angle=at(Y,-Z);w=angle/k
    root=np.sqrt(1-k*k*np.sin(v.v)**2)
    h=v.un(ellipeinc(v.v,k*k),root,-k*k*np.sin(v.v)*np.cos(v.v)/root)
    h2=k*c*sn(w);z=-k*c*cs(w)
    nn=rt(1-k*k*X*X);n0=k*X;n1=nn*sn(w);nz=-nn*cs(w)
    return scale([h*co-h2*si,h*si+h2*co,z],2.315),[n0*co-n1*si,n0*si+n1*co,nz]
def material(B):
    return [J(B[...,0,i],B[...,1,i],B[...,2,i],B[...,3,i],B[...,4,i],B[...,5,i]) for i in range(3)]
def side(W,k):
    Z=W.copy();Z[...,0,2]+=1.12;Z/=2.315
    X,N=embed(material(Z),k);V=arrays(X,W.shape[:3]);n=arrays(N,W.shape[:3])[...,0,:];V[...,0,2]-=1.12
    return V,n
def norm(X):return np.sqrt(np.sum(X*X,axis=-1))
def dot(X,Y):return np.einsum('...i,...i->...',X,Y)
def get(d):
    return np.stack([np.asarray(v.v).reshape(-1) for v in d],axis=-1)
def edges(t,m):
    u=J(np.arange(m)*2*np.pi/m);p,n,dirc,length,pu,b1=chart.curve(t,u)
    phi,r0,rr,pl,b2,n2,sp=chart.low(t,u)
    f,lN=chart.bottom(t,r0*cs(phi),r0*sn(phi))
    H=np.stack((get(p),get(f)))
    N=np.stack((get(n),get(lN)))
    A=np.stack((get(b1),get(b2)))
    upper=length.v+.465*np.arccos(np.clip(dot(N[0],A[0]),-1,1))
    lower=.92*np.sqrt(1+.06**2)*(rr.v-r0.v)+.465*np.arccos(np.clip(dot(A[1],get(n2)),-1,1))
    return H,N,A,np.stack((upper,lower))
def dirdata(t,u):
    F,N,D,L,_,_=chart.curve(t,u);q=.054;lam=6-17*t/3;P=32*q*(1-q*q)
    x=q*cs(u);y=q*sn(u);z=lam*x*x+y*y/lam;zp=2*x*y*(1/lam-lam);v=rt(1-(lam+1/lam)*z)
    Fu=[32*(-y*(1-q*q/3-2*z*lam/3)-2*lam*x*zp/3),
        32*(x*(1-q*q/3-2*z/(3*lam))-2*y*zp/(3*lam)),-32*v*zp]
    E=scale(Fu,1/P);C=chart.cross(E,N)
    return ds(D,C),ds(D,E),F,N,D,L
def inverse_row(t,u,eta):
    c,d,*_=dirdata(t,u);p=(1-3*.054**2)/(1-.054**2);a=32*.054*(1-.054**2)/p
    ell=eta*(2*a+eta)/(a*c+rt(a*a*c*c+eta*(2*a+eta)))
    return u+at(ell*d,a+ell*c)/p,ell
def true_subpatches(t,v,m):
    u=J(np.arange(m)[None,:]*2*np.pi/m,u=np.ones((1,m)))
    x=J(np.asarray(v)[:,None],x=np.ones((len(v),1)))
    c,d,_,_,_,L=dirdata(0,u);p=(1-3*.054**2)/(1-.054**2);a=32*.054*(1-.054**2)/p;l=x*L
    eta=rt(a*a+2*a*l*c+l*l)-a;U=u+at(l*d,a+l*c)/p
    lft=U.v.copy()-1.58/p;rig=U.v.copy()+1.58/p
    for it in range(40):
        md=(lft+rig)/2;val=inverse_row(t,j(md),j(eta.v))[0].v;take=val<U.v
        lft=np.where(take,md,lft);rig=np.where(take,rig,md)
    foot=j((lft+rig)/2);der=inverse_row(t,J(foot.v,x=1),j(eta.v))[0].x
    if np.min(der)<1e-9:raise ValueError('developed angular coordinate degenerates')
    for _ in range(3):foot=foot-(inverse_row(t,foot,eta)[0]-U)/der
    _,ell=inverse_row(t,foot,eta);_,_,F,N,D,_=dirdata(t,foot)
    up=arrays(add(F,D,ell),(len(v),m));un=arrays(N,(len(v),m))[...,0,:]
    ang,r0,rr,_,_,_,_=chart.low(0,u);rad=(1-x)*rr+x*r0
    W,M=chart.bottom(t,rad*cs(ang),rad*sn(ang))
    lo=arrays(W,(len(v),m));ln=arrays(M,(len(v),m))[...,0,:]
    return up,un,lo,ln
def axes(a,k):
    x,n=embed([j(a[...,i]) for i in range(3)],k)
    return np.stack([v.v for v in x],axis=-1),np.stack([v.v for v in n],axis=-1)
def pose_independent_windows(t,m=256):
    H0,N0,B,_=edges(0,m);up,tn,lo,bn=true_subpatches(t,[0,1],m)
    U0,UN0,L0,LN0=true_subpatches(0,[0,1],m)
    B=B.reshape(-1,3);H=np.vstack((up[-1,:,0],lo[0,:,0]))
    ns=np.vstack((UN0[-1],LN0[0]));alpha=np.arccos(np.clip(dot(B,ns),-1,1))
    arc=.465*alpha;angle=np.arccos(np.clip(B[:,2],-1,1));az=np.arctan2(B[:,1],B[:,0])
    delta=np.abs((az[:,None]-az+np.pi)%(2*np.pi)-np.pi)
    # The meridian-to-latitude route stays inside the original spherical part
    # and then follows one true initial latitude circle.
    height=np.arccos(-.2);length=2.315*(np.abs(angle-height)[:,None]+np.abs(angle-height)+np.sin(height)*delta)+arc[:,None]+arc
    dH=norm(H[:,None]-H);np.fill_diagonal(dH,0)
    gap=dH-length;idx=np.unravel_index(np.argmax(gap),gap.shape)
    out0={'initial_spherical_path':[float(gap[idx]),int(idx[0]),int(idx[1]),float(dH[idx]),float(length[idx])],'spindle_pairs':[]}
    for k in np.linspace(.915,1.,18):
        X,_=axes(B,k);ds=norm(X[:,None]-X);defect=np.abs(ds-dH)-arc[:,None]-arc
        ij=np.unravel_index(np.argmax(defect),defect.shape)
        out0['spindle_pairs'].append([float(k),float(defect[ij]),int(ij[0]),int(ij[1]),float(ds[ij]),float(dH[ij]),float(arc[ij[0]]+arc[ij[1]])])
    return out0
def main():
    t=sys.argv[1]
    if t=='directed':report=enclose_arc()
    else:
        t=float(t);k=1-.085*t;rot=np.eye(3);pos=np.array([0.,0.,-1.12+.60*t])
        allW,N,G,II,kappa,*_=chart.look(0,40,256);W=allW[2:5];G=G[2:5]
        V,n=side(W,k);V[...,0,2]+=1.12;V=V@rot.T;V[...,0,:]+=pos;n=n@rot.T
        g=V[...,1:3,:]@V[...,1:3,:].swapaxes(-1,-2)
        # Compute a symmetric g-relative strain in the actual physical jets.
        lam,e=np.linalg.eigh(G);q=(e/np.sqrt(lam)[...,None,:])@e.swapaxes(-1,-2)
        err=float(np.max(np.abs(np.linalg.eigvalsh(q@g@q)-1)))
        b=np.sum(V[...,3:,:]*n[...,None,:],axis=-1);II=np.stack([b[...,:2],b[...,1:]],axis=-2)
        ks=np.linalg.eigvals(np.linalg.solve(g,II)).real
        us,nu,ls,nl=true_subpatches(t,np.linspace(0,1,41),256)
        aux=[]
        for Z,Z0 in [(us,allW[0]),(ls,allW[-1])]:
            T=Z[...,1:3,:];T0=Z0[...,1:3,:]
            ref=T0@T0.swapaxes(-1,-2);a,e0=np.linalg.eigh(ref);q0=(e0/np.sqrt(a)[...,None,:])@e0.swapaxes(-1,-2)
            aux.append(float(np.abs(np.linalg.eigvalsh(q0@(T@T.swapaxes(-1,-2))@q0)-1).max()))
        if max([err]+aux)>1e-7:raise ValueError((err,aux))
        report=dict(phase=t,spindle_k=k,pose_independent=pose_independent_windows(t),maximum_relative_metric_error=err,
                    upper_and_lower_common_metric_errors=aux,max_actual_curvature=float(np.max(np.abs(ks))),min_gram=float(lam.min()))
        np.savez_compressed(out/'whole-regular-spindle-annulus-and-both-exact-boundary-two-jets.npz',
            W=V,N=n,G=g,upper=us,upper_N=nu,lower=ls,lower_N=nl,II=II,curvature=ks,original_W=W,original_G=G,pose_translation=pos,spindle_k=k,
            true_upper_and_lower_hard=edges(t,256)[0],true_upper_and_lower_N=edges(t,256)[1],phase=t)
    print(json.dumps(report,indent=2));(out/'entire-spindle-side-and-two-rim-windows.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
