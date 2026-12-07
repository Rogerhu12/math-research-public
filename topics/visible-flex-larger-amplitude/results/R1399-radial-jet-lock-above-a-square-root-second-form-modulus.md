# A first radial derivative at an asymptotic rim under a square-root modulus

Use the one-sided material Fermi coordinates $s,q$ and a common normal of the sister result [on radial jets at a full asymptotic rim](../../visible-flex-new-mechanism/results/R940-one-asymptotic-direction-on-a-full-material-circle-fixes-every-radial-jet-of-an-unknown-metric-continuation.md). Compare a smooth reference collar with a second collar, each with metric $ds^2+r_i(s)^2dq^2$, $r_i(0)>0$, whose immersions agree in their full two-jets on the entire rim. The second immersion may be only $C^2$ up to the rim. Its metric is assumed smooth for the derivative conclusion. Write $\ell_i,m_i,n_i$ for the second form in the orthonormal Fermi frame. Suppose $n_0(0,q_*)=0$, with subscript 0 denoting the reference. For small $s>0$ put
$$
 \omega(s)=\sup_{0\le u\le s,\ |q-q_*|\le\sqrt s}
 (|\Delta\ell|+|\Delta m|+|\Delta n|)(u,q).
$$
There is a constant $C$ independent of $s$ such that
$$
 |\Delta K(s)|\le C(\sqrt s\,\omega(s)+\omega(s)^2+s^2).
$$
Consequently $\omega(s)=o(\sqrt s)$ implies the two one-sided radial derivatives $K'(0)$ coincide. This holds in particular if the second immersion is $C^{2,\alpha}$ with $\alpha>1/2$. If the one-sided derivatives are different, every sufficiently small such box has $\omega(s)\ge c\sqrt s$ for some $c>0$. The estimate gives no derivative equality for general $C^2$ immersions.

Indeed set $c_i=1/r_i$ and $d_i=r_i'/r_i$. The shared two-jet fixes $r_i(0),r_i'(0)$ and $K_i(0)=\ell_i n_i-m_i^2$. Smooth metrics give $\Delta c(u)=O(u^2)$ and $\Delta d(u)=O(u)$, which already suffice. The continuous shape data of a $C^2$ immersion obey Codazzi in distributions, by commuting the distributional derivatives of the $C^1$ moving frame in the Gauss–Weingarten equations. Since $c_i,d_i$ depend only on $s$, subtract the equations to get
$$
 \Delta n_s=c_1\partial_q\Delta m+d_1(\Delta\ell-\Delta n)
              +\Delta c\,\partial_q m_0+\Delta d(\ell_0-n_0),
\qquad
 \Delta m_s=c_1\partial_q\Delta\ell-2d_1\Delta m
              +\Delta c\,\partial_q\ell_0-2\Delta d\,m_0 .
$$
Take a nonnegative unit-mass smooth angular test $w_h$ supported in $|q-q_*|<h=\sqrt s$, with $\|w_h'\|_1\le C/h$. Multiply this test by either of the smooth angular coefficients $\ell_0(s,q),m_0(s,q)$ at the *fixed* terminal radius $s$. Both the $L^1$ bound and the derivative bound are uniform. Integrating the subtracted equations from $0$ to $s$ and integrating by parts only in $q$ bounds each respective tested value of $\Delta n(s)$ or $\Delta m(s)$ by $C(s\omega(s)/h+s\omega(s)+s^2)$. The scalar distributional integrations are legitimate since all undifferentiated data are continuous, including their common trace at zero.

The Gauss identity gives
$$
 \Delta K=n_0\Delta\ell+\ell_0\Delta n-2m_0\Delta m
       +\Delta\ell\Delta n-(\Delta m)^2 .
$$
Average it against $w_h$. On this box $|n_0(s,q)|\le C(s+h)$ by smoothness and the vanishing at $(0,q_*)$. The other two linear terms have just been estimated, and the quadratic terms are at most $2\omega(s)^2$. The left side is independent of $q$. This proves the bound and both conclusions. Only a single zero is needed for this first-order statement. In the strong threefold negative collar there are six such zeros. The all-orders statement for one-sided smooth second forms remains as in the cited result.
