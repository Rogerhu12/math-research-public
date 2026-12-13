# R3370. Remove the mark modulus at transverse parabolic contacts

**Proved.** In the criterion of R3326 on the fixed R2151 and B metrics one may replace **all** its half-Hölder conditions on marked lines at parabolic points by the following geometric condition on each limiting isometric immersion $X$.

* Where a limiting mark at $k=0$ has zero normal curvature, the second form has rank one and its null line is transverse to each incident one-sided arc of $k=0$. At an isolated zero only rank one is needed.

Keep the hypotheses on compactness, geometric margins, simple marks of each sign on their closed projections, orthogonality at opposite contacts, chamber support and reflections. On $k<0$ retain the local half-Hölder condition of R3326 on the two **asymptotic** lines. No quantitative modulus of the marked directions is required anywhere. The conclusion is the same uniform relative decrease for sufficiently small positive error. A continuous limiting normalized strain with simple extreme eigenspaces therefore needs no derivative or Hölder test on its eigenlines in this version.

The difficulty concerns a possible contribution to the integrated sign test from finer and finer scales along $k=0$. We compare the potentials at two unrelated smoothing scales before using the normal curvature equation on the complement.

## A strip bound

Assume a nonzero averaged equilibrium as in R3190. Use $m,n$ for the positive and negative projected masses, $\mu=m+n$, and $U,V$ for their unit world marks. Each direction is continuous on its projection by closedness and simplicity. Write $u,v$ for the corresponding material directions. The flux is the world-vector-valued material current
$$
 U\otimes u\,m - V\otimes v\,n .
$$
It has zero divergence and $|L|m=|N|n$ for the normal curvatures of the respective marks. As in R3290, $\mu(B_h)\le Ch$ uniformly.

Let $Z=\{k=0\}$. Then for fixed $R$,
$$
 \mu\{d(p,Z)<Rh\}=O_R(h).                                      \tag{1}
$$
Use the finite arc decomposition of R3274 and the one-sided regularity of R3326. Near an incident arc take a smooth defining coordinate $x$, extending the arc through its endpoint by the regular analytic level curve if needed. At a single mark on $Z$ there is only one sign nearby and that mark must be null on its support. At a double mark with one null direction the other normal curvature is nonzero by rank one. In both cases the null direction crosses the arc. Choose a fixed world vector $b$ with the signed $x$-flux of this direction, tested against $b$, strictly positive. The other sign has arbitrarily small mass relative to the first in a small box by the normal equation. Thus the scalar $x$-flux dominates $c\mu$ on that box. If neither mark is null the masses are comparable, and at least one direction crosses the arc. Choose $b$ to give positive signed flux on that direction and annihilate the other one at the center. Again shrink the box. This argument may use a different $b$ on each incident arc.

On a smaller box the projection of this nonnegative flux onto $x$ has bounded density. Indeed insert a smooth nonnegative cutoff equal to one on the smaller box. The distributional derivative of the pushforward is a finite measure by the divergence equation applied to the cutoff times a function of $x$. In one dimension this gives a locally bounded BV density. A finite cover and the linear ball bound at the isolated points prove (1).

## Comparing the primitives

Let $Y$ be the mean-zero BV potential of R3190, so that $dY$ is the flux written as a one-form by contraction into the oriented area element, with the density included only once. Use the same rotational smoothing $Y_s$. For $0<s\le h$ and $p$ within $2h$ of $Z$ we claim
$$
 |Y_s(p)-Y_h(p)|\le C,\qquad
 |(Y_s-Y_h)(p)\times dY_j(p)|\le o(1)\,\mu_j(p)
 \quad(j=s,h),                                                  \tag{2}
$$
where $\mu_j$ is the positive round kernel average. The little-oh is uniform as $h\to0$, independently of $s$.

Here are details of the oscillation estimate used to prove this. On a small coordinate box choose a linear functional $b$ and an open cone of constant coordinate directions $e$ such that
$$
 \partial_e(b\cdot Y)\ge c\mu,\qquad |dY|\le C\mu .
$$
For a single sign choose one nonzero transverse component. For two signs choose a direction transverse to both and prescribe the two signs of the world functional separately. These inequalities persist locally by continuity. They give
$$
 {\rm ess\,osc}_{B_h(p)}Y\le C h^{-1}\mu(B_{Ah}(p))               \tag{3}
