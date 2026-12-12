# Continuous positive-cap symbols have no separating measure, but exact compactly supported simultaneous elliptic kernels disappear

**Proved.** Fix \(I=[b_0,b_1]\subset(0,\infty)\), \(b_0<b_1\). Consider the real two-component functions on \(I\)
\[
 k_s(b)=\left(\frac{s^2-b}{(s^2+b)^2},\frac{-2s}{(s^2+b)^2}\right),\qquad -\infty<s<\infty.
\]
These are the normalized slope symbols in the quadratic positive-cap calculation. Their **positive finite linear combinations are uniformly dense in \(C(I,\mathbb R^2)\)**. This applies to a continuous time parameter when its elliptic shape label \(b(t)\) is one-to-one. If a shape label repeats, the symbols take the same value at every occurrence.

Indeed a separating functional would give two finite signed measures \(\alpha,\beta\) on \(I\), with \(F(s)=\int k_s\cdot(d\alpha,d\beta)\ge0\) for all real \(s\). Each component has zero integral over the real line, by differentiation of \(s/(s^2+b)\) or by oddness. On compact \(I\) the kernels admit a common integrable majorant. Thus \(\int F=0\), hence \(F=0\) everywhere by continuity. Write \(S_\alpha(z)=\int_I(z+b)^{-1}d\alpha(b)\), and similarly for \(\beta\). Taking the odd part gives \(S_\beta'(z)=0\) on \(z>0\). The even part gives \(2zS_\alpha'(z)+S_\alpha(z)=0\). Both transforms are \(O(z^{-1})\) at infinity. A constant and a multiple of \(z^{-1/2}\) with this decay both vanish. Expansion at infinity and polynomial approximation on \(I\) give \(\alpha=\beta=0\). Hahn–Banach separation proves density.

There is a practical finite sufficient test for any proposed positive atoms \(w_j,s_j\) and any target \(f\) with known coordinatewise Lipschitz constants \(L_1,L_2\). If a grid covers \(I\) to distance \(h\) and the two errors there are bounded by \(d_1,d_2\), the uniform errors are at most
\[
 d_1+h\!\left(L_1+\frac{3}{b_0^2}\sum_jw_j\right),\qquad
 d_2+h\!\left(L_2+\frac{4}{b_0^{5/2}}\sum_jw_j\right).
\]
These follow by differentiating the two rational entries in \(b\). The total weight matters when passing from finite grids to continuous time or estimating the physical cost of the waves.

## Compact supports and the positive elliptic family

Set \(L_b=\partial_1^2+b\partial_2^2\) in a fixed planar chart. If \(L_bu_b=H\) for infinitely many distinct \(b\) with a positive finite accumulation point, and \(H,u_b\) are compactly supported distributions on the plane, then \(H=0\) and all \(u_b=0\). For fixed complex \(\eta\ne0\), the entire function \(\widehat H(\zeta,\eta)\) vanishes at every \(\zeta=i\sqrt b\,\eta\). The identity theorem, then continuity in \(\eta\), gives \(\widehat H=0\). The elliptic symbols are nonzero on real frequencies off the origin, so the transforms of the compactly supported \(u_b\) also vanish. In particular, the exact compactly supported product construction for finitely many elliptic factors cannot be passed to a continuum with a nonzero common source.

## A constructive approximate kernel with the same physical support at every time

Let \(A\in C^\infty_c\) be a real packet in the chart, \(\xi\ne0\) a fixed real direction, \(q_b=\xi_1^2+b\xi_2^2\) and \(B_b=2(\xi_1\partial_1+b\xi_2\partial_2)\). Choose an integer \(m\ge2\). With \(v_{-1}=0\), set
\[
 v_0=-A/q_b,\qquad v_j=(iB_bv_{j-1}+L_bv_{j-2})/q_b\quad(1\le j<m).
\]
Use \(u_b=\operatorname{Re}[e^{i\lambda\xi\cdot x}\lambda^{-2}
\sum_{j=0}^{m-1}\lambda^{-j}v_j]\) and \(H=A\cos(\lambda\xi\cdot x)\). Every field is supported on the fixed support of \(A\) and depends smoothly on \(b\). Conjugation of \(L_b\) by the exponential gives \(-\lambda^2q_b+i\lambda B_b+L_b\); all but the last two powers cancel. Uniformly for \(b\in I\),
\[
 \|L_bu_b-H\|_\infty\le C_m\lambda^{-m},\qquad
 \|D^j u_b\|_\infty\le C_m\lambda^{j-2}\quad (0\le j\le2,\ \lambda\ge1).
\]
The same bounds allow any fixed number of derivatives in \(b\), with constants depending on that number. For matrices \(C_b(x)\) uniformly bounded in \(C^1\),
\[
 \lambda^2\int (\nabla u_b)^T C_b\nabla u_b\,dx
   =\frac{1}{2q_b^2}\int A^2\,\xi^TC_b\xi\,dx+O(\lambda^{-1}).
\]
One integration by parts in the nonzero direction \(\xi\) bounds the oscillatory double-frequency term. Disjoint packets have no quadratic cross terms. Fixed finite coefficients in their positive combination are obtained by multiplying their amplitudes by square roots.

