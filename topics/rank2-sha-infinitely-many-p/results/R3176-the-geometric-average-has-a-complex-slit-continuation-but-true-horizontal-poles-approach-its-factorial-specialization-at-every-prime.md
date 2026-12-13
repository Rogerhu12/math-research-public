# R3176 — The geometric average has a complex slit continuation but true horizontal poles approach its factorial specialization at every prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-geometric-average-has-a-complex-slit-continuation-but-true-horizontal-poles-approach-its-factorial-specialization-at-every-prime.md)。以下保留全部证明正文。

# The geometric average has a complex slit continuation but true horizontal poles approach its factorial specialization at every prime

Use the [global inverse for the ordinary fourth-order test](../notes/2026-12-13-one-global-inverse-of-an-explicit-geometric-average-tests-the-original-characteristic-zero-order-at-every-prime-in-a-fixed-positive-density-class.md), with $A(x)=x^4-2x^2-3$ and the genuine $G(\exp_E z)=\sum_{j>0}a_jz^j$. The positive six-divisible $a_j$ are all nonzero and grow at most exponentially by the [original absolutely convergent Hecke evaluation](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md). Other weights are zero. Put $D=16j$ and
$$
 f_j(x)=(A(x)^j-1)^4,\quad
 P_j(r)=(1-r)^{D+1}\sum_{n\ge0}r^n f_j(n),\quad
 U_D(r)=(1-r)^{D+1}\sum_{n\ge0}r^n n^D .
$$
These are integral polynomials, and $P_j(1)=U_D(1)=D!$. We compare two characteristic-zero germ families
$$
     H(r,z)=\sum_j a_j\,\frac{(1-r)^D}{P_j(r)}z^j,\qquad
     H^*(r,z)=\sum_j a_j\,\frac{U_D(r)}{P_j(r)}z^j .                 \tag{1}
$$
In the Néron parameter, both have the same vertical integrality criterion as the original inverse. At $p\equiv7\bmod12$ this is divisibility by $X^4$ of the actual ordinary native measure. All sufficiently large primes outside this class have automatic vertical integrality. Indeed $H^*$ is obtained from $H$ by the geometric average of the integral endomorphisms $\rho_{n^{16}}$ with the original geometric measure. On restriction to units, followed by native projection, its multiplier has augmentation the geometric mass of the units, a Gauss unit since $\sum_{n=1}^{p-1}r^n$ is a nonzero residue polynomial. Multipliers with $p\mid n$ have no unit contribution. Thus the converse at the native character survives multiplication, and the forward direction follows directly from integrality of the averaging operator. All measures in this vertical assertion are taken at the Gauss valuation with $r$ transcendental in the residue field.

The unnormalized $H$ is meromorphic on $(\mathbf C\setminus(-\infty,0])\times\mathbf C$ with a locally finite union of horizontal polar fibers. In particular $r=1+T$ lies on exactly the natural slit plane of the inverse elliptic uniformization in $T=225/x^3$. Nevertheless, for every rational $p>3$, some true horizontal poles of **each** family approach $r=1$ arbitrarily closely $p$-adically. Neither family has a common analytic bidisk there, even after the monomial factorials have been divided out in $H^*$. For Haar-almost every $\eta\in\mathbf Z_p$ the individual diagonal germs $H(1+T,\eta z(w))$ and $H^*(1+T,\eta z(w))$ each have zero radius in $T$, where the sixth root $w$ and additive parameter satisfy $z(w)=w$ times a unit and $w^6=T$ after a fixed harmless change of scale. This generic assertion does not decide the single rational diagonal $\eta=1$.

## Uniform complex comparison on the entire slit

Write $x=-\log r$ in the principal strip. Uniformly on any compact set of the slit, including neighborhoods of $r=1$,
$$
         P_j(r)=D!\left(\frac{1-r}{x}\right)^{D+1}
                                     (1+O(1/j)).                      \tag{2}
