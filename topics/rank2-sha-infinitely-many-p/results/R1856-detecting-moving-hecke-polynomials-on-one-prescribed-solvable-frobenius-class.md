# R1856 — Detecting moving Hecke polynomials on one prescribed solvable Frobenius class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-detecting-moving-hecke-polynomials-on-one-prescribed-solvable-frobenius-class.md)。以下保留全部证明正文。

# Detecting moving Hecke polynomials on one prescribed solvable Frobenius class

Keep the two settings, $M,L,\psi$, and the good-index conventions of [the fixed prime spectrum](../notes/2026-12-11-fixed-prime-tests-and-the-hecke-spectrum-of-two-weight-three-square-classes.md). Use the **non-CM** spectrum only. In setting I this already contains the projected spectrum in question. In setting II the statement also applies to the non-CM part in either square class, including the test at $q$ itself for $C_+$.

Fix $p$ sufficiently large. Prescribe the stated congruences on $q$ and any compatible conjugacy class in a finite solvable Galois extension of $\mathbf Q$. Let $D_q$ be the resulting unit square class of $q\bmod L$. Choose $u=1$ or a fixed prime away from $M$ with nonzero eigenvalues on all the non-CM systems, and let $D_u$ be its square class. Such primes exist in any prescribed unit residue class modulo $L$ by the argument with one auxiliary residual prime in the fixed prime spectrum. Exclude $q=u$ and the finitely many $p$ at which these fixed eigenvalues fail to be units.

Consider a moving vector on the good indices of the form
$$
                     H(q)=\sum_{j=0}^d T_q^j H_j,                    \tag{1}
$$
where the $H_j$ are fixed on the Frobenius selection. They can be arbitrary linear combinations of the retained non-CM systems after reduction. They may depend on $p$ and on the selection. Suppose
$$
                P_{D_q^{j+1}D_u} H_j\ne0
                             \quad\text{for at least one }j .        \tag{2}
$$
Here the projection is restriction of the series to the indicated unit square class modulo $L$. Then
$$
  \boxed{\quad
    b_{qu}\big(H(q)\big)\ne0
     \quad\text{on a proportion at least}\quad
       \left(r\sum_{m=0}^{d+1}(m+1)^2\right)^{-1}
       \quad}                                                       \tag{3}
$$
relative to the prescribed class, where $r\ge1$ bounds the number of systems involved. It suffices that $2(d+1)<p$. If (2) fails for every $j$ the tested coefficient is identically zero. For fixed $d$ one may impose simultaneous $T_q$ invertibility on this spectrum at the expense of halving the lower bound for all sufficiently large $p$.

One may add a term $T_q^{-1}H_{-1}$ on the invertible locus, at fixed $d$. It contributes the constant $b_u(H_{-1})$ to the tested coefficient. Thus (2) still suffices there, and when (2) fails this constant is the whole test.

## Separation of the symmetric powers

Take the kernel $K$ of the combined solvable quotient, including the prescribed cyclotomic data. After conjugation each retained residual representation $\rho$ has image on $K$ containing $\mathrm{SL}_2(\mathbf F_p)$, by the fixed prime spectrum. For $1\le m\le d+1$ the representation $\operatorname{Sym}^m\rho$ is absolutely irreducible on $K$. Indeed invariance under upper and lower unipotents over $\mathbf F_p$ extends to the algebraic unipotents by interpolation since $m<p$. The algebraic diagonal torus then separates all monomials, and the two unipotents generate the entire degree-$m$ symmetric power from any one monomial by the binomial formula. The degree bound makes the requisite binomial coefficients nonzero.

Different $m$ give different dimensions. We show that for the same $m$ an isomorphism on $K$ forces the two original systems to be in one quadratic-twist orbit as in the fixed prime spectrum. For $m=1$ this was already proved there. For $m\ge2$ each projective symmetric power preserves the rational normal curve of pure powers inside $\mathbf P^m$. Under an intertwiner, the transported curve in the other space is invariant under the displayed finite special linear group. It is also invariant under the algebraic special linear group. To see this, evaluate each defining quadric of the transported curve on the image of one of its points under a unipotent of parameter $t$. The polynomial has degree at most $2m<p$ and vanishes at all $t\in\mathbf F_p$, so it vanishes identically. Both unipotent groups therefore preserve the curve. The quadrics indeed cut out the curve, as follows directly from the adjacent two-row minors of its Veronese coordinates after rescaling by the binomial coefficients.

There is only one such invariant transported curve. A closed invariant curve contains the highest monomial line, since a change of variables makes the coefficient of that monomial nonzero and a diagonal degeneration then selects it. Its orbit is the whole pure-power curve, so equality follows by irreducibility. It follows that the intertwiner projectively comes from a linear change in two variables. Indeed automorphisms of the curve act by $\mathrm{PGL}_2$, and a projective automorphism fixing the curve pointwise is the identity because the curve contains a projective frame.

The original projective representations are thus conjugate on $K$ by faithfulness of the projective symmetric power. They are also conjugate on the absolute group, by normality of $K$ and triviality of the projective centralizer of its image. For the latter, commuting projectively with the upper and lower unipotents forces actual commutation with these matrices, by comparing their eigenvalues. A matrix commuting with both is scalar. The common determinant now leaves only a quadratic twist. The fixed-pair argument of the fixed prime spectrum excludes all new quadratic-twist identifications for sufficiently large $p$, independently of $m$.

## The highest matched power

Take a representative $\pi_i$ for each twist orbit and write $z_i(q)$ for its eigenvalue at $q$. On the given coset a twist $\chi$ replaces this value by $\chi(D_q)z_i(q)$. Its coefficient at $u$ similarly picks up $\chi(D_u)$. Since $u$ and $q$ are coprime, the contribution of an orbit to the term indexed by $j$ in the tested coefficient is therefore
$$
           z_i(q)^{j+1}\ b_u(\pi_i)
                       \sum_{\chi} c_{i,\chi,j}\chi(D_q^{j+1}D_u),
$$
where $c_{i,\chi,j}$ are the coordinates of $H_j$ on that orbit. The last scalar sum is precisely the projection test in (2), orbit by orbit. The non-CM orbits have no quadratic self-twists for sufficiently large $p$, by the large image theorem and the fixed-pair argument.

The determinant of $\rho_i$ is fixed on the coset. For any two by two matrix, the $h$-th power of the trace is the trace of the $h$-th symmetric power plus a combination of lower symmetric-power traces with coefficients depending on the determinant. This follows by multiplying the symmetric-power recurrence by the trace. Choose the largest $j$ satisfying (2). The term of degree $j+1$ from at least one orbit has nonzero coefficient and cannot cancel against other orbits or lower terms, by the just proved separation and independence of the matrix coefficient spaces of distinct simple modules. The function is nonzero on the coset. Terms with larger $j$ have already vanished by the projection test.

The span of translates on $K$ of this function has dimension at most $r\sum_{m=0}^{d+1}(m+1)^2$, by the matrix coefficient dimensions. The support bound from a basis of translates and Chebotarev on the finite image give (3). Simultaneous trace invertibility removes a proportion $O(r/p)$ on the fixed spectrum, and for fixed $d$ the stated conclusion follows. For the optional inverse term use $b_{qu}(T_q^{-1}H_{-1})=b_u(H_{-1})$ on good indices. A constant cannot cancel a nonzero highest matched symmetric power of positive degree.

This gives a sufficient condition for nonvanishing when the dependence of a moving weight-three vector on the auxiliary prime is controlled by (1). We have not established that representation with a matched nonzero term for the actual logarithm sum.