# R2286. One common reference and a complex root test for the entire time continuum

**Theorem.** Let $P_t$ be a spatial $C^2$ continuous movie of immersions of a closed oriented material surface. Assume uniformly Lipschitz spatial second derivatives. Write $G_t=dP_t^T dP_t$ and let $B_t$ be the second form. Suppose there is an open material set $U$ with the following properties.

1. On $U$ the forms $B_t$ are definite throughout the time interval $I=[0,1]$. The positions there are continuous in spatial $C^5$ locally. In a local material frame, for every $p\in U$ the upper half-plane root $\zeta_t$ of
$$
 B_t((1,z),(1,z))=0
$$
traces a simple rectifiable arc as $t$ runs through $I$, with no repeated value. The condition is invariant under frame change by a real fractional linear map and, if needed, conjugation.
2. At each time every component of $K_t>0$ meets $U$ and admits elliptic continuation of equilibrium stresses from an open subset. For example, it suffices that spatial patches are analytic, with analytic continuations up to their regular seams, and the components can be traversed by successively crossing those seams, as detailed below.
3. At each time the zero-curvature set lies in a countable union of regular $C^1$ arcs and a set of zero length. On these arcs the tangent has nonzero second form at almost every point of the zero-curvature set for length measure.

Then for **every** continuous path of continuous symmetric tensors $H_t$ with $H_0=0$, there are physical movies $Y^\epsilon$ such that
$$
 G(Y^\epsilon_t)-G(Y^\epsilon_0)
   =G_t-G_0+\epsilon H_t+o(\epsilon),\qquad
 \|Y^\epsilon-P\|_{C(I;C^2)}=o(1).
$$
The metric estimate is uniform over space and time. Here the initial position can change. These are joint designs, with a **single** new physical reference for the entire time continuum in each design. Choosing $H_t=G_0-G_t$ strictly decreases every positive whole-movie maximum spectral error measured in the original reference norm for small $\epsilon$. For the new relative norm a further sufficient condition is that $U$ can be chosen to avoid the material projection of the old maximizers.

### Separate the cone for the entire interval

In the space of continuous spacetime symmetric tensors include all physical variations $J_{P_t}V_t$, with both signs. Add the following positive generators:

* The saddle covector squares of R2258 on spacetime subsets of $K_t<0$.
* On $U$ the common-phase tensors $a^2 r_t^2\ell^2$ of R2270, with $\ell=d\phi$, $v\in\ker\ell$, $r_t=B_0(v,v)/B_t(v,v)$ and $a$ a smooth compactly supported time-independent material amplitude.

Subtracting the value at time zero converts the last generators into the actual differences of R2270. The supports of the two types are disjoint. Only these generators and the linear subspaces are used.

Let $\sigma$ be a finite tensor measure nonpositive on this cone. Physical equilibrium holds in spacetime. In particular $B_t:\sigma=0$ by local normal variations, using spatial $C^1$ approximation. By disintegrating against the time marginal of its total variation, almost every time slice is a finite equilibrium stress. To see this, test by products of continuous time functions and a countable dense list of spatial $C^1$ fields and then extend by continuity. The saddle tests and the normal relation give negative semidefiniteness on $K_t<0$, by the two inequalities in R2357.

### The common weights determine an entire time measure on an elliptic patch

Disintegrate instead over material points with respect to the material marginal of $|\sigma|$. At almost every $p$ in an elliptic coordinate patch in $U$, write the resulting time measure as $S(t)\,d\nu(t)$, with $\nu$ positive and $S$ symmetric. Use linear phases with differential $\ell=(-z,1)$ for rational real $z$. Localizing by squares of amplitudes and dividing by the positive scalar $B_0((1,z),(1,z))^2$ gives
$$
 F(z)=\int_I\frac{z^2 S_{11}-2z S_{12}+S_{22}}
           {B_t((1,z),(1,z))^2}\,d\nu(t)\le0 .
$$
At a given such point the inequality extends to every real $z$ by continuity. Put $\zeta_t=u+iv$, $v>0$, $B_t((1,z),(1,z))=b((z-u)^2+v^2)$. The relation $B_t:S=0$ says $S_{22}=2uS_{12}-(u^2+v^2)S_{11}$. Hence, on the real line,
$$
 F(z)=\operatorname{Re}\int_I \frac{C(t)}{(z-\zeta_t)^2}\,d\nu(t),\qquad
 C(t)=b^{-2}\left(S_{11}+i\,\frac{S_{12}-uS_{11}}{v}\right).
$$
Compactness bounds $v$ and $|b|$ away from zero at this point. Each complex kernel integrates to zero on the full real line, by its primitive, and is absolutely integrable with a uniform bound. Thus $\int_{\mathbb R} F=0$ and $F$ vanishes everywhere.

