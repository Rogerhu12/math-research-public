# R1580 — Short projective interpolants of the physical faces and their actual global moments

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-short-degree-projective-interpolant-for-all-the-physical-one-prime-faces.md)。以下保留全部证明正文。

# A short-degree projective interpolant for all the physical one-prime faces

Take the same finite set $P$ of good inert primes, with respective exponents $h_p\ge1$, and the physical pair $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ of [the common finite torus quotient](../notes/2026-12-10-a-single-finite-torus-quotient-for-the-physical-character-values-at-several-inert-primes.md). Write $N=\prod p^{h_p}$ and
$$
 m_p=p^{2h_p-1},\quad D_p(X)=\prod_{i=1}^{h_p}\Phi_{p^{2i-1}}(X),\quad
 D(X)=\prod_{p\in P} D_p(X),\quad d=\deg D .
$$
Let $\mathcal O$ be the fixed coefficient ring over $K=\mathbf Q(\sqrt{-3})$ with the old denominators inverted. Each $D_p$ has nonnegative coefficients, $D_p(1)=p^{h_p}$ and $\deg D_p=(p^{2h_p}-1)/(p+1)$. We construct $A,B\in\mathcal O[X]$ with $\deg A,\deg B\le d$, $A(1)=0$ and $B(1)=1$. For every $p\in P$,
$$
 \frac{A(1+Y)}{B(1+Y)}-F_p(Y)
                 \in YD_p(1+Y)\mathcal O_{K,p}[[Y]].                \tag{1}
$$
Here $F_p=D_C/D_V$ denotes the original angular quotient at $p$. In particular this rational function has simultaneous integral power series at all the study places, including when some $p$ divides another $q+1$. At every odd-order primitive layer specified by $D_p$ its value is precisely the physical character value. The complete multivariable quotient in the linked proof retains its mixed character values; (1) only prescribes the one-prime faces.

## Construction in the original signed lattices

For a single $p$ in the sign convention of positive graph weights, let $a_p,b_p$ be the target-reference and reference-reference polynomials of the signed finite grid with label $-j\bmod m_p$, after exact division by $\prod_{i<h_p}\Phi_{p^{2i}}(X)$. Take the representative of degree below $\deg D_p+1$ specified by division. Thus $a_p(1)=0$, $b_p(1)=p+1$ and $a_p(\zeta)/b_p(\zeta)=F_p(\zeta-1)$ on every root of $D_p$, with nonzero denominator. This uses the mass of the actual normalized $V$ and the inverse characters of the bilinear graph, as in (2)–(3) of the linked proof. They are also precisely the one-prime data obtained by averaging all other variables in the genuine joint shell and removing the known other spherical factors.

Choose the integer $k_p$ in $[1,p^{h_p}]$ inverse to $p+1$ modulo $p^{h_p}$. Put
$$
 a_p^*=k_pa_p,\qquad
 b_p^*=k_p b_p+\frac{1-k_p(p+1)}{p^{h_p}}D_p .
$$
These retain the same quotient and a nonzero reference on the roots of $D_p$ while $a_p^*(1)=0$, $b_p^*(1)=1$ exactly. The correction to the actual reference is an integral multiple of its specified primitive annihilator. At $h_p=1$ this is just $k_p=1$, $b_p^*=b_p-\Phi_p$. Define
$$
 f_p=\frac{a_p^*}{X-1},\qquad t_p=\frac{b_p^*-1}{X-1}.
$$
The two quotients are polynomials over $\mathcal O$. Find the degree-$<d$ Chinese remainder polynomials $f,t$ with these residues modulo $D_p$ for every $p$. No new rational prime is inverted in this step. Indeed, for $q\ne p$ and $\zeta$ a primitive $p^j$th root, $\Phi_{q^a}(\zeta)=(1-\zeta^{q^a})/(1-\zeta^{q^{a-1}})$ has absolute norm one in its cyclotomic field: the numerator and denominator are conjugate. Hence $\mathrm{Res}(D_p,D_q)$ is a unit in $\mathbf Z$. The integral Chinese remainder map for these monic polynomials is surjective and reduction modulo $D$ gives the specified degree. Set
$$
                         A=(X-1)f,\qquad B=1+(X-1)t .
