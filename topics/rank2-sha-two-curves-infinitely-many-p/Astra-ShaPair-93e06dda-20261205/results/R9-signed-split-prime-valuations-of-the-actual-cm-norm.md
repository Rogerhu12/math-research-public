# R9 — Signed split-prime valuations of the actual Gaussian CM norm

**Status: proved intermediate result. The original infinite-study-prime goal remains unproved.** The rational number $V_Q$ is the actual field norm with the fixed leading-constant corrections of #86 R7. Fix the genuine weight-zero Borcherds function of #86 R4, with all its horizontal components and multiplicities. This calculation is about the prime factorization of that positive rational number in characteristic zero. The different rational representative in #86 R11 already gives a single-coordinate expression for its prescribed residue.

Let $S$ be fixed once for the original data. Include the primes of the fixed level, the fixed isogeny, its polarization, ramification of the defining fields, nonunits of the finitely many marked constants, possible vertical components of the fixed ambient function, 2, 73, and the prime divisors of the finitely many discriminants of its Humbert marks. A fixed integral multiple of a rational Humbert mark is used throughout if necessary, with its denominator included in $S$. The set does not depend on $Q$.

## The finite collection of actual characteristic-zero branches

Use the elliptic Gaussian source $E=E_i$ of R7 with its actual marking and the fixed isogeny $f:E^2\to A$ of degree 146, whose pulled-back polarization is $2H$, $H=\operatorname{diag}(73,1)$. For every maximal isotropic $Q$-subgroup $B\subset A[Q]$ form the composite $h_B:E^2\to A\to Y_B$; use $h_*=f$ for the denominator. These maps are taken over an algebraic closure. Let $d_B=cQ$, $d_*=c$, for an integer $c$ killing $\ker f$. The complementary map $k_B:Y_B\to E^2$ satisfies $k_B h_B=[d_B]$ and $h_Bk_B=[d_B]$, with the analogous convention for the source.

At $Y_B$ take the geometrically distinct, actually occurring local prime divisors of the fixed $\operatorname{div}\Psi$ passing through this **characteristic-zero** point. For a divisor germ indexed by a Hermitian, trace-zero endomorphism $T$, let $e_{B,T}$ be its signed divisor multiplicity. Equal germ labels are counted once with their total multiplicity. If a germ admits proportional integral labels use any fixed original normalization from the finite index list of R4. The source has the analogous $e_{*,T}$. The fixed scalar relating proportional labels is a unit outside $S$: two integral labels with the same rational line and from this finite norm list have scalar of square in the finite list of ratios of their squared norms. Put
$$
 M_{B,T}=k_BTh_B,\qquad b_{B,T}=\operatorname{Im}(M_{B,T})_{12}\in\mathbf Z .
$$
The imaginary part refers to the usual Gaussian basis of the fixed elliptic curve. Complex conjugation preserves its absolute value. All $b_{B,T}$ just used are nonzero. Indeed if an off-diagonal entry of $M_{B,T}$ is real, the diagonal entries are real as well by Hermitian selfadjointness and the other off-diagonal entry is 73 times its conjugate. The integer matrix then gives a rational constant endomorphism of the universal elliptic square. Preservation of the quotient lattice and the old markings is tested on the finite torsion of order dividing a fixed multiple of $d_B^2$, so it extends on a fine branch of the varying elliptic curve. This would put the branch in the divisor germ, contradicting the componentwise proper intersections in R7. One can equally use the nonzero first coefficients of its characteristic-zero elliptic-parameter equations in R7: a real matrix would annihilate the alternating pairing for the entire elliptic-square deformation. The fixed correction loci do not meet the characteristic-zero targets for the permitted large $Q$, since their reductions at $Q$ avoid the prescribed finite set. Allowing them in the definition makes the dependence on the full divisor explicit.

For each complex embedding $\sigma:F\hookrightarrow\overline{\mathbf Q}$, transport the fixed point, its markings, and the rational function; write $\sigma,B,T$ for this collection of terms. Arbitrary extensions of $\sigma$ simply permute the finite sets. Define a positive rational number
$$
 J_Q=\prod_{\sigma}
 \frac{\prod_{B,T}|b_{\sigma,B,T}|^{e_{\sigma,B,T}}}
 {\displaystyle\prod_T |b_{\sigma,*,T}|^{(Q^2+Q)e_{\sigma,*,T}}}.
 \tag{1}
