# R3270. The negative-curvature exclusion at spatial C2

**Proved.** In R3266 drop $\alpha>1/2$ and the alternative little-oh modulus altogether. A spatial $C^2$ immersion suffices. Keep the hypotheses on the marks, intrinsic curvature and absence of straight foliations. In particular the compact-family conclusion needs no bound on the modulus beyond spatial $C^2$ compactness. This addresses one obstruction to uniform relative descent on the fixed physical spheres of R3194.

## The two opposite estimates

Work inside the asymptotic coordinates of R3266. Their construction already uses only the continuity of $d\nu$, $C^1$ regularity of the intrinsic $k<0$, and local separation of the two null lines. Thus $U,V$ are continuous unit vectors, with continuous $U_r,V_s$, and the two nonnegative measures satisfy
$$
 \partial_s(Um)=\partial_r(Vn).
$$
The one step requiring a modulus in R3266 was obtaining the scalar identities (1). On any smaller rectangle fix a nonnegative smooth compactly supported scalar test $\phi$. Define
$$
 B_h(s,r)=h^{-1}\int_{s-h}^s U(x,r)\,dx,\qquad
 F_h(s,r)=h^{-1}\int_s^{s+h} U(x,r)\,dx
$$
for small positive $h$. Both are $C^1$. They converge uniformly to $U$, and their $r$ derivatives converge uniformly to $U_r$. The $s$ derivatives need not be bounded uniformly, but
$$
 U\cdot\partial_s B_h=\frac{|U(s,r)-U(s-h,r)|^2}{2h}\ge0,\qquad
 U\cdot\partial_s F_h=-\frac{|U(s,r)-U(s+h,r)|^2}{2h}\le0.
$$
Consequently, testing the equation first by $\phi B_h$ gives
$$
 \int \partial_s\phi\,dm\ \le\
 \int \big((U\cdot V)\partial_r\phi+(U_r\cdot V)\phi\big)\,dn
$$
in the limit. Every term apart from the omitted nonnegative term passes by uniform convergence. Using $\phi F_h$ gives the reverse inequality. This proves equality for every smooth test by differences. Exchange $s,r$ and the two vector measures. Both full identities of R3266 now follow by its complementary-interval argument, and the remainder of that proof is unchanged.

In fact the argument gives a measure-weighted regularity conclusion without assuming one. On every compact subrectangle,
$$
 \lim_{h\downarrow0}\frac1h\int |U(s\pm h,r)-U(s,r)|^2\,dm(s,r)=0
$$
and likewise for vertical differences of $V$ with $n$. Use the established equality and a nonnegative test equal to one on the subrectangle, then return to each exact identity for positive $h$.

## What remains for the fixed initial inputs

For instance, in the continuous normalized-tensor alternative of R3186 suppose every limiting double set has empty interior. Simplicity near the double set and orthogonality there are automatic. On an analytic initial chart, the intrinsic curvature of a $C^2$ isometric limit equals the initial curvature by Gauss as in R3214. R3194 excludes an open ruled patch. Thus no interior point of nonzero curvature on such a chart can belong to the common-force support, by R3262 and this result. At an interior point of zero curvature in that support the entire second form must vanish. It is enough in the successive-cap criterion to keep the closed remainder after removing the open nonzero-curvature chart pieces. This leaves the flat points and possible seams. For R3242's more general limits the restrictions on number and orthogonality of marked lines must still be checked as well. A uniform threshold at which the descent starts and persistence under refinement do not follow from this localization.
