# An anisotropic linear flow gives a larger position and normal window on all 142 links

**Proved by a global tube criterion and interval arithmetic.** Take the unscaled physical surfaces $X_t$ of the [whole 142-piece motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), with outward normal $N_t$. At any time take a $C^2$ immersion $Y$ of a compact connected oriented closed surface with unit normal $M$. Suppose each point of $Y$ can be matched to an old point, at the same time, such that
$$
                 |Y-X_t|\le a=.0054,\qquad |M-N_t|\le q=.054.                 \tag{1}
$$
No continuity or injectivity of these matches is needed. For every $0<b\le .30$,
$$
       \sup_i |k_i(Y)|\le 1/b
       \quad\Longrightarrow\quad
       Y\text{ is embedded and }\operatorname{reach}(Y)\ge b.              \tag{2}
$$
This permits independent optimization of the marks and the initial diameter. The [107-millionths criterion](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) remains useful when only distances to the old images are known.

## A transversality criterion

Fix a positive symmetric $3\times3$ matrix $L$. For a closed connected oriented immersion $Y$ in three-space assume the curvature bound in (2) and
$$
                        M\cdot L(Y-bM)\ge0.                               \tag{3}
$$
Then (2) holds, and the material surface must be a sphere. Translate the origin first if desired.

Indeed, put $P_s=Y+sM$ for $|s|<b$. The tangent eigenvalues of the parallel map in the original tangent frame are $1\pm s k_i$, positive with either convention for the shape operator. Its normal is still $M$ and
$$
                M\cdot LP_s\ge (b+s)M\cdot LM>0 .
$$
Thus $P_s$ avoids zero and is transverse to the flow $p\mapsto \exp(\tau L)p$. This flow gives smooth coordinates $(\omega,\tau)$ on punctured space by writing every nonzero point uniquely as $\exp(\tau L)\omega$ with $|\omega|=1$. Indeed squared distance to the origin increases strictly along a trajectory from zero to infinity, with derivative $2p\cdot Lp>0$. Projection to $\omega$ has kernel precisely the line along $Lp$.

It follows that $\omega\circ P_s$ is a local diffeomorphism onto the unit sphere. The compact connected source covers the sphere, hence maps diffeomorphically onto it. At each fixed $\omega$ the inverse material point varies $C^1$ in $s$, by local inversion and uniqueness. Differentiate
$$
               P_s(p_s(\omega))=\exp(\tau_s(\omega)L)\omega
$$
and dot with $M(p_s(\omega))$. This gives $\partial_s\tau_s=1/(M\cdot LP_s)>0$. The parallels are therefore pairwise disjoint. In particular $Y$ is embedded, and every point of distance less than $b$ has a unique nearest point because a nearest point gives a normal representation in this strip. This proves (2).

A useful difference from a test that divides by a horizontal normal component is that the two poles participate in the same strict test as every other point. The Euclidean radial direction may even fail the transversality test.

## Transfer inequality

Use $L=\operatorname{diag}(1,1,.0491648)$ and $R=.30$. Below we verify for all the original $X=X_t$ and $N=N_t$ that
$$
 N\cdot L(X-RN)>a+q|L(X-2RN)|+Rq^2 .                                    \tag{4}
$$
With $u=M-N$ the exact expansion at any matched pair is
$$
 M\cdot L(Y-RM)=
 N\cdot L(X-RN)+u\cdot L(X-2RN)-R\,u\cdot Lu+M\cdot L(Y-X).
$$
Since $\|L\|=1$, (1) and (4) imply strict positivity, which persists upon replacing $R$ by $b\le R$. This proves (3). The check of (4) is on the original surfaces only, regardless of how the candidate positions are represented.

For candidates on the same material sphere, one may replace the normal bound by
$$
                 \|dY-dX_t\|_{g\to e}\le .999q,\qquad g=X_{71}^*e,
$$
in link units with orientations induced by the same material orientation. The least singular value of $dX_t$ is at least $\sqrt{1-.000106}$ by the original result. The segment of differentials stays regular, and the sine of the normal angle along it is bounded by $.999q/\sqrt{1-.000106}$, using $(dX_t)^TM=(dX_t-dY)^TM$ at its endpoint and similarly along the segment. Thus the angle is acute and the chord is at most $2\sin(\tfrac12\arcsin(.999q/\sqrt{1-.000106}))<q$, where $q\le .054$ suffices.

