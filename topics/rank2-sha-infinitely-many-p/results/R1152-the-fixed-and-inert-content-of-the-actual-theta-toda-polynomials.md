# Bad primes 2 and 3 and the inert quadratic terms in the height of the complete theta Toda polynomial

Research date 2026-12-06. On $E_b:y^2=x^3+b$, let $z$ have differential $dx/(2y)$ and use $\sigma'(0)=1$. We work first at $b=17$ with any of the three sections $U=S,H_3,H_5$ in [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Write $\epsilon=\operatorname{ord}_0U$, equal to $6,0,0$ respectively, and
$$
 U=\sigma^{34}P(x),\quad [z^\epsilon]U=1,\qquad
 A_N(x)=\sigma^{-34N}\det\big((7U)^{(i+j)}\big)_{0\le i,j<N}
       =\sum_k a_{N,k}x^k\in\mathbf Z[x].
$$
The results for all $N$ include
$$
 \begin{aligned}
 v_2(\operatorname{cont}A_N)&\ge 2\sum_{i<N}v_2(i!),\\
 v_3(a_{N,k})&\ge 2\sum_{i<N}v_3(i!)
       -\frac{N(N-1)+(34-\epsilon)N-2k}{4},\\
 v_3([z^{\epsilon+6j}]U)&=-j-v_3(j!) \qquad(j\ge0).
 \end{aligned} \tag{1}
$$
The first two assertions are divisibility bounds. The last is an exact valuation for each individual coefficient. Among all good inert primes $q\ge5$, the full quadratic term $N^2/(q^2-1)$ per place is also available in the same coefficient content. At $q=17$ this latter statement is applied to the integral frame $b=1$, then transported with its exact homogeneity to $b=17$.

## 1. The additive formal coordinate at the two bad primes

At $p=2,3$, the smooth locus of the reduced integral Weierstrass cubic is an additive group over the geometric residue field. At $2$ its equation after translating $y$ is a cusp $Y^2=x^3$. At $3$ translate $x$ to obtain the same cusp. The smooth points of this cubic have the usual additive parameter, or equivalently the normalization is $\mathbf P^1$ with one point above the cusp and smooth locus $\mathbf A^1$ with the additive group law. In particular the reduction of multiplication by $p$ is the zero morphism. In the parameter $t=-x/y$ at infinity, the integral formal group therefore satisfies
$$
 [p](t)=pt+\sum_{n\ge2}p c_n t^n,\qquad c_n\in\mathbf Z_p .
$$
Set $L_j(t)=[p^j](t)/p^j$ for $j\ge0$. Induction gives $L_j\in t\mathbf Z_p[[t]]$ and
$$
 L_{j+1}-L_j=\sum_{n\ge2}c_n p^{j(n-1)}L_j^n\in p^j t^2\mathbf Z_p[[t]].
$$
The limit has slope one and satisfies $L([p](t))=pL(t)$. Over $\mathbf Q_p$ this determines the formal logarithm: comparison with its known formal logarithm, or induction on the coefficients, leaves the coefficient multiplier $p^k-p\ne0$ at each $k>1$. Hence $z=L(t)$ and its compositional inverse have integral coefficients. As the Weierstrass formal Laurent expansions have integral coefficients, both
$$
 X(z)=z^2x(z),\qquad Y(z)=-z^3y(z)
$$
are units in $1+z^6\mathbf Z_p[[z^6]]$. The powers of six follow from the CM symmetry.

## 2. Two isogenies and the actual complex sigma series

