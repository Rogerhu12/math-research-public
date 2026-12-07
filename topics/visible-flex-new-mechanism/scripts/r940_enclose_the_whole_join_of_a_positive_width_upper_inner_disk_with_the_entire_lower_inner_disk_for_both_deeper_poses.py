"""Prove positive-volume continuous inner-center joins and store new obstacle-cleared center clouds.

The interval calculation uses only dyadic subdivisions and rational trigonometric charts.
""" 
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull,Delaunay,cKDTree

R=.5
q=1.15
q_ceiling=np.nextafter(q,np.inf)
pad=3.e-11
bottom_radius=.12


def local_point(p,cs,sn,side):
    w=1+p*p
    b=p**3/3
    shift=2*side*p/w
    return np.stack(((p-shift)*cs-b*cs*(4*cs*cs-3),
                     (p+shift)*sn+b*sn*(3-4*sn*sn),
                     p*p*(cs*cs-sn*sn)+side*(1-p*p)/w),axis=-1)


def chart(p,u,j,side):
    cs=(1-u*u)/(1+u*u)
    sn=2*u/(1+u*u)
    return local_point(p,(cs,-sn,-cs,sn)[j],(sn,cs,-sn,-cs)[j],side)


def hard(qs,us,side):
    p,u=np.meshgrid(qs,us,indexing='ij')
    return local_point(p,np.cos(u),np.sin(u),side)


def metric_speed(p):
    # |d(F ± R N)| ≤ (1+p²)+1/(1+p²) per unit parameter-plane speed.
    return 1+p*p+1/(1+p*p)


def point_radius(p,u):
    pc=p.mean(axis=1)
    return metric_speed(p[:,1])*(.5*(p[:,1]-p[:,0])+p[:,1]*(u[:,1]-u[:,0])/(1+u[:,0]**2))+pad


def prove_pair_join(pmax,pose,key,out):
    e,c=pose;bottom=c+R*e
    # The hard pair |a-b|≥1 was proved on the complete disk at R=.5.
    # It pays zero at matching centers without subtracting two rounded near-identical values.
    success=0;levels=[];peak=0;unresolved=[]
    from itertools import product
    for j,k in product(range(4),repeat=2):
        for a0,b0,c0 in product(range(3),range(4),range(2)):
            boxes=np.array([[[0.,pmax],[a0/3,(a0+1)/3],[b0*q_ceiling/4,(b0+1)*q_ceiling/4],[c0/2,(c0+1)/2]]])
            for level in range(52):
                if not len(boxes):break
                peak=max(peak,len(boxes));threshold=600000
                if len(boxes)>threshold:
                    unresolved.extend(boxes.tolist());break
                pp,uu,tt,vv=boxes.transpose(1,0,2)
                A=chart(pp.mean(1),uu.mean(1),j,-R)
                B=chart(tt.mean(1),vv.mean(1),k,R)
                da=point_radius(pp,uu);db=point_radius(tt,vv)
                P=A-B;V=bottom-A
                dn=np.linalg.norm(P,axis=1);vn=np.linalg.norm(V,axis=1)
                aa=(np.maximum(0.,vn-da))**2-bottom_radius**2-pad
                bb=2*(np.einsum('ij,ij->i',P,V)-(da+db)*(vn+da)-dn*da)-2*bottom_radius-pad
                cc=np.maximum(0.,np.maximum(0.,dn-da-db)**2-1-pad)
                # |a+tV-b|≥1+.12t guarantees the entire interpolated lower disk.
                val=4*aa*cc-np.minimum(0.,bb)**2
                ok=(aa>pad)&((bb>pad)|(val>pad))
                success+=int(ok.sum())
                boxes=boxes[~ok]
                levels.append([j,k,a0,b0,c0,level,int(ok.sum()),len(boxes)])
                if not len(boxes):break
                p0,u0,p1,u1=boxes.transpose(1,0,2)
                rad=np.stack((metric_speed(p0[:,1])*np.ptp(p0,axis=1)/2,
                       metric_speed(p0[:,1])*p0[:,1]*np.ptp(u0,axis=1)/(1+u0[:,0]**2),
                       metric_speed(p1[:,1])*np.ptp(p1,axis=1)/2,
                       metric_speed(p1[:,1])*p1[:,1]*np.ptp(u1,axis=1)/(1+u1[:,0]**2)),axis=1)
                split=rad.argmax(axis=1);ids=np.arange(len(boxes));mid=boxes[ids,split,:].mean(1)
                upper=boxes.copy();boxes[ids,split,1]=mid;upper[ids,split,0]=mid
                boxes=np.concatenate((boxes,upper))
            else:
                unresolved.extend(boxes.tolist())
    cert={'pmax':pmax,'hard_radius':R,'accepted_leaves':success,'unresolved':len(unresolved),'peak_level':peak,'levels':levels}
    (out/(key+'-continuous-join-certificate.json')).write_text(json.dumps(cert))
    print('TRUE_CONVEX_COMBINATIONS',key,pmax,success,len(unresolved),peak,flush=True)
    return len(unresolved)==0


