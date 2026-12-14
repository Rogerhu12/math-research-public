# R3959 — One polynomial family of the original elliptic moments with rational Lattès specializations and a four-digit trace in one unipotent connection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-polynomial-family-of-the-original-elliptic-moments-with-rational-lattes-specializations-and-a-four-digit-trace-in-one-unipotent-connection.md)。以下保留全部证明正文。

# One polynomial family of the original elliptic moments with rational Lattès specializations and a four-digit trace in one unipotent connection

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\omega=dx/(2y)$, and $z=\int_O^P\omega$ in the normalized germ. Use the original rational elliptic function $G=G_{225}^{[90]}$, with its old primitive residue character, or the genuine [rank-zero reference on the same chart](../notes/2026-12-14-exact-finite-place-cancellation-against-the-genuine-rank-zero-reference-in-the-truncated-determinantal-content-of-the-original-elliptic-moment-matrix.md). Both are regular at $O$ and invariant under the six automorphisms. Write
$$
 s=z^6,\quad A(s)=G(P),\quad t(P)=x(P)^{-3},\quad G(P)=f(t(P)),
 \qquad x(z)=z^{-2}h(s),\quad h(0)=1.
$$
Here $f$ is rational since $t$ is the quotient by the six automorphisms. The argument uses the unchanged function, with no centering of individual coefficients. Fix an old finite set $S$ outside which the curve, the marked source, and its germ at $O$ have good integral models. One may work in a fixed splitting field for its old poles.

## An exact polynomial over the old field

Define the formal change of coordinate and the coefficient polynomials by
$$
 T=s h(Ws)^{-3},\qquad G(P)=\sum_{n\ge0} B_n(W)T^n .
$$
Its inverse is taken with leading term $s=T$. Lagrange inversion gives, for every $n\ge1$,
$$
 B_n(W)=\frac1n[s^{n-1}]A'(s)h(Ws)^{3n},
 \qquad \deg B_n\le n-1,\qquad B_n(0)=[z^{6n}]G .                 \tag{1}
$$
Thus the same polynomial contains both the original weight and all the following exact algebraic readings. If $a\ne0$ lies in $\mathcal O_K$, then at $W=a^6$
$$
                   T=t([a]P)/a^6 .                                   \tag{2}
$$
The original series in $T$ is the branch at $O$ of an algebraic function of degree at most $N(a)$. Indeed (2) on the $t$-line is the rational Lattès map induced by $[a]$, divided by $a^6$. Its degree is $N(a)$ by the commutative diagram with the degree-six quotient. Its derivative at zero is one. Take the pointed inverse and compose with $f$. In particular the normalization of the common covering for both sources has genus zero, with coordinate $t$. The poles on this covering are their original old poles. At every good place $v$ at which $a$ is a unit, all coefficients $B_n(a^6)$ are integral. To see this, use a good local parameter at $O$ and the étale formal isomorphism $[a]$. Equivalently the rational quotient map in (2) is integral on the formal disc, has linear coefficient one, and has an integral formal inverse. At places of residue characteristic prime to six the formal invariants of the six automorphisms have integral uniformizer $t$. For $a=1$ the series is exactly $f(T)$.

There is a global residue version. For any nonzero $a$ as above,
$$
              6n B_n(a^6)=\operatorname{res}_O
                       (a^2 [a]^*x)^{3n}\,dG .                       \tag{3}
$$
Indeed $(a^2[a]^*x)^{3n}=T^{-n}$ and $T$ vanishes to order six at $O$. As $[a]^*x$ is an even rational function on $E$, it is rational in $X=x(P)$. Let $P_{a,n}(X)$ be the polynomial part at infinity of $(a^2[a]^*x)^{3n}$. It is monic of degree $3n$. Removing its proper fraction in (3) preserves the residue, since the difference vanishes at $O$ and $dG$ is regular there. The residue theorem now gives the exact finite formula
$$
          6n B_n(a^6)=-\sum_{U\text{ an old pole of }G}
                      \operatorname{res}_U P_{a,n}(x)\,dG .           \tag{4}
$$
For a simple pole with $G=r_U/z_U+O(1)$, $dz_U=\omega$, the summand on the right, including the minus sign, is $r_U P'_{a,n}(x(U))\,\partial x(U)$, $\partial=d/dz_U$. The polynomial part in (4) matters. The uncut Lattès function can have poles at the other points of $E[a]$. The set of old evaluation points is fixed, while the degree of $P_{a,n}$ grows with $n$.

## A single ordinary prime and its full kernel

Let $p=6n+1$ be a sufficiently large ordinary prime and work at its chosen place $\pi$, with $v_\pi(p)=1$. All coefficients of $B_n(W)$ are integral at this place. In fact the formal elliptic logarithm in a good algebraic parameter is integral through degree $p-1$, as is its compositional inverse through the same degree. This makes $[s^i]A(s)$ integral for $6i\le p-1$, and $[s^i]h(s)$ integral for $6i\le p-7$. For the latter claim expand $z^2x(z)$ using the double pole of $x$ and the inverse parameter through degree $6i+1<p$. These are exactly the coefficients required by (1), and $n$ is a $p$-unit. Consequently for each $a\in\mathcal O_K$ of positive valuation,
$$
                     B_n(a^6)\equiv [z^{p-1}]G
                                  \pmod {\pi^{6v_\pi(a)}} .          \tag{5}
