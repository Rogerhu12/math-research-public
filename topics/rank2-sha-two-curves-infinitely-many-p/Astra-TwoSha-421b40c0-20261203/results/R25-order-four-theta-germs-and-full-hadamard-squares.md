# R25 — The fixed toric sections have exact order four, and their full coefficientwise squares are products of the two original central germs

**已证明；中间进展。** The fixed nonzero inputs and off-central unit sector do not establish infinite-prime finiteness of either ordinary Tate–Shafarevich group.

Take $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. Keep the finite test vector, the CM type, the marked curve and the primitive periods of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Put $u=\bar\psi_b(\mathfrak l)$ for its chosen oriented prime above $\ell$, so $u\bar u=\ell$. We work first with the indicated characteristic-zero marking. Statements for its simultaneous algebraic conjugates follow by conjugation, including conjugation of the scalars and the CM orientation.

For $a=b,d$ write $F_a(t)$ for the original weight-one reference or numerator section in the frame $dx/(2y)$ on $y^2=x^3-a^2x+t$. Write $F_\theta(t)$ for the fixed cuspidal section of R23 on the $b$ chart. At the square CM point both of these latter cusp sections, one for each pair, have a zero of **exactly order four**. In the formal period frame $qX^m$ each is supported on exponents divisible by four. Their first surviving coefficients $\kappa_{\theta,4}$ are nonzero fixed algebraic numbers. This also gives a prescribed off-central sector of signed rational units at every sufficiently large inert prime.

There is an identity throughout the fixed formal germs. Use the common coordinate $s=t/a^3$ of [R18](R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md) and put $\widetilde\kappa_{a,m}=a^{3m}\kappa_{a,m}$, $\widetilde\kappa_{\theta,m}=b^{3m}\kappa_{\theta,m}$. Denote the three series in the common period variable $X$ by $G_e(X)=\sum_m\widetilde\kappa_{e,m}X^m$. Let $P_4G(X)=\frac14\sum_{j=0}^3G(i^jX)$, and let $\odot$ denote coefficientwise multiplication. For a fixed $D\in\overline{\mathbf Q}^{\times}$,
$$
 G_\theta\odot G_\theta
   =D\left((P_4G_b)\odot(P_4G_d)\right)((u/\bar u)X).             \tag{1}
$$
In particular (1) covers every individual zero of either reference or numerator, with no division. The product is a Hadamard product in the stated period coordinate.

## The exact symmetry on the finite test vector

Let $\varphi_h$ have the fixed finite component of R23 and its archimedean component raised $h$ times, for any integer $h\ge0$. Its right rotation at $\iota(e^{i\beta})$ acts by $e^{-i(2h+1)\beta}$. Put $\gamma=1+i\in K^\times$ and let $\xi_0=\rho\theta^{-1}$ as in R23. At every odd finite place $\gamma$ belongs to the unit torus. At $2$ the actual test vector in R23 §2 transforms under the whole of $K_2^\times$, including $\gamma$. Thus right translation of the finite vector by $\iota(\gamma_f)$ acts by $\xi_{0,f}(\gamma)^{-1}$. The central positive-real dilation at infinity acts trivially and $\gamma/|\gamma|=e^{i\pi/4}$. As $\xi_0$ is trivial on $K^\times$, $\xi_{0,f}(\gamma)^{-1}=e^{i\pi/4}$. Rational automorphy gives
$$
 \varphi_h(1)=\varphi_h(\iota(\gamma))
       =e^{-ih\pi/2}\varphi_h(1).
$$
By R23 (4) and the algebraic frame comparison, this proves $\kappa_{\theta,h}=0$ unless $4\mid h$. In particular $G_\theta=P_4G_\theta$. The argument uses the full torus line at the dyadic place. It does not assert that the isogeny of degree two preserves the original full tame marking.