Set $F(z)=\sigma(z)/z\in1+z^6\mathbf Q[[z^6]]$. For $\alpha=\sqrt{-3}$ the kernel of $[\alpha]$ consists of $O$ and $(0,\pm\sqrt{17})$, the fixed points of $[\omega]$ for a primitive cubic root of unity $\omega$. The quotient $\sigma(\alpha z)/\sigma(z)^3$ is elliptic: the exponents in its quasi-period factors cancel on the equianharmonic lattice because $\eta(\lambda)$ is proportional to $\bar\lambda$, and the signs agree because $\alpha=1+2\omega\equiv1\bmod 2\operatorname{End}(E)$. Its divisor and leading coefficient give
$$
 \sigma(\alpha z)=\alpha\,x(z)\sigma(z)^3,\qquad
 F(\alpha z)=X(z)F(z)^3. \tag{2}
$$
Likewise sigma duplication, or the matching divisor and leading coefficient on the three nonzero two-torsion points, gives
$$
 \sigma(2z)=-2y(z)\sigma(z)^4,\qquad
 F(2z)=Y(z)F(z)^4. \tag{3}
$$
These identities hold for the original analytic sigma and preserve its normalization.

In (2) put $p=2$, $\beta=\alpha$, $W=X$, and in (3) put $p=3$, $\beta=2$, $W=Y$. Thus $F(\beta z)=W(z)F(z)^{p+1}$ and $\beta^6\equiv1\bmod p^2$ in both cases ($\alpha^6=-27$, $2^6=64$). The series $H=F^p$ satisfies
$$
 H=W^{-1}\big(H(\beta z)/H(z)\big)^{1/p}. \tag{4}
$$
The right-hand side defines a contraction on $1+u\mathbf Z_p[[u]]$, $u=z^6$, for its $p$-adic coefficient norm. The substitution $u\mapsto\beta^6u$ fixes every integral series modulo $p^2$. If two inputs have ratio $1+p^jK$, the ratio of their two expressions inside the root belongs to $1+p^{j+2}u\mathbf Z_p[[u]]$. For $j\ge0$, the binomial root of any such series lies in $1+p^{j+1}u\mathbf Z_p[[u]]$: use $v_p\binom{1/p}{m}=-m-v_p(m!)$ and $v_p(m!)\le m-1$. This proves the contraction, including $p=2$. Its integral fixed point is the original $F^p$: over $\mathbf Q_p$ comparing two solutions of (4) in their first differing positive degree would require $\beta^{6m}=p+1$, which is impossible. We have proved
$$
 (\sigma(z)/z)^2\in1+z^6\mathbf Z_2[[z^6]],\qquad
 (\sigma(z)/z)^3\in1+z^6\mathbf Z_3[[z^6]]. \tag{5}
$$

At $2$, $34$ is even. Hence $F^{34}$ is an integral unit, the integral $X(z)$ shows that $U/z^\epsilon$ is also an integral unit, and every $h_m=m![z^m]U$ is divisible by the full $2$-part of $m!$.

At $3$, expand $x=z^{-2}-(17/7)z^4+\cdots$ in $y^2=x^3+17$. Since $(\log\sigma)''=-x$,
$$
 H=F^3=1+\frac{17}{70}z^6+\cdots,\qquad \frac{17}{70}\in\mathbf Z_3^\times.
$$
The rational power $F^{34}=H^{34/3}$ has
$$
 v_3\binom{34/3}{r}=-r-v_3(r!).
$$
The valuation decreases strictly in $r$. Each $U/z^\epsilon$ equals $F^{34}$ times a unit in $1+z^6\mathbf Z_3[[z^6]]$, by the actual polynomial and the integrality of $X$. In degree $6j$ the last allowed binomial term $r=j$ has exact valuation $-j-v_3(j!)$, and every earlier term has greater valuation. This proves the exact assertion of (1). In particular for $n\ge1$,
$$
 v_3\!\left(\frac{[z^{6n}]S}{[z^{6n}]H_3}\right)=1+v_3(n);
$$
the same holds with $H_5$ in the denominator.

## 3. A single-place determinant inequality

