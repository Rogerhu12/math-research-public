# R2597. One scalar per antipodal meridian closes both physical poles before the exact material registration

**Proved.** Every single-axis projection in R2593 also has a physical construction using one scalar per complete material semicircle. It first adjusts the *length* of an actual curve whose two endpoints and two endpoint collars agree with the old curve. It then registers arclength to the prescribed initial speed. The physical image whose curvatures must be checked is therefore available before the final registration. The scalar bound $|\sigma|<2.1\,10^{-5}$ holds independently of the lengths of the chosen meridians, giving an extension to centrally symmetric material charts of large distortion. On the R2593 chart the final position is within $4.4\,10^{-5}$ of the original R2151 movie. This construction alone prescribes one directional speed.

Use the preliminary physical map $Z$ for the chosen poles from R2593. Along a semicircle from $p$ to $-p$ use its normalized physical arclength $u\in[0,1]$, total length $L$, tangent $T$, target length element $dl_0$ and target length $L_0$. We have $|dl_0/dl-1|<\eta=8\,10^{-9}$. Choose a $C^3$ symmetric cutoff $0\le w(u)\le1$, equal to 1 on $[10^{-6},1-10^{-6}]$ and zero near both endpoints. Define
$$
 W=\int_0^1w\,du,\quad C=\frac1W\int_0^1 wT\,du,\quad
 B=\int_0^1w|T-C|^2du=W(1-|C|^2).
$$
For real $\sigma$ the actual physical curve is
$$
 P_\sigma(u)=Z(p)+L\int_0^u [T+\sigma w(T-C)]\,dv.
$$
The correction has zero integral over $[0,1]$. This gives the original positions near *both* endpoints, even before imposing a scalar equation. For $|\sigma|\le.001$, $|T+\sigma w(T-C)|\ge1-.002$, so the curve is regular at every material label.

**Uniform calibration.** In the R2593 preparation every world position has radius $>.33079$ and $<16.58$. Let $P=Z(p)$ and project onto the line spanned by $P$. The semicircle meets the perpendicular plane through the origin, at a point of norm at least $.33079$. The two endpoint chords to that point give
$$
 L\ \ge\ 2\sqrt{|P|^2+.33079^2},\qquad
 1-\left|\int_0^1 T\,du\right|^2
 =1-4|P|^2/L^2\ \ge\frac{.33079^2}{16.58^2+.33079^2}>.000397 .
$$
The difference between $C$ and $\int T$ has norm at most $2(1-W)$, and $1-W\le2\,10^{-6}$. Thus $B>.000387$. This lower bound uses the chord geometry and works for arbitrarily long semicircles.

Write $\ell(\sigma)=\operatorname{length}(P_\sigma)/L$. Then $\ell(0)=1$, $\ell'(0)=B$, and differentiating the Euclidean norm gives
$$
 0\le\ell''(\sigma)\le\frac{\int w^2|T-C|^2du}{1-2|\sigma|}
 \le\frac{B}{1-2|\sigma|}.
$$
On $|\sigma|\le.001$ we have $\ell'(\sigma)>.998 B$. Since $|L_0/L-1|<\eta$, there is a unique solution in this interval of $\ell(\sigma)=L_0/L$, and $|\sigma|\le\eta/(.998B)<2.1\,10^{-5}$. The implicit derivative bound is independent of $L$. At the opposite longitude the original tangents occur in reverse arclength order and the same scalar is obtained by uniqueness. Thus the family remains antipodal.

Now advance along $P_\sigma$ from the common pole until its traversed length is the target arclength from the same material pole. Its strictly positive speed and total length $L_0$ give a diffeomorphism of each closed meridian interval and define the new position $Y$. In particular its meridional Gram is exactly that of $F_0$ and its image is the union of the curves $P_\sigma$. At the initial time $\sigma=0$ and the registration is identity.

**Position and joins.** For every $u$ the original-parameter position change is at most $L|\sigma|\sqrt B$, by Cauchy–Schwarz. The arclength discrepancy from the target at the *same parameter* is at most $\eta L+L|\sigma|\sqrt B$, by the reverse triangle inequality on the speed. The additional Euclidean displacement due to registration is at most this discrepancy. The combined change relative to $Z$ is bounded by
$$
 \eta L\left(1+\frac{2}{.998\sqrt B}\right).
$$
For $L<51$ this is less than $4.21\,10^{-5}$. Adding the preliminary position perturbation of R2593 gives the stated bound relative to $F_t$ and preserves the fixed-initial quotient displacement margins.

The physical curves agree with $Z$ near both poles. There the remaining operation only registers radial arclength. In a regular disk radius $r$ the two polar metrics agree to first order, so their radial speeds differ by $O(r^2)$ with the same orders of angular derivatives as in R2593. The arclength shift, and hence the radial parameter shift, is $O(r^3)$, with first radial derivative $O(r^2)$ and second derivative $O(r)$. Twice differentiating the implicit arclength equation in longitude gives the corresponding angular estimates. Thus both polar two-jets of $Y$ agree with $Z$. Away from the poles, the primitive, its length, the implicit scalar and the final positive-speed inverse are $C^2$ by the matching-seam and dominated-convergence argument of R2593. In the length calculation one may work directly in the original meridian parameter with integrand $|T+\sigma w(T-C)|\,dl$. Its second longitude derivative only uses the old third jets contracted with the meridian direction, including on coincident seam arcs. The original compact finite-cell time dependence gives the same strong spatial-$C^2$ continuity. The meridianwise registration here is a global diffeomorphism of the punctured material sphere fixing the longitudes. The polar estimates extend it with identity first jet at each pole. Thus if the pre-registration physical map is an embedding, its full-image reach is exactly that of the registered map.

[R2593 vector endpoint construction and nine-direction metric test](R2593-nine-physical-meridian-normalizations-and-a-uniform-full-metric-test.md) · [R2249 original reach budget](R2249-a-uniform-spatial-C2-neighborhood-with-the-full-fine-sphere-tube.md).
