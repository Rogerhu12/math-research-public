# R2282 — A square index formula and sharp growth for the finite twist primary in every full reflection field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-square-index-formula-and-sharp-growth-for-the-finite-twist-primary-in-every-full-reflection-field.md)。以下保留全部证明正文。

# A square index formula and sharp growth for the finite twist primary in every full reflection field

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and sufficiently large $p$ split in both $F$ and $\mathbf Q(\sqrt{-3})$. Let $E^-$ be the quadratic twist by $F$, and let $D/F$ range over the nontrivial acyclic split abelian ring class $p$-extensions of the [determinant theorem](../notes/2026-12-12-a-determinant-formula-for-the-full-reduced-primary-and-its-minimal-growth-over-abelian-fields.md) with full spectrum for the actual conductor point $P_D$. Thus $G=\operatorname{Gal}(D/F)$ is abelian of order $p^m$, and inversion on $G$ is induced by a reflection $c$. Write $L=D^{\langle c\rangle}$, $M_A=E(A)^\wedge_p$ for a field $A$, and
$$
 \begin{gathered}
   T=\Sha(E/\mathbf Q)[p^\infty]=\Sha(E/F)[p^\infty],\qquad
   \bar T=T/T_{\rm div}\simeq\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\\
   1\le a_1\le\cdots\le a_h,\qquad s_i=\sum_{j=1}^i a_j,\qquad
   w=\sum a_i,\quad \delta=\operatorname{corank}T,\quad
   n=\delta+2,\quad d=n+2h .
 \end{gathered}
$$
Let $\Lambda=\mathbf Z_p[G]$, $I$ its augmentation ideal, $\mathfrak f$ the ideal of the submaximal Pfaffians in the integral graph, and $\ell$ the length over $\mathbf Z_p$. Define two finite point indices by
$$
         b_\pm=\ell\left(M_D^\pm/
               (M_F^\pm+(\Lambda P_D)^\pm)\right).
$$
The signs on points use the reflection. In particular $b_-$ is a point index on the fixed twist over $L$, using its old rational points and the negative projections of actual conjugates. The signs on scalar group rings and their ideals below use inversion alone.

**Theorem.** Write $T_+=\Sha(E/L)[p^\infty]$ and $T_-=\Sha(E^-/L)[p^\infty]$. Then $T_-$ is finite and $T_+$ has corank $\delta$. Put $c_D=\ell\operatorname{im}(\ker(T\to\Sha(E/D))\to\bar T)$ and $k_D=\ell\ker(T_{\rm div}\to\Sha(E/D))$. One has
$$
 \begin{aligned}
    \ell T_- &= 2\ell(I/I\mathfrak f)^+ = 2 b_-,\\
    \ell(T_+/(T_+)_{\rm div})
        &=2w-nm+2\ell(I/I\mathfrak f)^- -2c_D\\
        &=2w-nm+2b_++2k_D .                                      \tag{1}
 \end{aligned}
$$
In particular the order of the **entire** primary of the twist is the square of the point index even if $T$ has positive corank. In the following minima each group type is taken over the full-spectrum fields above:
$$
 \begin{aligned}
      \min_{G=C_{p^B}}\ell T_-&=\delta B+2\sum_{i=1}^h\min(B,s_i),\\
      \min_{G=C_{p^B}^2}\ell T_-&=\tfrac12\delta(\delta+4)B+O_p(1),\\
      \min_{G=C_{p^B}^2}\ell(T_+/(T_+)_{\rm div})
                          &=\tfrac12\delta(\delta+2)B+O_p(1).        \tag{2}
 \end{aligned}
$$
The second line has a lower bound with **no** error. In particular for a fixed sufficiently large $p$ as above the following are equivalent.

* $T$ is finite.
* In some cyclic field under consideration, $\ell T_-<2B$, equivalently $b_-<B$.
* In some bicyclic field under consideration, $\ell T_-<6B$, equivalently $b_-<3B$.

