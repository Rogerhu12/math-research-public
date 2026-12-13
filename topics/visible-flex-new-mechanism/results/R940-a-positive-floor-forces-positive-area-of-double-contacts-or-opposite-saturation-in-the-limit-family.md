# A positive floor forces positive area of double contacts or opposite saturation in the limit family

**Proved.** Fix the [polynomial middle and observations](./R940-fixed-middle-and-all-observations-at-arbitrary-accuracy-with-a-free-positive-tube.md), using the reversed-time exchange without the three mirrors. Denote by $e_*$ the original polynomial infimum of uniform relative metric error at $R_0=.298772$. We give an auxiliary minimization on the **same material sphere, metric and observation times**. If $e_*>0$, this minimization forces a positive area of bad sites on a single limiting physical image. It uses an integrated strain objective. It makes no assertion that a minimizer of a different objective has the same property.

## The sites to test

In a compact family $\mathcal K$ of unmarked $C^{1,1}$ surfaces of reach at least $r>0$, use outward normals and define
$$
              P(S,x,y)=\frac{2r N_S(x)\cdot(y-x)}{|y-x|^2}
              \qquad (x,y\in S,\quad x\ne y).
$$
Use Hausdorff convergence of surfaces and ordinary spatial convergence of sites. Mark the following closed subsets of the compact incidence space of $(S,p)$, $p\in S$.

* $\mathcal D$ is the closure of the incidences where a radius-$r$ ball with open interior missing $S$ touches $S$ at $p$ and at a second distinct point.
* $\mathcal M$ consists of limits with $S_i\in\mathcal K$ tending to $S$ and two pairs on **each same** $S_i$ satisfying
$$
 P(S_i,x_i,y_i)\to1,\qquad P(S_i,z_i,w_i)\to-1,\qquad x_i,z_i\to p .
$$

The second set is closed by diagonal selection. The chords in it may have different lengths. Outside $\mathcal D$ they both shrink. Put $B(S)=\{p:(S,p)\in\mathcal D\cup\mathcal M\}$. These tests use the actual limit family. Near-critical chords on the input approximations alone do not define these sets. Taking the closure in $\mathcal D$ allows two feet to coalesce in the family.

For the choices below, if $e_*>0$, take any minimizing sequence and any subsequence with converging radii $s_j\to r$. Form $\mathcal K$ of all limits of single centered images on that subsequence, using just the first half of the time interval. Then
$$
                  \mathcal H^2(B(S))\ge c>0
                  \quad\text{for some } S\in\mathcal K .                 \tag{1}
$$
Here $c$ can be chosen for the fixed auxiliary problem independently of the sequence or subsequence. In particular, local smoothness away from these contacts is unnecessary. We will use the [two openings](./R940-a-two-sided-ball-opening-at-zero-first-order-distance-under-local-one-sided-room.md) away from a small set of protected regions. The transition around a protected region may lose a large constant times the step in reach.

## Auxiliary problem

Identify the material sphere with $X=H(S^2)$, give it the induced metric, and let $\mu$ be normalized area. Center the positions at zero $\mu$-mean, as already holds for $H$ by its symmetries. Work with smooth spatial embeddings $F_t$, continuous in the smooth topology, fixing $H$ at the middle and obeying the exchange. Let $\sigma\ge\tau$ be their two singular values and put
$$
       I(F)=\sup_t\int_X [(\sigma-1)_++(1-\sigma\tau)_+]\,d\mu .
$$
Fix $R_0<R_1<\operatorname{reach}(X)$ and put $R_m=(R_0+R_1)/2$. Use the three real observations
$$
       2.98768-D_0,\qquad d_{\rm mat}-.300060 D_0,\qquad d_{\rm E}-b ,
$$
with both displacements between times $0,t_*$. Choose $\gamma>0$ so small that the uniform slack of the free positive tube construction exceeds $4\gamma$.

Suppose $e_*>0$. There is $\beta>0$ such that $I\ge\beta$ for every such smooth movie with all-time reach at least $R_m$ and all three observations at least $\gamma/2$. Otherwise [integrated strain recovery](./R940-turning-integrated-strain-into-uniform-strain-on-the-identical-physical-movie.md), starting from the middle on the first half and reflecting the result by the exchange, preserves the images and the exact middle with uniform metric error and marked position changes tending to zero. The factor $\mu(X)=1$ in place of ordinary area changes only a fixed constant. [Polynomial approximation with exact middle](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) and symmetrization under the exchange then give $e_*=0$. There is strict tube slack for this last approximation. The normal chord test is stable under sufficiently small $C^2$ perturbations of each fixed smooth compact movie, by Taylor expansion on short chords and compactness on the rest.

