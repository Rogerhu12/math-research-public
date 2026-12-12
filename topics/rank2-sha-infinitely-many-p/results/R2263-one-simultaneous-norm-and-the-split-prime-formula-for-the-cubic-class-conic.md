# R2263 — One simultaneous norm and the split-prime formula for the cubic class conic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md)。以下保留全部证明正文。

# One simultaneous norm and the split-prime formula for the cubic class conic

Take the primes and notation of [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md). Thus $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p$ is sufficiently large and splits completely in $K(E[20])$, $k=\mathbf F_p$, $\beta$ is one residual CM character, and $F=K(\beta)$. Denote the residual strict space by $D$, of dimension $d$. Take the compositum $Y$ of the actual unramified extensions $M_x/F$ for all lines $kx\subset D$. Choose a basis of the coefficient line and put
$$
       V=\operatorname{Gal}(Y/F)=D^\vee,\qquad
       \Delta=\operatorname{Gal}(F/K).
$$
Here $V$ carries the scalar $\beta$ under $\Delta$, suppressed in the coordinate notation $D^\vee$; each $x$ is evaluated on $V$ using the chosen basis. Indeed the restricted strict homomorphisms on $G_F$ are independent, by prime-to-$p$ restriction, and hence have full joint image. The extension $Y/F$ is everywhere unramified and split at the fixed and study places over $S$. Its group over $K$ is $V\rtimes\Delta$.

Choose one genuine base unit $\varepsilon\in U_F$ representing the primitive cubic projection modulo $p$ of an elliptic unit, as in R2256. Then
$$
                  \varepsilon=N_{Y/F}b
                         \quad\hbox{for some }b\in Y^\times.         \tag{1}
$$
One can take the support of $(b)$ over at most $d$ primes of $F$, all splitting completely in $Y/F$, avoiding any prescribed finite set of primes of $F$. In particular inverting these same $d$ primes makes $\varepsilon$ a norm of units simultaneously in every intermediate cyclic field. We also prove a formula valid for *every* solution of (1), in which the primes that do not split completely contribute zero even if they occur in its divisor.

Here and below a primitive cubic projection modulo $p$ can be represented by applying an actual integral group-ring lift of the residual $e_{\beta^3}$ to an elliptic unit. All statements about unit norms are independent of changing its base unit representative by a $p$-th power. For true joint element norms this last assertion follows from the exponent-$p$ calculation below.

## Joint element norms and their support

All base units are everywhere local norms from $Y$: at finite places the completions are unramified, and the archimedean places are complex. The group of everywhere local element norms modulo global element norms is a natural quotient of
$$
              H_2(V,\mathbf Z)=\bigwedge^2 V .
