# Single-layer integral readings of both supersingular quadratic coefficients at every precision

**Proved intermediate result.** The infinitude target remains open.

Keep R102's two curves, real periods, fixed common denominator $B$, and sufficiently large inert study prime $p\equiv3\bmod4$. For $n\ge0$ set $M=p^n,\ e=\lfloor n/2\rfloor,\ h=\lceil n/2\rceil,\ G_n=\mathbf Z/M$. Let $X$ denote its chosen multiplicative group-ring generator $1+p$. For an integer unit $a\bmod p^{n+1}$, $J_n(a)$ is the exponent of $a/\omega(a)$ to this base modulo $M$. Use the entire tame trace
$$
 \Theta_{d,n}(X)=\sum_{a\bmod p^{n+1}}^{*}[a/p^{n+1}]_d^+ X^{J_n(a)}
                 =\sum_{r\bmod M} c_{d,n}(r)X^r .
$$
If $n\ge1$, write $\epsilon(n)=+$ for odd $n$ and $-$ for even $n$. Put $a_d^\pm=[T^2]L_d^\pm(T)$, where $X=1+T$, using Pollack–Rubin (10) and (11) for the two indicated signs. Both series vanish to order at least two by base rank and signed ground control, as in R102. We have the single-layer congruence
$$
 2p^e a_d^{\epsilon(n)}
       \equiv (-1)^{e+1}\sum_{a\bmod p^{n+1}}^{*}
                         J_n(a)^2[a/p^{n+1}]_d^+
                   \pmod {p^n}.                                      \tag{1}
$$
Each index in (1) can be given any integral lift. Thus the right side divided by $2p^e$ gives the original signed coefficient to precision $p^h$.

At $n=0$ the ground mass vanishes: summing the Hecke identity at the cusp zero gives zero since both the central symbol and $a_p(E_d)$ vanish. The same holds for the projection of $\Theta_{d,1}$ to $G_0$ by the child identity at $b/p$ in the linear-Fermat supplement. At $n\ge2$ that identity instead gives
$$
 \operatorname{pr}_{n,n-1}\Theta_{d,n}=-\operatorname{Inf}_{n-2,n-1}
                    \Theta_{d,n-2},\qquad
 \operatorname{pr}_{n,n-2}\Theta_{d,n}=-p\Theta_{d,n-2}.              \tag{2}
$$
Inflation repeats each coefficient at all $p$ children. In fact summing the children of $x/p^n$ gives $-[x/p^{n-1}]_d^+$, and reducing the $p-1$ tame labels from the former to the latter fibre is a bijection. All augmentations are zero.

In $\mathbf Z_p[G_n]$, write $W_n(X)=\prod_{1\le j\le n,\ j\not\equiv n\bmod2}\Phi_{p^j}(X)$. Then
$$
 \Theta_{d,n}=(-1)^{e+1}W_n(X)L^{\epsilon(n)}_d(X-1).                \tag{3}
$$
Indeed Pollack–Rubin (10),(11) and Birch give this at characters of exact order $p^n$. At order $p^i>1$ of the same parity, (2) multiplies the lower value by $(-p)^{(n-i)/2}$, while $W_n/W_i$ contributes $p^{(n-i)/2}$. At order of opposite parity both sides vanish by inflation or the factor in $W_n$. The trivial character is zero on both sides. Character separation in characteristic zero proves the equality in the integral group ring. Apply $(X\,d/dX)^2$ at one modulo $p^n$, a well-defined operation on this quotient since $X^{p^n}-1$ and its first two Euler derivatives there are multiples of $p^n$. On the right only $2W_n(1)a_d^{\epsilon(n)}$ survives, proving (1).

**The precise simultaneous rational lifting.** Fix $u,v\in\mathbf Z_p^\times,\ x\in\mathbf Z_p$; exponents below have their physical values modulo each conductor. Put
$$
 Q_{d,n}^{u,v}(x)=\frac1M\sum_{\substack{z^M=1\\z\ne1}}
       \frac{z^x\Theta_{d,n}(z)}{(1-z^u)(1-z^{-v})}.
$$
This is the real rational coordinate of a mean-zero second primitive under the two full generator differences, with the displayed orientations. It obeys
$$
 Bp^h Q_{d,n}^{u,v}(x)\in\mathbf Z,\qquad
 (-1)^{e+1}p^h Q_{d,n}^{u,v}(x)
          \equiv (uv)^{-1}a_d^{\epsilon(n)}\pmod {p^h}.               \tag{4}
$$
Thus when $h>v_p(a_d^{\epsilon(n)})$ all these coordinates have exact denominator valuation $h-v_p(a_d^{\epsilon(n)})$, uniformly in the evaluation coordinate and the two units. If $a_d^{\epsilon(n)}=0$, all are $p$-integral.

Here are both the interpolation and the cancellation underlying the precision in (4). For $D(z)=(1-z)(1-z^{-1})$, multiply the bounded function $L_d^\epsilon(T)/T^2$ by
$$
 X^x D(X)/((1-X^u)(1-X^{-v})).
