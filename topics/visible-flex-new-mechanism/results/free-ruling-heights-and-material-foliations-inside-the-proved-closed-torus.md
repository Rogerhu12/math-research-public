# Free shoulder heights and transverse material coordinates on the proved closed torus

Take the genuine \((s,u,z)\) tube of the [width \(0.11\) theorem](a-continuum-of-wider-closed-tori-with-the-exact-ribbon-and-full-diameter-control.md), with \(i=0.015,\ Z=0.045\) and \(0.06\le w\le0.11\). Let \(z_0(s,u)\) be the root of the unchanged analytic entropy surface on the two outer collars. The true rulings are \(X(s,u,z)=\gamma(s)+uB(s)+zN(s)\).

Any single-valued \(C^2\) height \(z(s,u)\) on the waist such that \(|z|<Z\), equal to zero on the protected ribbon and equal to the two-jet of \(z_0\) at the two outer rims, gives a closed embedded \(C^2\) torus by graph replacement. At a rim the value and the first two transverse derivatives as functions of \(s\) suffice whenever the required mixed derivatives exist. The tangential two-jets then agree by differentiation along the rim. The straight interpolation between the old and new heights stays strictly in the same injective tube, has a single graph on each fiber, and fixes the exterior. This proves embeddedness and topology for every intermediate height.

The full diameter has the same certified upper \(9651569049619/4398046511104\) as the entropy surface, even when the new heights overshoot both zero and the old roots. Every shoulder point is within \(0.045\) of its \(P(s,u)\). The certified bounds for the unraised ribbon are \(1.96\) for two of its points and \(1.92\) for its distance to any old surface point, throughout the entire range of \(w\). Therefore two changed points have distance \(<2.05\) and a changed point and an unchanged point have distance \(<1.965\). Both numbers are below the analytic upper bound. The genuine marked displacement budget is preserved.

### An explicit endpoint interpolation and its regularity

For sign \(e=\pm1\), set \(\ell=w-i,\ t=(eu-i)/\ell\), and let \(h=z_0(s,ew),\ v=e\partial_u z_0(s,ew),\ a=\partial_{uu}z_0(s,ew)\). The polynomial
\[
 Z_H=(10t^3-15t^4+6t^5)h+(-4t^3+7t^4-3t^5)\ell v+
                 \tfrac12t^3(1-t)^2\ell^2 a
\]
matches exactly the protected zero two-jet and the three outer transverse data. If a globally bounded height is needed before evaluating \(Z_H\), choose a smooth scalar map \(\sigma\) equal to the identity on \([-0.0421,0.0421]\) and taking values in \((-0.045,0.045)\). Such a map can be obtained by integrating a smooth positive even function equal to one on that first interval and with its two tails of integral less than \(0.0029\) apiece. The true outer height obeys \(|h|\le0.012134/0.289<0.0421\), so \(\sigma(Z_H)\) preserves its entire prescribed two-jet.

To retain all mixed regularity of the periodic material flow, one can use a smooth cutoff identically equal to the analytic root on a collar of the outer seam, and identically zero near the inner seam. Blend a bounded candidate with those two heights by convex weights strictly inside the tube. The old root over the small outer collar has the required bound and the protected height is zero. The root over any fixed true collar is \(C^2\) in \(s\), smooth in \(u\), with all those mixed derivatives continuous, by the mixed implicit-function argument for the analytic entropy potential. In particular the prescribed \(h,v,a\) in the interpolation are \(C^2\) in \(s\). This is a construction for this Frenet input, not a claim about arbitrary \(C^2\) surfaces.

### Joint changes at the same actual stored labels

