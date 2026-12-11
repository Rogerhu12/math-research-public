# A waist variation tests one unrestricted common metric over the entire motion

**Proved.** There is a nonnegative functional of the actual moving disks, with the initial disk itself as the comparison, which has the following properties.

* Its zeros are precisely families having one common intrinsic metric after interior registration respecting the prescribed boundary marking. No rotation invariance, conformal boundary parametrization or choice of a radial density is imposed.
* At any family satisfying the regularity and variation conditions below with positive functional, one can strictly decrease it by a physical variation supported in an arbitrarily small spatial neighborhood of a marked waist point and its half-turn image, and an arbitrarily short time interval away from the initial time. The variation can be arbitrarily small in the uniform spatial $C^2$ topology. The lower disk is reflected along with the upper one.
* Consequently any local minimum with these conditions gives an exact solution of the simultaneous metric equations. For the [five-mode waists](./R940-a-five-mode-intrinsic-curvature-oval-for-the-two-mirror-reconstruction-has-both-large-material-signs.md), if that family also has the diameter, symmetry, saddle, embedding and tube properties stated below, it gives the required ratios on a single exact closed family.

This uses a boundary version of the [logarithmic test](./R940-one-slack-jet-in-one-tangent-graph-suffices-for-a-logarithmically-weighted-harmonic-disk-minimum.md). In particular a strict jet at a distinguished interior pole is unnecessary. Existence of such a minimum is a separate question.

## Setting and observables

Take actual embedded upper disks $X_t$ for $0\le t\le1$ meeting the horizontal plane orthogonally along simple boundaries, marked by $\psi\in\mathbb R/2\pi\mathbb Z$. Reflect to form $C^2$ closed spheres. Take $X_t$ continuous in spatial $C^2$ in disk charts with the prescribed boundary parameters. Assume a physical half-turn about the vertical axis acts by $\psi\mapsto\psi+\pi$. For $h_t=X_t^*g_{\rm Eucl}$ let $U_t$ be the pair of harmonic functions with boundary values $(\cos\psi,\sin\psi)$. Assume they are diffeomorphisms to the closed disk continuous in spatial $C^2$, invertible up to the boundary. The half-turn gives $U\mapsto-U$ by uniqueness. For the variational calculations uniform ellipticity, bounded first derivatives, $C^{1,\alpha}$ at the waist and invertibility there suffice. Small perturbed disks need only have harmonic solutions with the same trace for the functional to be defined. The marked parametrizations and regularity are understood in local coordinates, so all estimates on a compact time interval have uniform metric equivalence constants.

The local freedom used below is to perturb the physical graph in two opposite small interior patches close to $\psi=0,\pi$, with matching half-turn, continuously in time and keeping the initial disk fixed. The supports stay away from the boundary itself. It suffices to admit sufficiently small perturbations of the displayed form below, with a uniform amplitude for continuous scalar time cutoffs bounded by one on a neighborhood of each tested time. This holds for unrestricted perturbations subject to open spatial $C^2$ conditions with uniform slack. A pointwise active inequality, a separate prescribed integral, a bound on time derivatives or a prescribed higher modulus of continuity may obstruct it. No independent vertical-plane reflection is required.

On the fixed target disk use four measures, defined by their integrals against scalar functions $P$,
$$
 A_t(P)=\int P(U_t)\,dA_{h_t},\qquad
 D^{ab}_t(P)=\int P(U_t)\langle dU_t^a,dU_t^b\rangle_{h_t}\,dA_{h_t},
 \qquad 1\le a\le b\le2 .
$$
In the $U_t$ chart the first has density $\rho_t=\sqrt{\det g_t}$ and the other three form the matrix density $\sigma_t=\rho_t g_t^{-1}$, with $g_t=(U_t^{-1})^*h_t$. Thus $g_t=\rho_t\sigma_t^{-1}$. Equality of the four measures determines the entire metric. Conversely an isometry respecting the marking intertwines the harmonic solutions by uniqueness, so it preserves all four measures. These statements also apply if all disks are isometric by marked maps to a third reference disk.