## A position-only version and the marks

For $.2986651\le b\le .30$ the following one-sided condition, together with the curvature hypothesis, suffices in place of (1).
$$
            \operatorname{dist}(Y(p),X_t)\le a_0=.0002174
            \qquad\text{for every }p .
$$
Indeed the signed distance $D$ to $X_t$ along a unit-speed geodesic of the new immersion has absolute value at most $a_0$ and second derivative of magnitude at most
$$
               C=\frac1{.298773-a_0}+\frac1{.2986651}<6.6977 .
$$
This follows as in the [original projection estimate](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md). The two-sided Taylor estimate gives $|\nabla_Y D|\le\sqrt{2a_0 C}$. Match to the nearest old point. The normal dot product never vanishes, so orient the immersion with positive dot product. Then
$$
 |M-N|\le 2\sin\left(\tfrac12\arcsin\sqrt{2a_0C}\right)<.053985<q.
$$
This proves (1) and consequently (2). The nearest projection of $Y$ onto $X_t$ is a diffeomorphism since it is locally invertible and covers the simply connected old sphere.

Consider a family on the original material sphere with the three original coordinate mirrors, continuous in spatial $C^2$, satisfying (1) and the curvature hypothesis with $b=.2986651$ at every time. It suffices for the marked conclusion to impose the additional position bound of .000107 only at the two endpoints, with the same material labels there. Indeed the initial diameter is below $2.986436+2(.000107)=2.986650$. For the original short axial pair the new initial and terminal half-chords differ in the increasing sense by more than
$$
                .8964855613-2(.000107)>.30008(2.986650)+.00001.
$$
Use the original initial radius and endpoint estimates in the linked projection proof. Continuity alone gives an interval of attainable values of this half-chord above its initial value plus $.30008D_0$. One can choose such a value outside the critical values of the radial function on the initial image. Indeed those critical values have measure zero, whereas axial endpoints are always critical by reflection symmetry. Each image has unique inversion center zero. Hence the selected image cannot be congruent to the first. At this common time $\delta_{\rm E}>0$ and $\delta_{\rm mat}>.30008D_0$ by the marked pair inequality. There is no requirement of monotonicity near the last link.

An alternative with one constant throughout uses only the one-sided condition with $.0002$ in place of $a_0$, and $b=.2986837$. The equivariant nearest projection is a diffeomorphism and sends each axial pair to its corresponding pair. The new initial diameter is below $2.986836$ and the marked half-chord increase exceeds $.8964855613-.0004>.300008(2.986836)$. The same argument gives simultaneous marked ratio above $.300008$ and positive unmarked distance.

## Interval verification of (4)

