# R1747 — The minimum index of one actual Heegner orbit in the entire cyclic trace kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md)。以下保留全部证明正文。

# The minimum index of one actual Heegner orbit in the entire cyclic trace kernel

Use the original curve $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$ with the sufficiently large primes $p$ of [the unit Pfaffian theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). Write
$$
  T=\Sha(E/\mathbf Q)[p^\infty]\simeq
       (\mathbf Q_p/\mathbf Z_p)^\delta
              \oplus\bigoplus_{i=1}^f(\mathbf Z/p^{a_i})^2,\qquad
  1\le a_1\le\cdots\le a_f,\qquad s_i=\sum_{j=1}^i a_j .
$$
Put $s_0=0$, $w=s_f$, $n=\delta+2f$, $d=n+2$. The corank $\delta$ is even. No comparison of $d$ with $p$ is required.

For each $B\ge1$ take cyclic split fields $D/F$ of degree $p^B$ as in that theorem, $G=\langle\sigma\rangle$, $z=(\sigma-\sigma^{-1})/2$, $N=\sum_{g\in G}g$, $R=\mathbf Z_p[G]/(N)$. Put
$$
      I=(p^{s_i}z^{2(f-i)}:0\le i\le f)\subset R.
$$
The actual conductor trace $P_D$ has full trace zero in the completed points, by the unit theorem and the three old point directions. Consider precisely the fields for which $P_D$ has a nonzero projection on **each** nontrivial rational character orbit, equivalently $P_D$ spans a rational orbit of dimension $p^B-1$. Form
$$
                 J_D=\frac{\ker(N:E(D)^\wedge_p\to E(F)^\wedge_p)}
                                  {\mathbf Z_p[G]P_D}.
$$
Then $J_D$ is finite and its Pontryagin dual, up to the action convention for inversion, has a quotient
$$
                            R/(z^\delta I).                         \tag{1}
$$
There are fields realizing **equality**, with conductors avoiding any prescribed finite set. In particular
$$
 \boxed{\quad
     \min_D \operatorname{length}_{\mathbf Z_p} J_D
            =B\delta+\operatorname{length}_{\mathbf Z_p}R/I
            =B\delta+2\sum_{i=1}^f s_i
                          \quad\text{for all sufficiently large }B.
      \quad}                                                        \tag{2}
$$
The first equality holds for every $B$. If $n\le p-1$, the full minimum quotient (1) has additive group
$$
            (\mathbf Z/p^B)^\delta\ \oplus\
                       \bigoplus_{i=1}^f(\mathbf Z/p^{\min(B,s_i)})^2       \tag{3}
$$
for **every** $B$. At an arbitrarily prescribed maximum depth the fields attaining the formulas may be taken in one cyclic tower, simultaneously down to depth one.

For the fixed $p$, finiteness of the original usual primary is equivalent to the existence at **some** depth of a full rational orbit as above with $[\,\ker N:\mathbf Z_p[G]P_D\,]<p^{2B}$. It is also equivalent to boundedness of the minima in (2). In particular the test concerns indices in point lattices alone. It does not require the computation of any auxiliary primary group.

## Exact index from the integral column

Use the augmented alternating presentation simultaneously for all split fields from the unit theorem. In the formal ring $\mathcal O=\mathbf Z_p[[z]]$ choose an alternating lift of its tame matrix preserving the parity under inversion. This is possible by averaging since $p$ is odd and $z$ is an invertible formal change from $\sigma-1$. By a fixed constant congruence the constant positive block is
$$
                A=\bigoplus_{i=1}^f p^{a_i} J_2\oplus 0_{\delta+2},
                     \qquad J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The last coordinate is negative and has zero constant row and column. This is [the elementary-divisor calculation](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md), or follows at once from the kernels at all coefficient precisions. Write the positive block as $A+z^2 Q(z)$ and the mixed column as $z\ell(z)$, both $Q,\ell$ even. For the signed submaximal Pfaffians $f_D(0)$ of the tame matrix choose the resulting formal lift. It has the form
$$
                    z^{\delta+1} H(z),\qquad
              H_j(z)\in \widetilde I=(p^{s_i}z^{2(f-i)}:0\le i\le f)
                          \subseteq\mathcal O.                       \tag{4}
$$
Indeed with exactly $i$ constant pairs one must use a product divisible by $p^{s_i}$. In a positive coordinate one uses also the mixed column and $(n/2-i)$ nonconstant positive pairs, giving at least degree $1+n-2i$. The last coordinate has at least one additional degree. This counts individual Pfaffian matchings even if some elementary divisors are equal.

Write $I_H$ for the ideal of the entries of $H$ in $R$. On each nontrivial character $H$ is nonzero by hypothesis and the unit theorem. The compact kernel therefore has dimension one there and is spanned by the projected actual point. In particular the full trace-zero compact kernel consists of points, by saturation in compact Selmer.

The group ring trace kernel on free parameters identifies with $z\mathbf Z_p[G]$, by the isomorphism $R\to z\mathbf Z_p[G]$ of multiplication by $z$. The matrix kernel on $R$ is precisely
$$
                       I_H^{-1} H,\qquad
        I_H^{-1}=\{u\in R\otimes\mathbf Q_p:uI_H\subset R\}.
