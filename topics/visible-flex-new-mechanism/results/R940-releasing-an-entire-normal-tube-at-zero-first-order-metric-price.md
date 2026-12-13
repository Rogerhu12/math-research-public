# Releasing an entire normal tube at zero first-order metric price

**Proved.** Let $S$ be a compact connected embedded $C^{1,1}$ surface without boundary of reach at least $r>0$. Suppose:

* No ball of radius $r$ with open interior missing $S$ touches $S$ at two distinct points.
* Near each point the surface is either $C^3$, or has absolute principal curvatures essentially bounded by some number strictly below $1/r$ on a neighborhood. The latter bound need not be fixed across neighborhoods.
* Among the $C^3$ patches the sites with simultaneous principal curvatures $1/r,-1/r$ have zero one-dimensional Hausdorff measure.

For each $\epsilon>0$ there is a smooth compactly supported ambient field $V$ such that
$$
 \sup_S|V|<\epsilon,\quad \sup_{x\in S,\ |w|=1,\ w\in T_xS}|2 w\cdot DV(x)w|<\epsilon,
$$
yet on **every** unit tangent $u$ at every point and with **either** unit normal $n$,
$$
              L_V=-n\cdot DV n+2u\cdot DV u-r n\cdot D^2V[u,u]> 8/r.   \tag{1}
$$
In particular high-curvature zones of arbitrary nearby approximants, invisible in the limit, need no separate hypotheses. The constants in the field's higher derivative bounds are allowed to depend on $\epsilon$ and $S$.

If $S_j$ are smooth compact embedded surfaces converging to $S$ in Hausdorff distance, of reach at least $r_j\to r$ with $r_j>0$, then for all large $j$ and **all** sufficiently small $\sigma>0$
$$
        \operatorname{reach}\big((\operatorname{id}+\sigma V)S_j\big)
                                >r_j+2\sigma .                         \tag{2}
$$
The squared-speed change on these images is bounded in relative value by $2\epsilon\sigma$, the movement by $2\epsilon\sigma$. There are no assumptions on their parametrizations. One may use the same estimates uniformly for convex mixtures of a fixed finite list of fields with the corresponding strict inequalities at a common limit. We also give a stronger alternative to the last hypothesis below.

## Separation

Use the compact bundles of sites, tangent directions and oriented pairs $(n,u)$ in (1). Failure gives a positive measure $F$ on the last bundle, a finite tangential symmetric matrix measure $T$ and a finite vector measure $\lambda$ on $S$, such that
$$
          \int L_V\,dF+\int DV:dT+\int V\cdot d\lambda=0               \tag{3}
$$
for all ambient fields and $F$ is **nonzero**. Indeed separate the linear image $(L_V,2w\cdot DVw,V)$ from the open convex region specified by the three inequalities by Hahn–Banach. Choose the functional nonnegative on that region. Its first component is positive by varying the first argument upwards and cannot be zero, since the other two balls are centered at zero. Represent the remaining components by measures and push the directional term to $S$ with the indicated tensor weights. This also explains why arbitrary signs of the metric stresses are permitted. The identity extends to compactly supported $C^2$ fields.

The second-order argument of the [arc proof](./R940-a-focal-arc-cannot-carry-the-required-second-derivative-pressure.md) applies to (3). More explicitly the pushforward of $(v\cdot n)(e\cdot u)^2\rho(x)\,dF$ onto the line $e\cdot x$ has a locally bounded-variation density for every constant $v$, unit $e$ and smooth localization $\rho$. This follows by testing $V=\rho v f(e\cdot x)$ and integrating the resulting distributional identity twice. Hence the position measure weighted by $n\otimes u\otimes u$ vanishes on every zero-length set, by taking all $\rho$ on the inverse image of a projected null set and polarizing as there.

## Locating the pressure

On a $C^3$ patch choose local signed distance $\phi$, $N=\nabla\phi$. For $V=\rho\phi v$ the last two terms of (3) vanish and the first integrand is
$$
                 \rho(v\cdot N)(-1+r\,\mathrm{II}_n[u,u])
$$
where $\mathrm{II}_n$ is acceleration in the $n$ direction. Curvature is bounded by $1/r$. Taking $v\cdot N>0$ locally shows $r\mathrm{II}_n[u,u]=1$ at every support point. Contraction of the preceding tensor measure with the vector second form gives the projection of $F$ divided by $r$. In particular no mass lies over the exceptional zero-length set.

