"""Measure the thin physical corrections in the moving angular frame of each actual supported rim."""
import numpy as np
from scipy.spatial import cKDTree
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_restore_the_actual_normal_acceleration_of_each_wide_hard_circle_and_vary_its_supported_spatial_sections as geom

def stations(raw,ends,n,levels):
    u=S.tau*(np.arange(n)+.379)/n
    plots=[];coords=[];points=[];normals=[]
    for side,(body,co) in enumerate(zip(raw.corner,ends)):
        P,T,U,A,M,D=S.sample(co,u)
        Nz=geom.unit(np.cross(U,T));d=np.cross(D,T)+np.cross(U,M)
        Nu=(d-Nz*geom.dot(Nz,d)[:,None])/geom.norm(np.cross(U,T))[:,None]
        B=np.column_stack([f(u) for f in body.frame]);slope=np.einsum('nij,nj->ni',np.linalg.pinv(np.stack((U,raw.r*B),axis=2)),T)[:,1]
        direction=np.sign(slope)*(1-2*side)
        for frac in levels:
            v=frac*body.w*direction
            nh=Nz*np.sqrt(1-v*v)[:,None]+B*v[:,None]
            phi=np.arctan2(nh[:,1],nh[:,0]);theta=np.arctan2(nh[:,2],np.hypot(nh[:,0],nh[:,1]))
            t0,t1=(np.arctan(a.data(phi)[:,0]) for a in raw.rims)
            x=(theta-t0)/(t1-t0)
            if frac==0:x=np.full(n,side,dtype=float)
            use=(x>=0)&(x<=1)
            if not np.any(use):
                plots.append(dict(side=side,normalized_canal_fraction=float(frac),retained=0));continue
            Q,center,six=raw.geometry(x[use],phi[use]);N,low,high=geom.combine(six)
            cur=np.maximum(abs(low),abs(high));j=int(np.argmax(cur))
            plots.append(dict(side=side,normalized_canal_fraction=float(frac),retained=int(sum(use)),maximum_curvature=float(cur[j]),
                location=[float(x[use][j]),float(u[use][j])],minimum_area=float(np.min(geom.norm(np.cross(six[2],six[1])))),
                maximum_origin_radius=float(max(geom.norm(six[0])))))
            coords.append(np.column_stack((np.full(sum(use),side),np.full(sum(use),frac),x[use],u[use],phi[use],low,high)))
            points.append(six[0]);normals.append(N)
    return plots,np.concatenate(coords),np.concatenate(points),np.concatenate(normals)

def test_contacts(X,N,hard,radii):
    flip=np.array([1.,1.,-1.]);X=np.r_[X,hard[0]];N=np.r_[N,hard[1]]
    X=np.r_[X,X*flip];N=np.r_[N,N*flip];tree=cKDTree(X);ret=[]
    for r in radii:
        row=[]
        for sign in (-1,1):
            nearest,j=tree.query(X+sign*r*N);i=int(np.argmin(nearest))
            row.append(dict(sign=sign,penetration=float(r-nearest[i]),source=i,target=int(j[i]),chord=float(geom.norm(X[i]-X[j[i]]))))
        ret.append(dict(radius=float(r),ordered=row))
    return ret
