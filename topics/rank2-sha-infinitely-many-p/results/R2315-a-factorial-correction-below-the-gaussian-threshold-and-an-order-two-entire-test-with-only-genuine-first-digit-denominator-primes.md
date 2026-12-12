# R2315 — A factorial correction below the Gaussian threshold and an order-two entire test with only genuine first-digit denominator primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-factorial-correction-below-the-gaussian-threshold-and-an-order-two-entire-test-with-only-genuine-first-digit-denominator-primes.md)。以下保留全部证明正文。

# A factorial correction below the Gaussian threshold and an order-two entire test with only genuine first-digit denominator primes

Let $C=s_{225}$ be the original degree-$90$ section, with $u_n=C^{(n)}(0)$ and a fixed integer $D>0$ making all $D u_n$ integral. Only $6\mid n$ occur and $C(0)=0$. On those positive degrees define
$$
     h_n=\frac{D u_n}{(n^2-1)^2},\qquad
     G(z)=\sum_{6\mid n,\ n>0} h_n z^n/n!.
$$
Thus $((z\,d/dz)^2-1)^2G=DC$. The positive finite order-two type $\kappa$ of $C$, with $\log M(R)/R^2$ as type normalization, is also that of $G$: division of the coefficients by a fixed polynomial preserves the order and this type. Positivity follows independently from the lattice of zeros of the true theta section, as in the [Bernoulli difference theorem](../notes/2026-12-12-a-bernoulli-difference-for-all-ordinary-centers-and-the-separated-dilations-of-the-original-theta-section.md).

