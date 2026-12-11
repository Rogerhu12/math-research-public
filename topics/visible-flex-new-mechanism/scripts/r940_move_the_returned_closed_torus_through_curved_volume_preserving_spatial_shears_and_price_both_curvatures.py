"""Conjugate a complete transverse spline shear by an exact, globally invertible curved spatial chart."""
import numpy as np
from flint import arb
import three_full_ambient_shear_jets as original
from signed_directed_quaternion_support import quadratic
op,win,Distribution=original.op,original.win,original.Distribution
frames=original.frames
INCLUDE_PHYSICAL_AREA=True
GAMMA=.75
_GEOMETRY_CHECKS=0

def profile(x,gamma=GAMMA):
    z=1+x*x
    return (gamma*x*x/z,2*gamma*x/z**2,2*gamma*(1-3*x*x)/z**3,
            -24*gamma*x*(1-x*x)/z**4)

def chart(X,T,axis,sign):
    f,g,_,_=profile(X@axis[0],sign*GAMMA)
    return X+f[...,None]*axis[2],T+(T@axis[0])[...,None]*g[...,None,None]*axis[2]

def chart_jets(F,axis,sign):
    q=F@axis[0];f,g,h,_=profile(q[:,0],sign*GAMMA)
    Z=F.copy();Z[:,0]+=f[:,None]*axis[2];Z[:,1:3]+=(q[:,1:3]*g[:,None])[...,None]*axis[2]
    Z[:,3:]+=(q[:,3:]*g[:,None]+h[:,None]*q[:,[1,1,2]]*q[:,[1,2,2]])[...,None]*axis[2]
    return Z

def move(X,T,axes,coef):
    for a,c in zip(axes,coef):
        X,T=chart(X,T,a,1);X,T=original.move(X,T,[a],[c]);X,T=chart(X,T,a,-1)
    return X,T

def jets(F,axes,coef):
    for a,c in zip(axes,coef):
        F=chart_jets(win.jets(chart_jets(F,a,1),a,c),a,-1)
    return F

def tangent_columns(X,T,a):
    z=X@a[0];zx=T@a[0]
    f,df,ddf,_=profile(z);xp,tp=chart(X,T,a,1)
    B=op.basis(xp,a[1:],1);b=B[...,0,:]
    db=(tp@a[1:].T)@B[...,1:3,:]
    normal=a[0]-df[...,None]*a[2]
    columns=db[...,None]*normal[...,None,None,:]-zx[...,None,None]*b[...,None,:,None]*ddf[...,None,None,None]*a[2]
    return b[...,None]*normal[...,None,:],columns

def dual_rows(X,T,axes,top,columns=tangent_columns):
    e,V=np.linalg.eigh(T@T.swapaxes(-1,-2));out=[]
    for j,side in ((0,-1),(1,1)):
        y=side*(e[:,j]-1);i=np.argsort(y)[-min(len(y),top):]
        v=V[i,:,j];u=np.einsum('pi,pia->pa',v,T[i])
        cols=[]
        for a in axes:
            _,d=columns(X[i],T[i],a);cols.append(2*side*np.einsum('pa,pi,pika->pk',u,v,d))
        out.append((np.hstack(cols),y[i],0))
    return out,[1-e[:,0].min(),e[:,1].max()-1]

def actual_laws(X,T,axes,derivative,physical_scale=1.,columns=tangent_columns):
    d=Distribution(T);h=d.p;H=h.H;s=np.sqrt(np.linalg.det(H))
    rho=np.linalg.norm(np.cross(T[...,0,:],T[...,1,:]),axis=-1)
    vals=np.array([np.log(H[0,0]/s),H[0,1]/s,d.affinity,np.log(rho.mean())+2*np.log(physical_scale)])
    if not derivative:return vals
    B=d.world_gradient([-1.],[.5]).reshape(T.shape)
    lines=[]
    for a in axes:
        _,dc=columns(X,T,a)
        cross=np.einsum('...ika,...ja->k...ij',dc,T);dg=cross+cross.swapaxes(-1,-2)
        trace=np.einsum('k...ij,...ji->k...',dg,h.inverse)
        dC=.5*trace[...,None,None]*h.C-h.density[...,None,None]*(h.inverse@dg@h.inverse)
        dH=(h.D.swapaxes(-1,-2)@dC@h.D).mean(axis=(1,2))
        half=.5*np.trace(np.linalg.inv(H)@dH,axis1=-2,axis2=-1)
        affinity=np.einsum('pia,pika->k',B.reshape(-1,2,3),dc.reshape(-1,2,op.DIM,3),optimize=True)/np.prod(T.shape[:2])
        area=np.einsum('p,pia,pika->k',rho.reshape(-1),np.linalg.solve(T@T.swapaxes(-1,-2),T).reshape(-1,2,3),
                       dc.reshape(-1,2,op.DIM,3),optimize=True)/rho.sum()
        lines.append(np.stack((dH[:,0,0]/H[0,0]-half,(dH[:,0,1]-H[0,1]*half)/s,affinity,area)))
    return vals,np.hstack(lines)

