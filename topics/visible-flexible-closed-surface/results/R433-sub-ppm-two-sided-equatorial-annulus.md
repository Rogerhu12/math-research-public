# R433. A two-sided annulus around the R395 equator has uniform fixed-metric error below 0.543 ppm

**Surface with boundary.** Let \(v_0=1261007895663739/2251799813685248\), the exact binary64 value used for \(0.56\). Take \(v_0\le v\le1\) on each of the two outer walls, and join them at their common equator \(v=1\). The following bound holds on both entire walls of this annulus, at every material angle and every phase \(0\le h\le\pi/3\). For the original R395 metric restricted to this domain, the actual position satisfies
\[
 \sup\|g^{-1/2}(D X^\top D X-g)g^{-1/2}\|_{\rm op}
 <5.424261\,10^{-7}.
\]
Its 13-mode predecessor had error greater than \(9.32653390531894\,10^{-6}\) at one certified point of this same domain. Both circles at \(v_0\) are free boundary. Closing them through the rest of the original material surface remains open. This result supplies neither a complete closed-surface reach estimate nor a positive unregistered image displacement.

## The two finite positions

Write the original outer-wall metric as \(e(v)\,dv^2+f(v)^2du^2\). The target is the original angular mean fixed in R395. The proposed position never enters its definition. In meridian arclength \(s\), use \(l=II_{ss},\ m=II_{su}/f,\ n=II_{uu}/f^2\) and \(K_g=-f_{ss}/f\). To select a position, solve the two Codazzi equations and the Gauss relation
\[
 n_v=(\sqrt e/f)m_u+(f_v/f)(l-n),\quad
 m_v=(\sqrt e/f)l_u-2(f_v/f)m,\quad
 l=(K_g+m^2)/n.
\]
The physical shooting data used a free planar, constant-speed equator with vertical transverse tangent. The trial used cosine modes \(3j\) for \(n\), sine modes for \(m\), and included the high Fourier coefficients of the nonlinear expression for \(l\) in its residual. The 21-mode trial used 72 meridian panels. Propagating the frame independently at 576 true angular parameters furnished positions and their first two native meridian derivatives at 97 stations.

Each finite position is defined by its literal Cartesian Fourier data for \(P,P_v,P_{vv}\) at those stations. Interpolate by the degree-five Hermite polynomial on each successive station interval. The 21-mode construction retained spatial degrees \(0,\ldots,165\). The number 21 refers to the Codazzi solve. The following SHA-256 digests bind the actual fields.

| Position | Codazzi archive | Cartesian position archive |
|---|---|---|
| 13 modes | 7aa9342cdf0e8c276d980c32577af3206db3cd8bf0b77b3da25c858e9fbc5cd1 | 1b95d922254df8ebdfeed1c676d144e1cd1c5507cfe97ae951954c952be32a01 |
| 21 modes | 6b65a1dafc7bef18e02566856d75b853ce0b94e6d90b8652ae46e3ad35e56b08 | 062893b9223a08e9f225bfe965c6146143c244466606760f36d8250288b11834 |

The seed's position-coefficient digest was c3f9ccfabc7130e591806069ef7e61e4a021c8785d88cbc78a309e2b4c0a701b. The physical phase family is \(R_h P(v,u-h)\) and its reflected second half. Independence of the target from \(u,h\) transfers the full angular estimates to this entire phase interval.

## Exact two-sided seam

At \(v=1\), all Fourier coefficients of \(P_z\), \(P_{v,xy}\), the nonconstant part of \(P_{v,z}\), and the nonconstant part of \(P_{vv,z}\) vanish. The signed smooth meridian coordinate across the joined original charts is proportional on each side to \((v-1)(v+1-9/200)\). Its ratio of second to first derivative at 1 is \(400/391\). Set the constant coefficient of \(P_{vv,z}(1)\) to \(400P_{v,z}(1)/391\). For the 21-mode archive its exact additive correction is
\[
 \delta=-311/880453727150931968.
\]
Together with the position archive, this rational number specifies the final entity. It adds \(\delta H^2 x^3(1-x)^2e_z/2\) only on the last panel of meridian width \(H\), where \(x\) runs from zero to one. It leaves the positions, tangents and the mixed derivative at the equator intact and makes the second transverse derivative of height zero in the signed smooth coordinate. The resulting joined position is genuinely \(C^2\).

