# The quadratic E37-cubed test in an abelian field and its complete fixed pencil

Use the fixed rank-at-least-two curve $E:y^2=x^3+37^3$ of [R1250](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md). For a sufficiently large inert $p$, set $N=p^m$, $1\le k\le m$, $K=\mathbf Q(\sqrt{-3})$, $M=p^2-1$, $\mathcal O=\mathcal O_{K,p}$, $L_m=K(E[N])$, $C_m=K(\mu_N)$. Choose an $\mathcal O_K/N$-generator $P_m$ with $S=[p^{m-1}]P_m$. Fix $\zeta=e_N(P_m,\omega P_m)$ as value basis. Let $u$ be precisely the normalized global norm and $\chi=\operatorname{Teich}(\psi_E\bmod p)$ projection of the original $5$-smoothed Kato–Robert unit of R1250, in the units of $L_1$ tensored with $\mathcal O$. We do not replace $u$ by an auxiliary curve's unit. In particular an infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ forces $u$ to be divisible by $p^3$ in that global lattice.

## Two places and one abelian quadratic character

Put $E_*:y^2=x^3+1$, $J=K(\sqrt{37})$, $\iota(x,y)=(x/37,y/(37\sqrt{37}))$. On $E_*$ take $D=(-1,0)$, $R=(0,1)$, $g=(y-1)/(y+1)$ and $V(P)=-g(P-D)$. The divisor of $V$ is $3[D+R]-3[D-R]$, $V(O)=1$, $V(-P)=V(P)^{-1}$ and $D_*\log V(O)=-6$ for the Néron derivative. The last identity follows from $D_*y=3x^2$ and $d\log g=2dy/(y^2-1)$ at $D$. Its norm under $[p]$ is exactly $V^{-1}$: $p\equiv-1\bmod6$, the divisor pushes to its negative, and the value of the norm at $O$ is $1$ by inversion. Thus $v_m=V(\iota P_m)$ is a global unit. Away from $p$, the full $p^m$-part survives reduction and avoids the divisor even after passage to good reduction at $2,3$. The generic vertical valuation there is zero by inversion. At $p$ the point reduces to $O$. The linear coefficient on $E$ is $-6\sqrt{37}$, and the $[p]$-norm preserves this shallow detection up to sign at every level.

For $B=JC_m$ define the actual class
$$
  \alpha_{m,k}=\operatorname{Cor}_{JL_m/B}\{v_m,u\}
    \quad\text{in } (K_2^M(B)/p^k)\otimes_{\mathbf Z}\mathcal O.          \tag{1}
$$
The symbol extends by linearity in the second entry. The local Hilbert exponent equals the symbol against the opposite tame projector of $v_m$. Indeed $u$ has character $\chi$; the simultaneous Teichmüller rotation $\eta$ acts on the value basis by $\eta^{p+1}$, leaving exactly $\eta^p$ for the first factor. Corestriction preserves the local invariant. In particular nonzero (1) at a specified $p$-place for $k\le3$ is sufficient for finiteness of the whole usual primary group.

At every good inert $p\nmid37$, the rational unit $37$ is a square in $\mathbf F_{p^2}$, hence $p$ splits completely in $J/K$. The full inertia group on $L_m/K$ is $(\mathcal O_K/N)^\times$ by the CM Lubin–Tate description; in particular $J\cap L_m=K$. The nontrivial element of $\operatorname{Gal}(J/K)$ acts on (1) as $-1$, since it sends $\iota$ to $-\iota$ and fixes the entire second slot. It interchanges the two $p$-places of $B$. All localizations outside $p$ vanish by the two-unit tame formula. By the degree-two norm-residue theorem and Brauer–Hasse–Noether, nonvanishing at either $p$-place is equivalent to $\alpha_{m,k}\ne0$ globally, exactly as in [the cubic-flex calculation](2026-12-07-a-single-cubic-flex-and-the-global-k2-class-for-the-original-e24-pairing.md).

There is a further prime-to-$p$ descent. Write
$$
  J_p^0 =
  \begin{cases}
     \mathbf Q(\sqrt{37}),   &(37/p)=1,\\
     \mathbf Q(\sqrt{-111}), &(37/p)=-1 .
  \end{cases}
$$
The decomposition involution of $p$ in $\operatorname{Gal}(J/\mathbf Q)$ fixes $J_p^0$. Extend this involution to $B$ by fixing $\mu_N$; this is well-defined by disjoint ramification. It fixes both primes of $B$ over $p$. On each local $K_2^M/p^k$ it acts trivially, since it fixes $\mu_{p^k}$ and the local Brauer invariant is natural. It fixes (1) globally by the same injectivity. Consequently (1) is the restriction of the unique class
$$
       \tfrac12\operatorname{Cor}_{B/J_p^0(\mu_N)}\alpha_{m,k}
      \ \in(K_2^M(J_p^0(\mu_N))/p^k)\otimes\mathcal O.                  \tag{2}
$$
This is an actual abelian field over $\mathbf Q$, with $p$ split in its fixed quadratic subfield. The quadratic involution on $J_p^0$ acts by $-1$. The choice of one of the two fields is forced by $p$ and does not change the second curve or its norm. Neither (1) nor (2) has been proved nonzero for infinitely many $p$.

## The entire order-74 array as one pencil

