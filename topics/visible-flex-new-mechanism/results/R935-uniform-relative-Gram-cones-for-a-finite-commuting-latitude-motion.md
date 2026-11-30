# R935. Uniform relative-Gram cones for a finite commuting latitude motion

The finite latitude motion in [R921](R921-circumferential-arclength-and-global-mixed-metric-correction.md) is an actual spatial change. Its angular Gram is unchanged at the corresponding raw angle, while its other two Grams depend on the radial rates. The following specialization makes a simultaneous, uniform bound on all three relative Grams a convex sufficient constraint. It uses the existing R921 motion and the usual two-by-two Schur complement; it does not assert a new normalization or a completed bridge.

The application is the current R935 broad-shoulder metric SHA 5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04. Its current physical state can be substituted without changing this target. The statement also allows the angular-independent shear of the R937 target. No physical acceptance, reach bound, or metric tolerance is inferred without evaluating the resulting actual surface.

## 1. Finite motion and the exact matrix

Let the prescribed metric on a full annulus be

$$
g=m(s)^2\,ds^2+D(s)^2(d\phi+c(s)\,ds)^2,\qquad m,D>0.
$$

For R935, $c=0$. Let $Z(s,\theta)$ be a periodic $C^2$ immersion with $Z_\theta\ne0$. Fix a point $P$ and a unit vector $k$, and write $Kv=k\times v$ and $Q(\beta)=\exp(\beta K)$. Consider

$$
X(s,\phi)=P+Q(\beta(s))[Z(s,\phi+\psi(s))-P]+a(s)k.             \tag{1}
$$

The translation is parallel to the fixed rotation axis, so $Qk=k$. This commuting choice is what removes the integrated values of $a$ and $\beta$ from the metric conditions. It is a restriction on a correction family, not a restriction on all possible embeddings.

At raw angle $\theta=\phi+\psi(s)$ set

$$
\sigma={|Z_\theta|\over D},\quad T={Z_\theta\over|Z_\theta|},
$$

