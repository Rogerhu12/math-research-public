"""Evaluate the actual broad-shoulder parent at independent fixed material nodes after inverse registration."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import ORD,EXT,layout,field
from r938_a_large_inclined_upper_pose_and_a_broad_return_with_a_compressed_angular_layer import S5
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import folded_world,poles
from r938_true_generator_frames_and_two_short_rigid_sectors_at_the_lower_rim import smooth,opening,six_product,derivatives
from r938_material_connection_and_compact_spatial_patches_for_the_scale_four_return import patch,bump
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import basis,norm,dot,ball_table,triangle_distance
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import rotation_differential,time_basis,product
from r938_two_fixed_collar_radial_clocks_on_the_actual_scale_four_bending_sphere import registered_six,gram_data,Clock
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import hard_disks,whole_disk

def raw_at(s,p,t,q):
    # s, p are a Cartesian grid. This copy evaluates the exact retained source's basis at new inverse nodes.
    k2,k3=layout()[2:4];F=field(s,p,0.).reshape(-1,6,3);w=time_basis(t);v=np.tensordot(w,q,axes=1)
    a=variable(s,(1,0,0));broad=1-smooth((a-(EXT+.015))/(k3-1/64-(EXT+.015)))
    Q,_=rotation_differential(v[-2]);upper=F@Q.T;upper[:,0]+=v[-1]
    low=folded_world(np.r_[s,k3],p,t).reshape(len(s)+1,len(p),6,3)[:-1].reshape(-1,6,3)
    Y=low+product(tuple(np.repeat(broad.at(i,0),len(p)) for i in range(3)),upper-low)
    windows=[]
    for center,width in ((1.0643931435048084,.21),(1.1237862870096171,.24),(1.3019657175240429,.28),
                         (1.3613588610288516,.27),(1.65,.32),(1.95,.23),(2.16,.18)):
        rad=[h/width**k for k,h in enumerate(bump((s-center)/width))]
        for phase,pw in ((0.,.77),(1.1277512089809514,.81),(np.pi/2,.78),(np.pi,.93),
                         (4.994326782629927,.80),(5.155434098198635,.62)):
            ang=[h/pw**k for k,h in enumerate(bump(((p-phase+np.pi)%(2*np.pi)-np.pi)/pw))]
            windows.append(np.stack([(rad[i][:,None]*ang[j]).ravel() for i,j in ORD],axis=1))
    B=six_product(opening(s,p),np.concatenate((basis(s,p),patch(s,p),np.stack(windows,axis=2)),axis=2))
    gate=S5((k3-a-1/256)/(.095-1/256));gf=np.stack([np.repeat(gate.at(i,0) if j==0 else np.zeros_like(s),len(p))
                                                      for i,j in ORD],axis=1)
    Y+=six_product(gf,B)@v[:B.shape[2]]
    a=variable(s[:,None],(1,0,0));ang=variable(p[None,:],(0,1,0))
    phi=[ang*0+1]
    for k in (1,2,3):phi.extend((k*ang).sincos())
    dr=S5((a-(EXT+.02))/(k2-EXT-.02))*S5((k3-1/64-a)/(k3-1/64-k2))
    Y+=np.stack([derivatives(dr*f,s,p) for f in phi],axis=2)@v[B.shape[2]:-2]
    return Y.reshape(len(s),len(p),6,3)

def inverse_read(mesh,q,t,c,tau):
    clock=Clock();floor=clock.lower_speed(c)
    if floor<.015:raise ValueError('inverse material comparison has a nonpositive derivative bound')
    target,p=np.broadcast_arrays(mesh.s[:,None],mesh.p[None,:])
    s=clock.inverse(target,p,c);P=clock.value(s,p,c);root_error=float(np.max(abs(P[:,:,0]-target)))
    if root_error>2.e-11:raise ValueError('inverse material residual exceeds tolerance')
    if not np.any(c):Y=raw_at(mesh.s,mesh.p,t,q).reshape(-1,6,3)
    else:Y=np.stack([raw_at(s[:,j],np.array([mesh.p[j]]),t,q)[:,0] for j in range(mesh.na)],axis=1).reshape(-1,6,3)
    Y=registered_six(Y,P.reshape(-1,6));G,g,ev,comp=gram_data(Y,mesh.fixed)
    T,V,A,B,C=np.moveaxis(Y[:,1:],1,0);n=np.cross(T,V);n/=norm(n)[:,None]
    inv=np.linalg.inv(np.linalg.cholesky(G));S=np.stack((dot(A,n),dot(B,n),dot(B,n),dot(C,n)),axis=1).reshape(-1,2,2)
    curv=np.linalg.eigvalsh(inv@S@inv.transpose(0,2,1))
    X,N=poles(t);v=np.tensordot(time_basis(t),q[:,-2:],axes=1);Q,_=rotation_differential(v[0])
    X[0]=Q@X[0]+v[1];N[0]=Q@N[0];pos=np.vstack((Y[:,0],X));norms=np.vstack((n,N))
    balls,D,pair,zero=ball_table(pos,norms,tau,30);macro,fi=triangle_distance(pos[mesh.witness],mesh.initial_tri)
    ii,j,k=np.unravel_index(np.argmax(abs(comp)),comp.shape);ic,jc=np.unravel_index(np.argmax(abs(curv)),curv.shape)
    li=int(np.argmin(ev[:,0]));packet=(Y,n,G,None,ev,None,curv,balls,pos,norms);actual_caps=hard_disks(mesh,t,packet,tau,1)
    disk={};ix=mesh.moving
    for sg in (-1,1):
        for tag,h,delta,rad in [('lower source',0,sg*tau,tau),('shoulder source',sg,0,tau),('opposite centers',sg,-sg*tau,2*tau)]:
            dist,bound,u,vv=whole_disk(pos[ix]+h*tau*norms[ix],t,delta,1);j0=int(np.argmin(dist))
            disk[tag+str(sg)]=dict(penetration=float(rad-dist[j0]),lower_comparison=float(rad-min(bound)),
                                   material=mesh.label(ix[j0]),lower=[float(u[j0]),float(vv[j0])])
    return dict(t=float(t),D=D,D0=mesh.initial_D,diameter_pair=[mesh.label(k) for k in pair],tau=tau,
        max_gram_operator=float(abs(ev-1).max()),max_normalized_component=float(abs(comp[ii,j,k])),
        component_label=[mesh.label(ii),int(j),int(k)],curvature_ratio=float(abs(curv[ic,jc])*tau),
        curvature_at=[mesh.label(ic),float(curv[ic,jc]),ev[ic].tolist()],minimum_metric=[mesh.label(li),ev[li].tolist()],
        ordered_ball_ratio=balls[0][0],ordered_ball_at=[mesh.label(balls[0][1]),mesh.label(balls[0][2]),balls[0][3]],
        distinct_coincidences=[[mesh.label(i),mesh.label(j)] for i,j in zero],macro_ratio=macro/mesh.initial_D,
        macro_distance_to_whole_initial_PL=macro,closest_face=fi,hard_disks=actual_caps,disk=disk,
        inverse_residual=root_error,clock_derivative_floor=floor)
