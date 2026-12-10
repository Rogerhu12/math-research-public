"""Invert the actual outward normal map onto regular spatial material meshes of both physical disk interiors."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.linalg import eigh
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import (
    ContactSupport,IntegralClock,sphere_fields,TAU,Isothermal,LocalMap,audit)
from r940_change_the_real_fourteenth_spatial_cap_by_the_complete_marked_dirichlet_spectrum_and_price_its_unknown_poles import DiskEnergy,frames
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import sphere,quad

def union(X,N,R,E,d):
    if d is None:return X,R
    top,ax,ay,width,angle=d;az=.10;rad=.303;center=np.array([.008,-.012,top-rad-az])
    c=np.cos(angle);s=np.sin(angle);rot=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    P=rot@np.diag([ax**2,ay**2,az**2])@rot.T;PN=N@P
    h=np.sqrt(np.sum(PN*N,axis=1));X2=center+rad*N+PN/h[:,None]
    q=(E@PN[:,:,None])[:,:,0]
    Q=rad*np.eye(2)+E@P@E.transpose(0,2,1)/h[:,None,None]-q[:,:,None]*q[:,None,:]/h[:,None,None]**3
    gap=np.sum((X2-X)*N,axis=1);t=np.clip((gap+width)/(2*width),0,1)
    f=t**3*(10+t*(-15+6*t));ff=15*t*t*(1-t)**2/width
    bal=2*width*t**4*(2.5+t*(-3+t))+np.maximum(0.,gap-width)-gap*f
    v=(E@(X2-X)[:,:,None])[:,:,0];X=X+f[:,None]*(X2-X)+bal[:,None]*N
    R=(1-f[:,None])*R+f[:,None]*np.c_[Q[:,0,0],Q[:,0,1],Q[:,1,1]]+bal[:,None]*[1,0,1]+ff[:,None]*np.c_[v[:,0]**2,v[:,0]*v[:,1],v[:,1]**2]
    return X,R

def stationarity(S):
    rows=[]
    for off in (.137,.631):
        u=(np.arange(20011)+off)*TAU/20011;Y,Yp,Ypp=S.centers(u);H=np.linalg.norm(Yp[:,:2],axis=1)
        T=Yp[:,:2]/H[:,None];D=(Ypp[:,1]*T[:,0]-Ypp[:,0]*T[:,1]);Z=Yp[:,2]/H
        V=Ypp[:,2]-Z*(Ypp[:,:2]*T).sum(axis=1);a=np.arctan2(D,np.sqrt(V*V+(D*Z)**2));ii=a.argmin()
        rows.append(dict(H_min=float(H.min()),D_min=float(D.min()),limiting_latitude=float(a[ii]),limiting_parameter=float(u[ii]),
            bad_horizontal=int((D<=0).sum()),bad_at_point_three=int((a<=.30).sum())))
    return rows

def forward(S,C,d,n):
    a=np.arctan2(n[:,1],n[:,0]);v=np.arcsin(np.clip(n[:,2],-1.,1.));b=S.boundary(a)
    vv=np.maximum(v,b['b']+3e-13)
    X,N,R,e,f=S.world(a,vv-b['b'],b);E=np.stack((e,f),axis=1);X,R=union(X,N,R,E,d)
    D=X-C.O;rad=np.linalg.norm(D,axis=1)
    return X,N,R,E,D/rad[:,None],rad
def root(S,C,d,tar,init,maxit):
    n=init.copy();hist=[];X,N,R,E,om,rad=forward(S,C,d,n)
    for it in range(maxit):
        res=tar-om;norm=np.linalg.norm(res,axis=1);active=norm>3e-10
        hist.append([float(norm.max()),int(active.sum())])
        if not active.any():break
        idx=np.flatnonzero(active);P=E[idx].transpose(0,2,1)@quad(R[idx]);o=om[idx];P-=o[:,:,None]*(o[:,None,:]@P)
        # Solve the tangent least-squares problem without an azimuth coordinate singularity.
        u,sv,vh=np.linalg.svd(P/rad[idx,None,None],full_matrices=False)
        du=(vh.transpose(0,2,1)@((u.transpose(0,2,1)@res[idx,:,None])/np.maximum(sv[:,:,None],1e-10)))[:,:,0]
        du*=np.minimum(1.,.22/np.maximum(1e-15,np.linalg.norm(du,axis=1)))[:,None]
        dn=(E[idx].transpose(0,2,1)@du[:,:,None])[:,:,0]
        pending=np.arange(len(idx))
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            if not len(pending):break
            i=idx[pending];raw=N[i]+alpha*dn[pending];raw/=np.linalg.norm(raw,axis=1)[:,None]
            xx,nn,rr,ee,oo,rad1=forward(S,C,d,raw)
            er=np.linalg.norm(oo-tar[i],axis=1);yes=er<norm[i]*(1-1e-8)
            iy=i[yes];X[iy]=xx[yes];N[iy]=nn[yes];R[iy]=rr[yes];E[iy]=ee[yes];om[iy]=oo[yes];rad[iy]=rad1[yes];pending=pending[~yes]
        if it>7 and hist[-1]==hist[-2]:break
    return (X,N,R,E,om,rad),hist
def mesh(S,C,d,x,nr,n,off):
    angle=(np.arange(n)+off)*TAU/n;r=np.r_[np.arange(nr)/nr,1.]
    ss=np.r_[np.repeat(r[:-1]*C.L,n),C.L];uu=np.r_[np.tile(angle,nr),0.]
    a=C.angles(ss,uu)[0];v=C.latitude(ss,a)[0];target,_,_=sphere(a,v)
    seedaz=(np.arange(99)+.277)*TAU/99;b=S.boundary(seedaz);vv=np.linspace(.000001,.999999,34)[:,None]*(np.pi/2-b['b'])+b['b']
    n0=sphere(np.tile(seedaz,34),vv.ravel())[0];_,nn,_,_,om,_=forward(S,C,d,n0)
    tree=cKDTree(om);i=tree.query(target[n:])[1];initial=nn[i]
    (X,N,R,E,om,rad),hist=root(S,C,d,target[n:],initial,33)
    err=np.linalg.norm(om-target[n:],axis=1)
    # Diagnose failures explicitly before calculating any conformal modulus on this mesh.
    bad=np.flatnonzero(err>2e-7)
    report=dict(nodes=len(ss),unresolved=len(bad),max_residual=float(err.max()),worst_normal=N[err.argmax()].tolist(),worst_su=[float(ss[n+err.argmax()]),float(uu[n+err.argmax()])],iterations=hist)
    if len(bad):report['failed_nodes']=[(bad+n).tolist(),err[bad].tolist()]
    rim=S.curve(angle)[0][0];rr=np.linalg.norm(rim-C.O,axis=1);om=np.vstack([(rim-C.O)/rr[:,None],om]);rad=np.r_[rr,rad]
    aa=np.arctan2(om[:,1],om[:,0]);el=np.arcsin(np.clip(om[:,2],-1.,1.));U=1/rad+sphere_fields(aa,el,C)[:,0]@x[:63]
    X=C.O+om/U[:,None];faces=[]
    for k in range(nr):
        for j in range(n):
            a=k*n+j;b=k*n+(j+1)%n
            faces.extend([(a,b,n*nr)] if k+1==nr else [(a,b,b+n),(a,b+n,a+n)])
    f=np.asarray(faces,int);min_ch=float(np.linalg.norm(X[f[:,0]]-X[f[:,1]],axis=1).min())
    report['min_chord']=min_ch
    if not len(bad):
        disk=DiskEnergy(f,np.arange(n),frames(angle,6));Z,state=disk.solve(X)
        bd=np.c_[np.cos(angle),np.sin(angle)];flat=np.vstack([(1-k/nr)*bd for k in range(nr)]+[np.zeros((1,2))])
        ze,_=disk.solve(flat);vals=eigh(Z,ze,eigvals_only=True)
        report.update(boundary_spectrum=[float(vals[0]),float(vals[-1])],first_pair=(np.pi*Z[:2,:2]).tolist(),
          actual_center=X[-1].tolist(),min_radial_support=float(np.sum((X[n:]-C.O)*N,axis=1).min()))
    return report,dict(X=X,normals=N,material_s=ss,material_u=uu,faces=f,residual=err)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    data=np.load(f('actual-donor-support-and-inherited-physical-and-material-fields.npz'))
    x=data['parent'];assert json.loads(str(data['chosen']))['temperature']==.000025
    d=json.loads(str(data['chosen']))['donor'];S=ContactSupport(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),
         np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    C=IntegralClock(S,{**cfg,'velocity_width':.08});test=stationarity(S);print(json.dumps(dict(low_normal_test=test,donor=d)),flush=True)
    records=[]
    for j,dd in enumerate([None,d]):
        for k,grid in enumerate(cfg['spatial_grids']):
            res,mem=mesh(S,C,dd,x,*grid);res.update(shape=j,grid=grid);records.append(res)
            print(json.dumps({a:b for a,b in res.items() if a!='failed_nodes'}),flush=True)
            np.savez_compressed(out/f'actual-spatial-polar-mesh-{j}-{k}.npz',**mem)
            (out/'normal-inversion-on-complete-spatial-ray-grids.json').write_text(json.dumps(dict(rim=test,charts=records)))
if __name__=='__main__':main()
