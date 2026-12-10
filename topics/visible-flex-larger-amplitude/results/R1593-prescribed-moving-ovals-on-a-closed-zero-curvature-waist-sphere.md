# R1593. Prescribed moving ovals and a full-cap error threshold on a concrete zero-curvature waist

**Status: proved within the conditions below.** One specified smooth metric carries an explicitly prescribed circle-to-oval equatorial clock. A uniform scalar Gauss defect suffices to construct a closed material position with every point of that clock exactly in place, both poles regular and all three physical metric rows under an explicit tolerance. At an exact solution, a quarter-turn on the terminal body followed by the reverse motion gives both macroscopic material motion and a change of unmarked image under the quantitative hard-curve test below. The nonlinear scalar tolerance, embeddedness and quantitative moving reach still have to be achieved on one solution.

## The physical meridian and the clocks

Use signed conformal latitude $\tau$, $t=\tanh\tau$, $y=t^2$ and
$$
 d(y)=y/2+(117y^2/100+9y^3/20)(1-y)^2,\quad
 r=\sqrt{1-t^2}\exp d(y),\quad ds=r\,d\tau,\quad g=ds^2+r^2dq^2 .
$$
The waist is at $s=0$. Denoting by $u=\arcsin t$ the material latitude, $ds=e^{d(\sin^2u)}du$. Denote the waist-to-pole arclength by $L$. Set $p=(\log r)_\tau$, $v=(1-p^2)/(1-t^2)$. These are polynomials in $t$; $p$ is odd and $p(1)=-1$. The initial surface of revolution with this metric has $z(0)=0$ and $z_t=e^{d}\sqrt v$. Positivity of $v$ is certified below. This height is increasing up to its ordinary pole. In a polar chart the radius is a positive odd analytic function of $\pi/2-u$, with nonzero first derivative there. The height is even and analytic in that variable, so revolution gives a smooth embedded sphere. Its Gaussian curvature is $K=-p_t e^{-2d}$. It vanishes at the waist and is negative immediately off either side since $p=(4(117/100)-1)t^3+O(t^5)$, and is positive at the poles. The two principal curvatures with the inward orientation are $n=e^{-d}\sqrt v$ and $\ell=-e^{-d}p_t/\sqrt v$. The reference diameter is $2\max\sqrt{r^2+z^2}$ by central symmetry. Signed normal offsets of size smaller than the reciprocal of a bound for these two curvatures are embedded disjoint monotone-height surfaces of revolution, as proved in [R1586](R1586-a-closed-fourth-order-isometric-jet-and-a-macroscopic-cylindrical-bend.md). Thus the same bound controls the reach of this initial reference.

For an oval choose constants $0<b<1<C$ and an integer $M\ge1$. Set $\rho=(1-b)/(C-b)$. At each material phase $a\in[0,1]$ use the following unit-speed planar waist curvature:
$$
 \kappa_a(q)=1+2(C-b)\sum_{j=1}^M
 \left(1-\frac j{M+1}\right)\frac{\sin(\pi j\rho)}{\pi j}\,
 a^j\cos(2jq).
$$
This is obtained from the even rectangular density on the $2q$ circle, equal to $C$ on $|\operatorname{arg}|\le\pi\rho$ and $b$ elsewhere, by convolution with the normalized positive Fejér kernel and, for $a<1$, the normalized Poisson kernel. Its mean is exactly one and $b\le\kappa_a\le C$. Define $\theta_a(q)=\int_0^q\kappa_a(w)\,dw$ and use the tangent $(-\sin\theta_a,\cos\theta_a)$. Its mean vanishes by half-turn, and its centered primitive is the actual smooth embedded strictly convex clock curve $\Gamma_a$. Positivity of curvature and total turning $2\pi$ prove strict convexity and embeddedness. The two reflection axes and the arclength origin are fixed. The difference between its two cardinal semiaxes is
$$
 \Delta_a=\int_0^{\pi/2}(\sin\theta_a-\cos\theta_a)\,dq.
$$

The whole intrinsic diameter is exactly $2L$. The poles have that intrinsic separation since $ds$ has unit norm, and the two paths through the opposite poles for any pair of material points have lengths adding to $4L$. Consequently the Euclidean diameter of **every isometric realization of this identical metric**, including a nonrotational terminal one used as the initial body of a new clock, is at most $2L$. A material quarter-turn on that body interchanges the two centered antipodal pairs of the waist. The triangle inequality for the endpoints of either pair forces every rigid motion, improper or proper, to have supremum material error at least $|\Delta_1|$. Thus $\Delta_1>2L/5$ pays the requested material ratio using that body's own initial diameter.