In particular, to produce a quadratic change of size \(\delta\) with a **fixed finite list of normalized packets and weights**, take the multiplier \(\lambda\sqrt\delta\) and \(\lambda=\delta^{-\eta}\), \(0<\eta<1/2\). The second spatial derivatives cost \(O(\delta^{1/2-\eta})\). The common first-order equation leaks by \(O(\delta^{1/2+(m-1)\eta})\), and the error in the displayed quadratic averages is \(O(\delta^{1+\eta})\). The first exponent can be made larger than any given number by fixing \(m\) before sending \(\delta\) to zero. These are uniform estimates for the constant-coefficient family on the packet support. A quantitative full-cap correction also requires the true variable-coefficient equations, the higher variations of the actual equations, and uniform control of the weights and supports used for successive normalized defects. Density on the interval gives no bound on those weights as the target changes.

## Variable coefficients and rotating elliptic axes

The packet construction remains compactly supported for an actual variable-coefficient operator
\(L_t=a_t^{ij}(x)\partial_{ij}+\beta_t^i(x)\partial_i+c_t(x)\).
Use \(q_t(x)=a_t^{ij}(x)\xi_i\xi_j\) and
\(B_t=2a_t^{ij}(x)\xi_i\partial_j+\beta_t^i(x)\xi_i\).
Conjugation gives exactly the same three terms, including the unchanged zeroth-order term in \(L_t\). The recursion divides by \(q_t(x)\) at each step. The displayed estimates hold uniformly on the support when \(q_t\) is uniformly positive there and the finitely many required coefficient derivatives are bounded uniformly in \(t\). The leading averaged quadratic integrand now has the factor \(q_t(x)^{-2}\) inside the integral.

At a fixed point, write the real positive binary quadratic form at slope \(s\) as \(a(t)((s-\mu(t))^2+\nu(t)^2)\), \(\nu>0\). When the two numerator directions span \((s-\mu)^2-\nu^2\) and \(2\nu(s-\mu)\), obtain, up to an invertible real two-by-two factor depending on \(t\), the complex kernel \((s-z)^{-2}\) with \(z=\mu+i\nu\). Suppose \(t\mapsto z\) describes a simple compact \(C^1\) arc \(\Gamma\) in the open upper half-plane. The cone of these complex kernels with real positive coefficients is dense in \(C(\Gamma,\mathbb C)\) over the reals.

In fact, a separating real functional would yield a finite complex measure \(\mu\) on \(\Gamma\) with \(\operatorname{Re}\int(s-z)^{-2}d\mu(z)\ge0\) for all real \(s\). Integration over the real line forces equality. Add the reflected conjugate measure on the lower arc. The derivative of the Cauchy transform of this combined measure vanishes on the real line, hence throughout the connected complement of the two arcs. The transform tends to zero at infinity, so it vanishes there. The arcs have zero plane area and the Cauchy transform of a finite measure belongs locally to \(L^1\). Its distributional \(\bar\partial\) recovers the measure up to a nonzero constant; it must be zero. Restricting to the upper arc gives \(\mu=0\). A \(C^1\) simple closed loop behaves differently, since integrating the derivative kernel against the nonzero complex measure \(dz\) around the loop gives zero.

## Positive weights with explicit cost on a whole complex shape arc

