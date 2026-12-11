# R1833 — Equidistribution of the original old-marked Frobenius moments on a one-sided conductor at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-equidistribution-of-the-original-marked-frobenius-moments-on-a-one-sided-conductor-at-every-depth.md)。以下保留全部证明正文。

# Equidistribution of the original old-marked Frobenius moments on a one-sided conductor at every depth

Let $E:y^2=x^3+225$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and $f=90$. For each sufficiently large prime $p\equiv-1\bmod90$ and each $j\ge1$ put
$$
 k=\mathbf F_{p^2},\quad Q=|k|,\quad n=p^j,\quad
 \alpha=-p\omega,\quad \mu=\Phi_n(\alpha),\quad k_j=\mathbf F_{Q^n}.
$$
Every rational prime in $(\mu)$ splits in $K$, is $1\bmod3n$, and occurs over just one side. At each depth at least one such rational prime is nonanomalous for $E$ at $p$. The supports at distinct depths are disjoint. In the whole ray group $G=(\mathcal O_K/\mu)^\times/\mu_6$ the study prime has arithmetic Frobenius $\tau$ of order exactly $n$.

Use the full one-sided coefficients $d_g$ of the native marked orbit, with the original character of the complete old conductor and all invertible new marks. They reduce into $k_j$. Choose the convention $\overline{d_{g\tau}}=\overline{d_g}^{\,Q}$ and let
$$
          W_i(g)=\sum_{h=0}^{n-1}\binom hi\overline{d_{g\tau^h}}
                 \qquad(0\le i<n).
$$
For every $i$ with $i+1\le n/3$ and every $b\in k$ the number of primitive marks $g$ for which
$$
                        W_0=\dots=W_{i-1}=0,\qquad W_i=b              \tag{1}
$$
is
$$
            |G|Q^{-(i+1)}+O_E(2^{\omega(N\mu)}Q^{n/2}).             \tag{2}
$$
It is positive for all sufficiently large $p$ uniformly in $j$. For $b\ne0$ the first nonzero reduced moment and its value are invariant under shifting the mark within its Frobenius coset; the count divided by $n$ counts cosets. In particular the second or the third moment can be prescribed with the preceding ones zero. With $i=0$ these are the actual coefficients of the global pushforward to $G/\langle\tau\rangle$, in whose class field the study prime splits completely. The construction keeps the remaining new ray labels.

## The actual one-sided conductor

At an inert $p$, rational Frobenius on $E$ has trace zero, so its square on the reduction is $[-p]$. Over $k$ choose the cubic twist $E^\omega$ with Frobenius $[\alpha]$ under the geometric identification. This is descent by the order-three automorphism $[\omega]$, which is defined over $k$. The point trace on $E^\omega(k_j)$ to $\mathbf F_{Q^{n/p}}$ is $\sum_{h=0}^{p-1}[\alpha^{hn/p}]=[\mu]$. Its kernel is the whole geometric $E[\mu]$, since $\mu(\alpha^{n/p}-1)=\alpha^n-1$. The kernel has order prime to $p$ and is a free rank-one $\mathcal O_K/\mu$-module, with reduction identifying its characteristic-zero and geometric marks.

The factors of $\mu$ lie away from $3p$: $\mu\equiv1\bmod p$, and at the prime above $3$ the residue is $p$ since $\alpha\equiv1$ there. At each prime ideal $\lambda\mid\mu$ the residue of $\alpha$ has exact order $n$ by separability. The order of $-p=\omega^{-1}\alpha$ is exactly $3n$ and this element is in the prime field $\mathbf F_q$ of the residue. Thus $3n\mid q-1$. In particular $q$ splits in $K$. If the two primes above $q$ both divided $\mu$, then both $-p\omega$ and $-p\omega^2$ would have $p$-power order at $\lambda$, contradicting their ratio's order three. The exact order $3n$ of $-p\bmod q$ also distinguishes the rational supports at different $j$. At each prime power in $\mu$ the order of $\alpha$ is still exactly $n$ since $\mu\mid\alpha^n-1$. The local CM Frobenius $[-p]$ differs from $[\alpha]$ by a global unit, proving the exact ray-group order globally and above each factor. If $p^a\parallel q-1$, its image in the quotient of order $p^h$ has order $p^{\max(0,h+j-a)}$ for $0\le h\le a$. The degree $p^j$ seen in the full primary extension need not survive at the bottom of that extension.

Modulo $f$ one has $\alpha\equiv\omega$, $n/p=p^{j-1}\equiv\pm1\bmod3$, so $\mu\equiv1+\omega^{n/p}=-\omega^{2n/p}$. Let $\psi((z))=\epsilon(z)z$ be the native primitive Hecke character. If all rational factors were anomalous, $p\mid N(1-\psi(\lambda))$ at every factor would give $\psi(\lambda)\equiv1\bmod p\mathcal O_K$ by inertness. But $\psi((\mu))=\epsilon(\mu)\mu\equiv(-\omega^{2n/p})^{-1}\ne1\bmod p$, since $\epsilon(e)=e^{-1}$ on global units. Thus at least one factor is nonanomalous. At $j=1$ there is also a factor with $v_p(q-1)=1$ whose multiplicity is prime to $p$: $N\mu=\Phi_{3p}(-p)=(1+(-p)^p+(-p)^{2p})/(1-p+p^2)\equiv1+p\bmod p^2$. Expand the product of the $q$-powers modulo $p^2$. The two existence assertions at this level can have different witnesses.

## The original old character and its simple poles

