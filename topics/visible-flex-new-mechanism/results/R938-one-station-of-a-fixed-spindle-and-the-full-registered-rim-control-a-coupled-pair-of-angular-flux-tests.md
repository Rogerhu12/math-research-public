# An interior circle and the true receiving rim constrain two angular fluxes at once

**Proved.** Let $g=\lambda(t)^2dt^2+P(t)^2du^2$ be a positive rotational metric on $[b,L]\times S^1$. Orient the second form as in the spindle bridge and assume $|\kappa_i|\le B$. Write $Z=P\ell$, $V=P^2m$ and $n$ for the angular flux, mixed flux and radial normal curvature. For any real periodic $C^2$ weight $w$ and $C^1$ weight $z$, put
$$
 I(t)=\int_b^t \lambda/P^2,\qquad C(t,u)=P_t w-\lambda P(z'+I(t)w'').
$$
Angular means use the registered material angle. Then the exact transfer to the unspecified interior circle is
$$
 \langle Z_L w+V_L(z+I(L)w')\rangle
   =\langle Z_b w+V_b z\rangle+
     \int_b^L\langle n C\rangle\,dt. \tag{1}
$$
This formula is distributionally valid for a $C^2$ isometric position and continuous shape. Indeed $(P\ell)_t=\lambda m_u+P_t n$ and $(P^2m)_t=\lambda Pn_u$. Test them with $w,z+Iw'$. The $\lambda m_u$ term cancels the $I'Vw'$ term after one angular integration by parts. The remaining terms give (1). Approximation in the stated test norms justifies the identity at this regularity, and continuity gives the radial boundary traces. [Full Gauss–Codazzi dual test](R938-the-convex-hull-of-the-gauss-and-curvature-conditions-decides-relaxed-codazzi-feasibility-between-the-two-spindle-rims.md)

Assume $|K|\le B^2$. Let $h=(B+K/B)/2$ and $d=(B-K/B)/2$. At a positive-curvature circle with known sign $\sigma$, every $n$ is in $[\sigma h-d,\sigma h+d]$. On a nonpositive or undetermined-sign circle one may use $[-B,B]$. Write these intervals as $[a-j,a+j]$. Equation (1) implies
$$
 \langle Z_Lw+V_L(z+I(L)w')\rangle
 \le \langle H_b(w,z)\rangle+\int_b^L\langle a C+j|C|\rangle\,dt,\tag{2}
$$
where the exact pointwise support of the two physical columns on the interior circle is
$$
 H_b(w,z)=d_b\sqrt{(P_b w)^2+(P_b^2z)^2}+
 \begin{cases}
 \sigma h_b P_b w,&K_b>0\text{ with known sign},\\
 h_b |P_b w|,&K_b\le0\text{ or the sign is unknown}.
 \end{cases} \tag{3}
$$
For unknown positive sign the absolute term bounds either sign, even when a true connected circle must use just one. To prove (3), use mean and deviatoric coordinates in the matrix pairing with $D_{11}=0$, $D_{22}=P_b w$, $2D_{12}=P_b^2 z$. The trace of the test is $T=P_b w$, and its deviatoric norm $E=\sqrt{T^2+(P_b^2z)^2}$ satisfies $E\ge |T|$. For $K_b>0$, the support maximizes $\sigma Ts+E\sqrt{s^2-K_b}$ on $\sqrt{K_b}\le s\le h_b$. This expression is nondecreasing, hence it attains its maximum at $h_b$. The nonpositive case follows from the two possible limiting trace signs. The nonnegative-curvature degeneracies agree with the pointwise hull formulas in the appropriate sign class.

A strict positive excess of the left side over the right side excludes a thick exact continuation with these end data. Neither an interior second-form derivative nor an approximation to the world normal is needed. In the relaxed problem that retains only the interval constraint on the scalar $n(t,u)$ and the projected convex hull of $(Z_b,V_b)$, (2) for all such pairs is also sufficient for matching every transfer distribution in (1). The two unknowns are bounded measurable fields on separate compact domains. They range over a weak-star compact convex product. For a single test their support is exactly the right side of (2), using measurable pointwise maximizers. Finite-dimensional separation and the finite intersection property then give one common pair of fields for all tests. Such fields need not satisfy the Gauss–Codazzi conditions throughout the intervening annulus.

For the widened spindle the signed two-ended mean estimate forces $\sigma=-1$ on its positive components. With $B\le5/1.205$, $\operatorname{TV}(P)<.297237529$, $P_{\rm shoulder}-2.56/\pi<.00419$, and $Z_L$ here interpreted at the receiver as $\langle Z_L\rangle\le-.600$, the maximal interior mean is bounded above by
$$
 \tfrac12[-1+B(.00419)-.600+B(.297237529)]<-.173 .
$$
This includes all heights in the proven true cap-pose range. Properly rotating or translating the cap does not change either signed angular flux. A constant change of its angular origin is absorbed by the test weights since $P,\lambda,K$ are independent of $u$. A strict excess at the largest allowed $B$ thus excludes every such pose sharing the same fixed reference and true cap. In the other direction, passage through finitely many tests gives only the corresponding necessary conditions. [True endpoint pinching](R938-the-pinching-of-a-registered-positive-core-bounds-its-true-latitude-mean-and-normal-image-at-every-rim.md) · [Measured and certified Fourier end data](R938-directed-angular-fluxes-of-the-true-wide-spindle-differ-from-the-high-modes-of-both-finite-terminal-quadratures.md)
