# R3186 — The exact Gaussian correction along supersingular Frobenius translates and a linear-degree interpolation of the original first digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md)。以下保留全部证明正文。

# The exact Gaussian correction along supersingular Frobenius translates and a linear-degree interpolation of the original first digit

Use $E_1:y^2=x^3+1$, $D=d/dz$ for $dz=dx/(2y)$, $\mathcal O=\mathbf Z[\omega]$ and $d=90$. The [original section](../notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md) is
$$
 C(z)=\sigma(z)^d f(z)=\sum_{i\ge1} c_i z^{6i},\qquad c_1=35,
$$
with $f$ an elliptic function having pole order $d-6$ at the origin and no other poles. Take a sufficiently large inert $p$, let $r=(p+1)/6$ and write $F$ for the degree-$p$ Frobenius endomorphism of the reduction. In particular $F^2=[-p]$ and $F[a]=[\bar a]F$ for $a\in\mathcal O$. Use
$$
          \kappa=\binom{(p-1)/2}{(p-2)/3}\in\mathbf F_p^\times .
$$
The original first digit is $c_r$ modulo $p$. Indeed $(p+1)!$ has valuation one, and at $n=p+1$ the inert reference factorial exponent $v_p(n!)-v_p(p!)$ is zero. Thus $c_r\ne0\bmod p$ is exactly $t_p=0$ by the [two-type denominator formula](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md).

For each $a\in\mathcal O$ with $0<Na<p$ put
$$
                    \alpha=[a]+F,\qquad n=Na+p .
$$
These are separable endomorphisms of degrees strictly less than $2p$, outside the original CM order. Let $\psi_{\alpha,2}$ be the rational function of divisor $2\alpha^*[O]-2n[O]$ with leading term $a^2 z^{2-2n}$. This divisor is principal since twice the sum of the kernel is zero. Define the rigidified pullback by
$$
        C_\alpha(z)=\sigma(z)^{dn}\psi_{\alpha,2}(z)^{d/2} f(\alpha z)
                     \pmod {z^{p+2}} .
$$
This is the additive jet of a section of $\mathcal O(dn[O])$. In characteristic $p$ the symbols involving $\sigma$ and $z$ here only require the short integral expansions specified below.

**Formula.** In $\mathbf F_{p^2}$ one has
$$
 C_\alpha(z)\equiv
       \exp(-d\kappa a z^2/2)\, C(a z)\pmod {z^{p+2}} .                \tag{1}
$$
In particular
$$
 \frac{[z^{p+1}]C_\alpha}{Na}
    =P_p(a^{-3}),\qquad
 P_p(X)=\sum_{j=0}^{r-1}
          c_{r-j}\frac{(-d\kappa/2)^{3j}}{(3j)!}\,X^j .                \tag{2}
$$
This polynomial has degree **exactly** $r-1$. Consequently at most $(p-5)/2$ of all the indicated $a$ give vanishing first digit for the actual pullback. There are $(2\pi/\sqrt3)p+O(\sqrt p)$ choices of $a$ in the disk. Any $r$ of them with distinct cubes modulo $p$ recover the original first digit by evaluation of the interpolating polynomial at zero, and recover all preceding $c_i$ as well.

## The logarithmic derivative on the graph

For $\beta=[a]$ or $\alpha$ of degree $n_\beta$, write $\rho_\beta=\frac12 D\log\psi_{\beta,2}$ with the same convention for $[a]$. Set
$$
           H=D^{p-2}x,\qquad
           B(X,Y)=\frac{y(X)-y(Y)}{x(X)-x(Y)} .
$$
Then on the special fiber one has the exact rational identity
$$
     \rho_\alpha(P)-\rho_{[a]}(P)
          = a B([a]P,FP)+aH(P).                                      \tag{3}
$$
Here $B$ is the addition term $\zeta(X+Y)-\zeta(X)-\zeta(Y)$ with the present differential convention. Its simple pole coefficients in invariant parameters on $X+Y=O$, $X=O$, $Y=O$ are respectively $1,-1,-1$. These statements follow also by substituting the cubic addition law. In the completed local ring at $(O,O)$, subtracting the three signed inverse local parameters leaves a regular function, since the generic principal parts on the three smooth divisors agree. Use $w=x^{-1/2}=z+\cdots$ with the sign determined by $y=-w^{-3}+\cdots$. This parameter is defined over $\mathbf F_p$ and $w(FP)=w(P)^p$.