These tests use a curve of original rank one with finite usual primary throughout all the fields in the tests. The curve whose original group they detect has rank two.

## The two lattice indices over the nontrivial order

Put $N=\sum_{g\in G}g$ and $R=\Lambda/(N)$. Let $\mathcal A$ be the graph matrix, $f$ the signed Pfaffian column, and
$$
             \mathcal K=\ker(\mathcal A:R^{d+1}\to R^{d+1}),
                 \qquad j_\pm'=\ell(\mathcal K/R f)^\pm.
$$
As in the [two parity presentations](../notes/2026-12-12-both-usual-primary-groups-in-the-reflection-field-of-an-exact-cyclic-splitting.md), give the first $d$ coordinates the inversion action and the last coordinate minus inversion. The graph commutes with the action. The column $f$ has negative sign: each positive component is odd, with one entry from the mixed column, and the last component is even. The actual trace parameter is a unit times $f$, so its orbit is stable and gives the **same** submodule, with no sign needed on the unit. The nontrivial character spaces have compact Selmer rank one and are occupied by points. The only divisible usual part can therefore be in the old component, which has corank $\delta$ in the positive sign and zero in the negative sign. Quadratic restriction and projection give the assertions on coranks over $L$.

The product pairing by the identity coefficient on $\mathbf Q_p[G]$ restricts to a pairing $\lambda_R$ on the nontrivial summand, using $1-N/p^m$ for the projection. Its dual lattice to $R$ is $I$ as in the determinant theorem. Since $\mathcal K$ is saturated in the ambient free $\mathbf Z_p$-module, all its integral functionals extend. The map dual to $R f\subset\mathcal K$ thus has image $I\mathfrak f$ in $I$, with the **opposite** sign from the scalar sign by the action on $f$. Consequently
$$
                    j_\pm'=\ell(I/I\mathfrak f)^\mp.               \tag{3}
$$

The point lattice maps to $\mathcal K$ by projection, with kernel the old points. To identify the cokernel, augment $\mathcal K$ modulo $p^m$. Its image $Y$ has usual image exactly $\ker(T\to\Sha(E/D))$ by the determinant theorem. A parameter in $\mathcal K$ is the projection of a point precisely when its augmentation modulo $p^m$ is an old point parameter. For the converse choose such an old point lift and glue to the parameter by $\Lambda=\mathbf Z_p\times_{\mathbf Z/p^m}R$. This gives a compact Selmer vector, rationally a point by its old component and fullness elsewhere, hence integrally a point by the torsion-free quotient in compact Kummer. The same gluing proves the direct implication. Thus the cokernel is exactly the usual restriction kernel, entirely positive, and
$$
                   j_-'=b_-,\qquad j_+'=b_++c_D+k_D .              \tag{4}
$$

## Determinant in the negative sign

It remains to compute the first equality in (1). For the negative sign on the full graph, the old scalar coordinate is the last one, on which the constant matrix is zero. The map
$$
   (\Lambda^{d+1}/\ker\mathcal A)^-
                    \ \longrightarrow\ (R^{d+1}/\mathcal K)^-
$$
is an isomorphism. Indeed projection is surjective by the reflection idempotent, and a negative vector projecting into the kernel is also killed at the trivial character because its only possible old component is the last one. The induced alternating pairing on this quotient uses exactly $\lambda_R(X^{\rm t}\mathcal A Y)$. Its determinant valuation is $\ell T_-$: the coefficient pairing before application of $\mathcal A$ is perfect on the negative part over $\Lambda$, the kernel is saturated, and comparing finite kernels at all precisions identifies the torsion Smith lengths with the finite usual group. This is the signwise comparison of the two parity presentations.

