# Every actual double contact can be spread as positive focal pressure on its entire short arc

**Proved.** For the [signed offset load and actual contacts](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md), one may use a pressure carried **only by focal records**, with exactly the same action on every ambient field, the same mass of each sign, the same fixed normal load and the same scalar inequality involving the price. This includes arbitrarily crowded multiple centers. The construction also works in any pressure identity using these record functionals with further stress terms unchanged.

Let the reach lower bound be $r$. Assume each ordered actual contact $(p,q,\sigma)$ has central angle $0<\ell<\pi$ and the shorter spherical arc between its feet is contained in the surface. These hypotheses hold in the cited application. Denote the common center by $c$, write $x(s)$ for that arc parametrized by central angle from $p$ toward $q$, and put $T(s)=x'(s)/r$. Then
$$
       L_{p,q,\sigma}(V)=
          \int_0^\ell L_{x(s),T(s),\sigma}(V)
                    \frac{\sin(\ell-s)}{1-\cos\ell}\,ds .              \tag{1}
$$
The weight has integral one and is strictly positive on the open arc. It depends on the ordering. No derivative of the surface normal in a transverse direction is needed.

## Formula for arbitrary ambient fields

Every intermediate site is a foot of the same ball, with $N(s)=\sigma(c-x(s))/r$ by tangency and continuity. Thus
$$
             N'=-\sigma T,\qquad T'=\sigma N .
$$
For $f(s)=N(s)\cdot V(x(s))$ and a smooth ambient field $V$,
$$
 \begin{aligned}
  f'&=-\sigma T\cdot V+r N\cdot DV T,\\
  f''+f&=-2\sigma r T\cdot DV T+r^2N\cdot D^2V[T,T]
                                                +\sigma rN\cdot DVN .
 \end{aligned}
$$
Consequently the focal functional $-N\cdot DVN+2T\cdot DV T-\sigma rN\cdot D^2V[T,T]$ equals $-\sigma(f''+f)/r$. At the actual record put $v=q-p$. We have
$$
       P_p v=r\sin\ell\, T(0),\quad |v|^2=2r^2(1-\cos\ell),\quad
       N(\ell)=N(0)\cos\ell-\sigma T(0)\sin\ell .
$$
Here $P_p$ is tangential projection. Substitution in the [actual functional](./R940-only-antipodal-contact-mass-can-load-the-strict-curvature-part-of-a-limit-image.md) gives
$$
 \begin{aligned}
 L_{p,q,\sigma}(V)
    &=\frac{2\sigma r}{|v|^2}
       [N(0)\cdot DV_p P_pv-N(\ell)\cdot(V(q)-V(p))]\\
    &=-\frac{\sigma}{r}
             \frac{f(\ell)-f(0)\cos\ell-f'(0)\sin\ell}{1-\cos\ell}.
 \end{aligned}
$$
The numerator of the last fraction is precisely $\int_0^\ell\sin(\ell-s)(f''+f)(s)\,ds$ by integration by parts. This proves (1). In particular the infimum of $L(V)$ over the full record space equals its infimum over the focal records alone. The same conclusion holds for the supremum. This removes actual records from strict variation tests without changing the set of admissible ambient velocities.

## Transfer of measures

Leave focal records in place and replace each ordered actual record by the probability distribution in (1) on its arc. The kernel is Borel. Indeed set $s=t\ell$, $0\le t\le1$. The arc and direction are continuous for nondegenerate chords by the displayed formulas, and the density becomes $\ell\sin((1-t)\ell)/(1-\cos\ell)$. As $\ell\to0$ it tends uniformly to $2(1-t)$ and the positions and directions converge uniformly to those of the limiting focal record when the initial chord direction converges. Thus the action on continuous record tests is continuous even at length zero. In particular passage to the new measure uses no inverse chord-length moment.

For the resulting pressure $\widetilde F$ we therefore have
$$
   \int L(V)\,d\widetilde F+\int_S h N\cdot V\,dA=0,\qquad
            \widetilde F_\sigma(1)=F_\sigma(1).
$$
Here $h$ remains precisely $w_+(C_+)J_+-w_-(C_-)J_-$ in the application. In particular $8\widetilde F(1)/r\ge b+\lambda/2$ and $h$ has nonzero area norm as before. Both signs have the same pushforward by their respective **matching** center before and after the replacement. Their base marginals on the surface can change.

The new position support of either sign is exactly the union of the old focal sites of that sign and the entire short arcs of its supported actual records, including both endpoints. This union is compact by the parametrization just given. Every open set meeting one such arc receives positive pressure from a neighborhood of its support record by positivity of the kernel and continuity. This includes neighborhoods of the terminal foot where the density itself vanishes. Conversely the measure is carried by the union. By the [mixed-site hull theorem](./R940-every-pressure-site-is-in-the-spherical-hull-of-mixed-sites-on-its-own-rolling-ball.md), the added sites remain inside the hulls of the **original** mixed sites on their respective balls, since both endpoints are already there.

## Focal consequences with the signed load

All ambient estimates for focal pressure apply to this measure under their remaining hypotheses. In particular:

* Over the common part of the two new position measures the conditional directions are perpendicular lines almost everywhere by [rolling-center orthogonality](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md). The two position measures have no common area part by the [fourth-order deficit estimate](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md).
* On an open patch where the new signs are quantitatively comparable, the [local force theorem](./R940-a-bounded-normal-load-can-only-act-at-maximal-negative-Gauss-curvature.md) gives $h(1+r^2 K)=0$ almost everywhere. The prescribed $h$ vanishes at $r^2K=-1$ too. Thus **all** such patches have zero load. No assumption on isolated or finite multiple fibers enters.
* The same mixed-site hull condition holds for the new pressure. In particular if a whole fiber of one sign misses the other position support, that fiber has no position support of its matching sign.

For a single actual arc the density in (1) solves $p''+p=0$ in its interior. Its endpoint terms are exactly the original value and derivative terms in (1). This explains why the transfer allows nonzero transmission across arcs, and why it does not by itself exclude nonzero pressure or a bounded distributed load.
