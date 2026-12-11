# R2091 — The first ordinary logarithmic coefficient and nonvanishing after every finite difference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md)。以下保留全部证明正文。

# The first ordinary logarithmic coefficient and nonvanishing after every finite difference

Use the integer weights $w$, their evaluation $F(D(a,b))$, the two angular components $F_2,F_6$, and $\lambda=\sqrt{-3}$ of [the valuation strata](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md). We use the global norm-one numbers $Q_n$ of [the two differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). The following alternative requires no numerical computation of the common normalization:
$$
 \begin{array}{c|c|c|c}
       a_0 & b_0 & N(a_0) & N(b_0)\\ \hline
       12 & 23+4\lambda &144&577\\
       4\lambda&25+4\lambda&48&673
 \end{array}                                                     \tag{1}
$$
**At least one row has $w(a_0,b_0)\ne0$**. In particular $Q_{721}$ has nonzero valuation at one of the indicated prime elements. Keep any active row.

Let $p>721$ be a sufficiently large rational prime on the ray $p=\pi\bar\pi,\ \pi\equiv1\bmod720$. For the entire logarithmic series $H_p$, the classical $\mathcal H_d$, and $U=U_p$ of [the uniform weight-two projection](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md), we prove the following assertions.

1. The very first nonzero coefficient of $H_p$ occurs at $721$, at **every** such prime. The same holds for $\mathcal H_d$ at every sufficiently large positive multiple of six.
2. For each $k\ge0$, the series $U^k(U^2-1)H_p$ has nonzero coefficients at a set of positive density relative to the shifted prime conditions given below. In fact one may obtain arbitrarily many coefficients linearly independent over $\mathbf Q$. One can impose that all these indices vanish on the weight-two limit form $F_p$.
3. For each fixed $p,k$, the coefficient at $721$ of $U^k(U^2-1)\mathcal H_d$ is nonzero for all sufficiently large multiples $d$ of six.

These nonvanishing assertions are in characteristic zero. In particular the second does not provide the precision needed to pass to the ordinary limit.

## 1. The local four-dimensional space at five

We continue the proof of the valuation strata. Use the tensor product of the two unary degree-$90$ spaces. Keep the branch $\lambda\mid a$, so the input sectors at three are deep and shallow and the output sectors shallow and deep. In the notation there write $\alpha,\beta$ for the input characters and $\gamma,\nu$ for the output. For each allowed pair the summand $F_i$ is, up to a nonzero phase, the product of the two evaluations on the output unary lines and of matrix coefficients of the local two-slot operators. This follows from multiplicity one and the Chinese remainder decomposition of the finite Heisenberg operators. At two the single allowed output pair equals the input pair. The dyadic matrix coefficient is always nonzero: in the local tensor space the central character of that pair occurs just once and its line is preserved.

We first check parity at five. Inversion on the full degree-$90$ space is simultaneous reflection at three and five, with identity at two. Indeed these operations intertwine all Weyl pairs with the inversion of their labels and so agree up to scalar. The product of the two local reflections and the identity has trace two. Global inversion also has trace two, since the Weierstrass functions with only a pole at the origin of order at most $90$ have even and odd dimensions $46,44$ and the sigma power is even. Since $f_C$ is even globally and odd at three, it is odd at five. At five the common input character of $f_A,f_C$ thus has an odd line.

The unary torus $T_5$ has order six. Measure its characters relative to the common input character, denoting that one by $1$. The five distinct characters include three odd exponents (the three reflection-even lines) and two even exponents (the two reflection-odd lines). Hence the missing one is of order three. In the tensor product the central character of the input selects pairs with product $1$ in this relative notation. They are
$$
             (1,1),\quad (s,s),\quad (t,t^{-1}),\quad(t^{-1},t),
$$
where $s$ is quadratic and $t$ has order six. Write $v$ for a nonzero vector of the first line, $v_2$ for one of the second, and $v_{6,+},v_{6,-}$ for vectors of the last two lines. By (1) of the valuation strata the output needed for $F_2$ is $v_2$, and that for $F_6$ is one of $v_{6,\pm}$.

The norm-one quaternion group at five is
$$
 G=\{D(a,b):a,b\in\mathbf F_{25},\ N(a)+N(b)=1\}\simeq
                          {\rm SL}_2(\mathbf F_5).
