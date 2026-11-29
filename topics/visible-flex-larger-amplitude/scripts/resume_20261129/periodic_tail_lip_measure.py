"""Independent true-initial Cartesian lip rows and full-period background diagnostics."""
import numpy as np
import ruled_closed_lip_system as geometry


def row_comparison(j, b):
    u = j[...,1,:]
    p = j[...,2,:]
    u0 = b[...,1,:]
    p0 = b[...,2,:]
    u = u/np.linalg.norm(u,axis=-1)[...,None]
    u0 = u0/np.linalg.norm(u0,axis=-1)[...,None]
    f = geometry.dot(u,p)
    F = geometry.dot(u0,p0)
    g = geometry.dot(p,p)
    G = geometry.dot(p0,p0)
    W = G-F*F
    if np.min(W)<=0:
        raise ArithmeticError("singular physical initial angular frame")
    a = f-F
    z = (g-G-2*F*a)/W
    return np.stack((.5*(abs(z)+np.sqrt(z*z+4*a*a/W)),abs(a),abs(g-G)),axis=-1)


def curvature(j):
    u,p = j[...,1,:],j[...,2,:]
    normal = np.cross(u,p)
    area = np.linalg.norm(normal,axis=-1)
    normal /= np.maximum(area,1e-13)[...,None]
    l,m,n = [geometry.dot(j[...,k,:],normal) for k in (3,4,5)]
    return (l*n-m*m)/np.maximum(area**2,1e-25)


def measure(world, phases, nx, nq):
    x = (np.arange(nx)+.31)/nx
    # Explicitly include the material grip longitudes on *all* pieces. The
    # lips at these angles are free in the complete basis and are measured.
    q = np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                       world.donor.center,world.donor.center+world.donor.shift])
    xx,qq = np.meshgrid(x,q,indexing="ij")
    initial = [world.chart(i,xx,qq,0.) for i in range(4)]
    ini = [geometry.quantities(j) for j in initial]
    grip = (q<.015)
    start = []
    for i in (1,3):
        G = ini[i][0]
        k = curvature(initial[i])
        start.append(dict(piece=i,maximum_initial_angular_gram_spread=float(np.max(np.ptp(G[...,2],axis=1))),
             maximum_initial_mixed_gram_spread=float(np.max(np.ptp(G[...,1],axis=1))),
             largest_angular_minimum_gaussian_curvature=float(np.max(np.min(k,axis=1))),
             smallest_angular_maximum_gaussian_curvature=float(np.min(np.max(k,axis=1)))))
    rows = []
    pieces = []
    peak = np.full((2,3),-1.)
    worst = [None,None]
    motion = np.zeros((2,2))
    xxerr = 0.
    for t in phases:
        js = [world.chart(i,xx,qq,t) for i in range(4)] if t else initial
        facts = []
        values = []
        for i,j in enumerate(js):
            g,area,normal,k,_,_ = geometry.quantities(j)
            xxerr = max(xxerr,float(np.max(abs(g[...,0]/ini[i][0][...,0]-1))))
            facts.append([float(np.max(geometry.rel(g,ini[i][0]))),float(np.max(abs(k))),
                          float(np.min(area/ini[i][1]))])
            if i in (1,3):
                a = (i-1)//2
                rr = row_comparison(j,initial[i])
                mm = np.max(rr,axis=(0,1))
                if mm[0]>peak[a,0]:
                    v,h = np.unravel_index(np.argmax(rr[...,0]),rr[...,0].shape)
                    worst[a] = dict(alpha=float(t),material_x=float(i+x[v]),material_psi=float(q[h]))
                peak[a] = np.maximum(peak[a],mm)
                delta = j[:,grip]-initial[i][:,grip]
                motion[a] = np.maximum(motion[a],[np.max(np.linalg.norm(delta[...,0,:],axis=-1)),
                                                 np.max(np.linalg.norm(delta[...,1:3,:],axis=-1))])
                values.append(float(mm[0]))
        ch = geometry.Chords(js,7.3,1.)
        v = np.array(facts)
        rows.append([float(t),float(v[:,0].max()),float(v[:,1].max()),float(v[:,2].min()),ch.maximum,*values])
        pieces.append(facts)
    a = np.array(rows)
    p = np.array(pieces)
    return dict(rows=rows,columns=["alpha","actual_initial_gram","curvature","minimum_relative_area",
                "real_inverse_normal_chord","outer_true_two_rows","inner_true_two_rows"],
         maximum_gram=float(a[:,1].max()),maximum_curvature=float(a[:,2].max()),
         minimum_area=float(a[:,3].min()),maximum_normal_chord=float(a[:,4].max()),
         hard_transverse_metric_relative=xxerr,maximum_endpoint_quadrature_residual=world.max_root,
         minimum_observed_endpoint_matrix_singular=world.min_root_singular,
         independent_closed_lip_rows=[dict(piece=1+2*i,maximum_true_initial_operator=peak[i,0],
             maximum_mixed_difference=peak[i,1],maximum_angular_difference=peak[i,2],worst_operator=worst[i],
             maximum_lip_motion_at_core_grip_longitudes=motion[i,0],
             maximum_lip_first_jet_change_at_core_grip_longitudes=motion[i,1]) for i in range(2)],
         initial_angular_dependence_and_K=start,
         pieces={name:dict(maximum_gram=float(p[:,i,0].max()),maximum_curvature=float(p[:,i,1].max()),
                     minimum_relative_area=float(p[:,i,2].min()))
                     for i,name in enumerate(("exact_upper","outer_lip","exact_lower","inner_lip"))})
