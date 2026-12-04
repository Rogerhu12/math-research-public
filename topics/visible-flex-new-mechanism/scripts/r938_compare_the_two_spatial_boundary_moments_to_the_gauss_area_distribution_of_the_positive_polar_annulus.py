"""Compare the two physical hard-rim fluxes to the radial curvature distribution on the positive Gauss image."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,periodic


def body(Y,P):
    X,T,U=Y[:3];eu=U/np.linalg.norm(U,axis=1)[:,None];N=np.cross(U,T);N/=np.linalg.norm(N,axis=1)[:,None]
    th=np.unwrap(np.arctan2(N[:,1],N[:,0]))
    if min(np.diff(np.r_[th,th[0]+TAU]))<=0:raise ValueError('The measured Gauss rim is not a degree-one longitude graph')
    area=.5*TAU*np.cross(X,U).mean(axis=0)
    mer=TAU*P*T.mean(axis=0)
    return area,mer,periodic(th,N[:,2]),N


def projected_transport(C,Y0,Y1,nz,nr,na,targets,radius):
    L,M,fl,_=body(Y0,C.pf);R,Q,fr,_=body(Y1,C.ends[1,0]);area=L-R;flux=M-Q
    a,b=C.start,C.length;theta=TAU*(np.arange(na)+.37641)/na
    f=fl(theta);g=fr(theta);shifts=np.array([-C.vf-f.mean(),-C.ends[1,1]-g.mean()])
    raw_gap=float(min(g-f));f=f+shifts[0];g=g+shifts[1]
    if min(g-f)<=0:raise ValueError('The two finite Gauss graphs are not nested')
    grid=np.linspace(min(f.min(),g.min())-1e-12,max(f.max(),g.max())+1e-12,nz+1)
    def binweights(theta):
        z0=fl(theta)+shifts[0];z1=fr(theta)+shifts[1]
        return TAU*np.maximum(0,np.minimum(z1[:,None],grid[1:])-np.maximum(z0[:,None],grid[:-1])).mean(axis=0)
    mass=binweights(theta)
    cuts=np.unique(np.r_[np.linspace(a,b,nr+1),C.stop]);l=cuts[:-1];r=cuts[1:]
    x,wt=np.polynomial.legendre.leggauss(6)
    ss=(l+r)[:,None]/2+((r-l)/2)[:,None]*x;P=C.field(ss)[0]
    mat=(P@wt)*(r-l)*np.pi;gm=TAU*(C.field(l)[1]-C.field(r)[1]);K=np.maximum(0.,gm/mat)
    B=1/radius;V=np.where(mass>0)[0];g0,g1=grid[V],grid[V+1];mass=mass[V];shape=(len(l),len(V))
    ii,jj=np.indices(shape);id0=ii.ravel();id1=jj.ravel()
    # Variables are radial support and the bounded angular potential. A fixed common constant removes the area gauge.
    nv=len(l)+len(V);rows=np.arange(id0.size)
    A=coo_matrix((np.r_[-np.ones_like(id0),-K[id0]],(np.r_[rows,rows],np.r_[id0,len(l)+id1])),shape=(len(rows),nv)).tocsr()
    scale=np.sum(gm)/sum(mass)
    if abs(scale-1)>2e-10:raise ValueError('Inconsistent measured sphere and radial mass')
    cost=np.r_[mat,mass*scale];bounds=[(None,None)]*len(l)+[(-1000.,1000.)]*len(V)
    bounds[len(l)+len(V)//2]=(0.,0.)
    def H(K,z,d,e):
        x=e*z;return d*z+np.where(x>0,(B+K/B)*x,2*np.sqrt(np.maximum(0.,K))*x)
    rows_out=[];pots=[]
    # A second integral uses upper boxes for K,P on complete radial subdivisions and the full angular bin extrema.
    dd=np.unique(np.r_[np.linspace(a,b,nr*6+1),C.stop]);t0,t1=dd[:-1],dd[1:]
    mid=(t0+t1)/2;hh=(t1-t0)/2;p,v,acc=C.field(mid);kv=-acc/p
    md=max(abs(C.coeff));Vmax=max(abs(C.vf),abs(C.ends[1,1]),abs(C.vc));Pmin=min(C.pf,C.pc,C.ends[1,0])
    Pmax=max(C.pf,C.pc)+C.L*Vmax if hasattr(C,'L') else max(C.pf,C.pc)+C.length*Vmax
    grad=(len(C.coeff)-1)*max(abs(np.diff(C.coeff)))/(C.stop-C.start)/Pmin+md*Vmax/Pmin**2
    kmin=np.maximum(0.,kv-grad*hh);kmax=kv+grad*hh;sph=mid>=C.stop
    kmin[sph]=C.ends[1,2];kmax[sph]=C.ends[1,2]
    pp=p+Vmax*hh;pm=p-Vmax*hh
    angle_check=TAU*(np.arange(2*na)+.1183)/(2*na);newmass=binweights(angle_check)[V]
    for d,e in targets:
        # Radius trace maximization is convex in z; a height-bin endpoint attains its maximum.
        bnd=np.maximum(H(K[:,None],g0,d,e),H(K[:,None],g1,d,e))
        sol=linprog(cost,A_ub=A,b_ub=-bnd.ravel(),bounds=bounds,method='highs')
        if not sol.success:raise RuntimeError('Transport potential solve failed: '+sol.message)
        vpot=sol.x[len(l):];pots.append(vpot.copy())
        stat=d*area[2]+e*flux[2]
        worst=-np.inf*np.ones_like(mid)
        for z in (g0,g1):
            ez=e*z
            rhs=d*z+np.where(ez>0,(B+kmax[:,None]/B)*ez,2*np.sqrt(kmin[:,None])*ez)
            rhs-=np.where(vpot>=0,kmin[:,None],kmax[:,None])*vpot
            worst=np.maximum(worst,np.max(rhs,axis=1))
        upper=float(newmass@vpot+TAU*np.sum((t1-t0)*np.where(worst>=0,pp,pm)*worst))
        rows_out.append(dict(d=d,e=e,true_boundary_target=float(stat),coarse_dual=float(sol.fun),
                             refined_potential_upper=upper,coarse_gap=float(stat-sol.fun),refined_gap=float(stat-upper),
                             maximum_bin_mass_change=float(np.max(abs(newmass-mass))),potential_max=float(max(abs(vpot)))))
    return dict(A=area.tolist(),M=flux.tolist(),reference_radius=radius,rim_height_mean_corrections=shifts.tolist(),
                raw_spherical_gap=raw_gap,gaussian_area=float(gm.sum()),material_area=float(mat.sum()),
                z_bins=len(V),radial_cells=len(l),angle_nodes=na,rows=rows_out),dict(potentials=np.array(pots),z_left=g0,z_right=g1)