$$
Here the quaternion algebra is split, with determinant the reduced norm. We may take inverses to change the pullback order into a representation. On the $25$-dimensional local tensor space this is a genuine action. In detail take the subgroup of old residues equal to the identity elsewhere. Its finite action is genuine by the common normalization in the valuation strata. It commutes with the Weyl operators at the other places, so acts only on the local tensor space. The central $-I$ acts as the product of the two reflections, without a scalar sign. Indeed the possible sign is fixed by the determinant, which is one since $G$ is perfect. The product of reflections has determinant one on this odd-dimensional space. On the four lines above the product acts trivially, so the representation there factors through
$$
                        G/\{\pm I\}\simeq A_5 .
$$
The diagonal norm-one group $D(z,0)$ acts by the character ratios of the two factors, possibly inverted. Its image is a cyclic group $T_0$ of order three, with fixed space $\langle v,v_2\rangle$ and both nontrivial eigencharacters on the $v_{6,\pm}$ lines. The matrix $J=D(0,1)$ normalizes $T_0$ by inversion. Up to one common phase its action is a signed exchange of the two slots with reflection on one. Thus $v$ and $v_2$ have opposite eigenvalues under $J$.

Here are the few finite group facts needed for the coefficient calculation. The five conjugacy classes of $A_5$ are the identity, the double transpositions, the three-cycles and the two classes of five-cycles. Its natural permutation representation minus constants is irreducible by double transitivity. Together with the trivial representation this leaves three irreducible degrees of squares summing to $43$, all at least two by simplicity. The only possibility is $3,3,5$. Thus the space at hand is the four-dimensional standard representation or a three-dimensional irreducible plus the trivial one, by the $T_0$-weights. These arguments use the classical exceptional isomorphism ${\rm PSL}_2(\mathbf F_5)=A_5$.

In the standard case take $T_0$ to rotate the first three letters. The normalizing involution $J$ transposes two of those letters and exchanges $4,5$. With $I=\{4,5\}$, the two lines of $v,v_2$ are, in some order,
$$
                \mathbf C(e_4-e_5),\qquad
                \mathbf C\left(e_4+e_5-\tfrac25\sum_{i=1}^5e_i\right).
$$
The nontrivial lines are the two Fourier lines on the first three letters. Hence the coefficient from $v$ to $v_2$ is nonzero precisely when $|gI\cap I|=1$, and the coefficient from $v$ to **either** $v_{6,\pm}$ is nonzero whenever $gI\ne I$. The latter follows since neither a sum nor a difference of two distinct third roots on those letters vanishes.

The stabilizer of $I$ is the normalizer of $T_0$, consisting here of the two axes $a=0$ or $b=0$. Indeed a normalizer must permute the diagonal eigenlines over $\mathbf F_{25}$, and the resulting monomial matrices give the full normalizer. Of the ten possible images of $I$, six meet $I$ once and three are disjoint. Each of $N(a)=2,3,4$ gives $36$ matrices before quotienting by the center. The overlap is constant on each such norm fiber. Indeed vanishing of the coefficient to $v_2$ is unchanged by either of the independent rotations of the coordinates in Section 3 of the valuation strata. This argument works on the local lines themselves without the global evaluations: the precomposition and postcomposition operators preserve the chosen lines, and any local common scalar is nonzero. The two independent rotations are transitive on each fiber.
 Multiplication by $J$ exchanges the norm fibers $2,4$ and preserves the overlap. Since precisely two fibers have overlap one, they must be **$2,4$**.

In the reducible case one of $v,v_2$ is the invariant line, since it is fixed by $T_0,J$ and the two $J$-eigenvalues on the $T_0$-fixed space are distinct. Thus no coefficient from $v$ to $v_2$ occurs. If $v$ is the invariant line, neither order-six coefficient occurs. Otherwise the two order-six coefficients are both nonzero off the axes. In fact the three-dimensional irreducible is real orthogonal: its character is real since each element is conjugate to its inverse, and its nondegenerate invariant bilinear form must be symmetric by odd dimension. Equivalently an invariant positive Hermitian form gives the real structure by rescaling the antilinear intertwiner from the symmetric form. The action is faithful by simplicity, and has determinant one. The line of $v$ is the real rotation axis of $T_0$. An element preserving this axis normalizes $T_0$, since rotations of order three about the same axis generate the same group. Off that normalizer the real vector therefore has nonzero perpendicular component, giving both conjugate Fourier coordinates.

