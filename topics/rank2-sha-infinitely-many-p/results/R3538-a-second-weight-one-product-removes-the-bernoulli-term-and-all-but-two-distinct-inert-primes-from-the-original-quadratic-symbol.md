# R3538 — A second weight-one product removes the Bernoulli term and all but two distinct inert primes from each summand of the original quadratic symbol

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md)。以下保留全部证明正文。

# A second weight-one product removes the Bernoulli term and all but two distinct inert primes from each summand of the original quadratic symbol

Let $k$ be the form of $X_0(32)$, $\eta=\chi_{-8}$, $\chi=(\cdot/41)$, $\delta=\eta\chi$ and $K_0=\mathbf Q(\sqrt{-82})$ of discriminant $-328$. Let $q>41$ be a prime with $\delta(q)=1$, and $M=p^a\mid q-1$, $p>3$, $p\nmid41q$. Fix a surjective $j:\mathbf F_q^\times\to\mathbf Z/M$ such that
$$
                         j(\ell)=0\quad(\ell\le41\text{ prime}).    \tag{1}
$$
Write $\Psi$ for its group-ring character and $\xi=\chi\Psi$. Write $C=D/(2K)$ with $D$ the complete old elliptic intersection for $k\otimes\chi$ and $K=\eta(41q)\chi(8)^{-1}\Psi(8)^{-1}=\eta(q)$, as in the [two old traces](../notes/2026-12-14-the-two-old-traces-of-the-complete-bernoulli-and-eisenstein-intersection-and-its-single-fricke-sign-at-every-angular-depth.md). Thus $C_2$, its native quadratic coefficient, differs from the original $H_q(E_{41};j)$ only by the stated old period and unit normalization. In particular $q=5\bmod8$, $\chi(q)=-1$ is allowed. Condition (1) concerns a fixed finite set of radical markings.

For a positive integer $x$ remove all factors at $2,41,q$ and call the result $x^\flat$. Define
$$
 I(x)=\{\ell\mid x^\flat:\delta(\ell)=-1,\ v_\ell(x)\ {\rm odd}\},\qquad
 w(x)=\prod_{\substack{\ell^e\parallel x^\flat\\\delta(\ell)=1}}(e+1).
$$
In the following sum take $d=q,41q$, and run through $n+4m=d$ with $n,m>0$, $q\nmid nm$. Retain only the solutions with
$$
                    I(n)=\{r\},\qquad I(m)=\{s\}.
$$
Set $e_r=v_r(n)$ and $e_s=v_s(m)$ on a retained solution. Then the following identity holds in $\mathbf Z/M$:
$$
 C_2=-\frac12
     \sum_{d=q,41q}\ \sum_{\rm retained}
       (-1)^m\,\chi(n^\flat m^\flat)^{[41\mid d]}\,
       w(n)w(m)(e_r+1)(e_s+1)\,j(r)j(s).                          \tag{2}
$$
Here $r\ne s$ since a prime dividing both $n$ and $m$ divides $d$. They are inert in the one fixed quadratic field $K_0$; only $r,s>41$ can give nonzero terms. The Bernoulli term has canceled. There are no squares of marked primes, no split-prime labels, and no contribution with two odd inert exponents in just one of the two integers. Formula (2) concerns the full quadratic coefficient, including the contributions previously expressed by other Fourier indices.

## An odd coefficient that vanishes on the whole lifted cusp form

Initially specialize at a nontrivial complex character $\psi$ of the chosen quotient, and put $\xi=\chi\psi$. For $b=2,3$ take two weight-one products at level $2^{b+3}41q$ with the same first factor:
$$
 F_b=E_{1,\eta\xi}(2^b z)E_{\eta,\xi^{-1}}(z),\qquad
 F'_b=E_{1,\eta\xi}(2^b z)E_{\eta\chi,\psi^{-1}}(z).
$$
All are normalized by the first coefficient of the primitive weight-one series. The two factors of $F'_b$ have disjoint cusp-constant supports for every $b$. At $41$ the two primitive local characters occupy opposite inducing positions, while at $q$ they occupy the same position. For a nonzero constant each weight-one series must use one of its two global cusp orientations; these conditions at $41$ and $q$ contradict one another independently of the exponent at $2$. This follows directly from the primitive cusp formula of Dasgupta–Kakde, Theorem 4.5(2). [Primary source](https://services.math.duke.edu/~dasgupta/papers/Eisenstein.pdf)

Write $C'_b=\operatorname{Tr}_{41q}F'_b$, with unnormalized traces. At level $32$, $C'_2=c'k$ for some scalar $c'$. At level $64$ the only newform is $h=k\otimes\eta$, and
$$
                          \langle C'_3,h\rangle=0.
