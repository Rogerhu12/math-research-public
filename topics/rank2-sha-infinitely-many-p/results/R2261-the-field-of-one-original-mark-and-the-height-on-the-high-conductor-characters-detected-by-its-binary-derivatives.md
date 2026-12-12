# R2261 — The field of one original mark and the height on the high-conductor characters detected by its binary derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-field-of-one-original-mark-and-the-height-on-the-high-conductor-characters-detected-by-its-binary-derivatives.md)。以下保留全部证明正文。

# The field of one original mark and the height on the high-conductor characters detected by its binary derivatives

Let $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$. Fix a sufficiently large study prime $p$ split in $F$ and the CM field. Use a joint binary-moment and full-spectrum Heegner field $D/F$ with $G=\langle\sigma,\tau\rangle=C_{p^B}^2$, $q=p^B$, and the bounded-error point-index estimate. Put $\delta=\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]$, $r=\delta+1$, $w=\tfrac12\ell(\Sha[p^\infty]/\Sha[p^\infty]_{\rm div})$, and $B=b+w+\lfloor\log_p r\rfloor$. The constants in this note may depend on $p$ and the curve data. Take $b$ sufficiently large. All statements apply to actual representatives in the rational orbit of the constructed point $P$.

A primitive mark $y$ in the original positive divisible finite Selmer packet has a Newton representative $D_yP/p^w$, where
$$
 D_y(x,z)=\sum_{i+j=r}u_{ij}\binom xi\binom zj,\qquad 0\le x,z<q.