## 2. Three-adic coefficients and visibility on the first shell

At least one of the two angular components occurs. Indeed [the squarefree argument at $89$](../notes/2026-12-11-the-exact-projection-of-the-integer-table-at-every-squarefree-shell-and-eighty-nine-in-every-progression.md) gives unbounded $89$-part of the **single** product at its active prime, with the old ray imposed. In that argument include the ray field of modulus $720$ in the fixed enlargement unramified at $89$. The inertia lift fixes it, and the commutator fixes it as well, with at most the same type of fixed valuation loss. At this prime the integer weights are the ones here, by the two differences. A fixed enlargement of a clearing integer leaves the orders unbounded. Thus $F(D)$ is nonzero somewhere, and by right units we can take $\lambda\mid a$.

Suppose first that $F_2$ occurs somewhere on this branch. Then the four-dimensional case at five must be the standard one. Both global output evaluations of this pair are nonzero. At three the coefficient to its shallow line is nonzero for **every** $a$ of valuation two. Indeed take $b=1$ locally by the independent rotation, and use the signed swap of Section 4 of the valuation strata. The shallow input is the odd line on the Fourier labels $r=\pm1$ of $t=x/3$. It is translated in position by $\pm c x_1$, where $c$ is nonzero modulo three and $x_1$ is the deep position, always nonzero modulo three. Its projection to the symmetric line on $r=\pm1$ is therefore nonzero at each such $x_1$ where the deep input is nonzero: the relevant difference of the two phases is $\pm(\zeta-\zeta^2)$. This is the shallow character for $\theta_2$. The other slot has automatically the required character by the central constraint and multiplicity one.

Take $a_0=12,\ b_0=23+4\lambda$. The three-adic valuation of $a_0$ in powers of $\lambda$ is two, and $N(a_0)=4\bmod5$. Thus all local coefficients and global evaluations for $F_2$ are nonzero. The other angular component is absent by valuation.

If $F_2$ is absent everywhere, then $F_6$ occurs at some argument of valuation one. Its local three-adic coefficient must be nonzero at **every** such argument. To see this, $N(b)=7\bmod9$, since $a=\lambda c$ with $c$ a unit. Thus any two such $b$'s agree up to a local norm-one rotation. The unit $c$ can be prescribed modulo $\lambda^2$ by another norm-one rotation, since the six roots give every unit modulo three. The remaining change of $a$ is divisible by $\lambda^3$. The two unitary matrices then differ by a factor with diagonal entries one modulo nine and off-diagonal entries divisible by $\lambda^3$, by multiplication with the inverse and $\lambda\mid a$. Its action is scalar on the mixed sector by the momentum shear of Section 4 of the valuation strata. This proves the asserted nonvanishing. The five-adic calculation in Section 1 shows that visibility of $F_6$ anywhere implies nonvanishing of its local coefficient at every pair of units there. Hence $a_0=4\lambda,\ b_0=25+4\lambda$ has $F_6\ne0$.

We check that taking the integer projection in these two cases retains the value. In both rows $\bar a_0=\pm a_0$, and $\bar b_0=t b_0$ for the old norm-one unit $t=\bar b_0/b_0$. For the first row $b_0$ is a unit at the old primes, and
$$
       t=4+5\lambda=\zeta\bmod9,\qquad
                       (N b_0/5)=-1
$$
where the last notation is the Legendre symbol. The quadratic character at five of $\bar b_0/b_0$ is this Legendre symbol, since taking its third power gives $b_0^{12}$ in $\mathbf F_{25}$. At three the quadratic character is trivial on $\zeta$. Thus $\theta_2(t)=-1$. For the second row
$$
                t=4+\lambda\bmod9,\qquad t=-1\bmod5 .
$$
Here $t$ reduces to $1\bmod\lambda$, so $\theta_6(t)$ is minus a third root of unity. In both cases the extra $\Omega(t)$ in (1) of the valuation strata is cubic. Thus the sole nonzero angular component changes under simultaneous conjugation by a factor **different from one**. Global signs on either coordinate do not change the value by the unary rotations. The value at the conjugated pair is the complex conjugate of the original one, by the swapped-line Fourier identity of Section 1 of the two differences. Therefore the value is nonreal, and $w(a_0,b_0)\ne0$, proving (1).

## 3. Exact coefficients over the CM field

