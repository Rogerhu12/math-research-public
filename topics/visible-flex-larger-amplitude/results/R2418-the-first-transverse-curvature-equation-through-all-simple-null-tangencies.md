# R2418. The first transverse curvature equation through all simple null tangencies

Use the hypotheses and notation of R2414. Suppose every tangency of the null line to the circle is simple as a zero of the relative angle. Then for the same class of sufficiently close smooth metrics with zero Gaussian curvature on the circle one can improve the conclusion to
$$
 Y^*e-G=O(n^4).
$$
In particular the normal derivative of Gaussian curvature is matched even at the tangencies. One can fix their material locations. No assumption that a single collar chart avoids every characteristic point is needed.

Write $u=A_n/A$, and write $E,M,L$ for the second form in the orthonormal frame of the Fermi coordinates. For the target first form the Codazzi equations along the initial curve read
$$
 E_n=M_s+u(L-E),\qquad M_n=L_s-2uM.
$$
Indeed the unit tangent and transverse direction are parallel in the normal direction, while their derivatives along the tangent have connection coefficients $-u,u$ respectively. These same equations hold for the immersion already constructed to second metric order, since its frame and the target frame agree through first order there. Put $D=L_n$. Differentiating $EL-M^2=K_G$ requires
$$
 E D=B,\qquad B=(K_G)_n-L[M_s+u(L-E)]+2M[L_s-2uM].
$$
We enforce this identity before choosing the third normal jet of the position.

Near a tangency $s_i$ use $M=Lr$, $E=Lr^2$, keeping $L$ from the old frame with $L(s_i)\ne0$. Retain $r(s_i)=0$. In $B(s_i)$ the coefficient of $r_s(s_i)$ is $-L(s_i)^2$, with the other terms independent of that derivative. In $B_s(s_i)$ the coefficient of $r_{ss}(s_i)$ is the same, with the other terms involving at most $r_s$. Thus successively solve $B=B_s=0$ there by modifying $r$ with a linear and a quadratic monomial times a cutoff equal to one near the point. The finitely many supports can be disjoint from each other and from the closing controls of R2414. All changes are small with the metric since the old data solve both equations at equality. Simplicity, and absence of any extra zeros, persist. Now close the six periods exactly as in R2414. Changing the form on that regular subarc has no effect on the two conditions at any tangency.

Consequently $D=B/E$ extends smoothly throughout the circle. Near each exceptional point divide numerator and denominator first by $(s-s_i)^2$ using the integral Taylor remainder, whose denominator at the center is $L(s_i)r_s(s_i)^2$. This also proves smooth-topology continuous dependence, measured with any finite loss of derivatives needed for the division and construction. At the original data it recovers the original $D$ by continuity from the complement.

Use this $D$ in the R2414 third position jet. Indeed $\partial_n(N\cdot Y_{nn})=N\cdot Y_{nnn}$ on the curve because $Y_{nn}=LN$, and the transverse coordinate vector is stationary in length to first order. Choose the fourth jet's projections on $W,T$ to annul the third normal derivatives of the $nn,sn$ metric discrepancies respectively. Their coefficients are $2,1$, and the other terms use only already prescribed jets and their tangential derivatives. Keep the old normal projection. The extrinsic derivative of Gauss curvature now agrees by the equation for $D$. Intrinsically, with $H=Y^*e-G$ vanishing through second order,
$$
 (\partial_n K_Y-\partial_n K_G)|_\Gamma
 =-\frac{1}{2\det G}\,\partial_n^3 H_{ss}\big|_\Gamma .
$$
This follows from the second-derivative terms of $R_{snsn}$, namely $\partial_s\partial_n g_{sn}-(\partial_s^2g_{nn}+\partial_n^2g_{ss})/2$. All terms containing tangential derivatives of matching lower jets cancel. Hence the last discrepancy vanishes too. The same compactly supported extension, now of degree four in the normal variable, completes the proof.

This supplies a physical collar correction through one more order for close compatible input curves. It does not certify higher regularity across any native spline join, nor provide a uniform bound on the coefficient of the remaining error for a particular movie.
