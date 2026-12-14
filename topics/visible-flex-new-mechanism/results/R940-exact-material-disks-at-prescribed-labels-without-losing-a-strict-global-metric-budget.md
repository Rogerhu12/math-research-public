# Exact material disks at prescribed labels under a strict global metric bound

## What can be imposed before numerical refinement

**Proved.** Let $X_t$ be a continuous family in spatial $C^2$ of closed embedded surfaces parametrized by a fixed compact smooth surface, over a compact interval. Suppose $\operatorname{reach}(X_t)>R>0$ with uniform margin and
$$
 (1-e)h\prec dX_t^\top dX_t\prec(1+e)h,\qquad 0<e<1,                  \tag{1}
$$
for a continuous positive metric $h$ and every label and time. At any prescribed finite set of labels choose coordinates $u$ centered at each label with $h(0)=I$. Supply local model disks, continuous in spatial $C^2$, with common intrinsic metric $g(u)$ at all clocks on each disk, $g(0)=I$. Suppose their principal curvature magnitudes at the centers are strictly below $1/R$. Different centers can have different models.

Then one can realize the following conditions simultaneously.

* At every prescribed label retain exactly its old position and tangent plane at each clock. In one fixed open neighborhood of each such label, realize the supplied disks up to rigid motions. In particular the metric there is exactly common throughout the clock.
* Retain (1) with the **same strict bound** $e$ on the whole surface, using a single metric $h'$ equal to $g$ on the inserted disks and equal to $h$ outside arbitrarily small prescribed neighborhoods. It can be as close to $h$ in $C^0$ as desired. When both are smooth the new metric may be chosen smooth.
* Retain reach $\ge R$, spatial $C^2$ continuity and any strict displacement and diameter tests. The positions are uniformly close to the old ones to any prescribed accuracy, as are the tangent planes. No arbitrarily small bound on the changes of the parametrized differentials is asserted.
* If $h$ itself is induced by a designated clock $c$, use its disks as the models for all times. Then $h'=h$ **literally** and the entire pose $X_c$ remains unchanged. More generally one can use any family of disks isometric to these, coinciding at $c$ with these disks up to a rigid motion with the chosen normal orientation.

Finite orthogonal symmetries of the material, world and clock are retained if the data respect them. For a general finite smooth material action use invariant auxiliary exponential charts, choosing an $h(0)$-orthonormal basis at each orbit representative. For model data the required covariance is that of the model in its tangent frame and signed normal, as specified below.

## Separate the position on the plane from the normal height

Work in one of the finitely many charts. Write $P_t=X_t(0)$. Use the polar decomposition
$$
 A_t=(dX_t(0)^\top dX_t(0))^{1/2},\qquad T_t=dX_t(0)A_t^{-1}.
$$
Thus $T_t$ is an isometry from the coordinate plane into the ambient tangent plane. Let $N_t$ be the outward unit normal of the old surface there. Translate the model at the origin to $P_t$ and match its two coordinate vectors to the columns of $T_t$, choosing the prescribed normal to correspond to $N_t$. Suppress time indices. Locally the two maps are
$$
 X(u)=P+Ta(u)+N f(a(u)),\qquad
 Y(u)=P+Tb(u)+N p(b(u)).
$$
The plane maps vanish at zero, with derivatives $A,I$ there. The scalar functions $f,p$ vanish through first order. All these maps are uniformly $C^2$ bounded, defined on common disks in their respective planes, and continuous in these norms on smaller disks. This follows by orthogonal projection, the inverse function theorem and compactness. The disks can be shrunk uniformly. In particular $a,b$ are injective on them, by uniform positivity of the symmetric parts of their derivatives.

First change the parametrization in the tangent plane. For a smooth radial cutoff $0\le\chi\le1$ equal to one near zero and zero outside a small radius $d$ set
$$
 z=(1-\chi)a+\chi b.
$$
Given $\eta>0$, take $r|\chi'(r)|<\eta$ by making the transition long in the variable $\log r$. Uniformly on $|u|\le d$,
$$
 Dz=(1-\chi)A+\chi I+O(d+\eta).