Push $C\,d\nu$ to the root arc, and add its complex-conjugate reflected measure on the lower arc to obtain $\mu$. The analytic function $\int(z-\xi)^{-2}d\mu(\xi)$ vanishes on the real line. The complement of two disjoint simple compact arcs in opposite half-planes is connected. It vanishes on this complement by analytic continuation. Its primitive, the negative Cauchy transform, is constant there and tends to zero at infinity. The transform is locally integrable by Fubini, and the arcs have area zero by rectifiability. It is therefore zero as a distribution. Applying $\partial_{\bar z}$ and using $\partial_{\bar z}(1/z)=\pi\delta_0$ gives $\mu=0$. Restrict to the upper arc and use injectivity to obtain $C\,d\nu=0$. Both real entries in the formula for $C$ vanish, and then so does $S_{22}$. This proves $\sigma=0$ on $U\times I$ without choosing different wave energies at different times.

### Propagation and the parabolic set

For almost every time the spatial equilibrium stress now vanishes on $U$. In a local planar graph on a positive-curvature patch use the Airy potential $w$ of R2254. It satisfies the elliptic equation $\operatorname{cof}(D^2 z):D^2 w=0$ with graph height $z$. On analytic patches interior analytic elliptic regularity gives continuation of affine $w$, hence continuation of zero stress. At a regular seam inside $K>0$ use a common projection and subtract the affine function on the zero side. Continue the coefficients from the other side analytically through the seam. The equation still holds distributionally: the Hessian is a measure, vanishes on the zero side, and the continued coefficients agree on the seam itself by $C^2$ matching. Ellipticity persists on a smaller neighborhood. This proves the sufficient continuation test in hypothesis 2, including possible seam mass.

On each exceptional arc the normal-column argument of R2258 restricts a measure there to the tangent square. The contraction with $B_t$ then kills this part except on a length-null set. Such a set cannot carry equilibrium stress: in a chart both projections have length zero and each ambient flux column is the transverse derivative of a locally integrable potential, so the cylinder argument of R2258 applies to both. Thus the stress is nonpositive semidefinite everywhere as a measure, supported on the saddle set. Testing equilibrium with $P_t$ gives zero integral of its trace against $G_t$, forcing it to vanish. Hahn–Banach proves uniform density of the cone.

### Physical realization and the relative norm

For each fixed accuracy, approximate the desired spacetime tensor by a finite sum from the cone before taking differences. Realize the elliptic terms by the simultaneous construction of [R2270](R2270-simultaneous-physical-waves-using-a-common-material-phase-and-moving-normal-heights.md). Realize the saddle part by [R2258](R2258-uniform-physical-realization-of-the-nonnegative-wave-cone-on-overlapping-saddle-charts.md). The saddle realization must keep all its wave supports separate from the finite elliptic supports. In R2258 the disjoint boxes lie entirely in $K<0$, and the remaining physical linear fields only contribute $O(\epsilon^{3/2})$ metric cross terms. Take the successive accuracy tolerances and curvature costs to zero by a diagonal choice.

For saddle terms which are nonzero at the initial time, apply the proof of R2258 **without imposing the initial condition**: approximate the saddle tensor itself on the closed time interval, omit the zero initial approximant, and use compact relative supports at its endpoints. Its physical metric increment is then $\epsilon$ times that tensor up to the chosen uniform error, also at zero. Subtracting the zero-time increment afterwards is the required reference convention.

For clarity, for a fixed finite approximation $J V+Q+S$ to $H$ (common elliptic tensors $Q$, saddle tensors $S$), the *absolute* change of the metric takes the form
$$
 C_\epsilon+\epsilon H_t+E_{\epsilon,t}.
$$
Here $C_\epsilon=-2\epsilon^{3/4}W_0 B_0$ from R2270 is time independent, supported on a compact subset $U'$ of $U$ and uniformly $O(\epsilon^{3/4})$. Given any small fixed tolerance $\delta$, we may arrange $\sup_t\|E_{\epsilon,t}\|_{G_0}\le\delta\epsilon$ and any small fixed $C^2$ cost for all sufficiently small $\epsilon$. This uses density **without** time-constant fields, as proved above.

Let $m>0$ be the original maximum spectral error and choose $H_t=G_0-G_t$. Off $U'$ the new relative error is bounded by
$$
 \frac{(1-\epsilon)m+2\delta\epsilon}{1-\delta\epsilon}.
$$
Choose $\delta<m/(2(2+m))$. This gives a strict linear improvement. If $U$ avoids the material projection of the original maximizers, there is a strict gap on the fixed compact $U'$ over the entire interval. Uniform metric convergence preserves at least half that gap, regardless of the sign of the common oscillation. This proves the additional relative-norm assertion. One may also take a diagonal sequence by further shortening the range of $\epsilon$ at each stage for its own gap.

The root-arc and geometry tests have to be established for an actual movie. The result proves neither a uniform inverse bound nor iteration to the requested tolerance. It highlights the need for an all-time test of the material quadratic pencils on only a small open subset of each positive component. It does not count a change of initial position as a fixed-reference refinement.
