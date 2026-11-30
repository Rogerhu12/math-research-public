"""Evaluate the actual complete threefold phase surfaces and fixed Hölder markers on one material triangulation."""
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_join_disk import control
from reach10_m3_closed_one import bern_poly


def coefficients(tensor,coordinates):
    knots,*jets=tensor;rows=[]
    for x in coordinates:
        i=max(0,min(len(knots)-2,int(np.searchsorted(knots,x)-1)));h=knots[i+1]-knots[i]
        rows.append(bern_poly(control(*jets,i,h),(x-knots[i])/h))
    return np.array(rows)


def real_samples(c,shift,grid=768):
    # Work on an oversampled grid so both physical Nyquist contributions
    # are distinct before evaluating a general (also off-grid) phase shift.
    k=np.arange(c.shape[1]);phase=np.exp(-1j*k*shift)
    ret=np.fft.irfft(c*phase[None,:,None],n=2*grid,axis=1)*(2*grid)
    return ret[:,::8]


def rotate(A,angle):
    c,s=np.cos(angle),np.sin(angle)
    R=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
    return A@R.T


def mark(xy,side,rho):
    # Local displacements are stored separately; at these radii adding an
    # O(1e-23) height directly to the O(1) pole altitude loses every marker.
    R=rho/16;d=rho/3
    centers=[(d,0.),(-d,0.),(0.,d)] if side>0 else [(0.,0.)]
    numbers=[1,2,3] if side>0 else [4]
    out=np.zeros(xy.shape[:-1])
    for (cx,cy),j in zip(centers,numbers):
        u=np.hypot(xy[...,0]-cx,xy[...,1]-cy)/R
        inside=u<1;v=u[inside]
        out[inside]+=2.**-17*R**2*v**(2+j/5)*(1-v*v)**4
    return out


def faces(nrings,n):
    result=[];last=1+nrings*n
    for j in range(n):
        k=(j+1)%n;result.append([0,1+k,1+j])
        for i in range(nrings-1):
            a=1+i*n
            result.extend(([a+j,a+k,a+n+j],[a+k,a+n+k,a+n+j]))
        a=1+(nrings-1)*n;result.append([last,a+j,a+k])
    result=np.asarray(result,dtype=np.int32)
    edges=np.sort(np.vstack((result[:,[0,1]],result[:,[1,2]],result[:,[2,0]])),axis=1)
    E,count=np.unique(edges,axis=0,return_counts=True)
    if np.any(count!=2) or last+1-len(E)+len(result)!=2:
        raise ValueError('Invalid two-cap spherical triangulation')
    return result