$$
Indeed the idèle class sequence gives the quotient of $\widehat H^{-1}(V,C_Y)$, for $C_Y$ the idèle class group. Global Tate–Nakayama identifies this cohomology with $\widehat H^{-3}(V,\mathbf Z)=H_2(V,\mathbf Z)$. The fundamental class is natural under automorphisms of the extension, so the statement respects the scalar action. In the present unramified case the local decomposition groups are cyclic, hence have zero $H_2$, though only the quotient assertion is needed. Thus the knot group is killed by $p$ and has only the square weight $\beta^2$. The image of every cubic projected global unit is zero in this group, proving (1), including for any representative of the indicated class modulo $p$-th powers. [Tate's norm obstruction in Macedo–Newton, Theorem 2.3](https://doi.org/10.1017/S0305004121000268).

Fix an ordered basis $v_1,\ldots,v_d$ of $V$. The fractional divisor of $b$ has norm zero in additive notation. On each orbit of primes of $Y$ its coefficient sum is zero: the common residue degree multiplies this sum in the norm. Every such integral sum-zero vector belongs to the augmentation ideal of the orbit module. Thus there are fractional divisors $D_i$ of $Y$ with
$$
                      (b)=\sum_i(v_i-1)D_i.                         \tag{2}
$$
They can be chosen supported in the orbits meeting $(b)$. For the asserted small support, replace each $D_i$ with a prime $Q_i$ in its ordinary ideal class whose prime of $F$ splits completely in $Y/F$. Chebotarev in the Hilbert class field of $Y$, Galois over $F$, does this for every ideal class, avoiding the prescribed finite set and all previously used primes. Choose the prime above the Frobenius conjugacy class to get the specified representative. Replacing $D_i$ by $Q_i$ in (2) amounts to multiplying $b$ by a product of $(v_i-1)$-powers of elements of $Y^\times$. These have norm one. Now (2) expresses its divisor over at most $d$ completely split primes as claimed. The bound counts primes of $F$.

## The central Artin group of the joint field

Put $P_Y=\mathrm{Cl}(Y)[p^\infty]$ and
$$
         W=e_{\beta^2}(P_Y)_V
$$
with ordinary coinvariants. There is a natural surjection
$$
                     \bigwedge^2 V\twoheadrightarrow W              \tag{3}
$$
given by commutators. To verify it take the full unramified pro-$p$ group $\mathscr G$ over $F$ and let $\mathscr H$ be its subgroup over $Y$. The unramified tower over $Y$ lies in that over $F$ by taking Galois closures of unramified $p$-extensions. The quotient $\mathscr G/[\mathscr G,\mathscr H]$ is a central extension of $V$ by $(P_Y)_V$. Its commutator pairing on $V$ is alternating, bilinear, independent of lifts, and has exponent $p$ since all $p$-th powers are central. Its image is the kernel of the natural map from $(P_Y)_V$ to $\mathrm{Cl}(F)[p^\infty]$. The latter has zero square weight by R2256. This proves (3); in particular $W$ is a $k$-vector space.

There is a second consequence important for the prime support in (2). In this class-two central group the $p$-th power map is a homomorphism into the center because the commutator exponent divides both $p$ and $\binom p2$. More explicitly the correction term in $(gh)^p$ is a commutator to the $\binom p2$-th power, hence one. The power homomorphism kills commutators and so factors through the ordinary base class group $\mathscr G^{\rm ab}$. It is equivariant under $\Delta$. Therefore every such $p$-th power has zero projection to $W$, by the same square-character vanishing downstairs. If a prime $Q$ of $Y$ is above a prime of $F$ not splitting completely in $Y$, its residue degree is $p$, and its Frobenius in $(P_Y)_V$ is the $p$-th power of a lift of the downstairs Frobenius in the central extension. Consequently
$$
                  e_{\beta^2}[Q]=0\quad\text{in }W               \tag{4}
$$
for every such $Q$. This remains true for Frobenius in an infinite unramified tower by passing through its finite quotients.

For any $x,y\in D$ with $\kappa_2(x,y)=0$, the compact Heisenberg lift of [R2249](../notes/2026-12-12-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md) gives the square character $a_{xy}$ on the ordinary class group of $M_x$. Restricted to $Y$ it factors through $W$: the translation difference on $M_x$ is a scalar multiple of $y$, which vanishes on $G_Y$, and the square weight is part of the construction. For $k_Q=e_{\beta^2}[Q]\in W$, choose *any* lift $\widetilde k_Q\in\bigwedge^2V$ in (3). Up to the common commutator sign we have
$$
                  a_{xy}|_Y(Q)=
                         \langle x\wedge y,\widetilde k_Q\rangle .  \tag{5}
$$
In fact on a commutator of lifts of $v,w\in V$, the two-step upper triangular cocycle law gives $x(v)y(w)-x(w)y(v)$. Commutators generate $W$ by (3), proving (5) and its independence of the chosen exterior lift. The contractions here and in what follows are written in the fixed CM basis.

## Divisor moments and a quadratic form from one norm equation

For each prime $\mathfrak q$ of $F$ splitting completely in $Y/F$ and meeting the support of $(b)$ choose a prime $Q\mid\mathfrak q$. With the group law on $V$ written additively in vectors define
$$
        m_{\mathfrak q}(b)=\sum_{v\in V}\operatorname{ord}_{vQ}(b)\,v
                    \quad\in V,\qquad k_{\mathfrak q}=e_{\beta^2}[Q]\in W.
                                                                    \tag{6}
$$
The moment is independent of $Q$ by the zero sum of the valuations, and the Artin element is independent of $Q$ in coinvariants. Take the ambiguous ideal class $c_{x,\varepsilon}\in e_{\beta^2}\mathrm{Cl}(M_x)[p^\infty]$ of R2256 from $N_{Y/M_x}b$. For every $y\in x^\perp$, its complete affine character evaluation is, with a consistent overall sign,
$$
   a_{xy}(c_{x,\varepsilon})=
       \sum_{\mathfrak q\ {\rm split}}
         x(m_{\mathfrak q}(b))\,
                   \langle x\wedge y,\widetilde k_{\mathfrak q}\rangle .
                                                                    \tag{7}
$$
Use the generator of $C_x=\operatorname{Gal}(M_x/F)$ normalized by $x(\sigma_x)=1$ in the chosen basis.

For (7), set $k_i=x(v_i)\in k$ and choose representatives $0\le k_i<p$. Write $[k_i]_{\sigma_x}=1+\cdots+\sigma_x^{k_i-1}$, with zero for $k_i=0$. Applying the norm to (2) writes the divisor of $N_{Y/M_x}b$ as $(\sigma_x-1)$ times
$$
                   \sum_i [k_i]_{\sigma_x}\,N_{Y/M_x}D_i .
$$
This divisor gives the ambiguous class up to the fixed sign. Evaluation by $a_{xy}$ commutes with the norm by Artin functoriality. Since the pullback to $Y$ is $V$-invariant, the evaluation of each geometric sum reduces to $k_i$ times that of $D_i$ on $Y$. All nonsplit primes disappear by (4). On a completely split orbit let $n_i$ be the sum of the coefficients of $D_i$ there. The first moment of $(v_i-1)D_i$ is $n_i v_i$ modulo $p$, by translating its coefficient vector and subtracting. Thus $m_{\mathfrak q}(b)=\sum_i n_i v_i$, and (5) gives (7). The left side depends only on the projected base unit and the chosen convention, so the values are the same for all joint norm solutions.

Suppose now $d=3$, $\kappa_2$ has rank two, and $a$ spans its radical. Taking $y=a$ in (7) gives one explicit ternary quadratic
$$
             h_b(x)=\sum_{\mathfrak q\ {\rm split}}
                  x(m_{\mathfrak q}(b))\,
                   \langle x\wedge a,\widetilde k_{\mathfrak q}\rangle .
                                                                    \tag{8}
$$
It gives the conic test of [R2260](../notes/2026-12-12-one-plane-conic-counts-cubic-class-fields-and-simultaneous-elliptic-unit-norm-failures.md). At $[x]\ne[a]$, the quotient $x^\perp/kx$ is spanned by $a$; hence $a_{xa}$ spans the full affine square-character space. Its nonzero evaluation on the ambiguous class is exactly the one-dimensional loss in R2256, equations (4)–(5). Consequently $g(x)=1$ precisely when $h_b(x)=0$, and otherwise $g(x)=0$. At $x=a$, expand (8) at $a$: the differential on $z$ is $\sum_{\mathfrak q}a(m_{\mathfrak q})\langle z\wedge a,\widetilde k_{\mathfrak q}\rangle$. By (7) this is, up to sign, the evaluation of the ambiguous class for $M_a$ by $a_{az}$. Those characters span the two-dimensional affine space at $a$. Thus $g(a)=2-\operatorname{rank}(dh_b|_a)$ as well. Formula (8) realizes the same arithmetic zero and tangent tests without identifying any scalar normalization of a basis of compact $H^2$.

In particular if some line in this three-dimensional case has $g(x)=0$, **every** joint norm solution has a completely split prime in its divisor with nonzero square Artin projection and nonzero valuation moment. If only one prime contributes a nonzero polynomial summand, $h_b$ factors as a product of two rational linear forms. A nonsingular conic, or a nonzero conic with just its vertex as rational point, requires at least two distinct contributing split primes in every solution. A solution using at most three split primes always exists by (2); its moments are the corresponding basis vectors when the $Q_i$ are taken distinct. If a solution has no contributing split prime, all lines carry new cubic classes, even when the solution has poles at many nonsplit primes. These restrictions concern global units and support of one joint norm solution; they still give no unconditional vanishing of the whole primary at infinitely many primes.
