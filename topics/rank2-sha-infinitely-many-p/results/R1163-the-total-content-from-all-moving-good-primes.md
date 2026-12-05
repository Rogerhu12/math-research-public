# R1163. The total content from the moving good primes of the actual theta Toda polynomial

Write $A_N(f)$ for the original integral Toda polynomial of $7S,7H_3,7H_5$ on $E:y^2=x^3+17$, and $c_N=\operatorname{cont}A_N(f)$. For every good inert rational prime $q\ge5,\ q\ne17$,
$
 v_q(c_N)=2\sum_{i<N}\sum_{a\ge1}\left\lfloor i/q^{2a}\right\rfloor.
                                                               \tag{1}
$
Define $\mathcal I=\{q\equiv5\bmod6,\ q\ne17\}$ (prime $q$), $C_{\mathcal I}=\sum_{q\in\mathcal I}\log q/(q^2-1)$. The full simultaneous contribution, with $q$ allowed to move with $N$, is
$
 \sum_{q\in\mathcal I}v_q(c_N)\log q
 =N(N-1) C_{\mathcal I}
       +\tfrac23\zeta(1/2)N^{3/2}+o(N^{3/2}).                  \tag{2}
$
In particular its exact quadratic coefficient on the full sequence is $C_{\mathcal I}$.

For the good split primes $q=7,13$ the corresponding formula is
$
 v_q(c_N)=N v_q(\operatorname{cont}f)
                     +2\sum_{i<N}v_q(i!).                     \tag{3}
$
The linear first summand takes account of the integral normalization of each of the three sections separately. Together with R1150, these formulas exhaust the full quadratic contribution from all good primes $q\ge5$. At $2,3,17$ use the separate local results. All statements are independent of the Selmer hypotheses.

## The small good inert primes

For $q>17$, (1) is [R1161](R1161-the-exact-inert-content-at-every-size.md). Its proof extends to $q=11$ without any change of estimates. The analytic hypotheses in [R301, §§2–4](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md) include $11$. The same coefficient $X_{(q+1)/6}$ is a unit by R301 (13). The proof of $D^q=\eta\partial_\zeta$, $\eta,C=34\eta\ne0$, in [R1151, §2](R1151-the-inert-smith-layers-and-actual-central-minors-of-theta-toda.md) then applies verbatim. In the low-degree integrality check $6q<q^2-1$, and both the good model and $34$ are units at the required places.

At $q=5$, (7) of [R1152](R1152-the-fixed-and-inert-content-of-the-actual-theta-toda-polynomials.md) proves $v_5([z^m](z^2x))\ge-\lfloor m/24\rfloor$. The curve $b=1$ has $[z^6](z^2x)=-1/7$, $[z^6]\log(\sigma/z)=1/210$ by R1151, §5. Transfer to $b=17$ multiplies each by $17$, a $5$-unit. Thus the critical degree $h=6$ has exactly the required valuation, and R1151's $\eta=-(5-1)!17 X_1$ is nonzero. Its argument $D^5|_{\mathbf F_5(E)}=0$ uses only the two different CM weights modulo $6$ and smooth reduction, both valid at $5$. Also $5\nmid34$.

Set $F=\log(\sigma/z)$, and remove its sixth-degree term. For nonzero terms of remaining degrees $6\mid m$, we need $v_5([z^m]F)+m/10>1/4$. The coefficient bound is
$
 -\lfloor m/24\rfloor-v_5(m(m-1))+m/10 .
$
For $m=12,18,24,30,36$ it exceeds $1/4$ directly, using respective denominator valuations $0,0,0,1,1$. For $42\le m<125$ use $m(1/10-1/24)-2>1/4$. If $5^b\le m<5^{b+1}$ with $b\ge3$, use $5^b(1/10-1/24)-b>1/4$; it increases with $b$. This proves the needed strict analytic bound on radius $5^{-1/10}$; the estimates tend to infinity. The translated remainder $H_{ij}$ in R1161 (4) therefore has the prescribed radius bound. It only needs additional integrality for $i+j<4q=20$. In these degrees $z^2x$ and the square root giving $-z^3y$ are integral, $20<24$, and the remaining logarithm is integral of order at least six (its sixth term has already been removed). Its exponential only uses powers below $5$ in these degrees. The mixed terms left after removing the two critical edges have integral coefficients, total degree six, and the same assertion holds for their exponential. This establishes all the inputs for R1161. Its ring, determinant and Toda arguments use that $q$ is odd, the charge and leading Gaussian are units after the specified normalization, and the smooth reduced section is nonzero. Those properties hold at $5$ for each original section. Thus (1) holds there too.

## Uniform summation and the first smaller-order term

