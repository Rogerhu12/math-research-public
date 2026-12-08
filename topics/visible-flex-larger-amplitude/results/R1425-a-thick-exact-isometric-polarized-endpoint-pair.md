# R1425. A closed polarized threefold endpoint pair with exact common metric, large marked displacement and a uniform tube

There are two marked closed C² spheres in three-space with identical first fundamental form, diameter D at most 3.8, absolute principal curvatures below 2.62, reach at least .38, and seven-point displacement modulo every Euclidean isometry greater than .789. Their unmarked images are congruent. These are two endpoint maps. [R1428](R1428-positive-curvature-signatures-separate-the-polarized-endpoints.md) subsequently proves that no exact fixed-metric strong-C² immersion path joins this particular pair, even after arbitrary endpoint Euclidean motions. The endpoint theorem below remains valid.

## Polarization and the meridian

Use the ordering (radial component, angular component, axial component) in the rotating frame. A surface of revolution S has local meridian arclength s, radius r, height z, and derivatives p=cos θ and v=sin θ. For a third-mode displacement take A=(-3B cos 3q, B sin 3q, f cos 3q). Direct differentiation gives sym(dSᵀdA)=0 precisely when
$$
B_s=\frac{-8pB+3vf}{r},\qquad f_s=\frac{3pB_s}{v}.
$$
These equations are used away from the poles. With T=B_s/v and k=θ_s, the equivalent transfer system is r_s=p, z_s=v, B_s=vT, T_s=8kB/(rv²). The identity f=rT/3+8pB/(3v) recovers the axial component. For a matched global solution, F±=S±bA then has the exact regular metric I(S)+b²I(A), bounded below by I(S). The material shift q↦q+π/3 accompanied by an ambient rotation through −π/3 takes F+ to F−. Their diameters and reaches coincide.

The independent parameters, regarded as exact decimals in the certificate, are
$$
(C_N,\theta_N,C_S,\theta_b,L_1,L_2)=(-.35371701004449285,1.3728260679403133,2.0401795503683386,2.216556451432407,.8271952937683091,.9204411811102181),\qquad b=.20299755139146575 .
$$
On either polar model set g=(1+C sin²θ)^{1/2}, k=g³, r=sin θ/g, z=(1−p/g)/(1+C). Write Kc=1+C, t=√Kc sin θ/(g+p) and w=t exp(iq). The pole-regular field has tilt D=(2t²+t⁴)/Kc, B=2t⁴/[3Kc²(1+t²)], f=2t³(2−t²)/[3Kc^{3/2}(1+t²)]. Indeed D_θ=8sin θ/(g+p)³, B_s=vD/3 and f_s=pD. In coordinates w the horizontal complex position and height of F+ are
$$
X+iY=\frac{2w}{\sqrt{K_c}(1+t^2)}-\frac{2b(w^4+2t^2\bar w^2)}{3K_c^2(1+t^2)},\qquad
Z=\frac{2t^2}{K_c(1+t^2)}+\frac{2b(2-t^2)\operatorname{Re}(w^3)}{3K_c^{3/2}(1+t^2)} .
$$
Thus each polar coordinate singularity is removable. The southern model is scaled by λ, uses amplitude bμ, and is reflected in the horizontal plane before translation to height H. The northern pole is at height zero.

Continue the southern polar meridian outward through two signed segments to the northern rim. Their angles run from the unknown θ_S to θ_b and then to π−θ_N. The endpoint curvatures on the three stations are k_S/λ, 0, k_N. For each segment of length L use relative width d=.12 at both ends. The curvature ramps from k_left to m through the function S(x)=10x³−15x⁴+6x⁵, remains equal to m in the middle, then ramps from m to k_right. Here m=[(θ_right−θ_left)/L−d(k_left+k_right)/2]/(1−d). The normalized polar B,f are multiplied by λ at the southern rim. The final common field factor μ on the southern cap and the two signed segments is B_N/B_end. The two scalar returns are r_end=r_N and B_end f_N+f_end B_N=0. They match positions and all first and second derivatives. In particular p_end=−p_N, v_end=v_N, f_end μ=−f_N, and the displayed ODEs with k_end=k_N match B_s and f_s with the meridional reversal and the axial reflection. Differentiating once more uses only the matched k and the same nonzero r,v. All pieces are C² at the seams.

