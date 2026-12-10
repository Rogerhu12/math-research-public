# R1610. A disk of finite polar-cap isometries and uniform spatial-interface bounds

**Status: proved.** Two polar disks of the original thick dihedral sphere admit an entire two-parameter disk of isometric embeddings. A constant-amplitude quarter rotation of the boundary height joins the original cap to a realization of the required diagonal material reflection. The rim stays nonplanar and the same full material metric holds throughout. On the original R1600 material disk $X=4$ the complete true conormal at every material angle and every amplitude $0\le\alpha\le .332$ lies in an explicit interval of width less than $.002790$. The sharper pointwise center is a degree-eight angular polynomial times known metric factors, with continuously interpolated rational time data. A uniformly small certified scalar residual gives a second, convergent error estimate for this true boundary normal. At each of the four R1604 terminal rims a height with a radial two-jet contradicts the material curvature at three explicit marks. In particular the old latitude construction that imposed antisymmetry of the centered height under a quarter turn cannot join these terminal caps in $C^2$.


## A two-parameter family on the same material disk

Write $S=-b(r)\sin(2q)$ in addition to $D=-b(r)\cos(2q)$. On the disk $x\ge X$ prescribe the boundary trace $H_b+aD+b_1 S$ for $a^2+b_1^2\le E^2$. For $X=4$ and $3.5$ take $E=.332=e$, and for $X=3.25$ take $E=.20$. Every such trace has a unique strictly convex, regularly projected, embedded isometric graph for the same full $g_e$. Normalizing its development at the pole gives a continuous family in the spatial $C^2$ topology.

The comparison uses $H_b+k(H-H_b)+aD+b_1S$. Write $A=2B(H,S)/Q(H)$, and let $M$ be the symmetric $2\times2$ matrix with diagonal $Q(D)/Q(H),Q(S)/Q(H)$ and mixed entry $B(D,S)/Q(H)$. If $p=(a,b_1)$, its normalized signed residual is
$
 k^2+k b_1 A+p^TMp-K/Q(H).
$
The vanishing of $B(H,D)$ used here is exact on the original material sphere. Directed interval bounds enclose $|A|$ and both eigenvalues of $M$ over the whole cap. The eigenvalue interval uses the mean of the diagonal entries plus or minus the square root of the squared half-diagonal difference plus the squared mixed entry. Let $A_0$ bound $|A|$, let $m_-,m_+$ enclose the eigenvalues, and let $d_-,d_+$ bound $K/Q(H)$ from R1604. For the lower physical height choose $k_u$ such that
$
 k_u^2-EA_0 k_u-E^2\max(0,-m_-)>d_+.
$
For the upper use a positive $k_d$ such that
$
 k_d^2+EA_0 k_d+E^2\max(0,m_+)<d_- .
$
The source takes the positive quadratic roots and widens outwards by $.0001$. Since $H-H_b\le0$, $k_u$ gives the lower height with strictly positive residual and $k_d$ gives the upper with strictly negative residual.

For $U=D,S$ separately bound the absolute generalized eigenvalues of $(\nabla^2 U,\nabla^2 H)$ by $t_U$. These are the roots of the quadratic with trace $\operatorname{cof}(\nabla^2H):\nabla^2 U/\det(\nabla^2H)$ and determinant $\det(\nabla^2U)/\det(\nabla^2H)$. The directed tests give $k_d>E\sqrt{t_D^2+t_S^2}$ pointwise, hence both Hessians are positive definite on the full amplitude disk. In the boundary gradient and turning formulas put $u=a\cos(2q)+b_1\sin(2q)$, $v=-a\sin(2q)+b_1\cos(2q)$. Their pair ranges over the same disk. The gradients and $w_{ss}$ are affine in $(u,v)$, so gradient squared is convex and the turning margin $\kappa_g(1-w_s^2)-|w_{ss}|$ is concave. Its lower bound and the upper gradient bound therefore follow by checking the whole amplitude circle. The radial and full angular interval calculation uses R1604's finite Taylor and infinite-ray bounds.

| $X$ | $E$ | Maximum squared gradient of both barriers | Minimum projected-turning margin | Ratio boxes |
|---:|---:|---:|---:|---:|
| 4 | .332 | .477697 | .634074 | 307334 |
| 3.5 | .332 | .845625 | .336983 | 385610 |
| 3.25 | .20 | .934759 | .253453 | 449146 |

The subsolution, supersolution, positive-radius graph and strictly positive projected-boundary turning established above are exactly the hypotheses in R1604's application of Guan's Riemannian Dirichlet theorem. Its comparison, finite-regularity approximation and normalization of the flat development apply throughout the compact amplitude disk. Along $a=e\cos\tau$, $b_1=e\sin\tau$, $0\le\tau\le\pi/2$, the solution on each of the two larger-amplitude disks starts at the actual $F_e$ cap and ends with the required diagonal material reflection $q\mapsto-q-\pi/2$ realized by a vertical mirror. Indeed the terminal height and metric are invariant under this reflection, so uniqueness gives the symmetry of the height and normalized development realizes it in space. At every phase the boundary's difference between highest and lowest points is $2e|b(R)|$, exceeding $.09412836$ at $X=4$ and $.13371634$ at $X=3.5$. These are boundary height ranges in the chosen common vertical frame.

