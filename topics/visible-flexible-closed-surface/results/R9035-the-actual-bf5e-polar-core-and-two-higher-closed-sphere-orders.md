# R9035. The delivered bf5e polar core, two higher orders and a closed-sphere installation

**Proved.** The following genuine degree refinements use the six controls of the delivered [held-10 R293](../../visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md) rather than the controls of R229's earlier disk. On the original fixed macro metric the true maximum metric errors of orders $6,7,8$ are strictly decreasing. The new terms can be installed on the complete [R9033](R9033-independent-deep-refinement-of-the-complete-fixed-metric-family.md) spheres while retaining the certified whole-geometry and solver-tolerance bounds. The strict decreases asserted for those complete spheres concern the stated common material subannulus.

## Identical inputs and homogeneous recurrence

Use the unchanged R293 [six-word input](../../visible-flex-held-10pct/scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/keep-shared-cap/joint-full72-axis-return-cap.json), SHA256 a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89. Its words $d_\lambda,d_2,d_3,d_4,d_5,d_z$ are the exact dyadic values of the saved binary64 numbers. Set
$$
 K=\frac{2304076008151647}{5668530730983664},\quad
 R=\frac{5314247560297185}{18014398509481984},\quad b=\frac9{500},\quad
 \lambda=\frac{1887837746971938391}{2251799813685248000}+d_\lambda.
$$
The four axis increments are $p_2=7536911404105491/22517998136852480000+d_2$, $p_3=2719939245359903/90071992547409920000+d_3$, $p_4=d_4$, $p_5=d_5$. Set $p_m=0$ for $m\ge6$. The vertical origin and common placement are unchanged throughout and cancel from metric residuals and installed position differences.

With $(x,y)=(r\cos u,r\sin u)$ and $\omega=K(1-2r^2/(3R^2)+r^4/(5R^4))$ the macro target is $g=I+\omega^2(x,y)^T(x,y)$. Write $k_x=K\lambda,k_y=K/\lambda$. Use the original quadratic height $-(k_xx^2+k_yy^2)/2$ and the original linear/cubic horizontal components $x+(K^2-k_x^2)x^3/6,\ y+(K^2-k_y^2)y^3/6$. Given the current position, let $F_{ij}$ be the homogeneous degree $2m$ part of $g_{ij}-X_i\cdot X_j$, where subscripts here denote Cartesian derivatives. Let $f=(F_{11,yy}+F_{22,xx}-2F_{12,xy})/2$. The coefficient $c_0$ of $x^{2m}$ in the new height is
$$
 c_0=c_m^{\rm rad}+\frac{p_m Kb^{2-2m}}{2m(2m-1)},\qquad
 c_m^{\rm rad}=\begin{cases}k_x/(6R^2)&m=2,\\-k_x/(30R^4)&m=3,\\0&m\ge4.\end{cases}
$$
For $0\le j<m$, let $n=2(m-j)$ and calculate
$$
 c_{j+1}=\frac{[x^{n-2}y^{2j}]f-k_y n(n-1)c_j}
                   {k_x(2j+1)(2j+2)}.
$$
Set $z_m=\sum_{j=0}^m c_jx^{2m-2j}y^{2j}$ and add it to the height. Add to the two horizontal components the polynomial primitives in their respective coordinate of $F_{11}/2+k_xx\,\partial_xz_m$ and $F_{22}/2+k_yy\,\partial_yz_m$, with zero integration constants. This gives a finite rational construction to any specified integer order. Exact cancellation in every component through degree $2m$ was checked for each of the claimed final fields. No convergence assertion about the infinite formal series is needed.

The script [bf5e_polar_orders.py](../Astra-visible-flex-673a6cf2-20261204/cauchy/bf5e_polar_orders.py) evaluates the unchanged SHA-guarded original JavaScript [producer](../../visible-flex-held-10pct/scripts/resume_980f70e5/keep_extended_taylor_port.cjs), then reads its existing internal polynomial output without changing the source or its seven-mode public trace. The independently implemented degree recurrence uses tuple indices and the [R229 rational polynomial functions](../../visible-flex-held-10pct/scripts/resume_980f70e5/keep_macro_cartesian_jets.py). At $m=6$ all $22+22+26$ nonzero Cartesian monomials, including every exact coefficient and the entire support, agree individually. The subsequent support counts are $29+29+33$ and $37+37+41$, with highest height degrees 14 and 16 and highest horizontal degrees 15 and 17.

## Exact fixed-metric error comparisons

In each homogeneous residual, expand $\cos^i u\sin^j u$ using $(e^{iu}+e^{-iu})/2$ and $(e^{iu}-e^{-iu})/(2i)$. Sum all terms of the same angular frequency, parity and radial degree with their exact rational signs first. The sum of their absolute values times the relevant radial powers gives an upper bound for each of the three Cartesian Gram entries on the entire disk. The maximum of the two absolute row sums bounds the symmetric spectral norm, and $g\succeq I$ bounds the relative spectral norm by the same number. Lower bounds evaluate the true radial and circumferential Rayleigh quotients at the boundary radius in the four rational material directions $(1,0),(0,1),(3/5,4/5),(4/5,3/5)$. For the radial quotient divide by $1+r^2\omega^2$; the unit circumferential quotient has denominator one. All computations up to final outward rounding are rational.

| Order | True witness at $.018$ exceeds | Complete polynomial disk through $.018$ below | True witness at $.005$ exceeds | Complete polynomial disk through $.005$ below |
|---:|---:|---:|---:|---:|
| 6 | $4.20099\,10^{-21}$ | $6.29620\,10^{-21}$ | $6.84662\,10^{-29}$ | $1.02439\,10^{-28}$ |
| 7 | $6.80404\,10^{-23}$ | $9.52671\,10^{-23}$ | $8.55661\,10^{-32}$ | $1.19604\,10^{-31}$ |
| 8 | $9.10105\,10^{-25}$ | $1.26774\,10^{-24}$ | $8.83112\,10^{-35}$ | $1.22809\,10^{-34}$ |

