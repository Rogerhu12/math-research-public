# R1734 — Simultaneous elliptic point norms on all but a prescribed set of directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-simultaneous-elliptic-point-norms-on-all-but-a-prescribed-set-of-directions.md)。以下保留全部证明正文。

# Simultaneous elliptic point norms on all but a prescribed set of directions

Use the coefficient-$225$ elliptic curve, $F=\mathbf Q(\sqrt{-11})$, and a zero-excess bicyclic pencil $D$ as in [the rational normal curve theorem](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md). Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim_{\mathbf F_p} S$, and $B_s/F$ for the cyclic subfields. The actual initial point Kummer line of a direction $s$ is $kY_s$, where $k=\mathbf F_p$. Choose a set $I$ of at most $d$ directions. Write point lattices completed at $p$ and let $P\in E(F)^\wedge$. There is one point $Q\in E(D)^\wedge$ satisfying
$$
               N_{D/B_t}Q=P\qquad\hbox{for every }t\notin I             \tag{1}
$$
if and only if the Kummer class of $P$ modulo $p$ belongs to $\sum_{s\in I} kY_s$ in $\operatorname{Sel}_p(E/F)$. All sums here use the actual old Kummer vectors. For $P\in pE(F)^\wedge$ the sum over the empty set already suffices. A primitive negative point never satisfies (1) for $|I|\le d$.

In particular, by choosing the closed pencil, one can prescribe two independent primitive positive rational point classes so that the least size of the exceptional set $I$ for the first is **one**, and for the second it is **$d-1$**. For either point equality (1) holds as an equality of completed rational points in all the stated fields at once.

## Recovering and constructing the point

Choose a rotation $g\in G=\operatorname{Gal}(D/F)$ that acts nontrivially on all $B_s$ with $s\in I$. This is possible since $d<p+1$. Let $\lambda_s=g|_{B_s}-1$. For each $s\in I$ choose a primitive generator $Q_s$ of the trace-zero $\mathbf Z_p[\zeta_p]$-lattice on that field. Normalize the vector of its $\lambda_s$-point Kummer class to be $y_s\in kY_s$. In the common field there is the exact identity of $p$-Kummer classes
$$
           \operatorname{res}_{D/F}y_s
                   =\operatorname{Kum}_{p,D}\big((p/\lambda_s)Q_s\big).       \tag{2}
$$
Indeed in the split model of the cyclic augmentation variety take a $\lambda_s$-division point of the tuple of $Q_s$. Its $p$-multiple is $(p/\lambda_s)Q_s$ as a tuple. Evaluation in the identity elliptic coordinate sends the diagonal kernel to $E[p]$ by the identity, proving (2). The quotient $p/\lambda_s$ is an integral endomorphism of this cyclotomic point lattice.

In rational point space over $\mathbf Q_p$ write a tuple as the sum of a base component and its nontrivial isotypic components indexed by $s$. The norm to $B_t$ is $p$ times the projector onto the base and the $t$-component. If (1) holds, its rational base component is $P/p$ and its only possible other components are those in $I$. The lattice $\bigoplus_{s\in I}\mathbf Z_p[\zeta_p]Q_s$ in this latter rational subspace is saturated in $E(D)^\wedge$. To see this, choose a direction $t\notin I$; all the terms lie in the relative norm kernel $M$. Their first reductions in $M/(g_t-1)M$ for a generator $g_t$ of $\operatorname{Gal}(D/B_t)$ are independent by the first-reduction formula of [the sharp point-lattice theorem](../notes/2026-12-10-the-actual-common-heegner-trace-gives-the-sharp-elementary-divisors-of-the-points-in-every-direction-of-the-closed-pencil.md). If an element of this pure rational subspace has a uniformizer denominator, multiplying by the smallest positive uniformizer power clearing it gives a nonzero relation among these reductions. This proves saturation in $M$, and the relative kernel itself is saturated in the full point group.

