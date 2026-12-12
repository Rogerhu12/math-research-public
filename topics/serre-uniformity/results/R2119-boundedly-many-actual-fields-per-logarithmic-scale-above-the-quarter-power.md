# Only boundedly many quadratic prime biases on each logarithmic scale

**Theorem (proved).** Fix $0<a<b<\infty$ and $\eta>0$. For every sufficiently large $X$, at most $O_{a,b,\eta}(1)$ distinct nontrivial fundamental discriminants $\Delta$ with $|\Delta|\le X$ satisfy

$$
 \sup_{a\le v<w\le b}
  \left|\frac1{\log X}\sum_{X^v<q\le X^w}
                  \chi_\Delta(q)\frac{\log q}{q}\right|\ \ge\eta.       \tag{1}
$$

Here and below $q$ in a prime sum is a rational prime. The assertion applies simultaneously to both signs of $\Delta$. The count concerns exceptional fields. It gives no bound on the number of curves in a single field.

For fixed $\epsilon>0$ and $0<c<1$, outside $O_{\epsilon,c}(1)$ fields of discriminant $-D$ in $X^c\le D\le X$, a dyadic interval $(T,2T]$ contained in $[D^{1/2+\epsilon/3},D^{1/2+\epsilon}]$ contains $\gg_{\epsilon,c} T/\log T$ split primes. Consequently, for each $\xi>0$, the number of discriminants $D$ in this range admitting any actual enhanced product $P\ge D^{1/4+\xi}$ from [§8 of the sharp common-ideal theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) is $O_{\xi,c}(1)$. Up to $X$ the number of such discriminants is $O_\xi(1+\log\log X)$ for $X\ge3$.

We give a direct proof using orthogonality at large primes and the exact positive ideal convolution. Neither a character-sum estimate on short intervals nor a zero-density theorem is required.

## 1. Orthogonality on a later interval

Put $Z=\log X$. For each fixed compact interval $J\subset(5,\infty)$ one has

$$
 \sum_{1<|\Delta|\le X}^{*}
 \left|\frac1Z\sum_{\log q/Z\in J}
                  \chi_\Delta(q)\frac{\log q}{q}\right|^2\ll_J1,    \tag{2}
$$

where the star denotes fundamental discriminants. We prove the bound also for any choice of the endpoints' inclusion.

For a dyadic range $(T,2T]$ with $T\ge X^5/2$, put $z=\lfloor T^{1/100}\rfloor$. We construct a nonnegative weight $w(n)$ equal to 1 on its primes, with

$$
             w(n)=\left(\sum_{d\mid n,\ d\le z} \lambda_d\right)^2,
    \qquad |\lambda_d|\le z,\quad
             \sum_{T<n\le2T}w(n)\ll T/\log T .
$$

Write $\mu_0$ for the Möbius function and $\varphi$ for Euler's totient. Put

$$
 G=\sum_{l\le z}\frac{\mu_0(l)^2}{\varphi(l)},\qquad
 y_l=\frac{\mu_0(l)}{\varphi(l)G},\qquad
 \frac{\lambda_d}d=\sum_{k\le z/d}\mu_0(k)y_{dk}.
$$

Then $\lambda_1=1$, $|\lambda_d|\le z$, and by inversion $\sum_{d\le z,\ l\mid d}\lambda_d/d=y_l$. Moreover $G\gg\log z$ since $\varphi(l)\le l$ and squarefree integers have positive lower density, by deleting multiples of all squares $m^2$, $m\ge2$, using $\sum_{m\ge2}m^{-2}<1$. The weight has the asserted mass because

$$
 \sum_{T<n\le2T}w(n)
   =T\sum_{d,e\le z}\frac{\lambda_d\lambda_e}{[d,e]}+O(z^4)
   =T\sum_{l\le z}\varphi(l)y_l^2+O(z^4)=T/G+O(z^4)
$$

by $\sum_{l\mid(d,e)}\varphi(l)=(d,e)$.