The unit-direction kernel is \(K_\theta(z)=(\sin\theta-z\cos\theta)^{-2}\) for \(0\le\theta<\pi\), including the vertical slope. Write \(\zeta=(z-i)/(z+i)\), so \(\rho=\max_\Gamma|\zeta|<1\). Consider a complex polynomial \(P(\zeta)=\sum_{j=0}^d a_j\zeta^j\) approximating the actual transformed target so that \(4P(\zeta)/(z+i)^2\) has known uniform residual on \(\Gamma\). Define
\[
 M=2\sum_{j=0}^d |a_j|/(j+1),\qquad
 w(\theta)=M+2\operatorname{Re}\sum_{j=0}^d
 \frac{(-1)^j a_j}{j+1}e^{2i(j+1)\theta}.
\]
Then \(w\ge0\), its mass under \(d\theta/\pi\) is \(M\), and
\[
 \int_0^\pi w(\theta)K_\theta(z)\,\frac{d\theta}{\pi}
    =\frac{4P(\zeta)}{(z+i)^2}.
\]
Indeed \(K_\theta(z)=4(z+i)^{-2}\sum_{j\ge0}(-1)^j(j+1)\zeta^j e^{-2i(j+1)\theta}\), absolutely and uniformly on the compact arc.

There is an explicit finite implementation with these same nonnegative weights. Use \(N>2d+3\) equally spaced angles and their weights \(w(j\pi/N)/N\); their sum is exactly \(M\). Put \(k=N-d-2\). All kernel terms of degree less than \(k\) integrate exactly because the angular product has no nonzero frequency divisible by \(N\). The uniform quadrature error is at most
\[
 \frac{8M}{\min_\Gamma|z+i|^2}\,
 \rho^k\left(\frac{k+1}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right).
\]
Thus analytic or polynomially fitted residuals on a continuum of axes admit a finite positive packet budget with known total mass and uniform accuracy. To use this estimate in a physical correction one must also bound the fitting residual, the physical coefficients over each spatial support, the derivative cost after separating packets, and the nonlinear extrapolation. No global sphere or true cap is inferred from the symbol calculation alone.

## Several positive directions in a single physical neighborhood

The finite angular quadrature can be placed on one physical patch. Take fixed smooth real \(A\) with unit \(L^2(\mathbb R^2)\)-norm, \(A_a=a^{-1}A((x-x_0)/a)\), and the \(N\) equally spaced projective directions \(\xi_j\). Sum the packet fields and common sources with coefficients \(\sqrt{w_j}\), writing \(M=\sum w_j\). The spatial coefficients of the true operators and the tested quadratic forms are assumed uniformly smooth on a fixed neighborhood of \(x_0\); ellipticity is uniform there. The zeroth-order leading diagonal quadratic functional differs from its value using only the coefficient at \(x_0\) by \(O(Ma)\). Each differentiated packet has relative leading-term error \(O((\lambda a)^{-1})\) in \(L^2\) at the normalization of the quadratic functional, uniformly for \(\lambda a\ge1\). This follows by induction on the displayed recursion: spatial derivatives of order \(k\) of \(v_j\) are bounded by \(C_{k,j}a^{-1-j-k}\) for \(0<a\le1\).

The leading cross terms have phases \(\lambda(\xi_j\pm\xi_k)\cdot x\). A directional integration by parts bounds their normalized integral by \(C/(\lambda a|\xi_j\pm\xi_k|)\), since the \(L^1\) norm of the derivative of the cutoff product times its smooth weight is \(O(a^{-1})\). For cyclic separation \(d\le N/2\), the smaller of the two direction sums and differences has norm at least a fixed constant times \(d/N\). Also \(\sum_j\sqrt{w_jw_{j+d}}\le M\) by Cauchy–Schwarz. The resulting normalized cross error is at most \(CMN\log(2N)/(\lambda a)\). All terms involving at least one packet expansion remainder are bounded by \(CMN/(\lambda a)\) by the \(L^2\) bound and \((\sum\sqrt{w_j})^2\le NM\).

For example, suppose one fixed polynomial and the bounded transformations between its two scalar symbols and the two physical quadratic loads represent the **normalized** target on the shape arc at \(x_0\). Take \(a=\delta^{1/16}\), \(\lambda=\delta^{-1/4}\), \(m=6\), and \(N=O(|\log\delta|)\) large enough for the displayed angular quadrature error to be at most \(\delta^{1/16}\). Multiply the physical packets by \(\lambda\sqrt\delta\). The sum is compactly supported on the single patch of scale \(a\); its spatial \(C^2\)-norm is \(O(\delta^{3/16}\sqrt{NM})\). The residual in the common linear equation is \(O(\delta^{21/16}\sqrt{NM})\), from \(\sqrt\delta\,\lambda a^{-1}(\lambda a)^{-6}\sum\sqrt{w_j}\). The spatial and cross-frequency estimates now give \(O(\delta^{17/16})\) error in the two uniform quadratic loads for this fixed target. A nonzero polynomial fitting error contributes its actual value times \(\delta\). These bounds allow the physical shape coefficients to vary over the shrinking support. They do not establish that all newly produced nonlinear defects stay within a fixed bounded class of such polynomial targets.