The terms in (1) are bounded above by $N(N-1)/(q^2-1)$, and for fixed $q$ the normalized valuation divided by $N^2$ tends to $1/(q^2-1)$. The latter follows by dominated convergence in the $a$-sum after summing in $i$, with majorant $q^{-2a}$. As $\sum_q \log q/(q^2-1)$ converges absolutely, a second application of dominated convergence proves the quadratic coefficient for the whole moving set.

For the precision in (2) subtract the floors from the unrestricted powers. The positive deficit is
$
 2\sum_{i=1}^{N-1}\sum_{q\in\mathcal I}\sum_{a\ge1}
                       \{i/q^{2a}\}\log q .
$
For fixed $i$, the part $a\ge2$ is $O(i^{1/4}\log(2i))$. For $q\le i^{1/4}$ bound the number of powers up to $i$ by $\log i/\log q$ and the remaining geometric sum by $2$. For $q>i^{1/4}$ sum $2i\log q/q^4$ over all integers greater than $i^{1/4}$.

Write $y=\sqrt i$. The prime number theorem in the progression $5\bmod6$ gives
$
 y^{-1}\sum_{q\in\mathcal I}\{(y/q)^2\}\log q
       \longrightarrow \frac12\int_0^\infty\{t^{-2}\}\,dt
       =-\tfrac12\zeta(1/2).
$
Indeed truncate to $\epsilon y\le q\le By$; the test function is bounded and Riemann integrable on this fixed compact interval in $q/y$, so the prime number theorem applies by step approximation. The contribution below $\epsilon y$ is $O(\epsilon y)$ by the Chebyshev bound and above $By$ is $O(y/B)$ by the same bound and partial summation, uniformly for $y$ large. Removing $17$ costs at most $\log17$. For the integral, put $u=t^{-2}$, integrate the step function $\lfloor u\rfloor$ by parts on $1\le u\le M$, and use the continuation formula $\zeta(s)=\lim_{M\to\infty}(\sum_{n\le M}n^{-s}-M^{1-s}/(1-s))$ at $s=1/2$ with $M$ integral. This gives $s\int_0^\infty\{u\}u^{-s-1}du=-\zeta(s)$. Finally $\sum_{i<N}\sqrt i\sim 2N^{3/2}/3$, which gives (2) with its sign.

## The ordinary denominators at 7 and 13

Both primes have good ordinary reduction and are prime to $34$. We detail the two input checks needed in [R1150](R1150-exact-ordinary-content-of-every-complete-theta-toda-polynomial.md) at the small primes. In the short Weierstrass equation put $t=-x/y$; choose a primitive cubic root $\omega\in\mathbf Z_q$. The CM automorphism $z\mapsto\omega z$ sends $t$ to $\omega t$ and $x$ to $\omega^{-2}x$. The ordinary sigma theorem of [Mazur–Stein–Tate, Theorem 1.3](https://www.wstein.org/papers/pheight/pheight.pdf) gives a unique integral odd series with leading $t$ and $-D^2\log\sigma=x+c$, $c\in\mathbf Z_q$. The transformed series $\omega^{-1}\sigma(\omega t)$ gives the same equation with constant $\omega^2c$. Uniqueness forces $c=0$. The formal complex Weierstrass sigma under substitution of the formal logarithm is the same function over $\mathbf Q_q$, by the equation, normalization and oddness. Thus its ordinary germ is a uniformizer times an integral unit.

Divide $f\in\mathbf Z_q[x]$ by its coefficient content first, writing $f_0=q^{-m}f$; this costs $Nm$ in the determinant valuation. The rational section $f_0$ of $\mathcal O(34[O])$ is integral with nonzero special fiber: distinct powers of $x$ have distinct pole orders. Its leading coefficient at $O$ may change in reduction. In R1150 §1 compare the underlying bundle isomorphism before multiplying by $f_0$. For $n=q^a$, choose the étale generator $\alpha$ there and compute the scalar using the section $1$ of $\mathcal O(34[O])$. Its pullback has order $34$ at $O$ and unit leading coefficient in an integral frame, since the isogeny's tangent there is a unit. The ratio $\sigma(\alpha z)^{34}/\sigma(z)^{34n}$ also has unit leading Laurent coefficient $\alpha^{34}$, and with $t$ in place of $z$ its leading coefficient remains a unit. The bundle isomorphism therefore extends up to a unit. Multiplying by $f_0$ after this check gives the nonzero reduced section of R1150 (3) for this new primitive seed with exactly the indicated pullback divisor. Everything in R1150 §§2–4 now applies: $q\nmid34$, the full character group occurs, and the Hasse-operator Gram determinants are nonzero in every size. This proves (3).

The simultaneous statements are about the gcd of the coefficients of one fixed polynomial. They do not bound additional divisibility of one value of that polynomial or supply a small archimedean norm of its primitive coefficient vector.