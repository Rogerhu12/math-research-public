# Four optical derivatives on the complete twelve-group inverse

At the actual R607 field, use either of the two original positive-order shooting exteriors leaving 37383 or 37548 coordinates, respectively. They retain the mean, both physical polar responses, the three controls, the gauges and the phase in their original locations. On each exterior let $D_j=|j|$, $S=2^{77}$, and
$$
                 w(j)=\max(1,|j|/S)^4 .
$$
For the **raw** complete-cap matching operator $M$ the following estimates hold in either orientation:
$$
 \|wM^{-1}w^{-1}\|<454.102,\qquad
 \|D^4M^{-1}D^{-4}\|<6.492\,10^{77}.
$$
These are bounds on the same exterior for every allowed optical source. The older complete-cap regularity estimate used a graph norm comparable to $(1+2^{-230}D)^4$. Here $w$ increases like $2^{-308}D^4$ above $S$. The separate finite Schur equations, and uniform inversion along a nonlinear neighborhood, still require their own estimates. [Twelve original physical groups](../results/R634-twelve-angular-groups-with-both-true-polar-reactions.md)

The prescribed $K\ge20001$ load of the 360-cosine material field has the following direct correction. Hold the remaining finite coordinates at zero and solve **all** of the chosen exterior rows together, including every infinite return. The height is the actual initiating physical boundary height added by this exterior solve. Angular measures are normalized, and $X=3\theta$.

| Launch | Optical $\|x\|_2$ | Optical $\|wx\|_2$ | Material $\|Y\|_{L^2_X}$ | Material $\|Y\|_{H^{1/3}_X}$ |
|---|---:|---:|---:|---:|
| South | $3.193108\,10^{-21}$ | $2.467583\,10^{-20}$ | $2.063416\,10^{-16}$ | $2.583044\,10^{-8}$ |
| North | $2.958115\,10^{-21}$ | $2.285984\,10^{-20}$ | $1.911561\,10^{-16}$ | $2.392948\,10^{-8}$ |

The inhomogeneous one-way solution already includes the starting forced conormal, both regular disks and the complete opposite cap on the arrived height. The columns used to correct its receiving row solve the homogeneous equation with their full true launching Poisson conormals. All original interior equations and old polar-cut rows remain satisfied. Reactions on the finite complement change by the original full cross block. [Actual one-way source and all its optical orders](2026-12-10-e68bc6c3-R633-the-complete-one-way-tail-shooting-row.md)

## The original two-independent-trace comparison

Let $P_o$ be the original R619 mask and $M_o$ its identity-extended raw operator. Its cap interfaces retain the independent traces of that theorem. Put $N=2^{72}$. The principal angular diagonal commutes with $w$. For a shift by $m$, the relative weight change is at most $4|m|e^{4|m|/S}/S$. This follows from $w(j)/w(k)\le(1+|j-k|/S)^4$ in both directions. The four signed foot-multiplier slots have Fourier coefficients bounded by $10^{12}e^{-.00042|m|}$. The original summation of their two signs now costs at most
$$
 \frac{32\,10^{12}}{S(1-e^{-.00021})^2}<.004803792 .
$$
Angular translations, reflection, all angular projections, and the other diagonal multipliers commute with $w$.

For the three remaining operators on the square $D\ge N$, retain the original norms $.005123800,\ 1.155(.002436),\ 1.187\,10^{-14}$ and cone ratios $2.01,1.015,16$. The weighted layer argument applies unchanged: $w(Rt)\le R^4 w(t)$, and the absolutely continuous density $(w^2)'(t)$ is zero below $S$ and at most $8(1+t)^7$ above $S$. For a block of norm $b$ the conjugation error costs $(R^4+1)b+10^{-12}$, with the original exponential summation on the part outside its cone. The low-to-very-high and reverse rectangles use the same exponential estimates as before; both finite squares, including their doubly counted intersection, have $w=1$ identically since $32N=S$. In particular the entire old upper bill .094559081 is an upper bound for these non-multiplier costs. The same bounds apply after adjunction, using the opposite signed contours and the two transposed rectangles. The weak inverse norm of $M_o$ is below $8.761801$. With $c=.094559081+32\,10^{12}/[S(1-e^{-.00021})^2]$, its $w$-inverse costs at most $I=8.761801/(1-8.761801c)<67.710$. Truncating the increasing weights at a constant preserves all ratios and layer bounds; monotone convergence gives the assertion on the graph domain. [Three separate signed cones and the original weak inverse](2026-12-08-e68bc6c3-R619-shifted-four-derivative-matching.md)

## Returning both complete cap interfaces

Identity-extend the new $M$ as well and put $K=M-M_o$. The two finite complements lie below $H=2^{48}$. The exact difference in equations (1) and (2) of the R619 complete-cap comparison consists of the finite identity change, the two mask differences, and two ordered changes at the inner cap interfaces. The latter pass through the actual $Q_oD^{-1}Q_o$ at the north or the south port. This identity keeps the cap of the arriving height in one factor and the cap of the launching data in the other; all intervening propagation remains complete.

