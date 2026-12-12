"""Evaluate a waist-preserving normal support and a positive similarity on the T18 movie."""
import numpy as np


def support_prices(field, reference, area_weight, mesh, options, previous):
    X, Xu, Xv, Xuu, Xuv, Xvv = field

    def dot(left, right):
        return np.einsum('ijk,ijk->jk', left, right)

    def cross(left, right):
        return np.cross(left, right, axisa=0, axisb=0, axisc=0)

    g00, g01, g11 = dot(Xu, Xu), dot(Xu, Xv), dot(Xv, Xv)
    unnormalized = cross(Xv, Xu)
    jac = np.sqrt(dot(unnormalized, unnormalized))
    N = unnormalized / jac
    nz = N[2]
    l, m, n = (-dot(N, jet) for jet in (Xuu, Xuv, Xvv))
    det = jac**2
    Nu = Xu*((g11*l-g01*m)/det) + Xv*((g00*m-g01*l)/det)
    Nv = Xu*((g11*m-g01*n)/det) + Xv*((g00*n-g01*m)/det)
    H = (g11*l - 2*g01*m + g00*n)/(2*det)
    weight = 8*area_weight*jac
    A, M, U = (float(np.sum(weight*f)) for f in (1, H, H*nz**2))
    e = np.zeros((3, 1, 1))
    e[2] = 1
    W = nz*e - nz**2*N/2
    Wu = Nu[2]*(e - nz*N) - nz**2*Nu/2
    Wv = Nv[2]*(e - nz*N) - nz**2*Nv/2
    c = 2*np.pi/3
    k = np.pi/15
    def measure(Y,Yu,Yv):
        G0, G1, G2 = dot(Yu, Yu), dot(Yu, Yv), dot(Yv, Yv)
        jacobian = dot(cross(Yv, Yu), N)
        if np.min(jacobian) <= 0:
            return None
        L = dot(Yu, Nu)
        mixed1, mixed2 = dot(Yu, Nv), dot(Yv, Nu)
        B = (mixed1+mixed2)/2
        C = dot(Yv, Nv)
        D = jacobian**2
        halftrace = (G2*L-2*G1*B+G0*C)/(2*D)
        gap = np.sqrt(np.maximum(0, halftrace**2-(L*C-B**2)/D))
        Kmin, Kmax = float((halftrace-gap).min()), float((halftrace+gap).max())
        ra, rb, rc = reference
        off = (G1-G0*rb/ra)/np.sqrt(ra*rc-rb**2)
        d0 = G0/ra
        d1 = (G2-2*G1*rb/ra+G0*(rb/ra)**2)/(rc-rb**2/ra)
        center = (d0+d1)/2
        radius = np.hypot((d0-d1)/2, off)
        actual_A = 8*np.sum(area_weight*jacobian)
        actual_M = 8*np.sum(area_weight*jacobian*halftrace)
        volume = 8*np.sum(area_weight*jacobian*dot(Y,N))/3
        return [actual_A,actual_M,float(np.min(center-radius)),float(np.max(center+radius)),
                1/Kmax,-1/Kmin,float(dot(Y,N).min()),
                float((Yu[2]/(1-mesh.v[:,None])).min()),float(np.abs(mixed1-mixed2).max()),volume]

    if options.get('mirror_goals'):
        from r940_fit_three_mirror_lengths_area_and_integrated_mean_curvature_on_each_physical_sphere import price
        return price(X,Xu,Xv,N,Nu,Nv,A,M,H,weight,measure,options,previous)
    if options.get('free_axis_modes'):
        return axis_modes(X,Xu,Xv,N,Nu,Nv,nz,e,A,M,H,weight,measure,options,previous)
    results = []
    for index, anchor in enumerate(options['initial_supports']):
        if previous:
            first_A, first_M, last = previous[index][:3]
        else:
            first_A, first_M, last = A-anchor*U-k*anchor**2, M-c*anchor, anchor
        aa = first_A*c*c+first_M**2*k
        bb = -2*first_A*M*c+first_M**2*U
        cc = first_A*M*M-first_M**2*A
        disc = bb*bb-4*aa*cc
        unavailable = [first_A, first_M, last] + [np.nan]*11
        if disc <= 0:
            results.append(unavailable)
            continue
        pivot = -.5*(bb+np.copysign(np.sqrt(disc), bb))
        roots = [pivot/aa, cc/pivot]
        h = min(roots, key=lambda x: abs(x-last))
        scale = first_M/(M-c*h)
        if scale <= 0 or (not previous and abs(h-anchor)>1.e-9):
            results.append(unavailable)
            continue
        Y = scale*(X-h*W)
        Yu = scale*(Xu-h*Wu)
        Yv = scale*(Xv-h*Wv)
        measured = measure(Y,Yu,Yv)
        if measured is None:
            results.append(unavailable)
            continue
        area_new,mean_new,*geometry,volume = measured
        results.append([first_A,first_M,h,scale,area_new-first_A,mean_new-first_M,*geometry,abs(2*aa*h+bb)])
    return results