## Two scalar returns

Run node c3_polarized_transfer_certificate.js. Its only parent is threefold_interval_v2.js, providing outward-rounded 112-bit rational operations. On θ_S∈[1.34903842,1.34903858] the full radial defect is negative at λ=3.10438 and positive at 3.10440. The radial slope is greater than .54729 throughout. In the first segment ∂θ/∂k_left is bounded in modulus by dL_1/2. Indeed the nonnegative left and middle interpolation weights integrate to d/2 and 1−d and subtract with coefficient d/[2(1−d)]. The second segment is independent of λ. Consequently ∂r_end/∂λ≥r_S−dL_1²k_S/(2λ²), as tested. This gives a single continuous radial root λ(θ_S).

At the two endpoints of this θ_S interval the radial root is enclosed respectively by [3.10438834985,3.10438835025] and [3.10438842787,3.10438842827]. The determinant B_end f_N+f_end B_N is in [8.4133·10⁻⁹,1.0174·10⁻⁸] and [−9.9564·10⁻⁹,−8.1965·10⁻⁹] on these enclosures. The intermediate value theorem gives a true two-row return. The six rational Picard/Taylor state variables are p,v,r,z,B,T. Each curvature piece has length .12L, .76L or .12L. On a substep the code first includes its Picard image in the whole tube. It then uses fifth-order coefficients at the point and the sixth-order Taylor coefficient on that whole tube. The sign test uses 48 substeps on each of the six pieces for the broad scale test and 120 per piece at the two determinant signs. The trigonometric endpoint evaluation uses 22 successive terms after the initial cosine or sine term and a fixed 10⁻³³ enclosure. Every argument tested has absolute value at most 2, which bounds the first omitted cosine term by 2⁴⁶/46! and the first omitted sine term by 2⁴⁷/47!. All underlying denominator intervals exclude zero.

## Continuous geometry and the seven marked points

Run node c3_polarized_geometry_certificate.js. It invokes the return certificate and then encloses every root in the stated box. The polar parts each use 220 radial intervals with the rational formulas. For the signed segments 140 Picard tubes on each of six curvature pieces include all true states. The geometric curvature of the meridian on each such interval is bounded using monotonicity of the quintic ramp; this sharper range is supplementary to the validated transfer. The cap formulas cancel all removable divisions by r. For example B/r=t³/(3Kc^{3/2}) and f/r²=t(2−t²)(1+t²)/(6√Kc). The broad verified scale interval gives H∈[3.6734446,3.6734574] and μ∈[.7072186,.7073660].

At each point use U=F_s,V=F_q/r and c=U×V. The 2×2 matrix G consists of their scalar products. The signed Hessian numerator uses
$$
c\cdot F_{ss},\qquad c\cdot(F_{sq}/r-pF_q/r^2),\qquad c\cdot(F_{qq}/r^2+pF_s/r).
$$
Adding a tangent vector leaves its normal component unchanged. The positive definiteness of both 2.62√det(G)G plus and minus this symmetric numerator gives the true curvature bound. In the local polar conventions the outward support uses −c on the unreflected local model. The origin has physical height 2.2201152. Local heights for its two orientations are respectively 2.2201152 and H−2.2201152. Using 128 equal intervals in cos(3q) covers all angles by reflection. The expressions for both principal minors and the support use only sin²(3q), or have the single factor sin(3q) extracted from the mixed entry before squaring. All 163840 boxes pass. The least reported curvature-test margin is .0414351. The least margin in the inequality −c·(F−o)>.40√det(G) exceeds .22504. At the poles the rational Cartesian charts give the indicated limits.

The transfer and its full radial profile enclosures use rational fixed-point arithmetic throughout the ODE stage. The final algebraic box tests use binary64 additions, differences, products and square roots. Each scalar arithmetic interval endpoint is enlarged by 10⁻¹⁴(1+|x|) at every operation. Rational endpoints converted to binary64 for the radial boxes are first enlarged by 3·10⁻¹⁵(1+|x|). These bounds dominate round-to-nearest and the final padding operation, including the decimal constants used in those tests. The sine and cosine bounds for the diameter test are computed by the rational polynomial routines. Nonnegative square roots are used only with the known nonnegative geometric radicands.

