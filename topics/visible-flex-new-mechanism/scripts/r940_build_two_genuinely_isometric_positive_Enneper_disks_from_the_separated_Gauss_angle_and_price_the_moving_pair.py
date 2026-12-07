"""Two analytic positive-curvature disks on one fixed material circle for all parameters."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from flint import arb,ctx

OUT=Path(os.environ.get('RESULTS_DIR','physical-disks'));OUT.mkdir(exist_ok=True)
H=1/16
Q=.054
R=.484
H0=-1.908
STRETCH=.30
ROT=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,-1.]])


def analytic(x,lam):
    """Cartesian raw X,X_x,X_y,X_xx,X_xy,X_yy, outward N; x[...,2] is the fixed material disk."""
    T=np.array([lam,1/lam])
    c=T.sum()
    y=x*T
    r2=np.sum(x*x,axis=-1)
    eta=1-r2
    q=np.sum(x*y,axis=-1)
    d=1-c*q
    if np.any(d<=0): raise ValueError('outside regular material ellipse')
    w=np.sqrt(d)
    F=np.concatenate([2/H*((1-r2/3)[...,None]*x-(2/3)*q[...,None]*y),
                      (4/(3*H*c)*np.expm1(1.5*np.log1p(-c*q)))[...,None]],axis=-1)
    tang=[]
    hess=[]
    eye=np.eye(2)
    for i in range(2):
        tang.append((2/H)*np.concatenate([eta[...,None]*eye[i]-2*y[...,i,None]*y,
                                            (-2*w*y[...,i])[...,None]],axis=-1))
        for j in range(i,2):
            hess.append((2/H)*np.concatenate([-2*x[...,j,None]*eye[i]-2*((T[i] if i==j else 0)*y+
                       y[...,i,None]*T[j]*eye[j]),(2*c*y[...,j]*y[...,i]/w-2*w*(T[i] if i==j else 0))[...,None]],axis=-1))
    N=np.concatenate([2*w[...,None]*y/eta[...,None],(2*d/eta-1)[...,None]],axis=-1)
    return np.stack([F,*tang,*hess],axis=-2),N


def polar(r,u,lam):
    v=np.stack([np.cos(u),np.sin(u)],axis=-1);b=np.stack([-np.sin(u),np.cos(u)],axis=-1)
    xi=r[...,None]*v
    Y,N=analytic(xi,lam)
    F=Y[...,0,:];J=Y[...,1:3,:]
    def d(a):
        return np.einsum('...jd,...j->...d',J,a)
    def dd(a,b):
        return ((a[...,0]*b[...,0])[...,None]*Y[...,3,:]+(a[...,0]*b[...,1]+a[...,1]*b[...,0])[...,None]*Y[...,4,:]+
                (a[...,1]*b[...,1])[...,None]*Y[...,5,:])
    eta=1-r*r
    ds=2/H*eta;dss=-4*r/H
    er=d(v);eu=r[...,None]*d(b)
    sr=er/ds[...,None]
    ss=dd(v,v)/ds[...,None]**2-er*(dss/ds**3)[...,None]
    su=(r[...,None]*dd(v,b)+d(b))/ds[...,None]
    uu=r[...,None]**2*dd(b,b)-r[...,None]*er
    return np.stack([F,sr,eu,ss,su,uu],axis=-2),N


def height(t):
    return H0-STRETCH*t


def directed():
    ctx.prec=180
    H=arb(1)/16;q=arb(27)/500;l=arb(16);c=l+1/l
    e=1-q*q
    d=1-(1+l*l)*q*q
    qx=q*q*l;qy=q*q/l
    Ax=2/H*q*(1-q*q/3-2*qx*l/3);Ay=2/H*q*(1-q*q/3-2*qy/l/3)
    zx=4/(3*H*c)*((1-c*qx).sqrt()**3-1);zy=4/(3*H*c)*((1-c*qy).sqrt()**3-1)
    delta=((Ax-Ay)**2+(zx-zy)**2+(arb(3)/10)**2).sqrt()
    k=H*l/(e**2*d.sqrt())
    if not (d>arb(25)/100 and k*arb(121)/250<1 and delta>arb(147)/100):
        raise ValueError('directed actual hard budget failed')
    return dict(d_min=str(d),k_max=str(k),eight_mark_all_O3=str(delta),pure_cap_lower=str(((Ax-Ay)**2+(zx-zy)**2).sqrt()),
                initial_native_radius=str(q),rotation_parameter_range=['1/16','16'])


def gd(q,u):
    return np.stack([q*np.cos(u),q*np.sin(u)],axis=1)


def full_bodies():
    ua=np.arange(256)*2*np.pi/256
    rg,ug=np.meshgrid(np.linspace(0,Q,41),ua,indexing='ij')
    rr,uu=np.meshgrid(np.linspace(0,Q,10),ua[::4],indexing='ij')
    rr=rr.ravel();uu=uu.ravel()
    x=gd(rr,uu); lab=np.arange(len(x))
    pts=[];nn=[];out=[]
    for phase in np.linspace(0,1,33):
        lam=16**(2*phase-1)
        W,N=polar(rg,ug,lam)
        Wl=W@ROT.T;Wl[...,0,2]+=2*height(phase)
        Nl=N@ROT.T
        a=W[...,0,:].reshape(-1,3);n=N.reshape(-1,3);b=Wl[...,0,:].reshape(-1,3);nb=Nl.reshape(-1,3)
        # Full Cartesian metric in the nonsingular chart, including its true pole.
        Y,_=analytic(gd(rg.ravel(),ug.ravel()),lam)
        J=Y[:,1:3];G=J@J.transpose(0,2,1)/(2/H*(1-rg.ravel()**2))[:,None,None]**2
        sites=[a,a-R*n,a+R*n];low=[b,b-R*nb,b+R*nb]
        trees=[cKDTree(z) for z in sites];lt=[cKDTree(z) for z in low]
        ordinary=[
            np.min(trees[0].query(low[j],workers=-1)[0])-R for j in [1,2]
        ]+[np.min(lt[0].query(sites[j],workers=-1)[0])-R for j in [1,2]]
        opposite=[np.min(trees[i].query(low[j],workers=-1)[0])-2*R for i,j in [(1,2),(2,1)]]
        intra=[np.min(trees[0].query(sites[j],workers=-1)[0])-R for j in [1,2]]
        intra.append(np.min(trees[1].query(sites[2],workers=-1)[0])-2*R)
        core=np.vstack([sites[1],low[1]])
        # Convex polytope extrema on all disk samples, with blocks for large hulls.
        ids=ConvexHull(core).vertices
        thick=0.
        for start in range(0,len(ids),240):
            P=core[ids[start:start+240]]
            dist=np.max(np.sum((P[:,None]-core[ids][None,:])**2,axis=-1))
            thick=max(thick,np.sqrt(dist)+2*R)
        F,n=analytic(x,lam);p=F[:,0];w=p@ROT.T;w[:,2]+=2*height(phase)
        pts.append(np.vstack([p,w]));nn.append(np.vstack([n,n@ROT.T]))
        row=dict(t=float(phase),lam=float(lam),G=float(np.abs(np.linalg.eigvalsh(G)-1).max()),D_in=float(thick),
                 mixed_ordinary=list(map(float,ordinary)),mixed_opposite=list(map(float,opposite)),internal=list(map(float,intra)),
                 bare=float(trees[0].query(b,workers=-1)[0].min()))
        out.append(row)
        if round(phase*32)%8==0:
            np.savez_compressed(OUT/('two-positive-disks-%02d.npz'%round(phase*32)),
                                material_r=rg,material_u=ug,upper_six=W,upper_N=N,lower_six=Wl,lower_N=Nl,
                                lam=lam,phase=phase,h=height(phase),r=R,H=H,q=Q)
    # Same labels at all times, radius-length test for all disk and cross-disk pairs.
    from scipy.spatial.distance import cdist
    pts=np.array(pts);nn=np.array(nn)
    nmat=len(pts[0]);idx=np.arange(nmat);caps=idx//len(x)
    D=np.array([cdist(p,p) for p in pts])
    far=D.max(axis=0)*.999998
    floor=2*R*np.sin(np.minimum(np.pi/2,far/(2*R)))
    worst=dict(deficit=0.,four_focus_cross=9.,self_rim_flight=0.)
    table=[]
    for k,(P,N,d) in enumerate(zip(pts,nn,D)):
        i,j=np.where((idx[:,None]<idx[None,:])&(d<4.35*R)&(far>d+1e-10))
        U=P[j]-P[i];v=U/d[i,j,None]
        aa=np.sum(v*N[i],axis=1);bb=np.sum(v*N[j],axis=1)
        A=(v-aa[:,None]*N[i])/np.maximum(1e-12,np.sqrt(np.maximum(0,1-aa**2)))[:,None]
        B=(v-bb[:,None]*N[j])/np.maximum(1e-12,np.sqrt(np.maximum(0,1-bb**2)))[:,None]
        focus=np.maximum.reduce([np.linalg.norm(U+R*(s*N[i]+z*N[j]),axis=1) for s in [-1,1] for z in [-1,1]])-4*R
        mask=caps[i]!=caps[j]
        if np.any(mask):worst['four_focus_cross']=min(worst['four_focus_cross'],float(focus[mask].min()))
        bad=d[i,j]<3.001*R
        i,j,A,B,U=i[bad],j[bad],A[bad],B[bad],U[bad]
        dd=far[i,j];same=caps[i]==caps[j]
        for sa in np.linspace(0,1,7):
            for sb in np.linspace(0,1,7):
                sup=np.linalg.norm(U-R*(sa*A+sb*B),axis=1)+R*(sa**2+sb**2)/2
                dem=2*R*np.sin(np.clip((dd/R-sa-sb)/2,0,np.pi/2))
                defect=dem-sup
                if np.any(defect>worst['deficit']+1e-12):
                    p=np.argmax(defect);worst.update(deficit=float(defect[p]),indices=[int(i[p]),int(j[p])],phase=k,
                                  flights=[float(sa),float(sb)],is_same_disk=bool(same[p]),bare=float(d[i[p],j[p]]),
                                  far=float(dd[p]),upper=float(sup[p]),required=float(dem[p]))
        table.append([k,float(np.max(floor-d)),int(len(i))])
    result=dict(directed=directed(),phases=out,full_label_screen=worst,BLW=table)
    (OUT/'whole-positive-pair-summary.json').write_text(json.dumps(result,indent=2))
    print('POSITIVE_REAL',json.dumps(dict(directed=result['directed'],start=out[0],end=out[-1],
          max_BLW=max(a[1] for a in table),min_bare=min(v['bare'] for v in out),
          min_mixed=min(min(v['mixed_ordinary']+v['mixed_opposite']) for v in out),
          min_internal=min(min(v['internal']) for v in out),screen=worst)),flush=True)


if __name__=='__main__':full_bodies()