def axis_modes(X,Xu,Xv,N,Nu,Nv,z,ez,A,M,H,weight,measure,options,previous):
    degrees = np.arange(1,5)
    total = 2*(degrees[:,None]+degrees[None,:])
    Q = 4*np.pi*(1 - 4*degrees[:,None]*degrees[None,:]/(total-1))/(total+1)
    p = np.array([3/(4*np.pi),0.,0.,0.])
    modes = np.eye(4)[:,1:]
    modes[0,:] = -3/(2*degrees[1:]+1)
    chol = np.linalg.cholesky(-modes.T@Q@modes)
    modes = np.linalg.solve(chol, modes.T).T
    area_gradient = np.array([2*np.sum(weight*H*z**(2*j)) for j in degrees])
    volume_gradient = np.array([np.sum(weight*z**(2*j)) for j in degrees])
    A0,M0 = previous[0][:2] if previous else (A,M)
    base = (M0-M)*p
    delta = A+area_gradient@base+base@Q@base-A0
    b = modes.T@(area_gradient+2*Q@base)
    v = modes.T@volume_gradient
    b2 = b@b
    disc = b2+4*delta
    angle = options['terminal_angle']
    if min(b2,disc) <= 0:
        return [[A0,M0]+[np.nan]*16 for _ in range(2)]
    u = b/np.sqrt(b2)
    v = v-u*(v@u)
    vnorm = np.linalg.norm(v)
    results = []
    # The reverse physical half has a small smooth phase increasing from zero at the middle.
    for factor in (0., angle*(1-2*options['physical_time'])**2):
        theta = factor*vnorm
        # Stable small root before an orthogonal turn in the plane of the volume response.
        root = -2*delta*b/(b2*(1+np.sqrt(disc/b2)))
        root += .5*np.sqrt(disc)*(2*np.sin(theta/2)**2*u-np.sinc(theta/np.pi)*factor*v)
        coeff = base+modes@root
        h,hp,hpp = np.zeros_like(z),np.zeros_like(z),np.zeros_like(z)
        for q,j in zip(coeff,degrees):
            n = 2*j
            h += q*z**n
            hp += n*q*z**(n-1)
            hpp += n*(n-1)*q*z**(n-2)
        normal_part = h-z*hp
        direction = ez-z*N
        measured = measure(X+normal_part*N+hp*ez,
                           Xu+normal_part*Nu+hpp*Nu[2]*direction,
                           Xv+normal_part*Nv+hpp*Nv[2]*direction)
        if measured is None:
            results.append([A0,M0]+[np.nan]*16)
            continue
        actual_A,actual_M,*geometry,volume = measured
        results.append([A0,M0,float(np.linalg.norm(root)),1.,actual_A-A0,actual_M-M0,
                        *geometry,disc,volume,vnorm,float(np.linalg.norm(b)),float(abs(coeff).sum())])
    return results

def summarize(clocks, rows, anchors, diameter, out, level, free_modes=False):
    rows = np.asarray(rows)
    report = []
    labels = ['true_support', 'positive_scale', 'area_residual', 'mean_residual',
              'gram_low', 'gram_high', 'inner_focal_radius', 'outer_focal_radius',
              'star_support', 'regular_height_speed', 'mixed_symmetry_error',
              'moment_root_slope']
    if free_modes:
        labels = labels[:-1]+['discriminant','volume','projected_volume_gradient','area_gradient_norm','support_coefficient_l1']
        labels[0] = 'free_mode_norm'
    for i, anchor in enumerate(anchors):
        a = rows[:,i,:]
        valid = np.isfinite(a[:,3])
        low = a[valid].min(axis=0) if np.any(valid) else np.full(a.shape[1],np.nan)
        high = a[valid].max(axis=0) if np.any(valid) else np.full(a.shape[1],np.nan)
        bounds = {label:[float(low[j+2]),float(high[j+2])]
                  for j,label in enumerate(labels)}
        bounds['initial_diameter_upper'] = diameter+2*abs(anchor)/np.sqrt(3)
        bounds['initial_support'] = anchor
        bounds['half_clocks'] = len(clocks)
        bounds['regular_root_clocks'] = int(np.count_nonzero(valid))
        bounds['first_failed_clock'] = None if np.all(valid) else float(clocks[np.flatnonzero(~valid)[0]])
        if free_modes:
            bounds['outer_endpoint_volume'] = float(a[0,14])
        report.append(bounds)
    np.savez_compressed(out/f't18-normal-square-two-moments-{level}.npz',clocks=clocks,rows=rows)
    return report