The value $\kappa_{\theta,0}=0$ was proved in R23 using $L(E_d,1)=0$. For $h=4$ the four central values used by R23 are strictly positive by the calculation below. Its bilinear period formula, with all the nonzero local factors checked there, proves $\kappa_{\theta,4}\ne0$, and the original central coefficient formula also gives $\kappa_{b,4}\ne0$. Since $X=t+O(t^2)$ and $q(0)=1$, the formal order in $X$ gives the stated order of the algebraic section in $t$.

## Four fixed central values, with rational error bounds

Write $L_a(4)=L_K(\bar\psi_a^9,5)$ for $a=1,3,137,219$. The following inequalities have rational endpoints.
$$
\begin{array}{c|c}
 a&10^4 L_a(4)\\ \hline
 1&(25059,25060)\\
 3&(6430,6431)\\
 137&(1618,1619)\\
 219&(97,98)
\end{array}
$$
The complete independent integer calculation is [checks/check-r25-weight-four.mjs](../checks/check-r25-weight-four.mjs). Run it with Node.js. All four intervals and all finite error inequalities below are checked in integer arithmetic.

The character $\bar\psi_1$ on any ideal prime to $2$ is the conjugate of its primary generator. Its conductor is $(1+i)^3$. Its unit character has order dividing four, so raising it to the ninth power preserves that conductor. The extra character for $E_a$ is $\chi_a\circ N$. For $a\equiv3\bmod4$, one can equivalently use $\chi_{-a}$ over $K$, since its difference from $\chi_{4a}$ is $\chi_{-4}$, trivial on idele norms from $K$. Thus the twist adds no dyadic conductor. At each odd prime of $K$ over $q\mid a$ the twist has conductor exactly one. At a split place this is the tame quadratic character of the residue field, and at an inert place its pullback by the surjective residue norm is still nontrivial. Raising to the ninth power preserves it. This gives the primitive Gaussian conductor $(1+i)^3(a)$ in these four cases, and the rational conductor of the weight-ten induction is $N_a=|D_K|N((1+i)^3(a))=32a^2$. Its coefficients are real. Its root number is $+1$ as checked for all $4\mid h$ in [the local-sign proof](../../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md): the unitary dyadic inducing character is unchanged since $9\equiv1\bmod8$, the odd ramified factors are independent of the weight by inverse unramified constituent cancellation, and $i^{10}=-1=i^2$. At $h=0$ each $a\equiv1,3\bmod8$ has sign $+1$ by the congruent-number root number formula cited there, which also applies to $a=1,3$.

For odd norms the primary generator $z=x+iy$ is characterized by $x$ odd, $y$ even and $x+y\equiv1\bmod4$. The four Gaussian units represent the four units modulo $(1+i)^3$, giving a unique such generator for each odd ideal. The primary conjugate is also primary. Any such norm $n$ is $1\bmod4$, so rational quadratic reciprocity gives the twist $\chi_a(n)=\prod_{q\mid a}(n\mid q)$, with value zero at non-coprime $n$. Hence the real Fourier coefficients are exactly
$$
 A_a(n)=
    \left(\prod_{q\mid a}(n\mid q)\right)
    \sum_{\substack{x^2+y^2=n\\x\ {\rm odd},\ y\ {\rm even}\\x+y\equiv1\ (4)}}
        \operatorname{Re}\big((x+iy)^9\big).
$$
The real-part polynomial has coefficients $1,-36,126,-84,9$ on $x^{9-2j}y^{2j}$. This sums once per ideal, without dividing by four a second time. The number of ideals of norm $n$ is at most the divisor count $\tau(n)$, by factorization at split, inert and ramified primes. Thus $|A_a(n)|\le\tau(n)n^{9/2}\le2n^5$.

For completeness, let $f_a(i y)=\sum A_a(n)e^{-2\pi ny}$. Its Mellin integral is the completed weight-ten $L$-function. With $v=y\sqrt{N_a}$ the centered integrand $v^5 f_a(iv/\sqrt{N_a})$ is invariant under $v\mapsto1/v$ by the positive Fricke functional equation and the reality of the primitive form. Splitting the integral at $1$ therefore gives twice its integral from $1$ to $\infty$. Integrating each exponential there is absolutely convergent. Since $\Gamma(5,x)=4!e^{-x}E_4(x)$ with $E_4(x)=\sum_{r=0}^4x^r/r!$, this proves the exact formula
$$
  L_a(4)=2\sum_{n\ge1}\frac{A_a(n)}{n^5}e^{-c_a n}E_4(c_a n),
     \qquad c_a=2\pi/\sqrt{N_a}=\pi/(\sqrt8\,a).                  \tag{2}
