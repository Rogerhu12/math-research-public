# One rational window converges to the actual quadratic central coefficient at every ordinary prime and has an explicit real harmonic limit

Let $J_n=\partial^nG_0(O)$ for the original rational conductor-$90$ function on $A:y^2=x^3+225$, with differential $dx/(2y)$. For $n>0$ divisible by six put
$$
            T(n)=\frac{(n+1)\cdots(n+6)}{n^2}\frac{J_n}{J_{n+6}}.
$$
For $6\mid D$, $D>0$, and $m\ge6$, use the rational number
$$
 \begin{split}
   S_{m,D}&=\sum_{j=1}^{m} w_{m,j}T(D(m+j)),\\
   w_{m,j}&=(-1)^{j-1}{m+j-1\choose j-1}{2m\choose m-j}.              \tag{1}
 \end{split}
$$
Write $\Omega\mathcal O_K$ for the period lattice in the specified differential. Uniformly for $D\ge6$,
$$
 \frac{D^2S_{m,D}}{(\Omega/90)^6}
  =\frac12\left(\left(\sum_{l=m+1}^{2m}\frac1l\right)^2
                   +\sum_{l=m+1}^{2m}\frac1{l^2}\right)
      + O\left(m16^m7^{-D(m+1)/2}\right).                             \tag{2}
$$
In particular the left hand side tends to $(\log 2)^2/2$ in the real topology.

For every sufficiently large ordinary $p$ with $p-1\mid D$, let $C_p(X)$ be the original unit-restricted trivial tame series. There is a fixed $\sigma_p\in p^2\mathbf Z_p$ given in (5), with
$$
      v_p(\sigma_p)=2+v_p([X^2]C_p).
$$
This includes the value infinity. In the local marking use $v_p(p)=1$. If $a=1-1/(p-1)$, then
$$
 v_p(S_{m,D}-\sigma_p)\ \ge\
 E_{m,D,p}:=\min\left\{D(m+1)+2,\,
   2+\lceil a(m-6)\rceil+m v_p(D)+v_p((2m)!/m!)\right\}.             \tag{3}
$$
Thus one rational value with $v_p(S_{m,D})<E_{m,D,p}$ proves finiteness of the entire usual $\Sha(A/\mathbf Q)[p^\infty]$. Its valuation gives the exact valuation of the original quadratic coefficient. These tests involve no period in their rational input. With $D_m=6\operatorname{lcm}(1,\ldots,m)$, the **single** sequence $S_{m,D_m}$ converges to $\sigma_p$ at every sufficiently large ordinary prime. Its real size is asymptotic to $(\Omega/90)^6(\log2)^2/(2D_m^2)$.

The [two-type linear window](2026-12-12-one-binomial-normalizes-both-types-and-linear-forms-in-the-target-alone-read-all-depths.md) reads a first derivative of the degree-$90$ section in the additive frame on a different model and isolates reduced denominators. The [balanced rational sequence](2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md) reads the order of the present source by an eventual slope. Here the local limit is its actual quadratic coefficient times a fixed calibrated scalar, the error is explicit from the first window, and the full signed real window has a nonzero scaled limit.

## Regular division at the center

Use the ordinary integral unit measure $\nu_p$ of $G_0$, write $\gamma=1+p$, and let $u_p$ be the unit for which the moments of the full additive measure before restriction are $u_p^{-n}J_n$. The [original ordinary comparison and its character shift](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md) give $C_p\in X^2\mathcal O[[X]]$, in fact $X^{2+t_p}\mid C_p$ for the usual primary corank $t_p$. Let $C_{6,p}(X)$ be the same unit measure weighted by $x^6$ before taking the trivial wild variable. Thus for $p-1\mid n$, nonnegative,
$$
 C_p(X_n)=\int x^n\,d\nu_p,\qquad
 C_{6,p}(X_n)=\int x^{n+6}\,d\nu_p,\qquad X_z=\exp(z\log\gamma)-1 .