For a retained $p\ge5$ write $e_p=p-\chi_{-3}(p)$ and let $t_p=v_p(F'_p(0))$ be the first-coefficient valuation of the true unit-reference ratio, infinite at zero. Call $\mathcal T_0=\{p:t_p=0\}$. Every member has finite whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Conditions here concern the unit first coefficient. The [minimum-weight test](../notes/2026-12-12-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md) uses deeper weights to include all finite $t_p$. All exact denominator statements below apply at sufficiently large indices and outside the fixed bad primes where necessary. In particular every neighbor $p=n\pm1$ that occurs as a prime at a sufficiently large index is retained.

**Theorem.** Put $J_n=\lfloor(n+1)/5\rfloor$. The entire function
$$
                  F(z)=\sum_{6\mid n,\ n>0}(J_n!)^2 h_n z^n/n!
                                                                            \tag{1}
$$
has exact order ten. At every sufficiently large six-divisible $n$ the *full* reduced denominator of its $n$th Hurwitz derivative is
$$
                           \prod_{\substack{p=n-1\ {\rm or}\ p=n+1\\
                                             p\in\mathcal T_0}}p .           \tag{2}
$$
There is an order-two version with the same full denominators. Define $B_0=B_1=1$ and, for $m\ge2$,
$$
         B_m=\binom m{\lceil m/2\rceil}B_{\lceil m/2\rceil}.
$$
Replace $(J_n!)^2$ in (1) by $B_{J_n}^4$. The resulting entire function has exact type $2^{16/5}\kappa$ at order two. The multiplier has a fixed binary recursion involving two algebraic generating kernels.

Consequently infinitely many unit first coefficients at distinct primes are equivalent to unbounded common denominators of the actual Hurwitz derivatives of either fixed entire function. If there are only finitely many, one fixed integer makes *all* its Hurwitz derivatives integers. No variable denominator is moved to an excluded prime by the multipliers.

## What occurs in the uncorrected primitive

If $p\mid n^2-1$ there is only one sign for which $p\mid n\pm1$ at $p\ge5$. Both neighbors are prime to six. If the relevant neighbor is composite, its cofactor after removal of one $p$ is at least five. If that neighbor is $p$ itself, necessarily $n=e_p$: split primes are $1\bmod6$ and inert primes are $5\bmod6$. At $n=e_p$ the reference is a unit in both types by the zero-depth calculation in the minimum-weight test. The true linear interpolation then gives
$$
                  (2-v_p(Du_{e_p}))_+=1_{\{t_p=0\}} .                     \tag{3}
$$
In particular the first-digit pole has only one remaining power of $p$.

Let $Q_G(N)$ be the prefix common denominator of the $h_n$ for $n\le N$. Under finiteness of $\mathcal T_0$ one obtains
$$
             \log Q_G(N)\le(2/5+o(1))N .
$$
Indeed outside the finitely many genuine first-digit poles any denominator prime has $p\le(N+1)/5$. Its exponent is at most $2\lfloor\log_p(N+1)\rfloor$. Prime powers of exponent at least two cost $o(N)$ in this sum, and the prime number theorem deals with the first power. On the split primes this calculation is sharp after accounting for the first-digit primes. For every sufficiently large split $p$, the first possible neighbor beyond $p$ itself is $5p$, with $n=5p+1$. The [positive Hasse recurrence](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md) gives $u_{5p+1}\equiv a_p^5u_6\bmod p$, a unit. Thus this derivative has denominator exponent two at $p$. In particular $\log Q_G(N)\ge(1/5+o(1))N$ unconditionally. For the split part the order-$N$ contribution below $N/5$ is exactly $N/5+o(N)$; above that range the only contributions are (3), with the endpoint convention $e_p\le N$.

At an inert $p>7$, the first two nontrivial cofactors give $n=5p-1$, $7p+1$. Both have the same angular residue $h=p-5$ modulo $e=p+1$, with block indices four and six. In the common scalar-five frame of the [actual inert coefficient formula](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md), write $c_i=[z^i]C$ in that frame and $w_i=[z^i]\exp(-\beta z^e/p)C$. Scalar dilation here preserves the valuations of the full derivatives. The exact formula for the coefficient at $be+h$ is $(\beta/p)^b T_h(b)/b!$, where
$$
             T_h(b)\equiv c_h+b(p/\beta)w_{e+h}\pmod{p^2}
                 \quad \text{for }b=4,6 .
$$
The terms with Newton index at least two vanish at this precision by the corrected sigma estimate of that calculation. After multiplying by $(5p-1)!$ at $b=4$ the displayed prefactor is a unit; after multiplying by $(7p+1)!$ at $b=6$ it has valuation one for all sufficiently large $p$. Thus the $5p-1$ valuation reaches two precisely when $c_h+4(p/\beta)w_{e+h}\equiv0\bmod p^2$. The lower angular coefficient $u_6$ does not occur in that congruence. The $7p+1$ term adds no higher denominator exponent than the earlier $5p-1$ term: if $c_h$ is a unit the earlier exponent is already two, and if $c_h$ vanishes modulo $p$ the later term is integral. The mixed angular reflection controls a difference involving both sections and does not give the required two digits of the pure $5p-1$ derivative. The corrections below remove these nonprincipal contributions without an assumption on their size.

## The factorial and the double Laplace integral

If $p^s\parallel n\pm1$ for a composite neighbor, then $p\le J_n$. For $s=1$ this suffices for $p\mid J_n!$. For $s\ge2$, one has $p\le\sqrt{n+1}$, so $\lfloor J_n/p\rfloor\ge \sqrt n/6-1$ for large $n$, whereas $s\le\log_2(n+1)$. Thus $p^s\mid J_n!$ uniformly for all sufficiently large $n$. Squaring cancels the entire denominator at such a prime. At a prime neighbor $p=n\pm1$ the factorial is a unit, so (3) proves (2). Neither $2$ nor $3$ divides either neighbor.

The coefficients of $G$ have $\log|[z^n]G|\le-\tfrac12 n\log n+O(n)$, with leading coefficient $-1/2$ attained along a subsequence in the sense of the coefficient criterion for its exact order two. Multiplication by $(J_n!)^2$ adds $\tfrac25n\log n+O(n)$. The remaining negative coefficient is $-1/10$, giving exact order ten. This correction fits strictly below the half-factorial size allowed by the true Gaussian section.

For an explicit fixed integral transform, let $G_r$ be the projection of $G$ on $n\equiv r\bmod5$, $0\le r<5$, and put $c_r=(1_{r=4}-r/5)$. Then
$$
 F(z)=\sum_{r=0}^4\int_0^\infty\!\!\int_0^\infty
             e^{-s-t}(st)^{c_r}\, G_r\big(z(st)^{1/5}\big)\,ds\,dt.        \tag{4}
$$
The two Gamma integrals give precisely $(J_n!)^2$ since $n/5+c_r=J_n$. The exponents $c_r$ exceed $-1$, and $(st)^{2/5}\le((s+t)/2)^{4/5}$. The Gaussian bound for $G_r$ therefore gives absolute locally uniform convergence and justifies coefficient extraction.

## Preserving order two

Along the binary chain $m_0=m$, $m_{i+1}=\lceil m_i/2\rceil$ stop at one. For every prime power $p^l\le m$ let $i$ be the last index with $m_i\ge p^l$. Both parts of $m_i$ in $\binom{m_i}{m_{i+1}}$ are strictly smaller than $p^l$, while $m_i<2p^l$. This level contributes one at $p^l$ in Legendre's formula for the binomial coefficient. All its other prime-power contributions are nonnegative, including when several powers use one level. Consequently
$$
                 \operatorname{lcm}(1,\ldots,m)\mid B_m,\qquad
                            \log B_m=2m\log2+O(\log^2(2m)).                \tag{5}
$$
For the size, $\log\binom t{\lceil t/2\rceil}=t\log2+O(\log(2t))$ and $\sum_i m_i=2m+O(\log(2m))$ before termination. Also every prime factor of $B_m$ is at most $m$.

If the $p^s$ of the preceding section is a proper prime-power factor of a composite neighbor, its complement is at least five, so $p^s\le J_n$. If the neighbor equals $p^s$ with $s\ge2$, then $p^{s-1}\le J_n$. In the latter case $4(s-1)\ge2s$. Thus $B_{J_n}^4$ always removes the full pole at a composite neighbor and is still a unit at a prime neighbor. Equation (5) shows its logarithm is $(8\log2/5)n+O(\log^2 n)$. For an entire power series of finite positive order-two type, multiplying each coefficient by a positive factor $\exp(cn+o(n))$ multiplies the type by $e^{2c}$, by the coefficient formula. This proves the stated order and type.

Writing $\mathcal B(x)=\sum_{m\ge0}B_m x^m$, $K(x)=(1-4x)^{-1/2}$ and $\star$ for the coefficientwise product, the recursion gives the formal identity
$$
 \mathcal B(x)=(K\star\mathcal B)(x^2)
       +x\left(\frac{K-1}{2x}\star\frac{\mathcal B-1}{x}\right)(x^2).
$$
Indeed the odd coefficient uses $\binom{2m+1}{m}=\tfrac12\binom{2m+2}{m+1}$ and $B_{m+1}$. The initial values specify the solution.

## Fixed finite geometric filters and correction orders tending to two

For a fixed integer $k\ge5$ set $P_k(Y)=\prod_{r=3}^{k+1}(Y-2^r)^2$ and apply $P_k(\rho_2)$ to $G$, where $\rho_2G(z)=G(2z)$. This multiplies $h_n$ by $P_k(2^n)$. If $n=ap\pm1$ with $5\le a\le k$, put $r=a\pm1$ with the same sign. It lies in the indicated range and $n-r=a(p-1)$. Fermat's theorem and lifting powers give
$$
                   v_p(2^n-2^r)\ge1+v_pa=v_p(n\mp1).
$$
Hence every digit of that unwanted pole is removed. For a prime neighbor the residues of $2^n$ are $1$ on the split side and $4$ on the inert side. Both $P_k(1)$ and $P_k(4)$ are nonzero integers, so only finitely many first-digit primes can be lost at fixed $k$. Enlarging fixed exclusions, the filtered primitive has upper prefix denominator rate at most $2/k$ under finiteness of $\mathcal T_0$. Finally multiplying its Hurwitz derivatives by $\lfloor(n+1)/k\rfloor!^2$ removes all other composite-neighbor poles: those with cofactor $>k$ have $p\le\lfloor(n+1)/k\rfloor$, and the higher powers are handled as before. The full denominator again detects precisely (2) at all sufficiently large indices. The integral polynomial dilation costs $O_k(n)$ in the logarithm of the coefficients and the new factorial costs $(2/k)n\log n+O_k(n)$. The exact entire order is $2k/(k-4)$, tending down to two.

## A single geometric dilation filter at the original Gaussian type

There is a different option if denominators at the fixed prime two are left out. Set $q=1/2$ and, for $6\mid n$, multiply $h_n$ by
$$
         M_n=\prod_{r=3}^{n/3}(1-q^{n-r})^2.
$$
At every composite neighbor and $p\ge5$ its cofactor $a=(n\pm1)/p$ is at least five. For large $n$ the corresponding $r=a\mp1$ belongs to $[3,n/3]$, so the same lifting argument removes all its powers. A prime neighbor with $t_p=0$ survives if the residue $q^n$ equals none of the $q^r$ in the product range. This need not hold for a fixed base. No other odd prime can occur in the denominator after the initial fixed exclusions.

This multiplier is given by a single analytic function of the scale. In the notation $(v;q)_\infty=\prod_{j\ge0}(1-vq^j)$ one has
$$
   M_n=M(q^{n/3}),\qquad M(X)=
                  \left(\frac{(X^2;q)_\infty}{(q^{-2}X^3;q)_\infty}\right)^2,
 \qquad
 \frac{M(qX)}{M(X)}=
   \left(\frac{\prod_{i=0}^2(1-q^{i-2}X^3)}
                   {(1-X^2)(1-qX^2)}\right)^2 .
$$
If $M(X)=\sum m_jX^j$, the resulting entire function is $\sum_{j\ge0}m_j G(q^{j/3}z)$. This converges normally because $M$ is analytic on $|X|<q^{2/3}$ and the first possible degree of $G$ is six. It has original type $\kappa$ and differs from $G$ by a function of exact type $\kappa q^{4/3}$. Indeed $m_0=1$, $m_1=0$ and $m_2=-2/(1-q)$. The tail after $j=2$ has type at most $\kappa q^2$ by the Gaussian bound, $G(z)=O(z^6)$ at zero, and $\sum|m_j|q^{2j}<\infty$.

As an intermediate quantitative comparison, truncate the product instead at $\lfloor n^{1/3}\rfloor$. Let $L(N)$ be the common odd denominator of these actual derivatives up to $N$. Then
$$
                 \log L(N)=\sum_{\substack{p\in\mathcal T_0\\e_p\le N}}
                                           \log p+O(N^{2/3}).               \tag{6}
$$
The remaining composite-neighbor primes are $O(N^{2/3})$ in size, since their cofactor must exceed $\lfloor n^{1/3}\rfloor-1$. Their exponents cost at most $2\lfloor\log_p(N+1)\rfloor$ each, of total $O(N^{2/3})$ by the prime number theorem. A missed main prime divides some $2^h-1$ with $1\le h\le N^{1/3}$ by the two possible residues at the prime neighbor. These losses have total logarithm at most $\sum_{h\le N^{1/3}}\log(2^h-1)=O(N^{2/3})$. This proves (6).

The factorial and binary corrections, unlike the fixed-base filter, preserve every sufficiently large true first-digit prime and use no new denominator prime. Their full denominator formulas reduce an infinitude proof to forcing unbounded Hurwitz denominators for explicit entire functions. The Gaussian type and the integral or dilation equations above do not yet force that unboundedness.