def acceleration(x,T,H,v,a):
    w=v@T;hh=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])@H
    z=x@a[0];_,df,ddf,dddf=profile(z);xv=w@a[0];xvv=hh@a[0]
    xp=x+profile(z)[0]*a[2];wp=w+df*xv*a[2];hp=hh+(df*xvv+ddf*xv*xv)*a[2]
    B=op.basis(xp,a[1:],2);dz=wp@a[1:].T;ddz=hp@a[1:].T
    bv=dz@B[1:3];bvv=ddz@B[1:3]+np.array([dz[0]**2,2*dz[0]*dz[1],dz[1]**2])@B[3:]
    return bvv[:,None]*(a[0]-df*a[2])-(2*ddf*xv*bv+(dddf*xv*xv+ddf*xvv)*B[0])[:,None]*a[2]

def geometry(F,scale,rad,axes,columns=tangent_columns,acceleration=acceleration,jets=jets):
    X,T,H=F[:,0],F[:,1:3],F[:,3:];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    eig,feet=op.exposed_geometry(F,count=5)
    cut=[]
    for i,v,j in [(i,v,None) for i,v in eig]+[(i,None,j) for i,j in feet]:
        if j is None:
            w=v@T[i];ch=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])@H[i];s=rad/scale
        else:w=X[j]-X[i];ch=w;s=2*rad/scale
        den=w@w;nch=n[i]@ch;z=s*nch/den
        coords=np.linalg.solve(T[i]@T[i].T,T[i]@ch)
        cols=[]
        for a in axes:
            pt,dp=columns(X[i],T[i],a)
            if j is None:
                dc=acceleration(X[i],T[i],H[i],v,a);dw=np.einsum('i,ika->ka',v,dp)
            else:dc=columns(X[j],T[j],a)[0]-pt;dw=dc
            cols.append(s*(dc@n[i]-np.einsum('i,ika,a->k',coords,dp,n[i]))/den-z*2*(dw@w)/den)
        A=np.concatenate(cols)[None]
        for sign in (-1,1):cut.append((sign*A,np.array([sign*z-1]),None))
    global _GEOMETRY_CHECKS
    if _GEOMETRY_CHECKS<2:
        probe=.0017*np.cos(.549*np.arange(3*op.DIM)+_GEOMETRY_CHECKS).reshape(3,-1);h=2**-15
        def fixed(Y):
            n1=np.cross(Y[:,1],Y[:,2]);n1/=np.linalg.norm(n1,axis=1,keepdims=True)
            out=[]
            for i,v in eig:
                w=v@Y[i,1:3];cur=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])@Y[i,3:]
                out.append(rad/scale*(n1[i]@cur)/(w@w))
            for i,j in feet:
                w=Y[j,0]-Y[i,0];out.append(2*rad/scale*(n1[i]@w)/(w@w))
            return np.asarray(out)
        fd=(fixed(jets(F,axes,h*probe))-fixed(jets(F,axes,-h*probe)))/(2*h)
        pred=np.array([float((A@probe.ravel())[0]) for A,y,k in cut[1::2]])
        err=float(np.max(abs(fd-pred)/(1+abs(fd)))) if len(fd) else 0.
        if err>5e-5:raise ArithmeticError(('physical spatial-profile focal and signed chord derivative',err))
        print('spatial profile true focal and ordered-foot direction check',_GEOMETRY_CHECKS,err,flush=True)
        _GEOMETRY_CHECKS+=1
    return cut