$$
Indeed $|a-b|\le C|u|$. By (1), the eigenvalues of $A$ lie strictly between $\sqrt{1-e}$ and $\sqrt{1+e}$ with uniform room. The positive symmetric convex combination has the same strict bounds with the same uniform room after including the eigenvalue one. Hence the singular values of $Dz$ are in that interval with a uniform positive margin for small $\eta,d$. Its symmetric part stays positive definite, giving injectivity by integration on every segment. The map equals $a$ away from the small support. Its second derivatives need not stay bounded as $d$ decreases.

Now change the **normal graph in its own plane coordinates** $w$. Use a second smooth radial cutoff $\psi$ equal to one about zero and supported where $|w|<d'$ with
$$
 |w||\psi'|+|w|^2|\psi''|<\eta .
$$
Choose $d'$ small enough that the preimage of this support by $z$ lies inside $|u|<d$. This is possible by the uniform lower bound on the symmetric part of $Dz$. Put
$$
 F(w)=(1-\psi)f(w)+\psi p(w),\qquad
 X'(u)=P+Tz(u)+N F(z(u)).
$$
This gives $Y$ on a smaller common open disk and $X$ outside $|u|<d$. Since $p-f=O(|w|^2)$ and $Dp-Df=O(|w|)$, the gradient of $F$ is $O(|w|)$ and
$$
 D^2F=(1-\psi)D^2f+\psi D^2p+O(\eta).
$$
At zero the two Hessians are the second fundamental forms in orthonormal plane coordinates. Both have operator norm below $1/R$ by a uniform margin. This bound persists with smaller margin throughout small disks by continuity, then for $D^2F$ by the estimate. For the graph, the first form is $I+DF^\top DF$ and the second form is $D^2F/\sqrt{1+|DF|^2}$ up to the normal sign. Thus the principal curvature magnitudes are uniformly bounded by a constant $K<1/R$. This argument uses **no** estimate of $D^2z$.

In the material coordinates the new Gram tensor is
$$
 Dz^\top(I+DF^\top DF)Dz .
$$
The strict singular value bounds above and $|DF(z)|=O(d)$ prove (1) locally against $I$, with uniform positive margin. Both $h$ and $g$ approach $I$ uniformly here. Interpolate them by a fixed smooth scalar cutoff equal to one on a smaller model disk and supported in $|u|<d$. The same strict inequalities hold against that interpolation. When $g=h$ the metric is unchanged. If the model at $c$ is the old disk there, then $A_c=I$, $b_c=a_c$ and $p_c=f_c$. Both steps fix that pose identically.

Use the same radii on each orbit, with disjoint supports. Polar decomposition is equivariant under orthogonal changes of domain and target. The normalized data of the model are $b$ and $p$ in its own orthonormal tangent coordinates and signed normal. An orthogonal change $U$ of material coordinates sends these to $U b(U^\top u)$ and $p(U^\top w)$ when signed normals correspond. These are exactly the transformation laws needed in the two cutoff steps, including time reversal paired with an exchange. Taking the model to be the actual disk of a symmetric middle pose satisfies these laws.

## Global tube

The maps agree with the old family away from the finitely many small supports. They are uniformly $C^0$ close, with uniformly close normals, and the new first derivatives have a uniform upper bound. Each larger fixed center chart stays a single graph with injective plane coordinate $z$. The unchanged exterior admits the old uniformly injective charts. Hence all sufficiently close label pairs remain separated. Compactness separates pairs bounded away from the diagonal for all sufficiently small supports.

For those latter pairs the two-sided chord inequality
$$
 2R|N'(p)\cdot (X'(q)-X'(p))|\le |X'(q)-X'(p)|^2