$$
At $r=1$ the quotient has its removable value one. To verify this, put $M_i(r)=\sum_{n\ge0}n^i r^n$ for $i\ge1$, and $M_0(r)=(1-r)^{-1}$. For $i\ge1$ the partial fractions of the exponential give
$$
      M_i(e^{-x})=i!\sum_{b\in\mathbf Z}(x+2\pi i b)^{-i-1}.
$$
For example the case $i=1$ is the standard partial fraction expansion of $1/(4\sinh^2(x/2))$; the others follow by differentiation. On the indicated compacta the pole at $0$ is strictly nearer than every other pole. Thus $x^{i+1}M_i/i!=1+O(\theta^i)$ there for some $\theta<1$, with bounded ratio also for $i=0$.

The coefficient of $n^{D-2k}$ in $A(n)^{4j}$ is bounded by $(C D)^k$, with an absolute $C$, by expanding $(1-2n^{-2}-3n^{-4})^{4j}$. For $2k\le D/2$ the factorial ratio $(D-2k)!/D!$ is at most $(D/2)^{-2k}$. After multiplying by $|x|^{2k}$ the total from $k\ge1$ in this range is $O(1/D)$. The sum of all coefficient magnitudes is at most $6^{4j}$, so terms of degree at most $D/2$ have negligible total after the same normalization. The terms from $A(n)^{3j}$ and the smaller powers are negligible as well, by their factorials at degree at most $12j$ and their exponential coefficient bounds. This proves (2). The factor $(1-r)/x$ has no zeros on the slit. Consequently only finitely many $P_j$ have zeros on any given compact subset there. The remaining terms of $H$ converge normally, with uniformly factorially decreasing bounds in $j$ on compact $z$-disks. The same argument gives a positive $z$-radius locally for $H^*$ away from the polar fibers; the extra factorial has been removed in that family.

For the specialization $r=1+T$, each denominator polynomial has constant $D!$. In physical degree $N$ in $w$, the unnormalized term at $j$ starts at degree $97j$, while the normalized term starts at $j$. Thus no numerator polynomial of large height contributes an exterior denominator prime at its constant specialization: the polynomial factors contribute only primes at most $16N$, or at most $16N/97$ for $H$. The expansion of the inverse elliptic integral in $w$ also has no denominator primes exceeding $N+1$ through these degrees, up to the fixed scale. This follows from $z(w)=w\int_0^1(1+w^6t^6)^{-1/2}\,dt$ on $E_1$. The same cutoff up to fixed exclusions applies to the original $a_j$: converting an integral elliptic germ to additive coordinates through degree $j$ in a residue characteristic greater than $j+1$ uses only invertible integration indices and a series inversion of unit linear coefficient.

## The first correction and genuine poles near the endpoint

At $r=1+T$, direct expansion gives, for $D=16j$,
$$
 \frac{P_j(1+T)}{D!}
  =1+\frac{D+1}{2}T+
      \left(\frac{(D+1)(3D-2)}{24}
                      -\frac1{2(D-1)}\right)T^2+O(T^3).             \tag{3}
$$
In fact the pure monomial contributes $(T/\log(1+T))^{D+1}$ to this precision. The coefficient of $n^{D-2}$ in $f_j$ is $-8j=-D/2$ and there is no degree-$D-1$ term. Its normalized moment adds $-x^2/(2(D-1))$ at order two. This proves (3). For $U_D/D!$ the last subtraction is absent.

For every $h\ge1$ choose arbitrarily large positive $6\mid j$ satisfying $16j\equiv1\bmod p^h$. The linear coefficient in (3) is integral, and the quadratic coefficient has valuation $-v_p(D-1)$. A polynomial with constant one and finite roots $\alpha_i$ in $T$ has quadratic coefficient $\sum_{i<k}(\alpha_i\alpha_k)^{-1}$. Hence it has a root with
$$
                     v_p(\alpha_i)\ge \tfrac12 v_p(D-1)\ge h/2 .    \tag{4}
$$
The original numerator in (1) is nonzero at this root.

