# R437. A closed marked refinement retaining the sub-ppm equatorial annulus

For the original fixed R395 metric, a refinement of the complete marked torus satisfies
\[
 .03908783739597010 < E_{7688} < .043684515656951
 < .04900906739382844 < E_{51fa} < .052311109372433 .
\]
Here \(E\) takes the supremum over all material points and all phases \(0\le h\le\pi/3\). The refined physical position also satisfies
\[
 \operatorname{reach}\ge .37,\qquad D\le3.683478105369,
 \qquad \operatorname{reach}/D>.10044854,
 \qquad \delta_{\rm mat}/D>.05171742,\qquad \delta_E>0 .
\]
Both complete fields contain exactly the same R433 annulus, whose error is below \(5.755678\cdot10^{-7}\). The displayed lower bound on the closed refinement places its complete-surface error above one part per million.

## Position and metric

The later archive is `76880b5a7c2b59d6688be554a21571e9175e69d041c2e128315f0289bddab499`. The earlier archive is `51faa933dc42faa425bf2f87a0be64aa992b742fb7bb03c318da59dd2cfb55e8`. Both use the actual independently reproduced R433 file `47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596` and its exact rational terminal acceleration correction. The strict fixed-metric comparison, all parent identities and the radial interpolation rules were recorded in [the complete marked metric proof](../notes/2026-12-01-3f95-full-native-complement-first-strict-closed-decrease.md). Each complementary chart uses a degree-five Hermite position in the original radius and Cartesian Fourier coefficients through order 165. At the R433 opening the two radial derivatives and value agree for all 166 complex angular coefficients. The original open germ is retained on the annulus. At the two flat joins the first and second derivative factors are \(25\sqrt2/4\) and \(625/8\). The outer and inner equators each match in the original signed seam coordinate. The signed lower charts and their reflected upper charts define a closed \(C^2\) torus. At phase \(h\) the bare position is \(R_h P(v,u-h)\). Four vertical R395 marks stay at the original material points.

The full Gram computation encloses the actual radial derivative of the difference against the prescribed target. Its angular factor uses Bernstein's second-derivative inequality for the signed Rayleigh polynomial of degree at most 330. The marked target adds \(db\otimes db\), which cancels exactly from the change in Gram apart from the two cross terms with the vertical position differential. The original mark gradient bound covers these terms at every phase. The R433 copy occupies \(v_0\le v\le1\) on both outer charts with \(v_0=1261007895663739/2251799813685248\). The complementary directed metric checks cover 295 inner, 295 flat and 298 outer cells and their reflected charts. The earlier complete field has a true point above .04900906739382844, so the improvement in the supremum exceeds .00532455173687.

## Curvature and the normal tube

Write \(K_c=100/37\), \(I\) for the actual first fundamental form, \(II\) for its oriented second form, \(r=.37\), \(R=69/80\), and \(W(p)=p-R e_\rho(p)\). We certify positive definiteness of both \(K_c I+II\) and \(K_c I-II\). The four complement passes are as follows. Counts of tests are radial cells, each with a complete angular circumference.

| Pass | Angular cells | Radial tests | Unresolved after the pass |
| --- | ---: | ---: | ---: |
| Native Cartesian six-jets and all mark envelopes | 1152 | 884 | 111 |
| Separate diameter releases 47 cells, then split the remaining 64 three ways | 2304 | 192 | 93 |
| Bisect the 93 remaining cells | 6912 | 186 | 97 |
| Signed mean-value bounds on both Sylvester matrices | 1536 | 97 | 0 |