$$
**Theorem.** With these actual signed multiplicities,
$$
                  v_\ell(V_Q)=v_\ell(J_Q)
  \quad\text{if }\quad \ell\equiv1\bmod4,\quad \ell\notin S\cup\{Q\}.
 \tag{2}
$$
In particular all nonzero split-prime exponents here are counted with sign, including intersections of characteristic-zero divisor germs passing through the CM section itself. Also $|b_{B,T}|\le cQ\sqrt{t/73}$ when $T^2=[t]$, since $M_{11}^2+73|M_{12}|^2=d_B^2t$; for the source replace $cQ$ by $c$. This gives a linear upper bound on such split primes even without the singular-moduli argument.

## Actual marked branches at an ordinary prime

Fix $\ell$ as in (2), a place and an embedding into an algebraic closure of $\mathbf Q_\ell$. The original Gaussian elliptic curve is the canonical lift of its ordinary reduction: the two factors of $\mathbf Z[i]\otimes\mathbf Z_\ell$ split its connected-étale sequence, or use the unique Serre–Tate deformation on which its Gaussian automorphism lifts (the two eigenvalues differ by the unit $2i$). The square and all of its marked quotients above are canonical lifts as well. Indeed prime-to-$\ell$ torsion lifts uniquely over a strictly henselian unramified base, and canonical lifting is functorial for homomorphisms. The fixed isogeny and every geometric $Q$-Hecke subgroup can be read over the completion of such an unramified extension. A geometric mark in the special fibre lifts to the canonical centre, with its old prime-to-$\ell$ label, since every homomorphism between canonical lifts lifts. These statements use the bilinear deformation and lifting criterion. [N. Katz, *Serre–Tate local moduli*, Theorem 2.1](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf).

For precision about branches, complete the fine ambient space at the special point of a target, over the Witt ring of its algebraically closed residue field. Its polarized ordinary completion is the three-variable formal torus. For a special mark $T_0$ specializing a horizontal fixed Humbert branch, its deformation functor at this point is the single equality
$$
                    \chi_{\lambda(T_0)}-1=0,\qquad
        \lambda=(-T_{12},T_{11}-T_{22},T_{21})
 \tag{3}
$$
in paired polarized Tate bases, up to exchanging sign or indices with the same equation. This is precisely off-diagonal symmetry of the polarized bilinear pairing; the diagonal equations vanish. Old refinements of prime-to-$\ell$ level lift uniquely. The exponent is primitive over $\mathbf Z_\ell$. In fact scalar reduction on the étale plane would imply zero scalar by trace zero at odd $\ell$, contradicting $T_0^2=t$ with $\ell\nmid t$. The trace-zero assertion on that plane follows from the two distinct eigenvalues of a nonscalar special endomorphism on the canonical CM surface: on a square isogenous to $E_i^2$ it is the Gaussian embedding of the $2\times2$ Hermitian matrix with rational trace zero. More generally here all the norms/trace conditions lift to its canonical centre. A $\mathbf Z_\ell$-unimodular change of formal torus coordinates makes (3) one coordinate minus 1. In particular its formal local ring is smooth, integral, and flat.

These equations keep track of the actual fixed components. The parameter space for a symmetric endomorphism of one of the specified norms with its fixed auxiliary finite marking is finite over its image in the good open abelian moduli: the relative Hom functor with a graph of fixed degree is of finite type (use graphs and a fixed Hilbert polynomial), its fibers with bounded Rosati norm are finite, and every endomorphism over the fraction field of a DVR extends uniquely over an abelian scheme of good reduction. Trace, square and the prime-to-$\ell$ data persist in this extension. Thus a point specializing from a chosen horizontal component has a marked preimage. Near this preimage its marked deformation space is exactly the smooth integral formal divisor (3). Each particular horizontal irreducible component passing through this point supplies its full local branch there: two distinct components of the marked space cannot meet at a point with regular local ring, and this local ring is flat. The ordinary formal branch through the reduction consequently contains its canonical centre, where the same mark lifts. Conversely a characteristic-zero branch at that centre specializes to just this formal lifting equation. The old sign convention or multiple integral labels defining the same hyperplane cause no extra vanishing: proportional primitive $\ell$-adic character rows define the same ideal, and its multiplicity is the actual fixed horizontal divisor multiplicity. If two rows are $\ell$-adically proportional, the specialization to the canonical centre identifies them with the corresponding algebraic Hermitian matrices. The hyperplane row is the matrix modulo scalars; trace zero makes proportionality one of the whole matrices. Their rational selfadjoint condition and squared norms give precisely the common germ already counted. Equivalently, count the distinct formal primes first and compare multiplicities at their characteristic-zero generic points.