Use the [original position and first derivative enclosures](./R940-the-actual-142-piece-movie-has-strict-support-on-each-mirror-half.md), including the two old vertex corrections, both poles, the true physical scale and the same material cells. Here the support check is replaced and the shift of the centers is zero. The [new interval script](../scripts/r940_anisotropic_support_of_all_142_links_with_simultaneous_position_and_normal_variation.py) in [run 49238258437](https://github.com/Rogerhu12/math-research-public/actions/runs/49238258437), job 151478263884, uses the [workflow](https://github.com/Rogerhu12/math-research-public/blob/be1388cfe927fdea060a4eecad8c8a64b8aac86e/.github/workflows/angular-projection-at-seventeen-spheres.yml) and the original support source and parameters at revision 347a16113ba2d21eafa954b9afe782ab35f6e730. A numerical pass chooses the constants. Their exact decimal values above are then checked on the whole product by Arb with 184-bit precision.

On each box take interval hulls over time and radial Bernstein controls for the unscaled position and the two positively rescaled tangents $U,V$, canceling the known vanishing angular factor on the polar span. Use $N=(V\times U)/|V\times U|$, requiring a strictly positive lower bound on squared length. Recover physical $X$ from the common scale and verify (4) with the displayed $L$ by direct interval evaluation. In the right side take the Euclidean norm of the three componentwise absolute upper bounds. Bisect radius or time on failure. Both results used maximum extra depth three, with no angular subdivision. Reflection and the time exchange preserve $L$.

| Portion | Initial boxes | Accepted leaves | SHA-256 of sorted-key output |
|---|---:|---:|---|
| 28 cubics | 470400 | 582785 | 2e028c65e201dc766feddee037238429fdb3b538f73ab144e7e058b04f3ac653 |
| 43 affine links | 1052640 | 1208053 | cbc0c4d4b2e9857b83c24eead81e174a30e5972ebb9647168213e332ad9bfb83 |

No boxes failed. This leaves the search for actual corrections with the required common metric and curvature bounds.

## Independent static corrections about moved centers

The new test also lets the [signed-distance gluing criterion](./R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md) operate with far larger changes of center. Here is a precise version for any fixed positive continuous comparison metric $h$ on the original sphere. Take continuous time-dependent fields $P_t$ of positions and $U_t$ of rank-two linear maps from the material tangent spaces to Euclidean space, with no requirement $U_t=dP_t$. At each material point suppose there is some old point on $X_t$ such that
$$
          |P_t-X_t|\le .0053,\qquad |n(U_t)-N_t|\le .0536,                 \tag{5}
$$
where $n(U_t)$ is the oriented unit normal of the plane of $U_t$. The two expressions in (5) use the same old point. No bound on the tangential part of $U_t-dX_t$ is required.

For each $t$ independently, suppose there exists a mirror-equivariant $C^2$ immersion $Y$ satisfying, in the new material labels,
$$
 \begin{gathered}
 |Y-P_t|<.0001,\qquad \|dY-U_t\|_{h\to e}<.00036,\\
 (1-\eta)h\le Y^*e\le(1+\eta)h,\quad
 \eta=.35\cdot10^{-6},\qquad |k_i(Y)|\le1/.2986653 .
 \end{gathered}                                                          \tag{6}
$$
Then a spatially $C^2$ continuous family of embeddings $F_t$ exists with
$$
 \begin{aligned}
   |F_t-P_t|&<.000100053,\qquad \operatorname{reach}(F_t)>.29866518,\\
   -.948\cdot10^{-6}h&<F_t^*e-h<.706\cdot10^{-6}h .
 \end{aligned}
$$
For the diameter and both displacements it suffices that the diameter of the initial position field $P_0$ is below $2.986449$, and that the increase from start to finish of the half-chord of one fixed marked axial pair in $P_t$ is above $.89644$.

Indeed the differential segment between $dY$ and $U_t$ has rank two by (6). The plane of $U_t$ has normal at chord distance at most
$$
    2\sin\!\left(\tfrac12\arcsin\frac{.00036}{\sqrt{1-\eta}}\right)<.0003601
$$
from the corresponding oriented normal of $Y$, by projecting that first normal onto the plane of $dY$. Thus (1) follows from (5) and (6), giving each static input reach at least $.2986653$. The same static input continues to satisfy (6) on a neighborhood of its time by compactness, strictness of the first two tests and continuity of the centers. Apply the finite time cover and signed-distance construction of the linked proof. Use $P_t$ and $U_t$ as the respective centers for the two variance identities there. Use $n(U_t)$ in its weighted normal estimates, with the same bound $.0003601$ as in that proof. The positions averaged by the construction are the static maps themselves. Their derivatives average to the derivative of their mean. The correction direction is smoothed from the actual signed-distance gradients, so no spatial derivative of either center is used. The same constants and the same metric inequalities follow.

Finally, $2.986449+2(.000100053)<2.986650$ and $.89644-2(.000100053)>.30008(2.986650)$. The marked half-chord argument above applies to the glued equivariant family, with no equivariance requirement on the centers. The radius $.00036$ in (6) controls variation among the local choices at a given time. It places no such bound on changes from the original derivative centers, whose necessary motion was proved in [the two-pose test](./R940-moving-the-derivative-center-is-necessary-even-with-a-free-metric-on-two-original-physical-poses.md). Finding the static inputs remains necessary for this use of the criterion.