Choose a row $b$ with odd coefficients on the first $d$ coordinates and even coefficient on the last, such that $bf$ is invertible over $R[1/p]$. Such rows exist by avoidance of finitely many proper subspaces over $\mathbf Q_p$ and scaling. Over an algebraic closure one can specify arbitrary values at one character of each inverse pair, with the other determined by parity, and $f$ is nonzero there. Border $\mathcal A$ by $b,-b^{\rm t}$ to get an even matrix with the new coordinate also of negative type. Write $t$ for the determinant valuation of multiplication by the even scalar $bf$ on $R^+$. The determinant valuation of the bordered **operator** on the negative sign is $2t$. Indeed over an algebraic closure a vector of that sign is specified by its values at one member of each inverse pair. There the ordinary bordered determinant is $(bf)^2$ by Pfaffian expansion.

The scalar pairing on $R^+$ has valuation $-m$ and on $R^-$ valuation zero, because the dual is $I$ and the quotient $R/I$ of length $m$ is all positive. In the negative part of the bordered module there are $d$ copies of $R^-$ and two copies of $R^+$. The bordered **pairing** therefore has determinant valuation $2t-2m$. Alternatively choose a basis adapted to $\mathcal K^-$. The cross pairing of this kernel with the extra $R^+$ has determinant valuation $t-m-j_-'$: replacing the kernel by $R^+ f$ gives $t-m$, and enlarging by length $j_-'$ subtracts that length. Factoring out the square of the cross determinant leaves
$$
                       2t-2m-2(t-m-j_-')=2j_-' .
$$
This proves the first line of (1). Subtract it from the total determinant formula, using (3) and (4), to obtain the other two lines.

## Cyclic and bicyclic minima

For a cyclic group use $z=(\sigma-\sigma^{-1})/2$ as parameter. Every such field has
$$
       I\mathfrak f\ \subseteq\
              \big(p^{s_i} z^{d-2i}:0\le i\le h\big),
                 \qquad s_0=0 .                                   \tag{5}
$$
Indeed a matching using $i$ constant pairs costs at least $p^{s_i}$, and all other positive pairings cost degree at least two, with the mixed entry of degree at least one. Multiplication by $I$ contributes one degree. The [simultaneous tridiagonal cyclic fields](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md), equation (4), attain this ideal. We have $d\le p-1$ for all sufficiently large $p$ by the single CM summand estimate in the [exact-depth construction](../notes/2026-12-12-every-positive-layer-at-exact-bicyclic-depth-with-the-full-restriction-kernel-and-both-point-norms.md). Up through degree $d-1$, the relation $\sigma^{p^B}-1$ gives exactly the ideal generated by $p^B z$ in the truncation, since all its coefficients there are multiples of $p^B$ and the linear coefficient is $p^B$. The even positive degrees through $\delta$ each give length $B$ in the quotient of $I$ by the right side of (5). The remaining even degrees $d-2i$, $1\le i\le h$, each give length $\min(B,s_i)$. This proves the cyclic formula by (1).

In two variables the general matching bound is $I\mathfrak f\subseteq I^{\delta+2}$. In the [full bicyclic tridiagonal construction](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md) the length of $I^{\delta+1}/\mathfrak f$ is bounded independently of $B$. Multiplication by the two augmentation generators then bounds $\ell(I^{\delta+2}/I\mathfrak f)$ independently of $B$. The quotient $I/I^{\delta+2}$ is read on all monomials of total degrees $1$ through $\delta+1$ in two odd parameters. Each has length exactly $B$, by the same truncated relations and $\delta+1<p$. For $\delta=2a$, the even part counts $\sum_{i=1}^a(2i+1)=a(a+2)$ monomials, and the odd part counts $\sum_{i=0}^a(2i+2)=(a+1)(a+2)$. Use $m=2B$ and $0\le c_D\le2w$ in (1). This proves (2), including the exact lower bound for the negative sign. Finally $\delta$ is even, so if nonzero it forces at least $2B$ cyclically and $6B$ bicyclically on the twist, while for $\delta=0$ both minima stay bounded. The same single-prime equivalences follow for the point indices by (1).

It remains to bound these genuine indices or finite twist groups below the indicated thresholds for infinitely many different primes. Their individual finiteness, which holds for every full field used here, is insufficient.
