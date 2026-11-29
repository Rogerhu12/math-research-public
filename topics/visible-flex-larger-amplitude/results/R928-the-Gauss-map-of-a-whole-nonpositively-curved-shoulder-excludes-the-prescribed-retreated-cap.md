# R928. The Gauss map of a whole nonpositively curved shoulder excludes the prescribed R920 cap at every positive phase

There is no \(C^2\) exact immersion of the complete upper shoulder into its R920 cap, middle and two rigid end traces at any one positive phase. This conclusion already holds for a single axial side. It does not require an isometric path, a curvature-radius bound, or a choice of the R921/R923/R925 transverse shooting field. The obstruction also applies to the R926 scalar system with its full true boundary data. The two strong Codazzi equations and the terminal second forms constructed there remain valid. The remaining Gauss equation cannot vanish everywhere for this prescribed input.

## One real material rectangle and its initial spherical image

Use the positive axial side of the complete upper concave long arm, from a cut inside the left rigid horizontal guard to the corresponding cut inside the right rigid guard. Include the full left and right halves, the true straight central material guard and every \(u\in[0,L]\) between the middle and the cap. These cuts are actual open rigid regions with the motions prescribed in R915, R920 and R921. Denote this closed rectangle by \(Q\), with \(s\) the original increasing upper section arclength and \(u\) the entire outgoing geodesic radial coordinate. As in R926 take the continuous normal \(N=T\times W\) with \(T=P_u\) and \(W=P_s/H\) on the original and on an exact candidate. This corresponds to the domain orientation \((u,s)\).

