# A genuine swept circular sector persists on a quantitatively thick belt whose whole outgoing circle is transverse parabolic

Use the closed waist of [the circular-sector construction](R940-a-protected-circular-sector-on-a-nonround-beta-waist-accommodates-the-entire-quarter-sweep-but-is-no-longer-forced-at-the-positive-exit.md) with its precise piecewise inverse curvature. Write \(u\) for its true arclength, \(\theta\) for its original planar normal angle, \(c=.315\), and \(R_0=\max\rho<3.9483878\). The seminorm radius for this result is \(r=.294\), and \(A=\operatorname{diag}(1,1,.05)\). The new prescribed metric is \(dz^2+J(z)^2du^2\), where \(J(0)=1,J'(0)=0,J''=-KJ\). Put \(a=21/50,\delta=1/8192,b=a+\delta,\ d=1/2\), and take
\[
 K=-d^2\quad (0\le z\le a),\qquad K=-d^2[1-((z-a)/\delta)^4]\quad(a\le z\le b).
\]
In particular \(K(b)=0,\ K'(b)=8192\). Reflection of the actual immersed belt across the waist plane supplies negative \(z\). Each end has the same intrinsic circle. The position has two continuous derivatives up to both ends. Its open swept circular patch, full local curvature margin, positive \(A\)-flow margin, and diameter budget are established for the same true position.

## Construction and continuation on the strictly negative part

Use the unit tangent and inward meridional frame \(T,V\), with \(N=T\times V\), \(S=dN=(k,m;m,n)\), and \(\beta=J'/J\). On the waist prescribe the actual planar tangent and outward normal, \(V=e_3,\ k=1/\rho,\ m=0\). Gauss determines \(n=(m^2+K)/k\). In this convention Codazzi is \(k_z=m_u/J+\beta(n-k),\ m_z=n_u/J-2\beta m\). On the constant segment \(D=\sqrt{-K}=d\), use \(p=(m+d)/(dk), q=(d-m)/(dk)\); at birth \(p=q=\rho\). Along respective speeds \(dq/J,-dp/J\) the source terms are \(\beta q(1+d^2p^2),\beta p(1+d^2q^2)\). For every backwards domain of dependence whose initial radii are at most \(s\),
\[
 c\le p,q\le P(z,s)=\frac{s J}{\sqrt{1-d^2s^2(J^2-1)}} .
\]
This follows by scalar comparison with the common upper box and positive lower box; its denominator is positive throughout. Consequently \(k=2/(p+q),m=d(p-q)/(p+q),n=-2d^2pq/(p+q)\). Because the trace \(2(1-d^2pq)/(p+q)\) decreases in both variables and the determinant is \(-d^2\), the two curvatures lie between \(-d^2P(z,R_0)\) and \(1/c\).

Here is derivative control valid on both pieces. Set \(R=(m+D)/k,\ S=(m-D)/k,\ w=R-S,\ \alpha=D'/(2D)\). The characteristic derivatives with speeds \(-S/J,-R/J\) are
\[
 L_RR=\alpha w-\beta S(1+R^2),\qquad L_SS=-\alpha w-\beta R(1+S^2).
\]
The maximum absolute component is bounded by \(M=dP(b,R_0)\) with the cosh formula for \(P\) continued to \(b\): \(\alpha\le0\), \(J\le\cosh(dz)\) and the scalar supersolution solves \(M'=\beta(M+M^3)\) with initial \(dR_0\). In particular this bound persists independently of the rapid decrease of \(D\). The differentiated fields \(Y=wR_u,\ Z=wS_u\) have, for \(Y\), diagonal coefficient \(3\alpha+\beta(1-3RS)\) and opposite coefficient \(-\alpha-\beta(1+R^2)\); interchange \(R,S\) for \(Z\). The quadratic derivative products cancel exactly. Thus
\[
  \max(|Y|,|Z|)\le D\,G,\qquad G=2d\|\rho_\theta\|_\infty\,\cosh(db)^{\,2+4M^2}.
\]
Indeed \(wR_u=2d^2\rho_\theta\) at birth, \(du=\rho\,d\theta\), and the diagonal-plus-absolute-off-diagonal bound is \(2\alpha+\beta(2+4M^2)\). The angular derivative uses the exact beta-CDF maximum and \(S_7'=140q^3(1-q)^3\); on the blending interval the beta CDF is at least its value at \(\theta=\pi/2-.245\).

## Finite transverse exit

Put \(h=w/(2D)=1/k,\ C=(R+S)/2=m/k\) and \(L=\partial_z-C\partial_u/J\). Exact identities free of \(D'\) are
\[
 Lh=-\frac{Y+Z}{4DJ}+\beta(1-C^2+D^2h^2)h,\qquad
 LC=-\frac{Y-Z}{4J}-\beta C(1+C^2-D^2h^2).
\]
Assume \(0.3\le h\le4.6\) up to a putative first exit. Set
\(T=1+M^2+d^2(4.6)^2,\ \beta_* =d\sinh(db)\),
\(d_h=\delta(G/2+\beta_*T\,4.6),\ d_C=\delta(dG/2+\beta_*MT)\).
Along each common characteristic the changes from \(z=a\) are bounded by these numbers. The outward scalar checks certify \(c-d_h>.3\) and \(P(a,R_0)+d_h<4.6\), closing the bootstrap. On each compact subinterval before \(b\), strict hyperbolicity and the bounds on the state and its first spatial derivatives continue the usual periodic classical Cauchy solution: indeed \(|R_u|,|S_u|\le G/(2h)\). Initially \(\rho\) is \(C^3\); smooth evolution inside the finitely smooth class suffices. Higher differentiated equations on each compact subinterval have bounded coefficients once the first derivatives are bounded. Thus no smoothness is postulated at the singular endpoint.

The common speeds have a uniform Lipschitz bound in \(u\) through the terminal time, and their flows have a uniform inverse Lipschitz constant. Along each such flow the displayed identities are uniformly bounded. Compactness in the material parameter and uniform Cauchy convergence along the flow give continuous \(C,h\) traces at \(b\), where \(h>.3\). Recover \(k=1/h,\ m=C/h,\ n=C^2/h-D^2h\); all three are continuous. Interior Gauss–Codazzi integrates the Euclidean frame with the given closed initial curve: the periodic initial frame and position are preserved by radial uniqueness, compatibility gives \(X_u=JT,X_z=V\). The radial frame equations and spatial structure equations for both first derivatives give continuous limits of the six position jets. Reflection preserves the full jets at \(z=0\): \(X_z=e_3,\ X_{uz}=0,\ X_{zz}=-nN\) is horizontal. This makes the reflected belt \(C^2\), including both parabolic rims.

In the last strip \(S=(1,C)^{\mathsf T}(1,C)/h-D^2h\,V\otimes V\). The largest curvature is at most
\[
  \max_{p,q\in\{c,P(a,R_0)\}}\frac{1+(d|p-q|/2+d_C)^2}{(p+q)/2-d_h}.
\]
Indeed the two jets at \(a\) **on that same characteristic** give \(C=d(p-q)/2,\ h=(p+q)/2\). The numerator bound divided by the positive affine denominator is jointly convex, by the perspective of the square and reciprocal, or by taking the maximum of the two signed affine squares over that denominator. The most negative curvature is at least \(-d^2(P(a,R_0)+d_h)\). No divergent diagonalization is used at \(D=0\).

### Regularity of the parabolic boundary data

In fact the chosen \(C^3\) waist supplies two continuous derivatives of the shape all the way to the rim. For \(j=2,3\), multiply the differentiated equations by \(w\) and set \(Y_j=w\partial_u^jR,\ Z_j=w\partial_u^jS\). The singular matrix involving \(\alpha\) is exactly the first-derivative matrix above. Commutation of \(L_R\) with \(\partial_u^j\), including \(L_Rw\), adds only \((j-1)S_uY_j/J+R_uZ_j/J\) at highest order; the other equation interchanges \(R,S\). All remaining terms are \(w\) times a bounded polynomial in derivatives of order less than \(j\). In particular the constant-in-\(u\) coefficient \(\alpha\) creates no lower-order forcing. Since \(w/D=2h\) is bounded above and below, induction and the bounds on the first derivatives give uniformly bounded \(Y_j/D,Z_j/D\), hence all \(\partial_u^jR,\partial_u^jS\) through order three. The assertion for data of exactly this regularity follows by the differentiated characteristic equations, equivalently by \(C^3\) approximation on compact intervals with these bounds.

In common coordinates the same equations read
\[
 Lh=-h C_u/J+\beta(1-C^2+D^2h^2)h,\quad LC=-D^2h h_u/J-\beta C(1+C^2-D^2h^2).
\]
First differentiate the \(h\) equation once and twice. The resulting linear estimates for \(h_u,h_{uu}\) use bounded \(C_{uu},C_{uuu}\), so both derivatives are bounded through the exit and Lipschitz along each common trajectory. In the twice-differentiated \(C\) equation, even \(D^2 h_{uuu}=D(\partial_u^3R-\partial_u^3S)/2\) is bounded. The angular derivatives of \(C\) through order two therefore admit the same uniform time limits along trajectories. Inverting the limiting flow gives actual continuous traces of these derivatives in the original material chart. The displayed common equations now recover the mixed and second time derivatives using \(D^2=-K\), whose derivative is finite. The shape is \(C^2\) and the physical position \(C^4\) up to this particular transverse circle. This regularity makes its true rank-one boundary frame and tangential two-jet available to a positive-cap construction.

## Position, normal and swept seat

For \(0\le z\le a\) let \(m_*=d(P-c)/(P+c), n_*=d^2P, v_*=\sqrt{m_*^2+n_*^2}\), at \(P=P(a,R_0)\). The frame \(N_z=mT+nV,\ T_z=-mN,\ V_z=-nN\) yields \(|N_3|\le\sin(v_*z), |T_3|\le m_*z\). Along each material ray the horizontal azimuthal variation of \(N\) has absolute derivative at most \((m_*+n_*m_*z)\sec^2(v_*z)\). Denote its integral through \(a\) by \(\eta\). For planar waist support \(h_0\), \(h_0+h_0''=\rho\), the exact defect \(h_0(\phi)-\Gamma(\theta)\cdot n(\phi)\) integrates \(\rho\sin\) between the two normal angles. Thus \(\Gamma(\theta)\cdot n(\phi)\ge B-R_0(1-\cos\eta)\) with \(B>.47405708\). Also \(n<0\); the horizontal displacement \(\int_0^z(z-s)(-n)N_h(s)\,ds\) has nonnegative projection on the terminal horizontal normal, since \(\eta<\pi/2\). These give
\[
 N\cdot A(X-rN)\ge \cos(v_*a)[B-R_0(1-\cos\eta)-r]-.05\sin(v_*a)[a+r\sin(v_*a)].
\]
The right hand side is strictly positive. For the radius, integrate \(|V'_h|\le d^2P(z,s)\) twice along each ray. Its local \(s\) is the maximum initial \(\rho\) within material arclength \(W(z)=\int_0^z dP(t,R_0)/J(t)\,dt\). This follows by tracing both characteristic speeds to the initial line; constant lower and time-dependent upper comparison boxes work on precisely this backward cone. The source script sums right endpoint upper bounds in depth, resolves arclength on every whole angular cell, and bounds \(|X_3|\le z\). For the transverse strip the radius increases by at most \(\delta\), and the support can fall by at most \(\delta[\|S\|_\infty(|X|_{\max}+2r)+1]\). Reflection preserves all bounds.

The exact rotational Cauchy solution on the weak circular patch is obtained by developing the normal circles of radius \(R_0J\) about the original weak axis, with \(Z'=\sqrt{1-R_0^2J'^2}\). Its two characteristic boundary angles advance at magnitude \(d/\sqrt{1-R_0^2J'^2}\). The quarter sweep, including a one-sided material halfwidth .01 and depth .002, is contained in the two exact domains by the arclength check below. At \(a\) the guaranteed characteristic domain has exhausted the original halfangle .205 since \(da=.21\); this neither postulates nor requires any extra flat angular arc in the terminal data. The terminal positive-cap fixed-metric boundary value problem, its closure and injectivity, and the eventual tube of a dented entire sphere require separate proofs. The open belt alone establishes none of them.

## Directed receipts and actual boundary development

The scalar proof ran at commit `cc064f887af9b3d3f987ffba7b51d75fa5677efd`, 48526952852/J149084090026, artifact 16397395633 (ZIP SHA-256 `c7e4729ad0294dd840d6abf408b25b98ac3a80212f5477762adfbac2f8158088`). Its retained [source](../scripts/r940_enclose_the_complete_genuine_constant_negative_curvature_belt_after_the_movable_circular_sector_loses_its_forced_fan.py) and [parameters](../computations/20261210-enclose-the-full-swept-beta-waist-cauchy-band-with-negative-one-quarter-curvature.json) cover 16,384 angular cells and 192 depth intervals. The scalar state numerators, beta derivative and arclength cells use 160-bit Arb. The final nonnegative sums and coordinate lookup enlarge their binary64 endpoints by the explicit positive budgets in the source. Each angular cell uses the upper horizontal coordinate and the upper vertical coordinate of that cell.

| Quantity over the stated region | Strict enclosing value |
|---|---:|
| Positive-box upper value up to 21/50 | 4.441673 |
| Horizontal normal turn up to 21/50 | 0.247584 |
| Swept-seat one-sided arclength margin | greater than 0.01764907 |
| Constant-segment focal ratio, positive-flow value, diameter | less than 0.933334, greater than 0.0388693, less than 2.887778 |
| Weighted angular derivative divided by D | less than 121.32613 |
| Final strip changes in h and C | less than 0.00807193 and 0.00402452 |
| Whole reflected belt through both parabolic ends, focal ratio | less than 0.957894666 |
| Same entire belt, positive-flow support | greater than 0.0379391031 |
| Same entire belt, diameter | less than 2.888021197 |

An independent [two-vector development](../scripts/r940_develop_the_true_constant_negative_beta_rim_with_two_unit_asymptotic_fields_and_a_hyperbolic_fermi_coordinate.py) produced actual boundary data at the end of the constant segment. In unit asymptotic coordinates put `x=(U+V)/2,t=(U−V)/2`. The two vectors `A=X_U,B=X_V` satisfy `X_UV=d A×B`. Along the waist they equal `cos(f)T ± sin(f)V`, with `tan(f)=1/(d rho)` and `dx/du=1/(2 cos(f))`. Hence the two transported vectors have affine speeds ±1 and a cross-product source. Their local ordinary equation is an exact rotation around A+B. In the intrinsic hyperboloid the third scaled coordinate `Y=sinh(dz)` satisfies `Y_UV=d²(A·B)Y`; true arclength evolves by `u_t=−tan(f) Y_x/[d(1+Y²)]`. No numerical angular derivative of a shape enters either transport. The actual tangent and normal derivative checks are independently differentiated from the returned world curve. At 8192, the rim at z=.42 has sampled inward .294-center radius 1.154688680, normal vertical range [−.417521,−.0333186], and the minimum sampled supporting-center difference divided by `1−cos(2πΔu/P)` is .14985010 on the 2048-point test. The independent first-derivative residuals for position and normal are .00011316 and .00033517. These are finite exposure diagnostics at .42. A strict cap extension and a frozen all-time metric still require their own construction. Run 48526952852/J149084090044, artifact 16395731718 (ZIP SHA-256 `fe1e3546a330ae45e8e5f7f2d1fdeeed7d317f500a0edc0a5b910eb022559c2b`), 8192 member `fddd94a509ccf0e24113c79c77caf5fc89631de7cb7638456263892f7d0330c6`.

The separate earlier [literal-seat sextic position investigation](R940-a-protected-circular-sector-on-a-nonround-beta-waist-accommodates-the-entire-quarter-sweep-but-is-no-longer-forced-at-the-positive-exit.md) has retained projected trials 48521459569/J149064968256/art16392188162. The 8192 run stopped at .29595082 with last complete radial knot .295, sampled Gram .000127598/focal 1.10053. The 16384 run stopped at .21629365 with last knot .215, Gram .000124757/focal 2.527. This behavior of the particular projected position integrator does not establish a failure of its genuine Cauchy problem; neither run enters this theorem.

### Differentiated physical position at the actual parabolic rim

The separate bounded-characteristic job 48526952852/J149084089498/art16395566915 (ZIP SHA-256 `3645a97cd3524c5f97e19ca8b7b55c5fdfc1a48c9a4374b4a3f89b64c33faf8b`) reached every requested ring with the single literal swept-seat position. On the new constant/transverse metric the 2048, 4096, and 8192 knot reconstructions give sampled full relative Gram maxima 2.139e-6, 1.371e-6, 9.002e-7; the last actual full position has SHA-256 `462789ad00b8fa207aa9299a90c58cbbbc8ced3196521dc0ed495198ddea0953`. Independently, for the previous sextic negative curve these new characteristic fields reached its own zero at .32 with 2048/4096 maxima 1.403e-5/3.924e-6. The two metrics and two rim datasets are distinct. The analytic proof above covers the actual constant/transverse *Cauchy solution* in every material cell; the sampled Hermite residuals do not certify the separate finite position at all points.