Consequently $(g-1)Q$ has integral coordinates on each line, and $Q$ has the shape
$$
                  Q=P/p-\sum_{s\in I} a_s Q_s/\lambda_s
                       \qquad (a_s\in\mathbf Z_p[\zeta_p]).                    \tag{3}
$$
For the right side of (3) to be an integral point is exactly that $P-\sum a_s (p/\lambda_s)Q_s$ be divisible by $p$ in $E(D)^\wedge$. Its Kummer condition is
$$
              \operatorname{res}_{D/F}\operatorname{Kum}_p(P)
                =\sum_{s\in I}\bar a_s\,\operatorname{res}_{D/F} y_s.
$$
Only $\bar a_s\bmod\lambda_s$ enters, by the diagonal identification. Restriction on $H^1(F,E[p])$ is injective because there is no $p$-torsion over the $p$-extension $D$. This proves necessity. Conversely the same formula with any lifts of the coefficients produces an integral completed point. For every unselected $t$ its trace is precisely $P$. Only the point components on the selected lines can appear in (3). This proves sufficiency and gives explicit simultaneous lifts in terms of actual primitive points.

## A rational tangent and its exact number of exceptions

In zero excess the scalar factor in the Pfaffian formula is a nonzero constant. One can orient the rational normal curve so that its point at $s=0$ and a tangent vector there are the classes of two given independent positive rational points modulo $p$. We give the initial construction to account for the choice of pencil. Select a basis of $S$ whose first two vectors are these two Kummer classes. In its dual basis $e_0,\ldots,e_{d-1}$ prescribe the initial linear form $\ell_0=-e_{d-1}$ and quadratic restriction $\sum_{i=0}^{(d-4)/2}e_{2i+1}\wedge e_{2i+2}$ on its kernel. First prescribe $\ell_0$ by the split first-form theorem. The remaining fresh directions of zero first form allow any value of the restricted quadratic at this point: its quadratic part has arbitrarily large rank under any nonzero scalar functional on the alternating target, by the mixed prescription with zero first form. The finite-dimensional quadratic Fourier argument of the rational normal curve theorem then gives the desired value even in the presence of the linear cross term. Because $\ell$ is fixed, on its kernel this is independent of extension of the quadratic representative. The resulting direction is minimal by the constant scalar factor. Starting there, perform the rational normal pencil construction in this chosen basis. The $p$ finite directions now have projective columns $(1,s,\ldots,s^{d-1})$ and the point at infinity is the last basis vector.

The first rational class uses only $s=0$ and is nonzero. The second is the vector $(0,1,0,\ldots,0)$. Pair a column with a polynomial of degree at most $d-1$, evaluating it at the corresponding point; at infinity use its degree-$(d-1)$ coefficient. The tangent vector reads its coefficient of $s$. For any set of at most $d-2$ points, choose a polynomial vanishing on the set with nonzero first coefficient. If zero belongs to the set, take the product of the simple linear factors for the finite points in it. Otherwise multiply this product by $s$. If infinity belongs to the set the degree is at most $d-2$, as required. This rules out every such set by (1).

To attain $d-1$, let $s_i$ be distinct nonzero finite points with $\sum_i s_i^{-1}=0$. Since $d$ is even, one may take the inverses $1,2,-3$ and $(d-4)/2$ additional distinct opposite pairs disjoint from these three and their negatives. The hypotheses $d-1\le(p-1)/2$ and sufficiently large $p$ guarantee enough pairs. The unique equation of their $(d-2)$-plane is furnished by the polynomial $\prod_i(s-s_i)$. Its first coefficient is zero by the inverse sum, so the tangent vector is in that plane. Formula (3) gives a single point with all the required norms. Thus the sharp number of necessary exceptional directions measures the original residual Selmer dimension in simultaneous point norms. This identity in one chosen pencil gives no independent upper bound on $d$ as $p$ varies.