def frames(output,cap_folder,prefix,collar,O,T,cap_return,inner_tensor=None):
    N=192;theta=2*np.pi*np.arange(N)/N;rho=cap_return['physical_flat_cuff_radius']
    center=0.
    if inner_tensor is None:
        with np.load(cap_folder/'complete-disk-768.npz',allow_pickle=False) as v:
            r=v['r'].copy();wedge=v['X'].copy()
            if int(v['rotational_copies'])!=3 or wedge.shape!=(len(r),256,3):
                raise ValueError('Incomplete physical threefold disk material mesh')
    else:
        r,wedge,center=inner_tensor
        if wedge.shape!=(len(r),256,3):raise ValueError('Incomplete certified Cartesian tensor material rings')
    left=collar[0][0]
    safe_flat=4.99e-8
    if rho!=5e-8:raise ValueError('Unexpected nominal microcap radius')
    valid=np.flatnonzero((r>safe_flat)&(r<left))
    idx=valid[np.unique(np.linspace(0,len(valid)-1,95,dtype=int))]
    if len(idx)<10 or np.min(np.diff(r[idx]))<=0:raise ValueError('Missing physical internal cap rings')
    whole=np.concatenate([rotate(wedge[idx],2*np.pi*j/3) for j in range(3)],axis=1)
    cap_modes=np.fft.rfft(whole@O.T+T,axis=1)/768;cap_modes[:,384]*=.5
    pre=coefficients(prefix,np.linspace(0.,prefix[0][-1],137))
    col=coefficients(collar,collar[0][-2::-1])
    flat_r=rho*np.unique(np.r_[1/32,1/16,1/8,1/4,np.linspace(1/3-1/16,1/3+1/16,13),1/2,3/4,1.])
    flat_r[-1]=safe_flat
    flath=np.stack((np.cos(theta),np.sin(theta),np.zeros(N)),axis=-1)@O.T
    pole=T+O[:,2]*center
    flat=flat_r[:,None,None]*flath[None]+pole
    sign=np.array([1.,1.,-1.])
    if np.max(abs(pole[:2]))>0 or np.max(abs(flat[:,:,2]-pole[2]))>0:
        raise ValueError('Cap phase must preserve the marked material patch exactly')
    rows=[];topology=None;fixed=None;lowest=float('inf')
    for stage,t in enumerate((0.,.25,.5,.75,1.)):
        a=t*np.pi
        # Exterior F_t(s,theta) = Rot(a) F_0(s,theta-a). Use its exact
        # polar formula on each marked flat disk, independent of t by identity.
        upper=np.concatenate((rotate(real_samples(pre,a),a),rotate(real_samples(col,a),a),
                              rotate(real_samples(cap_modes[::-1],a),a),flat[::-1]))
        nr=len(upper);all_rings=np.concatenate([upper[-1:0:-1]*sign,upper])
        base=np.vstack((pole*sign,all_rings.reshape(-1,3),pole))
        if topology is None:topology=faces(len(all_rings),N)
        # The first flat rings lie nearest the lower pole, and the last
        # ones nearest the upper pole; the middle nonflat rings are unmarked.
        nflat=len(flat_r)*N;low=np.arange(1,nflat+1);up=np.arange(len(base)-1-nflat,len(base)-1)
        nheld=int(np.count_nonzero(flat_r<=rho/2))*N
        held=np.r_[0,low[:nheld],up[-nheld:],len(base)-1].astype(np.int64)
        dz=np.zeros(len(base));dz[np.r_[0,low]]=mark(base[np.r_[0,low],:2],-1,rho)
        dz[np.r_[up,len(base)-1]]=mark(base[np.r_[up,len(base)-1],:2],1,rho)
        if np.max(dz)<=0:raise ValueError('The actual material triangulation omitted the markers')
        if fixed is None:fixed=(base[held].copy(),dz[held].copy())
        if not np.array_equal(base[held],fixed[0]) or not np.array_equal(dz[held],fixed[1]):
            raise ValueError('A fixed material vertex moved')
        lowest=min(lowest,float(np.min(upper[1:,:,2])))
        path=output/f'phase-{stage}.npz'
        np.savez_compressed(path,base_vertices=base,marker_vertical_offset=dz,triangles=topology,
            held_vertex_indices=held,t=t,flat_patch_radius=safe_flat,marker_epsilon=2.**-17,
            marker_radii=rho/16,pole_rest_heights=[-pole[2],pole[2]])
        if path.stat().st_size>=5_000_000:raise ValueError('Phase mesh exceeds the project single-file limit')
        support=[float(base[:,0].max()),float(-base[:,0].min())]
        rows.append(dict(t=t,file=path.name,sha256=dn.hashfile(path),vertices=len(base),faces=len(topology),
            held_vertices=len(held),held_diameter_lower_at_poles=2*abs(pole[2]),max_marker_z=float(dz.max()),
            support_samples=support,maximum_sample_origin_radius=float(np.linalg.norm(base,axis=1).max())))
    return dict(meshes=rows,Euler=2,actual_material_patch_radius=rho/2,guaranteed_flat_radius=safe_flat,
        flat_vertices_identical=True,sampled_upper_off_equator_height_lower=lowest,
        vertex_definition='base_vertices + marker_vertical_offset times the vertical unit vector',
        background_phase='Rotate_z(pi*t) times X(s,theta-pi*t), all t; exact identity on both fixed planar disks',
        sampled_support_gap=rows[0]['support_samples'][0]-rows[-1]['support_samples'][0],
        whole_continuous_curvature_and_distance_proved_here=False)