On a patch with strict essential curvature bound $k<1/r$ use $V=\rho\phi_\eta v$ with $\phi_\eta$ a smooth mollification of the local signed distance in space. In a smaller patch covering the support of $\rho$ its gradients converge uniformly, and $\|D^2\phi_\eta\|\le k+o(1)$ at the surface by the parallel-form estimate $k/(1-k|t|)$ almost everywhere on the tube, as in the [signed distance proof](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md). Thus the last two terms tend to zero. With $\rho\ge0$ and $v\cdot N>0$, the upper limit of the first integral is at most $\int\rho(v\cdot N)(-1+rk)\,dF$. Indeed the cutoff derivatives in the tangential Hessian term multiply either a vanishing value or a vanishing tangential first derivative, and $|n\cdot v|=v\cdot N$ there. This excludes all pressure on this patch.

## Eliminating the pressure without a size bound on the focal set

It remains to work on smooth-enough patches avoiding simultaneous opposite saturation. Take a patch so small that the pressure only uses the choice $n=N$ if it is present. Extend $V=fN$ constantly along normals with a normal cutoff. For $f$ of class $C^2$ and compactly supported on the patch the contribution is
$$
                  L_V=-r\nabla_S^2 f[u,u]-f/r
$$
on the support by the [rolling-center calculation](./R940-principal-and-asymptotic-transport-on-arbitrary-closed-contact-sets.md). Both other terms in (3) are zeroth order in $f$. For the map $C=x+rN$, $DC(u)=0$ and $\nabla^2_S C[u,u]=0$ there, by Codazzi and maximality of the curvature in the transported direction. Consequently the identity for $f$ remains true with every integrand multiplied by the same $\chi(C)$, for arbitrary smooth $\chi$.

The inverse foot as a function of the center on this compact localized image is continuous by uniqueness. Thus by equality of the pushed measures one can use the function $f(x)=\rho(x)|x-p(C)|^2/2$ with the foot $p(C)$ **held fixed in differentiating**, expanding into the ordinary tests $\rho,\rho x_i,\rho |x|^2$ with center-dependent multipliers. Values and first derivatives vanish, whereas the Hessian in direction $u$ equals $\rho$. This gives $\int\rho\,dF=0$. All graph and field constructions in this step require only three derivatives of $S$. The countable patch cover now contradicts nonzero $F$, proving (1).

## The reach assertion and uniformity

Orient the normal so that the signed numerator of the price $a=2r_j n\cdot (y-x)/|y-x|^2$ is nonnegative. On sequences with $a\to1$ one necessarily has $|x-y|\to0$, by the no-double-contact assumption, passage of the ball inequalities to limits, and compactness. Limits of $n$ are normals and limits of the unit chords are tangent. The negative derivative of the price at $\sigma=0$ therefore tends, after extraction, to the expression (1), by the [ambient chord expansion](./R940-isolated-focal-points-can-be-released-even-at-the-tube-threshold.md). Hence for some fixed threshold $\eta>0$ the negative derivative is $>6/r$ at every price above $1-\eta$ on all late images. The Taylor remainder for the signed price is uniformly $O(\sigma^2)$ there. On other chords the absolute price increases at most by $O(\sigma)$ uniformly. Both assertions follow by subtracting the affine part of the field at the first point in the numerator, leaving $O(|x-y|^2)$ even on shrinking chords. Thus for sufficiently small $\sigma$ all new prices in the old units are at most $1-4\sigma/r$. This proves (2). The position and squared-speed estimates follow from (1), convergence of the tangent planes and the exact quadratic expansion of lengths. The fields give ambient diffeomorphisms for these small $\sigma$. The argument is uniform on finite convex mixtures by compactness and linearity of the derivative and zeroth-order tests.

## A weaker exception test in four derivatives

On patches of class $C^4$ the simultaneous set need only contain **no regular open arc**. Indeed after the rolling-center step the remaining $F$ is concentrated on simultaneous sites. They lie locally on regular $C^1$ arcs. To see this, write $B=-DN$. At a simultaneous point the eigenvalues are simple and extremal, so in their orthonormal eigenframe each derivative of either diagonal entry in a parallel frame vanishes. The full symmetry of $\nabla\mathrm{II}$ then gives $\nabla B=0$. But the commutator of covariant derivatives of $B$ is the commutator of the curvature endomorphism with $B$ (expand the two covariant derivatives on a test vector and subtract). On the tangent plane the former endomorphism for an oriented orthonormal pair is a quarter-turn times the nonzero Gauss curvature up to sign. It does not commute with the two distinct eigenvalues. Thus some component of $\nabla B$ has nonzero derivative, proving the local arc assertion by the implicit function theorem.

If any pressure remains there, the contraction with the second form shows the tensor projection is nonzero on some arc patch. Localize and project onto a direction with nonvanishing derivative along the arc so the weighted scalar projection is nonzero. Such a choice exists by polynomial dependence on the direction, exactly as in the arc proof. A nonzero bounded-variation density contains an interval in its support. The inverse on the containing arc then gives a regular subarc of simultaneous sites, a contradiction. This proves the stated weakening.

This theorem is a one-sided first-order sensitivity result. It does not claim that increasing the tube by a fixed finite amount is free in metric error.