Whenever $(a,b_1)\ne(0,0)$ the boundary is nonplanar. The material half-turn keeps the boundary height unchanged, and the normalized horizontal development realizes it by the planar half-turn about the pole. A plane containing this rim, whose horizontal projection is a simple strictly convex closed curve, would be unique. Its normal line would have to be invariant under the vertical half-turn, so the plane would be horizontal or vertical. The nonconstant height excludes a horizontal plane and the projected closed convex curve excludes a vertical one. This provides full finite-height, nonplanar boundary targets for a global joining problem. The exact annular match and the quantitative tube of a joined closed movie are still open.

## Seven full parameter intervals

Use the R1604 material chart, $e=.332$, $H=-z$, $D=-b\cos 2q$, $Q(w)=\det_g\nabla^2w+K|dw|_g^2$, and $V=H-H_b$ at $R=r(4)$. Write $B$ for the symmetric polarization of $Q$, $s=e^2-\alpha^2$, $Z=H+\alpha D$ and $\epsilon=.022$. For the initial eight amplitudes
$$
 0,.08,.16,.24,.28,.32,.331,.332
$$
take the seven rational words in the [retained input](../scripts/r1610/normal-words.json), using the $.331$ word at $.332$ as well. Each word specifies the coefficients of the 35 regular disk polynomials in [R1606](R1606-cartesian-boundary-positions-and-frames-of-four-moving-isometric-disks.md). Between consecutive amplitudes interpolate the coefficients linearly, giving a polynomial $P_\alpha$ on the physical disk. All heights $Z+s(P_\alpha\pm\epsilon V)$ have exactly the true R1604 boundary height.

After division by $s$ the two signed Darboux residuals are
$$
 -Q(D)+2B(Z,P_\alpha)+sQ(P_\alpha)+s\epsilon^2Q(H)
 \ \pm\ \epsilon[2Q(H)+2sB(P_\alpha,H)] .
$$
This uses $B(H,D)=0$. It gives polynomials of degree at most four on every interpolation interval. For two Bernstein polynomials with coefficients $a_i,b_j$ and degrees $m,n$, the $k$th product coefficient equals
$$
 \sum_{i+j=k}\frac{\binom mi\binom nj}{\binom{m+n}k}a_ib_j .
$$
For endpoints $u,v$, the quadratic $s$ has coefficients $e^2-u^2,e^2-uv,e^2-v^2$. For a quadratic form on a linearly interpolated $P$, the middle coefficient is $B(P_u,P_v)$. These formulas produce all degree-four coefficients without sampling time. The verifier proves strict positivity for every lower residual coefficient and strict negativity for every upper one. Each covariant Hessian of the lower candidate has degree at most three. All four Bernstein coefficient matrices are positive definite, hence so is the whole Hessian.

Comparison against the existing exact cap solution is valid for $s>0$. At an interior positive maximum of the lower candidate minus the solution, their gradients coincide and the lower Hessian is bounded above by the solution Hessian, contradicting the signed residual. At a positive maximum of the solution minus the upper candidate, the upper Hessian dominates the positive definite solution Hessian, giving the reverse contradiction. At $s=0$ both candidates are identically the actual original height. Here $n_H,n_D$ and the normal bracket all use the inward material unit conormal. Reversing to the outward conormal negates the entire center, including its polynomial correction. Differentiating the resulting inequalities inwards from the common boundary gives the R1606 center
$$
 n_H+\alpha n_D+2sR\sqrt{g_{22}/\det g}
         \sum_{j,i} v_{ji}(\alpha)\cos(jq)
$$
and half-width $s\epsilon |n_H|$, with $(\partial_r,r^{-1}\partial_q)$ as the normalized polar frame.

| Closed $\alpha$ interval | Certified whole-circle width | Certified boxes |
|---|---:|---:|
| $[0,.08]$ | .002790 | 301232 |
| $[.08,.16]$ | .002628 | 312499 |
| $[.16,.24]$ | .002142 | 313194 |
| $[.24,.28]$ | .001332 | 313571 |
| $[.28,.32]$ | .000806 | 313910 |
| $[.32,.331]$ | .000199 | 313999 |
| $[.331,.332]$ | .00001680 | 314043 |

## A residual bound with a fixed physical constant

Let $W$ be any strictly convex $C^2$ height with the same material boundary value at the chosen $\alpha$. Suppose $|dW|_g^2\le .44$ and $|Q(W)/K-1|\le\eta\le .002$ on this entire disk. Then the true cap height $w$ satisfies
$$
 |w-W|\le 5\eta(H_b-H),\qquad
 |w_\nu-W_\nu|\le 5\eta|H_\nu|<3.32\eta\quad(\eta>0).