Nor does the monomial numerator cancel all these roots. Uniformly in $D\ge16$, $U_D(1+T)/D!$ has no zeros on $|T|_p\le p^{-2}$. To see this put $x=-\log(1+T)$ and expand $h(x)=1/(1-e^{-x})-1/x$, which is bounded on $|x|_p\le p^{-1}$. More precisely its norm there is at most $p$: on this disk $(1-e^{-x})/x$ differs from one by norm at most $p^{-1}$ for $p>3$, so the apparent pole is removable with bounded norm. Divided differentiation of order $D$ costs at most $p^D$ on the same disk, by the binomial coefficient estimate on the power series. It follows that
$$
 \frac{U_D(1+T)}{D!}
 =\left(\frac{-T}{x}\right)^{D+1}
    \left(1+(-1)^D x^{D+1}\frac{h^{(D)}(x)}{D!}\right).
$$
The second term inside the parentheses has norm strictly below one for $|T|_p\le p^{-2}$. The first factor is a nonvanishing unit. Thus for unbounded $h$ the roots in (4) remain actual poles after normalization. Multiplication by the original nonzero $a_j$ does not affect them.

More generally, for any fixed transverse Taylor order $k$, the coefficient of $T^k$ in $U_D(1+T)/P_j(1+T)$ is eventually a rational function of $j$ regular at $j=0$. Indeed in log coordinates and up to order $k$ the pure monomial exponential-pole factor cancels. For large $j$ the lower powers $A^{3j},A^{2j},A^j,1$ have degree less than $D-k$ and disappear, and the regular parts of the exponential moments also disappear. The remaining correction before taking the reciprocal is
$$
  1+\sum_{l=1}^k
       \frac{[v^l](1-2v^2-3v^4)^{4j}}
             {D(D-1)\cdots(D-l+1)}\,x^l
                  \pmod{x^{k+1}} .
$$
For $l>0$ the numerator is a polynomial in $j$ vanishing at zero and the denominator has only a simple zero there. Truncated inversion and $x=-\log(1+T)$ preserve regularity at zero. In particular the quadratic coefficient of the normalized ratio is $+1/(2(16j-1))$. The $A^{3j}$ term in the fourth difference cannot occur before transverse order $4j$. These facts describe the specialization at large positive weights; they do not continue the full four-term cancellation to the central $p$-adic weight by any fixed Taylor extraction.

## Almost every single $p$-adic slope

We include the diagonal argument because individual summands having poles need not imply a pole for any prescribed diagonal. Write either specialized formal series as $\sum_{m\ge0}S_m(\eta)T^m$. The $S_m$ are polynomials of degree at most $6m$, since $z(w)^j$ starts in $T^{j/6}$. Suppose the set of $\eta\in\mathbf Z_p$ giving positive radius has positive Haar measure. For some constant $M$ a subset $S$ of measure $\delta>0$ then satisfies $|S_m(\eta)|_p\le M^{m+1}$ simultaneously at all $m$.

For every polynomial $B$ of degree $d$ over $\mathbf C_p$ one has
$$
              \log\|B\|_{1}\le \sup_{x\in S}\log|B(x)|_p+C_{p,\delta}d .
$$
Factor the polynomial. Only roots $\alpha$ with $|\alpha|_p\le1$ can decrease its logarithmic value below its Gauss norm. The Haar integral of $-\log|x-\alpha|_p$ over $S$ is bounded independently of $\alpha$, since the measure of the intersection of $\mathbf Z_p$ with a disk of radius $p^{-l}$ is at most $p^{-l}$ for integral $l\ge0$. Integrate and divide by $\delta$ to get the inequality. Thus $\|S_m\|_1\le(M')^{m+1}$, giving one common positive $T$-radius for the coefficient series of every $\eta^j$.

But that coefficient is exactly the appropriate rational function of $1+T$ in (1) times $a_j z(w)^j$. In some fixed smaller $p$-adic disk $z(w)^j=T^{j/6}$ times a nonvanishing analytic factor, up to the fixed scale; this follows from the analytic inverse elliptic coordinate having unit initial coefficient after scaling. The genuine poles (4) in this disk contradict the common radius. This proves the two measure-zero exceptional-set assertions. The argument concerns the transverse endpoint $r=1$. It leaves the original vertical Gauss nonintegrality question open.