$$
Indeed unfolding the first factor at infinity gives the two central factors $L(h\otimes\eta\chi,1)$ and $L(h\otimes\psi^{-1},1)$. The first is $L(k\otimes\chi,1)=0$ since the original rank-two twist has positive Mordell–Weil rank. All modified local factors at the center are regular. This is the same single-cusp unfolding used in the [conductor isolation](../notes/2026-12-14-one-cuspidal-hecke-difference-at-every-two-power-level-and-four-reciprocities-of-the-same-weight-one-autocorrelations.md), now with $\chi$ placed on the other variable of the second factor. The reference center for the old $k$-line is genuinely nonzero. It is $L(k\otimes\eta\chi,1)=L(E_{82},1)$. In Tunnell's even-parameter test the counts for $41=4x^2+y^2+32z^2$ and $41=4x^2+y^2+8z^2$ are both $8$. For the first there are four solutions with $z=0$ and four with $|z|=1$. For the second there are four with $z=0$ and four with $|z|=2$. Thus the required difference with twice one count is nonzero. [Tunnell's theorem](https://doi.org/10.1007/BF01389327)

The two oldforms $k(z),2k(2z)$ at level $64$ are orthogonal, with twice the level-$32$ squared norm. The unnormalized pairing with $k$ is independent of $b$, since the infinity-coset series has the same normalization and the second factor has not changed. Its coefficients satisfy $a_{2v}=\psi(2)^{-1}a_v$, so the pairing with $2k(2z)$ has the additional factor $\psi(2)^{-1}$. Consequently
$$
                  2C'_3-C'_2=c'\psi(2)^{-1}\,2k(2z).              \tag{3}
$$
Here $C'_2$ is included at level $64$. Every odd coefficient of (3) is zero. On the untraced product its left side comes from
$$
             E_{1,\eta\xi}(4z+1/2)\,E_{\eta\chi,\psi^{-1}}(z),
$$
because the undilated first series has $a_{2v}=a_v$ and $2V_2-1$ gives its half-translation, including its constant.

## Comparing every coefficient of the odd traces

For $T\subseteq P=\{41,q\}$ let $d_T=\prod_{\ell\in T}\ell$, $\xi_T=\prod_{\ell\in T}\xi_\ell$, with $\xi_{41}=\chi,\ \xi_q=\psi$. On applying $W_T$ to $F_2$ the two factors become
$$
          A_T=E_{\xi_T^{-1},\,\eta\xi_{T^c}},\qquad
          G_T=E_{\eta\xi_T,\,\xi_{T^c}^{-1}}
$$
at arguments $4z$ and $z$, multiplied by $\eta(d_T)\xi_T(4)^{-1}=\eta(d_T)$ by (1). The $d_T$-coefficient of this product enters the $41q$-trace at index one. The same expansion of (3) differs in three controlled ways.

First, changing the dilation $4$ to $8$ has no effect on the odd partial Fricke factors since $\xi_\ell(2)=1$ at both switching primes. The switched first factor therefore contributes the parity $(-1)^m$ on its $m$-th coefficient, including $m=0$. Second, the normalized second divisor series for the comparison is obtained by moving $\chi$ to the opposite inducing variable. At each index $n$ its coefficient is the original coefficient times $\chi(n/41^{v_{41}(n)})$. Away from $41$ this is ordinary coefficient twisting. At $41$, the local divisor recursion uses just the unramified character, of value $1$ on both sides by $\eta(41)=\psi(41)=1$.

Third, the ratio of the comparison slash multiplier to the original multiplier is $\chi(q)^{[q\in T]}$. Here are the details. At a $q$-switch the ramified character of the second series stays on the same side in both comparisons. Moving the old quadratic $\chi$ to the other inducing character changes the single-series multiplier by $\chi(ad')=\chi(q)$ for the matrix used in the two-old-traces calculation, since $qad'=1\bmod41$. This is true whichever side contained $\chi$ before the switch. At a $41$-switch the original and comparison second series are interchanged. For $w=\left(\begin{smallmatrix}41a&b'\\41N'c&41d'\end{smallmatrix}\right)$ the forward scalar before the $q$-switch is
$$
       \lambda=\sqrt{41}\,\eta(d')\psi(a)\chi(-b')/\tau(\chi).
$$
Its square is $\psi(a)^2$ since $\tau(\chi)^2=41$. In the reverse direction the ratio to this scalar is the nebentype of $w^2/41$ divided by $\lambda^2$. The lower-right entry is $-1\bmod41$ and $41(d')^2\bmod 8q$. Using $41ad'=1\bmod q$, $\eta(41)=\chi(-1)=1$, the ratio is $\psi(41)=1$. One may apply the $41$-switch first when both primes occur. These assertions use the explicit weight-one lattice slash formula in the two-old-traces calculation and thus keep its Gauss factors.

For a positive solution $n+4m=d_T$ with $n$ odd, the comparison summand in (3) is consequently the original summand times
$$
 \chi(q)^{[q\in T]}(-1)^m\chi(n/41^{v_{41}(n)})
 =\eta(d_T)\chi(q)^{[q\in T]}\,
                \eta(n)\chi(n/41^{v_{41}(n)})
 =\delta(n^\flat).                                                  \tag{4}
$$
The first equality uses $\eta(n)=(-1)^m\eta(d_T)$. For the final equality use $\eta(41)=1$, $\delta(q)=1$ and the fact that $n$ is odd. The same comparison applies to $m=0$ whenever its first-factor constant is present. For nontrivial $\psi$ this happens only at $T=\varnothing$, $n=1$; the summands there are equal and cancel exactly. This is the Bernoulli term retained in the earlier full trace.

Subtract the vanishing coefficient (3) from the original trace. The remaining positive solutions have $\delta(n^\flat)=-1$, and their original weights acquire a factor $2$. If $d_T$ is $1$ or $41$, the contributing divisor variables are bounded by $41$, so (1) makes their angular variation zero. If $d_T=q$ or $41q$ and $q\mid nm$, then $q$ divides both $n,m$. Removing $q$ leaves variables at most $41$ and both $q$-valuations are one. The unramified local factors at $q$ are real characters of $q$, independent of the angular variable. Again the angular variation is zero. This leaves the two growing indices in (2), with $q\nmid nm$.

## Two local first derivatives and the sign

Work in $(\mathbf Z/M)[u]/(u^3)$ using the angular substitution $\Psi(x)=\exp(j(x)u)$. Its quadratic coefficient agrees with the standard binomial coefficient on the complete $C$: the difference is half the linear coefficient, which vanishes by the positive-root-sign inversion functional equation and the zero augmentation of $k\otimes\chi$. This coordinate choice is used only after assembling the complete expression, so a linear term of an individual summand is never discarded in the original binomial coordinate.

For $\ell^e\parallel x^\flat$ define
$$
     P_{e,\epsilon}(y)=\sum_{i=0}^e\epsilon^i\exp((i-e/2)y).
$$
On a growing index $q\in T$, after removing the $2,41$ powers, the centered angular factors of $a_m(A_T)$ are the product of $P_{e,\delta(\ell)}(j(\ell)u)$ and those of $a_n(G_T)$ use $P_{e,\delta(\ell)}(-j(\ell)u)$. The remaining angular phase is $\exp((j(n^\flat)-j(m^\flat))u/2)=1$, since $n=-4m\bmod q$ and (1) holds. This follows directly by expanding the two divisor sums. At $d=q$ their real prefactor, including the slash scalar, is $\eta(q)\eta(n)=(-1)^m$. At $d=41q$ it is $(-1)^m\chi(n^\flat m^\flat)$. Indeed in the latter case both real coefficient prefactors contain $\chi$ away from $41$. At $41$ only the unramified inducing variable survives and has value $1$; the even part of $m$ also has value $1$ since $\chi(2)=\psi(2)=1$.

When $\epsilon=1$, $P$ is even with constant $e+1$. When $\epsilon=-1$ and $e$ is even, it is even with constant $1$. When $\epsilon=-1$ and $e$ is odd, it is odd with linear coefficient $-(e+1)/2$. Because $\delta(n^\flat)=-1$, the number of odd local factors on the $n$-side is odd. If this number exceeds one, the product has zero quadratic coefficient. If it equals one, a quadratic coefficient requires exactly one odd local factor on the $m$-side too. The two linear coefficients have opposite signs in the two variables. Multiplying them, the remaining constant factors and the preceding factor $2$ gives exactly (2).

The primitive-character comparison suffices over the integral group ring at this depth. All positive divisor sums under the unit-indicator convention at $q$ are integral, as are the Bernoulli coefficients at $p$. An integral discrepancy supported at the trivial character is a scalar multiple of the group norm, which has zero coefficients through order two modulo $M$ for $p>3$. The centering argument following (4) uses the actual angular relations for each retained pair. Thus (2) is an identity for the native quadratic coefficient, even though the changing conductor is handled in characteristic zero using nontrivial characters.

The remaining products are genuine mixed terms from two distinct inert primes. Their signs and their angular labels can vary with the representation and with $q$. Formula (2) does not assert that their sum is a unit. An independent nonvanishing or divisibility estimate for that signed sum is still needed to establish the desired finiteness at infinitely many study primes.
