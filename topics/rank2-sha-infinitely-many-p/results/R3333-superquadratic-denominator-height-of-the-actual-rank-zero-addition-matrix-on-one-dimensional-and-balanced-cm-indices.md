# R3333 — Superquadratic denominator height of the actual rank-zero addition matrix on one-dimensional and balanced CM indices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-superquadratic-denominator-height-of-the-actual-rank-zero-addition-matrix-on-one-dimensional-and-balanced-cm-indices.md)。以下保留全部证明正文。

# Superquadratic denominator height of the actual rank-zero addition matrix on one-dimensional and balanced CM indices

**已证明。**

Let $E:y^2=x^3+225$, $\mathcal O=\mathbf Z[\omega]$, and fix a nontorsion $P\in E(\mathbf Q)$. Transport once to $E$ the actual addition kernel of [the moving rank-zero product](../notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md). Denote it by $\mathcal K$. On the common old lattice its formula is
$$
 \mathcal K(D)=C\,
  \frac{4\rho(2)U(D)-2U([2]D)}
       {(4\rho(2)-2)U(0)},\qquad C\ne0,\quad
 U=G_{810000}^{[45]} .
                                                               \tag{1}
$$
This is a fixed algebraic rational function on $E$ over a fixed number field. Its normalization uses the invariant differential. The fixed transport changes its residues by one fixed nonzero algebraic factor. In particular $\mathcal K(-D)=\mathcal K(D)$ and $\mathcal K(0)=C\ne0$.

For $B\ge2$ set
$$
 \mathcal A_B=\{i+j\omega:0\le i<2B,\ 0\le j<\lfloor B/2\rfloor\},
 \qquad m_B=2B\lfloor B/2\rfloor ,
$$
and form the single full square matrix
$$
              \mathcal M_B=
       \bigl(\mathcal K([a-b]P)\bigr)_{a,b\in\mathcal A_B}.             \tag{2}
$$
Every entry is finite since the nonzero multiples of $P$ are nontorsion. All the indices have norm $O(m_B)$.

There is a fixed finite Galois extension $F/\mathbf Q$ containing the entries, the CM action, and $E[90]$. Write $h$ for absolute logarithmic Weil height and $d=[F:\mathbf Q]$.

**Theorem.** For every $\epsilon>0$ and all sufficiently large $B$,
$$
 \det\mathcal M_B\ne0,\qquad
 m_B^{5/2-\epsilon}\ll_{E,P,\mathcal K,\epsilon}
                 h(\det\mathcal M_B)\ll_{E,P,\mathcal K}m_B^3 .
                                                                    \tag{3}
$$
The lower bound comes entirely from actual denominator valuations. It also holds, with a different fixed constant, for the rational number
$$
                         N_{F/\mathbf Q}(\det\mathcal M_B).           \tag{4}
$$
Thus passing to rational restriction of scalars preserves this obstruction to a quadratic height estimate.

For comparison, the one-dimensional matrices of even size $m=2k$,
$$
                 \mathcal T_m=
                   \bigl(\mathcal K([i-j]P)\bigr)_{0\le i,j<m},
$$
satisfy, for all sufficiently large $m$,
$$
       \det\mathcal T_m\ne0,\qquad
       h(\det\mathcal T_m)\gg_{\epsilon}m^{3-\epsilon},
       \qquad h(\det\mathcal T_m)\ll m^4 .                            \tag{5}
$$
Their norms to $\mathbf Q$ retain the lower bound as well.

## The primitive denominator mass being used

For a nonzero ideal $\mathfrak a\subset\mathcal O$, let $\mathfrak D_{\mathfrak a}$ be the full-multiplicity primitive part of the square-root denominator of $x([\alpha]P)$ for a generator $\alpha$ of $\mathfrak a$. A prime $w$ of good reduction occurs precisely when
$$
                    \operatorname{Ann}_{\mathcal O}(\bar P)
                                      =\mathfrak a.                 \tag{6}
