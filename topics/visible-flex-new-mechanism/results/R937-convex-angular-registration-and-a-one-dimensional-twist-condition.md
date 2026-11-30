# Convex angular registration and a scalar twist test on a fixed spatial annulus

This result continues [the global closed-form criterion](R937-a-global-closed-form-test-for-angular-registration-and-physical-shape-correction.md). The physical annulus is fixed during this operation. It has a regular $C^2$ immersion $X(t,\theta)$, positive $v=|X_\theta|$ and $\mu=(E-F^2/G)^{1/2}$, where $E=|X_t|^2$, $F=X_t\cdot X_\theta$, $G=v^2$. The fixed target is
$$
g=m(t)^2dt^2+D(t)^2(d\alpha+c(t)\,dt)^2,\qquad m,D>0.
$$
A registration is $P(t,\theta)=(t,p(t,\theta))$, with $p_\theta>0$, $p(t,\theta+2\pi)=p(t,\theta)+2\pi$, and the prescribed identity on both hard open collars. A lift can differ by $2\pi n$ between the two collars. Fix that integer before using the convex formulation.

The required relative tensor bound is
$$
(1-\eta)P^*g\le X^*e\le(1+\eta)P^*g,\qquad 0<\eta<1.
$$
All statements below concern the full tensor, not its separate diagonal entries.

## 1. The entire angular-potential feasibility problem is convex

Use the orthonormal coframe of the actual physical metric
$$
a_0=\mu\,dt,\qquad b_0=v\,d\theta+(F/v)\,dt .
$$
Put
$$
k={m\over\mu},\quad
\xi={D\over\mu}\left(p_t+c-{F\over G}p_\theta\right),\quad
\zeta={D\over v}p_\theta,\quad
A={1\over1+\eta},\quad B={1\over1-\eta}.
$$
The matrix of $P^*g$ in this coframe is
$$
Q=\begin{pmatrix}k^2+\xi^2&\xi\zeta\\
                  \xi\zeta&\zeta^2\end{pmatrix}.
$$
The tensor bound is exactly $AI\le Q\le BI$.

Minimizing both quadratic forms among vectors with $dt=1$ first gives the necessary condition $A\le k^2\le B$, independently of the registration. At points with $A<k^2<B$, the complete remaining condition is exactly
$$
\zeta\ \ge\
 \sqrt{A+{A\xi^2\over k^2-A}},
\qquad
\zeta^2+{B\xi^2\over B-k^2}\le B.                 \tag{1}
$$
Indeed,
$$
\det(Q-AI)=(k^2-A)(\zeta^2-A)-A\xi^2,\qquad
\det(BI-Q)=(B-k^2)(B-\zeta^2)-B\xi^2.
$$
Together with positive $\zeta$, these inequalities give both diagonal inequalities as well. Conversely both positive-semidefinite conditions give the displayed determinants and (1). If $k^2=A$ or $k^2=B$, use the exact limiting conditions $\xi=0$ and $\sqrt A\le\zeta\le\sqrt B$. If $k^2$ lies outside $[A,B]$, this spatial annulus admits no registration of the specified radial foliation at this tolerance.

For a fixed spatial surface and a fixed $\eta$, both $\xi$ and $\zeta$ are affine functions of the two derivatives of $p$. The first set in (1) is a Lorentz-cone epigraph; the second is an ellipsoid. Thus all the pointwise constraints are convex in the angular potential. The periodic-lift and hard-collar conditions are affine. Their intersection is a convex feasibility problem for each fixed integer $n$. The union over different integers need not be convex. Positivity of $\zeta$ ensures positive angular speed; the period then gives a degree-one global diffeomorphism on every latitude.

This formulation uses one common potential, so the two derivatives automatically have the required curl and periods. Choosing independent pointwise values of $(\xi,\zeta)$ would lose that condition. A finite basis for $p$ gives affine maps from its coefficients into each cone. Tests only at finitely many labels give only sampled feasibility. A whole-annulus claim still requires a continuous bound for the actual potential and actual surface. Bisection in the proposed tolerance is legitimate because the original tensor feasibility sets are nested as $\eta$ increases. A single infeasible finite basis does not exclude all potentials; a certified necessary Schur failure does.

At exact tolerance zero the formula reduces to $k=1$, $\xi=0$, $\zeta=1$. Consequently
$$
dp=\left({F\over Dv}-c\right)dt+{v\over D}\,d\theta .
$$
Closedness, the angular period and the two collar origins are then precisely the preceding global criterion.

## 2. An explicit normalized-arclength candidate leaves only one scalar function

