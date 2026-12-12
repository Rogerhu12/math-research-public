# R2744 — Twice the single Steinberg congruence depth is supported on actual high-conductor CM point constituents

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-twice-the-single-steinberg-congruence-depth-is-supported-on-actual-high-conductor-cm-point-constituents.md)。以下保留全部证明正文。

# Twice the single Steinberg congruence depth is supported on actual high-conductor CM point constituents

Let $K=\mathbf Q(\lambda)$ with $\lambda=\sqrt{-3}$ and keep the original curves $A,B,C$, the old $B$ Hecke system, and the switched Jacobians $J_q$ with the fixed other CM field $F$ and ring class fields $H_n=H_{c_0r^n}(F)$ of [the high-conductor CM difference theorem](../notes/2026-12-12-high-relative-conductor-nontorsion-cm-differences-on-classical-factors-congruent-to-the-old-companion.md). Let $p$ be sufficiently large, $2k=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$, and take $h\ge1$ with $p^{2h}>k+1$. There are positive-density auxiliary primes $q$ with the following conclusions.

1. On each classical characteristic-zero $q$-new Hecke system the normalized depth of congruence to $B$ away from the level is at most $h$.
2. For every sufficiently large even $n$ and every $t\le n-6\log_r q-2\log_r\log(2q)-O(1)$, an actual trace-zero CM difference over $H_n/H_t$ is supported on classical characteristic-zero constituents whose **sum** of normalized congruence depths, with their $p$-adic embedding multiplicities, is at least $2h$. In particular two classical eigencharacters counted over $\overline{\mathbf Q}_p$ occur with positive congruence depth in its rational Mordell–Weil support. They may be conjugate.
3. If the original usual primary group has finite order $p^{t_p}$, one can in addition use the actual *first angular moment* of the global CM point readings. For $2h>t_p/2$ its visible depth sum is at least $2h-t_p/2$ at a positive-density subset of the same marked $q$. In particular a single $\mathbf Q_p$-valued classical constituent cannot support this reading when $h>t_p/2$.

Here the visible system count is for genuine projections of global points, not the multiplicity of old vectors in a fixed classical representation.

## A norm-one Frobenius separates the two depths

Take $u=1+p^h\lambda$, and require trivial cubic action and
$$
                  \pi_B(q)\equiv -u/\bar u
                             \pmod{p^{2h+1}\mathcal O_K}.                 \tag{1}
$$
Both residual slots of $(1+\pi_B)/p^h$ are units (or the single unramified quadratic slot is a unit), since $1-u/\bar u=-2p^h\lambda/\bar u$. At the same time the norm of $-u/\bar u$ is one. Consequently
$$
          v_p(q+1+a_q(B))=2h,\qquad q\equiv1\bmod p^{2h+1}.              \tag{2}
$$
Require also $q$ split in $K$, inert in $F$, the fixed rational convolution augmentation a non-$p$th power, and the first original alternating obstruction invertible. This is the same higher-Cartan, fixed-field and commutator prescription as in the high-conductor CM difference theorem. The initial value on the higher abelian division field can be any lift with the given residual scalar $-1$; the independent alternating increments and the rational Kummer test persist for the lift in (1). In the finite-primary case one can require also a nonzero alternating entry on the two compact original directions: take that entry nonzero and the alternating Schur complement invertible, which belongs to the same full governing distribution.

Use the angular quotient of order $m=p^{2h}$. The genuine graph gradient $da$ for $a=(f,-f)$ is harmonic modulo $m$ by (2), and is an old $B$ Hecke eigencharacter there. The connected torus now also takes logarithms to $\mathbf Z/m$ with full exponent because of the separate norm-one prescription. The full residual table has first nonzero augmentation degree $k<m-1$ on the chosen direction. Thus its unit geometric convolution is nonconstant already modulo $p$ as a raw function of the split label $g$. Realize two labels with different residues inside the same radius-$t$ cylinder of the common outer orbit. The resulting true difference $Y$ has trace zero to $H_t$ and its connected torus reading at $da$ has valuation zero in $\mathbf Z/p^{2h}$ on a suitable integer coordinate of the old cubic weights. We may use that integer coordinate as our global point $Y$. If preprojected at the old Hecke maximal ideal this point is nontorsion by the high-conductor CM difference theorem; the same proof works with (1) since the properties used there are invertibility, the new angular depth, and (2).

## A local cap on every characteristic-zero branch

Use the spherical Hecke operators $T_\ell$ away from the finite old level, $p$ and $q$. For a $p$-adic orbit of classical cuspidal eigensystems occurring on $J_q$ write $E_i$ for the completion of its Hecke eigenvalue field and put
$$
             d_i=\min_{\ell} v_p\big(a_\ell(i)-a_\ell(B)\big),
                         \qquad v_p(p)=1 .                               \tag{3}
$$
The value is zero for incongruent systems. The minimum is attained by discreteness and strong multiplicity one, since a characteristic-zero system on this compact switched curve is Steinberg at $q$ with the maximal ramified level, whereas $B$ is unramified. The local sign of its Steinberg unramified twist is $\pm1$ because the fixed level and data are projective with trivial central character.