Keep the complete R1250 arrays, with $c_X=e_{X+R}$, $e_{X-R}=-c_X$, and $\sum_X c_X=0$ by primitivity at $37$. Oddness gives $c_{-X}=c_X$. Interpret products with these coefficients in the integer coordinates of their coefficient ring. For a variable $P$ on $E_*$ put
$$
 A(P)=x(P-R)=2(1+y)/x^2,\quad B(P)=x(P+R)=2(1-y)/x^2,\quad
 r_a(P)=\frac{a-A(P)}{a-B(P)} .
$$
Thus $A+B=4/x^2$, $AB=-4/x$. For every admissible $X$ the exact identity
$$
 \frac{g(P+X)g(P-X)}{g(P)^2}=r_{x(X)}(P)^3                             \tag{3}
$$
follows by comparing divisors in $X$ and evaluating at $X=O$. Summing the logarithm of (3) with the original coefficients gives
$$
             2W(P)=3\sum_X c_X\log r_{x(X)}(P).
$$
The undifferentiated multiplicative identity holds as well. R1250 recovers the original projected local unit from $W$ with the exact factor $(25+\omega(5))/3$ and finite normalization $1/7776$. Multiplication by $5$ acts as $\omega(5)$ here since the second argument is an actual $p$-point. The first and conjugate arrays use their respective original $c_X$; apply the local coefficient Frobenius in the second coordinate only at the stage specified in R1250. Constants at the origin disappear in its nontrivial projector. The chosen primitive point in the local $E_*$ frame is the one given by R1250, or its explicitly corresponding simultaneous Teichmüller translate. Thus (3) is an identity for the complete local input and retains its smoothing.

The first test can itself be taken as $r_{-1}(\iota P_m)$ in (1). It is an odd multiplicative function with divisor supported on $E_*[6]$, $r_{-1}(O)=1$, and $D_*\log r_{-1}(O)=-4$ by the expansions $A\sim-2z$, $B\sim2z$ in $z=-x/y$. Its norm and descent are proved as for $V$. In fact $V^2=g^2 r_{-1}^3$ by $[2]D=O$ and (3). These are two admissible tests; this relation keeps the $g^2$ factor when comparing their exact values.

## A joint quadratic transfer at unequal inputs

Let $L/L^+$ be quadratic and let $\overline v=v^{-1}$, $\overline w=w^{-1}$. When $v,w$ are distinct from $\pm1$, $v\ne w,w^{-1}$, one has modulo every odd $p^k$
$$
 \operatorname{Cor}_{L/L^+}\{v,w\}
    = 2\left\{\frac{w+w^{-1}-2}{v+v^{-1}-2},
                      \frac{w-v}{1-vw}\right\}.                         \tag{4}
$$
In the exceptional cases the left-hand symbol is zero modulo odd $p^k$. To verify (4), set $d=((1-v)/(1+v))^2$ and $b=((1-w)/(1+w))/((1-v)/(1+v))\in L^+$. Apply proper-line reciprocity to
$$
 \{Y^2-d,(1-Y)/(1+Y),(1-bY)/(1+bY)\}.
$$
The residues at $\pm1$ and at $\pm b^{-1}$ give, on moving them across the equality, $2\{b^2(1-d)/(1-b^2d),(1-b)/(1+b)\}$. The terms at infinity and the signs $-1$ are killed by $2$. This simplifies to (4). The assertion when the extension generated by $(1-v)/(1+v)$ is trivial is covered by $v=\pm1$.

The involution here is $P_m\mapsto-P_m$ and its action on the second argument is simultaneous. Over the fixed tame fields containing the order-$74$ marks it remains a genuine quadratic automorphism, by disjointness at $p$. For $v=r_b(P_1)$, $w=r_a(P_2)$ put $C_i=2/x(P_i)^2$, $E_i=2y(P_i)/x(P_i)^2$, $L_{12}=E_2(b-C_1)/E_1$. Then (4) takes the explicit form
$$
 2\left\{\frac{L_{12}^2-E_2^2}{(a-C_2)^2-E_2^2},
              \frac{a-C_2-L_{12}}{a-C_2+L_{12}}\right\}.               \tag{5}
$$
This follows by substituting $(1-r_a(P_i))/(1+r_a(P_i))=E_i/(a-C_i)$. It includes the distinct points $P_1=\iota P_m$ and $P_2$ equal to each original Teichmüller rotation of the R1250 $p$-point. At $P_1=P_2$ the second slot reduces, up to an irrelevant sign, to $(a-b)/(a+b-4/x(P_1)^2)$. The complete readout sums (5) with the full fixed marks and the independent rotations; its unequal-input terms remain present. A subsequent reciprocity in the pencil parameter that uses all its poles simply reconstructs the original symbol.

For comparison, [Baba–Sreekantan, §3.5](https://doi.org/10.1017/S001309150200113X) identify a real regulator of a graph cycle with a circular unit in the real quadratic twist setting. [Arlandini–Loeffler, Theorem 9.1.1](https://arxiv.org/pdf/2103.16380) compare a projected Beilinson–Flach class to a cyclotomic class in degree-one motivic cohomology under their Euler-factor hypotheses. Formula (2) is a degree-two finite-level class. Its comparison with a specified circular-unit symbol, with the original integral $p^k$ precision, remains unproved.