List pairs $(B_j,Q_j)$, where $B_j$ is one of the four measure types and $Q_j$ is a real monomial in the two target coordinates including the constant, repeating each pair infinitely often. Let $n_j$ be its degree. Use $\zeta=(1,0)$, $\beta_j=1-1/(j+1)$ and
$$
 L(s)=1+\log(2/s),\qquad
 H_j(z)=L(|z-\zeta|)^{-\beta_j}\frac{\zeta\cdot(z-\zeta)}{|z-\zeta|}
       +L(|z+\zeta|)^{-\beta_j}\frac{\zeta\cdot(-z-\zeta)}{|z+\zeta|}.
$$
Set the singular summand to zero at its center. These even tests are bounded by two, with first and second derivatives bounded by $C/d(z)$ and $C/d(z)^2$ for $d(z)=\min(|z-\zeta|,|z+\zeta|)$. Define
$$
 R_j(t)=(B_{j,t}-B_{j,0})(Q_j)+2^{-j}(A_t-A_0)(H_j),
 \qquad
 J(t)=\tfrac12\sum_j 2^{-j}(1+n_j)^{-12}R_j(t)^2 .
$$
Finally take distinct times $\tau_i$ dense in $(0,1]$ and minimize
$$
 \mathcal J=\sum_{i\ge1}2^{-i}J(\tau_i).
$$
Uniform boundedness and continuity give convergence and continuity of these expressions. At zero every residual vanishes at the dense times. Repetition removes the bounded added term, giving equality on every monomial, hence on all continuous functions by polynomial approximation. All times follow by continuity. This proves the equivalence of zeros and common metrics.

## The physical comparison at one time

Fix a time with $J>0$ and omit $t$. Use $\omega_j=2^{-j}(1+n_j)^{-12}$. Form $\Phi$ by summing $\omega_j R_j Q_j$ over area entries and adding $\sum_j2^{-j}\omega_j R_j H_j$. For the energy entries write their sum as
$$
 \int \sum_{a,b} C_{ab}(U)\langle dU^a,dU^b\rangle_h\,dA_h
$$
with symmetric $C$, splitting each mixed coefficient equally. The coefficients here are frozen first-variation weights. The smooth parts have bounded derivatives through order two. Let $Z$ be the weak zero-trace adjoint with
$$
 -\Delta_h Z^k=\partial_k\Phi(U)+
 \sum_{a,b}\partial_k C_{ab}(U)\langle dU^a,dU^b\rangle_h
 -2\sum_b \langle d(C_{kb}(U)),dU^b\rangle_h .
$$
The bounded terms follow from integration by parts and harmonicity. The singular source is at most a constant divided by distance to the boundary. On a half-chart a zero-trace function $v$ satisfies the local bound $\int |v|^2/y_2^2\le4\int|\partial_2v|^2$ on normal segments starting at zero, by integration by parts and Cauchy–Schwarz. With cutoffs and the Dirichlet inequality this controls the global weighted norm for distance to the boundary. Invertibility of $U$ at the marks gives the same control for $d(U)^{-1}v$ in $L^2$. This proves boundedness of the adjoint source on the energy space and existence by coercivity.

For changes $\gamma$ of the metric of size $O(r^2)$ supported in balls of radius $O(r)$ adjacent to these points,
$$
 J_{\rm new}-J=\tfrac12\int S:\gamma\,dA_h+o(r^4),\qquad
 S=\Phi(U)h-2(dU^TC(U)dU)^\circ
          +2\operatorname{sym}(dU^TdZ)^\circ .
$$
The circle denotes trace removal relative to $h$. To verify the expansion, the difference $V$ of the two harmonic pairs has zero trace and energy norm $O(r^3)$ by subtraction of their equations and $\|\gamma\|_2=O(r^3)$. The maximum principle applied to all linear projections keeps both pairs in the closed disk. Taylor expansion of $H_j(U+V)$ has remainder bounded by $C|V|^2/d(U)^2$, using boundedness if $|V|>d(U)/2$. Its integral is $O(r^6)$, as is the area cross term by the weighted estimate. For the smooth energy integrals expand the two differentials first. The quadratic gradient term uses bounded coefficients, the linear gradient term times the coefficient difference is bounded by $C(1+n_j)^2\|V\|_2\|dV\|_2$, and the remaining quadratic terms are controlled by the old bounded differentials. The same estimates with $\|\gamma\|_2$ apply to coefficient changes of the metric. Each residual changes by $O((1+n_j)^2r^3)$, making their squared increments summable of order $O(r^6)$. Testing the subtracted harmonic equations by $Z$ eliminates the linear term in $V$. Products $\gamma\,dV$ and $\gamma^2 dU$ paired with $dZ$ cost $O(r^5)\|dZ\|_2$. The derivative of the conductivity $\sqrt{\det h}\,h^{-1}$ contracts by the negative trace-free part of the metric variation with indices raised. This gives precisely the displayed stress.

