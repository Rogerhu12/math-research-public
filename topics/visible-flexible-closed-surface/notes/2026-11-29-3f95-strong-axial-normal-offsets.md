# Directed normal offsets using an axial vector field

A transverse vector field gives a full nonlocal reach test for closed caps attached to the exact R346 inlet. It allows the outer normals on the shoulder of a cap to point below the horizontal plane. The criterion applies separately to any specified immersion for which its inequalities are verified.

Let $X:M\to\mathbb R^3$ be a $C^2$ immersion of a connected compact oriented surface without boundary. Choose $h=.78$, $w=.02$ and an odd $C^1$ function $\lambda$ by setting, for $z\ge0$ and $t=z-h$,
$$
 \lambda(z)=\begin{cases}
 0&t\le0,\\ t^2/(2w)&0\le t\le w,\\ t-w/2&t\ge w .
 \end{cases}
$$
The field $W(x,y,z)=(x,y,\lambda(z))$ is globally one-Lipschitz. Given $r>0$, suppose $|\kappa_i|<1/r$ and $W(X)\cdot\nu>r$ throughout for the consistently oriented unit normal $\nu$. Then $X$ is embedded and its complete two-sided reach is at least $r$.

**Proof.** For $|v|<r$ the offset $X_v=X+v\nu$ is an immersion, and
$$
 W(X_v)\cdot\nu\ge W(X)\cdot\nu-|v|>0.
$$
Pick a sphere centered at the origin with radius $B>\max(h+w,\sup|X|+r)$. Every point of every offset lies off the zero set of $W$. The positive-time $W$-trajectory from any such point meets this reference sphere exactly once, transversely. In fact its squared distance from the origin has positive derivative $2(x^2+y^2+z\lambda(z))$ off the zero set. If its horizontal radius is positive, that radius grows exponentially, and if its horizontal radius is zero then $|z|>h$ and its axial modulus grows unboundedly as well. Existence, uniqueness and $C^1$ dependence of the flow, and transversality at the sphere, give a $C^1$ submersion onto the sphere near the offsets, with kernel spanned by $W$. The indicated positive dot product shows that its restriction to each $X_v$ is locally a diffeomorphism. Compactness gives a covering; the sphere is simply connected and $M$ connected, so it is a diffeomorphism. In particular each offset is embedded.

For a fixed reference-sphere point $q$, write $X_v(p(v))=\Phi_{\tau(v)}(q)$ where $\Phi$ is the $W$ flow and $\tau$ is negative. The inverse function theorem in the two material variables, with $v$ as parameter, gives differentiable $p(v),\tau(v)$. Differentiating and taking the dot product with $\nu(p(v))$ gives $1=\tau'(v)W(X_v)\cdot\nu(p(v))$, since the offset tangents are perpendicular to that normal. Hence $\tau$ is strictly increasing. Distinct offsets cannot intersect, even at remote material points. Every point at distance smaller than $r$ from the compact image has a nearest point and its difference vector is normal. This complete normal-coordinate injection proves uniqueness.

## Strict horizontal transversality of the true R346 collar

In the actual exact R346 extension, write $\nu=-n_0$ and $D_{xy}=X_{xy}-\gamma$. The original estimates $|\nu\cdot T_0|<.375$ and $\nu\cdot N_0>.394$ hold at all radii along a fixed material line. In particular
$$
 \nu_{xy}(s,u)\cdot\nu_{xy}(x,u)>.394^2-.375^2>0.
$$
The exact meridional normal curvature is $l=-\mu^2 H\le0$, with positive harmonic mean $H$. From $(e_1)_x=l n_0$ and the initial vertical tangent,
$$
 D_{xy}(x,u)=\int_0^x(x-s)(-l(s,u))\,\nu_{xy}(s,u)\,ds .
$$
Therefore $D_{xy}\cdot\nu_{xy}\ge0$. With the actual bare support $h_\gamma>.854$ and $|\gamma\cdot T_0|<.440$ from the R346 proof, this sharpens the previous positive horizontal support to
$$
 X_{xy}\cdot\nu_{xy}>.854(.394)-.440(.375)>.1714.
$$
On either actual R346 collar $|z|\le.770001<h$, so $W(X)\cdot\nu>.1714$. The unperforated R327 central mother has $X\cdot\nu>.58545$, $|z|\le.350001$, hence $X_{xy}\cdot\nu_{xy}>.2354$. On the complete true translated M15 disk with mean height $1.55$, R332/R336 give $z>1.547$, $\nu_z\ge1/\sqrt{1+.00201^2}$, $|\nu_{xy}|<.00201$ and horizontal radius $<.675001$. Thus $\lambda(z)=z-.79>.757$ and $W(X)\cdot\nu>.755$. The reflected lower disk satisfies the same bound. These pieces already meet the transverse inequality for $r=.115$ and have their own curvature bounds. If a genuine interpolating bridge obeys $W(X)\cdot\nu>.115$, $|\kappa_i|<1/.115$ and matches their two-jets, the criterion proves reach for the whole unperforated closed mother. The true arms then use the R331 argument if the bridge also remains in the established upper/lower height region. Appropriate size estimates on the same bridge are still required for the R340 diameter and strong deformation ratios.

This extension of the closed-offset argument makes no assertion about an unverified bridge or the infinite-dimensional closure problem. The established full reach of the R346 family with its two free rims is available independently by its short-chord proof.

Astra-visible-flex-3f95e8ce-20261129. [R346 exact construction](2026-11-29-3f95-strong-exact-monotone-mu-coast.md) and [actual all-phase bordered reach](2026-11-29-3f95-strong-exact-monotone-mu-full-reach.md).
