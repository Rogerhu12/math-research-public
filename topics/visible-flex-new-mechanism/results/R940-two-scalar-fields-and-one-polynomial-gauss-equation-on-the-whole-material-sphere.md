# Two scalar fields and one polynomial Gauss equation on the whole material sphere

**Proved.** In the three-reflection class there is a design of the **closed** sphere with one time-independent scalar field $f>0$ and a scalar movie $H$. For each time the three second-form entries are recovered on the entire sphere by diagonal scalar harmonic inversions. There are no remaining Codazzi, waist period, polar regularity or force moment conditions. One scalar Gauss equation is necessary and sufficient for an immersion in the specified metric with that mean curvature. At any finite spatial polynomial degree all these operations up to the final scalar test are finite polynomial calculations. This also gives a spatial formulation without dividing by a principal curvature, valid across every parabolic locus.

The existence of fields giving the required embedded motion is open. The formulation below has a sufficient test for the geometric conditions using the recovered fields. Symmetry and the choice of a conformal material model here are part of the construction.

## Solving the other two equations exactly

Let $\gamma$ be the unit round metric. All derivatives, contractions, area elements, stars and harmonic degrees used in the scalar formulas refer to $\gamma$, with $\Delta=\operatorname{div}\nabla$ nonpositive. Use smooth functions $f(p)>0$, $H(p,t)$ even separately in all three Cartesian coordinates of $p\in S^2$. Assume continuity in time in each smooth norm used. We seek $g=f\gamma$ and the signed second form $\mathrm{II}=H g+B$ with $B$ trace free. Take the sign convention $dn=S$, $\mathrm{II}=gS$. The Codazzi equations in dimension two are equivalent to
$$
                       \operatorname{div}_\gamma B=f\,dH=\omega. \tag{1}
$$
Indeed contraction of Codazzi gives $\operatorname{div}_g\mathrm{II}=d(2H)$, and the contraction loses no equations since the two skew derivative indices have just one independent pair. The connection correction under $g=e^{2u}\gamma$ is $\delta^k_i u_j+\delta^k_j u_i-\gamma_{ij}u^k$. In the divergence of a trace-free symmetric two-tensor these terms cancel, leaving the factor $f^{-1}$.

Put $P=\operatorname{div}\omega$, $Q=-\operatorname{div}(*\omega)$ where the star rotates one-forms by a positive quarter turn. Each has zero integral. The first is even under each coordinate reflection. The second is odd under each, since a reflection reverses the orientation. Neither can have a degree-one component. Solve
$$
 \Delta(\Delta+2)u=2P,\qquad \Delta(\Delta+2)v=2Q \tag{2}
$$
with degrees zero and one set to zero. Equivalently divide twice the source coefficient of degree $j\ge2$ by $j(j+1)(j(j+1)-2)$. With symmetrization by averaging the two orders, set
$$
 B=\nabla^2u-\tfrac12\Delta u\,\gamma+
                 \operatorname{sym}\nabla(*dv). \tag{3}
$$
The second term involving $v$ has zero trace by skew symmetry. Both parts of $B$ are invariant tensors. The divergence of (3) is
$$
 \tfrac12d(\Delta+2)u+\tfrac12*d(\Delta+2)v.
$$
For the Hessian this is the commutator with round Ricci curvature one. For the last part commute the derivative in the transposed term, using $\operatorname{div}(*dv)=0$, and use parallelism of the star in the rough Laplacian of $*dv$. The two resulting Ricci terms give the factor 2. Thus the difference from $\omega$ has both divergence and exterior derivative zero by (2). It is exact on the simply connected sphere and its potential is harmonic, hence constant.

Uniqueness also follows directly. A trace-free divergence-free tensor satisfies Codazzi. Applying a divergence to $\nabla_i B_{jk}=\nabla_j B_{ik}$ and commuting on the unit sphere gives $\nabla^i\nabla_i B_{jk}=2B_{jk}-\gamma_{jk}\operatorname{tr}B=2B_{jk}$. Integrating against $B$ gives zero tensor. All harmonic formulas here converge smoothly for smooth data. For example repeated application of $\Delta$ gives decay of each degree projection in $L^2$ faster than any inverse power. Point evaluation of a degree $j$ projection costs at most $\sqrt{(2j+1)/(4\pi)}$ times its norm, since the diagonal of the orthogonal projector is rotationally invariant and integrates to $2j+1$. Each rotational derivative commutes with the Laplacian and costs at most $\sqrt{j(j+1)}$ in $L^2$ by the gradient identity. Such derivatives span all tangent directions locally. This gives the asserted spatial convergence uniformly for a compact smooth time family.

## The common scalar test and position recovery

The sole remaining equality is
$$
 \mathcal P(f,H)=2 f^3 H^2-f |B|_\gamma^2-2 f^2+f\Delta f-|df|_\gamma^2=0. \tag{4}
$$
Indeed $\det S=H^2-|B|_\gamma^2/(2 f^2)$ and $K_g=(1-\frac12\Delta\log f)/f$. Thus (4) is $2 f^3(\det S-K_g)$. The latter curvature formula follows from the connection correction used in (1), or in an isothermal chart $\gamma=e^{2v}|dx|^2$ by applying $-e^{-2v}\Delta_{\rm flat}v$ with $v$ replaced by $v+\frac12\log f$.