The normalized first derivative change is bounded by \(5|\delta|H/2<4.1\,10^{-18}\). The original target on the last panel has \(e>1\) by its explicit vertical derivative. For an uncorrected Gram envelope \(U\), the corrected upper bound is \(U+2\sqrt{1+U}\eta+\eta^2\), with \(\eta\) the preceding normalized change.

## Directed metric and material estimates

The computation enclosed the Hermite coefficients from the binary input, convolved the actual velocity polynomials to form all three entries \(E,F,G\), then compared these with the original target. For the diagonal entries, subtract at the cell center and enclose the difference of the derivatives on the complete radial cell before division by \(e\) or \(f^2\). The mixed term uses its full polynomial on that cell. The 96 panels were each split into 64 parts and also split at the original target's internal piece boundaries. The resulting 6,145 closed radial cells have total width
\(990791918021509/2251799813685248=1-v_0\). All were paid.

At each \(v\), any fixed unit signed Rayleigh quotient is a trigonometric polynomial of degree at most 330. Its second derivative in \(u\) has norm bounded by \(330^2\) times its supremum. Apply this to the direction that attains the largest absolute eigenvalue, at its maximizing angle, and the nearest of the 1,536 evenly spaced nodes. Division by \(1-(330\pi/1536)^2/2\) therefore pays the full circle, including all angles between nodes. The largest resulting interval upper endpoint before the seam correction was \(5.424260767384096\,10^{-7}\). The whole-domain metric receipt digest is efb544f160b33844c6ad3bbc229be527098422f51334a720b9ff23d88bc847a1.

The earlier position's true normalized mixed entry at \(v_0\), angular node 318 of 1,536, exceeds the predecessor lower bound stated above in absolute value. The child itself has a lower bound \(2.53572085992601\,10^{-7}\) at node 785. These points lie at the far end of the band from the adjusted equatorial 2-jet. Independent unrounded sample grids gave child maxima \(3.05958\,10^{-7}\) and \(3.05887\,10^{-7}\). The continuous bound uses the interval calculation.

For the same three equatorial material labels \(0,2\pi/3,4\pi/3\), evaluate the centered RMS radii at phases \(0,\pi/3\) using the exact sine/cosine values at multiples of \(\pi/3\). For every orthogonal matrix and every translation, the maximum difference at these labels is at least the difference between their centered RMS radii. Outward evaluation of the actual child Fourier coefficients gives
\[
 \delta_{\rm mat}\ \ge\
 7619999983183154647631/40000000000000000000000
 >0.19049999957957.
\]
The two point/material receipt digests are 4f095b97c520ac21a056d8cf56dd1ea758d7597c5a8a9efbd0ebd6057c0a6c85 and 6d40eb112b54d211724f9355f1e8852eed26b142c8fe623a544a8f0073263c2f. The RMS argument permits reflections.

## Local shape and reproduction

On the initial geometry pass, 96 panels split 12 ways and 1,536 closed angular cells per radial piece gave a minimum two-sign Sylvester margin of 0.23096298 at curvature budget \(100/37\), cylindrical support above 0.40196315 with reference radius \(69/80\), offset comparison below 0.05569157, radius above 1.39354574, and squared position norm below 3.41752774. These refer to geometry of the bounded annulus. The full periodic angular derivative enclosures use a directed center value and the Fourier absolute derivative sum over the whole cell. The corrected geometry consumer encloses the original and rationally adjusted endpoint in independent lower and upper arrays. A separately reproduced, independently enclosed field with persistent coordinates is recorded in the accompanying note.

The sources are 3f95_short_waist_equator_codazzi_boundary.py, 3f95_short_waist_equator_boundary_position.py, 3f95_short_waist_equator_front_gram_cover.py, 3f95_short_waist_equator_front_geometry.py, and 3f95_short_waist_equator_front_point.py in the topic scripts directory. For an actual position archive use its SHA-256 as --expected for all three enclosures. Use --angles 1536, --split 64 for the metric, and --split 12 for the geometry. The fitting and frame-integration residuals only choose the finite field.