Let \(Y(s,t)=X(s,t,z_b(s,t))\) be a fixed true flat-ended shoulder of width \(w\). Instead of evaluating the entropy potential at different parameter labels whenever the leaf registration changes, use two scalar perturbations at the original labels
\[
 Y_{v,\psi}(s,t)=Y(s,t)+v(s,t)N(s)+\psi(s,t)B(s)
                 =X(s,t+\psi(s,t),z_b(s,t)+v(s,t)).
\]
Assume both perturbations vanish to the required order at both rims and on the protected ribbon. If \(1+\psi_t>0\) and \(\sup|z_b+v|<0.045\), this is precisely one of the genuine embedded height graphs above. For fixed \(s\) the map \(t\mapsto t+\psi(s,t)\) is strictly increasing and fixes both endpoints. The new transverse material field is \(f=t\) in the displayed parametrization. Thus the physical shape and the choice of its material leaves can be moved together. The unchanged analytic exterior retains the previously constructed continuation of \(f\) when the perturbations vanish near the outer seam or their mixed jets there match. Smooth perturbations flat to all orders preserve the mixed \(C^2_s C^\infty_t\) property needed by the [global ribbon phase](a-global-periodic-material-flow-on-the-actual-closed-torus-with-prescribed-ribbon-phase.md).

For \(w=0.06\), the already certified graph estimate gives \(\sup|z_b|<0.003584/0.397<0.0091\). One may conservatively impose \(\sup|v|\le0.034\). A finite mode space with uniform bounds is obtained on each shoulder by using real longitudinal Fourier modes of sup norm one and the transverse modes
\[
 b_j(t)=\exp\!\left(4-\frac1{t(1-t)}\right)(2t-1)^j,\qquad 0<t<1,
\]
extended by zero at and beyond the endpoints. Here \(t\) in the last display is the unit shoulder parameter. One has \(\|b_j\|_\infty\le1\), \(\|b'_j\|_\infty\le16+2j\). For the exponential envelope this follows from \(x=1/[t(1-t)]\ge4\) and \(e^{4-x}x^2\le16\). If the sum of the absolute height coefficients is \(\le0.034\) on each side, and the sum of \((16+2j)|c_j|/\ell\) over the registration coefficients on either side is \(\le3/4\), all choices are inside the certified domain.

At a fixed previously sampled parameter the new first and second spatial derivatives follow exactly from the old first and second spatial derivatives by differentiating \(vN+\psi B\). For example
\[
 \delta Y_{ss}=v_{ss}N+2v_sN'+vN''+
                 \psi_{ss}B+2\psi_sB'+\psi B'',\quad
 \delta Y_{st}=v_{st}N+v_tN'+\psi_{st}B+\psi_tB'.
\]
The stored numerical frame measurements are a way to evaluate trial instances of these formulas. They do not replace the true Frenet frame in the theorem. Writing \(D=\sqrt{EG-F^2}\) for the new two-dimensional area density, the normalized leaf-flow input needs
\[
 E_t=2Y_s\!\cdot Y_{st},\quad F_t=Y_{st}\!\cdot Y_t+Y_s\!\cdot Y_{tt},\quad
 G_t=2Y_t\!\cdot Y_{tt},\quad D_t=(E_tG+EG_t-2FF_t)/(2D).
\]
These evaluate the whole cumulative density \(E/D\), its transverse derivative, and the physical fields \(Q=E/D^2,\ C=F/(D A)-p_t\) at the same labels. No new entropy root evaluation is inherent to a shape trial in this class.

### Full curvature test at a true point

In the physical ruling coordinates on any height graph write \(\nu=(Y_u\times Y_s)/|Y_u\times Y_s|\). Its coefficient \(\sigma=\nu\cdot N=(1-\kappa z)/|Y_u\times Y_s|\) is positive throughout the verified tube. Write \(J\) for the first fundamental form. The second fundamental form is \(B^0+\sigma\,\partial^2 z\), where
\[
 B^0_{ss}=\nu\cdot(P_{ss}+zN''+2z_sN'),\qquad
 B^0_{su}=\nu\cdot(P_{su}+z_uN'),\qquad B^0_{uu}=0 .
\]
Therefore at fixed height and first derivatives the exact two-sided curvature constraint \(|\kappa_1|,|\kappa_2|\le k\) is the matrix interval
\[
 (-kJ-B^0)/\sigma\ \preceq\ \partial^2 z\
                  \preceq\ (kJ-B^0)/\sigma .
\]
The same constraint can also be evaluated directly from the perturbed tangent vectors and second derivatives in \((s,t)\), with no inversion of the transverse relabeling. A global reach certificate must in addition control remote normal chords. Free initial metric design, sampled principal curvatures and the global diameter bound each address a different part of the closed-motion problem.
