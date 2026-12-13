# R3406. Cover flat vertices and transverse flat contacts by a local product estimate

**Scope correction and strengthening.** In R3394 and R3402 the graph argument begins with $f_{vv}$ separated from zero at a tangency. The simple-zero test of R3326 alone gives rank one there under $o(\sqrt h)$ control of the second derivatives. Neither general Dini continuity nor mere continuity implies that modulus. Thus the original wording about keeping rank one at the exceptional vertices was insufficient. Both statements now specify the assumption at all parabolic null marks. At transverse points the original R3370 comparison likewise used rank one.

Here is a replacement avoiding the rank test at the vertices and at all transverse contacts. Under the remaining assumptions of R3402 it suffices that the following set is **at most countable** in each limit:

* Points of open parabolic arcs with zero entire second form and at least one mark tangent to the arc.

Keep the finite subdivision and include any exceptional points in the point argument below. There is no requirement to isolate these points or control their accumulation. In particular rank one at all marked points of the **open** arcs is sufficient. As in R3402 the conclusion is uniform small-error relative descent. The proof adds a two-sign estimate that does not use second derivatives of the limit beyond continuity.

## A product bound at a smaller radius

Use the alleged equilibrium, masses $m,n,\mu=m+n$, bounded primitive $Y$ and rotational smoothing of R3370. Work on a fixed compact subset of a coordinate box, with enlarged balls still in the box. The mass in every ball of radius $h$ is at most $C h$. For each fixed $0<\epsilon<1$ and all sufficiently small $h$ we have uniformly in the center $p$
$$
 \iint_{\substack{z\in B_{Rh}(p)\\ |z-z'|\le D\epsilon h}}
     dm(z)\,dn(z')
 \le C\epsilon^2 h\,\mu(B_{Lh}(p)),                              \tag{1}
$$
where $R,D$ are fixed, $L$ can be chosen sufficiently large and $C$ does not depend on $\epsilon$. Either order of signs is allowed. This estimate applies at points with two null directions as well.

To prove it dilate by $1/h$ about any sequence of centers and divide masses by $h$. Pass to weak limits on enlarged balls. Where both masses can occur the limiting center has two marks. The two world directions are independent, so the divergence equation with frozen coefficients makes each limiting measure constant in its own material direction. At a missing sign the product is zero. Otherwise, in the two independent constant directions as coordinates, on a sufficiently large rectangle the limits are
$$
 ds\,d\sigma(t),\qquad d\tau(s)\,dt .
$$
This follows by testing the separate distributional derivatives, including if either transverse measure has atoms. On a smaller rectangle containing the tested balls the product of the masses of pairs within $D\epsilon$ is bounded by $C\epsilon^2$ times the product of the two masses on the larger rectangle. Integrate the two Lebesgue variables for each pair of transverse parameters. The constants are uniform by orthogonality and chart bounds. The larger rectangle lies strictly inside $B_L$. One of the two masses is bounded by linear growth. If the larger ball masses divided by $h$ tend to zero, the asserted inequality follows directly by bounding the product by the square of the total mass. Otherwise pass to a subsequence on which that denominator has a positive limit. Use upper semicontinuity on the compact set of tested pairs and lower semicontinuity on the enlarged open ball, taking $C$ strictly larger than the limiting bound. This proves (1) by contradiction, with the threshold in $h$ allowed to depend on $\epsilon$.

## Cutoffs costing arbitrarily little

A radius-$h$ point cutoff with support in $B_{2h}$ has a slope bounded by $C/h$. So does a strip cutoff in the $2h$ neighborhood of a compact piece of a parabolic arc on a box where both marks, whenever present, are transverse to the arc. In the strip case localize by any fixed smooth weight supported in the box. There the mass of every fixed-factor enlargement of the strip is $O(h)$. Indeed choose a world functional making the signed flux in the transverse direction strictly positive for each present mark by independence, shrinking the box first. This bounds the whole mass by a constant times that projection. R3370's bounded BV pushforward argument applies. Thus for either kind of cutoff the mass of the enlarged support is $O(h)$. Use nonnegative weights with values at most one.

For the global chamber sum $\mathcal J_s(\chi)=\sum_C\int_C\chi J_s$, both cutoffs satisfy
$$
 \limsup_{h\downarrow0}\limsup_{s\downarrow0}\mathcal J_s(\chi_h)\le0. \tag{2}
$$
One may multiply by any fixed nonnegative smooth cutoff. In the point estimate the coefficient of a fixed multiplier derivative will vanish as $h$ tends to zero.

In fact put $r=\epsilon h$, take $s\le r$ and use R3370's Stokes comparison of $Y_s,Y_r$. The boundary terms on mirrors still vanish. Project the difference of the two averages off the world direction at a positive source $z$ of $dY_s$ or $dY_r$. On the ball of radius $Dr$ about this source the projected variation of $Y$ is bounded by
$$
 C\big(\omega(Dr)\mu(B_{Dr}(z))+n(B_{Dr}(z))\big)
$$
with a modulus tending to zero, by continuity of the positive line on its closed projection. R3370's projected oscillation inequality, increasing $D$ if necessary, bounds the projected difference by this expression divided by $r$. For clarity, the scalar monotone function in the cone proof can be chosen to have variation bounded by this same expression. On a two-mark box choose a constant functional vanishing on the positive direction at the source and strictly positive on the signed negative contribution in the smaller common cone. To it add a sufficiently large constant times $\omega(Dr)$ times the functional of R3370 positive on both contributions. Its cone derivatives then dominate the projected derivatives, up to a uniform constant, while its total variation has the asserted bound. On a one-sign box the ordinary projected version suffices. The same holds with the signs exchanged. A finite cover makes the constants uniform. A smooth rotation of the source frame adds at most $O(r)$ by boundedness. Inserting the kernels of the two derivatives and integrating first in the target gives bounded kernel mass per source. Thus the cost after the cutoff derivative is at most
$$
 C(\omega(Dr)+r)+
 \frac C{hr}\int_{\text{enlarged support}}\!\!
    \left[n(B_{Dr}(z))\,dm(z)+m(B_{Dr}(z))\,dn(z)\right].
$$
For the point cutoff use (1) once. For the strip cover by radius-$Rh$ balls spaced at distance comparable to $h$ along the arc, so the $Lh$ enlargements have bounded overlap and total mass $O(h)$. The displayed cost has upper limit $O(\epsilon)$. Terms with a fixed derivative in place of $1/h$ vanish.

At the coarse radius $r$ the mixed coefficient is nonpositive by R3190 for sufficiently small $r$. The like coefficients are $o(1)$ while $\int_{\operatorname{supp}\chi_h}\mu_r^2=O(h/r)$ by linear growth. First let $s\downarrow0$, then $h\downarrow0$ for fixed $\epsilon$, then $\epsilon\downarrow0$. This proves (2).

## Countable exceptional set

Add the finite vertices and isolated mirror intersections to the stated exceptional set. The resulting set is compact because the marks are closed and the tangent varies continuously along each open arc. Given any fixed compact test set off the parabolic set and a target error $\delta>0$, enumerate the exceptions. At the $i$th point choose a smooth point cutoff, equal to one on an open neighborhood, supported away from the test set. Multiply by the product of the complements of all previously chosen cutoffs. By (2) its upper limiting cost can be made below $2^{-i}\delta$ for $i$ starting at one. The neighborhoods cover the compact exceptional set, so some finite initial segment suffices. This argument does not interchange an infinite sum with a smoothing limit.

On the remaining compact arc portions, a flat point with marks has only transverse marks. Use (2) on those boxes. Where the second form is nonzero use the rank-one arguments of R3370 and R3394 with R3402. In the latter argument (6) of R3394 is used only in a box where the nonvanishing second-form component stays bounded away from zero. A finite partition and the same order of collar limits as there give an upper cost as small as desired beyond the point error. All finite point cutoffs are held fixed until those estimates have been taken. R3382's complementary sign test therefore still forces the mixed ball product to vanish on the prescribed compact set after $\delta\downarrow0$. The exceptional points carry no mass by linear growth. The transverse strips carry none on their central arc and R3394 handles the remaining tangencies. The local contradiction and R3242 now apply as before.

The argument does not assert that the set of flat tangential marks is countable for every limit.
