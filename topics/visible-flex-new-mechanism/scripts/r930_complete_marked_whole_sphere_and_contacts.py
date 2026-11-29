"""One welded material sphere with the R930 orbit, both static R926 caps and both hard wings."""
import numpy as np
from r859_material_two_jets_with_variations import lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import HARD,RIM,TOP,END,connector
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import cap_bend
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r925_complete_marked_shell_and_both_ordered_phase_balls import known_fields,ordered_ball_min
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import cartesian,disk_mesh,analytic_receipt,polar
from r930_registered_cartesian_surface_and_full_orbit import START,WIDTH,covariance,metric

MIRROR=np.asarray([1.,1.,-1.])


def fixed_geometry(book,phi,n,sign):
    key=[n,sign,phi.tolist()]
    def read():
        vertices,faces=disk_mesh(phi,sign,max(12,len(phi)))
        row=cartesian(vertices[:,0],vertices[:,1],sign)
        return dict(vertices=vertices,faces=faces,six=row['six'],mark=row['mark'],relief=row['relief'])
    return book.unit('R930_literal_fixed_R926_grip_and_complete_cap_mesh',key,read)


def signed_wings(world,phi,n,beta):
    key=[phi.tolist(),n,float(beta)]
    def read():
        low,high=known_fields(phi,n,beta)
        t=np.linspace(0.,START,n+1)[:-1]
        T,P=np.meshgrid(t,phi+beta,indexing='ij')
        small=world.original('bridge',T,P)
        N=T.size
        small=push(small.reshape(-1,6,3),np.broadcast_to(np.eye(2),(N,2,2)),
                   np.zeros((N,2,2,2)),beta).reshape(small.shape)
        return dict(lower=np.concatenate((low,small)),upper=high)
    return world.book.unit('R930_both_hard_wings_with_the_entire_open_waist_collar',key,read)


def attach(upper,top,bottom):
    # Material order goes from the common unreflected waist up to the grip.
    nr,nphi=upper.shape[:2]
    lower=upper[1:]*MIRROR
    vertices=[upper.reshape(-1,6,3),lower.reshape(-1,6,3)]
    U=np.arange(nr*nphi,dtype=int).reshape(nr,nphi)
    L=np.vstack((U[0],np.arange((nr-1)*nphi,dtype=int).reshape(nr-1,nphi)+U.size))
    cursor=U.size+lower.shape[0]*nphi
    faces=[]
    for side,ring,cap in ((1,U,top),(-1,L,bottom)):
        ids=np.arange(len(cap['vertices']))+cursor
        vertices.append(cap['six'])
        cursor+=len(ids)
        ring=np.vstack((ring,ids[:nphi]))
        a,b=ring[:-1],ring[1:]
        aj,bj=np.roll(a,-1,axis=1),np.roll(b,-1,axis=1)
        ribbon=np.concatenate([np.stack((a,aj,bj),axis=-1).reshape(-1,3),
                               np.stack((a,bj,b),axis=-1).reshape(-1,3)])
        faces.extend((ribbon if side==1 else ribbon[:,::-1],ids[cap['faces']]))
    faces=np.concatenate(faces);V=np.concatenate(vertices)
    e=np.sort(np.concatenate((faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]])),axis=1)
    unique,counts=np.unique(e,axis=0,return_counts=True)
    chi=len(V)-len(unique)+len(faces)
    if chi!=2 or np.any(counts!=2) or len(np.unique(faces))!=len(V):
        raise ValueError('actual two-cap material mesh has a topology or seam error')
    return V,faces,int(chi)


def seams(world,phi,beta,moving):
    p=phi+beta;n=len(phi)
    D=np.broadcast_to(np.eye(2),(n,2,2)).copy();H=np.zeros((n,2,2,2))
    low=world.original('bridge',np.zeros_like(p),p).copy()
    low[...,0,2]+=START
    D[:,0,0]=WIDTH;start=push(low,D,H,beta)
    # Read the terminal radius in the separate, unbent meridian chart that
    # defines the stationary inward radial coordinate of the true R925 wing.
    radius=connector(variable(END,(1,0,0)),lift(0.),0.)[0]
    D[:,0,0]=-WIDTH*radius.at(1,0);H[:,0,0,0]=-WIDTH**2*radius.at(2,0)
    high=world.original('plate',np.zeros_like(p),p)
    end=push(high,D,H,beta)
    D[:,0,0]=1.;H[:,0,0,0]=0.
    rho=HARD-variable(np.zeros_like(p),(1,0,0));sn,cs=variable(p,(0,1,0)).sincos()
    wing=push(six(cap_bend(rho*cs,rho*sn,lift(TOP)),p.shape),D,H,beta)
    fixed=polar(HARD,phi,1)['six'];fixed_down=polar(HARD,phi,-1)['six']
    return np.stack((moving[0]-start,moving[-1]-end,wing-fixed,wing*MIRROR-fixed_down))


def snapshot(world,y,phi,beta,order):
    n=max(4,order+3)
    key=[world.tag(),y.tolist(),phi.tolist(),float(beta),n]
    def read():
        moving=world.orbit(y[:,None],phi[None,:],beta)
        wings=signed_wings(world,phi,n,beta);orig=signed_wings(world,phi,n,0.)
        up,down=(fixed_geometry(world.book,phi,n,sign) for sign in (1,-1))
        rings=np.concatenate((wings['lower'],moving['six'],wings['upper']))
        complete,faces,chi=attach(rings,up,down)
        d=.07*float(np.sum(abs(world.q)))
        D=2.999+2*d
        tau=max(.09005,.03*D)
        balls,kappa_tau=ordered_ball_min(complete,tau)
        hard=[]
        for label in ('lower','upper'):
            val,_=covariance(metric(wings[label]),metric(orig[label]))
            hard.append(val)
        witness=orig['lower'][0,0,0]
        a=None
        if beta==np.pi:
            # Every actual triangle at this very phase, including both complete
            # stationary signed marked caps, is inside its Cartesian vertex box.
            V=complete[:,0][faces]
            delta=np.maximum(np.maximum(V.min(axis=1)-witness,witness-V.max(axis=1)),0.)
            a=float(np.min(np.linalg.norm(delta,axis=1)))
        return dict(complete_six=complete,triangles=faces,chi=chi,
                    all_four_actual_seam_differences=seams(world,phi,beta,moving['six']),
                    finite_ball_witnesses=balls,curvature_times_budget=kappa_tau,
                    hard_gram=hard,fixed_grip_mark_values=[up['mark'],down['mark']],
                    fixed_relief_values=[up['relief'],down['relief']],
                    minimum_map_jacobian=float(np.min(moving['jacobian'])),
                    finite_antipodal_image_enclosure=a,original_world_witness=witness,
                    diameter_continuous_upper=D,held_motion_continuous_lower=.9035-d,
                    tested_radius=tau,grip_diameter=2*HARD,
                    zero_control_r926=analytic_receipt() if not np.any(world.q) else None,
                    corrected_reach_continuously_proved=not np.any(world.q),
                    metric_continuously_proved=False)
    return world.book.unit('R930_actual_phase_welded_marked_sphere_all_ordered_signed_balls',key,read)
