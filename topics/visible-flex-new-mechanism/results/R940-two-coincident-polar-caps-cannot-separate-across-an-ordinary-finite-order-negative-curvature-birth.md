# A coincident polar pair continues across a finite-order change to negative curvature

Consider two actual isometric immersions of a whole collar for one fixed metric \(ds^2+a(s,\theta)^2d\theta^2\), \(a>0\), with \(\theta\) periodic. Choose consistent normals. Suppose the second forms agree on the open \(s<0\) side, and
\[
 K=-s^p h(s,\theta),\qquad h>0\ \text{smooth},\quad 0<s\le s_1
\]
for a fixed finite \(p>0\), uniformly around the transition circle. The initial latitude normal curvature \(n=II(a^{-1}\partial_\theta,a^{-1}\partial_\theta)\) is nonzero on the whole circle. Then **two smooth poses cannot start to differ at this transition**. The same conclusion holds for \(C^j\) poses, integer \(j\ge3\), if \(p\le2(j-2)\) and the displayed common metric and curvature have the stated regularity. In particular a simple transition is covered for \(C^3\) poses. The assertion is about the whole transition with these data. A \(C^2\) limit, an infinite-order change, or points where the indicated normal curvature vanishes require separate analysis.

Use coordinates increasing from the coincident side. Write the second form in the orthonormal frame \((\partial_s,a^{-1}\partial_\theta)\) as \((l,m;n)\), so \(ln-m^2=K\). Shrink \(s_1\) so both \(n\)'s are bounded away from zero. Put \(c=\sqrt{-K}\), \(R=(m+c)/n\), \(S=(m-c)/n\), \(\gamma=a_s/a\). The two Codazzi equations in this frame are
\[
 n_s=m_\theta/a+\gamma(l-n),\qquad m_s=l_\theta/a-2\gamma m .
\]
Using \(l= n R S\), \(m=n(R+S)/2\), \(1/n=(R-S)/(2c)\), and \(l-Rm=-cR\), \(l-Sm=cS\), obtain the real transport equations
\[
\begin{aligned}
 R_s-(S/a) R_\theta&=(R-S)(c_s-Rc_\theta/a)/(2c)-\gamma S(1+R^2),\\
 S_s-(R/a) S_\theta&=-(R-S)(c_s-Sc_\theta/a)/(2c)-\gamma R(1+S^2).
\end{aligned}
\]
The two actual pairs and their first angular derivatives are uniformly bounded down to \(s=0\). This uses only the corresponding angular derivatives of \(m,n\) and \(c_\theta=O(c)\). Differences of the transport speeds multiplied by angular derivatives of the second solution are therefore bounded by a constant times the maximum difference. In the sources \(c_\theta/c\) is bounded, and \(c_s/c=p/(2s)+O(1)\). The only singular linear matrix on \((\delta R,\delta S)\) is
\[
 \frac{c_s}{2c}\begin{pmatrix}1&-1\\-1&1\end{pmatrix};
\]
its maximum absolute row sum is \(|c_s/c|\). Follow the actual characteristics from any \(s>s_0>0\) to \(s_0\); periodicity removes lateral boundary data. Gronwall applied to the maximum over both fields and angles gives
\[
 M(s)\le M(s_0)\exp(C(s-s_0))(s/s_0)^{p/2}.
\]
Coincidence on the open side and \(C^j\) across the join give second-form difference \(o(s_0^{\,j-2})\) uniformly on the compact circle. The algebraic definition of \(R,S\) preserves this bound. Thus letting \(s_0\downarrow0\) gives equality for \(p\le2(j-2)\); smooth poses cover all finite \(p\). On the negative side \(R-S=2c/n\ne0\), so \(l,m,n\) coincide. The fundamental theorem of surfaces, or integration of the common moving-frame equations, continues the original rigid alignment.

For the [unit-speed meridian completion](./R940-one-meridian-coefficient-and-both-end-patches-exact-by-an-interior-direction-flow.md), an open round polar cap is literally shared. Inside a connected region of positive curvature, equality on it propagates by the elliptic Codazzi argument in the [simultaneous-direction theorem](./R940-simultaneous-asymptotic-directions-locate-the-loss-of-ellipticity-for-a-common-spherical-metric.md). If the only next encounter is a complete ordinary finite-order negative transition as above, it still cannot release a moving waist there. In a strictly negative continuation with \(n\ne0\) the same transport uniqueness applies on each compact regular subcollar. Consequently such a transition and regular continuation all the way to the moving belt cannot produce a smooth exact completion. The meridian construction allows general interpolation, so this conditional obstruction does not exclude all its choices. Allowing distinct actual positive caps with the same intrinsic metric avoids the initial coincidence assumption. It remains necessary to construct their whole coupled solution and check the reach and amplitudes of that same world.

## Uniform analyticity in angle gives a second continuation test

There is a separate uniqueness argument without any sign or order condition on \(K\). Assume both \(n\)'s stay nonzero, and the coefficients \(a,1/a,\gamma,K,K_\theta\) and the two actual solution pairs admit bounded holomorphic extensions in the periodic angular variable to a common positive-width strip, locally uniformly in \(s\). The radial variable itself need not be analytic. Put \(u=m/n,\ v=1/n\). Directly differentiating these two ratios in Codazzi gives
\[
 \binom{u}{v}_s=
 \frac1a\begin{pmatrix}u&K v\\-v&u\end{pmatrix}
 \binom{u}{v}_\theta+
 \binom{K_\theta v^2/a-\gamma u(1+u^2+K v^2)}
       {\gamma v(1-u^2-K v^2)} .
\]
There is no division by \(K\). The difference of the two solutions obeys a linear first-order equation \(W_s=P W_\theta+QW\), with coefficients bounded on a slightly narrower strip by Cauchy's estimate. If \(W(0)=0\), iterate its time-integral identity \(j\) times. To estimate the ordered product of \(j\) operators \(P(s)\partial_\theta+Q(s)\), use strips with equal width loss \(\sigma/(2j)\) at each occurrence. Cauchy's estimate bounds the product by \((Cj/\sigma)^j\) after enlarging \(C\) for the multiplication terms. The ordered simplex contributes \(s^j/j!\) and the final \(W\) is bounded on the larger strip. For \(eCs<\sigma\) the bound tends to zero. Continue by compact subintervals. This proves uniqueness along the entire regular interval, including an infinite-order change of \(K\). Uniform angular holomorphy and a nonzero \(n\) are genuine assumptions; high-frequency finite fits alone give no uniform analytic strip in a refinement limit.

The [moving positive pole disks](./R940-two-moments-join-the-exact-moving-belt-to-moving-positive-pole-disks-with-codazzi-exact-everywhere.md) already have reciprocal polar principal rates and exactly the same positive intrinsic metric. Their actual polar germs can vary between poses and thus furnish a specific alternative for the unit-speed meridian construction.
