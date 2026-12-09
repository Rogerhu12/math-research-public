# R1537 — 同一原辅助素数的符号与division类群最大因子

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-marked-horizontal-prime-removes-the-largest-class-group-factors-on-the-original-division-field.md)。以下保留全部证明正文。

# One marked horizontal prime removes the largest class-group factors on the original division field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and keep $P=(-6,3)$ and $Q=(6,21)$. Fix a sufficiently large inert study prime $p$, an integer $n\ge1$, $\mathcal O=\mathcal O_{K_p}$, $S=\mathcal O/p^n$, and $V=K(E[p^n])$. Write $G=\operatorname{Gal}(V/K)$ and $\psi:G\to S^\times$ for the original CM action on the torsion. For a set $\Sigma$ of primes of $K$ let
$$
 C(\Sigma)=S\otimes_{\mathbf Z[G],\psi}
       \mathrm{Cl}(\mathcal O_V[1/\Sigma]),\qquad C=C(\varnothing).
$$
All primes of $V$ over a member of $\Sigma$ are inverted. Write $a_1\ge a_2\ge\cdots$ for the lengths of the cyclic elementary divisors of $C$, appending zeros. By [the division-field calculation](../notes/2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md), $a_1=n$.

Use precisely the four auxiliary-prime requirements at depth $h=n$ of [the horizontal Weil-pairing formula](../notes/2026-12-08-the-horizontal-weil-pairing-of-the-two-rational-points-and-the-order-of-the-actual-split-prime-symbol.md). In particular $q=\mathfrak l\bar{\mathfrak l}$ splits completely in $V$. Let $b_q$ be the indicated exponent of the Weil pairing and $d_q$ the exponent of the actual residue of the integral toric table. Denote by $\mathscr P_n$ the primes satisfying those requirements and $p\nmid b_q$. Keep the prescribed marking at $\mathfrak l$.

For **each** $q\in\mathscr P_n$ and either of its two primes $\mathfrak l$,
$$
 C(\{\mathfrak l\})\ \simeq\ \bigoplus_{i\ge2}\mathcal O/p^{a_i},
 \qquad \operatorname{Fitt}^0_S C(\{\mathfrak l\})
                 =\operatorname{Fitt}^1_S C .                     \tag{1}
$$
For each fixed $p$ and all sufficiently large $n$ this yields, on the same prime and in the actual residue normalization,
$$
           \operatorname{Fitt}^0_S C(\{\mathfrak l\})=(p^{m_p}d_q^2).
                                                                    \tag{2}
$$
Here $m_p$ is the local Mordell–Weil index of the division-field calculation. For the two primes together the optimal value is also attained while preserving all the markings:
$$
 \min_{q\in\mathscr P_n}\operatorname{length}_{\mathcal O}
                 C(\{\mathfrak l,\bar{\mathfrak l}\})
               =\sum_{i\ge3}a_i .                                 \tag{3}
$$
A positive-density subset of $\mathscr P_n$ attains (3) for each fixed $p,n$.

## A free summand from the strict Mordell–Weil vector

The class of a prime $w$ of $V$ over $\mathfrak l$ has an image $x_w$ in $C$. Every prime over $\mathfrak l$ gives a unit multiple of $x_w$, as $G$ permutes them and acts through $\psi$. The class-group localization sequence and right exactness of tensor product give $C(\{\mathfrak l\})=C/Sx_w$. For the other prime, one may take $cw$, where $c$ is complex conjugation. It acts semilinearly on $C$ since $\psi(cgc^{-1})=\overline{\psi(g)}$.

Choose the real local logarithm coordinates $u_P,u_Q\in\mathbf Z_p$ of the global derivative, and put
$$
 m_p=\min(v_pu_P,v_pu_Q),\qquad
 e^*=(u_QP-u_PQ)/p^{m_p}.
$$
A unit change of the common logarithm scale leaves its primitive line unchanged. This vector in the completed Mordell–Weil group localizes to zero and generates a primitive strict line. Its reduction modulo $p^n$ thus defines the $S$-linear functional on $C$ in the class-field isomorphism (4) of the division-field calculation. The value on $x_w$ is its Kummer cocycle on Frobenius at $w$. With $w_{\mathfrak l}(P),w_{\mathfrak l}(Q)\in S$ the coordinates in the marked Tate basis, it equals
$$
       p^{-m_p}u_Q\,w_{\mathfrak l}(P)
             -p^{-m_p}u_P\,w_{\mathfrak l}(Q).
$$
The primitivity of $b_q$ says exactly that the two Kummer coordinates are linearly independent over $\mathbf F_p$ after reduction to $\mathbf F_{p^2}$. This follows from the nondegenerate alternating Weil form on the two-dimensional rational residue representation, as in (1) and (4) of the horizontal formula. The two coefficients displayed above are rational $p$-adic integers and at least one is a unit. Therefore the functional sends $x_w$ to a unit. It splits off $Sx_w$ from $C$, giving (1). Conjugation preserves the primitive Weil condition.

