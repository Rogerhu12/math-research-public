# R11 supplement — The original ordinary tame traces are nonzero at every sufficiently high cyclotomic level

This uses the exact marked Serre–Tate setting and the fixed original numerator established in [R11](R11-a-full-tame-representative-and-genuine-scalar-transcendence.md). It is a statement for each fixed ordinary prime, not an infinitude theorem for the usual Sha.

Fix a sufficiently large good split prime and the actual good marked Serre–Tate disk in R11. Put \(q=1+s,\ E=q\,d/dq,\ L=\log q\). Let \(Y=\Pi_pJ\) for one original common-800 numerator. The tame average is integral on centered germs with bounded differential. Hence \(EY\) has bounded coefficients. The coefficients in the Serre–Tate chart lie in the completed maximal unramified coefficient field after transporting the original tame marking and choosing an étale Tate-module basis in the special fiber. This field is disjoint from the totally ramified cyclotomic extension at every finite level. In fact the argument that some primitive node is nonzero at all sufficiently deep levels does not require this field condition.

Let \(f(0)=0\) be any analytic germ on the open \(s\)-unit disk such that \(Ef\) is bounded there. Write \(\mu\) for the bounded measure on \(\mathbf Z_p\) having \(Ef\) as Amice transform. Coefficientwise integration at the origin gives
\[
 f(s)=\int_{\mathbf Z_p}\frac{(1+s)^x-1}{x}\,d\mu(x),
\]
where the value of the integrand at zero is \(L\). Indeed the coefficient of \(s^n\) is \(\binom{x-1}{n-1}/n\), including at zero; its norm is at most \(|1/n|_p\), uniformly in \(x\). This justifies both the differential identity and interchange of the integral with evaluation at any \(|s|<1\).

At a fixed level \(r\), let \(\zeta\) be a primitive \(p^r\)-th root. For each nonzero class \(b\bmod p^r\) set
\[
 \lambda_r(b)=\int_{b+p^r\mathbf Z_p}x^{-1}\,d\mu(x),\qquad
 \lambda_r(0)=-\sum_{b\ne0}\lambda_r(b).
\]
For all classes \(u\bmod p^r\) the finite Fourier transform \(\sum_b\zeta^{ub}\lambda_r(b)\) equals \(f(\zeta^u-1)\). On the ball \(p^r\mathbf Z_p\) its original integrand is identically zero, including \(x=0\). Thus if \(f\) vanishes at every primitive root at level \(r\), Fourier inversion forces the values of \(\lambda_r\) to be constant on each set of \(p\) children of one residue class modulo \(p^{r-1}\).

On each compact open ball \(A\) of level \(a\) disjoint from zero, the distributions \(\lambda_r\) for \(r\ge a\) restricted to descendants agree with the single bounded measure \(\lambda=x^{-1}\mu\) on \(A\). Take a uniform lower bound \(b_A\in\mathbf R\) for the valuations of masses of all these balls. Descend from level \(R\) to \(a\), summing the \(p\) child values. At a level \(r\) where all primitive values vanish, the common lower bound increases by one because the children are equal. At all other levels it is preserved. For \(\lambda(A)\ne0\) this gives
\[
 \#\{a<r\le R:\ f(\zeta-1)=0\text{ at every primitive }p^r\text{-th root}\}
 \le v_p(\lambda(A))-b_A.
\]
If there were infinitely many such levels, this would force \(\lambda(A)=0\) on every ball disjoint from zero. By boundedness and continuity of the integration functional, \(\mu\) would then be a multiple of the Dirac mass at zero. More explicitly, every locally constant function has integral \(\mu(\mathbf Z_p)\) times its value at zero, and the same holds for every continuous function. Thus \(f=cL\). This proves that any \(f\) not of this form has at least one nonzero primitive value at every sufficiently high level. If the coefficients lie in the unramified field above, Galois transitivity shows that all primitive values at each of those levels are nonzero.

Apply this to the actual \(f=Y\). Its order is at least four. It is nonzero by R11's positive-weight comparison, hence cannot equal \(cL\). For some \(r_0(p,J)\) at every primitive \(p^r\)-th root with \(r\ge r_0\) its value is nonzero. At such a node
\[
 Y(\zeta-1)=(p-1)^{-1}\sum_{\eta\in\mu_{p-1}} J(\zeta^\eta-1)
\]
in the same based marked formal map. Each summand is the abelian logarithm of the original elliptic point minus its based value, up to the fixed common multiplier in R67. Consequently the corresponding tame sum of actual elliptic points has infinite order. This assertion uses neither the contrary usual-Sha hypothesis nor a uniform bound on \(r_0\) as \(p\) changes.

For an R11 representative \(U\), write \(G=U-D^{-2}Y\) in the integral local \(s\)-lattice. The identity
\[
 D^2U=Y+L\,EG+L^2E^2G
\]
means that \(D^2U\), continued as this analytic function on the whole disk, assumes exactly the same nonzero values at all those primitive nodes. The original ordinary first-shell vanishing still holds. The result thus gives true deep data for any proposed adelic geometric representative. It does not construct one with the required archimedean uniformization.