Let
$$
L(t)=\int_0^{2\pi}v(t,u)\,du,\qquad
\sigma(t)={L(t)\over2\pi D(t)},\qquad
S(t,\theta)={2\pi\over L(t)}\int_0^\theta v(t,u)\,du .
$$
Consider the subclass $p=S+\gamma(t)$. This is an explicit positive angular map before the choice of $\gamma$. Write
$$
q={\mu\over m},\qquad
C={F\over mv}-{\sigma D\over m}(S_t+c),\qquad
b={\sigma D\over m}>0,\qquad e=C-b\gamma'.
$$
In the target orthonormal coframe $(m\,dt,D(d\alpha+c\,dt))$, the actual re-registered metric is exactly
$$
M=\begin{pmatrix}q^2+e^2&e\sigma\\e\sigma&\sigma^2\end{pmatrix}.       \tag{2}
$$
To verify this, substitute $d\theta=(d\alpha-p_tdt)/p_\theta$ into
$X^*e=\mu^2dt^2+v^2(d\theta+(F/G)dt)^2$ and use
$p_\theta=v/(\sigma D)$. No small-strain linearization is used.

Put $a=1-\eta$, $b_+=1+\eta$. At each point, the three-component condition $aI\le M\le b_+I$ is equivalent to
$$
a\le q^2,\sigma^2\le b_+,\qquad |e|\le R,
$$
where
$$
R=\min\left\{
\sqrt{{(q^2-a)(\sigma^2-a)\over a}},
\sqrt{{(b_+-q^2)(b_+-\sigma^2)\over b_+}}
\right\}.                                                        \tag{3}
$$
The proof is the same determinant calculation: the two determinants are
$(q^2-a)(\sigma^2-a)-ae^2$ and
$(b_+-q^2)(b_+-\sigma^2)-b_+e^2$.
The endpoints with a zero factor force $e=0$, and the diagonal inequalities then remain valid.

Every angle at a fixed latitude therefore imposes an interval for the *same* scalar $\gamma'(t)$. Define
$$
\ell(t)=\sup_\theta{C-R\over b},\qquad
u(t)=\inf_\theta{C+R\over b}.
$$
The normalized-arclength subclass satisfies the desired full tensor estimate precisely when a sufficiently regular $\gamma$ has
$$
\ell(t)\le\gamma'(t)\le u(t)
$$
everywhere, vanishes in derivative on the two hard collars, and has the prescribed lifted endpoint difference $2\pi n$. Here the scalar band conditions in (3) must also hold. An empty interval excludes this subclass at that latitude. It does not exclude more general positive angular speeds from §1.

The remaining endpoint condition is a one-dimensional integral:
$\int\gamma'\,dt=2\pi n$. In particular the integral of $\ell$ cannot exceed this value and the integral of $u$ cannot be smaller, where the integrals omit the hard collars on which the derivative is fixed to zero. A useful sufficient version is as follows. Suppose the intervals have a strict continuous gap on the free closed band, zero is admissible near its endpoints, and $2\pi n$ lies strictly between their two integrals. Continuous lower and upper selections can be approximated from inside the intervals by $C^1$ functions that are zero on the collars. Their integrals remain on the two sides of $2\pi n$. A constant convex combination has exactly the required integral and is still inside every interval. Its antiderivative supplies the required $C^2$ twist.

The regularity of $S$ must be checked in the actual representation. For example $X\in C^3$ is sufficient for $S\in C^2$. For a general $C^2$ immersion only $S\in C^1$ follows automatically. In that case a construction with strict uniform tensor and positive-speed margins can first be approximated in $C^1$ by a $C^2$ periodic map, relative to the unchanged hard collars. The tensor is continuous in the first derivative of the registration, so a reserved margin preserves the intended tolerance. This argument is not available at an equality with no margin. In piecewise spline representations one may instead verify the mixed derivatives and the actual second-order traces of $S$ directly.

## 3. Use in the actual shape continuation

Sections 1 and 2 optimize material labels on one specified spatial annulus. All full-time images, fixed-frame image distances, diameters, and geometric normal-ball properties of that same shape stay unchanged. A failure of the physical reach of a retained shape cannot be repaired by solving either registration problem. A Schur failure excludes all angular registrations with this radial foliation, leaving true spatial changes or a change of radial foliation open.

The spatial update and its fixed target tensor must still be evaluated after every actual deformation. In particular the denser directed tests on the retained seventeen-step input are not replaced by its earlier two sparse-grid measurements. These formulas provide useful constraints and candidate registrations for the succeeding physical shapes; they assert no completed closed isometric family.
