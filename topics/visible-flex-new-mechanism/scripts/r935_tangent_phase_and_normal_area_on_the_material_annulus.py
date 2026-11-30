"""The two material tangents of a measured Gauss map and a freely fitted unit phase."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsqr


def inner(a,b):return np.einsum('...i,...i->...',a,b)


def normalize(v,vi):
    norm=np.linalg.norm(v,axis=-1)
    if np.min(norm)<=1.e-9 or not np.isfinite(norm).all():raise ArithmeticError('unresolved normal or tangent gauge')
    n=v/norm[...,None]
    return n,[(w-inner(n,w)[...,None]*n)/norm[...,None] for w in vi],float(norm.min())


def normal_data(Y):
    _,a,b,h,k,l=np.moveaxis(Y,2,0)
    W=np.cross(a,b);Wy=np.cross(h,b)+np.cross(a,k);Wp=np.cross(k,b)+np.cross(a,l)
    N,(Ny,Np),margin=normalize(W,[Wy,Wp])
    return N,Ny,Np,margin


def weighted_geometry(F,y,n):
    D,Dy,Dyy,m,my=F.radial_data(y);dp=2*np.pi/n
    h=np.r_[np.diff(y)[0],np.diff(y)]+np.r_[np.diff(y),np.diff(y)[-1]]
    h/=2;h[[0,-1]]/=2
    metric=[v[:,None] for v in (D,Dy,Dyy,m,my)]
    J=-(Dyy*m-Dy*my)/m**2
    return metric,J[:,None],h[:,None]*dp


def tilt_values(y,p,desc):
    out=[]
    t,p=np.broadcast_arrays(y[:,None],p[None,:])
    for a,b in desc['normal_bands']:
        x=np.clip((t-a)/(b-a),0.,1.);h=x*(1.-x);v=64*h**3;vy=192*h*h*(1.-2*x)/(b-a)
        for k in desc['normal_modes']:
            n=abs(k);g=np.cos(n*p) if k>=0 else np.sin(n*p);gp=-n*np.sin(n*p) if k>=0 else n*np.cos(n*p)
            out.append(np.stack((v*g,vy*g,v*gp),axis=-1))
    return np.stack(out,axis=2)


def normal_trial(start,c,design):
    N,Ny,Np=start;t,ty,tp=np.moveaxis(design,-1,0)
    vec=lambda z:np.einsum('...k,ki->...i',z,c)
    V,(Vy,Vp),floor=normalize(N+vec(t),[Ny+vec(ty),Np+vec(tp)])
    return V,Vy,Vp,floor


def select_normal(Y,F,y,p,desc,tau):
    N,Ny,Np,_=normal_data(Y);start=N,Ny,Np
    (D,_,_,m,_),J,wt=weighted_geometry(F,y,len(p));des=tilt_values(y,p,desc)
    area=inner(N,np.cross(Ny,Np));root=np.sqrt(wt/(D*m))*tau
    n=des.shape[2];V=np.eye(3)
    # At the origin H is a fixed-axis scalar times a unit ambient vector.
    # For the tangent projection, N*terms vanish from both triple products.
    out=[]
    for j in range(n):
        f,fy,fp=np.moveaxis(des[:,:,j],-1,0)
        for axis in V:
            sy=fy[...,None]*axis-f[...,None]*inner(N,axis)[...,None]*Ny
            sp=fp[...,None]*axis-f[...,None]*inner(N,axis)[...,None]*Np
            out.append((root*inner(N,np.cross(sy,Np)+np.cross(Ny,sp))).ravel())
    L=np.column_stack(out);r=(root*(J-area)).ravel();pen=desc['normal_ridge']
    q=np.linalg.solve(L.T@L+pen*np.eye(len(out)),L.T@r).reshape(n,3)
    amp=np.max(np.linalg.norm(des[:,:,:,0]@q,axis=-1));q*=min(1.,desc['normal_amplitude']/max(amp,1e-20))
    options=[]
    for a in desc['normal_scales']:
        new=normal_trial(start,a*q,des)
        z=inner(new[0],np.cross(new[1],new[2]))-J
        options.append((float(np.sum((root*z)**2)),float(a),new))
    top=min(options,key=lambda x:x[0]);return top[2][:3],dict(initial_area_defect=float(r@r),
        tested_area=[[v,a] for v,a,_ in options],selected_scale=top[1],amplitudes=(top[1]*q).tolist(),
        min_normal_denominator=top[2][3],area_is_finite_quadrature=True)


def frame(Y,normals,y,p,F):
    N,Ny,Np=normals;_,a,_,h,k,_=np.moveaxis(Y,2,0)
    dot=inner(a,N);raw=a-dot[...,None]*N
    P,_,margin=normalize(raw,[]);T=np.cross(N,P);ln=np.linalg.norm(raw,axis=-1)
    wy=inner(T,h-dot[...,None]*Ny)/ln;wp=inner(T,k-dot[...,None]*Np)/ln
    (D,Dy,Dyy,m,my),_,wt=weighted_geometry(F,y,len(p))
    C=D*inner(T,Ny)-m*inner(P,Np);B=D*inner(P,Ny)+m*inner(T,Np)
    return dict(P=P,T=T,N=N,Ny=Ny,Np=Np,C=C,B=B,lamy=-wy,lamp=Dy/m-wp,
                wt=wt,D=D,m=m,Dy=Dy,my=my,chart_minimum=margin)


def edges(a,y,p):
    l,h=a['lamy'],a['lamp'];D,m=a['D'],a['m'];n=len(p)
    ids=np.arange(len(y)*n).reshape(len(y),n);dy=np.diff(y)[:,None];dp=2*np.pi/n
    ii=np.r_[ids[:-1].ravel(),ids.ravel()];jj=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
    ell=np.r_[((l[:-1]+l[1:])*dy/2).ravel(),((h+np.roll(h,-1,axis=1))*dp/2).ravel()]
    wy=np.broadcast_to(dp*((D/m)[:-1]+(D/m)[1:])/(2*dy),(len(y)-1,n))
    wp=np.broadcast_to(a['wt']*(m/D)/dp**2,(len(y),n))
    w=np.sqrt(np.r_[wy.ravel(),wp.ravel()])
    return ii,jj,ell,w


def phase(a,y,p,desc):
    ny,n=len(y),len(p);count=ny*n
    i,j,ell,w=edges(a,y,p);nc=len(i);C=a['C'];B=a['B']
    g=np.sqrt(np.broadcast_to(a['wt']/(a['m']*a['D']),C.shape)).ravel()
    b=B.ravel();c=C.ravel();all_ids=np.arange(count)
    r=b+1j*c
    trans=np.sqrt(np.mean(abs((np.conj(r[i])*r[j]*np.exp(-1j*ell)).imag)**2))
    free=np.ones(count,dtype=bool);free[:n]=free[-n:]=False
    # The endpoints use the tested physical tangents as their real phase.
    # Open collars remain fixed by the actual Cartesian reconstruction.
    def matrix(rows,cols,v,nrows):
        return sparse.coo_matrix((np.asarray(v).ravel(),(np.asarray(rows).ravel(),np.asarray(cols).ravel())),shape=(nrows,count)).tocsr()
    u=np.arange(nc);den=2*nc+count;wcos=w*np.cos(ell);wsin=w*np.sin(ell)
    real=matrix(np.r_[u,u,u+nc,2*nc+all_ids],np.r_[i,j,i,all_ids],np.r_[-wcos,w,-wsin,g*c],den)
    imag=matrix(np.r_[u,u+nc,u+nc,2*nc+all_ids],np.r_[i,i,j,all_ids],np.r_[wsin,-wcos,w,-g*b],den)
    R=sparse.hstack((real[:,free],imag[:,free])).tocsr();rhs=-real[:,~free].sum(axis=1).A1
    z=lsqr(R,rhs,atol=2e-9,btol=2e-9,iter_lim=desc['phase_iterations'])[0]
    raw=np.ones(count,dtype=complex);raw[free]=z[:free.sum()]+1j*z[free.sum():]
    floor=float(np.min(abs(raw)));v=np.angle(raw)
    def evaluated(v):
        co=np.cos(v);si=np.sin(v)
        return np.asarray(real@co+imag@si).ravel()
    def winding(v):
        a=v.reshape(ny,n);return np.rint(np.angle(np.exp(1j*(np.roll(a,-1,axis=1)-a))).sum(axis=1)/(2*np.pi)).astype(int)
    # A zero or a sampled winding jump never silently defines the intended full chart.
    fallback=floor<desc['phase_floor'] or np.any(winding(v)!=0)
    if fallback:v[:]=0.
    hist=[]
    for k in range(desc['unit_refinements']):
        res=evaluated(v);cost=res@res
        M=((-real@sparse.diags(np.sin(v)))+(imag@sparse.diags(np.cos(v))))[:,free]
        step=lsqr(M,-res,damp=.018,atol=1e-8,btol=1e-8,iter_lim=desc['phase_iterations'])[0]
        step*=min(1.,.65/max(np.max(abs(step)),1e-15))
        for lam in (1.,.4,.16,.06):
            new=v.copy();new[free]+=lam*step
            f=evaluated(new);trial=f@f
            if trial<cost and not np.any(winding(new)!=0):
                v=new;break
        else:break
        hist.append(float(trial))
    v=v.reshape(ny,n);cs=np.cos(v)[...,None];sn=np.sin(v)[...,None]
    P=a['P'];T=a['T']
    return cs*P+sn*T,-sn*P+cs*T,dict(chart_minimum=a['chart_minimum'],relaxed_modulus_floor=floor,
      relaxed_unresolved_or_winding_fallback=bool(fallback),relaxed_energy=float(np.linalg.norm(R@z-rhs)**2),
      final_unit_energy=float(np.linalg.norm(evaluated(v.ravel()))**2),unit_refinements=hist,
      final_sample_windings=winding(v).tolist(),path_endpoint_cross_rms=float(trans),
      transverse_normal_zero_amplitude=float(np.min(np.hypot(C,B))))
