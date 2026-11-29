"""Physical readouts on the complete mirrored cylinder shell at a marked trial."""
import numpy as np
from scipy.linalg import eigh
from r885_true_parallel_cap_world_and_polar_registration import (
    RIM,HALF,TOP,TAU,TWO_PI,footprint,static_points)


def dot(x,y):
    return np.einsum("...i,...i->...",x,y)


def frames(six):
    f,p,t,pp,pt,tt=six
    cross=np.cross(t,p)
    area=np.linalg.norm(cross,axis=-1)
    if np.min(area)<=1e-9:raise ValueError("non-immersed labelled trial")
    n=cross/area[:,None]
    g=np.empty((len(f),2,2));b=np.empty_like(g)
    g[:,0,0]=dot(p,p);g[:,0,1]=g[:,1,0]=dot(p,t);g[:,1,1]=dot(t,t)
    b[:,0,0]=dot(n,pp);b[:,0,1]=b[:,1,0]=dot(n,pt);b[:,1,1]=dot(n,tt)
    vals=[];vectors=[]
    for i in range(len(f)):
        ev,x=eigh(b[i],g[i],check_finite=False)
        vals.append(ev);vectors.append(x)
    return n,area,np.asarray(vals),np.asarray(vectors)


def degree_angles(n):return TWO_PI*np.arange(n)/n


def rot(x,a):
    c,s=np.cos(a),np.sin(a)
    v=np.array(x,copy=True);v[...,0]=c*x[...,0]-s*x[...,1];v[...,1]=s*x[...,0]+c*x[...,1]
    return v


def extrema(P,N,tau):
    top={}
    def put(name,value,tag):
        if name not in top or value>top[name][0]:top[name]=(float(value),tag)
    for i,(p,n) in enumerate(zip(P,N,strict=True)):
        d=P-p
        a2=dot(d,d)
        a2[i]=np.inf
        if np.min(a2)<1e-22:raise ValueError("distinct upper labels coincide")
        proj=d@n
        for sign in (-1,1):
            z=2*sign*tau*proj/a2
            z[i]=-np.inf
            j=int(np.argmax(z));put("cap_to_cap_"+str(sign),z[j],["cap",i,j,sign])
    return top


def point_pairs(six,nang,tau):
    p=six[0];n,area,k,vectors=frames(six)
    m=len(p);i0=np.arange(nang)
    g=p[i0,:2];normal=n[i0,:2]
    tests=extrema(p,n,tau)
    def add(name,z,tag):
        if name not in tests or z>tests[name][0]:tests[name]=(float(z),tag)
    for i,(pos,norm) in enumerate(zip(p,n,strict=True)):
        # The complete z segment of each sampled cylinder generator, independent
        # of its phase. Bound the signed distance to its normal-ball center.
        for sign in (-1,1):
            c=pos+sign*tau*norm
            zz=np.clip(c[2],-HALF,HALF)
            u=np.sum((g-c[:2])**2,axis=1)+(zz-c[2])**2-tau*tau
            j=int(np.argmin(u))
            add("cap_to_cylinder_"+str(sign),-u[j]/tau**2,["cyl",i,j,float(zz),sign])
            # Reverse center has horizontal unit normal.
            zrev=np.clip(pos[2],-HALF,HALF)
            d2=np.sum((pos[:2]-g-sign*tau*normal)**2,axis=1)+(pos[2]-zrev)**2-tau**2
            j=int(np.argmin(d2))
            add("cylinder_to_cap_"+str(sign),-d2[j]/tau**2,["rev_cyl",i,j,float(zrev),sign])
            # Entire stationary round filling, with the original markers addressed
            # independently below; extra unmarked test points are conservative.
            fxy=c[:2]*min(1.,RIM/max(1e-300,np.linalg.norm(c[:2])))
            z=np.sum((c[:2]-fxy)**2)+(c[2]-TOP)**2-tau*tau
            add("cap_to_flat_"+str(sign),-z/tau**2,["flat",i,*map(float,fxy),sign])
            fxy=pos[:2]*min(1.,RIM/max(1e-300,np.linalg.norm(pos[:2])))
            z=np.sum((pos[:2]-fxy)**2)+(pos[2]-TOP-sign*tau)**2-tau*tau
            add("flat_to_cap_"+str(sign),-z/tau**2,["rev_flat",i,*map(float,fxy),sign])
    # All relative angles of the fixed small markings are enclosed by this
    # cylinder. Every more distant pair obeys both signs and either direction.
    radius=np.linalg.norm(p[:,:2],axis=1)
    markdist=np.hypot(np.maximum(0.,radius-.020),np.maximum(0.,abs(p[:,2]-TOP)-.0001))
    i=int(np.argmin(markdist))
    add("marked_patch_separation",2*tau-max(0.,markdist[i]),["mark",i])
    ix=np.unravel_index(np.argmax(np.abs(k)),k.shape)
    add("principal_curvature",tau*abs(k[ix])-1,["curvature",int(ix[0]),int(ix[1]),int(np.sign(k[ix]))])
    add("world_radius",np.max(np.linalg.norm(p,axis=1))/1.336-1,
        ["rad",int(np.argmax(np.linalg.norm(p,axis=1)))])
    i=int(np.argmin(p[:,2]))
    add("cap_half_space",HALF-p[i,2],["height",i])
    return tests,n,area,k,vectors