Suppose that in a finite extension at $p$ an element $\pi$ of valuation $\rho\ge0$ has the following three properties:
$$
 \pi^{-\epsilon}U(\pi t)\in\mathcal O[[t]],\quad
 \frac{\sigma(\pi t)^{34}}{(\pi t)^{34}}\in\mathcal O[[t]]^\times,\quad
 (\pi t)^2x(\pi t)\in\mathcal O[[t]]^\times.
$$
Assume $7$ is a $p$-unit. After the substitution $z=\pi t$, each derivative contributes its corresponding $\pi^{-1}$. The operators $\partial_t^i/i!=\partial_t^{[i]}$ preserve integral series, even after composition. Divide both row $i$ and column $i$ of the resulting matrix by $i!$, remove the factor $\pi^{\epsilon N}$ from its numerator, and divide by $\sigma(\pi t)^{34N}$. It follows that
$$
 v_p(a_{N,k})\ \ge\
    2\sum_{i<N}v_p(i!)-
    \big(N(N-1)+(34-\epsilon)N-2k\big)\rho. \tag{6}
$$
For the coefficient extraction, multiply $A_N(x(\pi t))$ by $\pi^{(34-\epsilon)N+N(N-1)}$ and divide by $\prod_{i<N}(i!)^2$. The Laurent series is integral. Since $(\pi^2x(\pi t))^k$ has $t$-order $-2k$ and a unit leading coefficient, descending induction on $k$ gives (6).

At $2$ take $\pi=1$ in (6). At $3$ take $v_3(\pi)=1/4$. For $F^{34}(\pi t)$, each degree-$6j$ coefficient has valuation at least $3j/2-j-v_3(j!)\ge0$, with unit constant. The corresponding statement for $U(\pi t)/\pi^\epsilon$ follows from the same estimate. Thus (6) gives (1).

## 4. All good inert places on the unit model

Use $b=1$ here so that every $q\ge5$ with $q\equiv5\bmod6$ is good, including $5$ and $17$. Let $X(z)=1+\sum_{m\in6\mathbf Z_{>0}}x_mz^m$. The height-two logarithm estimate is
$$
 v_q(x_m)\ \ge\ -\left\lfloor\frac{m}{q^2-1}\right\rfloor. \tag{7}
$$
For completeness, in the formal parameter $t=x^{-1/2}$ the logarithm is $z=\sum_{j\ge0}\ell_jt^{6j+1}$ with $\ell_j=(-1)^j\binom{2j}{j}/(4^j(6j+1))$. If $q=6s-1$ and $a=v_q(6j+1)>0$, the first $a$ base-$q$ digits of $j$ alternate $5s-1,s-1$, beginning with $5s-1$. In adding $j+j$ these give at least $\lceil a/2\rceil$ carries, so $v_q(\ell_j)\ge-\lfloor a/2\rfloor\ge-6j/(q^2-1)$. This is valid also for $s=1$. With $v_q(\tau)=1/(q^2-1)$, the power series $z(\tau t)/\tau$ is integral with linear coefficient one, hence has an integral formal inverse. It follows that $X(\tau t)$ is integral, proving (7).

Let $\rho_q=q/(q^2-1)$. Since
$$
 [z^m]\log F=-\frac{x_m}{m(m-1)},\qquad m\in6\mathbf Z_{>0},
$$
we claim that $v_q([z^m]\log F)+m\rho_q\ge1/(q-1)$. For $m<q+1$ neither denominator factor is divisible by $q$, and $m\rho_q\ge1/(q-1)$. For $q+1\le m<q^2-1$, the denominator loses at most one and $(q+1)\rho_q-1=1/(q-1)$. For $m\ge q^2-1$ use (7) to obtain the bound $m/(q+1)-\log_q m$. This is increasing in that range and at $m=q^2-1$ exceeds $q-3\ge2$. This proves the claim at all degrees and for all $q\ge5$ under consideration.

