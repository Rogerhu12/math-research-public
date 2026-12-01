# A closed noncharacteristic Cauchy curve for the original R395 metric

Use meridian arclength q increasing with the source coordinate v. At the actual R433 opening v=1261007895663739/2251799813685248 write the original single metric as dq²+f(q)²du². Write f, f′ and K for its value, arclength derivative and intrinsic Gaussian curvature there. The shooting equation and the exact root enclosure are those of R395. The 8192 closed panels in `scripts/3f95_short_waist_r433_opening_volterra.cjs` give 1.60862328<f<1.60863362, .21506730<f′<.21512609 and 1.42036541<K<1.42083751. The Cauchy curve below replaces the physical cut circle of R433.

## Physical data on the whole material circle

Use outward normal angle θ and set

    p = f − cos(2θ)/10 + 7 cos(4θ)/1500
    ρ = p + p″ = f + 3 cos(2θ)/10 − 7 cos(4θ)/100
    Γ = p e_r + p′ e_θ
    f u = f θ + (3/20) sin(2θ) − (7/400) sin(4θ).

Here dΓ/dθ=ρ e_θ and d(fu)/dθ=ρ>0. Thus Γ is an embedded analytic planar oval, u has period 2π and Γ_u=fT with T=e_θ. Put k=f′/f, c=−kρ, s=(1−c²)^(1/2), n_F=−e_r and B=e_z. Set the true meridian velocity V=c n_F+sB and choose the surface unit normal ν=V×T. Across this inlet the metric is exactly the prescribed diagonal metric. The condition V·T_u=−f′ supplies its meridian connection.

In the orthonormal basis (V,T) the normal curvatures are

    N = II(T,T) = s/ρ,
    M = II(V,T) = −kρ_θ/(ρ s),
    L = II(V,V) = (K+M²)/N.

For the second equation differentiate V along arclength on Γ and dot with ν=s n_F−cB. The last equation is the original intrinsic Gauss equation. Both principal curvatures are positive since N and K are positive. The six true traces at the inlet are Γ, V, fT, Lν, V_u and Γ_uu in the order position, q, u, qq, qu, uu.

## Directed curvature on the inlet and exact extension

Use x=cos(2θ) throughout [−1,1]. Then ρ=f+.30x−.07(2x²−1) and (ρ_θ)²=4(1−x²)(.30−.28x)². The consumer `node scripts/3f95_short_waist_d2_exact_cut.cjs` uses 4096 closed intervals in x. With denominator 2^112, the integer lower bound for N is 2737080704586868176128745669919753, the upper bound for the larger principal curvature is 13995351898175830622783477391882442, and the lower bound for V_z is 5032862715203303095596945009934370. Thus N>.52714, κ_max<2.695407 and V_z>.96929 everywhere on Γ. The four extrema and both signs of ρ_θ are included.

In a neighborhood of this positive v the original f and K are analytic. For the prescribed metric use the first-order equations

    M_q = L_u/f − 2(f′/f) M
    N_q = M_u/f + (f′/f)(L−N)
    L = (K+M²)/N.

The data are analytic and N is bounded away from zero on the entire circle. Cauchy–Kowalevski gives analytic solutions near each real angle. Uniqueness identifies them on overlaps and periodicity identifies the end intervals. Compactness gives a common positive two-sided meridian width. Gauss and Codazzi make the frame equations compatible. Integrating the meridian frame equations with the given periodic inlet yields a periodic position. Its u derivative agrees with f times the angular unit tangent by the compatible equations and equality at the inlet. This produces an exact isometric immersion for the **original fixed metric** on a full annulus. By the positive vertical derivative and the simple angular inlet it is embedded for a sufficiently small uniform width. Continuity lets the width be reduced so that κ_max<2.70. This argument gives existence of a width and supplies no numerical lower bound on it.

## Material displacement

For h in [0,π/2] use the entire family X_h(q,u)=R_h X_0(q,u−h), with R_h rotation about the z axis. It can equally be parameterized by η in [0,π/3] via h=3η/2. This shift preserves the same metric exactly. Its two material points (q_cut,0) and (q_cut,π) have distance 2p(0) initially and 2p(π/2) finally. Indeed at these axes the integral formula gives u=θ and p′ vanishes. Their chord lengths differ by exactly 2/5. The triangle inequality for these two marked points gives δ_mat≥1/5 even after arbitrary Euclidean isometries including reflections. Any completion retaining these points inherits this lower bound.

All band images here are related by rotations. A completion must separately achieve positive unmarked image displacement, close the two boundary components and pay its own global normal tube and diameter. For a completion of diameter at most 4, the proven material displacement pays the 5% material condition. R433's numerical front and the R437–R439 closed fields retain their separate identities and receipts.