For a direct reconstruction equip $E=TS^2\oplus\mathbb R$ with $g\oplus1$ and connection
$$
 \mathcal D_X(Y,b)=(\nabla^g_XY+b S X,\ Xb-\mathrm{II}(X,Y)).
$$
It preserves the metric by symmetry. Expanding the commutator gives zero normal-tangent blocks by (1). The tangent curvature block on a vector $Z$ is
$$
 (K_g-\det S)(g(Y,Z)X-g(X,Z)Y).
$$
If (4) holds, identify one fiber isometrically with $\mathbb R^3$ and transport this identification to give a parallel $\Psi:E\to\mathbb R^3$. Path independence follows by differentiating parallel transport along a homotopy with fixed endpoints. The transverse derivative solves the same transport equation with zero initial data because the curvature vanishes. The sphere is simply connected. Now $\alpha(X)=\Psi(X,0)$ is closed by absence of torsion and symmetry of $\mathrm{II}$. Integrating it gives the required position with normal $\Psi(0,1)$. This is a global immersion and is unique up to a rigid placement for the prescribed normal convention. Local smooth families of paths from a fixed point give continuity into $C^2$ in time by ordinary differential equations. Neither a separate shooting equation at a pole nor nonvanishing Gaussian curvature enters.

## Finite representation

If $f$ and $H$ are restrictions of polynomials of degrees at most $d,e$, (2) needs harmonics of degree at most $d+e$. For $P$ use $P=f\Delta H+df\cdot dH$, with the spherical gradient the Euclidean one projected perpendicular to $p$. The expression for $Q$ is, up to the orientation sign, $p\cdot(\nabla f\times\nabla H)$ with Euclidean derivatives. The Euclidean polynomial restrictions decompose into harmonics up to their degree by successively subtracting multiples of $|p|^2$. Formula (3) also uses only polynomial operations. For an ambient polynomial $u$, the intrinsic Hessian on tangent vectors is the restriction of its Euclidean Hessian minus $(p\cdot\nabla u)\gamma$. Rotation on tangent vectors uses $p\times{}$. Thus (4) is a polynomial on the sphere, with every product taken before any truncation. If the coefficients of $H$ use a finite time basis, $B$ uses those same time functions and (4) involves at most their pair products and constants. This last observation is for computing residuals. No assumption of an exact finite temporal polynomial is needed.

## Putting the marked waist and tube tests in this construction

Here is one sufficient set of targets for (4) on this particular problem. Require $f=C^2$ on the equator for $C=1.0477$ and prescribe the [moving waist turn functions](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) by the single linear trace in $H$ at fixed $f$,
$$
              H+B_{\phi\phi}/C^2=q_t(\phi)/C\qquad(\text{equator}). \tag{5}
$$
In this formula the equator is $(\cos\phi,\sin\phi,0)$. The reflection fixing it makes it a geodesic and makes the mixed entry of $B$ vanish there. By the frame equations the unit conormal to this material curve in the surface is constant in space along the curve, since the geodesic curvature and mixed second form vanish. Choose it as $e_3$ directed into the upper cap. The normal and tangent turn in the horizontal plane with the prescribed positive rate. Thus up to one placement the exact section curve at those material labels is $O_t$. In particular the coordinate symmetries act by the corresponding spatial reflections. To see this, apply uniqueness with the reflected data and check the Euclidean placement on this curve and its conormal. The two in-plane reflections act on the curve by the known line symmetries, and the third fixes it pointwise and reverses its conormal.

On the upper disk require that the height increase strictly in the differential sense along the meridians from equator to pole away from the pole. Require
$$
 |H|+\frac{|B|_\gamma}{\sqrt{2} f}\le 1/R,\qquad
 X_{\rm hor}\cdot n_{\rm hor}\ge R|n_{\rm hor}|^2,\qquad R=.29869
$$
and at time zero $|X|\le 1.49345$. The first is the full principal curvature test. There are only the two height-critical points and they are on the axis by the reflections. At the upper pole the normal is $+e_3$ since the meridional conormal has positive vertical component before the pole and the projected tangents to the latitude circles keep winding one. More explicitly the unit latitude tangent never projects to zero, starting with winding one. On small circles at a smooth upper pole the projected orientation is determined by the horizontal derivative at that pole. The ordered pair (longitude, increasing latitude) uses the same normal as at the waist. Hence its sign is positive. The height gap is at least $2R$ by the gradient argument in the [radial criterion](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md). The [cylinder test](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) therefore gives the full reach and embedding. The equatorial opposite pair gives marked difference above $.897$ at the end and the same strict threshold relative to $.3D_0$ for all sufficiently late times. As in the radial criterion, the horizontal section varies strictly there and there are only finitely many congruent placements of the initial image with the three reflections. This gives simultaneous unmarked separation for all but finitely many of those times.

These targets preserve the material labels of the large marked example. They may be restrictive since the conformal longitude has been fixed to be proportional to waist arclength. Equations (1)–(4) work unchanged with variable positive equatorial $f$, using $ds=\sqrt f\,d\phi$ and $H+B_{\phi\phi}/f$ for the curvature in the waist test. The reduction does not presume that a solver attaining any particular tolerance already exists.