## A simple elliptic shape curve throughout the complete 118-interval sphere motion

Consider the [actual continuous thick motion at 914 ppm](R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md), before any change of material labels. Use the fixed material coordinates \(v,\phi\) of its position field \(X_t\). At \(v=.831,\ \phi=7\pi/32\) the second fundamental form is definite throughout the closed time interval, and its projective class takes a different value at every different time. This supplies an actual center for the compact packets above. It also applies to the [same physical movie after the continuous three-mirror length correction](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md#an-entire-118-interval-closed-sphere-motion-with-a-common-marked-mirror-graph), in these original material coordinates.

Let \(b=(X_v\times X_\phi)\cdot D^2X\), and write its entries \(L=b_{vv},M=b_{v\phi},E=b_{\phi\phi}\). For \(\xi=(1,s)\), the principal cofactor polynomial is \(E-2Ms+Ls^2\). Its upper half-plane root and the real coordinates used by the certificate are
\[
 z=M/L+i\sqrt{E/L-(M/L)^2},\qquad
 \Psi=(M/L,E/L).
\]
These two coordinate representations are mutually invertible on the definite real projective forms. Choosing the other orientation for the physical normal leaves them unchanged. For any positive-determinant spatial matrix \(A_t\) independent of the material point, each of the three triple products for \(A_tX_t+c_t\) is multiplied by \(\det A_t\). This proves the transfer to the three-mirror corrected motion even though those physical positions are no longer affine in the original time parameter. A further moving material diffeomorphism changes the chart and the address of the packet and must be accounted for separately.

On each original position chord the five position derivatives in \(b\) are affine in time; hence \(L,M,E\) are cubics. The calculation divides every one of the 118 intervals into four equal parts in its own affine parameter. On all 472 parts, the four Bernstein coefficients of \(L\) have one strict sign, and the seven degree-six coefficients of \(LE-M^2\) are positive. The rational curve \(\Psi\) lies in the convex hull of the four vectors \((M_j/L_j,E_j/L_j)\), since the denominator has same-sign weights. Its derivative has numerator \((M'L-ML',E'L-EL')\) and positive denominator \(L^2\). For each pair of consecutive parts a single real direction has strictly positive dot product with all their derivative numerator controls, allowing a corner at their shared time. For each pair of parts with at least one intervening part the two convex hulls lie strictly on opposite sides of a line. The reported number of unresolved adjacent pairs and that of unresolved nonadjacent pairs at the specified address are both zero. This includes the two time endpoints. All interval divisions were performed at 180 bits. The planar tests use outward binary64 control boxes verified on conversion against the balls, and an outward error allowance on every tested scalar projection. These finite strict inequalities also imply persistence on some open material neighborhood, by continuity of the participating position jets; its radius has yet to be priced.

At the geometric pole the root is purely imaginary. It ranges from a height below .143189 to a height above 6.983818. The level .4314644068717851 has at least seven distinct preimages on the full motion. At another off-axis location, \(v=.831,\phi=3\pi/16\), the definite-form certificate succeeded while one nonadjacent pair remained unresolved. This pair alone does not establish a self-intersection.

The [whole-arc evaluator](../scripts/r940_trace_the_complete_elliptic_curvature_shape_arcs_of_the_actual_118_piece_sphere.py) reads the literal physical positions through the [frozen source and controls](https://github.com/Rogerhu12/math-research-public/commit/b629bd7190cbdcf442375402783ceb18cc428333). Run 48961121926 produced archive 16611352285, SHA-256 d0864cf3ee78478bb74ba951cb9e033f0bf5abeaca99142430921c24a79cf7bc. The positive cone of normalized angular symbols at this material point is consequently dense in continuous complex-valued time loads. Controlling the size of the positive weights for the particular cap defect, forming a finite-amplitude admissible correction and bounding its complete space-time metric are still required.