$$
In fact over the product of fields every kernel vector is a unique scalar multiple of $H$, and the indicated condition is exactly integrality. Under the trace-kernel isomorphism, (4) and the unit theorem therefore identify $J_D$ with
$$
                           I_H^{-1}/z^\delta R.                     \tag{5}
$$
The order $R$ is self-dual for a perfect product pairing. Explicitly in $v=\sigma-1$ use the presentation by the monic polynomial $\nu_B(v)=((1+v)^{p^B}-1)/v$ and take the coefficient of $v^{p^B-2}$ in reduced representatives. The pairing has anti-triangular matrix with ones on the antidiagonal. Consequently the dual lattice of $I_H$ is $I_H^{-1}$, since pairing integrally against $I_H$ also tests every multiple of each of its elements. The Pontryagin dual of (5) is $z^{-\delta}R/I_H$, equivalently $R/z^\delta I_H$. Here $z$ is a nonzerodivisor in $R$. The inclusion $I_H\subset I$ gives (1).

## Attainment by a single alternating path

Take an adapted residual basis consisting of the finite pairs $x_i,y_i$ for $1\le i\le f$, two free coordinates $x_{f+1},y_{f+1}$ and the remaining $\delta$ free coordinates. The first of the free coordinates may be any prescribed nonzero vector in the residual image of the original compact positive kernel. Prescribe the mixed row to be dual to $y_{f+1}$ and the quadratic form on its kernel to be
$$
                  \sum_{i=1}^f y_i^\vee\wedge x_{i+1}^\vee
                        \ +\ Q_{\rm free},                          \tag{6}
$$
where $Q_{\rm free}$ pairs the remaining $\delta$ coordinates in order. Common nonzero scalings of the row and the quadratic form are harmless.

These choices are available at arbitrary depth. Indeed use the deep row and mixed prescriptions in the unit theorem on fresh prime directions. After fixing the row, the quadratic values on its kernel can be prescribed by the argument of [the single-direction test](../notes/2026-12-10-a-one-tame-cyclic-direction-test-and-the-density-obstruction-from-the-original-primary.md). For detail, on fresh directions of zero row every nonzero scalar combination of the alternating entries has infinite polarization rank, by the mixed prescription at every nonzero such direction. For the target of dimension $h$ take a finite subspace on which each of the finitely many nonzero combinations has rank greater than $2h$. Translation by the starting direction does not change the quadratic parts. Squaring the absolute value of an additive character sum and summing first along differences shows that its normalized magnitude is at most $p^{-\operatorname{rank}/2}$. Fourier inversion now gives positive count for every prescribed value. Lift the nonzero coefficients to units at depth $B$ and discard zero coefficients. Every retained conductor has full order, including after lowering to each nontrivial depth.

We verify $\widetilde I=(H_j)$ already over the formal ring. In $\widetilde I/(p,z)\widetilde I$ the indicated $f+1$ monomials form a basis since their $p$-exponents strictly increase and their $z$-exponents strictly decrease. For the monomial $p^{s_i}z^{2(f-i)}$ only matchings with exactly $i$ constant pairs of minimal combined valuation, and all other entries of least degree, can contribute. Terms of higher order are in $(p,z)\widetilde I$. After using the mixed row and $Q_{\rm free}$, the remaining path is
$$
                 x_1,y_1,x_2,y_2,\ldots,x_f,y_f,x_{f+1}.
$$
Its edges alternate between constant pairs and the pairs of (6). A matching leaving out one vertex must leave out $x_{j+1}$ for some $j$, using the first $j$ constant pairs and all remaining quadratic edges. This follows by matching inwards from each end, and the matching is unique for that omission. Therefore the column of coefficients for the $i$-th monomial is a nonzero multiple of $x_{i+1}$. In particular equality among the lengths causes no cancellation. Entries involving the chosen mixed row in the quadratic form have no effect because the row is already used. The coefficients span all generators of the ideal, so Nakayama gives equality. The argument includes $f=0$ with the one free generator.

Since $p^w$ belongs to the ideal, $H$ is nonzero at every nontrivial character. The unit theorem gives the required full orbit. Reduction to any lower depth preserves the ideal equality by using the very same formal lift and projection of the group ring. The trace relations and unchanged support give the result there as well.

## Length and elementary divisors

For (1) there is an exact sequence with kernel $z^\delta R/z^\delta I\simeq R/I$ and quotient $R/z^\delta R$ of length $B\delta$, since $R/zR=\mathbf Z/p^B$. In $\mathcal O/\widetilde I$ the coefficients of $z^{2(f-i)}$ and $z^{2(f-i)+1}$ have length $s_i$ for $1\le i\le f$. All higher powers vanish. For sufficiently large $B$ the relation $\nu_B$ vanishes in this quotient by the binomial coefficient bound
$$
                  v_p{p^B\choose j}\ge B-v_p(j).
$$
The bound applies before the formal change from $v$ to $z$, which preserves truncation and divisibility. Thus the length of $R/I$ is then $2\sum_i s_i$. If $0<n\le p-1$, the same relation modulo $z^n$ is $p^B$ times a unit, since all the binomial indices in it are between one and $n$. Computing in $\mathcal O/(z^\delta\widetilde I,p^B)$ gives (3), and $n=0$ gives the zero quotient. This proves (2) and (3).

If $\delta>0$ then $\delta\ge2$, so every full orbit has index at least $p^{2B}$. If $\delta=0$ the exact attaining indices are bounded independently of $B$, giving the strict inequality at large depth. This proves both tests.