def directed_point(x,c,den,fr):
    A,k=fr;E=np.array([[arb(int(j))/int(k) for j in v] for v in A],object)
    def apply(z,s):
        y=z@E[0];return z+s*(arb(3)/4)*y*y/(1+y*y)*E[2]
    return apply(win.directed_point(apply(np.asarray(x,object),1),c,den,fr),-1)

def directed_endpoint(d,cap,marks,chord,frs,c,den):
    # The chart profile has global slope 9*sqrt(3)/32 < 1/2.
    # The induced displacement in the third coordinate has magnitude <= |u|/2.
    cap=arb(cap)
    for C in c[0]:
        ran=max(0,int(C.max()))-min(0,int(C.min()))
        mag=max(abs(int(C.min())),abs(int(C.max())))
        cap+=(arb(ran)+arb(mag))/den
    def apply(q,k):
        for fr,w in zip(frs,c[k]):q=directed_point(q,w,den,fr)
        return q
    xy=[[apply(q,k) for q in marks[k]] for k in (0,-1)];sg=[]
    for rec,s in zip(d.ep['signed'],(1,-1)):
        ix=[d.labels.index(i) for i in rec['labels']]
        a,b,h=quadratic([xy[0][i].tolist() for i in ix],[xy[1][i].tolist() for i in ix],
                        dict(sign=s,labels=list(range(len(ix))),weights=rec['weights']))
        if not b>0:return dict(valid=False)
        if h/b<d.sl:val=a+b*d.sl**2-2*h*d.sl
        elif h/b>d.su:val=a+b*d.su**2-2*h*d.su
        else:val=a-h*h/b
        sg.append((val.sqrt()/cap).lower() if val>0 else arb(0))
    v=apply(chord[1],-1)-apply(chord[0],-1)
    return dict(valid=bool(min(sg)>arb(3)/10 and (d.sl*(v@v).sqrt()-cap)>0),D=str((d.s0*cap).upper()),signed=list(map(str,sg)),
                image=str((arb(d.ep['physical_s0'][0])*(d.sl*(v@v).sqrt()-cap)/2).lower()))

def derivative_bounds(C,den):
    """Conservative rational bounds for one physical curved spline layer.
    Inverse is the same conjugation with -C, so a small-slope test is unnecessary.
    """
    from fractions import Fraction as Q
    w=np.asarray(C,dtype=np.int64).reshape(win.N,win.N)
    w=np.pad(w,((2,2),(2,2)))
    d=[np.diff(w,axis=i) for i in range(2)]
    step=Q(3,8)
    mx=lambda v:Q(int(abs(v).max()),int(den))
    M=mx(w);g=sum((mx(z)/step for z in d),Q(0));H=sum((mx(np.diff(z,axis=j))/step**2 for z in d for j in range(2)),Q(0))
    # sqrt(1+sup|f'|^2) < 9/8; sup|f''|<=3/2, sup|f'''|<=9.
    c=Q(9,8);F2=Q(3,2);F3=Q(9)
    slope=c*g;second=c*c*H+F2*g
    L=c*slope+F2*M
    B=c*second+F2*(2*slope+slope*slope)+F3*M
    return L,B

def transfer_tube(radius,C,den):
    r=radius
    for field in C:
        L,B=derivative_bounds(field,den)
        r=r/((1+L)**2*(1+L+r*B))
    return r

def all_time_transfer(radius,K,den,minimum_world_scale):
    """Each time coefficient is a linear interpolation of two stored nets.
    radius and minimum_world_scale use the physical and raw coordinate units,
    respectively, from the input before these three maps are applied.
    """
    if radius<=0 or minimum_world_scale<=0:raise ValueError("positive physical bounds required")
    C=np.asarray(K)
    if C.ndim!=3 or C.shape[1:]!=(3,win.DIM):raise ValueError("three complete planar nets required per knot")
    r=radius;bounds=[]
    for i in range(3):
        vals=[derivative_bounds(u,den) for u in C[:,i]]
        L=max(a for a,b in vals);B=max(b for a,b in vals)/minimum_world_scale
        r=r/((1+L)**2*(1+L+r*B))
        bounds.append((L,B,r))
    return bounds