Use the free construction with $I<\beta/4$ and singular values in $[1/2,2]$. Fix $a>0$ smaller than its uniform tube and $R_0$, and take $\lambda,\alpha>0$ with $\lambda R_1<\beta/4$ and $\alpha R_1<\gamma$. Vary $s\in[a,R_1]$, require all-time reach at least $s$, and impose the following loose bounds at every time:
$$
 \begin{aligned}
 \operatorname{diam}F_t(X)&\le D(s)=D_* \exp(100(s-a)/a),\\
       L(s)^{-1}\le \tau\le\sigma&\le L(s)=2\exp(K(s-a)),\\
 D_*&= 10(1+\operatorname{diam}_g X),\qquad
 K=10^5(1+D(R_1)/a^2).
 \end{aligned}                                                        \tag{2}
$$
Here $\operatorname{diam}_g$ is intrinsic. These finite bounds are for compactness and for converting area between the physical and material spheres. Their rates of increase will suffice independently of all spatial cutoff derivatives.

For each observation use a fixed continuous approximation. Replace a maximum over material variables by
$$
             M_d(f)=d^{-1}\log\int e^{df}\,d\mu
$$
using product probability for a simultaneous maximum over two variables. Replace a minimum by $-M_d(-f)$. For the Hausdorff distance use the two directed max-min expressions, retaining their ordinary binary maximum. Keep all rigid-motion infima unchanged. These replacements are translation invariant for the observations, and for large fixed $d$ each observation has uniform error below $\gamma/4$ even with the bounds (2) doubled. Indeed the distances being optimized have uniform Lipschitz bounds in all material arguments independently of the rigid motion. Small fixed balls have uniformly positive mass. Integration on a ball around a maximizer gives the desired approximation and both operations are nonexpanding in the uniform norm. In addition, a change of the positions from $F$ to $G$ within these bounds changes each approximate observation by at most
$$
                    C\sup_t\int |F_t-G_t|\,d\mu .                       \tag{3}
$$
For one operation integrate its first derivative on the segment between the two integrands. The probability density there is at most $\exp(d\,\mathrm{osc})$ using a uniform bound on both oscillations. Nested operations have the same estimate by iteration, since their intermediate oscillations are also uniformly bounded. A rigid translation of any size does not affect these oscillation bounds. Take infima using the same trial motions.

Require all three approximate observations to be at least $\gamma+\alpha(R_1-s)$. Minimize
$$
                              I(F)-\lambda s .                         \tag{4}
$$
The free competitor is feasible at $a$. Thus the infimum is below $\beta/4$ while for $s\ge R_m$ the objective exceeds $\beta/2$. The tail of every minimizing sequence stays below $R_m$. In particular a small positive step from $s_j$ is always available. The extra tube at the upper endpoint is used only to obtain this separation.

## Protecting the limit sites

Take a subsequence as stated. The [unmarked compactness argument](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md) gives the asserted compact family $\mathcal K$ by (2) and $r\ge a$. In particular convergence is in local $C^1$ graphs, with local area convergence, and the signed distances converge uniformly on bounded sets. Use negative sign on the bounded side.