For the diameter test 64 intervals per π/3 sector are transformed through each of the six azimuthal symmetries. Every patch is enclosed by an outward cubic-coordinate interval box with endpoints rounded to the 1/4096 lattice. Merging boxes in each lattice bin preserves inclusion. Every pair of the resulting 136350 boxes is accounted for in the same binary bounding-box tree. A node pair is accepted only when 25 times its farthest squared coordinatewise corner distance is no greater than 361·4096². All integer squared products and comparisons lie within exact binary64 integers. There are 808478 node-pair visits and no rejected leaf pairs. Hence D≤19/5. Positive support on an immersed sphere makes the radial projection a covering of the unit sphere, so the endpoint maps are embeddings. With τ=.38 the true support exceeds τ and 2.62τ=.9956<1. The signed-star normal tube theorem R1182 gives reach at least τ for each image.

At a fixed material latitude take the three rotations of q=0 and of q=π/3 and the farther pole. Their two rings have radii x=r−3bB and y=r+3bB and heights offset by ±bf from their mean. At the other endpoint both rings exchange radii and heights without exchanging the six material labels. The all-orthogonal seven-point estimate gives displacement at least d=2√(9b²B²+b²f²) when xy≥2b²f² and √2 times the axial distance of the mean height from the marked pole exceeds 2d. For completeness, suppose the maximum registration error is below d. If the axial entry c of the orthogonal registration is nonpositive, averaging the six errors and comparing with the pole gives (1−c)²Z²+(1−c²)Z²=2(1−c)Z²<4d², contradicting the pole inequality. For c≥0 the horizontal 2×2 block has singular values 1,c. Averaging the squared errors over both triples after eliminating translation yields at least x²+y²−xy(1+c)+2b²f²(1+c). This is at least (x−y)²+4b²f²=d² under xy≥2b²f². This proof includes reflection and any translation. The interval test finds one full radial cell, signed-segment cell 628 in its six-piece numbering, where the two tests hold and d>.78909875. Thus the two-end displacement exceeds .2D. These assertions concern the same rigidly registered material word and the same true common endpoint metric.

The companion c3_polarized_pair_case.js search and second respectively report the preliminary seed-6601 110-word and seed-6602 150-word surveys. The independent interval certificates above use only the printed mathematical parameters, the preexisting fixed-point primitives, and the two supplied certificate sources. The separate finite-phase shoulder fits do not enter this endpoint proof.


## Finite intrinsic symmetry of the endpoint metric

Set $k=1+C_N$, $\zeta=x+iy=w/\sqrt{k}$ and $d=x^2+y^2$. On the northern cap the exact map is rational over $\mathbb Q$:
$$
X+iY=\frac{2\zeta-(2b/3)(\zeta^4+2d\bar\zeta^2)}{1+kd},
\qquad Z=\frac{2d+(2b/3)(2-kd)\operatorname{Re}\zeta^3}{1+kd}.
$$
At $x=1/4,\ y=1/10$, $t^2=kd<.08$, inside the northern chart. Denote $E=F_x^2,\ V=F_x\cdot F_y,\ G=F_y^2,\ D=EG-V^2,\ n=F_x\times F_y$. Write $L=n\cdot F_{xx},M=n\cdot F_{xy},T=n\cdot F_{yy}$. The two scalar invariants and their Jacobian are
$$
K=(LT-M^2)/D^2,\qquad Z_1=(G K_x^2-2V K_xK_y+E K_y^2)/D,\qquad J=K_x(Z_1)_y-K_y(Z_1)_x .
$$
The pure reader c3_polarized_finite_isometries.js expands the exact rational map to total Taylor degree four at this point. This supplies the complete second-order expansion of $K$ and the complete first-order expansion of $Z_1$. All operations reduce modulo 65521, independently checked prime by trial division. The coordinate constants and the coefficient 2b/3 have denominators dividing powers of 2, 3 and 5. The two remaining Taylor-series inverses have constant coefficients $1+kd=29531$ and $D=17693$ in the prime field. The reader checks every inverse has nonzero denominator. Reduction therefore defines a ring homomorphism on all rationals used. It gives $K_x,K_y,(Z_1)_x,(Z_1)_y,J=(54552,64425,7216,431,36089)$. Thus the real rational Jacobian is nonzero.

