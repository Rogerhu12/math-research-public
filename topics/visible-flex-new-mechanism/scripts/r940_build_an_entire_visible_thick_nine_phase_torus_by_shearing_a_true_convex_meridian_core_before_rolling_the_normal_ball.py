"""Whole closed toroidal continuation with a global normal tube and simultaneous marked and image motion."""
import json,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree
import loops as f
ctx.prec=144
R=f.RWORK
V=2*(f.SIDE+np.pi*f.BEND+f.SMOOTH)
def spine(v):
    v=np.asarray(v);end=np.pi*f.BEND+f.SMOOTH;half=f.SIDE+end;v=np.mod(v,2*half)
    sg=np.where(v<half,1.,-1.);v=np.mod(v,half);side=v<=f.SIDE
    cent=-f.bend(np.array([end]))[1][0]/2
    cx=np.zeros_like(v);cy=cx.copy();sig=cx.copy();sp=cx.copy();j=cx.copy();jp=cx.copy();az=cx.copy()
    if np.any(side):
        s=v[side];h,hp,sig[side],sp[side],theta,tp=f.fixed_side(s)
        cx[side]=s-f.SIDE/2;cy[side]=cent+h;az[side]=np.arctan(hp);j[side]=-theta;jp[side]=-tp
    ix=~side
    if np.any(ix):
        x,y,th,rt,ac=f.bend(v[ix]-f.SIDE)
        cx[ix]=f.SIDE/2+x;cy[ix]=cent+y;sig[ix]=1.;az[ix]=-th;j[ix]=rt;jp[ix]=ac
    z=v*0;vec=lambda a,b,c:np.stack([a,b,c],axis=-1)
    return vec(sg*cx,sg*cy,z),vec(sg*np.cos(az),sg*np.sin(az),z),vec(-sg*np.sin(az),sg*np.cos(az),z),vec(z,z,z+1),sig,sp,j,jp
def native(t,v,u):
    v,u=np.broadcast_arrays(v,u);grid=v.shape;v=v.ravel();u=u.ravel()
    c,T,A,Z,sig,sp,j,jp=spine(v);g0=f.ring(t,u);x,y=g0[0][:,1],g0[0][:,2];nx,ny=g0[6:8];ex,ey=-ny,nx
    k,kp=g0[4:6];a=.30*t;angle=.25*t;ct,st=np.cos(angle),np.sin(angle)
    x=x+a-R*nx;y=y-R*ny;B=1-R*k;pu=B*ex;qu=B*ey
    p2=-R*kp*ex-B*k*nx;q2=-R*kp*ey-B*k*ny;sc=lambda z,B:z[:,None]*B
    speed=sig+j*x
    core=np.stack([c+sc(x,A)+sc(y,Z),sc(speed,T),sc(pu,A)+sc(qu,Z),
                   sc(sp+jp*x,T)-sc(j*speed,A),sc(j*pu,T),sc(p2,A)+sc(q2,Z)],axis=1)
    norm=np.stack([sc(nx,A)+sc(ny,Z),sc(nx*j,T),sc(k*ex,A)+sc(k*ey,Z),
                   sc(nx*jp,T)-sc(nx*j*j,A),sc(k*ex*j,T),sc(kp*ex-k*k*nx,A)+sc(kp*ey-k*k*ny,Z)],axis=1)
    core[...,0]+=st*core[...,2];core[...,2]*=ct
    norm[...,2]=(norm[...,2]-st*norm[...,0])/ct
    d=np.linalg.norm(norm[:,0],axis=-1);N=norm[:,0]/d[:,None];W=np.empty_like(norm);W[:,0]=N
    dot=lambda a,b:np.sum(a*b,axis=-1)
    d1,d2=dot(N,norm[:,1]),dot(N,norm[:,2])
    W[:,1]=(norm[:,1]-sc(d1,N))/d[:,None];W[:,2]=(norm[:,2]-sc(d2,N))/d[:,None]
    for z,i,jj,di,dj in [(3,1,1,d1,d1),(4,1,2,d1,d2),(5,2,2,d2,d2)]:
        dij=dot(W[:,i],norm[:,jj])+dot(N,norm[:,z])
        W[:,z]=(norm[:,z]-sc(di,W[:,jj])-sc(dj,W[:,i])-sc(dij,N))/d[:,None]
    return (core+R*W).reshape(grid+(6,3)),N.reshape(grid+(3,))