$$
follows from the old strict reach margin and uniform proximity of positions and normals. For close pairs of intrinsic distance $l$ a unit-speed minimizing geodesic has ambient acceleration at most $K$ in norm. The absolute normal component of the chord is at most $Kl^2/2$ and its length at least $l-Kl^2/2$. These imply the same inequality for all sufficiently small $l$ since $RK<1$. The uniform upper bound on the first derivatives guarantees this for a common neighborhood of the label diagonal. As in the [tube proof for strips](./R940-attaching-a-prescribed-negative-curvature-profile-to-a-cylinder-without-a-positive-lower-curvature.md#retaining-a-full-cap-computation-with-a-strict-budget), this proves the reach bound. All radii and cutoffs are fixed simultaneously for the compact clock interval. The maps vary continuously in spatial $C^2$ for those choices.

The diameter and registered material and image distances are continuous under uniform perturbations. For each isometry candidate the change in its comparison is bounded by the sum of the two uniform perturbations. This bound passes to the infimum, so strict simultaneous tests at the old witnessing time persist.

## All six axes with the 74.7482 ppm estimate

Take the [twelve-region motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#a-whole-motion-price-below-the-exact-lower-bound-of-the-preceding-physical-family). Average its comparison over individual reflections and interchange if necessary. These preserve the family as a set with parameter action, and (1) is linear in the comparison. In each coordinate plane at an axis use orthonormal coordinates for this comparison at the center, respecting the remaining two mirrors.

For the horizontal vertices use the [four saddle models](./R940-strong-saddle-crossings-and-a-round-polar-patch-on-the-whole-common-mirror-grid.md#models-at-a-vertex) with $\kappa_x=2.9+.3\cos(\pi t/142)$ and $\kappa_y=2.9-.3\cos(\pi t/142)$. The metric in those coordinates has $K=-6.76$ and the two principal curvature magnitudes are $\kappa_i,6.76/\kappa_i$ at the center. At a vertical vertex one may also move the two principal curvatures. In the normalized tangent frame with third direction along the chosen normal, for $0\le t\le71$ use
$$
 \begin{gathered}
 k=\exp(.8\cos(\pi t/142)),\quad r=y,\quad
 s=\arcsin(\sin x/\cos y),\quad \rho(r)=\cos r/k,\\
 Y=\left(\rho(r)\sin(ks),\
       \int_0^r\sqrt{1-\rho'(w)^2}\,dw,\
       \rho(r)\cos(ks)-1/k\right).
 \end{gathered}
$$
This formula is centered at the origin before translation. It is smooth on a common small disk and has intrinsic metric $dr^2+\cos^2 r\,ds^2$ and principal magnitudes $k,1/k$ at the center. Its metric in $(x,y)$ is independent of $k$ and invariant under exchange. Indeed for $k=1$ the model is the translated sphere with horizontal components $\sin x,\sin y$. At $t=71$ this is exactly the model, so extend by reversal and horizontal exchange for the second half. The two polar patches thus have $K=1$ and changing principal magnitudes.

At each center the largest curvature magnitude of any model is at most $3.2$. Use $R=.298671$, strictly below the old $.298672$ bound. The result is a new complete motion with
$$
 D_0<2.986446,\qquad \operatorname{reach}\ge .298671>.1000088D_0,\qquad
 \delta_{\rm mat}>.300184D_0,\qquad \delta_{\rm E}>0
$$
at the same witnessing time for the last two quantities. It has a smooth fixed comparison giving **strictly less than 74.7482 ppm** on the entire sphere at all times. On one open disk about **every one of the six axis points** the comparison is exact for all times with the stated intrinsic and extrinsic curvatures. The continuous comparison required for the argument can here be chosen smooth throughout. This version leaves the rest of the mirrors subject to the global error estimate. The [common-grid construction](./R940-strong-saddle-crossings-and-a-round-polar-patch-on-the-whole-common-mirror-grid.md) imposes more exact data along the edges and has a different budget.

## Retaining a literal realized comparison

Take instead the [93 ppm motion with the realized comparison $H$](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md). Its inserted middle pose induces $H$. For any finite set of material labels include all their symmetry partners. On disks about them take the models to be that middle pose and use $R=.298671$. This fixes the whole middle pose and the original tensor $H$ and retains the strict 93 ppm estimate globally. On a common open neighborhood of the chosen set the new maps preserve $H$ exactly at every time. The old strict macroscopic tests are retained.

This is a finite-tolerance result. The disk sizes may depend on the slack in (1), the spacing of the prescribed labels and the old profiles. It does not give uniform neighborhoods in a sequence with error tending to zero. In particular it supplies neither convergence from matching a succession of finite grids nor an escape from the [anchored mirror obstruction](./R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md#certified-horizontal-loss-from-the-axis-of-the-realized-middle) for that $H$.