## The boundary coefficient does not vanish

In the tangent plane at the mark choose $y_1$ along the waist and $y_2$ vertical upwards. Orthogonality makes this a graph $f$ over a half-ball $y_2\ge0$, with $\nabla f(0)=0$. Its boundary is straight in the chart. Write $s=|y|,\theta=y/s$ and $A=dU(0)$. Put $F(w)=\zeta\cdot w/|w|$. If $j_0$ is the first nonzero residual, set
$$
 d_j=2^{-j}\omega_jR_j,\quad b(l)=\sum_j d_j l^{-\beta_j},
 \qquad T(r)=L(r)^{1-\beta_{j_0}} .
$$
Then $|b'(l)|\le C l^{-1-\beta_1}$ and for fixed small $a>0$,
$$
 \frac{1}{T(r)}\int_{2r}^a b(L(s))\frac{ds}{s}
 \longrightarrow \frac{d_{j_0}}{1-\beta_{j_0}} .
$$
The tail after $j_0$ is bounded by $C l^{-\beta_{j_0+1}}$ before integration. In these coordinates $h=I+O(s^2)$ and $U=\zeta+Ay+O(s^{1+\alpha})$. Write the adjoint equation in Lebesgue measure,
$$
 -\Delta Z=s^{-1}b(L(s))\,g(\theta)+e+\operatorname{div}V_1,
 \qquad g(\theta)=\nabla F(A\theta),
$$
$$
 |e|\le C(1+s^{\alpha-1}+s^{-1}L(s)^{-1-\beta_1}),
 \qquad |V_1|\le Cs^2 |dZ|.
$$
This uses bounded $L(|U-\zeta|)-L(s)$, the angular Hessian bound, and the extra logarithmic decay when the radial weight is differentiated.