$$
with a fixed enlargement $A$. To see this, first smooth by ordinary local positive convolution at radius $\epsilon<h$. Take two independent directions in the interior of the cone. Along either direction the norm of the derivative is controlled by the positive derivative of $b\cdot Y$. A translated parallelogram of these directions starting at a common lower corner and ending at a common upper corner encloses the ball. Every point is joined to the corners by monotone segments. Each corner value of $b\cdot Y$ is bounded on the appropriate side by an average on a ball of radius comparable to $h$ beyond that corner in the cone. The difference of these averages is bounded as in (3) by the $L^1$ Poincaré inequality on an enlarged ball. This proves (3) on passing to Lebesgue points. If $|\Pi dY|\le\delta\mu$ there, the same segment argument gives (3) for $\Pi Y$ with an additional factor $C\delta$. These estimates apply to the difference of any two local positive averages, in particular the two rotational averages.

Consider any sequence of evaluation points converging to $p_0\in Z$. If a supported mark at $p_0$ is null, then on shrinking boxes all flux directions of its sign approach a fixed world line. The other sign is absent or is $o(1)$ times the first as measures, by rank one and the normal equation. Project away from the fixed line in the refined (3), and apply the same projection to $dY_j$. The linear growth estimate gives (2).

In the remaining supported case both normal curvatures are nonzero. Then $\mu(B_{Ah}(p))/h\to0$ even with centers moving to $p_0$. Otherwise dilate about the moving centers by $1/h$, dividing the pushed masses by $h$. A subsequence converges locally weakly on the plane, with nonzero total limiting measure on a fixed compact ball, and still with linear growth on every ball. The flux coefficients converge to constants, and the two limiting masses are proportional by the normal equation with positive finite ratio. The two constant world vectors are independent and the two material directions are independent. Thus the divergence equation says that both independent directional derivatives of the same limiting measure vanish. Constant area measure violates linear growth at infinity unless zero. This contradiction and (3) give (2). Outside the support there is nothing to check. Sequential compactness makes the estimates uniform.

## Removing the exceptional strip

Choose a Lipschitz cutoff $\chi_h$ equal to one within $h$ of $Z$, zero outside distance $2h$, with slope at most $2/h$. For a chamber $C$ with support center $p_C$ put
$$
 J_j=(X-p_C)\cdot(dY_j\times dY_j)
$$
in the convention of R3190. The difference of the two vector-valued two-forms inside this pairing is
$$
 d\big[(Y_s-Y_h)\times(dY_s+dY_h)\big].
$$
The boundary term on each mirror is zero since both potentials and their tangential derivatives are normal to that mirror in world space. Integration by parts, (1) and (2) now give
$$
 \left|\sum_C\int_C\chi_h(J_s-J_h)\right|
 \le C(1+h^{-1})o(1)\,\mu\{d(p,Z)<4h\}=o(1).
$$
One can rescale the kernel radii by a fixed common constant to ensure support within the indicated balls. At scale $h$, like-sign pairs contribute $o(1)$ on this strip: their coefficients are uniformly $o(1)$ and $\int_{\mathrm{strip}}\mu_h^2=O(1)$ by (1) and linear growth. Mixed contributions are nonpositive for small $h$ by R3190. Hence
$$
 \sum_C\int_C\chi_h J_s\le o_h(1) \quad\text{uniformly for } s\le h. \tag{4}
$$

Fix $h$ and apply the estimates of R3326 with weight $1-\chi_h$ to the complementary integral. Its closed support stays away from $Z$, so only cases 1 and 3 of that proof occur. Choose the absorption coefficient strictly below half the uniform mixed coefficient $c_0>0$ of R3190. The full integral is $o_s(1)$ by R3190. Thus (4) and the preliminary like-sign bound of R3326 give
$$
 \int(1-\chi_h)m_s n_s=O_h(1).
$$
This gives the dyadic opposite-mass estimate locally on the open set $1-\chi_h>0$ by exhausting it with compact subsets. The tangent-measure argument of R3326 then makes the half-Hölder comparison term tend to zero in the weighted integral: use the same pointwise result wherever the weight is positive, move the weight from the averaging center to the first mark at cost $O_h(s)$ times the bounded comparison integral, and apply dominated convergence. Where the weight vanishes no pointwise claim is needed. The absorbed terms retain their original weight. Consequently
$$
 \limsup_{s\downarrow0,\ s\ {\rm dyadic}}
 \int(1-\chi_h)m_s n_s\le (2/c_0)o_h(1).
$$
For any fixed compact set off $Z$ take $h\downarrow0$ after this estimate. The mixed product vanishes there, also for the smaller local kernels by R3290. This removes mass at all double points with both curvatures nonzero off $Z$, and proves the same local contradiction on the negative-curvature rectangles as in R3290. On $Z$ neither sign has mass by (1). The normal equation and the seam and vertex argument of R3274 therefore exclude the remaining common divergence. Testing a single sign with the immersion contradicts nonzero equilibrium. R3242 gives uniform relative descent under the stated hypotheses.

The transversality concerns the **limiting** second form. The initial curvature computation alone does not certify it. The argument does not quantify the starting threshold or show that repeated corrections stay in the compact class.