$$
Then $A\equiv a_p^*, B\equiv b_p^*\pmod{(X-1)D_p}$. In particular the reference is again nonzero at every prescribed root. Since $B(1)=1$, the quotient is integral at every study place. It agrees with the bounded physical $F_p$ at all distinct roots of $YD_p(1+Y)$, including zero, and (1) follows by distinguished division. Consequently every logarithmic derivative $(X\,d/dX)^j(A/B)(1)$ agrees with the $j$th ordinary moment of the true measure modulo $p^{h_p}$, for every $j\ge0$, as in (6) of the linked proof.

## Height and the actual first derivative

Suppose $Y_0\le p\le2Y_0$ throughout $P$ and $h_p\le H$, where $H$ is fixed. At each infinite embedding,
$$
 \log\max(1,\|A\|_1,\|B\|_1)\ll_{C,V,H}\log(2N),\qquad
                      d\le\sum_{p\in P}p^{2h_p-1}.                 \tag{2}
$$
One fixed old denominator clears both polynomials independently of all the depths and of $P$. Indeed the old alphabet has such a denominator, division by the monic signed factors and by $X-1$ preserves it, and the CRT inverse is over $\mathbf Z$. This also bounds the finite-place coefficient denominators in (2). The same integer does not necessarily clear the whole power series of $A/B$ at old places.

Here is the archimedean estimate, including the possibility of roots very close to each other. The original single-prime rows have coefficient norm $O(p^{2h_p})$, and the polynomial divisions by the even factors increase the log norm by $O((h_p-1)^2\log(2p))$ by (2a) of the linked proof. The normalization of $a_p^*,b_p^*$ adds $O_H(\log(2p))$. At any root $\zeta$ of $D_p$, division by $\zeta-1$ costs at most $m_p$ in absolute value. Thus the values $f_p(\zeta),t_p(\zeta)$ have absolute value at most $(2p)^{O_H(1)}$. For $g=f,t$ write the exact Lagrange polynomial as
$$
       g(X)=\sum_{\zeta:D(\zeta)=0}
          \frac{g_p(\zeta)}{D'(\zeta)}\,\frac{D(X)}{X-\zeta}
                       \quad(\zeta\text{ a root of }D_p).
$$
We have $\|D\|_1=N$ and $\|D/(X-\zeta)\|_1\le dN$ by direct coefficient division. If $\zeta$ has order $p^j$, then $|\Phi_{p^j}'(\zeta)|^{-1}\le 2/p^j$. A cyclotomic factor of index a different prime power has inverse absolute value at $\zeta$ at most $m_p$, using its geometric-sum expression and $|1-\xi|\ge 4/m_p$ for any nontrivial $m_p$th root $\xi$. This includes lower powers of $p$. For higher powers of $p$ the factor equals $p$. Hence $|D'(\zeta)|^{-1}\le2m_p^{\sum h_q}$, which suffices because $\log m_p\ll_H\log Y_0$ and $\log N\ge(\sum h_q)\log Y_0$. The $d$ Lagrange terms and the remaining fixed powers of $d$ or $p$ cost $O_H(\log(2N))$. This proves (2).

The chosen interpolant also gives the exact finite sum
$$
       \frac{(A/B)'(1)}{N}
         =\sum_{p\in P}\sum_{\zeta:D_p(\zeta)=0}
           \frac{k_p a_p(\zeta)}
                {(\zeta-1)(1-\zeta)D'(\zeta)} .                    \tag{3}
$$
It follows by evaluating the Lagrange polynomial $f$ at one, with $D(1)=N$. When every depth is one, this expression is
$$
 \sum_{p\in P}\frac1p\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
        \frac{\zeta\,a_p(\zeta)}{1-\zeta}
           \prod_{q\ne p}\frac{1-\zeta}{1-\zeta^q}.
$$
Each cross-factor at this layer equals the finite sum
$\sum_{b=0}^{c_{pq}-1}\zeta^{qb}$ for $1\le c_{pq}<p$, $qc_{pq}\equiv1\bmod p$. Thus all cross-weights are explicitly determined by the study primes and the primitive values retain the actual target-reference numerator. The normalization $B(1)=1$ is integral even at these cross-primes.

At primes with infinite usual primary group, (1) forces $(A/B)'(1)$ to be divisible by $p^{h_p}$. A witness prime with nonzero derivative is preserved modulo the same precision. Formula (2) is an upper bound with an unspecified positive constant multiplying $\log N$ and does not force this derivative to vanish or to survive independent of the primes. Also the freedom to add multiples of $(X-1)D(X)$ changes the first derivative by a multiple of $N$. The fixed degree and the representative used in (3) specify which lift is being measured. The construction gives neither a global height contradiction nor a new proof of infinitude.