Extend $Z$ and the nondifferentiated source oddly across the boundary. Extend the first and second columns of $V_1$ oddly and evenly, respectively. The equation on a full ball follows by using the odd part of a test, which has zero trace. For $\theta_2<0$ write $\widehat g(\theta)=-g(\theta_1,-\theta_2)$ and use $\widehat g=g$ on the upper semicircle. The gradient estimate by the logarithmic potential used in the [interior test](./R940-one-slack-jet-in-one-tangent-graph-suffices-for-a-logarithmically-weighted-harmonic-disk-minimum.md#accumulation-of-the-first-harmonic-of-the-adjoint-source) only needs bounded angular sources. Explicitly, after cutting off the data near zero the harmonic remainder has bounded gradient. For $|x|<r$ the portion $|y|\le2r$ of the scalar source contributes at most $C(1+|\log|x/r||)$ to the gradient by convolution of the two inverse radii. The outer $e$ gives a bounded gradient by integration in $ds$. For the main outer term replace the gradient kernel by $\theta/(2\pi s)$ with error bounded by $Cr\int_{2r}^a s^{-2}ds$. For the inner divergence term the rescaled gradient $L^2$ norm is bounded by $Cr\|dZ\|_2$ by the Fourier multiplier bound one, and the outer gradient is bounded by $C\int|dZ|$ on the cutoff disk. Thus in rescaled $L^2$ on the upper half unit ball,
$$
 \frac{dZ(r\,\cdot)}{T(r)}
 \longrightarrow \frac{d_{j_0}}{1-\beta_{j_0}}D,\qquad
 D=\frac1{2\pi}\int_{S^1}\widehat g(\theta)\otimes\theta\,d\theta
   =v\otimes e_2,\qquad
 v=\frac1{\pi}\int_{\theta_2>0}g(\theta)\theta_2\,d\theta .
$$
Here $d\theta$ denotes angular length. In particular
$$
 \zeta\cdot v=\frac1\pi\int_{\theta_2>0}
             \frac{(A\theta)_2^2}{|A\theta|^3}\theta_2\,d\theta>0
$$
because $A$ is invertible. Since $A^Tv\ne0$, the trace-free symmetric part of $(A^Tv)\otimes e_2$ is nonzero. Consequently $S(r\,\cdot)/T(r)$, also with the integration density and raised indices included, converges in $L^2$ to the nonzero constant traceless matrix
$$
 S_*=\frac{2d_{j_0}}{1-\beta_{j_0}}\operatorname{sym}(A^TD)^\circ .
$$
It has a negative eigenvalue. At the opposite mark use the rotated spatial coordinates. For clarity, odd monomials have zero integrals but their residuals can still contain the added area term. Keep only the even part of the polynomial weights in the variation calculation. For half-turn preserving variations the odd polynomial integrals vanish identically on the entire class, including for the three energy measures. Equivalently replace every odd $Q_j$ by zero at the outset. The same leading matrix holds at the opposite patch by symmetry of the singular tests.

## Descent and time localization

Choose $\psi_0$ smooth compactly supported inside the open upper half unit ball with $\int S_*(d\psi_0,d\psi_0)<0$. A nonzero cutoff times $\sin(k\xi\cdot y)/k$ works for sufficiently large $k$ in a negative direction $\xi$, by averaging. Perturb the graph by
$$
 f_\pm(y)=f(y)\pm a r^2\psi_0(y/r)
$$
in the two rotated patches. Here $a>0$ is any sufficiently small fixed amplitude. These perturbations have uniformly small spatial $C^2$ size, preserve every waist jet and have metric changes of order $r^2$ because $\nabla f=O(r)$. The two metric changes sum exactly to $2a^2r^2\,d\psi_0(y/r)^{\otimes2}$ with derivatives evaluated in the test variable. Divide the sum of the two changes of $J$ by $r^4T(r)$. Its limit is $2a^2\int S_*(d\psi_0,d\psi_0)<0$, the factor two counting the two locations. Hence one of the changes is strictly negative for sufficiently small $r$.

If $\mathcal J>0$, select a single index $i$ at which $J(\tau_i)>0$ and use the preceding spatial choice at that time. For each sufficiently small neighborhood of $\tau_i$ avoiding zero, continue the graph perturbation using the continuously moving frames and multiply its amplitude by a continuous time cutoff equal to one at $\tau_i$, between zero and one elsewhere and supported in the neighborhood. This is a continuous family in spatial $C^2$, and leaves the entire initial metric and all comparison measures unchanged. For fixed small $r$ the other perturbed values of $J$ are uniformly bounded, by uniform equivalence of the metrics, bounded tests and comparison with the old harmonic functions in the energy principle. As the neighborhoods shrink, dominated convergence of the weighted sum gives a strictly negative limiting change, namely $2^{-i}$ times the change at $\tau_i$. In particular at least one admissible perturbation decreases $\mathcal J$. No bound on the speed in time was used.

## Returning to the closed material sphere

At zero, on the initial upper disk take $F_t=X_t\circ U_t^{-1}\circ U_0$. The marked boundary values match and the pullback metric is $h_0$ exactly. On the lower disk use reflection of the upper formula, also reflecting the initial material point. Here is the second-order check at the seam. The isometry between the initial and current upper surfaces sends the inward unit conormal to the inward unit conormal and maps the tangent to the marked tangent. Reflection therefore matches its first differential on the double. In spatial $C^2$ charts on the doubles the metrics are $C^1$. In either half the coordinates $Y$ of the isometry satisfy
$$
 \partial_{ij} Y^k=\Gamma^l_{ij}(h_0)\partial_lY^k
    -\Gamma^k_{ab}(h_t)(Y)\partial_iY^a\partial_jY^b .
$$
This follows by differentiating the isometry identities and solving with the invertible first differential. Both one-sided second derivatives have the same continuous boundary value by the formula. Hence the glued family is $C^2$ with continuous dependence in spatial $C^2$ by continuity on the halves, using compactness and invertibility for the inverse charts.

For the five-mode marking $\phi=\psi+\pi t/2$, assume the closed images are embedded, centrally symmetric, horizontally mirrored with precisely the marked waist at height zero, and strictly saddle there. If $D_0\le2.982$ and the full family has reach at least $.1D_0$, the cited waist proof gives $\delta_{\rm mat}>.90403715>.3D_0$ and $\delta_{\rm E}>0$ at the final time. The construction preserves those images. This is a conditional implication. Neither compact attainment with the required variation freedom nor preservation of the tube by a minimizing sequence follows from the descent calculation. A zero cannot be inferred from the small size of the available improvements as $r$ tends to zero.