$$
Its multiplicity is $v_w(t([\alpha]P))$, where $t=-x/y$. Define
$$
 b^*(\mathfrak a)=\frac1d\log N_{F/\mathbf Q}\mathfrak D_{\mathfrak a},
 \qquad
 \Phi_K(\mathfrak a)
       =N\mathfrak a\prod_{\mathfrak l\mid\mathfrak a}
                                       (1-(N\mathfrak l)^{-1}).
$$
Marco Streng, [*Divisibility sequences for elliptic curves with complex multiplication*](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf), Algebra & Number Theory 2 (2008), 183–208, equation (4.4) on page 206, gives
$$
           b^*(\mathfrak a)
                =\widehat h(P)\Phi_K(\mathfrak a)
                              +O_\epsilon((N\mathfrak a)^\epsilon).
                                                                    \tag{7}
$$
Here his squared ideal norm is our $N\mathfrak a$, and $\mathcal O$ is maximal, so all its nonzero ideals are invertible. The estimate includes the complete primitive multiplicities. Its input is the denominator estimate in his Theorem 3.21 and ideal Möbius inversion. It uses the accepted elliptic logarithm bounds of S. David, *Minorations de formes linéaires de logarithmes elliptiques*, Mémoires SMF 62 (1995), Theorem 2.1.

In particular, for every fixed $\epsilon>0$,
$$
                         b^*((90k))\gg_\epsilon k^{2-\epsilon}.
                                                                    \tag{8}
$$
Indeed $\Phi_K(\mathfrak a)\gg_\eta (N\mathfrak a)^{1-\eta}$ follows by applying $(1-(N\mathfrak l)^{-1})\ge (N\mathfrak l)^{-\eta}$ at sufficiently large prime ideals, absorbing the finite remaining product in the constant. Choose $\eta$ and the error exponent in (7) smaller than required in (8). Removing a fixed finite set of good primes does not affect (8) for large $k$, since each such prime has a single fixed ideal (6). Bad primes can also be omitted in (7), with an $O(\log N\mathfrak a)$ error by the formal group estimate. We will use (8) after these fixed omissions.

## The two actual pole types

At a primitive point of exact CM annihilator $(90)$, the $U(D)$ term in (1) is regular. The other term has residue $-\rho(t)$ times the fixed factor $C/((4\rho(2)-2)U(0))$, since the pullback by $[2]$ divides a simple-pole residue by $2$. This is nonzero.

At a point of exact annihilator $(45)$, both terms have a pole. Their combined residue before the fixed factor equals
$$
                    4\rho(2)\rho(t)-\rho(2t)
                                  =3\rho(2)\rho(t)\ne0.              \tag{9}
$$
All poles of $\mathcal K$ are killed by $90$. Choose a fixed finite set $\Sigma$ of rational primes containing the bad reduction, ramification, $2,3,5$, the residue constants, and the finitely many denominators needed for these rational functions on the integral curve. Outside $\Sigma$ both displayed pole types have unit residue. The function is integral off its polar divisor, including at $0$.

Let $w$ outside $\Sigma$ satisfy (6) for $\mathfrak a=(90k)$, and put
$$
                           e_w=v_w(t([90k]P))>0 .
$$
The reduction $R=[k]\bar P$ has exact annihilator $(90)$. Because $F$ contains $E[90]$ and $90$ is a unit at $w$, lift $R$ uniquely to a point of $E[90](F_w)$. The formal distance of $[k]P$ to that point has valuation $e_w$. The distance of $[2k]P$ to $[2]R$ has the same valuation. The unit residues just proved give
$$
             v_w(\mathcal K([k]P))
                 =v_w(\mathcal K([2k]P))=-e_w.                      \tag{10}
$$
Evenness gives the same values and leading coefficients at negative multiples. For any $\beta\in\mathcal O$, a pole of $\mathcal K([\beta]P)$ in reduction requires $[90\beta]\bar P=0$. By (6), this implies $\beta\in(k)$.

## Full determinant valuations on a balanced set

Fix an integer
$$
                              2B/3<k\le B.                          \tag{11}
$$
For $a=i+j\omega$ and $b=i'+j'\omega$ in $\mathcal A_B$, the condition $a-b\in(k)$ forces $j=j'$, since $|j-j'|<k$. It then forces $i\equiv i'\pmod k$.