$$
This multiplier is integral with augmentation $(uv)^{-1}$. Take its product with the indicated bounded function and divide by the monic distinguished polynomial $P(X)=\prod_{1\le j\le n,\ j\equiv n\bmod2}\Phi_{p^j}(X)$ in the parameter $X-1$. The remainder evaluated at one recovers the input there modulo $P(1)=p^h$. Lagrange interpolation at a root $z$ of order $p^i$ in this product assigns weight $P(1)/((1-z)P'(z))$. Put $e_i=\lfloor i/2\rfloor$. Differentiating $(X^{p^n}-1)/(X-1)$ at $z$ gives $p^n z^{-1}/(z-1)$. Each opposite-parity factor at an index $>i$ equals $p$ there. Consequently
$$
 \frac{P(1)}{(1-z)P'(z)W_i(z)(z-1)^2}
                  =\frac{p^{-e_i}}{D(z)} .
$$
By (3) the interpolated value is the sum over these exact-order primitive traces of
$(-1)^{e_i+1}p^{-e_i} z^x\Theta_{d,i}(z)/((1-z^u)(1-z^{-v}))$.
If $E_i=p^i Q_{d,i}^{u,v}(x)$, the primitive trace at $i$ is exactly $E_i+pE_{i-2}$, with nonexistent terms zero, by (2). Indeed the contribution at smaller orders in $E_i$ is precisely $-pE_{i-2}$, including the zero characters of incompatible parity. All smaller layers therefore cancel in the Lagrange sum, leaving $(-1)^{e+1}p^{-e}E_n$, as claimed. At all places away from $p$ the cyclotomic denominators are units, and the summands occur in complete Galois orbits. This gives the stated common integer denominator after the $p$-adic calculation.

For $u=v=1,\ x=0$ the full Green kernel is $G_M(r)=(M^2-1)/12-\overline r(M-\overline r)/2$, with $0\le\overline r<M$; this follows by taking two cyclic differences and the mean. Thus $E_n=\sum_r c_{d,n}(r) G_M(r)$. Its constant term cancels exactly by augmentation. Its linear term is a multiple of $M/2$, recovering (1).

Using $n=2h-1,2h$, let $A_{d,h}^\epsilon=(-1)^{e+1}p^hQ_{d,n}^{u,v}(x)$, and set
$$
 Z_{p,h}=\sum_d(A_{d,h}^+)^2+p\sum_d(A_{d,h}^-)^2 .
$$
This is nonnegative with $B^2Z_{p,h}\in\mathbf Z$. We have $v_p(Z_{p,h})<2h$ exactly when one of the four original signed coefficients has valuation $<h$, with $v_p(0)=+\infty$. This follows from (4), the anisotropy of two squares at $p$, and the opposite parities of the two valuations after the factor $p$. A nonzero signed quadratic coefficient gives order exactly two, hence by the signed main conjecture and ground control usual Selmer corank at most two; rational rank supplies both dimensions, so the usual $p$-primary group is finite. A unit gives the stronger vanishing in R102. Equivalently simultaneous infinite usual $p$-primary groups force $p^{2h}\mid B^2Z_{p,h}$ for every $h$. No converse between four vanishing signed coefficients and infinitude of both usual groups is used.

**Archimedean cost on the same coordinates.** A plus modular symbol at denominator $D$ is $O_d(1+\log D)$ uniformly in its numerator. Indeed its ordinary continued-fraction expansion decomposes the path into $O(1+\log D)$ Manin edges, and there are only finitely many edge values at the fixed level. Thus $\max_r |c_{d,n}(r)|\ll_d p(n+1)\log p$. Choose two independent Haar units $u,v\in\mathbf Z_p^\times$. At a frequency of exact order $p^i$ one has $\mathbf E_u |1-z^u|^{-1}\ll1+i\log p$ by summing inverse sines over units. Parseval and Cauchy–Schwarz give
$\sum_{z^M=1}|\Theta_{d,n}(z)|\le M\|c_{d,n}\|_2\le M^{3/2}\max|c_{d,n}|$.
Therefore $\mathbf E\sup_x|Q_{d,n}^{u,v}(x)|\ll_d p(n+1)\log p\,\sqrt M(1+n\log p)^2$. By Markov's inequality and a summable union bound, for each fixed $p$ one pair of compatible units works at all levels for both curves with the same upper bound times $O((n+1)^2)$. In particular $\lvert A_{d,h}^\epsilon\rvert\ll_p p^n(n+1)^5$, improving the raw quadratic-weight bound but still exceeding the modulus $p^h$ by a factor of order $\sqrt{p^n}$ up to the displayed polynomial and a factor depending on $p$. The directional choice depends on $p$. This gives no cross-prime lower bound on the residues.

Sources are the original signed interpolation and ground control of Pollack–Rubin, *Annals of Mathematics* 159 (2004), equations (10),(11), Theorem 7.3 and Lemma 8.3, the modular-symbol and period normalizations of R102 and its linear-Fermat supplement, and the independent-direction Fourier estimate of the R99 mixed-primitives supplement.