After excluding the fixed vertical components of the fixed $\Psi$, factorization in the regular ambient complete local ring thus writes $\Psi$ near that centre as an actual integral unit times the product of (3) with their **characteristic-zero signed multiplicities**. This uses the ambient function before the varying pullback. In particular a horizontal prime through the reduction which did not pass through the canonical centre cannot supply an additional unit value divisible by $\ell$. The argument uses ordinary canonical lifting at this geometric point; it makes no uniform assertion about supersingular complete local rings.

## Leading coefficient on the actual elliptic curve

Choose one étale generator for $E$ and its principal-polarization dual, and use $1+x$ as the elliptic Serre–Tate parameter. The prime-to-$\ell$ isogeny $h_B$ induces invertible transformations of the polarized Tate bases. Pulled back to the source square, the polarized bilinear deformation along $C$ is
$$
          (u,v)\longmapsto(1+x)^{s_B u^\top H v}
$$
where $s_B=2Q$ (for the source, 2), up to a basis unit. This follows from $h_B^*\lambda_B=2QH$ and functoriality of the pairings. The target mark becomes $M_{B,T}/d_B$. Its action on the étale plane is via one Gaussian embedding $\iota:\mathbf Z[i]\hookrightarrow\mathbf Z_\ell$. In the source bases the exponent measuring the off-diagonal discrepancy is the $12$-entry of
$$
 \frac{s_B}{d_B}\big(\iota(M_{B,T})^\top H-H\iota(M_{B,T})\big).
$$
The basis change on the alternating form multiplies this by an $\ell$-adic unit. Since $M_{21}=73\overline M_{12}$, the entry is
$$
              \frac{-146s_B\,\iota(i)}{d_B}\, b_{B,T}.
 \tag{4}
$$
Every prefactor in (4) is an $\ell$-adic unit. Basis orientations and signs therefore have no effect on the valuation. Pairing functoriality here gives the entire character $(1+x)^r-1$ along the elliptic curve, where $r$ is (4) up to a unit. Its initial in characteristic zero is $r x$, even when $r$ is divisible by $\ell$. In particular a zero with coinciding reduction directions can contribute a positive valuation, precisely $v_\ell(b_{B,T})$. The ambient integral unit just described restricts to a power series with $\ell$-adic unit constant.

In characteristic zero each branch function thus has finite $x$-order and its leading coefficient has valuation $\sum_T e_{B,T}v_\ell(b_{B,T})$. On the whole signed ratio its $x$-order is zero by R7. Its value at $x=0$ therefore has valuation the sum of the leading valuations of the branches less the denominator contribution in (1). Taking the field norm sums this equality over the embeddings of $F$ into $\overline{\mathbf Q}_\ell$. This sum can equally be indexed by the embeddings used in (1), because the finite integral data and their absolute imaginary coordinates are permuted by relabelling embeddings. The leading-constant correction in $V_Q$ consists of units at the good $\ell$. This proves (2).

Thus $V_Q/J_Q$ has no split prime divisor outside $S\cup\{Q\}$. Computing the labels of (1) via R7 scalar and mixed branches might simplify $J_Q$, but is not needed for (2). [R10](R10-signed-inert-prime-valuations-of-the-actual-cm-norm.md) supplies the separate inert-prime exponents. The residual $p$-th power symbol at the moving $Q$ and the original unbounded-$p$ finite-$\Sha$ claim remain unresolved. [R8](R8-prime-support-of-the-actual-gaussian-cm-norm.md) gives the already proved support bound. Formula (2) computes the split-prime exponents directly and does not need a uniform no-vertical-component argument on the varying Hecke curves.

## Source statements used

The characteristic-zero curve, the regular nonzero value of the entire ratio, its denominator exponent $Q^2+Q$, and the finite marked constants are [#86 R7](../../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md), commit d461ca109b8295e8e20787b2b358d282720fe2b9. The fixed Borcherds function and all its additional divisor terms are [#86 R4](../../Astra-ShaPair-c9c9d1e4-20261205/results/R4-avoiding-cm-heegner-corrections-and-borcherds-lift.md). Its finitely many extra coefficients are kept as supplied by that existence theorem, not given invented numerical values. N. Katz, *Serre–Tate local moduli* (1981), Theorem 2.1(1)–(4), printed pp. 149–150, supplies precisely the polarized bilinear deformation, homomorphism lifting and canonical-lift functoriality used above. No replacement of the original CM norm by a rational number with only the same residue is made.
