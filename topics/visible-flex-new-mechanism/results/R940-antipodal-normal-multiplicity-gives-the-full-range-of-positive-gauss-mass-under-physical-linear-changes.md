# Antipodal normal multiplicity gives the range of positive Gauss mass under physical linear changes

Let \(X\) be an oriented compact smooth immersed surface in three-space, \(N\) its unit normal and \(P(X)=\int (K_X)_+\,dA_X\). At a regular value \(n\) let \(m_+(n)\) count the material preimages with \(K>0\). Put \(b(n)=m_+(n)+m_+(-n)\). Then
\[
 \overline{\{P(LX):L=L^\top>0,\ \det L=1\}}
   =2\pi[\mathop{\rm ess\,inf} b,\mathop{\rm ess\,sup} b].
\]
For an unbounded essential supremum the upper end means arbitrarily large finite values. Every value strictly between finite or infinite endpoints occurs at a nonsingular positive matrix. A matrix at ordinary finite condition number need not achieve either endpoint.

Indeed, set \(A=L^{-T}\). The new oriented normal is \(An/|An|\). Its Jacobian on \(S^2\) is \(1/|An|^3\), as follows by taking the scalar triple product of the image normal and the two normalized tangent derivatives. The area formula on the original positive sheets therefore gives
\[
             P(LX)=\int_{S^2}m_+(n)|An|^{-3}\,d\sigma(n).
\]
Here \(m_+\) is integrable, by compactness and the area formula. The kernel is even and has integral \(4\pi\); this gives both bounds. For any unit \(e\) take \(A_\lambda\) with eigenvalue \(\lambda\) in direction \(e\) and \(\lambda^{-1/2}\) on its orthogonal plane. As \(\lambda\downarrow0\) the even kernel concentrates at \(e,-e\), with mass \(2\pi\) at each. To justify this for integrable multiplicity, restrict to each hemisphere. The kernel depends decreasingly on spherical distance from its pole and tends uniformly to zero outside each fixed pole cap. By layer-cake, its contribution inside the cap is a positive weighted average of averages over smaller centered caps, plus the outer boundary value times the cap integral. At a Lebesgue point of \(m_+\) all sufficiently small cap averages approach \(m_+(\pm e)\), while the outer boundary value tends to zero. Almost every antipodal pair has this property. Approaching the essential extremal values and using the connectedness of the positive determinant-one matrices proves the formula. Continuity along each compact path follows by dominated convergence.

There is an explicit derivative using all three world coordinates. For \(A=\exp(sE)\) with \(E=E^\top,\operatorname{tr}E=0\), the derivative at zero of \(P(\exp(-sE)X)\) is
\[
 -3E:\left[\int_{K>0}NN^\top K\,dA\right]_0 ,
\]
where the subscript removes one third of the trace. A nonzero traceless matrix on the right gives both increasing and decreasing physical directions. For a changing sphere with a uniformly transverse root, the implicit scalar root continues over its parameter interval. The range for an individual surface gives no bound on the condition number, rate, or existence of that particular continuation for a family.

On a closed oriented embedded sphere write \(\mathcal A\) for area and \(M=\int H\,dA\) with \(H\) the half trace of \(dN\). After a chosen physical linear change, let \(A_L,M_L\) be its two Steiner moments. Fix target \(A_*,M_*\) and suppose both \(M_*^2-4\pi A_*\) and \(M_L^2-4\pi A_L\) are nonzero with the same sign. For
\[
 s=\sqrt{\frac{M_*^2-4\pi A_*}{M_L^2-4\pi A_L}},\qquad
 d=\frac{M_*-sM_L}{4\pi},\qquad
 Y=sLX+d\,N_{LX},
\]
the area and mean-curvature integrals of \(Y\) are exactly \(A_*,M_*\) whenever the parallel remains on the orientation-preserving nonsingular branch \(s+d k_i(LX)>0\) for both principal curvatures. Indeed, on that branch \(M(Y)=sM_L+4\pi d\) and \(\mathcal A(Y)=s^2A_L+2sdM_L+4\pi d^2\). The normal map is unchanged by the last two operations. Thus the positive Gauss mass retains its previously selected value. Embeddedness and tube radius must also be checked on this physical world. In particular a nearly focal parallel or a badly conditioned linear change can spoil the geometry. The actual Cartesian derivatives needed to check are
\[
 dN_{LX}=|L^{-T}N|^{-1}(I-N_{LX}N_{LX}^\top)L^{-T}dN,\qquad
 dY=sL\,dX+d\,dN_{LX}.
\]
These also give both signed principal curvatures and the full material metric. All three scalar integrals leave the shear and the intrinsic curvature distribution to be matched.