Take $v_q(\pi)=\rho_q$. Coefficientwise the exponential $F(\pi t)$ and its inverse are integral: in each positive degree the exponential is a finite sum, and the $r$-th power of its logarithm has coefficients of valuation at least $r/(q-1)\ge v_q(r!)$. Thus raising to the $34$-th power preserves integrality. The series $X(\pi t)$ is integral by (7). The polynomial $P$ from R307 has integral coefficients at each inert $q\ge5$, and $\pi^{-\epsilon}U(\pi t)$ is integral by its degree and (7). Equation (6) now gives
$$
 v_q(a_{N,k}^{(1)})\ \ge\
 2\sum_{i<N} v_q(i!) -
 \frac{q}{q^2-1}\big(N(N-1)+(34-\epsilon)N-2k\big). \tag{8}
$$
For each fixed $q$, Legendre's formula and $0\le k\le17N$ show that
$$
 \liminf_{N\to\infty}
  \frac{v_q(\operatorname{cont} A_N^{(1)})}{N^2}
 \ \ge\ \frac1{q^2-1}.
$$
Apply this to finite sets of primes and then let the sets grow, or apply Fatou's lemma to nonnegative valuations. The summed lower coefficient is at least $\sum_{q\ge5,\,q\equiv5(6)}\log(q)/(q^2-1)$. Individual finite-$N$ lower bounds can always be rounded up and replaced by zero when negative.

Finally, scaling $z$ by $b^{1/6}$ in the original identity gives
$$
 a_{N,k}^{(b)}=b^{\{N(N+33-\epsilon)-2k\}/6}\,a_{N,k}^{(1)} .
$$
For each nonzero coefficient the exponent is integral by the CM weight and homogeneity. This includes the prime $17$ in the same unit-model calculation and multiplies by its separately specified homogeneity factor. With $k\le17N$, the latter contributes at least $N(N-1-\epsilon)/6$ to its valuation up to rounding. The $2$-adic factor is included only through (1), independently of the good inert sum in (8).

## 5. The charge $34$ at $q=17$

There is a stronger bound than (8) on the unit model at $q=17$, since $17\mid34$. Take
$$
 \rho_{17}^\ast=\frac1{288}+\frac1{1200}.
$$
Writing $\ell_m=[z^m]\log F$ for $m>0$, $6\mid m$, (7) gives
$$
 v_{17}(34\ell_m)+m\rho_{17}^\ast
 \ \ge\ 1-\left\lfloor\frac m{288}\right\rfloor
       -v_{17}(m(m-1))+m\rho_{17}^\ast.
$$
This is at least $1/16$ for every such $m$. If $m<288$, at most one power of $17$ is lost. In a term that loses one power, the smallest possible $m$ is $18$, and $18/288=1/16$. For $m\ge288$ and $v=v_{17}(m(m-1))\le1$ use the lower bound $1+m/1200-v$. If $v=2$, divisibility of $m$ or $m-1$ by $289$, together with $6\mid m$, forces $m\ge 5\cdot289+1=1446$. Then $1+m/1200-2>1/16$. Finally $v\ge3$ implies $m\ge4913$. The function $1+m/1200-\log_{17}m$ is increasing there and exceeds $1/16$ already at $4913$.

For $v_{17}(\pi)=\rho_{17}^\ast$, exponentiation gives both $F(\pi t)^{34}$ and its inverse coefficientwise integral. These are the only sigma powers required in (6). The normalized $X(\pi t)$ is integral by (7). Thus (8) holds with $\rho_{17}^\ast$ replacing $17/288$ on the unit model at this prime, and in particular
$$
 \liminf_N\frac{v_{17}(\operatorname{cont}A_N^{(1)})}{N^2}
 \ \ge\ \frac1{16}-\frac1{288}-\frac1{1200}.
$$
Compared to the generic inert contribution $1/288$, this adds the definite coefficient $(17/288-\rho_{17}^\ast)\log17$ on the $N^2$ scale. The exact physical $b=17$ scaling in Section 4 is applied once to these unit-model coefficients.