def geometry(six,angles,times,tau=TAU):
    f=np.concatenate(six,axis=1)
    tests,n,area,k,vec=point_pairs(f,len(angles),tau)
    budget={}
    for name,(val,_) in tests.items():
        budget[name]=val-1 if name.startswith("cap_to_cap_") else val
    edge,_=footprint(angles)
    start=np.stack((edge[0],six[0][1],edge[2],six[0][3],six[0][4],edge[5]))
    tangent_vertical=np.max(np.abs(start[1,:,:2]))
    rim=six[-1]
    er=np.stack((np.cos(angles),np.sin(angles),np.zeros_like(angles)),axis=-1)
    expected=RIM*er;expected[:,2]=TOP
    circle_error=np.max(abs(rim[0]-expected))
    # Actual proof uses all six traces on both ends. Array below is retained
    # to compare reparametrized endpoints at every nonzero phase as well.
    ip=int(np.argmin(abs(angles-np.pi/2)))
    short=f[0].reshape(len(times),len(angles),3)[:,ip]
    # Polyline is a lower length estimate. The quadrature is a sample diagnostic.
    speeds=np.linalg.norm(f[1].reshape(len(times),len(angles),3),axis=-1)
    arclength=np.trapezoid(speeds,times,axis=0)
    return dict(tests=tests,budget=budget,n=n,area=area,curvature=k,
        principal_vectors=vec,start_six=six[0],rim_six=six[-1],
        start_tangent_horizontal_error=float(tangent_vertical),
        rim_position_error=float(circle_error),short_axis_index=ip,
        short_axis_polyline_length=float(np.sum(np.linalg.norm(np.diff(short,axis=0),axis=1))),
        marked_meridian_trapezoids=arclength,
        long_axis_distance_to_top_disk=float(np.hypot(.965-RIM,TOP-HALF)),
        max_violation=max(0.,*budget.values()))


