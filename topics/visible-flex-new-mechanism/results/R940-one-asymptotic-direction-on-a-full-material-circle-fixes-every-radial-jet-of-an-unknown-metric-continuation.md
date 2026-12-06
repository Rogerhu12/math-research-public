# A full material circle can determine all jets of the unknown radial metric

Consider two oriented regular collars written in the same material angular coordinate \(u\in\mathbb R/2\pi\mathbb Z\) and inward unit geodesic coordinate \(s\geq0\). Each has its own metric
\[
g_i=ds^2+R_i(s)^2du^2,\qquad R_i(0)>0.
\]
Suppose their position, first derivatives and second derivatives coincide on the **entire** circle \(s=0\), in these coordinates with a common continuous normal. The radius \(R_i\) away from the circle is a design variable. Write \(L=b_{ss}\), \(M=b_{su}/R\), \(N=b_{uu}/R^2\). Assume \(N(0,u_0)=0\) for at least one \(u_0\), and that the set where \(N(0,u)\ne0\) is dense on this circle.

If the two collars are smooth up to the circle from their own sides, all their radial Taylor coefficients of \(R,L,M,N\) agree there. The same conclusion holds through every order for which the derivatives in the proof exist. If both collars are one-sided real analytic in these same material coordinates, their germs coincide, including their actual spatial embeddings after alignment at the circle.

## Recovering derivatives from the circle

With \(p=R'/R\), Gauss and the two Codazzi equations are
\[
 K=LN-M^2,\quad R''=-RK,\qquad
 N_s=M_u/R+p(L-N),\quad M_s=L_u/R-2pM .
\]
The common two-jet fixes \(R,R',L,M,N,K,R''\) on the circle. Suppose the radial coefficients of \(L,M,N,K\) agree through order \(j-1\), \(j\ge1\). The scalar Jacobi equation already fixes \(R\) through \(j+1\). Differentiate both Codazzi equations \(j-1\) times. All terms on their right sides now coincide, including the angular derivatives of the lower-order common traces. Hence \(N_j,M_j\) agree, with a subscript denoting a radial derivative. Differentiating Gauss \(j\) times and taking the difference leaves
\[
 \Delta K_j=N(0,u)\,\Delta L_j(u).
\]
The left side is independent of \(u\). At \(u_0\) it vanishes. On the dense complement of the zero set \(\Delta L_j=0\), and continuity supplies the remaining points. This determines \(K_j,L_j\), then \(R_{j+2}\). The analytic assertion follows from equality of the convergent Taylor series locally along the compact circle. The Gauss–Weingarten equations for the common metric and second form recover the same immersion from its aligned initial frame and position.

For an arbitrary candidate rim, the first radial derivative \(K_s\) is already prescribed at every zero of \(N\) by
\[
 L\{M_u/R+p(L-N)\}-2M\{L_u/R-2pM\}.
\]
In particular, unequal values at two such zeros rule out even a smooth one-sided radial continuation with those prescribed rim traces.

## The reversed minimal return

For \(g_{\mathrm W}(z)=z^6\), \(\omega=c z^{-2}dz\), each material latitude of the reversed five-wave annulus has ten simple zeros of \(N\). The original minimal immersion extends across either retained latitude and supplies one analytic comparison. Thus even a freely designed analytic radial metric at a retained latitude must start with the original metric and original second form throughout a neighborhood. The same holds for the three-wave \(g_{\mathrm W}=z^4\) return with six zeros. The conclusion uses the true entire latitude and its common geodesic radial registration. The topological count on a wavy essential curve alone supplies no radial coordinates of this kind.

A smooth metric may still depart by a function flat to every order at the rim. A merely \(C^2\) inscription only fixes the initial data at the orders actually available. The existence of a thick bridge from either minimal rim to a prescribed different circular end stays open. The earlier fixed-metric rotational-collar theorem has different initial data and includes the fully characteristic rotational latitude. The present calculation concerns a nonrotational spatial rim and an unknown radial metric.

[Minimal return and signed balls](R940-near-pair-normal-ball-certificates-on-one-sided-radial-minimal-annuli-only-use-curvature-up-to-the-actual-outer-cut.md) · [Zeros on essential circles](R940-every-simple-essential-boundary-of-a-nonaxisymmetric-radial-minimal-annulus-meets-asymptotic-directions.md) · [Rotational collar theorem](R940-a-flat-or-horizontal-circular-interface-propagates-rotational-symmetry-through-finitely-many-one-sided-analytic-material-bands.md).
