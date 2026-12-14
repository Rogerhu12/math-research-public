# A pointwise nonstretching tube release at arbitrarily small integrated price

**Proved.** Take an exact $C^{1,1}$ pose $S$ of the [chosen polynomial middle metric](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) with reach at least $0<r\le .2987721$ and without antipodal contacts at $r$. For **every** $p<\infty$, $p\ge1$, and $\epsilon>0$ there is a smooth compactly supported ambient field $V$ such that
$$
 \begin{aligned}
  L(V)&>8/r &&\text{on every signed focal and actual tight chord record},\\
       \operatorname{sym}D_{\rm tan}V&<0 &&\text{at every site},\\
    \|V\|_{L^p(S)}+\|\operatorname{sym}D_{\rm tan}V\|_{L^p(S)}&<\epsilon .
 \end{aligned}                                                     \tag{1}
$$
The second line is strict negative definiteness on both tangent directions. In particular for sufficiently small positive $h$ the deformation $\mathrm{id}+hV$ strictly shortens **every** tangent of the actual surface and increases the guaranteed reach to at least $r+2h$, while its displacement and Gram change cost arbitrarily little per unit step in $L^p$. This upgrades the [two-sided finite integrability conclusion](./R940-every-finite-integrability-metric-price-vanishes-at-the-exact-poses-of-one-fixed-middle.md). It does not assert a small pointwise lower strain loss.

## Tangential stress on a contact arc

Use the notation of the [two signed finite measures](./R940-a-gap-above-the-most-negative-curvature-splits-the-two-focal-pressure-operators-into-finite-measures.md), with the full ambient identity for arbitrary finite symmetric tangent stress $T$, vector load $\lambda$ and nonnegative pressure $F$. As there, replace actual pairs by focal pressure at unchanged total mass. We claim the **vector** identity
$$
          \int DV:dT+\int V\cdot d\lambda=\int N\cdot V\,dH .         \tag{2}
$$
Indeed in the separate scalar equations use $f(x;c)=(c-x)\cdot V(x)/(\sigma r)$ with center held fixed. This is a finite sum with allowed Borel center multipliers. Its value is $N\cdot V$ and its operator value is
$$
            B_\sigma f=-L(V)-(\sigma/r)N\cdot V.
$$
The extra term cancels on summing the two measures, proving (2).

In particular the rows of $T$ have finite measure divergence in ambient space. We give the two elementary consequences needed here.

* $|T|$ vanishes on sets of zero length. For a compact such set, its projection $P$ on each coordinate axis has Lebesgue measure zero. Choose smooth functions between zero and one, equal to one on $P$, supported on shrinking neighborhoods of $P$ of lengths tending to zero. Test the row equation against a primitive of each such function of that coordinate times an arbitrary smooth spatial test. The primitive, taken from $-\infty$, tends uniformly to zero. Dominated convergence shows the corresponding row component restricted to the inverse image of $P$ vanishes as a measure. Do this for every component and use inner regularity.
* On the interior of a smooth arc the restriction of each row is tangent. In a short local piece take a smooth function vanishing on that arc and multiply by a smooth cutoff to a tube of radius $\eta$ about it, and by an arbitrary compactly supported test there. The function is $O(\eta)$ in the tube, its cut-off gradient is bounded, and the limiting gradient is the original gradient on the arc and zero elsewhere. The row equation thus eliminates both normal directions. Symmetry now gives on the arc
$$
                       dT=\tau\,v\otimes v\,ds ,
$$
where $s$ is arclength, $v$ the unit tangent and $\tau$ integrable there.

On a contact arc of sign $\sigma$, the normal derivative along it is $- \sigma v/r$. Therefore (2) implies, as restricted measures on the interior of the arc,
$$
                     H= -(\sigma/r)\tau\,ds + N\cdot\lambda .        \tag{3}
$$
To justify the trace with the possibly singular stress outside this arc, take smooth approximations $W_i$ of a Lipschitz extension of $N$, uniformly convergent on $S$ with bounded derivatives. Use $V=fW_i$ in (2). The terms differentiating $f$ vanish in the limit by tangency. Any weak-star limit of $DW_i:dT$ equals $H-N\cdot\lambda$ and has a common bound by a constant times $|T|$. Convergence thus holds against bounded Borel tests by continuous approximation in $L^1(|T|)$, including restriction to the arc. Along the arc the longitudinal derivatives converge weak-star in $L^\infty(ds)$ by integration by parts and uniform convergence. This proves (3) even for accumulating arcs.

## A signed price and separation

By [uniform finiteness at each positive length](./R940-uniformly-finitely-many-long-contact-arcs-across-all-exact-poses-and-radii.md) the genuine open arcs form at most a countable family. They are disjoint by the [arc price theorem](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md). The hypotheses there hold by the strict curvature gap and the short-arc property. Indeed the closed sets of feet are spherically convex and, without antipodes, lie in open hemispheres. Compactness bounds angular lengths away from $\pi$ on this pose. If $\lambda$ is absolutely continuous in area, equation (8) of that theorem with (3) gives exactly
$$
          F(1)=\sum_{\rm arcs}\int_0^{r\ell}
          \left(\frac{\cos(s/r-\ell/2)}{\cos(\ell/2)}-1\right)\tau(s)\,ds.
                                                                    \tag{4}
$$
Here $\ell$ is angular length. The weight is nonnegative and bounded. Thus a nonpositive singular tangent stress plus any area density cannot fund positive pressure.

If (1) were infeasible, separate the linear image of ambient fields in the product of continuous record values, continuous symmetric tangent blocks, and the two $L^p$ spaces from the specified open convex region. Annihilation gives a pressure identity with $F\ge0$, $T=-P+T_0\,dA$ for a positive semidefinite matrix measure $P$, and $\lambda$ absolutely continuous. The signs follow from upward closure in the record values and downward closure in the tangent blocks. Equation (4) gives $F=0$. Even with this zero component a separator is impossible: the field $V=-a x$ near the compact surface, for sufficiently small $a>0$, belongs strictly to the remaining three open requirements. Its image under a functional ignoring the record values must then be strictly on the open side, contradicting annihilation.

Finally strict negativity has a uniform margin by compactness, giving actual shortening after the quadratic change of the Gram matrix is included. The uniform chord argument in the [signed penalty proof](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md) applies to the field and all sufficiently nearby surfaces with guaranteed radii tending to $r$. It gives the stated tube gain. Both integrated costs follow by expansion of the deformation, with an arbitrarily small extra tolerance for the quadratic term.