In $(w-I)K$, each finite-output term vanishes. For the other terms the enhanced output lies strictly above $2^{77}$ and one end of its unlimited arm lies below $H$. Use the old R607 complete opposite-cap rectangular estimate and the separate same-cap translation for a cap alone. The unweighted reverse arm costs less than $2^{200}$. The original proof on dyads with $t\ge64H$ bounds the forward rectangle after weighting by a polynomial of degree four by
$$
 10^{50}(1+2t)^{10}e^{-.000047t}\le e^{-.000037t}.
$$
Indeed even the new weight $w(2t)\le(1+2t)^4$ fits this same degree budget: the only $t$-dependent prefactor in the full R607 rectangle is $1+t$, while its input terms are bounded by $(1+H)^2\sqrt{2H+1}$. The separated cap additionally costs the original two halfweights, already included in degree ten. The logarithmic derivative and the first-value check at $64H$ are unchanged. The resulting dyadic sum beyond $2^{77}$ is less than $2^{-600}$, in either genuine direction. There is one single finite-input arm and two products, whence
$$
              \|(w-I)K\|\le k=(1+2\cdot 2^{200})2^{-600}.
$$
The low part of $K$ is bounded separately by the original finite-end estimates. Consequently $wK$ takes all weak inputs into the unweighted space, allowing the old $w$-regularity to be applied to $M_o x=f-Kx$ first. [Exact identities and every original cap arm](2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.md)

Now let $z=(w-I)x$ and $\widehat M_o=wM_ow^{-1}$. The exact equation is
$$
 \widehat M_o z=(w-I)f-(w-I)Kx-(\widehat M_o-M_o)x .
$$
The weak norm of the new solution is at most $50\|f\|$. With $\eta=1+I(c+k)<7.727839$, this gives
$$
              \|wx\|\le\eta\|x\|+I\|(w-I)f\|.
$$
Thus $50\eta+I<454.102$. On this exterior $D\ge24576$; the two comparisons between $w$ and $D^4$ cost $(S/24576)^4$ in product. The estimate concerns the raw matching row before the R548 northern left change.

## The specific source and the actual material angle

The complete positive Wronskian row of the one-way solution has norm below $r=1.106125\,10^{-22}$ or $1.024721\,10^{-22}$. At $J=10^6$ its tail costs $4.375\,10^{-285}$, and above any $t\ge J$ the same original certificate bounds it by $4.375\,10^{-285}(t/J)e^{-.000843(t-J)}$. This is a bound on a whole restricted norm. The source under $w-I$ vanishes below $S$; on each dyad from $S$ multiply this tail by $w(2t)\le(1+2t)^4$ and sum. The result is less than $10^{-200}$. The Wronskian row passes to the original raw equation by the diagonal phase of modulus $1/\sqrt3$, identical on every positive order. Its adjoint in the reverse orientation has the same modulus. Applying the previous two inequalities gives the first two columns of the table.

For $0\le s\le4$, weighted Hölder on the same solution gives
$$
 \|(1+D)^s x\|\le(S+1)^s\|x\|^{1-s/4}\|wx\|^{s/4}.
$$
The real trace conversion uses $Y(X)=[m^{-1}d(D)^{-1}x](Z(X))$, with $d(j)^{-1}<(1+j)^{1/6}/.44$. On the original material and label circles $X_Z<3.2,\ Z_X<7.2$. Composition costs at most $\sqrt{3.2}$ on $L^2$ and $\sqrt{3.2}\,7.2^{1/3}$ on $H^{1/3}$, by changing measure at orders zero and one and interpolating. Multiplication by $m^{-1}$ costs 2 on $L^2$; on $H^1$ with **input** supported on this exterior it costs $2+4000/24576$, using the bound 4000 for $|\partial_Zm^{-1}|$. Interpolating also on the restricted input Hilbert couple is valid since the Fourier projection is contractive in both endpoint norms. Its output is the entire material series. The total $H^{1/3}$ multiplier before $\|(1+D)^{1/2}x\|$ is below 16.116. Taking $s=1/6,1/2$ gives the last two columns. This trace argument neither truncates the returned physical angular field nor assumes the rest of the finite parameters vanish in the final physical solution. [Original coordinate conversion and signed slow row](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md)


[Preceding estimate](2026-12-10-e68bc6c3-R633-the-complete-one-way-tail-shooting-row.md).

Sources: [r634_whole_four_derivative_graph.py](r508_physical_material_integral/r634_whole_four_derivative_graph.py). Run the linked Python calculation with no arguments. Regenerated numerical output SHA-256 d63af330b5c6ef93925d1a778fdc22beedf5ff3f9b3bdf03abf021d94e8a6c8a.
