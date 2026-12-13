# R3374. Allow isolated parabolic tangencies and accumulation at arc ends

**Proved.** In R3370 one can allow isolated tangencies of the marked null lines to parabolic arcs. They may accumulate at the finitely many arc ends and vertices. Here is an intrinsic sufficient test which permits such tangencies without locating them.

Use the same two metrics and their decomposition in R3326. On the regular open arcs use an incident analytic side, the inward normal $\nu$ into that side, and unit tangent $T$ to the arc for the intrinsic metric. Use the signed numbers
$$
 d=\partial_\nu k,\qquad \kappa=g(\nabla_T T,\nu).
$$
Here $k$ denotes intrinsic Gaussian curvature. A partition into finitely many subarcs is allowed, including seams as in R3274. On each open arc choose a side where $d\ne0$. Let $K$ bound the absolute principal curvatures of the limiting immersions. Impose
$$
 d\big(d+\kappa K^2\big)>0.                                    \tag{1}
$$
One may instead require just $d+\kappa C^2\ne0$ at tangency, using $C=\mathrm{II}(\nu,\nu)$ there, or impose (1) only outside finitely many points. These tests with reversed signs of *both* $d$ and $\kappa$ are identical.

Assume the limiting second form is locally Hölder up to the chosen side with exponent $\alpha>1/\sqrt 2$, and keep the rank-one requirement of R3370 at the finitely many vertices with a null mark. On the open arcs rank one follows already from R3326. Keep the negative-curvature and other conditions of R3370. Then its uniform small-error relative descent holds. In particular this test does not require an a priori angle gap for the null lines. We do not claim (1) has been checked on these particular metrics.

## One-sided Codazzi at a tangency

Use Fermi coordinates $(s,y)$ of the analytic side, with $s$ arclength on the arc, $y$ inward distance. Write the metric as $dy^2+f^2ds^2$, $f(s,0)=1$. Use $T=f^{-1}\partial_s$ and $\nu=\partial_y$, parallel in $y$. For the second form use entries $A,B,C$ in this order. Put $\kappa=-f_y/f$ also in the collar. On the open side the distributional Codazzi equation gives
$$
 \partial_y A=f^{-1}\partial_s B+\kappa(A-C).
$$
It holds for the spatial $C^2$ immersion by commuting distributional third derivatives in smooth coordinates and projecting onto the $C^1$ normal. Equivalently use smooth approximations of the immersion in $C^2$ locally and pass to the first-order distributional identity, whose intrinsic coefficients converge with the metric in $C^1$. Thus
$$
 \partial_y(fA)=\partial_s B-f\kappa C .                       \tag{2}
$$
The rectangle integral holds up to the side boundary by continuity of the fluxes.

At a tangency placed at zero, $A=B=0$ and $C_0=C(0,0)\ne0$. Choose $1/\alpha<\beta<2\alpha$. For small $\ell>0$ take $w=\ell^\beta$. On $|s|\le\ell$ and $0\le y\le w$ one has $B^2=O(\ell^{2\alpha})=o(w)$, since $\alpha$ may be taken at most one. Also $k=(d(0)+o(1))y$. The identity $AC=k+B^2$ implies
$$
 f(s,w)A(s,w)-A(s,0)=(d(0)/C_0)w+o(w)
$$
uniformly. At the two vertical edges the change in $B$ from its boundary value is $O(w^\alpha)=o(\ell)$. Integrating (2) from $0$ to $s=\pm\ell$ and dividing by $w$ gives the genuine two-sided derivative on the arc
$$
 B(s,0)-B(0,0)=\big(d(0)/C_0+\kappa(0)C_0\big)s+o(|s|).
$$
No differentiability of the second form in the interior has been used. Under either test the coefficient cannot vanish. Every tangency is therefore isolated. On an arc with the intrinsic test the tangencies form a closed subset relative to its interior by continuity of $A$. In the marked version restrict to the closed projection of null tangential marks. Hence compact subarcs contain only finitely many relevant tangencies.

## Passing the estimate through the exceptional points

In R3370 the proof of (2) there for the two potentials uses rank one at null marks, not transversality. The bound (4) there holds for a cutoff supported on a fixed finite union of radius-$2h$ balls with slope $O(1/h)$ by the linear ball estimate. At the coarse scale $h$ the integrated like-sign contributions are again $o(1)$. These observations also apply with a further fixed Lipschitz multiplier between zero and one.

First take this cutoff $\chi$ around the vertices and the finite exclusions, with radius parameter $r$. On the remaining compact portions of the parabolic arcs there are finitely many relevant tangencies. Use a second ball cutoff $\psi$ there, with parameter $u$ and multiplier $1-\chi$. For $r,u$ fixed, the remaining parabolic set on the support of $(1-\chi)(1-\psi)$ admits R3370's strip bound on a neighborhood. One may choose the cutoffs with closed plateaux covering the exceptional points in their interiors. Apply the strip estimate with parameter $h$ and this fixed multiplier. In each case the estimates concern the integral at the **same** final scale $s$ sufficiently small relative to the three parameters.

On the last complement apply the weighted R3326 argument as in R3370. The mixed integral on any compact set off the parabolic set has dyadic upper limit bounded by a fixed constant times
$$
 o_r(1)+o_{u;r}(1)+o_{h;r,u}(1).
$$
Here first take $s$ to zero, then $h,u,r$ to zero in that order, choosing the cutoff supports away from the prescribed compact set. This proves vanishing there. The parabolic set has zero mass by linear growth at individual points and the transverse strip bound on the countable remaining cover. R3370 now concludes.