$$
The last estimate is on the complete boundary. If $\eta=0$, uniqueness gives equality of the heights.

Indeed $H$ is the mean of the true definite height functions $H\pm eD$. They have gradient squared less than $.438086$ on this cap by R1604. Concavity of the square root of the two-dimensional determinant on positive definite matrices gives $\det_g\nabla^2 H\ge .56K$, and $|dH|^2<.44$. The residual of $W$ gives $\det_g\nabla^2W\ge .558K$. For two positive definite matrices in two dimensions $\operatorname{cof}(A):B\ge2\sqrt{\det A\det B}$; diagonalize $A^{-1/2}BA^{-1/2}$ and use the arithmetic-geometric mean inequality. Hence
$$
 (DQ)_W(H)/K\ge 2(\sqrt{.56\cdot .558}-.44)\ge .236 .
$$
R1604 gives $0<Q(H)/K\le[1-.439 e^2]^{-1}<1.052$. Substitution of $W\pm5\eta V$ in $Q-K$ therefore gives strictly positive and strictly negative residuals when $0<\eta\le .002$, since $1-5(.236)+25(.002)(1.052)<0$. The lower candidate is strictly convex and the same comparison proof applies.

This controls normal data under same-input refinement. The unique R1604 solutions form a spatial-$C^2$ continuous family; near the analytic rim, local elliptic regularity with the smooth prescribed boundary traces also gives continuous spatial $C^3$ dependence. Thus $(w-H-\alpha D)/(R^2-r^2)$ extends continuously in $\alpha$ with spatial $C^2$ values on the disk. Its spatial $C^2$ approximation by polynomials follows from smooth extension and simultaneous polynomial approximation of the first two derivatives, for instance by Bernstein approximation on an enclosing rectangle after extension. Finite time interpolation and uniform polynomial approximation of its coefficients give joint approximants, retaining the exact boundary after multiplication by $R^2-r^2$. Strict convexity persists uniformly on the compact family, the squared gradients eventually remain below $.44$, and the uniformly evaluated normalized scalar residuals tend to zero. The displayed estimate turns any verified such residual into an error bound for the true cap boundary. The complete annular isometry and the tube of the joined sphere remain separate requirements.

## Three material marks force nonradial seam data

On an R1604 terminal cap $w$ is invariant under $q\mapsto q+\pi/2$ by uniqueness. Suppose a $C^2$ material height on an adjoining annulus satisfies $w(r,q)+w(r,q+\pi/2)=2m(r)$ and matches this cap through second order on the rim, with the same physical vertical direction. The cap's first two radial derivatives are therefore constant in $q$ at the rim. The rim height itself is constant in the R1604 terminal Dirichlet condition. Its angular, second angular and mixed partial derivatives vanish. Its entire two-jet is radial there.

In the normalized polar frame let $(a,b,c)$ be the initial metric entries, $d=ac-b^2$, and let $L,M,N$ denote the first components of the three connection differences obtained by tangentially projecting the corrected second derivatives of the original immersion, as in R1604. The Hessian of a radial two-jet $(w_r,w_{rr})=(p,p')$ has entries $p'-Lp,-Mp,(1/r-N)p$. Its Darboux equation requires
$$
 A(q)pp'+B(q)p^2=1,\qquad
 A=\frac{1/r-N}{Kd},\qquad
 B=\frac{-L(1/r-N)-M^2+Kc}{Kd}.
$$
Take the three angles $0,\pi/16,\pi/8$, and subtract the first equation from the other two. If the two difference rows are independent then $pp'=p^2=0$, contradicting the original right side. With the same original profile and a $1/4096$ directed Taylor step the respective difference-row determinants at cuts $3,3.25,3.5,4$ belong to the intervals
$$
 [6.512\,10^{-10}\pm5.90\,10^{-14}],\quad
 [4.212\,10^{-9}\pm3.11\,10^{-13}],\quad
 [8.232\,10^{-9}\pm7.01\,10^{-13}],\quad
 [7.70\,10^{-9}\pm4.80\,10^{-12}] .
$$
Each is positive. This is an obstruction to the indicated quarter-antisymmetric height constraint on the old closed-latitude parametrization at that interface. A free closed-latitude construction may instead take any half-turn-periodic angular fields $U,E$ and remove a constant $\lambda$ from $E$ by solving $\int\ell\tanh(E-\lambda)\,dq=0$, where $\ell=\sqrt{g_{qq}}$. Strict monotonicity and opposite signs at infinity give a unique smoothly dependent $\lambda$. Then $(i\ell e^{i(q+U)}\operatorname{sech}(E-\lambda),\ell\tanh(E-\lambda))$ has pointwise length $\ell$ and vanishing integral in all three coordinates, while the fourth and higher quarter-invariant height harmonics are available.

[Literal sources, frozen words, directed outputs and finite development budgets](../notes/2026-12-10-r1610-finite-polar-height-disks-and-free-waist-data.md).