Suppose an exact closed embedded fixed-$g$ motion realizes this entire clock starting at the indicated surface of revolution and ending at $\Gamma_1$. These two images differ up to Euclidean motion: the initial axis sphere has analytic nonconstant $K$ depending only on $t$, with isolated zeros in the compact meridian interval, including its regular endpoint extensions. Every component of its geometric zero-$K$ set is consequently a circular latitude or a pole. The terminal planar zero-$K$ waist is an embedded noncircle. If the images were congruent, that waist would map into one component and would coincide with its circle, an impossibility. First take the nonaxisymmetric body as the starting body and perform a material quarter-turn. Then follow the reverse exact clock, retaining the fixed terminal relabeling at its joining time. Both steps have the same radial $g$, the same closed material sphere, and strong spatial $C^2$ time continuity. A bound $2L/10$ for the reach throughout is sufficient. The statements in this paragraph require the exact solution and its moving geometry.

## Directed bounds for the actual physical input

The [directed verifier](../scripts/r1593/hard_ovals.py) used 120-bit arithmetic. It builds $d,p,p_t$ and the exact quotient $v$ as rational polynomials. Bernstein coefficients and twelve dyadic bisections enclose all four polynomials on every one of 4096 complete meridian panels. In particular $v>.9999976$ on the closed interval. On each panel directed bounds for $e^d\sqrt v$ enclose the height increment and the whole running height. Bounds for $2\sqrt{r^2+z^2}$, $n$ and $|\ell|$ then enclose diameter and principal curvatures including both poles. The separate arclength sum uses 4096 intervals of $u$ in $[0,\pi/2]$. This proves
$
 L<2.11775,\qquad D_{\rm axis}<2.990959,\qquad
 C_{\rm axis}<1.570054,\qquad C_{\rm axis}D_{\rm axis}<4.695965 .
$
For each terminal curve the verifier evaluates the integrated finite trigonometric formula for $\theta_1$ at the midpoint of each of 8192 quadrantal cells. The already proved angular Lipschitz constant $C$ enlarges it by $C$ times the half-cell width before integrating the outward intervals for sine and cosine. The lower ratios in the table use the same complete metric arclength bound. The last column is an upper bound for the maximal possible waist curvature times the entire intrinsic diameter.

| $C$ | $b$ | $M$ | Lower bound for $\Delta_1/(2L)$ | Upper bound for $2LC$ |
|---:|---:|---:|---:|---:|
| $23/10$ | $1/100$ | 48 | .20502 | 9.742 |
| $7/3$ | $1/100$ | 64 | .20815 | 9.883 |
| $47/20$ | $1/50$ | 64 | .20827 | 9.954 |

Thus any one of these three **individually fixed clocks** clears the material margin on its own nonaxisymmetric initial realization whenever the fixed-metric path exists, and its prescribed planar waist curvature fits the tenth-reach curvature ceiling even at diameter $2L$. The annular normal pairs and both caps still require all-time reach on the realized surface. The first complete central-stage trial below used the distinct sixth-degree clock.

## Fixed-waist development and one numerical threshold

The whole-sphere scalar Codazzi solution from $H$ and its compact angular kernels were established in [R1400](R1400-threefold-whole-sphere-codazzi-kernels-and-physical-tail-bound.md) and in the sister [R940B11](../../visible-flex-new-mechanism/results/R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). The [twofold input and double waist trace](../notes/2026-12-08-d2-whole-sphere-input-and-waist.md) and [R1402](R1402-the-exact-geodesic-waist-curvature-and-material-budget.md) address the even order-two pole spin and the physical planar-waist conditions. Here prescribe an actual full-tensor Codazzi candidate $S$ smooth on the compact sphere, mirror-even in $s$ with mixed entry odd, continuous in the smooth spatial norms used for development as $a$ varies. Impose the full hard trace $n(0,q)=\kappa_a(q)$, $m(0,q)=0$, $\ell(0,q)=0$, and at $a=0$ take the second form of the initial physical axis sphere. These conditions include $H(0,q)=\kappa_a(q)/2$. Require
$$
 \sup_{s,q,a}|\det S-K|\le\varepsilon.
$$
For an exact zero the fundamental theorem of surface theory gives the isometric development. For a nonzero defect the two-pole construction of [R1401](R1401-a-closed-cartesian-sphere-from-a-controlled-gauss-residual.md) controls a genuine Cartesian surface. A construction anchored at the **prescribed moving material waist** is needed here. The following fixes its trace throughout the clock and gives one explicit constant for this physical meridian.

Work on $0\le s\le L$. From the waist start a meridional development $W$ at $\Gamma_a$ with unit meridian $e_z$, unit parallel its tangent, and their oriented cross product. Use the smooth conditional polar development $P$ from the upper pole with one rotating polar frame, as in R1401. Both integrate $X_s=U$, $U_s=\ell N$, $T_s=mN$, $N_s=-\ell U-mT$. Starting from the pole gives a genuinely smooth map on its polar disk by smooth radial transport on $TS^2\oplus\mathbb R$. The exact initial hard curve and trace at the waist satisfy the predicted $q$ derivative of the complete frame there. At any interior overlap meridian $s=s_*$, use a single proper rigid motion to align both frames and positions at $(s_*,0)$. They then agree along the whole $q=0$ meridian by uniqueness of the ordinary differential equations.

