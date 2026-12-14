# R4147 — A uniform real phase and an everywhere integral signed slope with a two-fifths bad-order bound on the original inert Fermat spectra

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-uniform-real-phase-and-an-everywhere-integral-signed-slope-with-a-two-fifths-bad-order-bound-on-the-original-inert-fermat-spectra.md)。以下保留全部证明正文。

# A uniform real phase and an everywhere integral signed slope with a two-fifths bad-order bound on the original inert Fermat spectra

Let $q=19$ or $37$, $\nu=\nu_q$ the original rank-two Fermat mark and $K=\mathbf Q(\sqrt{-3})$. Use the [complete matched spectrum](../notes/2026-12-14-a-nonzero-extrapolation-of-the-entire-marked-inert-fermat-weight-spectrum-has-opposite-valuations-in-the-same-cyclotomic-field.md) of the actual definite eigenform $F_p$ for $\operatorname{AI}(d^p)$, where $p\equiv5\bmod12$ is sufficiently large, $e=p+1$, $n=p-1$ and $h=n/2$. All signs and character inversions below use the same transport at the old outgoing $q$-edge as in that spectrum. Let $A_\nu(x)$ be the degree at most $n$ polynomial interpolating its $p$ normalized periods. Define
$$
       H_p=\sum_{k=1}^p\frac1k,\qquad
       S_\nu=A_\nu'(0)+H_p A_\nu(0).
$$
On $\gg X/(\log X\log\log X)$ primes in $[X,2X]$, **both** original curves give nonzero $S_\nu$. On this set each has an embedding at which it is a $p$-adic unit. At the original specified embedding it is divisible by $p$. If the central order of the corresponding Rubin measure is at least four, then at this very embedding
$$
                    v_p(S_\nu)\ge\left\lceil\frac{2n+3}{5}\right\rceil .
                                                                    \tag{1}
$$
Thus a valuation strictly below (1) is sufficient for finiteness of the full usual $p$-primary of the corresponding fixed rank-two curve. The two alternative unit embeddings can differ. Each $S_\nu$ can be multiplied by its fixed old cubic phase and a positive integer of size $\exp(O(p))$, prime to $p$, to obtain a nonzero algebraic integer in $\mathbf Q(i,\mu_e^+)$. Here $\mathbf Q(\mu_e^+)$ means the maximal real subfield of $\mathbf Q(\mu_e)$. The house of the resulting integer is at most $p^{p-1}\exp(O(p))$.

## One phase at every matched archimedean weight

Write $P_\alpha(k)$ for the raw period for $\alpha=\nu$ or the passive mark $0$, and $j=k-1$, $1\le k\le p$. It is a sum over unit representatives, with the finite character $\theta^{-k}$ at the inert study prime and old weight $\alpha$ at the outgoing old edge. There is no moving ideal-class generator in this convention. The period extracts coefficient $j$ of the rational definite form in the fixed $K$-splitting of $B=K+KJ$, $J^2=-1$.

We check the normalizer on the marked points themselves. The semilinear descent in the central-trivial even symmetric power sends conjugation of the coefficients to the action of the matrix of $J$, or its inverse, which has the same action since $J^2$ is central. Accordingly conjugating the extracted coefficient at $tg$ gives the same coefficient extraction on the form at $Jtg$, by rational left automorphy. Then $Jt=\bar tJ$. At good passive places $J$ fixes the base vertex. At $3$ it has eigenvalue $+1$ on the old line by the nonzero weight-two passive period. The required unramified norm twist of the high local type keeps that value since $\operatorname{nrd}(J)=1$, as in the [extreme-weight phase](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). At $q$ both $J$ and the torus preserve the base vertex and $J$ maps the outgoing non-apartment vertex to its translate by a fixed split torus unit $z_q$. At $p$ the neighbor $H=pE_++E_-$ was selected using the two idempotents of $J_p$. Thus $J_pH=HJ_p$ and the right factor fixes the spherical vector. In particular there is no $\theta^k$-translation at this place.

Changing $t$ to $\bar t$ inverts the finite projective unit class and cancels the conjugation of its character. Only the old translation at $q$ contributes. Therefore for every $k$,
$$
          \overline{P_0(k)}=P_0(k),\qquad
          \overline{P_\nu(k)}=c_\nu P_\nu(k),\qquad
          c_\nu=\nu(z_q)^{\pm1}\in\mu_3 .                            \tag{2}
$$
The sign in the exponent changes if the edge transport is reversed, exactly as for the corresponding extreme period. In particular the factor is the same for all $k$. Applying semilinear descent and rational left automorphy to the same monomial is important at an interior weight. If one writes out the two separate exchanges $j\leftrightarrow n-j$, their monomial signs cancel.

The raw sums lie in $K(\mu_e)=\mathbf Q(\mu_e)$. The common coefficient normalization is
$$
        A_\nu(k)=\frac{p^hP_\nu(k)}{\binom n{k-1}a^{k-1}b^{n-k+1}},
                   \qquad a=1,\quad b=\pm i .