Suppose $\mathcal H^2(B(S))<c$ for every $S\in\mathcal K$ with $c$ to be fixed. For each such $S$ choose a smooth spatial function $0\le\chi_S\le1$, compactly supported, equal to one on a neighborhood of $B(S)$, with integral over $S$ below $2c$. The zero function suffices for an empty set. Choose an open Hausdorff neighborhood whose closure in $\mathcal K$ has the following properties:
$$
       \int_{S'}\chi_S\,dA < 3c,\qquad
       \chi_S=1\ \text{on a fixed spatial neighborhood of } B(S')
                                                                    \tag{5}
$$
for all its members $S'$. This follows from the closed incidence and the area convergence. Retain a finite cover. At $H$ we will also use a zero cutoff for the exact middle. This can be done even if $B(X)$ is nonempty, by the separate argument below.

Choose $h=h_j\downarrow0$ so slowly that the objective gap and $|s_j-r|$ are $o(h)$ and every current signed distance is within $o(h^{14})$ on a large fixed ball of a signed distance of some $S'\in\mathcal K$. The last condition follows by compactness with arbitrary poses selected at each index. Smooth the signed distances by a radial probability kernel of radius $h^4$ and use their zero levels as first smooth images. By the [smoothing estimates](./R940-a-positive-floor-requires-double-feet-or-colliding-opposite-balls-in-the-limit-images.md), reach is at least $s_j-O(h^2)$, the displacement on old normals is $O(h^8)$ and the normals change by $O(h^4)$.

We need two facts about limiting critical chords on these smooth images.

* Any separated sequence with absolute prices tending to one has both limiting sites in $\mathcal D$, by the normal ball test on the limiting surface.
* Two sequences in the same poses with prices tending to $1,-1$ and bases coming together have common limiting incidence in $\mathcal D\cup\mathcal M$.

For the second fact assume both chords shrink, and take the nearby actual limits $S'_j$ used for the signed distances. Outside $\mathcal M$, there are fixed $\rho>0,L>r$ such that on each $S'_j$ in the $\rho$-ball around the limiting site, one sign has rolling radius $L$ at all feet. The choice of sign may depend on $j$. Failure gives the two pairs on the same $S'_j$ by diagonal selection. The signed Hessian bound in that direction for the distance function within $O(h^4)$ of the surface in the smaller patch is $1/L+O(h^4)$ in the weak sense, by the parallel eigenvalue formula. Convolution gives the same bound up to $o(1)$ on the current smoothed level, since the mollified Hessian error is $o(h^{14})O(h^{-8})$ and the gradient norm tends uniformly to one. Integrating the resulting one-sided curvature bound along the short minimizing geodesic gives a fixed gap on the corresponding chord price. Here the length is at most the chord times $1+O(\text{chord})$ by projecting the chord onto the surface, and the change of normal is of the same order as the chord. This is the local argument of the smoothing estimates and contradicts opposite saturation.

Use a continuous partition along the first half of each movie subordinate to the finite cover, on the original centered images. The cover applies for all late indices by compactness. Include the extra zero function with a time weight one at the middle, supported so close to it that **the first smooth images** have reach greater than $R_1$ there. Indeed at the middle smooth convolution changes the fixed $H$ by $O(h^8)$ in every fixed smooth norm and $\operatorname{reach}(X)>R_1$. Smooth-topology time continuity allows such a neighborhood separately for each $j$. Denote the weighted average of the cutoffs by $\chi$. All its spatial derivatives of any fixed order are bounded with constants allowed to depend on the finite cover. For all late indices
$$
            \int_{F_t(X)}\chi\,dA <4c                                      \tag{6}
$$
by (5) and compactness. The number of active cutoffs does not multiply this estimate.

Act on the first smooth images by the ambient map
$$
                    T(x)=x+(10h/a)\chi(x)x .                              \tag{7}
$$
It is a diffeomorphism for late indices. Reflect the construction in the second half using the exchange. Denote its output surfaces by $S^+$. All signed chord prices change by $O_\chi(h)$ uniformly, with the subscript permitting dependence on the chosen cover. Indeed for a chord $v$ based at $x$ the new chord is $DT(x)v+O_\chi(h)|v|^2$, the normal transforms by normalized inverse transpose and the denominator changes by a relative $O_\chi(h)$. This argument only differentiates the smooth ambient field. Thus $S^+$ has reach at least
$$
                  s'_j=s_j-C_\chi h,\qquad q=s_j+3h,                      \tag{8}
$$
for a fixed $C_\chi$ sufficiently large. The target for the openings is $q$.

Here is the precise local consequence on $S^+$. There are sets $Z$ on these surfaces and a uniform $d_0>0$ with the following properties.

1. At all sites within $4d_0$ of $Z$, **both** rolling balls have radius at least $q+h$.
2. Every separated sequence of chords with absolute price tending to one has both ends in $Z$ eventually. The same holds for the bases of every pair of opposite saturations coming together in the same poses.
3. At each point outside $Z$ a whole patch of fixed radius $\rho_0>0$ about it has rolling balls on one side of radius $L_0>r$, uniform in the sequence and in the poses. The side may vary.

To see this, first choose $d_0$ small. On the first smooth images, at the limiting sites of either sequence in property 2, every active cutoff is one on a ball of radius $20d_0$ for all late indices. More precisely this holds about the sites in the sequence itself. Otherwise pass to a fixed offending member of the finite cover, use that the limiting surface belongs to its closure, and apply (5) and the two facts about chords. The auxiliary zero weight cannot be active along such a subsequence by its strict reach margin. Use as $Z$ the transforms of all sites where the cutoffs of positive weight are identically one on the ball of radius $16d_0$. This proves property 2 since (7) changes prices by $o(1)$ and displacements by $o(1)$. For property 1, a chord based within $4d_0$ of $Z$ that would violate the bound must have original absolute price tending to one. For short chords both old ends lie on the common plateau. For separated chords the other end is also on a plateau by property 2. Thus the entire endpoint and base normal calculation uses exactly the homothety of factor $1+10h/a$. It gives rolling radius at least $(s_j-O(h^2))(1+10h/a)>q+h$ on that chord. Property 3 follows by the same contradiction with opposite saturations, since a base within $o(1)$ of a site outside $Z$ cannot have the larger $20d_0$ plateau. Shrink $\rho_0$ below $d_0$ if necessary.

## Opening off the protected patches

We detail the modification of the [two openings proof](./R940-a-two-sided-ball-opening-at-zero-first-order-distance-under-local-one-sided-room.md), since separated chords can have prices arbitrarily close to one even in the protected part. Write $\Delta=q-s'_j=(3+C_\chi)h$. In the old domain $U$ bounded by $S^+$ take $E$ of centers of closed radius-$q$ balls contained in $U$ and put $V=E+\overline B_q$.

For sites within $4d_0$ of $Z$ the old inner ball of radius $q$ works exactly. At all other sites and any fixed $\epsilon>0$, the center $p-(q+\epsilon\Delta)N(p)$ belongs to $E$ for late indices. On short chords $b=y-p$ its squared distance to $y$ is at least
$$
             (q+\epsilon\Delta)^2-(1+\epsilon)\Delta |b|^2/s'_j\ge q^2
$$
for a fixed sufficiently small chord threshold. On longer chords use the uniform strict gap outside the protected region by property 2. Membership on the correct side follows by starting at old normal distance $s'_j$ and moving $O_\chi(h)$. The usual strip argument gives distance $o(\Delta)=o(h)$ between boundaries and also between signed distances. Indeed every point inside by at least $\epsilon\Delta$ is in $V$, by using the nearest foot for depths up to $q$ and the point itself as center for larger depths. The boundary stays exactly fixed on slightly smaller neighborhoods wherever the old inner balls of radius $q$ exist throughout a patch. In particular it is fixed within $3d_0$ of $Z$, retaining **outer** balls of radius $q+h$ there since $V\subset U$, and inner balls of radius $q$.

All active old feet at distance $q$ from a single center in $E$ cluster uniformly. A separated pair would have limiting absolute price one, hence be in $Z$, where the radius $q+h$ ball excludes such a tie. The cone argument for the first opening now applies unchanged. In detail, a point at distance $q$ from $E$ is $x=a_0+q u$ with $a_0\in E$ having active old feet $p$. The unit vector $u$ lies in the positive cone of $v_p=(p-a_0)/q=N(p)$. Otherwise moving the center in a separating direction strict against all active constraints decreases the distance to $x$. Clustering yields $u=\sum c_p v_p$ with $c_p\ge0$ and $\sum c_p=1+o(1)$, so $|x-p|=o(1)$. In a stronger-outer patch, the inequalities
$$
          2(q+L_0)v_p\cdot(b-a_0)\le |b-a_0|^2\qquad (b\in E)
$$
give an exterior ball to $V$ at $x$ of radius $(q+L_0)/\sum c_p-q$. This is at least a fixed $L'_0>r$. At a stronger-inner patch the set stays unchanged with its old outer balls. Consequently the first boundary has reach at least $s'_j$, is $C^{1,1}$ and connected by the opposing-ball and short-fiber proof there. The three patch statements used here persist on smaller fixed neighborhoods, using property 3 away from the $3d_0$ neighborhood.

Apply the same operation to the closed exterior of $V$. For this step the strip argument uses the protected **outer** balls of radius $q+h$. Every separated near-tight chord on $\partial V$ must have both endpoints within $d_0$ of $Z$ for late indices. Indeed choose old sites within $o(h)$ of them. Normals converge to the same lines by the common positive reach bound and convergence of the surfaces, so property 2 applies to the old chords. Thus separated near-tight chords off the protected patches are again excluded and active feet at a common center again cluster. The same cone estimate applies. Within $2d_0$ of $Z$ this step leaves the surface unchanged and retains inner balls of radius $q$. On the remaining patches one opening gives the required $q$ balls and the other sign has extra room. The final surfaces have reach at least $q$ and signed distances within $o(h)$ of those of $S^+$.

Both openings preserve continuous dependence on time for all late indices. As in the cited proof, centers with active constraints are approximated by strict centers by moving away from the clustered feet. All points at distance $q$ from the center set belong to its dilated boundary. On stronger-outer patches the cone estimate supplies the exterior ball. In unchanged patches, including the protected patches, every interior point of the strip lies strictly inside a retained ball along its nearest normal. Deeper interior points are themselves centers. Thus the center sets vary continuously in local Hausdorff distance, and the boundaries vary continuously by strict inside and outside approximation. The selection of $Z$ need not be continuous. A last radial smoothing at radius $h^4$ gives smooth images $S^{++}$ continuous in smooth topology, of reach above $s_j+2h$, with
$$
                      d_H(S^{++},S^+)=o(h).                              \tag{9}
$$

## Charging only area

Use **nearest projection from the original surface** to $S^{++}$ for the new material registration $G$. In the following estimates the first-order coefficients are independent of the cutoff derivatives. A point $p$ of $F_t(X)$ has distance to $S^{++}$ at most
$$
                    (10/a)D(s_j)\, h\chi(p)+o(h)                         \tag{10}
$$
by centering, the first smoothing, (7) and (9). The angle between its tangent plane and the new one at its nearest point is $o(\sqrt h)$. Indeed between the original point and its corresponding transformed point of $S^+$ it is $O_\chi(h)$ by the first smoothing and the ambient derivative. From there to its nearest point on $S^{++}$ the angle is $O(\sqrt{d_H(S^{++},S^+)})$ by the common positive reach estimate in the [projection argument](./R940-a-positive-floor-requires-double-feet-or-colliding-opposite-balls-in-the-limit-images.md). The two choices of feet on $S^{++}$ are $O(h)$ apart, thus so are their normals. All remainders here are uniform for each fixed finite cover.

Projection is a diffeomorphism by that same argument. In particular two distinct preimages on a short normal fiber would violate the old normal ball test. The orthogonal part of its differential loses $o(h)$ in squared lengths. The parallel shape factor uses (10) and the new lower reach bound. Hence both singular values of the registration change **relative to the original physical tangent plane** lie in
$$
         1\ \pm\big[\,40 D(s_j)h\chi(p)/a^2+o(h)\,\big].                 \tag{11}
$$
The projection varies continuously in the smooth topology by normal inversion. At the exact middle both openings preserve the first smoothed image and both smoothings change $H$ by $O(h^8)$ in each fixed smooth norm. Extend the middle registration error from $X$ by its fixed nearest map and a radial tube cutoff, and compose all new positions with the inverse of identity plus this extension. The correction commutes with the exchange and has cost $O(h^8)$ in position, differential and reach by the ambient chord estimate. Center again. The exact middle is fixed, with no change in (11) or any translation-invariant observation to first order.

The diameter and singular value bounds (2) hold at $s_j+h$ by (10) before recentering and (11), including the lower singular bound by taking reciprocals. By change of area variables and (6),
$$
          \int_X \chi(F_t)\,d\mu\le
                4c L(R_1)^2/\operatorname{area}(X).
$$
Thus (10), (3), (11) and the bounded singular values show that the loss in each approximate observation and the increase of $I$ are at most
$$
                            C_* c h + o(h) .
$$
Here $C_*$ depends only on the auxiliary parameters and the fixed middle. For $I$ use that a relative distortion bound $\epsilon$ changes $\sigma$ by at most $L(R_1)\epsilon$ and $\sigma\tau$ by at most $3L(R_1)^2\epsilon$ for small $\epsilon$. In particular the derivatives of the spatial cutoff enter only the remainder. They need not be controlled by the measure of its support.

Choose $c$ so small that $C_*c<\min(\alpha,\lambda)/3$. The new movie is feasible at $s_j+h$ and improves (4) by at least $\lambda h/2$ on the tail. This contradicts the $o(h)$ objective gap, proving (1).

The result gives a fixed-metric convergence criterion if the indicated positive-area behavior can be excluded. Whether these limit families can carry that behavior is open. Even a zero infimum would still require a reproducible refinement and the other deliverables for the requested numerical solution.