Use these weights to majorize the sum of
$|\sum_\Delta b_\Delta\chi_\Delta(n)|^2$ on primes of the dyadic range, for arbitrary complex $b_\Delta$. Every diagonal costs $O(T/\log T)$. Each off-diagonal costs $O(z^4 X^2)$ in absolute value. Indeed $\chi_\Delta\chi_{\Delta'}$ is nonprincipal for different primitive real characters and has period at most $X^2$. On multiples of $[d,e]$ its sum is either zero identically or bounded in modulus by that period, by multiplicativity. There are $O(X)$ choices of discriminant. Thus by $2|b_\Delta b_{\Delta'}|\le |b_\Delta|^2+|b_{\Delta'}|^2$ and $X^3z^4\ll T/\log T$,

$$
   \sum_{T<q\le2T}\left|\sum_\Delta b_\Delta\chi_\Delta(q)\right|^2
                     \ll (T/\log T)\sum_\Delta |b_\Delta|^2.
$$

The transposed inequality follows by Cauchy–Schwarz and duality in finite-dimensional Euclidean space. Use it with coefficients $\log q/(qZ)$ on the primes in the chosen subinterval and zero elsewhere. Their sum of squares is $O(\log T/(T Z^2))$, since the number of primes in this range is $O(T/\log T)$ by the same weight. Thus the Euclidean norm across discriminants is $O(1/Z)$ for each dyadic piece. Summing those norms over $O_J(Z)$ pieces proves (2).

## 2. A prime bias cannot vanish permanently

Consider any sequence $X\to\infty$, $1<|\Delta|\le X$. Define the signed prime measure on the nonnegative half-line by

$$
        \sigma_X=\frac1Z\sum_q\chi_\Delta(q)\frac{\log q}q\,
                         \delta_{\log q/Z}.
$$

The elementary estimate $\sum_{q\le y}(\log q)/q=\log y+O(1)$ implies that all subsequential vague limits are $\sigma(t)\,dt$ with $|\sigma|\le1$. For completeness, sum $\log n=\sum_{d\mid n}\Lambda(d)$ up to $y$ and bound the floor error by $\sum_{d\le y}\Lambda(d)=O(y)$, obtained by the central binomial coefficient bound on primes in each dyadic interval and summing over powers. Higher powers contribute a bounded amount to the harmonic sum. The same estimates give convergence of the signed measures on compact intervals with converging endpoints after a vague limit is fixed.

We show that if $\sigma=0$ almost everywhere above any fixed cutoff then $\sigma=0$ almost everywhere on the entire half-line. Put $\chi=\chi_\Delta$, $a_\chi=1*\chi$ and $H=L(1,\chi)$. Normalize by the actual positive initial mass

$$
 M=\sum_{n\le X^4}a_\chi(n)/n,\qquad
 \mu_X=\frac1M\sum_{n\ge1}\frac{a_\chi(n)}n\,\delta_{\log n/Z},
 \qquad
 \nu_X=\frac1Z\sum_{n\ge1}\frac{\Lambda(n)(1+\chi(n))}n\,
                                      \delta_{\log n/Z}.
$$

Here $a_\chi\ge0$ by the prime-power formula, so $M\ge1$. The exact logarithmic differentiation identity and the prime measure limit give

$$
             t\mu_X=\mu_X*\nu_X,\qquad
             \nu_X\longrightarrow (1+\sigma(t))\,dt.              \tag{3}
$$

Periodicity gives $|\sum_{n\le y}\chi(n)|\le X$. The elementary hyperbola estimate is

$$
             \sum_{n\le y}a_\chi(n)=H y+O(\sqrt{Xy})
                                \qquad (y\ge X).
$$

Indeed cut the character variable at $\sqrt{Xy}$. The initial part has rounding error $O(\sqrt{Xy})$ and the same error from completing its coefficient by partial summation. The remaining part sums $O(\sqrt{y/X})$ intervals of the character. Thus for fixed $3\le r<s$,

$$
              \mu_X([r,s])=\frac{HZ}{M}(s-r)+o(1)
$$

by partial summation, using $M\ge1$. The same estimate holds at fixed endpoint atoms since $a_\chi(n)\le2\sqrt n$. Taking $[3,4]$ shows that $HZ/M$ is bounded. Pass to a further subsequence with this ratio tending to $c\ge0$ and a vague limit $\mu$ of the locally bounded positive measures. The limit satisfies

$$
      \mu([0,4])=1,\qquad \mu=c\,dt\ \text{above }3,\qquad
                     t\mu=\mu*((1+\sigma)\,dt).
$$

The first assertion uses the absence of an atom at 4, and convolution passes to the limit on compact squares in the nonnegative quadrant.

If $c=0$, the support of $\mu$ has a largest element. Convolving with $(1+\sigma)\,dt$, which equals $dt$ above a fixed cutoff by hypothesis, gives unbounded support. This contradicts the displayed identity. Therefore $c>0$.

Divide $\mu$ by $c$ and denote the result by $\mu'$ so that its tail equals $dt$. For complex $s$ put

$$
       F(s)=1+s\int_{[0,3]}e^{-st}(d\mu'(t)-dt),\qquad
       U(s)=\int_0^\infty e^{-st}\sigma(t)\,dt.
$$

Both functions are entire, the second by the assumed bounded support. In $\operatorname{Re}s>0$ the first is $s\widehat{\mu'}(s)$. By the convolution equation $F'=-UF$ there and hence everywhere. Since $F(0)=1$ this implies $F=e^V$ where $V$ is an entire primitive of $-U$ vanishing at zero.

Now $\operatorname{Re}V(s)=\log|F(s)|\le C(1+|s|)$ from the integral formula. This forces $V$ to be linear. Indeed on $|s|=R$ the real part has mean zero and hence mean absolute value at most $2C(1+R)$. The $n$th Fourier coefficient for $n\ge1$ is $R^n/2$ times the $n$th Taylor coefficient of $V$. Let $R$ tend to infinity for $n\ge2$. Finally $|U(s)|\le1/s$ for real $s>0$, so the constant $V'$ is zero. It follows that $\sigma=0$ almost everywhere, by differentiating $U$ at zero and using density of polynomials on the compact support. This proves the claim.

## 3. Compactness and the exceptional set

Suppose (1) holds for unboundedly many discriminants at some scales $X\to\infty$, in the sense that the number at those scales tends to infinity. Enumerate all compact intervals in $(5,\infty)$ with rational endpoints. By (2), for fixed $m$ at most a bounded number of discriminants have prime bias of magnitude greater than $1/m$ on any of the first $m$ intervals. Choose $X_m$ increasing and a discriminant at that scale satisfying (1) and avoiding all these violations.

Take a subsequence with vague prime measure limit and with the offending endpoints in $[a,b]$ converging, approximating the supremum in (1) within $1/m$. The limit $\sigma$ has a signed integral of magnitude at least $\eta$ over the limiting interval. On the other hand all its integrals over rational-ended intervals above 5 vanish. Thus it vanishes almost everywhere there, contrary to §2. This proves the theorem.

## 4. The actual enhanced product

For $D\in[X^c,X]$ the interval $[D^{1/2+\epsilon/2},D^{1/2+3\epsilon/4}]$ corresponds to a subinterval of a fixed compact exponent interval in $(0,\infty)$ of length at least $c\epsilon/4$. Apply the theorem with $\eta=c\epsilon/16$. The unsigned prime measure has mass equal to that length up to $O(1/Z)$, and primes dividing the discriminant cost $o(1)$ uniformly there. Thus the split primes have mass bounded below by a positive constant. Dyadic selection gives the stated prime count and the fixed margins allow the entire selected interval to fit.

For fixed $\xi>0$ take $0<\epsilon<2\xi$. By [§8 of the sharp common-ideal theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md), along any unbounded sequence of actual fields with $P\ge D^{1/4+\xi}$ such a dyadic interval is impossible. One may pass to a subsequence with limiting enhanced exponent using the earlier upper bound. This proves the bounded count on $[X^c,X]$. Using successive square-root intervals down to a fixed cutoff proves the bound up to $X$.