The [physical two-step sphere program](../scripts/r940_change_the_antipodal_gauss_multiplicity_weights_of_the_actual_two_step_sphere_and_restore_both_steiner_integrals.py) acts on its literal source coordinates, preserving the initial surface, and reconstructs its two actual endpoint mark sets and complete spatial derivatives after the affine change and both normalizations.


On a closed oriented sphere the degree-one identity gives one unavoidable positive preimage almost everywhere. Hence, with $c$ the condition number of the linear map, the excess $P-4\pi$ lies after the change between $c^{-2}(P-4\pi)$ and $c^2(P-4\pi)$. This follows also by computing the minimum and maximum of the positive normal Jacobian: for singular values $a\le b\le d$ of $L^{-T}$, these are $ab/d^2$ and $bd/a^2$. They are bounded by $c^{-2}$ and $c^2$, respectively. For the [actual two-step sphere](R940-two-physical-sheets-over-one-gauss-disk-can-move-inside-the-unchanged-convex-hull-on-an-exact-linear-area-level.md#the-complete-normal-tube-of-the-two-step-normal-field-sphere), the certified initial positive mass exceeds 15.05676709 and the half-time value is below 14.00603573. With its initial shape fixed, equal positive mass at half time requires a linear condition number above 1.31523. If both shapes are changed by linear maps, at least one condition number exceeds 1.14683. These conclusions hold after the regular parallel and scaling operations above because they preserve the resulting Gauss maps. They quantify how far a search confined to this physical family must move to meet this necessary condition for an exact common metric.


## The two-step sphere at 17 fitting and 33 independent times

All 17 fitting times had a scalar root along the traceless normal quadrupole. On the working quadrature the largest absolute positive-mass error was $2.132\times10^{-14}$; the greatest Frobenius norm of the logarithmic normal matrix was 0.516315. The full correction left the positive real Steiner normalization or its regular parallel branch at an intervening check. Its positive Gauss target alone did not supply a usable full world. For fractional corrections, the interpolated logarithm defines an actual smooth-in-space physical position at each tested time. The independent test used 33 times, the order-81 moment rule, all three metric components against this sphere's fixed initial tensor, both signed terminal witnesses, and both principal curvatures on a rotated angular grid.

| Fraction of the proposed logarithm | Maximum positive Gauss mass difference | Maximum absolute log metric eigenvalue | Maximum normalized focal value | Smaller signed surplus |
|---|---:|---:|---:|---:|
| 0 | 1.108117 | 0.516924 | 0.993149 | 0.00430442 |
| 1/2 | 0.618454 | 1.790513 | 1.901747 | −0.04887330 |
| 1/8 | 0.997185 | 0.729137 | 1.059097 | −0.00650236 |
| 1/32 | 1.081099 | 0.541079 | 1.004734 | 0.00174040 |
| 1/64 | 1.094667 | 0.523716 | 0.998857 | 0.00303355 |

At 1/64 the other signed surplus was 0.48411016, the least support beyond the working tube radius was 0.28364749, and both independently reconstructed Steiner integral discrepancies were below $10^{-13}$. It was the largest of the tested nonzero fractions to pass the finite geometric checks. Its complete metric error was higher than the initial movie's error. No all-time tube certificate follows for these new positions from the old two-step certificate. The work shows why a direction chosen solely to correct a global curvature integral should be combined with physical changes controlled by the metric and the tube. The full numerical controls and all rejected checks are in run `48927725368`, artifact `16596508252`, ZIP SHA-256 `5c7af33b1e50020edd363c5c8838018e61b24e2639b3b8329ce14feb28ae9acf`.
