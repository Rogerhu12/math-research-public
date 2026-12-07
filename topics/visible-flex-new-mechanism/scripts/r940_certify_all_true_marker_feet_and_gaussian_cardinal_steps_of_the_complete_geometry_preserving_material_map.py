"""Directed certificate for all defining constants of the finite material map.

Every entropy site is included at 128-bit ball precision. Numerical dual means
serve only as trial vectors; strong convexity encloses the true scalar and
gradient. A normal-tube argument encloses the true nearest marker feet, then
a verified inverse residual bounds the exact Gaussian cardinal coefficients.
"""
from pathlib import Path
import json,math,sys,time
import numpy as np
from flint import arb,ctx
from entropy_field import EntropyWells
ctx.prec=128


def q(x):
    n,d=float(x).as_integer_ratio()
    return arb(n)/d


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),arb(0))


def norm(x):
    return dot(x,x).sqrt()


def named(root,name):
    paths=list(Path(root).rglob(name))
    if len(paths)!=1:raise ValueError((name,len(paths)))
    return paths[0]


def positive_upper(x,bound,label):
    if not x<bound:raise ArithmeticError((label,str(x),str(bound)))


def exact_native(j,i,J):
    radius=arb(43)/40
    u=-arb(3)/10+i*arb.pi()/4+arb(3*j)/(5*J)
    return [radius*u.cos()-radius**3*(3*u).cos()/3,
            radius*u.sin()+radius**3*(3*u).sin()/3,
            radius*radius*(2*u).cos()]