def new_cloud(e,c,pmax,spacing,out):
    ang=np.arange(160)*2*np.pi/160
    pi=np.linspace(0,q,53)
    U=hard(pi,ang,-R).reshape(-1,3);U=np.concatenate((U[:1],U[len(ang):]))
    # Each lower point is an actual inward center. For pose 1 the first generator
    # is a unit vector perpendicular to the nominal axis in the xz plane.
    ex=np.array([e[2],0.,-e[0]]);ey=np.array([0.,1.,0.])
    polar=np.cos(ang)[:,None]*ex+np.sin(ang)[:,None]*ey
    Q=c+R*e
    L=np.vstack((Q,Q+(np.linspace(.12/5,.12,5)[:,None,None]*polar).reshape(-1,3)))
    original=np.r_[U,L];hull=ConvexHull(original);facets=hull.equations.copy()
    amin=original.min(0);amax=original.max(0)
    # Cubic centers in the true hard hull. A strict support padding avoids
    # accepting a point by numerical outward rounding of a hull face.
    axes=[np.arange(x+.267*spacing,y,spacing) for x,y in zip(amin,amax)]
    mesh=np.array(np.meshgrid(*axes,indexing='ij')).reshape(3,-1).T
    # First screen on the smaller hull of a real subsample. This eliminates the
    # numerical need to use a replicated approximate continuum of hard vertices.
    coarse=np.unique(np.r_[U[::13],L[::9]],axis=0)
    small_hull=ConvexHull(coarse)
    mat=small_hull.equations
    kept=[]
    for part in np.array_split(mesh,max(1,len(mesh)//640)):
        inside=np.max(part@mat[:,:3].T+mat[:,3],axis=1)<-1.e-5
        kept.append(part[inside])
    points=np.concatenate(kept)
    # Keep a checkable convex combination of four *actual* sampled inward
    # centers for each accepted grid point. The preliminary hull test is only an accelerator.
    tetra=Delaunay(coarse,qhull_options="Qbb Qc Qz Q12")
    owner=tetra.find_simplex(points)
    usable=owner>=0
    points=points[usable];owner=owner[usable]
    vertices=coarse[tetra.simplices[owner]]
    E=vertices[:,:3]-vertices[:,3,None,:]
    sig=np.linalg.svd(E,compute_uv=False)[:,-1]
    usable=sig>1.e-5
    E=E[usable];points=points[usable];vertices=vertices[usable]
    coord=np.linalg.solve(np.swapaxes(E,1,2),(points-vertices[:,3])[:,:,None])[:,:,0]
    weights=np.c_[coord,1-coord.sum(1)]
    residual=np.linalg.norm(np.einsum('ij,ijk->ik',weights,vertices)-points,axis=1)
    usable=(weights.min(1)>2.e-5)&(residual<2.e-12)
    points=points[usable];vertices=vertices[usable];weights=weights[usable]
    # Donor surface sampling has a global analytic error bound in Euclidean distance.
    pp=np.linspace(0,q,355);aa=np.arange(1536)*2*np.pi/1536
    ext=hard(pp,aa,R).reshape(-1,3)
    covering=metric_speed(q)*(.5*(pp[1]-pp[0])+q*np.pi/len(aa))+1.e-10
    ext_tree=cKDTree(ext)
    def screen(X):
        v=X-(c-R*e);z=v@e;flat=np.sqrt(np.maximum(0.,np.einsum('ij,ij->i',v,v)-z*z))
        lower=np.hypot(z,np.maximum(0.,flat-.12))
        upper=ext_tree.query(X)[0]-covering
        return np.minimum(upper,lower)-2*R
    clearance=screen(points);usable=clearance>1.e-6
    points=points[usable];vertices=vertices[usable];weights=weights[usable];clearance=clearance[usable]
    # The entire continuous upper-to-lower join was paid separately. Its
    # frozen samples reduce the gap near both contact boundaries.
    top=hard(np.linspace(0,pmax,9),ang[::8],-R).reshape(-1,3)
    low=np.r_[Q[None],Q+.12*polar[::20]]
    joins=[]
    for t in np.linspace(.04,.96,23):
        joins.append(((1-t)*top[:,None]+t*low[None]).reshape(-1,3))
    joins=np.concatenate(joins)
    # Thin out nearly identical *interior* candidates by a cubic occupancy mask;
    # keep the actual hard-centered samples verbatim.
    fill=np.r_[joins,points]
    _,idx=np.unique(np.floor(fill/(spacing*.40)).astype(int),axis=0,return_index=True)
    fill=fill[np.sort(idx)]
    A=np.r_[original,fill]
    key='cloud-spacing-'+str(spacing).replace('.','p')
    np.savez_compressed(out/(key+'.npz'),A=A,hard_upper=U,hard_lower=L,join_parameters=np.array([pmax,2*R]),fill=fill,
                        grid=points,grid_clearance=clearance,grid_tetrahedra=vertices,grid_barycentric_weights=weights,hard_hull_facets=facets,spacing=spacing,
                        R=R,initial_diameter_budget=4.88,center=c,axis=e)
    print('NEW_COMPLETE_HARD_INNER_CENTERS',key,len(U),len(L),len(points),len(fill),len(A),covering,flush=True)


def main():
    i=int(sys.argv[1]);e=np.array([0.,0.,1.]) if i==0 else np.array([-20.,0.,99.])/101
    c=np.array([0.,0.,-2.7]) if i==0 else np.array([.12,0.,-2.7])
    out=Path('out');out.mkdir(exist_ok=True)
    # Both calibrated 3D fills use the same proven continuous join.
    if not prove_pair_join(.45,(e,c),'whole-donor-p045',out):
        raise ArithmeticError('the requested whole four-parameter join has remaining boxes')
    for h in (.17,.115):new_cloud(e,c,.45,h,out)


if __name__=='__main__':main()