def directed():
    a=arb;pi=a.pi();ri=a(21201)/10000; # use the already verified strict planar reach >2.12010030
    r=a(994)/1000;side=a(36)/100;ep=a(3)/100000;P=a(3035)/1000;tt=a(107)/100
    mu=a(1)
    for k in range(1,f.m+1):mu*=a(2*k-1)/(2*k)
    slope=4*pi*ep/side;d=a(2)/5;kc=4*ep*(pi/side)**2
    far=4*ep/d**2+2*slope*(1+2*ep/d)/d
    old=a(2148)/1000;ell=a(401)/1000;near=kc*(ell/(2*old*(ell/(2*old)).sin()))**2
    assert far<1/a(40) and near<1/a(40)
    bound=a(9);log=[]
    for k in range(128):
        t=a(2*k+1,1)/256;rr=a(1012)/1000+(tt-a(1012)/1000)*t;amplitude=a(3)*t/10
        xmax=rr+(P-rr)/(mu*(2*f.m+1))-r
        lower=min((ri+amplitude-xmax).lower(),(40-amplitude-xmax).lower())*(t/4).cos()**2
        bound=min(bound,lower.lower());log.append(float(lower.lower()))
    assert bound>2*r
    A=(P-tt)/mu;I=a(1)
    for j in range(3,2*f.m+2,2):I*=a(j-1)/j
    top=tt+A*I-r
    capx=old+side/2-a(2)/10000+a(3)/10
    rad=((capx+(a(1)/4).sin()*top)**2+((a(1)/4).cos()*top)**2).sqrt()
    d1=2*(rad+r);d0=a(990337)/100000
    delta=(d1-d0)/2
    assert delta>a(5)/10
    B=lambda q:[float(q.lower()),float(q.upper())]
    return dict(initial_diameter_upper=B(d0),whole_time_surface_reach=B(r),all_core_exterior_tube_lower=B(bound),
                positive_spine_side_tube_lower=40,opposite_spine_side_tube_lower=B(ri),terminal_diameter_lower=B(d1),
                terminal_image_lower=B(delta),terminal_two_mark_lower=3.02887488,weakest_time_cell=int(np.argmin(log)),
                old_initial_source='8e4e3933c2efb9c5d069b0d85c1352d6c24e4eb7')
def layout(nv,nu,shift=0.):
    half=V/2;e=f.SMOOTH
    v=np.unique(np.mod(np.r_[V*(np.arange(nv)+shift)/nv,
             np.linspace(0,f.SIDE,max(8,nv//4)),half+np.linspace(0,f.SIDE,max(8,nv//4)),
             [h+x for h in (0,half) for x in (0,f.SIDE,half) for z in (1,) ],
             [h+x+z*e/4 for h in (0,half) for x in (f.SIDE,half) for z in (-5,-3,-1,1,3,5)]],V))
    u=f.L*(np.arange(nu)+shift)/nu
    return np.meshgrid(v,u,indexing='ij')
def geometry(W,N,r=R):
    x=W[...,0,:].reshape(-1,3);n=N.reshape(-1,3);A=W[...,1:3,:];G=A@A.swapaxes(-1,-2)
    h=-np.einsum('...i,...ji->...j',N,W[...,3:,:])
    ii=np.stack([h[...,0],h[...,1],h[...,1],h[...,2]],-1).reshape(G.shape)
    k=np.linalg.eigvals(np.linalg.solve(G,ii)).real
    tree=cKDTree(x);ds=[tree.query(x+sg*r*n)[0].min()-r for sg in (-1,1)]
    ds.append(cKDTree(x-r*n).query(x+r*n)[0].min()-2*r)
    return G,dict(curvature=[float(k.min()),float(k.max())],gaps=[float(v) for v in ds],rank_min=float(np.linalg.det(G).min()))
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True);proof=directed()
    print('ALL_PHASES_THICK_VISIBLE_TORUS_DIRECTED',json.dumps(proof),flush=True)
    vv,uu=layout(96,161,.29);ts=np.linspace(0,1,17);rows=[];six=[];norms=[]
    for j,t in enumerate(ts):
        w,n=native(t,vv,uu);g,row=geometry(w,n)
        if j==0:
            wr,nr,_=f.whole_initial(vv,uu);restore=np.max(abs(w-wr),axis=(0,1,3)).tolist()
            g0=g;Li=np.linalg.inv(np.linalg.cholesky(g0))
        rel=np.linalg.eigvalsh(Li@g@Li.swapaxes(-1,-2));row.update(t=float(t),gram_eig=[float(rel.min()),float(rel.max())],peak=float(np.max(abs(rel-1))))
        rows.append(row)
        if j%2==0:six.append(w[:,::3]);norms.append(n[:,::3])
    fd=[];h=1.1e-5
    v=np.array([.019,.13,.275,.63,1.02,3.51,6.91,7.20,11.1]);u=np.array([.34,.68,2.91,4.01,5.18,8.73,10.21,13.49,16.51])
    for t in (0.,.37,.74,1.):
        w=native(t,v,u)[0]
        for i,pairs in ((0,[(0,1),(1,3),(2,4)]),(1,[(0,2),(1,4),(2,5)])):
            pos=native(t,v+h*(i==0),u+h*(i==1))[0];neg=native(t,v-h*(i==0),u-h*(i==1))[0]
            fd.extend([np.max(abs((pos[:,a]-neg[:,a])/(2*h)-w[:,b])) for a,b in pairs])
    assert max(fd)<2e-6,(fd,restore)
    np.savez_compressed(out/'complete-all-time-visible-thick-torus-family.npz',six=np.array(six),normal=np.array(norms),v=vv[:,0],u=uu[0,::3],t=ts[::2],fixed_initial_metric=g0[:,::3])
    rec=dict(directed=proof,states=rows,initial_six_restore=restore,independent_FD=float(max(fd)),runtime=time.monotonic()-tic)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('ACTUAL_COMPLETE_THICK_TORUS_FAMILY',json.dumps(rec),flush=True)
if __name__=='__main__':main()