For either starting point $i=0,L$, write
$$
 I_i(s)=\int_{[i,s]}r(v)|dv|,\qquad
 J_i(s)=\int_{[i,s]}|s-v|r(v)|dv|,\qquad I=\int_0^L r(v)dv .
$$
Writing $R=[U,T,N]$ and $B_q$ for its predicted $q$ connection, the skew transport estimate in R1401 gives $\|R_q-RB_q\|\le I_i\varepsilon$ and $|X_q-rT|\le J_i\varepsilon$. Its same zero initial angular errors hold at this particular waist. The proofs use Codazzi to cancel both normal entries of the curvature matrix, leaving a skew generator of norm $r|\det S-K|$. At each fixed $s$ integrate these two angular errors from $q=0$ over a shortest arc of length at most $\pi$. The two aligned charts obey
$$
 \|R_W-R_P\|\le\pi I\varepsilon,\qquad
 |X_W-X_P|\le\pi(\pi r+L)I\varepsilon .
$$
The second estimate uses $J_0+J_L\le LI$.

Let $\chi(u)=1$ for $u\le\pi/6$ and zero for $u\ge\pi/3$. On the intervening strip use the decreasing quintic $1-10x^3+15x^4-6x^5$, $x=(u-\pi/6)/(\pi/6)$. Set $X=\chi X_W+(1-\chi)X_P$ on the upper half and reflect it below the equator. The cutoff has matching first and second derivatives, and $|\chi_s'|\le(15/8)(6/\pi)<4$. The method gives the exact hard waist, its vertical meridian and its prescribed second jet. Reflection is $C^2$: the first meridian derivative at the waist is vertical; the second is horizontal and the mixed derivative there is zero. All constructions are continuous in time in the strong spatial $C^2$ norm with the stated smooth input dependence. At $a=0$ both position charts recover the initial axis reference itself.

Here $0\le d\le .5+1.62/16<.61$, so $1\le e^d<2$, $r\le2$, $L\le\pi$, $I\le4$. The used waist chart has $r\ge1/2$, giving $J_0/r\le8\pi$. On the polar chart $J_L/r\le L\cdot4(1-\sin u)/\cos u\le4\pi$, with the actual quotient tending to zero at the pole. Throughout the overlap compare both columns to the waist frame, and on the remaining single patches use their own frame. The $s$ derivative differs from $U$ by at most $\pi I[1+(\pi\max r+L)|\chi_s'|]\varepsilon$. The normalized $q$ derivative differs from $T$ by at most $\pi I\varepsilon+8\pi\varepsilon$. The fixed rational bound $\eta=520\varepsilon$ dominates both errors, using $\pi<22/7$. Dot products therefore give, for every clock, including both poles in regular coordinate frames,
$$
 |\,|X_s|^2-1\,|,\quad |X_s\cdot X_q|/r,\quad
 |\,|X_q|^2/r^2-1\,|\ \le 2\eta+\eta^2 .
$$
At a pole the same bound for each radial/tangential limiting orthonormal frame follows by continuity. A bound $\sqrt2\eta<1$ gives a closed immersion. In particular $\varepsilon\le9.6\,10^{-10}$ suffices for one ppm and $\varepsilon\le9.6\,10^{-15}$ for $10^{-11}$ on the **same specified material metric and clock**. The estimates impose the full scalar residual, including every angular component. A fixed residual or a succession of unrelated functions with no compactness does not establish convergence to an exact immersion. Embeddedness, quantitative global reach, smooth compactness and consistent mesh production retain their own requirements.

## Tested whole-pole input

The first complete fixed-metric solver used a different explicitly prescribed physical clock on this same meridian, with
$$
 \kappa_a(q)=1+.94[(a+a^3/8)\cos(2q)-(a^3/8)\cos(6q)].
$$
It also stays positive for $0\le a\le1$, since the value after subtracting one and dividing by $.94$ is $a c[1+a^2(1-c^2)/2]$ with $c=\cos(2q)$. The compact $H$ calculation enforced both actual waist traces and smooth polar kernels at every tested time. The two original complete widths, including the frozen controls, independent scalar errors and actual meridian developments, are given in the [physical ledger](../notes/2026-12-10-r1593-whole-cap-finite-clocks.md). Their substantial nonzero scalar defect and failure at the polar exit leave the finite common metric unsolved. The strong positive Fejér clocks above change the actual terminal curve and use the proved intrinsic material test.