$$
Choose integer lifts of its coefficient vector, with some $u_{ij}$ a $p$-unit. Write $Q=AP/n$ in the rational point space for any integral representative of the same restricted Kummer class in that orbit, where $A\in\mathbf Z[G]$, $n=p^cn'$, $p\nmid n'$ and $c\ge w$. Write $K_Q=\{g:gQ-Q\text{ is torsion}\}$. The [integral orbit-coefficient estimate](../notes/2026-12-12-the-orbit-coefficients-of-every-primitive-original-mark-have-full-sized-support-and-large-energy-near-the-top-conductor.md) gives, with $I$ the augmentation ideal of $\mathbf Z_p[G]$,
$$
     (A-n'p^{c-w}D_y)I^r\subset p^{b+c-C_p}\mathbf Z_p[G].
                                                                  \tag{1}
$$
Increase its constant to $C_p\ge w$ if necessary. Set $k=b+w-C_p>0$, so $k\le b,B$. In particular the constraints below depend only on the mark modulo its specified precision.

## One marked point can require both full group directions

Form the $r$ by $2$ matrix $C_y$ with rows $(u_{i+1,j},u_{i,j+1})$ for $i+j=r-1$. Then
$$
       K_Q\subseteq\{\,\sigma^a\tau^d:C_y(a,d)^{\rm t}=0
                                   \bmod p^k\,\}.                  \tag{2}
$$
The first Smith factor of $C_y$ is a $p$-unit. If the $p$-valuation of its second Smith factor is $s$, with $s=\infty$ for rank one, the orbit size of $Q$ modulo torsion is at least
$$
                    p^{\,k+(k-s)_+}.                               \tag{3}
$$
The degree of $F(Q)/F$ is at least as large. When the residual matrix has rank two, this gives $p^{2B-O_p(1)}$ for a *single* mark and for every one of its integral representatives on this rational orbit. In this case every primitive cyclic direction in $G$ acts on $Q$ modulo torsion with order at least $p^k$. If the matrix has residual rank one, at most one projective direction modulo $p$ can fail the same order test.

Here are the finite differences giving (2). Regard the coefficient functions as cyclic arrays with forward translations. Reversing the orientation of both group-ring coordinates changes the common signs and has no effect on any kernel. On the integers, every $r$-fold finite difference of $D_y$ is a constant, and it defines a symmetric $r$-linear tensor $T_y$ on $\mathbf Z^2$. Its value on $i$ copies of $e_1$ and $j$ copies of $e_2$ is $u_{ij}$ when $i+j=r$. This follows by the unit difference of a binomial coefficient and by taking the top homogeneous term over $\mathbf Q$ for arbitrary integral steps. The same assertion holds modulo $p^k$ on the cyclic array. Indeed $\binom{x+q}{i}-\binom xi$ is a sum of terms containing $\binom qh$ for $1\le h\le i$, and $v_p\binom qh\ge B-\lfloor\log_p r\rfloor\ge k$ for $q>r$. This argument works also for negative integer coordinates.

The rational annihilator of $P$ in $\mathbf Q[G]$ is the line spanned by $N_G=\sum_g g$ since its orbit has zero trace and every nontrivial character is present. If a product $V$ of one or more group differences kills $Q$ in the rational point space, then $VA$ is in this annihilator and has augmentation zero. Hence $VA=0$ in $\mathbf Q[G]$. In particular $(g-1)A=0$ for $g\in K_Q$. Multiply by $i$ horizontal and $j$ vertical unit differences with $i+j=r-1$, and apply (1). Cancelling $n'p^{c-w}$ yields $a u_{i+1,j}+d u_{i,j+1}=0\bmod p^k$ for $g=\sigma^a\tau^d$. Taking the size of the image of the indicated matrix modulo $p^k$ proves (3).

The exceptional primitive projective marks have a simple description for $r\ge2$. They are precisely the points of the rational normal curve
$$
                [\alpha^r:\alpha^{r-1}\beta:\cdots:\beta^r]
                       \quad\text{over }\mathbf F_p                \tag{4}
$$
in the indicated ordering of the $r+1$ coordinates. In fact the successive pairs of coefficients must all lie in a common line. If both line coordinates are nonzero, this forces a geometric progression. The two coordinate lines give the endpoints. No factorials enter this criterion. The packet contains every residual coefficient vector by the [binary moment theorem](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md). For example its two endpoint coordinate vectors summed give a one-mark instance of the rank-two case. Even for a mark on (4), (3) retains the information in higher $p$-adic minors.

## Simultaneous conductor depths and a bound on the number of active rational orbits

Suppose $v_1,\ldots,v_m$ are primitive integral vectors, $1\le m\le r$. Let $g_i$ be their elements of $G$ and let $t_i\ge0$. Complete the list by $r-m$ integral unit coordinate vectors. If
$$
             \sum_{i=1}^m t_i+v_p\big(T_y(v_1,\ldots,v_r)\big)<k,
                                                                  \tag{5}
$$
some actual character in the rational support of $Q$ satisfies
$$
                    \operatorname{ord}\chi(g_i)>p^{t_i}
                                    \quad (1\le i\le m).           \tag{6}
$$
Otherwise $\prod_{i\le m}(g_i^{p^{t_i}}-1)$ kills $Q$. The preceding augmentation argument kills $A$ by the same product. Apply (1) after multiplication by the remaining $r-m$ coordinate differences. Its constant finite difference modulo $p^k$ would force $p^{\sum t_i}T_y(v_1,\ldots,v_r)=0\bmod p^k$, contrary to (5).

There is also a bound right at level $k$. Regard the residual tensor as a linear functional on degree $r$ binary homogeneous polynomials. Let $h_y$ be the maximum over $0\le d\le r$ of the ranks of its pairings between degrees $d$ and $r-d$ by polynomial multiplication. At least $h_y$ distinct **rational** character orbits of order at least $p^k$ occur in $Q$. In fact if these orbits can be killed by $l$ differences $g_i-1$ in primitive directions, in the sense that every such orbit lies in the kernel of one difference, then $l\ge h_y$. Each individual orbit can be killed this way since a character on $C_q^2$ has a primitive vector in its kernel.

For the proof, there is at least one high orbit by (5), taking one long direction at $t=k-1$ with nonzero tensor contraction. If $1\le l\le r$, replace the first of the $l$ covering differences by $g_1^{p^{k-1}}-1$. The product still kills all high orbits, and kills all low ones too. Complete to $r$ factors arbitrarily with coordinate differences. As in (5) the nonzero homogeneous polynomial $v_1\cdots v_l$ modulo $p$ annihilates the residual pairing, meaning that $T_y$ kills its product with every form of degree $r-l$. For each $d\ge l$ multiplication by this nonzero polynomial embeds the forms of degree $d-l$ in the kernel of the degree-$d$ pairing. Its rank is at most $l$. For $d<l$ its rank is at most $d+1\le l$. The claim for $l>r$ is immediate. For a mark supported at the middle coordinate this shows $h_y=\lfloor r/2\rfloor+1$ by the consecutive unit antidiagonal of the middle pairing. For any basis of the full packet, the union of the high supports needs at least $r+1$ primitive covering directions. A nonzero polynomial of degree $l\le r$ cannot annihilate every degree-$r$ tensor in a basis, since its product with a monomial of degree $r-l$ is nonzero.

At intermediate depths one can also count without a tensor. Let $\mathcal A_{>t}$ denote all active rational orbits of $Q$ of order $>p^t$. Then
$$
                         |\mathcal A_{>t}|\ge b-2t.                \tag{7}
$$
The trace-zero finite mark injects into $H^1(G,L)$ for its saturated rational point lattice, as in the [single-orbit determinant bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md). More explicitly the invariant vector $Q/p^b$ modulo that lattice has order $p^b$, by primitive Kummer restriction and injectivity of restriction on the finite Selmer classes, and the rational space has no invariant vector. A group-ring multiplier killing $Q$ therefore has augmentation divisible by $p^b$, since $G$ acts trivially on that invariant class. The product of $\sum_{i=0}^{p^t-1}\sigma^i$ and $\sum_{i=0}^{p^t-1}\tau^i$ kills every nontrivial orbit of order at most $p^t$. For each remaining active rational orbit choose $g$ on which it has its full order $p^j$. Multiplication by $\Phi_{p^j}(g)$ kills it at augmentation cost $p$. The product kills $Q$ and has augmentation $p^{2t+|\mathcal A_{>t}|}$, as required.

## Actual canonical height on the detected characters

Suppose the directions $g_i$ in (5) generate the inertia groups $I_{l_i}$ of distinct tame conductor primes $l_i$ in the [conductor-height construction](../notes/2026-12-12-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md). Write $e_i=|I_{l_i}|$. Assume the reduction group at every place over each $l_i$ has order prime to $p$, as in that construction. For every rational character orbit $O$ let $Q_O$ denote its height-orthogonal projection. Then
$$
 \sum_{\substack{O:\operatorname{ord}\chi_O(g_i)>p^{t_i}\\
                              \text{for every }i}}
                   \widehat h(Q_O)
 \ \ge\ \frac{p^{2b}}{2^m}(1-p^{-1})^m
          \max\!\left\{\beta_{E,F},
                    \sum_{i=1}^m\frac{\log l_i}{e_i}-C_E\right\}, \tag{8}
$$
where $\beta_{E,F}>0$ bounds the canonical height of nontorsion points over $F^{\rm ab}$ from below. Such a constant is provided by [Baker and Silverman](https://arxiv.org/abs/math/0312393).

Indeed choose independent uniform $h_i\in I_{l_i}^{p^{t_i}}$ and put $Y=\prod_i(h_i-1)Q$. One character given by (6) is nontrivial on each subgroup. With probability at least $(1-1/p)^m$ it survives all the differences. On that event $Y=p^b Z$ for an integral nontorsion point $Z$, since $Q$ represents an invariant Kummer class. Each $h_i$ acts trivially on reduction at every place over $l_i$. Commuting the corresponding factor outside shows that $p^b Z$ reduces to zero there. The reduction group orders give the same for $Z$. The formal parameter and the fixed canonical-to-naive height comparison give $\widehat h(Z)\ge\sum_i(\log l_i)/e_i-C_E$. The nontorsion abelian height bound applies at the same time. Averaging $\widehat h(Y)$ gives exactly $2^m$ times the left side of (8), by orthogonality on each independent subgroup.

In particular a single mark off (4) has (8) separately for every primitive inertia, with $m=1$ and $t_1=k-1$. Its actual high-order characters at that very prime carry the indicated height, for every choice of representative and with arbitrary rational denominator. The restriction to the high characters follows from the integral marked derivative. The local height argument alone allows all nontrivial inertia characters.

## Cyclotomic norms and prime-to-$p$ saturation

There is a complementary per-orbit bound retaining the true archimedean weights of $P$. On an active rational orbit $O$ of order $p^j$ put $K_O=\mathbf Q(\zeta_{p^j})$, $d_O=[K_O:\mathbf Q]$, and $s_O=A(\chi)/n\in K_O^\times$ in a fixed embedding. Let $\mathfrak d_O$ be its integral denominator ideal away from $p$, of valuation $\max(0,-v_\lambda(s_O))$ at each $\lambda\nmid p$. Then
$$
    |N_{K_O/\mathbf Q}(s_O)|N\mathfrak d_O
                         \ \ge\ p^{d_O(b-C_p)-r}                   \tag{9}
$$
for all sufficiently large $b$, upon increasing the uniform $C_p$ in this inequality if needed.

To see this, use $v_p(p)=1$. For $z^q=1$, the sum $\sum_{a<q}\binom ai z^a$ has valuation at least $B-\lfloor\log_p(i+1)\rfloor-i/(p-1)$. At $z=1$ it is $\binom q{i+1}$. At $z\ne1$ take the coefficient of $U^i$ in $((1+U)^q-1)/(z-1+zU)$. Each numerator coefficient $\binom qh$ for $1\le h\le i$ pays valuation at least $B-\lfloor\log_p(i+1)\rfloor$, and the denominator costs at most $i\,v_p(z-1)\le i/(p-1)$. The empty numerator coefficient for $i=0$ gives zero. Multiplying the two axis estimates gives $v_p(D_y(\chi))\ge 2B-O_{p,r}(1)$. Evaluate (1) on the $r$-th power of a group difference along an axis on which $\chi$ has full order $p^j$. After division by $n$ the error in $s_O-D_y(\chi)/p^w$ has valuation at least $b-C_p-r/d_O$. The unique prime over $p$ in $K_O$ now contributes at least $d_O(b-C_p)-r$ to the valuation of the norm. Clearing exactly the negative valuations away from $p$ proves (9).

The prime-to-$p$ denominator in (9) is charged separately to that one cyclotomic part of the true point lattice. Let $L_\mathbf Z$ be the intersection of the rational orbit of $P$ with $E(D)/E(D)_{\rm tors}$ and put $J=[L_\mathbf Z:\mathbf Z[G]P]$. Then
$$
                       \prod_{O\ {\rm active}}N\mathfrak d_O
                                        \ \mid\ J_{p'}.             \tag{10}
$$
At each $\ell\ne p$ the ring $\mathbf Z_\ell[G]$ is the product of the full cyclotomic integer rings tensored with $\mathbf Z_\ell$, one per rational orbit. Indeed the group ring is finite étale and hence integrally closed in its rational algebra. Split its factors further over $\ell$. On each nontrivial local factor the base orbit, with $P$ as basis, is the integer ring. Its saturated point lattice is a fractional ideal containing that ring. Since $Q$ belongs to the lattice, the ideal also contains $s_O$ times the ring. The index of the sum of those two sublattices over the integer ring is exactly the local denominator norm. Taking the product over the disjoint local factors proves (10).

Write $w_\chi=\|e_\chi P\|^2$ for the positive weights in the complexified real Néron–Tate space with its extended Hermitian metric. Since $P$ has full nontrivial spectrum, every such weight is positive. The archimedean conjugates of $s_O$ are exactly the multipliers on the characters in $O$. The arithmetic-geometric mean inequality and (9) give
$$
 \widehat h(Q_O)\ \ge\
 d_O\,p^{2(b-C_p)-2r/d_O}
      \left(\prod_{\chi\in O}w_\chi\right)^{1/d_O}
                           (N\mathfrak d_O)^{-2/d_O}.              \tag{11}
$$
Thus an upper bound $H$ for the height of $Q$ requires a factor in $J_{p'}$ of size at least
$$
 \prod_{O\ {\rm active}}\max\!\left\{1,
   \left(\frac{d_O p^{2(b-C_p)-2r/d_O}
                    (\prod_{\chi\in O} w_\chi)^{1/d_O}}{H}
          \right)^{d_O/2}\right\}.
$$
By (7) there are at least $b-2t$ separately charged orbits above depth $t$, and the catalecticant ranks constrain how many occur at the top. Formula (8) gives a genuine high-conductor height bound even without estimates for these weights or indices. To deduce original finiteness, an upper estimate on the heights of the *marked* representatives on suitable layers, or arithmetic control of the cyclotomic weights together with the prime-to-$p$ index, is still required.