Both $577,673$ are rational primes, as is checked by the primes at most $25$. The only possible multiples of $b_0$ with positive norm less than $721$ are its associates. All elements of norm $N(a_0)$ are likewise associates of $a_0$, since only two and three occur. The weights are unchanged under multiplying either coordinate by a sixth root, by the same rotations as above. Thus
$$
            v_{(b_0)}(Q_{721})=36 w(a_0,b_0)\ne0 .                \tag{2}
$$
For $p>721$ the logarithmic coefficient at $721$ is $\log_p Q_{721}/\log_p(1+p)$ in the direction embedding. It is nonzero, since a $p$-unit in $K$ with zero logarithm is torsion. All smaller coefficients vanish by the support modulo $720$ and the axis vanishing at index one.

For the classical assertion the coefficient at a fixed index is a finite sum of $b^d$ with weights independent of $d$. At $721$ the group of associates of $b_0$ contributes $36w(a_0,b_0)b_0^d$ for $6\mid d$. For the coefficient at $721$ after $U^k(U^2-1)$, take the group of associates of $\bar\pi^{k+2}b_0$. Its required other norm is $p^{k+2}N(a_0)$. Its other coordinates are the associates of the $k+3$ elements
$$
                 a_0\pi^j\bar\pi^{\,k+2-j}\quad(0\le j\le k+2).
$$
The old residues of all the extra factors are one, and no such $b$ occurs at the lower index $721p^k$. Hence the coefficient of the indicated power is $36(k+3)w(a_0,b_0)\ne0$.

For clarity, a finite sum of this kind with one nonzero grouped coefficient can vanish only finitely often on $6\mid d$. The bases $b^6$ after grouping have no quotient a root of unity, since the roots of unity in $K$ are exactly $\mu_6$. Choose a split odd auxiliary prime avoiding all the bases. On each progression of $d/6$ modulo that prime minus one, the sum is an analytic exponential polynomial on the auxiliary $\mathbf Z_l$. Its logarithmic exponents are distinct by the same torsion criterion. The Vandermonde determinant of its first derivatives starting at order zero rules out the identically zero function. The zeros are finite by compactness and isolation of analytic zeros. This proves both assertions for classical powers.

## 4. Nonvanishing at every finite logarithmic stage

Fix $p,k$, put $r=k+2$ and $A_0=N(a_0)$. Choose split prime elements $\beta$ of norm $l$, with
$$
        \beta\equiv b_0\bmod720,\qquad
               l\equiv-A_0\bmod p^r,\qquad
               m=(l+A_0)/p^r,\quad p\nmid m .                     \tag{3}
$$
The residue of $b_0$ is a unit at the old primes. At $p$ one may prescribe the norm to be $-A_0+p^r\bmod p^{r+1}$, a unit, since the local algebra is split. If desired impose $v_t(l+A_0)=1$ at a fixed inert prime $t\nmid 30 A_0$, using the surjective unit norm modulo $t^2$. The ray class prime theorem over $K$ gives such degree-one prime ideals in positive density, with a generator in the chosen class by class number one. Taking one marking for each rational prime loses at most a factor of two in the count. Thus the output indices may be taken from $\gg_{p,k} X/\log X$ distinct $m\le X$, also with the additional inert condition.

For $n=p^r m=l+A_0$, form the product defining the $n$-th coefficient of $H_p$, namely the product of $b^{w(a,b)}$ over the norm shell with $\pi\nmid b$. It belongs to $K^\times$ and is a unit at $\pi$. Its valuation at $(\beta)$ is $36 w(a_0,b_0)$ for $l>A_0$, by exactly the argument of (2). The product at the lower index $n/p^2$ has valuation zero there. Their quotient has nonzero logarithm. This proves the second assertion, and in increasing order of $l$ each new prime element occurs at no earlier index once we choose successive $l$'s separated by more than $A_0$. This can be done while retaining a fixed positive proportion, and gives a triangular valuation matrix proving linear independence over $\mathbf Q$.

If the inert condition is imposed, the coefficient $a_m(B)$ is zero by the inert Euler factor, and $p\nmid m$ gives $[q^m]F_p=0$. Thus the uniform projected congruence allows even all these nonzero coefficients to be divisible by $p^{k+1}$. Neither finite-stage nonvanishing nor the first nonzero classical coefficient determines whether the projected logarithmic limit is nonzero.