Let $\Omega\mathcal O_K$ be the chosen period lattice and $A_b=b\Omega/f$ for $b\in(\mathcal O_K/f)^\times$. In the normalization of [the tame integral reconstruction, equation (5)](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md) put
$$
 F_\mu(P)=\frac{1}{6f}\sum_{e\in\mu_6}\sum_b\bar\epsilon(b)
 \left(E_1^*(A_{b\mu^{-1}})
       +\frac{y(A_{b\mu^{-1}})-y([e]P)}
                    {x(A_{b\mu^{-1}})-x([e]P)}\right).              \tag{3}
$$
The Chinese remainder decomposition for $f$ and $\mu$ and the zeta addition formula give $d_g=\mu^{-1}F_\mu(P)$, where $P$ runs through the primitive $\mu$-points modulo the six units and incorporates multiplication by $f^{-1}\bmod\mu$. The formula works for composite $\mu$, since the underlying zeta summation at an exact ray mark only requires coprimality to $f$. The weighted constant in (3) vanishes by the native untwisted central zero. Reindexing $b$ shows that only an old unit scalar depends on $\mu\bmod f$. The outer sum ensures $\mu_6$-invariance on $P$.

At $P=-A_c$ one term for each $e$ has a simple pole with residue, in the invariant coordinate, a common nonzero scalar times $e^{-1}\bar\epsilon(ec\mu)=\bar\epsilon(c\mu)$. Their sum is nonzero. At the origin common singular terms cancel by the nontrivial old character. All remaining poles are simple, at nonzero old torsion points. Consequently (3) has uniformly bounded degree $D$, with its noncancelled simple poles persisting in characteristic $p$ since old torsion reduces injectively and $p\nmid6f$. Its poles miss $E[\mu]$. The old points are $k$-rational since $-p\equiv1\bmod f$. The reduction of $\mu^{-1}F_\mu$ descends by unit invariance to a function $F$ over $k$ on the cubic twist. This yields $F([\alpha]P)=F(P)^Q$ on the geometric marks, accounting for the Frobenius convention in (1).

## Additive projections of every primitive new mark

Write $H^*$ for the generators of $E[\mu]$ over $\mathcal O_K/\mu$. For every nontrivial additive character $\chi$ of $k_j$,
$$
               \left|\sum_{P\in H^*}\chi(F(P))\right|
                     \le 2D\,2^{\omega(N\mu)}Q^{n/2}.                \tag{4}
$$
For an arbitrary subgroup of $E^\omega(k_j)$ the complete bound without $2^{\omega(N\mu)}$ is Theorem 1 and Corollary 1 of Kohel and Shparlinski, [On Exponential Sums and Group Generators for Elliptic Curves over Finite Fields](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/character.pdf). In this application a nonzero $k_j$-multiple of $F$ always has a simple pole, so cannot be an Artin–Schreier difference even over the algebraic closure. Its additive character sheaf remains geometrically nonconstant after an unramified group-character twist, with conductor at most $2D$. The curve character bound gives $2D\sqrt{|k_j|}$, and averaging these twists over the annihilator of a subgroup leaves the same bound for that subgroup. Inclusion–exclusion over the prime ideals of $\mu$ expresses the primitive-point sum as a signed sum on $E[\mu/\mathfrak d]$ for the squarefree ideal divisors $\mathfrak d$. There is one prime ideal for each rational prime here, proving (4), including repeated factors in $\mu$.

Orthogonality for the annihilator of a $k$-linear subspace gives for every affine subset $V\subset k_j$ of codimension $d$
$$
       \#\{P\in H^*:F(P)\in V\}
                 =|H^*|Q^{-d}+O(2D\,2^{\omega(N\mu)}Q^{n/2}).        \tag{5}
$$
The implied constant can be taken to be one. Now
$$
 N\mu=\frac{|1-\alpha^n|^2}{|1-\alpha^{n/p}|^2}
        \asymp Q^{n-n/p},\qquad
 \omega(N\mu)\le\frac{\log N\mu}{\log(3n+1)} .
$$
The $t$th distinct prime divisor in increasing order is at least $3nt+1$. Thus $\sum_{q\mid N\mu}1/q\ll \log(2+\omega(N\mu))/n$, whence $|H^*|=N\mu\prod_{q\mid N\mu}(1-1/q)\gg Q^{n-n/p}$. The factor $2^{\omega(N\mu)}$ is $Q^{O(n/(j\log p))}$ with absolute constants. This proves positivity uniformly for $d\le n/3$, or for any fixed proportion strictly below one half at sufficiently large $p$.

By the finite-field normal basis theorem $k_j$ is free of rank one over $k[\tau]=k[t]/t^n$, $t=\tau-1$. Taking the $i$th divided derivative of $\sum_{h=0}^{n-1}X^h=(X-1)^{n-1}$ in characteristic $p$, and using $\binom{n-1}{i}\equiv(-1)^i$, gives
$$
              \sum_{h=0}^{n-1}\binom hi\tau^h
                    =(-1)^i\tau^i(\tau-1)^{n-1-i}.
$$
The preceding $i$ vanishing moments constrain the input $F(P)$ to $\ker t^{n-i}$. On this space the displayed operator maps onto the fixed line $k$ with kernel $\ker t^{n-1-i}$. Thus (1) specifies a nonempty affine subspace of codimension $i+1$. Applying (5) and dividing by the six global units proves (2).

These are whole Frobenius cosets of the original marked ray element, including exact primitive new points and all of the fixed old weight. The further passage to the particular cyclic primary quotient of the usual-group test can combine many such cosets. Its designated low moment is still open.