In the last pass the derivative of the true normal is \(n_i=(N_i-n(n\cdot N_i))/|N|\) with \(N=V\times U\). Reversing its orientation interchanges the two curvature tests. For a signed matrix with entries \((a,b,d)\) we enclose \(a,d,ad-b^2\) at the angular and radial midpoint, and their derivatives over the whole cell. In each coordinate the determinant derivative is \(a'd+ad'-2bb'\). Cartesian derivatives up to order three come from the same actual polynomial. Each remaining cell had already passed its support, cylindrical radius and height requirements. The exact complementary width paid at termination is \(5764607523034235/2251799813685248\). The final receipt hash is `add920f8e090e58ba975bbd7c0b763e30e0ff3074f5c90fc98f3371057d7c685`. The retained R433 part separately passed all 1152 of its radial tests.

Every complementary point has \(\rho>.42903903667\). Set \(A=p_{xy}\cdot n_{xy}\), \(B=|n_{xy}|^2\), and \(J=p_x n_y-p_y n_x\). For \(|s|\le r\) the actual normal offset has
\[
 W(p+sn)\cdot n=p\cdot n+s-R(A+sB)/|p_{xy}+sn_{xy}| .
\]
The elementary gate uses \(W(p)\cdot n>r\) and \(R J^2/(\rho-r)^3<1\), which bound the offset derivative between zero and one. The alternate gate encloses the displayed expression on all 64 consecutive directed normal subintervals. Each cell passes at least one gate. The retained annulus gives support above .4019647322, cylindrical radius above 1.3935457456 and offset comparison below .0556927298. Thus every parallel surface is transverse to the rays in coordinates \((\arg(p_x+ip_y),\arg(\rho-R+iz))\), and the curvature tests make its normal-offset differential invertible.

The true lower charts have strictly negative height in their interiors. At the inner zero circle this follows from the signed vertical derivative. The retained R433 field has \(Z_v>1.3159184527\) throughout its 384 radial quarters and exactly zero height at the outer equator. The upper charts give the opposite sign, with the four marks already included. Only the two equators reach the horizontal plane. On the inner circle \(\rho<.450936843<R\). On the outer circle the dominant first harmonic bounds \(\rho>1.334947789>R\) and homotopes its horizontal position to a once-traversed circle through curves avoiding the axis. The base ray map therefore covers the torus once. Indeed the outer horizontal ray can only meet this outer circle, where local transversality makes its angular map a covering with winding one. Every offset has this same degree by homotopy and has positive transverse derivative. On a fixed ray, the derivative of its distance coordinate with respect to normal distance is \(1/(n\cdot e_{\rm ray})>0\). The parallel surfaces are consequently embedded and strictly ordered on every ray. This proves injectivity of the full closed normal tube and the asserted reach.

## Diameter, material motion, and endpoint images

The diameter computation covers the unmarked surface up to a common phase rotation. It evaluates 75,648 certified corner nodes across all original and complementary radial packets. Bilinear interpolation on each angular and radial rectangle introduces Euclidean error at most \(h_v^2\sup|P_{vv}|/8+h_u^2\sup|P_{uu}|/8\). Exact Hermite coefficients and Fourier absolute sums give total local allowance below .000585743625. The corner-roundoff allowance is below \(1.458\cdot10^{-12}\). Both height reflections enter the width computations. Each marked displacement has norm at most \(10^{-7}\).

The 1875 directions on three cube faces with denominator 12 suffice since width is even. Rounding the other two components of a cube-face representative to that lattice moves the normalized unit vector by at most \(\sqrt2/24\) along the face, where the differential norm of radial normalization is at most one. The cosine to the closest direction is at least \(1-1/(4\cdot12^2)\). Dividing the maximum certified node width, enlarged for interpolation and marks, by this factor gives \(D\le3.683478105368703\) at every phase.

The same three actual R433 equatorial materials have a centered-radius difference above .19049999961489 between the end phases. Their inequality applies to all Euclidean isometries including reflections and proves the material ratio. Separately, the four original material cusps have four distinct noninteger transverse regularity orders; the unmarked patches have locally Lipschitz second derivatives. The base normal at each mark center at each end has \(|n_z|>.99995107889\), so adding the specified vertical cusp retains its order as a geometric feature of the image. Any congruence must carry each of the four mark centers to its counterpart. An actual inter-center chord changes by more than .0351565592606. Therefore the endpoint images are noncongruent. Compactness and bounded translation for any potentially convergent sequence of image matches give \(\delta_E>0\).

## Physical meshes and reproducibility

The three ASCII STL files evaluate the actual position at \(h=0,\pi/6,\pi/3\), with additional material nodes at all four mark supports. Each file was read back from its 17-digit vertex records. Each has 6,120 vertices, 18,360 edges, 12,240 oriented triangular faces, exactly two oppositely oriented incident faces at every edge, and Euler characteristic zero.

| Phase | Bytes | SHA-256 |
| --- | ---: | --- |
| 0 | 3,748,239 | f61f5905a4250d491b9053a5f499ed7d43270d9a6bf40107e59c6e0b743f8881 |
| π/6 | 3,742,405 | 148955328ad0888c3420bc61e16237bb9266ccbc271f525cf7229fadf42969eb |
| π/3 | 3,749,029 | 9215cbe3c57b099f9c6eccac6ea51a9e9f9a0ff36dae051093c026442926af12 |

The release package contains the actual physical packets and controls, complete directed metric/geometry/diameter/degree/mark receipts, the three STL meshes, and checksums. The corresponding consumers are the repository scripts `3f95_short_waist_native_complement_{geometry,diameter,tube_finish,degree,marks,meshes}.py` and `3f95_short_waist_native_curvature_mvt.py`. All complete-torus geometry and mesh claims above refer to the later archive 7688. The earlier archive supplies its own continuous fixed-metric computation and separating point.