Near this point both phase-independent scalar invariants are smooth intrinsic functions, and form coordinates by the inverse function theorem. Every isometry sufficiently close to the identity consequently fixes an open set. The immersion is globally C² with finitely many smooth meridional pieces whose third derivatives are bounded up to either frontier, so its induced metric is C¹,¹ in regular charts (the poles have rational smooth charts). The Christoffel coefficients are locally Lipschitz. A local isometry preserves the uniquely determined short geodesics, so identity on an open set propagates across a normal neighborhood and then over the connected sphere. Equivalently, at any point in the closure of the open identity region the map and its first differential are the identity, by continuity. The isometry group of the compact metric space is compact in the topology of uniform convergence. It has isolated identity and hence is finite.

Suppose a continuous path $F_t$ of embeddings is isometric for this exact metric and all its images are congruent. Put $G=\operatorname{Isom}(g)$, and let the subgroup $H$ consist of the restrictions of Euclidean rigid motions carrying the initial image onto itself, written in initial material coordinates. Write $F_t=Q_t\circ F_0\circ\phi_t$ with $\phi_t\in G$ and $Q_t$ a Euclidean motion. This defines a unique left coset $H\phi_t$. It is locally constant. For $t_j\to t$, take a subsequence on which $\phi_{t_j}$ is constant, as $G$ is finite. The rotations lie in compact O(3), and the translations are bounded by the image of one fixed point. A convergent subsequence of the rigid motions gives a representation at $t$ in the same coset. The finite coset space is discrete and the path is connected, so the coset is always $H$. The end map would then agree with a rigid motion of the initial map on every material point. The seven-point lower bound excludes this. Thus any such isometric path joining the certified endpoints must have a noncongruent intermediate image. For these particular endpoints, R1428 subsequently excludes the premise: no exact fixed-metric strong-C² immersion path exists. This conditional finite-group argument is retained as a valid implication, not as a remaining path candidate.


## Root's complete independent execution

The three new pure sources are `computations/reverse_6b811939/c3_polarized_transfer_certificate.js`, `c3_polarized_geometry_certificate.js` and `c3_polarized_finite_isometries.js`. The first two import only the existing112-bit arithmetic parent `threefold_interval_v2.js`, Git9f409436dfe0d2a4c5811dccacdc8b356e6a86c7; the finite-group reader is standalone. After reading every line and verifying the true Cartesian curvature expressions, Picard enclosure, symmetry coverage and lattice comparisons, root independently executed the entire unshortened `geometry_certificate.run()` budget in16.763seconds. Its separate finite-field reader was also independently run. No saved fitted array, numerical mesh, prior search return or unreturned process supplies an input.

|Complete test|Actual root return|
|---|---|
|Arithmetic / Taylor order|112 fractional bits / order6|
|Broad radial sign / each end determinant test|48 /120 steps on each of6 pieces|
|Root-profile enclosure|100 steps on each piece|
|Complete radial atlas|220 northern+220 southern+6×140 shoulder cells =1280|
|Curvature and support coverage|128 cos(3q) intervals ×1280;163840 accepted,0 rejected|
|Least curvature principal-minor test margin|.04143512317471413|
|Least support numerator margin for support>.40|.22504049579349314|
|Certified seven-mark lower bound|>.78909875; raw enclosed lower .7890987597265541|
|Diameter angular coverage / integer scale|64 cells per sector,6 symmetries /4096|
|Merged spatial boxes / node-pair checks|136350 /808478|
|Unresolved diameter leaf pairs|0|
|Largest accepted squared lattice distance|242262990; compare25×this≤361×4096²|
|Finite-field invariant Jacobian|36089 mod65521, nonzero|

The displayed μ interval was rounded outward to[.7072186,.7073660]; the exact root execution enclosed[.7072186381856458,.7073659424749108]. Each geometric conclusion belongs to these same two endpoint maps. This result supplies no intermediate isometric map, continuous path, whole-time thickness bound, or completed README§5 refinement. The finite-group argument is conditional; R1428 proves that these endpoints cannot be joined in the exact fixed-g strong-C² immersion space. Other complete mother surfaces remain under investigation.