If $d_i>h$, take $j=e_i d_i>e_i h$ where $e_i$ is the ramification index of $E_i$. The traces of the two representations agree modulo $\varpi_i^j$ on all Frobenii away from the excluded set, hence on the Galois group by continuity and Chebotarev. The residual representation of $B$ is absolutely irreducible and determines both residual reductions. Trace equality lifts to an isomorphism of the two stable lattice representations modulo $\varpi_i^j$. One elementary justification is to take four group elements whose residual matrix images on $B$ span the full matrix algebra (absolute irreducibility). Their trace-pairing matrix is invertible. The same is true on the other lattice, and the trace coordinates of their products and of any group element agree. They define an isomorphism of the two full matrix algebras carrying the representations to one another. Over the local coefficient quotient a matrix-algebra automorphism is inner, as is seen by transporting matrix units and choosing a generator of the image of the first diagonal idempotent. This proves the lattice assertion.

A characteristic-zero Steinberg lattice at $q$ has a saturated special line and a free rank-one unramified quotient with arithmetic Frobenius its sign. Intersecting the special line with any stable lattice and taking its torsion-free quotient proves the same rank-one-quotient statement after reducing the lattice. The sign must be $-1$, since both old residual Frobenius eigenvalues are $-1$ and $p>3$. A primitive linear quotient $l$ on the old lattice modulo $\varpi_i^j$ would therefore satisfy $l(\pi_B(q)+1)=0$. But $\pi_B(q)+1=p^h U$ with $U$ an invertible endomorphism of the whole old lattice, by (1). Since $j>e_i h$, this forces every coefficient of $l$ to be a nonunit, a contradiction. Thus
$$
                                      d_i\le h .                          \tag{4}
$$
In particular the graph length $2h$ does not come from one classical system of normalized depth $2h$. The exclusion $q\not\equiv1\bmod p$ in standard admissible-prime explicit reciprocity is material here; see, for example, [Sweeting, Definition 4.6.2 in the geometric level-raising treatment](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/7/2334/files/2026/06/kolyvagin-conj.pdf#page=39) for the unique-line hypothesis. The elementary cap uses no extension of that reciprocity theorem to a scalar prime.

## An annihilator estimate on the actual point

Let $Y$ be any one of the trace-zero global point combinations above whose $da$ reading is of valuation $b<2h$ on an integer coordinate. Write $\mathcal I(Y)$ for the $p$-adic classical systems on which $e_{\mathfrak m}Y$ has nonzero projection after tensoring Mordell–Weil with $\mathbf Q_p$. The localization may be formed using just the good Hecke operators. The projected point lies in the completed connected-local global point group, and the character $da\bmod p^{2h}$ is in this old summand by equivariance and its eigenvalues. Therefore its reading on the projected point has the same valuation.

For each $i\in\mathcal I(Y)$ choose a prime $\ell_i$ attaining (3), and take the monic minimal polynomial $P_i$ of $a_{\ell_i}(i)$ over $\mathbf Q_p$. It has coefficients in $\mathbf Z_p$. The operator
$$
                                U_Y=\prod_{i\in\mathcal I(Y)}P_i(T_{\ell_i})
$$
annihilates the projected point rationally, hence in the completed Mordell–Weil lattice, which is torsion-free on this summand by the previous theorem. The good Hecke operators preserve the connected-local subgroup; applying the $da$ reading to the annihilated point gives
$$
  2h-b\ \le\ \sum_{i\in\mathcal I(Y)}v_p(P_i(a_{\ell_i}(B)))
       \ =\ \sum_{i\in\mathcal I(Y)}
             [\,\mathbf Q_p(a_{\ell_i}(i)):\mathbf Q_p\,]\,d_i
       \ \le\ \sum_{i\in\mathcal I(Y)}[E_i:\mathbf Q_p]\,d_i .          \tag{5}
$$
For the middle equality all local conjugates of the difference with the rational old eigenvalue have the same valuation. This argument uses a possibly different good prime for each system; it requires no generic primitive generator of the Hecke algebra or normality of its integral order. Repeated old-level copies of a system do not change its factor. The unit reading of the difference constructed above gives $b=0$, proving the second assertion using (4). For a fixed $q$ one may discard systems with bounded relative $r$-conductor support when $t$ tends to infinity; there are finitely many systems, and these differences have zero trace to $H_t$.

For the last assertion write $P(g)$ for the actual old-weighted point combination in the geometric convolution. Choose a single radius-$t$ cylinder and realize every local label separately at exact even level $n$ in this cylinder. Keeping a common reference label $g_0$, form the point
$$
             Y^{(1)}=\sum_{g\in\mathbf F_q^\times}\widetilde L(g)
                                     \big(P(g)-P(g_0)\big)
$$
with any integer lifts of the depth-$2h$ angular logarithm $L(g)$. Each difference has zero trace to $H_t$ by the common cylinder, so this does also. The sum of the weights is zero modulo $m$ since $p$ is odd, and its $da$ reading modulo $m$ is exactly the linear coefficient of the geometric convolution. This coefficient has the same truncated valuation as the first true Brandt coefficient because the kernel augmentation is a unit and the table augmentation vanishes. The actual alternating Pfaffian on the compact original plane, with the chosen nonzero residual entry, gives valuation $t_p/2$ when $2h>t_p/2$, by the bounded table and marked frequency theorem. Both slots are covered by the conjugation rule, and a suitable integer coordinate attains that valuation. Substitution in (5) proves the final assertion. The construction supplies multiple genuinely visible congruent eigencharacters, while an upper bound on the extra usual Selmer directions of the fixed original curve still requires more information.