$$
For $a=\pi$ the actual genus-one differential
$$
               \eta=(\pi^2[\pi]^*x)^{(p-1)/2}\,dG
$$
has poles only at $E[\pi]$ and the old poles. Every old residue belongs to $\pi^{p-1}\mathcal O_v$. Indeed $[\pi]U$ is still a primitive old point, the pulled-back $x$ is regular integral on its disc, and $dG$ has integral Laurent coefficients up to the fixed old normalizations. Hence $\sum_{U\in E[\pi]}\operatorname{res}_U\eta\in\pi^{p-1}\mathcal O_v$ by the residue theorem. The degree-zero divisor $p[O]-\sum_{U\in E[\pi]}[U]$ is principal, since its group sum is zero. Let $D_\pi$ be any defining rational function. Then for $p\ge 11$,
$$
 \frac{1}{p}\sum_{U\in E[\pi]}
   \operatorname{ord}_U(D_\pi)\operatorname{res}_U\eta
       \equiv (p-1)[z^{p-1}]G\pmod{\pi^6}.                           \tag{6}
$$
The left side is the residue at $O$ minus $1/p$ times the complete kernel trace. The trace itself vanishes to the indicated higher precision for every source under consideration. For the original $G$, the [physical interpolation and the convolution square](../notes/2026-12-14-the-exact-cauchy-block-rank-of-one-original-elliptic-moment-matrix-at-all-macroscopic-ordinary-primes-and-a-divisibility-constant-of-twenty-four-log-two.md) imply that valuation exactly two in (5) or (6) detects a unit original quadratic coefficient. In the nonunit case the valuation is at least four. The fixed $D^{p-1}$, old scalar, and marked ordinary interpolation period of that comparison are units here.

## The first three parameter derivatives on the same elliptic curve

Let $\alpha$ vary as a complex parameter near a nonzero CM integer. For the normalized local solution of (2) let $P$ denote the varying point and $Q$ the point with $z(Q)=\alpha z(P)$. Define $H=6t/\partial t$, a rational function on $E$. At fixed $T$ the following are identities of analytic germs:
$$
 \frac{d z(Q)}{d\alpha}=\frac{H(Q)}{\alpha},\qquad
 \frac{d z(P)}{d\alpha}=\frac{H(Q)}{\alpha^2}-\frac{z(P)}{\alpha}.  \tag{7}
$$
These follow by differentiating $t(Q)=\alpha^6T$ and $z(Q)=\alpha z(P)$. They have removable singularities in the local calculation at $O$. Differentiating $G(P)$ at fixed $T$, then putting $\alpha=a$, shows that its $k$th parameter derivative is a section along the local branch in (2) of the form
$$
                         \sum_{j=0}^k R_{a,k,j}(P)z(P)^j .              \tag{8}
$$
Every $R_{a,k,j}$ is rational on $E$. To prove this, before specializing keep the coefficient field generated by rational functions of $P,Q$ and $\alpha$. Formula (7) differentiates a function of $P$ by its invariant derivative times a polynomial of degree one in $z(P)$, and one of $Q$ by its invariant derivative times $H(Q)/\alpha$. It differentiates $z(P)$ by the second equation. Therefore each differentiation raises the degree in $z(P)$ by at most one. At $a$ one has $Q=[a]P$, giving the claimed rational coefficients.

For $0\le k\le3$ the polynomials in (8) use a single fixed rank-four unipotent connection on $E$: its horizontal coordinates are $1,z,z^2/2,z^3/6$, with each positive coordinate differentiated to $\omega$ times the preceding coordinate. This description is valid simultaneously for all $a$, including the pullbacks since $[a]^*\omega=a\omega$. It concerns the elliptic curve before pushing down along its $a$-dependent covering of the $T$-line.

Choose any representatives $u$ of $\mathbf F_p^\times/\mu_6$ and for each choose any $\pi$-integral CM integer $a_u$ reducing to $u$. Write $\widehat u$ for its Teichmüller lift. The $n$ values $\widehat u^{\,6}$ are the full group of $n$th roots. The strict degree bound in (1) gives exactly
$$
                   [z^{p-1}]G=\frac1n\sum_u B_n(\widehat u^{\,6}).
$$
Taylor expansion of the integral polynomial $B_n(\alpha^6)$ at each $a_u$ therefore yields
$$
 [z^{p-1}]G\equiv \frac1n \sum_u\sum_{k=0}^3
 \frac{(\widehat u-a_u)^k}{k!}
 [T^n]\left.\left(\frac{d}{d\alpha}\right)^kG(P(T,\alpha))
                                    \right|_{\alpha=a_u}\pmod{\pi^4}.  \tag{9}
$$
Each true coefficient on the right is provided by (7)–(8). The remainder is integral and divisible by $\pi^4$ because $\widehat u-a_u\in\pi\mathcal O_v$ and the original polynomial is integral. Raising the precision to a fixed $r$ uses the analogous rank-$r$ connection and the first $r-1$ Taylor derivatives, interpreted as divided derivatives.

If all sufficiently large ordinary centers had order at least four, the full trace (9) for the original $G$ would vanish modulo $\pi^4$ at all of them. This statement uses one fixed connection for the parameter derivatives and one prescribed pairing (6). The sum (9) still uses $n$ sixth-power labels. Neither its reduction to a bounded number of period coordinates on the $T$-line nor a contradiction to that simultaneous vanishing follows from (1)–(9).