$$
At a nonnegative exponent zero the first formula just means the mass. For all positive exponents here the unit-restriction Euler factor is $e_n=1-\pi^{n+1}/p$, in the CM generator convention of the balanced rational sequence, so $\int x^n\,d\nu_p=e_nu_p^{-n}J_n$. The convention using an additional old-character unit in the second term gives the same bounds. Since $J_6$ is fixed and nonzero, $C_{6,p}(0)=e_6u_p^{-6}J_6$ is a unit after finitely many fixed exceptions. It has an inverse in the integral power series ring. Set $U_p(X)=C_p(X)/X^2$. The function
$$
 g_p(z)=u_p^{-6}\prod_{i=1}^6(z+i)
       \left(\frac{X_z}{z}\right)^2
       \frac{U_p(X_z)}{C_{6,p}(X_z)}                                  \tag{4}
$$
is analytic on the closed unit disk. Its value at zero is
$$
       \sigma_p=\frac{6!\,(\log\gamma)^2}{e_6J_6}\,[X^2]C_p.           \tag{5}
$$
In particular the marking period cancels in this normalization. The formulas can first be read in the completed unramified coefficient field; (3) then shows that $\sigma_p$ belongs to $\mathbf Q_p$. At positive multiples $n$ of $p-1$,
$$
            T(n)=g_p(n)\,e_{n+6}/e_n,\qquad
                       v_p(T(n)-g_p(n))\ge n+2.                       \tag{6}
$$
Indeed $v_p(e_n-1)=n$, and (4) takes values in $p^2\mathcal O$ throughout $\mathbf Z_p$. No division by a possibly small original moment enters this estimate.

## Interpolation with an integral error bound

The $w_{m,j}$ are the Lagrange coefficients for evaluation at zero on $D(m+1),\ldots,2Dm$; the factor $D$ cancels in the product formula for the coefficients. They are integers. Write $g_p(z)=\sum g_kz^k$. The coefficients of $X_z/z$ have valuation at least $1+ak$ in degree $k$, since $v_p((k+1)!)\le k/(p-1)$. The corresponding bound for $X_z$ is at least $ak$ in degree $k$, with zero constant term. Substitution of this series in the integral quotient in (4) preserves the latter bound. Multiplication by the polynomial of degree six gives
$$
                   v_p(g_k)\ge2+a\max(0,k-6).                         \tag{7}
$$
Writing the interpolation residual on the monomial $z^k$ as a divided difference, it vanishes for $k<m$. For $k\ge m$ it is, up to a sign, the product of all $m$ nodes times their complete homogeneous symmetric polynomial of degree $k-m$. This follows by interpolating $(1-zY)^{-1}$ and comparing powers of $Y$. That polynomial is integral at integral nodes. The product has valuation $m v_p(D)+v_p((2m)!/m!)$. Summing the convergent errors of (7) therefore gives the second bound inside the minimum in (3); (6) and integrality of the weights give the first. All estimates apply also when $D$ varies with $m$. At any fixed sufficiently large ordinary prime $p$, $p-1\mid D_m$ for all $m\ge p-1$, and (3) tends to infinity.

## The same window in the real embedding

For $6\mid n$, absolute convergence of the original lattice expansion gives
$$
    T(n)=\frac{(\Omega/90)^6}{n^2}
                           \frac{\mathscr E_n}{\mathscr E_{n+6}},
 \qquad
 \mathscr E_n=\prod_{\mathfrak l=(c)\nmid 90}
                        (1-t(c)c^{-n-1})^{-1}.
$$
All these factors are nonzero, and the full products are real positive in the real lattice convention. The smallest allowed nonidentity norm is seven, hence the quotient is $1+O(7^{-n/2})$ uniformly at our exponents. Each interpolation weight has absolute value at most $16^m$. Finally, for $l=m+1,\ldots,2m$ put $P(x)=\prod_l(x+l)$. Partial fractions give
$$
        \sum_{j=1}^m\frac{w_{m,j}}{x+m+j}
                       =\frac{1-P(0)/P(x)}{x}.
$$
Taking minus the derivative at zero yields precisely the half-sum in (2). This proves the uniform real estimate and eventual positivity. A lower bound for the number of ordinary primes at which the rational valuations fall strictly below (3) would establish new finiteness instances. The real limit alone does not bound the reduced numerators at those primes.