$$
This is the elementary one-Gamma case of the Mellin-splitting method; see [Dokchitser, *Computing special values of motivic L-functions*](https://arxiv.org/abs/math/0207280). Here the displayed derivation fixes the factor two, the scale of the central argument and the original primitive coefficients.

The truncation is $H=16000$. Since $e^{-x}E_4(x)$ decreases, the absolute tail is bounded by
$$
 \frac4{c_a}\,e^{-c_aH}
       \sum_{r=0}^4(5-r)(c_aH)^r/r!.
$$
One has $c_a>1/200$ and $c_aH>80$. The expression $e^{-y}\sum(5-r)y^r/r!$ is the integral of a positive function from $y$ to infinity, so it decreases. The bound obtained by using $1/c_a<200$, $y=80$ and $e>8/3$ is strictly less than $10^{-23}$.

For the Machin identity used below, the tangent addition formula gives $\tan(4\arctan(1/5))=120/119$ and $\tan(4\arctan(1/5)-\arctan(1/239))=1$. The latter angle lies between $0$ and $\pi/2$, so it is $\pi/4$.

The checker uses $S=10^{52}$ integer ticks and replaces $\pi/\sqrt8$ by $A/D$, with $A=111072073453959156175$ and $D=10^{20}$. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and 48 alternating terms give outward intervals in ticks; the integer squares prove $A/D<\pi/\sqrt8<(A+1)/D$. The absolute derivative of $e^{-x}E_4(x)$ equals $e^{-x}x^4/24<1$ on the positive axis. Using $|2A_a(n)/n^5|\le4$, replacing $c_a$ by $c'=A/(Da)$ in the finite sum costs at most $4\sum_{n\le H}n/D<10^{-11}$.

For $e^{-c'}$ sum the first 64 alternating Taylor terms, truncating each absolute term to an integer tick. The remainder is at most $(6/5)^{64}/64!<1/S$. Thus the error is at most $65/S$. The checker verifies the resulting tick lies strictly between $0$ and $S$. Its successively multiplied, downward-rounded powers have error at most $66n/S$ by induction. At all finite arguments $E_4(c'n)<2\cdot10^{16}$. Compute $E_4(c'n)$ exactly with denominator $24(Da)^4$ and truncate each signed summand towards zero to the nearest tick in that direction. The combined error from these powers and the final divisions is at most
$$
  \bigl(H+4\cdot66\cdot(2\cdot10^{16})\sum_{n\le H}n\bigr)/S<10^{-22}.
$$
The total error is below $10^{-10}$. The checker compares both ends of this enlarged integer interval with each claimed pair of endpoints. In particular positivity here is independent of using a large unspecified Greenberg weight.

## The full product in the common period variable

For every $4\mid m$ with $L_b(m)\ne0$, put $R_m^\theta=c\bar u^m\kappa_{\theta,m}/\kappa_{b,m}$ with the **single** $c$ of R23. It is rational at all these weights. In fact the [square-ratio proof, paragraph preceding (7)](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md) invokes [Waldspurger, §6.3, Théorème 6, p.531](https://www.imj-prg.fr/wp-content/uploads/2020/prix/waldspurger1983.pdf) on the original induction of $\psi_1^{2m+1}$. The even weight $2m+2$, rational eigenvalues, dyadic conductor, self-twist by $\chi_{-4}$, and the equality of the two twist classes at every ramified place require only $4\mid m$. The relevant pairs of fundamental discriminants are $(-548,-4)$ and $(-219,-3)$; their respective ratios $\ell$ are $1\bmod8$. The radial restriction in that proof established the nonvanishing of the denominator, which is assumed in the present assertion. Hence $\ell^{m+1/2} L_d(m)/L_b(m)$ is a square in $\mathbf Q$. By R23 it is $(R_m^\theta)^2$, so the chosen element $R_m^\theta$ is itself rational.

For these weights, the same original period calculation as (7) in that proof gives
$$
   \kappa_{d,m}=C\ell^{1-4m}(R_m^\theta)^2\,\kappa_{b,m}
$$
with the same fixed $C\ne0$ at the given marking. Indeed the period ratio is $\ell^{-1/2}$, the period-coordinate tangent ratio is $\ell^{-3}$ and the conductor factor ratio is $\ell$; every step uses only $4\mid m$. Rearrangement gives
$$
   \kappa_{\theta,m}^2=(C\ell c^2)^{-1}
       (\ell^4/\bar u^2)^m\kappa_{b,m}\kappa_{d,m}.
$$
If $L_b(m)=0$, the denominator-free bilinear R23 (5) at its fixed nonzero calibration gives $\kappa_{\theta,m}=0$. The original reference gives $\kappa_{b,m}=0$. Thus the rearranged identity also holds in this case. In $s=t/a^3$ both $q=1/B$ and $X_a(a^3s)/a^3=sU/B$ are common by the hypergeometric formulas. Rescaling the displayed identity multiplies its exponential factor by $(b/d)^{3m}$ and reduces it to $(\ell/\bar u^2)^m=(u/\bar u)^m$. This proves (1) with $D=(C\ell c^2)^{-1}$, since every other coefficient vanishes on both sides.

At the level of the underlying period disk, $X\mapsto(u/\bar u)X$ is the action of a genuine fixed rational isogeny correspondence. In complex coordinates take the linear fractional action of the rational matrix $\iota(\bar u)$ fixing $i$; its derivative at $i$ is $\det(\iota(\bar u))/(ci+d)^2=u/\bar u$, where $ci+d=\bar u$. A fractional linear map fixing $i$ and $-i$ acts on $Z=(\tau-i)/(\tau+i)$ by its derivative at $i$. Since $X$ is a fixed multiple of $Z$, this realizes the scale. The determinant is $\ell$. On a full-level chart the two legs are interpreted on the usual common finite level for the correspondence, with their respective marks. In particular, when $\ell$ divides a marking level, this statement about the period argument supplies no endomorphism preserving that full marking. Formula (1) used the prescribed marks throughout independently of this interpretation.

## Signed roots in the first nonzero angular sector

Fix $r\ge0$ with $4\mid r$ and $L_b(r)\ne0$. For sufficiently large inert $p$, put $M=p+1$. If $0\le j<p$ and $j+r<p$, the $\kappa_{b,r}$ and the fixed normalization factors are units outside finitely many $p$. The actual congruence of [R22](R22-all-original-angular-sectors-and-divided-derivative-congruences.md) applies to both of the fixed integral germs on this **same** $b$ chart:
$$
 p^j\kappa_{e,jM+r}\equiv c_b^j \binom{r+j}{j}\kappa_{e,r}
   \pmod p,\qquad e=b,\theta.
$$
Here $c_b\ne0$ in the residue field and the binomial coefficient is a unit in this range. Hence the reference denominator at $jM+r$ is nonzero. Dividing and using $\bar u^{p+1}\equiv\ell\bmod p$ gives
$$
 R_{jM+r}^\theta\equiv\ell^j R_r^\theta\pmod p.                  \tag{3}
$$
Both sides are rational and integral at $p$. For $r=4$ the fixed value $R_4^\theta$ is nonzero by (2), so (3) is an explicit sector of units for every $0\le j\le p-5$ and every sufficiently large inert prime, including a prime at which the original radial first digit vanishes. On $r=0$ one has $R_0^\theta=0$ and the first nontrivial divided relation remains R23 (6). The new nonzero sector and full product (1) leave open the required nonzero divided radial digit at infinitely many primes.