The first two columns concern the base polynomial and its macro target prior to any cap interface correction. The last two columns also apply to the installed surfaces on the common subannulus specified next. At both radii each later upper bound is less than its immediate predecessor's true lower bound.

## Installation with the original cap bridges and the R9033 deep refinement

Write $P_m$ for these Cartesian polynomials. On the northern chart add to the actual R9033 surface the displacement
$$
 W_m=\chi(r)(P_m-P_6),\qquad
 \chi=S_5\!\left(\frac{r-.0005}{.0005}\right)
       S_5\!\left(\frac{.0054-r}{.0004}\right),
$$
where $S_5(s)=s^3(10-15s+6s^2)$ is clipped to its endpoint values. Reflect the unmarked northern half, apply its original material and spatial rotations, then add the same four signed markers. Each $W_m$ is compactly supported with zero two-jets on the support edges. The R9033 deep correction ends at $10^{-5}$. The nearest R293 height-bridge support starts at $9/500-1/80=.0055$. Throughout this support the old actual cap is exactly $P_6$ up to a common vertical translation. On $[.001,.005]$ the cutoff is one, so each installed field realizes its own polynomial and the local strict two-successive-level comparison in the table. The two cap bridges use their prior traces without any source alteration.

Here are outward installation bounds on the whole changed annulus. For a vector polynomial $Q$ and $R_c=.0054$ bound the sums of absolute position, first derivative and Hessian entries by summing $|c|(n)_j R_c^{n-j}$ over all monomials and all three components. Here $(n)_j$ is the falling factorial of the total degree. In Cartesian coordinates $|\nabla\chi|\le(15/8)/.0004=:q_1$ and $\|\nabla^2\chi\|_{\rm op}\le60/.0004^2+q_1/.0005=:q_2$. The two transition intervals of the cutoffs are disjoint; the radial Hessian has radial and angular eigenvalues $\chi''$ and $\chi'/r$. If the raw sums are $c_0,c_1,c_2$, the position, operator derivative and second directional derivative of $\chi Q$ are bounded by $c_0,c_1+q_1c_0,c_2+2q_1c_1+q_2c_0$ respectively, the last for arbitrary equal Euclidean unit directions. These bounds also control the vector Euclidean norm since the input used a sum over all components. They give for both $m=7,8$
$$
 |W_m|<1.010\,10^{-25},\qquad
 \|DW_m\|_{\rm op}<7.351\,10^{-22},\qquad
 \sup_{|v|=1}|D^2W_m[v,v]|<4.189\,10^{-17}.
$$
The original macro relative metric bound at $R_c$, computed by the signed procedure above, plus $4\|DW_m\|+\|DW_m\|^2$ bounds the whole changed annulus's new relative Gram, because $\|DP_6\|_g<2$ and $g\succeq I$. The resulting bounds are $2.932\,10^{-21}$ and $2.941\,10^{-21}$, respectively. Thus the original global bound $6.00171258471\,10^{-12}$ remains valid.

For geometry, the original sum bound on the Cartesian second derivatives of $P_6$ in this annulus is $<.827349$. The least singular value of $DP_m$ with the cutoff installed exceeds $.99$ by the relative Gram bound and $g\succeq I$. Hence both new absolute principal curvatures on the changed region are below $.828/.99^2<.845$. For the support, $\|DP_6\|_{\rm op}<2$ on the changed region since $|r\omega|<.01$ there, and $|(P_6)_x\times(P_6)_y|>1-10^{-11}$. The normal change is less than $10^{-19}$ by the elementary cross-product estimate with two column perturbations of size $<7.351\,10^{-22}$ and the normalization bound $|\widehat v-\widehat w|\le 2|v-w|/|v|$. The new cap retains support $>1.18239$ and norm $<1.278$ by R298's original placed bounds. Throughout its outer complement the exact R9033 positions are used.

The four original marker peaks are untouched, every unmarked curvature remains below their minimum, and the unchanged equator and four marks give the same endpoint noncongruence. The original spherical radial projection and ordered normal-offset argument from R9033 applies with the same constants, giving a closed $C^2$ embedding at every time and exactly $\mathrm{reach}=100000/328327$. The same unchanged-shoulder diameter pair dominates every pair involving the altered cap ($1.278+1.489864<2.97972755$), so the full initial diameter is identical. The published material lower ratio $>.10060355$ and strict image positivity persist. Compactly clipped two-jet matching and the original angular action give strong $C^2$ continuity in material time. On this same fixed $g_\dagger$ the true error of the chosen closed subannulus strictly decreases twice; this does not show strict decrease of the supremum over the entire closed surface at each step.

Run the script from the repository with Python 3 and Node.js. Its default order is 8. It reconstitutes all original source and input identities from the git object tree, produces directed rational comparisons, positions digests, and all nine mixed radial/angular estimates for the changes at the ideal polynomial disk edge. No regenerated arrays are required. The function installed_increment evaluates the actual cutoff modification at rational Cartesian material coordinates and a rational radius.


Astra-visible-flex-673a6cf2-20261204, 2026-12-04. The implementation also imports [bf5e_polar_witness.py](../Astra-visible-flex-673a6cf2-20261204/cauchy/bf5e_polar_witness.py); both sources are committed. These higher macro orders keep the same metric, six original words and physical support. The numerical completion candidate with the new full deep field is identified separately, so these variants are not silently substituted into its meshes.