Away from $O$, $FP$ is never zero at a geometric point, so the two possible poles of the pulled-back chord have respective principal parts matching the two logarithmic derivatives after multiplication by $a$. Indeed the differential of each separable map is $a$. At $O$ the terms from $\alpha P$ and $[a]P$ have equal inverse linear terms. The contribution from $FP$ is $-w^{-p}$. The left side of (3) is regular there because $n-Na=p$. On the other hand $H$ has only a pole of order $p$, with leading coefficient $(-1)^{p-2}(p-1)!=1\bmod p$. It has no other negative Laurent terms, since
$$
                            DH=D^{p-1}x=-\kappa
$$
by the [inert Cartier calculation](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md), and $D$ is nonsingular at $O$. This cancels all remaining principal parts. The difference in (3) is constant and odd, hence zero.

## Short integral jets and the sign of the correction

In the $w$ parameter $dz=dw/\sqrt{1+w^6}$. The logarithm and its inverse through degree $p-4$ are integral, directly by the binomial expansion and inversion. The expansion of $\sigma(z)/z$ through degree $p-5$ is integral too, by twice integrating $-(x(z)-z^{-2})$ with zero constant and linear terms and exponentiating. For the term of degree $i$ here one needs $w(z)$ only through degree $i+1$. Every section used in (1) starts at order six. Factoring out this power, expansions of units through degree $p-5$ suffice. More explicitly, the function $\psi_{\alpha,2}^{d/2} f(\alpha P)$ has leading exponent $6-dn$ in $w$, so after clearing its Laurent power the only extra factors are powers of $\sigma(z)/z$ and $w(z)/z$. This defines the displayed jet without choosing a lift of $F$.

Near $O$ one has
$$
 B([a]P,FP)=-w^{-p}+O(w^{p-2}),\qquad
              H=w^{-p}-\kappa z+O(w^{p-1}).
$$
For the first equality write $u=w([a]P)$ and $v=w^p$ in the chord. Its expression is $-v^{-1}$ times a unit equal to $1+O((v/u)^2)+O(v^6)$. For the second use $DH=-\kappa$, oddness and the already determined principal part. Hence the unit
$$
                  J=w^{2p}\psi_{\alpha,2}/\psi_{[a],2},\qquad J(0)=1
$$
satisfies $D\log J=-2a\kappa z+O(w^{p-2})$ by (3). Integrating to degree $p-5$ gives $J=\exp(-a\kappa z^2)$ to that degree. No $p$-th power ambiguity intervenes.

The rigidified pullback for $[a]$ is $C(a z)$ by the ordinary complex sigma division identity, reduced on these integral jets. Indeed $\sigma(a z)^2/\sigma(z)^{2Na}$ is elliptic by the equianharmonic quasi-period law and has the specified divisor and leading coefficient. It reduces with this normalization at $p$, since the kernel of $[a]$ is étale and its nonzero sections are disjoint from $O$ after unramified base change. Now the quotient of the two section jets after removing their common order six is
$$
     (\sigma(z)/w)^{dp}\,J^{d/2}\,\frac{f([a]P+FP)}{f([a]P)} .
$$
The first factor is one through degree $p-5$ by Frobenius on the short integral unit. The last factor is one modulo $w^{p-1}$, since adding $FP$ changes the parameter of $[a]P$ by $O(w^p)$ and it has valuation one in $w$. This proves (1).

## Counting and the original linear functional

In extracting degree $p+1$ the Gaussian can only contribute powers of $z^6$. Since $a^{p+1}=Na$ modulo $p$, the result is (2). The leading coefficient uses $c_1=35$ and $3(r-1)<p$. The disk $0<Na<p$ injects into $\mathcal O/p$, as a nonzero difference divisible by $p$ would have modulus at least $p>2\sqrt p$. Its size follows by counting hexagonal lattice cells along its boundary. Each nonzero cube has at most three preimages. This proves the counting bound and gives more than $r$ distinct arguments. In particular for any $r$ distinct $x_i=a_i^{-3}$ one has
$$
      c_r=\sum_{i=1}^r \frac{[z^{p+1}] C_{[a_i]+F}}{Na_i}
                             \prod_{j\ne i}\frac{-x_j}{x_i-x_j}.
$$
The many nonzero pullbacks need not give a nonzero sum by this argument. It is this specific sum, or equivalently the constant term in (2), which would give the original unit derivative.