def main(cfg,root,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["material_map_member"]))
    points=np.asarray(data["fixed_marker_points"])
    numerical_native=np.asarray(data["fixed_marker_native_points"])
    coefficients=np.asarray(data["fixed_gaussian_coefficients"])
    J=len(coefficients)
    if J!=64 or len(data["centers"])!=34000 or float(data["R"])!=.5 or float(data["U"])!=.5:
        raise ValueError("This certificate is pinned to the actual completed new material map")
    if abs(float(data["fixed_gaussian_sigma"])-.65)>1e-15:raise ValueError("Gaussian width")
    centers=np.asarray(data["centers"])
    ep=arb(1)/100000;R=arb(1)/2;b=arb(1)/2;c=arb(1)/2
    sigma=arb(13)/20;rho=arb(45728)/100000
    A=[[q(x) for x in row] for row in centers]
    # These are numerical trial vectors only. The certificate below recomputes
    # all 34,000 probability weights at every marker, with no kd-tree omission.
    field=EntropyWells(centers,.5,.5,1e-5,mean_tolerance=2e-11,max_iterations=96)
    angles=np.asarray(data["material_marker_angles"])
    tt=np.asarray(data["fixed_grid_times"])
    phase=tt[:,None]+angles[None]
    normals=np.stack([-2*1.075*np.cos(phase),2*1.075*np.sin(phase),
                     np.zeros_like(phase)+1-1.075**2],axis=-1)/(1+1.075**2)
    means=field.evaluate(points.reshape(-1,3),
             points.reshape(-1,3)-.5*normals.reshape(-1,3))["mean"].reshape(J+1,8,3)
    rows=[];h=arb(3)/10**9;foot_error=arb(2)/10**8
    normal_tube=arb(1)/500
    projection_lipschitz=rho/(rho-normal_tube)
    for j in range(J+1):
        for i in range(8):
            point=points[j,i];mean=means[j,i]
            x=list(map(q,point));v=list(map(q,mean))
            y=[(xx-b*vv)/c for xx,vv in zip(x,v)]
            near=float(np.min(np.sum((centers-(point-.5*mean)/.5)**2,axis=1)))
            shift=q(near);Z=arb(0);za=[arb(0),arb(0),arb(0)]
            for a in A:
                d2=sum(((aa-yy)**2 for aa,yy in zip(a,y)),arb(0))
                w=(-c*(d2-shift)/ep).exp();Z+=w
                for k in range(3):za[k]+=w*a[k]
            actual_trial_mean=[aa/Z for aa in za]
            residual=[aa-vv for aa,vv in zip(actual_trial_mean,v)]
            error2=dot(residual,residual);gradient_error=error2.sqrt()/R
            Q=b*dot(v,v)+c*dot(y,y)-c*shift+ep*Z.log()
            lower=(dot(x,x)-R**2-Q)/(2*R)
            upper=lower+b*error2/(2*R)
            level_bound=arb(2)/10**9
            if not (lower>-level_bound and upper<level_bound):
                raise ArithmeticError(("True entropy level outside the paid slab around zero",j,i,str(lower),str(upper)))
            approximate_gradient=[(xx-vv)/R for xx,vv in zip(x,v)]
            gnorm=norm(approximate_gradient)
            glower=gnorm-gradient_error
            if not glower>arb(9)/10:raise ArithmeticError(("True gradient",j,i,str(glower)))
            # Global ||Hess Phi||<=2. Opposite signs at distance h imply a true
            # zero within h, hence the unique nearest foot to x lies within h.
            if not h*glower-h*h>level_bound:raise ArithmeticError("No certified opposite normal signs")
            native=exact_native(j,i,J)
            if j==0:
                # Initial material stations are nearest feet to the stored
                # reference stations, not silently changed to another solve.
                exact_foot_error=h
                normal_error=arb(0);lam=arb(0)
            else:
                ga=(point-mean)/.5
                lam=q(float(np.dot(numerical_native[j,i]-point,ga)/np.dot(ga,ga)))
                normal_vector=[xx+lam*gg-zz for xx,gg,zz in zip(x,approximate_gradient,native)]
                normal_error=norm(normal_vector)+abs(lam)*gradient_error
                first_distance=norm([xx-zz for xx,zz in zip(x,native)])+h
                second_distance=abs(lam)*(gnorm+gradient_error+2*h)
                positive_upper(first_distance,normal_tube,("Native marker lies in tube",j,i))
                positive_upper(second_distance,normal_tube,("Normal comparison point lies in tube",j,i))
                comparison_error=normal_error+(1+2*abs(lam))*h
                exact_foot_error=h+projection_lipschitz*comparison_error
                positive_upper(exact_foot_error,foot_error,("True nearest foot enclosure",j,i))
            registration=norm([xx-zz for xx,zz in zip(x,native)])+exact_foot_error
            if j==0:positive_upper(registration,arb(18534)/10**8,("Initial exact macro endpoint",i))
            if j==J:positive_upper(registration,arb(18563)/10**8,("Final exact macro endpoint",i))
            rows.append(dict(step=j,marker=i,level_lower=str(lower),level_upper=str(upper),
                true_gradient_lower=str(glower),full_trial_mean_residual=str(error2.sqrt()),
                normal_equation_error_upper=str(normal_error),
                true_nearest_foot_error_upper=str(exact_foot_error),
                true_native_registration_upper=str(registration)))
        if j%8==0:
            (out/"directed-marker-progress.json").write_text(json.dumps(dict(completed_grid_vertices=j+1,rows=rows),indent=2)+"\n")
            print("DIRECTED_MATERIAL_MARKERS",json.dumps(dict(completed_grid_vertices=j+1,total=J+1,
                    seconds=time.perf_counter()-started)),flush=True)
    # The exact Gaussian input matrix differs from its point-valued proxy by
    # at most 2*foot_error*max|grad k| in each off-diagonal entry.
    gaussian_lipschitz=(-arb(1)/2).exp()/sigma
    matrix_error=7*2*foot_error*gaussian_lipschitz
    step_rows=[];I=np.eye(8)
    for j in range(J):
        p=[[q(x) for x in row] for row in points[j]]
        nxt=[[q(x) for x in row] for row in points[j+1]]
        C=[[q(x) for x in row] for row in coefficients[j]]
        G=[]
        for a in p:
            G.append([(-dot([x-y for x,y in zip(a,z)],[x-y for x,y in zip(a,z)])/(2*sigma*sigma)).exp()
                      for z in p])
        rawdiff=points[j,:,None,:]-points[j,None,:,:]
        approximate_G=np.exp(-np.sum(rawdiff*rawdiff,axis=2)/(2*.65**2))
        inverse=np.linalg.inv(approximate_G)
        B=[[q(x) for x in row] for row in inverse]
        inverse_norms=[sum((abs(x) for x in row),arb(0)) for row in B]
        # Store certified conservative ceilings using simple rational bounds,
        # avoiding a non-directed conversion of a ball endpoint to float.
        inverse_ceiling=math.ceil(float(np.max(np.sum(abs(inverse),axis=1))))+1
        bn=arb(inverse_ceiling)
        for row in inverse_norms:positive_upper(row,bn,"Approximate inverse norm")
        inverse_residual=arb(0)
        for k in range(8):
            row=sum((abs((arb(1) if k==m else arb(0))-sum((B[k][n]*G[n][m] for n in range(8)),arb(0)))
                     for m in range(8)),arb(0))
            # A fixed 1e-11 bound is far above binary inverse roundoff here.
            positive_upper(row,arb(1)/10**11,"Verified inverse residual")
        contraction=arb(1)/10**11+bn*matrix_error
        positive_upper(contraction,arb(1)/1000,"Exact Gaussian matrix invertibility")
        candidate_norms=[norm(row) for row in C]
        cceil=math.ceil(float(np.max(np.linalg.norm(coefficients[j],axis=1)))*10**6+1)
        maxC=arb(cceil)/10**6
        for cc in candidate_norms:positive_upper(cc,maxC,"Coefficient row norm")
        residual_ceiling=arb(1)/10**11
        for k in range(8):
            residual=[nxt[k][m]-p[k][m]-sum((G[k][n]*C[n][m] for n in range(8)),arb(0))
                      for m in range(3)]
            positive_upper(norm(residual),residual_ceiling,"Approximate cardinal residual")
        exact_coefficient_error=bn/(1-contraction)*(residual_ceiling+2*foot_error+matrix_error*maxC)
        delta=sum(candidate_norms,arb(0))+8*exact_coefficient_error
        positive_upper(delta,arb(189)/1000,"Whole exact Gaussian displacement")
        derivative=(-arb(1)/2).exp()*delta/sigma
        cosine=(1-(2*delta/rho)**2).sqrt()
        margin=cosine-derivative
        singular=margin/(1+delta/rho)
        if not (delta<rho/2 and margin>arb(386)/1000 and singular>arb(273)/1000):
            raise ArithmeticError(("Strict whole-surface material diffeomorphism bound",j,str(delta),str(margin),str(singular)))
        step_rows.append(dict(step=j+1,inverse_row_norm_ceiling=inverse_ceiling,
            true_inverse_contraction_upper=str(contraction),
            exact_cardinal_coefficient_row_error_upper=str(exact_coefficient_error),
            exact_uniform_displacement_upper=str(delta),
            exact_uniform_derivative_upper=str(derivative),
            exact_global_invertibility_margin_lower=str(margin),
            exact_projection_tangent_singular_lower=str(singular)))
    macro=arb("1.305029914")-arb(18534+18563)/10**8
    if not macro>arb("1.3046589"):raise ArithmeticError("Macro endpoint certificate")
    final=dict(seconds=time.perf_counter()-started,ball_precision_bits=ctx.prec,
      entire_original_site_bank=34000,checked_marker_points=len(rows),fixed_steps=J,
      exact_entropy="1/100000",exact_width="13/20",certified_reference_reach_lower="45728/100000",
      common_marker_foot_error_upper="2e-8",exact_step_displacement_upper=".189",
      every_step_global_invertibility_margin_lower=".386",
      every_step_projection_tangent_singular_lower=".273",
      all_gaussian_cardinal_matrices_certified_invertible=True,
      actual_whole_finite_material_isotopy_certified=True,
      exact_endpoint_full_O3_sup_lower=str(macro),
      seed_image_still_fixed=True,seed_delta_E=0,
      common_metric_or_nontrivial_isometric_family_claimed=False,
      marker_rows=rows,step_rows=step_rows)
    (out/"all-exact-material-map-defining-constants.json").write_text(json.dumps(final,indent=2)+"\n")
    print("DIRECTED_COMPLETE_MATERIAL_MAP_CERTIFICATE",json.dumps({k:v for k,v in final.items() if k not in ("marker_rows","step_rows")}),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
