"""Choose a genuine constant-K cap and two bounded-curvature mirror meridians at one length."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline, CubicHermiteSpline
from scipy.optimize import least_squares, root
from scipy.spatial import cKDTree

cfg = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2]); out.mkdir(exist_ok=True,parents=True)
bank = Path(sys.argv[3])
data = np.load(next(bank.rglob(cfg['donor_member'])))
W = data['world_six']; N = data['outward']; ids = [0,len(W)//4]
r = .944
start=np.array([[W[i,0,c],W[i,0,1],np.arctan2(W[i,2,c],W[i,2,1]),-data['longitudinal_curvature'][i]]
                for i,c in zip(ids,[0,2])])
print('two full actual Cauchy axis points, tangents and curvatures',start.tolist(),flush=True)

nodes,weights=leggauss(20)
def cap_curve(R,a,H,angle,u):
    h=a/R
    lat=np.arcsin(np.sin(angle)*np.sin(u))
    phi=np.arctan2(np.sin(angle)*np.cos(u),np.cos(angle))/h
    s=h*np.sin(lat)
    cc=np.cos(lat)
    k=np.sqrt(np.maximum(.00001,1-s*s))
    z=R*lat/2*np.sum(weights*np.sqrt(np.maximum(.00001,1-(h*np.sin(lat[...,None]*(nodes+1)/2))**2)),axis=-1)
    X=np.stack([a*cc*np.sin(phi),H+a*(cc*np.cos(phi)-1),z],axis=-1)
    no=np.stack([k*np.sin(phi),k*np.cos(phi),s],axis=-1)
    return X,no,k/(a*cc),a*cc/(R*R*k)

whole=np.load(next(bank.rglob('complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz')))
native=whole['world_six_global_rows']
native=native[(len(native)-1)//2:]
old_shape=[]; sharp_nodes=[]
for axis,c in zip([0,native.shape[1]//4],[0,2]):
    rows=native[:,axis]; points=rows[:,0][:,[c,1]]
    d=cfg['template_polar_disk_radius']
    ok=np.flatnonzero((points[:,1]>1.510001)&(np.arange(len(rows))<=np.flatnonzero(points[:,0]>d)[-1]))
    angle=np.unwrap(np.arctan2(rows[ok,2,c],rows[ok,2,1]))
    vel=rows[ok,2][:,[c,1]]; acc=rows[ok,5][:,[c,1]]
    rad=(vel[:,1]*acc[:,0]-vel[:,0]*acc[:,1])/np.linalg.norm(vel,axis=1)**3
    line=np.vstack(([points[0,0],1.51],points[ok],[d,float(whole['physical_top_height'])]))
    angles=np.r_[0,angle,-np.pi/2]
    values=np.r_[0,rad,0]
    ell=np.r_[0,np.cumsum(np.linalg.norm(np.diff(line,axis=0),axis=-1))]
    take=np.r_[True,np.diff(ell)>1e-10]
    u0=ell[take]/ell[-1]
    old_shape.append(CubicHermiteSpline(u0,angles[take],ell[-1]*values[take]))
    # The previous geometric transition stations are retained where the actual curvature changes rapidly.
    q0=values[take]
    vv=np.flatnonzero(abs(np.diff(q0))>.065)
    sharp_nodes.extend(u0[np.unique(np.r_[vv,vv+1])])
    print('real recovered full meridian',axis,len(u0),ell[-1],q0.min(),q0.max(),flush=True)
class Model:
    def __init__(self,n):
        self.u=np.unique(np.r_[np.linspace(0,1,n),sharp_nodes]); n=len(self.u)
        d=3; nk=12;knots=np.r_[np.zeros(d),np.linspace(0,1,nk-d+1),np.ones(d)]
        bs=BSpline(knots,np.eye(nk),d)
        ab,w=leggauss(4);self.integration=np.diff(self.u)[:,None]*w/2
        self.B=bs(self.u);self.D=bs.derivative()(self.u)
        mid=self.u[:-1,None]+np.diff(self.u)[:,None]*(ab+1)/2
        self.Bmid=bs(mid.ravel()).reshape(n-1,4,nk)
        self.base=np.column_stack([z(self.u) for z in old_shape]);self.base_der=np.column_stack([z(self.u,1) for z in old_shape])
        self.middle=np.stack([z(mid) for z in old_shape],axis=-1)
        self.h=knots[d+1]-knots[d]
        self.ca,self.cu=np.meshgrid(np.linspace(0,1,7),np.linspace(0,np.pi/2,12),indexing='ij')
    def physical(self,z):
        R,a,H,angle,L=z[:5]
        a1,b1,ka,ma=cap_curve(R,a,H,np.array([angle,angle]),np.array([0.,np.pi/2]))
        target=np.array([[a1[0,0],a1[0,1],angle*R/a-np.pi/2,-1/a],
                         [a1[1,2],a1[1,1],np.arcsin(np.clip(a/R*np.sin(angle),-.99999,.99999))-np.pi/2,-ma[1]]])
        co=np.empty((2,self.B.shape[1]))
        co[:,0]=start[:,2]-self.base[0];co[:,-1]=target[:,2]-self.base[-1]
        co[:,1]=co[:,0]+self.h*(L*start[:,3]-self.base_der[0])/3
        co[:,-2]=co[:,-1]-self.h*(L*target[:,3]-self.base_der[-1])/3
        co[:,2:-2]=z[5:].reshape(2,-1)
        beta=self.base+self.B@co.T
        curvature=(self.base_der+self.D@co.T)/L
        mid=self.middle+np.einsum('ijb,ab->ija',self.Bmid,co)
        vel=np.stack([np.sin(mid),np.cos(mid)],axis=-1)
        incr=L*np.einsum('ij,ijas->ias',self.integration,vel)
        X=start[:,:2]+np.concatenate([np.zeros((1,2,2)),np.cumsum(incr,axis=0)])
        normal=np.stack([np.cos(beta),-np.sin(beta)],axis=-1)
        cx,cn,k1,k2=cap_curve(R,a,H,self.ca*angle,self.cu)
        return target,X,normal,curvature,cx,cn,k1,k2,co,beta
    def residual(self,z,stage,reg=.03):
        target,X,N,curv,C,CN,k1,k2,co,beta=self.physical(z)
        R,a,H,ang,L=z[:5]
        plus=lambda x:np.maximum(0,x).ravel()
        terms=[400*(X[-1]-target[:,:2]).ravel(),14*plus(np.abs(curv)-1/.946),
               17*plus(np.linalg.norm(X,axis=-1)-4.708),
               17*plus(np.linalg.norm(X-r*N,axis=-1)+r-4.708),
               16*plus(np.linalg.norm(C,axis=-1)-4.708),
               16*plus(np.linalg.norm(C-r*CN,axis=-1)+r-4.708),
               12*plus(np.maximum(k1,k2)-1/.946),
               14*plus([a/R*np.sin(ang)-.98,ang*R/a-1.53]),
               100*plus([.52-R*ang,.105-np.log(a/R)**2]),
               11*plus(.15-X[:,:,0]),8*plus(-.01-X[:,:,1]),reg*np.diff(co,n=2).ravel()]
        if stage:
            # Both signed-center orders along each mirrored meridian and between the two planes.
            # The entire true donor and complete positive cap are checked again on a separate dense grid.
            x=np.concatenate([np.column_stack([X[:,0,0],X[:,0,1],0*beta[:,0]]),
                              np.column_stack([0*beta[:,1],X[:,1,1],X[:,1,0]])])
            no=np.concatenate([np.column_stack([N[:,0,0],N[:,0,1],0*beta[:,0]]),
                               np.column_stack([0*beta[:,1],N[:,1,1],N[:,1,0]])])
            ix=slice(None,None,max(1,len(X)//25))
            core=W[::32,0]
            coreN=NATIVE_NORMAL[::32]
            ray=x[ix]; nn=no[ix]
            allx=np.concatenate([ray,ray*[-1,1,-1],core,C.reshape(-1,3)])
            alln=np.concatenate([nn,nn*[-1,1,-1],coreN,CN.reshape(-1,3)])
            for sig in [-1,1]:
                dd=cKDTree(allx-sig*r*alln).query(ray+sig*r*nn)[0]
                terms.append(9*plus(2*r-dd))
        return np.concatenate(terms)

NATIVE_NORMAL=N.copy()
lo=np.r_[[.96,.96,3.55,.005,2.7],np.full(16,-3.0)]
hi=np.r_[[18.,35.,4.708,1.48,7.2],np.full(16,2.6)]
def initial(choice):
    R,a,H,ang,L,sg,sw=choice
    z=np.r_[R,a,H,ang,L,np.zeros(16)]
    target,*_=Model(9).physical(z)
    s=np.arange(2,10)/11
    base=(1-s[None,:])*(start[:,2,None]-np.array([z(0) for z in old_shape])[:,None])+s[None,:]*(target[:,2,None]-np.array([z(1) for z in old_shape])[:,None])
    z[5:]=(base+np.array([sg,sw])[:,None]*np.sin(2*np.pi*s)[None,:]).ravel()
    return np.clip(z,lo+1.e-5,hi-1.e-5)

def diagnose(model,z):
    T,X,no,curv,C,CN,k1,k2,co,beta=model.physical(z)
    return dict(z=z.tolist(),endpoint=float(np.linalg.norm(X[-1]-T[:,:2],axis=-1).max()),
                meridian_max_curvature=float(abs(curv).max()),cap_max_curvature=float(np.maximum(k1,k2).max()),
                max_point_diameter=float(2*max(np.linalg.norm(X,axis=-1).max(),np.linalg.norm(C,axis=-1).max())),
                max_inner_diameter=float(2*(r+max(np.linalg.norm(X-r*no,axis=-1).max(),np.linalg.norm(C-r*CN,axis=-1).max()))),
                smallest_axial_radius=float(X[:,:,0].min()),target_six_axes=T.tolist(),
                ends_xyz=X[-1].tolist(),opposite_turn_product_min=float((curv[:,0]*curv[:,1]).min()),
                total_positive_meridian_turn=(z[4]*np.trapezoid(np.maximum(0,curv),x=model.u,axis=0)).tolist())

rng=np.random.default_rng(4784116)
cases=cfg['cases']; coarse=Model(35); check=Model(381)
scores=[]
for i,case in enumerate(cases):
    z=initial(case)
    fit=least_squares(lambda x:coarse.residual(x,False,.045),z,bounds=(lo,hi),x_scale='jac',
                      max_nfev=cfg['first_iterations'],ftol=2.e-10,xtol=1.e-10)
    rec=diagnose(check,fit.x)
    score=(8*rec['endpoint']+max(0,rec['meridian_max_curvature']-1/.946)
           +max(0,rec['max_inner_diameter']-9.416)+max(0,rec['max_point_diameter']-9.416))
    scores.append((score,i,fit.x))
    print('complete spindle and both axis seed',i,round(score,7),rec['endpoint'],
          rec['meridian_max_curvature'],rec['max_inner_diameter'],fit.x[:5].tolist(),flush=True)
all_results=[]
for _,i,z in sorted(scores)[:cfg['refined_cases']]:
    for n,stage,reg,it in [(83,True,.022,90),(161,True,.007,70)]:
        trial=Model(n)
        fit=least_squares(lambda x:trial.residual(x,stage,reg),z,bounds=(lo,hi),x_scale='jac',
                          max_nfev=it,ftol=2.e-11,xtol=1.e-11)
        z=fit.x
    fine=Model(1601)
    # Restore the two coordinates at both actual rim points on the independent fine integration.
    from itertools import combinations
    for axis in range(2):
        coords=np.arange(8)+5+axis*8
        def err(coeff,indices):
            test=z.copy();test[indices]=coeff
            target,xy,*_=fine.physical(test)
            return xy[-1,axis]-target[axis,:2]
        base_err=err(z[coords],coords)
        jac=np.column_stack([(err(z[coords]+np.eye(8)[k]*1e-6,coords)-base_err)/1e-6 for k in range(8)])
        pair=max(combinations(range(8),2),key=lambda ij:abs(np.linalg.det(jac[:,ij])))
        indices=coords[list(pair)]
        sol=root(lambda v:err(v,indices),z[indices],tol=2e-12)
        if np.max(np.abs(sol.fun))<1.e-9:z[indices]=sol.x
    T,X,no,curv,C,CN,k1,k2,co,beta=fine.physical(z)
    rec=diagnose(fine,z)
    # Hold every meridian point, all available true donor rim points, the hard cylinder and the whole polar patch.
    R,a,H,ang,L=z[:5]
    th,omega=np.meshgrid(np.linspace(0,ang,51),np.arange(512)*2*np.pi/512,indexing='ij')
    CC,NN,kap1,kap2=cap_curve(R,a,H,th,omega)
    arms=[];norms=[]
    for k in [-1,1]:
        arms += [np.column_stack([k*X[:,0,0],X[:,0,1],0*beta[:,0]]),np.column_stack([0*beta[:,1],X[:,1,1],k*X[:,1,0]])]
        norms += [np.column_stack([k*no[:,0,0],no[:,0,1],0*beta[:,0]]),np.column_stack([0*beta[:,1],no[:,1,1],k*no[:,1,0]])]
    arms.extend([CC.reshape(-1,3),W[:,0]]);norms.extend([NN.reshape(-1,3),NATIVE_NORMAL])
    Xw=np.concatenate(arms);Mw=np.concatenate(norms)
    Xw=np.concatenate([Xw,Xw*[1,-1,1]]);Mw=np.concatenate([Mw,Mw*[1,-1,1]])
    rec['held_points']=len(Xw)
    rec['held_six_geometry']=dict(opposite_gap=float(cKDTree(Xw-r*Mw).query(Xw+r*Mw)[0].min()-2*r),
                                 point_gap_plus=float(cKDTree(Xw).query(Xw+r*Mw)[0].min()-r),
                                 point_gap_minus=float(cKDTree(Xw).query(Xw-r*Mw)[0].min()-r),
                                 inner_diameter=float(2*(np.linalg.norm(Xw-r*Mw,axis=-1).max()+r)),
                                 point_diameter=float(2*np.linalg.norm(Xw,axis=-1).max()))
    np.savez_compressed(out/f'continued-true-reference-spindle-and-full-two-axes-{i}.npz',parameters=z,
                        arclength=L*fine.u,world_axis_radius_height=X,world_axis_unit_normals=no,
                        tangent_angles=beta,actual_plane_curvature=curv,spline_coefficients=co,
                        full_cap=CC,full_cap_normal=NN,cap_colatitude=th,cap_longitude=omega,
                        cap_principal_curvatures=np.stack([kap1,kap2],axis=-1),start_actual_cauchy=start,
                        terminal_actual_cauchy=T,held_points=Xw,held_normals=Mw)
    print('held full anisotropic cap and mirror meridians',i,json.dumps(rec),flush=True)
    all_results.append(rec)
(out/'all-cap-and-meridian-results.json').write_text(json.dumps(all_results,indent=2))