$$
u={Z_s+(\psi'-c)Z_\theta+\beta'K(Z-P)+a'k\over m},\quad
\xi=T\cdot u,\quad u_\perp=u-\xi T.                            \tag{2}
$$

The $g$-orthonormal coordinate directions are
$m^{-1}(\partial_s-c\partial_\phi)$ and $D^{-1}\partial_\phi$.
Consequently the actual relative Gram matrix is exactly

$$
H=
\begin{pmatrix}
 |u|^2&\sigma\xi\\
 \sigma\xi&\sigma^2
\end{pmatrix}.                                                \tag{3}
$$

In particular the angular Gram at this raw angle is fixed for every correction (1). At each fixed $(s,\theta)$, $u$ is affine in the three rates $(\beta',a',\psi')$. The full-angle quantifier removes the angle shift: as $\phi$ runs around the entire circle, so does $\theta$. This invariance is not an assertion that a finite material-angle grid is preserved by $\psi$.

## 2. Exact two-sided inequalities and a convex inner constraint

Fix $0<\eta<1$, and abbreviate

$$
A=1-\eta,\qquad B=1+\eta.
$$

First suppose $A<\sigma^2<B$. The desired relative bound is

$$
A I\preceq H\preceq B I.                                      \tag{4}
$$

Applying the Schur complement to $H-AI$ and $BI-H$ shows that (4) is equivalent to both

$$
|u_\perp|^2-{A\over \sigma^2-A}\xi^2\ge A,                      \tag{5}
$$

$$
|u_\perp|^2+{B\over B-\sigma^2}\xi^2\le B.                      \tag{6}
$$

The equivalence follows directly by inserting $|u|^2=|u_\perp|^2+\xi^2$ into the two scalar Schur complements; no derivative or small-displacement approximation is used.

Choose a fixed unit vector $n(s,\theta)\perp T(s,\theta)$. A sufficient replacement for (5) is

$$
\left\|\left(\sqrt A,\sqrt{A/(\sigma^2-A)}\,\xi\right)\right\|
\le n\cdot u.                                                 \tag{7}
$$

Indeed (7) implies $n\cdot u\ge0$, and
$|u_\perp|\ge n\cdot u$ gives (5). Equation (6) is the convex constraint

$$
\left\|\left(u_\perp,\sqrt{B/(B-\sigma^2)}\,\xi\right)\right\|
\le \sqrt B.                                                  \tag{8}
$$

Thus (7) and (8) are two second-order cone constraints in the three rates. Their intersection over all $(s,\theta)$ is convex. Any linear representation of the rate fields, with linear boundary conditions, preserves convexity.

The orientation $n$ may be chosen from a reference value
$n=u_{\perp,*}/|u_{\perp,*}|$ wherever $u_{\perp,*}\ne0$.
At that reference value, (7) is equivalent to (5); there is no loss in this lower constraint at the reference itself. Away from it, (7) is generally a strict sufficient condition. Changing $n$ after an accepted correction is allowed, but it defines a new convex subproblem. Infeasibility for one choice of $n$, one axis, or one finite rate space does not exclude an embedding or even another motion (1).

If $\sigma^2$ lies outside $[A,B]$ at any angle, (4) is impossible for this angular-Gram-preserving correction family. This follows just by testing (4) on the second coordinate vector. The raw spatial curve or its angular speed must then be changed, or a larger trial $\eta$ used. It is not permissible to remove this failure by dropping the angular Gram.

At either endpoint $\sigma^2=A$ or $\sigma^2=B$, positive semidefiniteness of the corresponding matrix with zero bottom-right entry forces $\xi=0$. The remaining exact condition is $A\le |u_\perp|^2\le B$. The sufficient convex version is $\xi=0$, $\sqrt A\le n\cdot u$, and $|u_\perp|\le\sqrt B$.

When $\sigma=1$, (5) and (6) reduce to

$$
|u_\perp|^2-{1-\eta\over\eta}\xi^2\ge1-\eta,\qquad
|u_\perp|^2+{1+\eta\over\eta}\xi^2\le1+\eta.                    \tag{9}
$$

Exact angular normalization is therefore useful but is not assumed in (2)–(8). A finite positive clock with a measured angular error must use its actual $\sigma$.

## 3. True hard collars and finite changes

Suppose the rates are $C^1$ and vanish on fixed open collars of both ends. Normalize $\beta=a=\psi=0$ on the left collar, and impose

$$
\int\beta'\,ds=0,\qquad \int a'\,ds=0,\qquad
\int\psi'\,ds=2\pi j,\qquad j\in\mathbb Z.                     \tag{10}
$$

Then on the right collar $\beta=a=0$ and $\psi=2\pi j$, so (1) equals $Z$ there as a full $C^2$ germ. On the left it also equals $Z$. No endpoint-only matching is substituted for these open identities. For each fixed integer $j$, (10) is an affine constraint on the rates and is compatible with the convex constraints above.

Scaling all three rates from zero preserves (10) only when $j=0$. In a nonzero winding class, a convex interpolation of two rate fields satisfying the same (10) preserves the endpoints, but scaling a single field toward zero generally does not. Moreover a line search between cone-feasible rate fields stays cone-feasible because the constraints are convex. Interpolation from a reference outside the cones carries no such guarantee. All resulting surfaces still require their other geometric conditions to be checked.

For clarity, the full actual six jets used in such a check follow from (1). Put $W=Z-P$, with every $Z$ jet evaluated at $(s,\phi+\psi(s))$. Then

$$
X_\phi=QZ_\theta,\qquad X_{\phi\phi}=QZ_{\theta\theta},
$$

$$
X_s=Q[Z_s+\psi'Z_\theta+\beta'KW]+a'k,
$$

$$
X_{s\phi}=Q[Z_{s\theta}+\psi'Z_{\theta\theta}+\beta'KZ_\theta],
$$

$$
\begin{split}
X_{ss}=Q[&
 Z_{ss}+2\psi'Z_{s\theta}+(\psi')^2Z_{\theta\theta}
 +\psi''Z_\theta\\
 &+2\beta'K(Z_s+\psi'Z_\theta)
 +\beta''KW+(\beta')^2K^2W]+a''k .
\end{split}                                                   \tag{11}
$$

In particular the rates' derivatives affect curvature even though (3) only uses the rates themselves. Controlling (3) does not control (11), reach, or collisions.

## 4. Use on the actual continuation

The circumference operation and its $C^2$ justification are already in [R921](R921-circumferential-arclength-and-global-mixed-metric-correction.md) and [the C² supplement](R938-C2-circumference-normalization-and-dense-raw-angular-fields.md). They can supply a new raw field $Z$ before (1). Normalization changes the physical surface unless it was already normalized; those changes must be counted and tested.

For a particular current $Z$, the uniform version of (7)–(8), the true boundary conditions, and (11) are concrete sufficient tests. A finite set of cone rows proves only that finite set. Newly shifted material grids, additional angular and radial points, curvature peaks, ordered normal-ball pairs, and the whole-image displacement must be evaluated on the same resulting $X$. A certified full-angle enclosure can replace an angular grid where available. Neither finite cone feasibility nor a lower sampled objective proves the topic's all-time completion criteria.

The current broad-shoulder target is retained throughout this operation. R935's actual accepted sequence, its free ungripped waist, and its independently measured failures remain those recorded in the associated run notes. This lemma adds a simultaneous metric correction option; it does not turn those failures into a qualified family.


## 5. A true angular clock allows metric rows at moving raw angles

This observation applies to a genuine single angular map, including a finite positive clock. It does not replace two different maps in a blend by an invented common inverse.

Let $\widetilde X_q(s,\theta)$ be the raw physical field, possibly after actual circumferential dilation, and let

$$
p=P_q(s,\theta),\qquad P_q(s,\theta+2\pi)=P_q(s,\theta)+2\pi,
\qquad P_{q,\theta}>0 .
$$

Here $q$ denotes spatial controls. Define the actual material field
$Y_q(s,p)=\widetilde X_q(s,\Theta_q(s,p))$ using the genuine inverse. At the corresponding material point $p=P_q(s,\theta)$, the two $g$-orthonormal image columns are exactly

$$
U={\widetilde X_s-b\,\widetilde X_\theta\over m},
\qquad
V={\widetilde X_\theta\over D P_\theta},
\qquad
b={P_s+c\over P_\theta}.                                    \tag{12}
$$

Indeed $\Theta_p=1/P_\theta$ and $\Theta_s=-P_s/P_\theta$; subtracting $cY_p$ from $Y_s$ gives (12). In particular all three relative Grams are the entries of

$$
\mathcal H_q(s,\theta)=
\begin{pmatrix}U\cdot U&U\cdot V\\U\cdot V&V\cdot V\end{pmatrix}.
$$

Because the fixed target $m,D,c$ does not depend on angle, for every $s$ and $q$ one has the exact equality

$$
\sup_p\|g^{-1/2}(Y_q^*e-g)g^{-1/2}\|
=\sup_\theta\|\mathcal H_q(s,\theta)-I\|,                       \tag{13}
$$

where the left expression is read in the same $g$-orthonormal frame. Thus a full-angle constraint can be imposed at raw angles. The raw angle labels are held fixed while the corresponding material sample points move with $q$.

For a variation at fixed $(s,\theta)$, the fixed target has zero variation and

$$
\delta b={\delta P_s\over P_\theta}
          -{P_s+c\over P_\theta^2}\delta P_\theta,
$$

$$
\delta U={\delta\widetilde X_s-b\,\delta\widetilde X_\theta
                       -(\delta b)\widetilde X_\theta\over m},
$$

$$
\delta V={\delta\widetilde X_\theta
              -(\delta P_\theta/P_\theta)\widetilde X_\theta
               \over D P_\theta}.                           \tag{14}
$$

Consequently

$$
\delta\mathcal H_{11}=2U\cdot\delta U,\quad
\delta\mathcal H_{12}=V\cdot\delta U+U\cdot\delta V,\quad
\delta\mathcal H_{22}=2V\cdot\delta V.                          \tag{15}
$$

These formulas differentiate the actual clock and physical field. They require no inverse-clock derivative for the fitting rows. They must not be labelled as the derivatives at fixed material angle. When that latter derivative is required, the chain rule gives instead

$$
\delta\widehat{\mathcal H}(s,p)
=\delta\mathcal H(s,\Theta)
 -{\delta P(s,\Theta)\over P_\theta(s,\Theta)}
                  \mathcal H_\theta(s,\Theta).               \tag{16}
$$

Equations (13)–(15) supply a different, legitimate full-angle constraint parametrization. They do not justify omitting the second term from (16). Likewise, the norm maximum can have multiple maximizers; no differentiability of a supremum is being assumed.

At finite resolution, a fixed raw-angle fitting grid and a fixed material-angle checking grid are different grids. The latter must still use the actual inverse, and full coverage or refinement remains necessary. The same point distinction applies to curvature rows: curvature of a raw physical field may be evaluated at a moving material point, but all quantities must belong to that actual field. A transition that blends independently registered physical fields is evaluated with its full two fields and their derivatives. Only where a single positive clock defines the whole field may (12) be used directly.