In original world \(xz\)-coordinates \(t_0=(\cos\theta_0,\sin\theta_0)\), \(j_0=(\sin\theta_0,-\cos\theta_0)\); enter both vectors with zero \(y\)-component. From the left true rigid end through the middle of \(Q\) to the right rigid end, \(\theta_0\) increases from \(-\beta\) to \(\beta\), \(\beta=1.22<\pi/2\), with the specified constant guards and isolated clock endpoints. The initial formula is
\[
 P_0=\gamma_0+d(u)j_0+(B+p_r(u))e_y,\qquad
 H=1+c(s)d(u),\quad c(s)=\partial_s\theta_0\ge0,\quad
 g_0=du^2+H^2ds^2.
\]
Here \(d'=\sin\alpha,\ p_r'=\cos\alpha,\ \alpha(0)=0,\ \alpha(L)=\pi/2\), and \(\alpha'>0,\ \cos\alpha>0\) for every \(0<u<L\). Its actual Gauss curvature and signed/unsigned areas are
\[
 K_0=-c(s)d''(u)/H=-c(s)\alpha'(u)\cos\alpha(u)/H\le0,\qquad
           \int_Q |K_0|\,dA_0=2\beta=2.44,\quad
           \int_Q K_0\,dA_0=-2\beta .
\]
At every \(s\) in a strictly concave interval \(K_0(s,u)<0\) all the way up to the cap boundary from inside. The initial normal image lies in the compact spherical sector
\[
 \mathcal S_0=
 \{(\cos\alpha\sin\theta,-\sin\alpha,-\cos\alpha\cos\theta):
             0\le\alpha\le\pi/2,\ -\beta\le\theta\le\beta\}.
\]
In particular its only point on the great circle \(n_z=0\) is \(-e_y\). The strict angle bound at the two real initial arm ends is used here. Excising either increasing-cap or decreasing-cap part, or including a positive-curvature return at a geometric end in this rectangle, would change the argument.

## The prescribed normals on all four sides

On the middle side \(u=0\), \(T=e_y,\ W=\gamma_t'\), so every middle normal has \(n_y=0\). The actual full deformation of this trace through all phases is in the same fixed great circle. At both outer angular cuts \(s=s_{\rm left},s_{\rm right}\), the whole physical radial edge comes from its prescribed rigid chamber. The right pose is the identity and the left is a translation. The two normal curves are therefore exactly the original spherical arcs, from their horizontal \(j_0(\pm\beta)\) to \(-e_y\). Their normals are independent of phase at every radial material mark.

The top side \(u=L\) must have the same normal as the actual full positive cap along the marked rim. If \(E=x_0+d_L\sin\theta_0\) is its real original horizontal abscissa, \(C(X,z)=(f_c(X),B+p_*-G(X),z)\), then
\[
 T=DC(j_0),\qquad W=DC(t_0),\qquad
                 N(E)=(\sin\phi(E),-\cos\phi(E),0),                               \tag{1}
\]
where \(\phi(X)=\operatorname{sign}(X)\lambda(\tau)W_{\rm cap}(|X|)\), \(0<\lambda(\tau)\le1\) for every positive phase. The support on the positive half is the actual open interval \(X_0<X<X_2\), with \(X_0=.012\). This entire cap normal edge and its time homotopy are confined to \(n_z=0\). In particular this argument concerns the entire true angular edge, even though it suffices to borrow one ordinary point from it.

For an explicit strict angular mark choose the middle abscissa \(x_*=(X_0+X_1)/2\) in the inner transition. There \(0<\theta_0<.08\) and \(c(s_*)>0\). Its real cap mark satisfies \(X_0<E_*<X_1+1.101\sin(.08)<X_2\), since \(X_2-X_1=4.5\). Thus the angle \(\phi(E_*)>0\) at every fixed positive phase. Its normal \(n_*\) in (1) has positive \(x\)-component and \(z=0\), and consequently has strictly positive distance from the compact sector \(\mathcal S_0\). For example the scalar product against \((\cos\beta,0,\sin\beta)\) is nonpositive on the sector and equals \(\cos\beta\sin\phi(E_*)>0\) at \(n_*\).

Let \(\mathcal B\) be the union of the two full great circles \(n_y=0,\ n_z=0\) and the two rigid radial edge arcs. It has empty interior and area zero on the unit sphere. It contains every prescribed boundary normal at every phase, including all four corners.

## Nonpositive intrinsic curvature forces a contradiction

Suppose first there is a \(C^2\) exact immersion at the chosen positive phase. Its Gauss map \(N\) is \(C^1\). The Gauss equation for this regularity gives \(N^*\omega=K_0\,dA_0\), where \(\omega\) is the oriented area form on the unit sphere and \(dA_0\) is positively oriented for \((u,s)\). One can also use the distributional frame identity of R926 to justify this equation with the original metric at its clock joins; its continuous Gauss curvature on \(Q\) agrees with the displayed formula. The determinant of \(dN\) has a single weak sign on the whole rectangle and is strictly negative at every interior point on the chosen radial line. By continuity of the actual normal through the physical cap join, for \(u<L\) sufficiently close to \(L\), the values \(N(s_*,u)\) are outside \(\mathcal S_0\). The inverse function theorem at such an interior point supplies a nonempty open spherical set \(V\) outside \(\mathcal S_0\) contained in the image of a strictly negative-curvature open patch of \(Q\).

Remove \(\mathcal B\) and the critical values of \(N\) from \(V\). The critical values of a \(C^1\) map between these two-dimensional manifolds have area zero, by the equal-dimensional area formula in coordinate charts (equivalently the equal-dimensional case of Sard's theorem). Hence some \(y\) remains. Its preimages are in the interior, form a finite set by compactness and the inverse function theorem, and count with the same negative sign. At least one preimage exists. Therefore the degree of \(N:Q\to S^2\) at \(y\) is a strictly negative integer. The original map has degree zero there since \(y\notin\mathcal S_0\).

If a path of \(C^2\) exact immersions beginning at \(P_0\) were given, continuity of their spatial first derivatives would homotope the full Gauss maps, with all boundary images in \(\mathcal B\). The degree at \(y\) would then equal zero. The following stronger argument shows that no such terminal immersion is possible even as an isolated exact solution.

Glue \(Q\) with the terminal map, an annulus carrying the prescribed boundary-normal homotopy, and an oppositely oriented copy of \(Q\) with the original map. This domain is a closed oriented topological sphere; the maps agree on their seam values. The four strips of the annulus use the explicit middle and cap normal traces above and the two unchanged rigid normal curves. The images of the strips lie in fixed one-dimensional great circles or arcs, so their signed spherical area is zero. One may use a piecewise \(C^1\) homotopy independently of any phase regularity by moving the stated signed angles in the two great circles from their initial to their terminal values with a smooth scalar interpolant. Their endpoint angles are fixed and the corner values match the two stationary arcs. The signed area of the map on the glued sphere is consequently
\[
             \int_Q K_0\,dA_0- \int_Q K_0\,dA_0=0 .
\]
The area of a map of a closed oriented surface to the unit sphere is \(4\pi\) times its topological degree, with multiplicity and sign; apply the usual integration/degree formula on the finitely many smooth patches, or its chartwise area formula for this continuous piecewise \(C^1\) map. Thus the global degree is zero. On the chosen regular value \(y\), neither the boundary annulus nor the original copy contributes a preimage. The terminal copy contributes exactly its strictly negative degree, a contradiction. This also makes explicit why a possible extra whole spherical sheet cannot repair the relative degree by changing the interior homotopy class.

Only the single full physical upper arm was needed. The conclusion is independent of the R921 axial parameter, the R923 retained outer layer, the R925 corner interpolation, and any unconstrained choice of cap-to-middle shear in an attempted solution. The cap must retain its specified actual normals, the two ends their real rigid poses, and the entire intervening metric its stated nonpositive Gauss curvature. The exact subdomains and the strong Codazzi constructions already proved on this input still hold within their scopes.

## A finite-strain condition and the scope of the conclusion

For a perturbed immersed shoulder with the same four physical boundary frame traces and a time-continuous normal homotopy, the degree at any regular value outside \(\mathcal S_0\cup\mathcal B\) is still zero. At such values any negative preimages must be accompanied by positive ones, counted with multiplicity. Equivalently for any continuous nonnegative test function supported in an open subset disjoint from \(\mathcal S_0\cup\mathcal B\), the actual positive and negative curvature pushforwards weighted by that function have equal mass. Here the signed area uses the actual current Gaussian curvature and actual current area element. This gives a necessary physical diagnostic for a finite-strain candidate with those exact boundary traces.

A uniform relative error \(10^{-6}\) in the metric entries does not give a pointwise sign of the current Gaussian curvature. A reach bound controls the absolute principal curvatures but by itself gives neither this sign nor a quantitative measure of curvature that must lie in a chosen forbidden target neighborhood. Obtaining a numerical exclusion at the requested strain would require estimates for a weighted intrinsic curvature measure under metric perturbation and a strict lower mass at the actual cap-normal excursion, or another independently proved inequality. The result here is the exact no-immersion theorem; no positive uniform strain floor has been established. The complete scientific design for computation 114 is retained as prepared without a run, job or worker. Its earlier positive constructions are distinct from a solution of these full boundary conditions.