def ray_scores(six,cols,geom,tau=TAU):
    """Derivative of the labelled active tests; no differentiation of argmax."""
    F=np.concatenate(six,axis=1)
    V=np.concatenate(cols,axis=1)
    P=F[0];N=np.asarray(geom["n"]);area=np.asarray(geom["area"])
    dp=V[0]
    dx=np.cross(np.moveaxis(V[2],-1,0),F[1])+np.cross(F[2],np.moveaxis(V[1],-1,0))
    dn=dx-(dx*N).sum(axis=-1)[...,None]*N
    dn=np.moveaxis(dn/area[None,:,None],0,-1)
    rows=[];jac=[];tags=[]
    for name,(val,tag) in geom["tests"].items():
        typ,i,*z=tag
        D=np.zeros(V.shape[-1])
        if typ=="cap":
            j,sign=z;delta=P[j]-P[i];d=dp[j]-dp[i]
            ell=dot(delta,delta);a=dot(N[i],delta)
            D=2*sign*tau*((delta@dn[i]+N[i]@d)/ell-2*a*(delta@d)/ell**2)
        elif typ in ("cyl","rev_cyl"):
            j,zz,sign=z
            g=np.array([*P[j,:2],zz])
            if typ=="cyl":
                d=P[i]+sign*tau*N[i]-g
                D=-2*d@(dp[i]+sign*tau*dn[i])/tau**2
            else:
                d=P[i]-g-sign*tau*N[j]
                D=-2*d@dp[i]/tau**2
        elif typ in ("flat","rev_flat"):
            x,y,sign=z;flat=np.array([x,y,TOP])
            if typ=="flat":
                d=P[i]+sign*tau*N[i]-flat
                D=-2*d@(dp[i]+sign*tau*dn[i])/tau**2
            else:
                d=P[i]-flat-np.array([0.,0.,sign*tau])
                D=-2*d@dp[i]/tau**2
        elif typ=="curvature":
            j,sign=z
            x=np.asarray(geom["principal_vectors"])[i,:,j]
            k=np.asarray(geom["curvature"])[i,j]
            T=x[0]*F[1,i]+x[1]*F[2,i]
            h=x[0]**2*F[3,i]+2*x[0]*x[1]*F[4,i]+x[1]**2*F[5,i]
            dh=x[0]**2*V[3,i]+2*x[0]*x[1]*V[4,i]+x[1]**2*V[5,i]
            D=sign*tau*(h@dn[i]+N[i]@dh-2*k*T@(x[0]*V[1,i]+x[1]*V[2,i]))
        elif typ=="rad":D=P[i]@dp[i]/(1.336*np.linalg.norm(P[i]))
        elif typ=="height":D=-dp[i,2]
        elif typ=="mark":
            rho=np.linalg.norm(P[i,:2]);a=max(0.,rho-.02);h=P[i,2]-TOP
            b=max(0.,abs(h)-.0001);dist=np.hypot(a,b)
            if dist>0:
                D=-(a*(P[i,:2]@dp[i,:2])/max(rho,1e-30)+b*np.sign(h)*dp[i,2])/dist
        val=geom["budget"][name]
        rows.append(max(0.,val));jac.append(D if val>0 else 0*D);tags.append([name,tag])
    return np.asarray(rows),np.asarray(jac),tags

def frozen_scores(six,geom,tau=TAU):
    F=np.concatenate(six,axis=1);P=F[0];N,_,_,_=frames(F)
    out=[]
    for name,(_,tag) in geom["tests"].items():
        typ,i,*z=tag
        if typ=="cap":
            j,sign=z;d=P[j]-P[i]
            v=2*sign*tau*dot(N[i],d)/dot(d,d)-1
        elif typ in ("cyl","rev_cyl"):
            j,zz,sign=z
            g=np.r_[P[j,:2],zz]
            d=P[i]+sign*tau*N[i]-g if typ=="cyl" else P[i]-g-sign*tau*N[j]
            v=1-dot(d,d)/tau**2
        elif typ in ("flat","rev_flat"):
            x,y,sign=z
            g=np.array([x,y,TOP])
            d=P[i]+sign*tau*N[i]-g if typ=="flat" else P[i]-g-np.array([0.,0.,sign*tau])
            v=1-dot(d,d)/tau**2
        elif typ=="curvature":
            j,sign=z;x=np.asarray(geom["principal_vectors"])[i,:,j]
            t=x[0]*F[1,i]+x[1]*F[2,i]
            h=x[0]**2*F[3,i]+2*x[0]*x[1]*F[4,i]+x[1]**2*F[5,i]
            v=sign*tau*dot(N[i],h)/dot(t,t)-1
        elif typ=="rad":v=np.linalg.norm(P[i])/1.336-1
        elif typ=="height":v=HALF-P[i,2]
        elif typ=="mark":
            v=2*tau-np.hypot(max(0.,np.linalg.norm(P[i,:2])-.020),
                               max(0.,abs(P[i,2]-TOP)-.0001))
        else:raise ValueError("unknown complete-shell constraint")
        out.append(v if geom["budget"][name]>0 else 0.)
    return np.array(out)