Partition the indices by $j$ and $i\bmod k$. Every resulting part has two or three elements. This follows from $2\le2B/k<3$. Its successive indices differ by $k$. Within each part the off-diagonal entries have the two pole types in (10), and all entries between different parts are integral.

Multiply the full matrix by $t([90k]P)$ and reduce modulo $w$. The diagonal and all entries between different parts vanish. Each two-element part gives a block
$$
                 \begin{pmatrix}0&A\\A&0\end{pmatrix},
                   \qquad \det=-A^2\ne0 .
$$
Each three-element part gives a block
$$
                 \begin{pmatrix}0&A&B'\\A&0&A\\B'&A&0\end{pmatrix},
                   \qquad \det=2A^2B'\ne0 .
$$
Both $A$ and $B'$ are units by (10), and the residue characteristic is different from $2$. Consequently the *entire* reduced block matrix is nonsingular. We have proved the exact valuation
$$
                  v_w(\det\mathcal M_B)=-m_Be_w                   \tag{12}
$$
at every primitive prime for every $k$ in (11). No residual subminor has been left uncontrolled.

Different $k$ give disjoint primitive supports, because a reduction has a single annihilator ideal. Summing (12) over these primes yields
$$
 h(\det\mathcal M_B)
       \ \ge\ m_B\sum_{2B/3<k\le B} b^*((90k))
       \ \gg_\epsilon\ m_B B^{3-\epsilon}.                          \tag{13}
$$
There are $\gg B$ integers in (11), and $m_B\asymp B^2$. Replacing $\epsilon$ by a smaller fixed exponent proves the lower bound of (3). The same calculation gives a pole for every sufficiently large $B$, so the determinant is nonzero.

For the upper bound, functoriality of height for the fixed rational function gives
$$
                h(\mathcal K([a-b]P))
                       \ll 1+\widehat h([a-b]P)\ll B^2\ll m_B .
$$
At a nonarchimedean place the determinant bound uses the sum of the row maxima of the positive logarithms. At an archimedean place the same bound costs at most $\log(m_B!)$. Summing gives
$$
        h(\det\mathcal M_B)
              \le\sum_{a,b\in\mathcal A_B}
                         h(\mathcal K([a-b]P))+\log(m_B!)
              \ll m_B^3 .
$$

## Rational norm and the one-dimensional case

The sets of places satisfying (6) with $\mathfrak a=(90k)$ are invariant under $\operatorname{Gal}(F/\mathbf Q)$. Indeed $P$ is rational and conjugation acts on the CM ring either trivially or by its quadratic involution, both of which preserve $(90k)$. Therefore if one place over a rational prime contributes to (12), all the places over that prime do. Every corresponding valuation is negative. Norming the determinant to $\mathbf Q$ cannot cancel any of these denominator factors. In particular
$$
 \frac1d h\!\left(N_{F/\mathbf Q}(\det\mathcal M_B)\right)
           \ge m_B\sum_{2B/3<k\le B}b^*((90k)),
$$
which proves (4). The determinant of the matrix obtained by restricting scalars from $F$ to $\mathbf Q$ equals this norm.

Finally take $m=2k$ and the indices $0,\ldots,2k-1$. At a primitive prime for $(90k)$, the only pole entries have $i-j=\pm k$. They form one permutation covering every row and column, with all other entries integral. The scaled reduction is a permutation matrix with unit entries. Thus
$$
                       v_w(\det\mathcal T_{2k})=-2ke_w.
$$
Equation (8) proves the lower estimate in (5). The same norm argument applies. The upper estimate follows from the fixed-function height bound $h(\mathcal K([i-j]P))\ll1+(i-j)^2$ and the determinant inequality.

These estimates concern the displayed unmodified matrices and their rational restrictions of scalars. They leave open a different construction with an exact cancellation of denominators. In particular the [old additive determinant quotients](../notes/2026-12-14-the-old-additive-components-of-the-actual-moving-cm-product-cancel-every-pairwise-pole-in-a-full-determinant-quotient.md) compare separate character components and keep track of that cancellation. The estimates above prevent assigning a quadratic height to the full addition kernel merely from balancing the CM indices. No assertion on infinitely many usual primary parts is obtained here.