$$
In $\mathbf Q(i,\mu_e)$ let $\iota$ be complex conjugation on $\mu_e$ and the identity on $i$. It is well defined since $e\equiv6\bmod12$ and $\mathbf Q(\mu_e)$ has odd conductor after removing its single factor $2$. It acts at the selected $p$-place as unramified Frobenius. The displayed monomial normalization is fixed by $\iota$. Interpolation at the rational nodes now gives identities of polynomials,
$$
              \iota(A_\nu)=c_\nu A_\nu,\qquad \iota(A_0)=A_0 .
                                                                    \tag{3}
$$
For $\lambda_\nu\in\mu_3$ with $\lambda_\nu^2=c_\nu$ every coefficient of $\lambda_\nu A_\nu$ belongs to the fixed field $\mathbf Q(i,\mu_e^+)$. The prime $p$ splits completely there. Thus there is one scalar $\mathbf Q_p$-linear functional on the original rational coefficient lattice for each old source in this normalized phase.

## The sharper valuation from the true square

Write $A_\nu(x)=\sum_{j=0}^n a_jx^j$. The integral marked-edge calculation gives $v_p(a_j)\ge j$. In the physical marking, the complete matched-spectrum comparison says coefficientwise modulo $p^n$ that $A_\nu\iota(A_\nu)$ agrees with $A_0\iota(A_0)$ times the product of the native negative-weight Rubin value at $-x$, the companion value at $x-e$ and bounded analytic old units. In particular if the native central order is at least four, the first four coefficients of $A_\nu^2$ vanish modulo $p^n$, by (3). Unconditionally $v_p(a_0)\ge h$.

Put $r=v_p(a_1)$ and $b_0=v_p(a_0)$. It suffices to treat $r<h$. The linear coefficient gives $b_0+r\ge n$. The quadratic coefficient then gives $v_p(a_2)=2r-b_0$, since $2r<n$; this also shows $a_0\ne0$ in this case. The valuation of $a_1a_2$ is $3r-b_0\le4r-n<n$. The cubic coefficient $2a_0a_3+2a_1a_2$ forces
$$
            3r-2b_0=v_p(a_3)\ge3 .
$$
Together with $b_0\ge n-r$ this gives $5r\ge2n+3$. This argument uses the genuine phase, since a general unramified Hermitian norm can have cancellations already in its first coefficient.

Since $v_p(H_p)=-1$, one always has $v_p(H_pa_0)\ge h-1$. For large $p$ this is at least $\lceil(2n+3)/5\rceil$. This proves (1). Without the fourth-order assumption the integrality and the unconditional constant-term bound give $v_p(S_\nu)\ge1$.

## A nonzero linear reading in the primitive rational lattice

Let $L_k(x)$ be the Lagrange polynomials on $1,\ldots,p$. Their values and derivatives at zero satisfy
$$
 L_k(0)=(-1)^{k-1}\binom pk,\qquad
 L_k'(0)+H_p L_k(0)=L_k(0)/k.
$$
Consequently this same number is the linear reading of the original grid
$$
 S_\nu
    =p^{h+1}\sum_{k=1}^p
          \frac{(-1)^{k-1}P_\nu(k)}
                    {k^2 a^{k-1} b^{n-k+1}} .                        \tag{4}
$$
Every sample in (4) is a period of the same primitive $F_p$. In particular the binomial coefficient denominator from the symmetric-power frame has canceled before any estimate.

On the simultaneous rough-prime family of the complete spectrum, for each $q$ there is an alternative embedding $\sigma$ fixing $K(i)$ such that $v_p(\sigma A_\nu(0))=1$ and $\sigma A_\nu(k)\in p\mathcal O_p$ for every $k$. All derivatives $L_k'(0)$ are $p$-integral because the node differences are units. Hence $\sigma A_\nu'(0)\in p\mathcal O_p$, whereas $\sigma(H_p A_\nu(0))$ is a unit. This proves the asserted nonvanishing and exact alternative valuation. In fact the slope is integral at every place above $p$. For embeddings fixing $i$, the grid congruence of the complete spectrum gives $A_\nu(k)\in p\mathcal O_p$. For an embedding that changes $i$, the additional normalization factor at a fixed grid node is just a sign, so the same congruence holds. Interpolation gives $A_\nu(0),A_\nu'(0)\in p\mathcal O_p$ at each such place. The same conclusion applies to embeddings conjugating the old cubic mark because on the raw sums that conjugation can be composed with (2) and contributes a unit.

For the other places the moving denominators in $p^hP_\nu(k)$ have already been cleared by the integral norm-$p$ representatives. Fixed old-frame denominators cost $D^{O(p)}$. The remaining denominators in (4) divide $\operatorname{lcm}(1,\ldots,p)^2$. Their $p$-part can be omitted by the preceding all-place integrality. The sum in (4), the monomial normalization and the common denominator cost at most $\exp(O(p))$ beyond $p^h\|F_p\|_\infty$ in the house. The [primitive eigenvector bound](../notes/2026-12-14-a-square-root-factorial-height-bound-for-the-primitive-definite-fermat-eigenvector-from-finitely-many-fixed-torus-packets.md) yields the claimed estimate.

A fourth-order zero thus imposes a linear congruence of growing precision on a signed algebraic number known to be nonzero for each of the two fixed curves. Its exact alternative unit shows that it need not have positive valuation at every prime of its coefficient field over $p$. The argument gives the two individual necessary congruences. Their joint index on the rational Hecke eigenspace, and an upper bound below (1) at the specified embedding for infinitely many $p$, remain undetermined.