If the usual primary group is finite, the first higher ideal in (1) is $(p^{m_p+v_p\#\Sha(E/\mathbf Q)[p^\infty]})$ at sufficiently large $n$. Put $s_p=v_p\#\Sha(E/\mathbf Q)[p^\infty]$ in this case. Equations (5), (7), (9), and (10) of the horizontal formula use the first Fitting equality for the original Robert system, two independent marked auxiliary rows, and the strict-to-usual comparison. They give the actual scalar $C_p$ with $v_p C_p=(m_p+s_p)-m_p=s_p$. Its equation (2) reads $d_q^2\equiv C_p b_q^2\pmod {p^{n-b(p)}}$ on the negative $\chi_{-8}$ ray. At every such marked prime with $n>b(p)+s_p$, these two statements give $2v_p(d_q)=v_p\#\Sha(E/\mathbf Q)[p^\infty]$ once $n$ exceeds a bound depending only on $p$. If the primary group is infinite, the first higher ideal in (1) vanishes for every $n$, and the finite symbol theorem used in the horizontal formula gives $d_q^2=0$ modulo $p^n$. Both cases give (2); this equality of ideals is independent of the Tate and root-of-unity bases.

## Simultaneous choice of the two prime classes and the Weil marking

The map $\mathrm{Cl}(V)\to C$ is surjective even on additive groups. Indeed the image of $\mathbf Z[G]\to S$ contains a tame scalar generating the unramified quadratic coefficient ring modulo $p$, hence all of $S$ by lifting or Nakayama. Global class field theory makes $C$ the whole Galois group over $V$ of a quotient $H/V$ of the Hilbert $p$-class field. The kernel is stable under $G$ and $c$, so $H/\mathbf Q$ is Galois. Let $W=V(p^{-n}P,p^{-n}Q)$ and $L=HW$. Both $H/V$ and $W/V$ are abelian of exponent dividing $p^n$, and
$$
 M=\operatorname{Gal}(L/V)\longrightarrow C,\qquad
 M\longrightarrow \operatorname{Gal}(W/V)=S^2                      \tag{4}
$$
are surjections. The equality for the joint Kummer extension is proved by the residual independence of $P,Q$, full tame inertia and Nakayama in [the global derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). The combined map injects $M$ into $C\oplus S^2$. Conjugation by $G$ on both factors is scalar $\psi$, giving $M$ its $S$-module structure. Surjectivity in (4) is all that is needed about the intersection $H\cap W$.

The involution $c$ on these three $S$-modules is semilinear. Since $2$ and $\delta$ are units, any such module is the scalar extension to $S$ of its $c$-fixed $\mathbf Z/p^n$-module: write $z=(z+cz)/2+\delta(z-cz)/(2\delta)$. The two maps of fixed modules in (4) are onto by averaging. Since $P,Q$ are rational, conjugation on the Kummer pair is coefficient conjugation times the same norm-one scalar in both coordinates. One can choose a common $c$-fixed basis of the rank-one coefficient line by the same descent; the determinant-unit condition is unchanged.

Choose a Smith basis on the fixed module of $C$, and write $t$ for its number of nonzero summands. In the fixed module of $M$ choose two elements $x,y$ as follows. When $t\ge2$, the reductions of their images in the first two Smith coordinates of $C$ shall have nonzero determinant. If $t=1$, require that the first coordinate of $x$ be nonzero modulo $p$. Also require the determinant of the two reduced images in the two fixed Kummer coordinates to be nonzero. Each requirement defines a nonzero polynomial on the pair of vectors in $(M^c/p)^2$, since each of the two fixed-module maps is surjective. Their product is nonzero even when the maps satisfy joint linear dependencies. It has total degree at most four. Over $\mathbf F_p$, with $p>5$, such a polynomial is nonzero at some pair (apply the usual one-variable root bound in each variable). Lift that pair to the fixed module and take $\sigma=x+\delta y\in M$.

The Kummer coordinates of $\sigma$ are now independent over $\mathbf F_p$ modulo $p$. The two elements of $C$ obtained from $\sigma,c\sigma$ generate the same submodule as the projections of $x,y$. When $t\ge2$ these project onto the first two elementary-divisor summands by Nakayama, so the quotient has length at most $\sum_{i\ge3}a_i$. Any submodule generated by two elements has length at most $a_1+a_2$. Indeed at each $j$ its number of summands of length at least $j$ is the residue dimension of $p^{j-1}$ times its $p^j$-torsion, bounded by two and by the corresponding dimension for $C$. Summing these bounds proves the reverse inequality. When $t=1$ the chosen elements generate all of $C$. This proves the algebraic optimum in (3).

For realization by the specified rational auxiliary primes, let $\mathcal A$ be a finite abelian extension of $K$ containing $V$, the requisite higher torsion level and the fixed old ray fields used in the horizontal formula. Enlarge it to include $\mu_{p^n}$. Its Kummer extension $\mathcal B=\mathcal A(p^{1/p^n})$ supplies the optional radical splitting used in the four simultaneous requirements. Take the finite fields stable under $c$. Then $L\cap\mathcal B=V$. To see this, the Galois group of the intersection over $V$ is a quotient of $M$ on which tame inertia acts by the faithful scalar. On the other side its image from $\operatorname{Gal}(\mathcal B/\mathcal A)$ has cyclotomic conjugation action, and the quotient from $\operatorname{Gal}(\mathcal A/V)$ has trivial action, since $\mathcal A/K$ is abelian. An element of the norm-one tame subgroup on which $\psi-1$ is invertible acts trivially on both of these successive groups. It cannot have a nonzero such subquotient of $M$. This proves the disjointness, including if the radical field is unnecessary.

The compatible Frobenius on $\mathcal B$ in the horizontal formula is the identity on $V$. Combine it with $\sigma$ on $L$ by disjointness and apply Chebotarev to the resulting finite Galois extension of $\mathbf Q$. Its chosen Frobenius restricts to the identity on $K$ and on $V$. A choice of a prime above $q$ gives the specified representative at $\mathfrak l$, and complex conjugation gives the representative at $\bar{\mathfrak l}$. This gives the positive-density assertion and proves (3).

Thus (2) identifies a global class-group ideal and the original tame measurement at the same primes; (3) gives the least length after inverting the entire rational prime. By the division-field calculation the existence of $n$ and $q\in\mathscr P_n$ for which this latter length is $<n$ is equivalent to finiteness for the specified study prime. Providing that strict inequality for infinitely many study primes is still open.
