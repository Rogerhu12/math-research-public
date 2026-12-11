# R1864 — The fixed cubic Robert class and primitive two-place cups at all sufficiently large inert study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-cubic-robert-class-and-primitive-two-place-cups-at-all-sufficiently-large-inert-study-primes.md)。以下保留全部证明正文。

# The fixed cubic Robert class and primitive two-place cups at all sufficiently large inert study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\omega)$, and fix the single splitting field $A=K(\sqrt[3]{10})$, with $G=\operatorname{Gal}(A/K)$ cyclic of order three. Fix one modulus $\mathfrak m_0$ divisible by the CM conductor of $E$ and the conductor of $A/K$, prime to $11$. Use the same CM differential and the $(11)$-smoothed Robert units at this modulus for every study prime. There is a fixed finite exceptional set such that for **every** other inert rational prime $p$ and every $a\ge1$ a positive-density set of split $q=\lambda\bar\lambda$ realizes the following simultaneous conclusions:

* $v_p(q-1)=a$, the whole usual $\operatorname{Sel}_{p^a}(E/A)$ is locally zero over $q$, and $p$ splits over $K$ in the degree-$p^a$ ray subextension at $\lambda$.
* With $z_A$ the actual original twisted Robert class and $\kappa_{A,\lambda}$ its actual first auxiliary derivative, the class $\operatorname{Cor}_{A/K}(z_A\bmod p^a\ \cup_{e_{p^a}}\ [1+2\omega]\kappa_{A,\lambda})$ has local order **exactly $p^a$** at both $\lambda$ and the unique study place of $K$. All other invariants vanish and the two displayed invariants are opposite.

In particular neither the field $A$ nor the old conductor varies with $p$ or $a$.

## Removing the study Euler factor before varying the prime

Write $\chi,\chi^{-1}$ for the two nontrivial characters of $G$. On restriction to $G_K$ the sextic twists with coefficient ratios $10^2$ and $10^4$ have these two cubic characters. Thus the two nontrivial CM twists of the original curve have coefficients $225\cdot10^2=22500$ and $225\cdot10^4=144\cdot5^6$. Their central values are nonzero by the [oriented cubic factor comparison](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md) and its fixed rank-zero inputs. For a CM elliptic curve over $\mathbf Q$ the Hecke central value over its CM field for the chosen Grössencharacter is its modular central value over $\mathbf Q$. The other CM embedding conjugates the roles without changing nonvanishing. The central value at the trivial character of $G$ vanishes for $E$. The imprimitive values at this one fixed modulus remove only finitely many factors of the primitive central values. Each omitted factor at a good ideal $\mathfrak l$ is nonzero because the Frobenius has absolute value $\sqrt{N\mathfrak l}<N\mathfrak l$. The $(11)$-smoothing is likewise nonzero at each character since $121>11$.

At every rational inert $p$ unramified in $A$, rational Frobenius in $\operatorname{Gal}(A/\mathbf Q)=S_3$ is a transposition. Its square is one, so the unique prime $(p)$ of $K$ splits completely in $A/K$. Arithmetic Frobenius on $E$ over $\mathbf F_{p^2}$ is $[-p]$. For each of the three characters $\nu$ the study Euler in the central imprimitive value is therefore
$$
                 1-\bar\psi((p))\,\nu((p))/(Np)=1+1/p.
$$
Here the Hecke character in the numerator is the weight-one numerator (the Frobenius eigenvalue), with inverse reciprocity giving the same value at the trivial element of $G$.

Choose a $K$-rational Betti generator and the algebraic de Rham basis from the fixed invariant differential. These are bases of fixed rational one-dimensional CM spaces. The corresponding Betti lattice is a rank-one projective $\mathcal O_K$-module; comparison with the Tate realization of the fixed elliptic curve takes its $p$-completion to the integral Tate lattice. Consequently a fixed choice of Betti generator and the corresponding generator of the twisted Kummer line are integral bases outside the primes of their fixed lattice index. Changing to any native integral basis at such a prime multiplies all entries by one $u_p\in\mathcal O_{K,p}^\times$. The analogous fixed differential changes its integral normalization at most at finitely many primes. Take the invariant differential throughout.

By [Kato, Proposition 15.9, following (15.8.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143), the full semilocal dual exponential is in the algebraic line $S(\psi)\otimes_K A$, before completion. For each $\nu$ its complex character coordinate, in the fixed period and Betti basis, is the imprimitive central value. The $p$-factor just computed is the same on every character. The fixed smoothing is a group-ring operator independent of $p$. Fourier inversion over the three characters is injective in characteristic zero. Hence there is **one element** $x\in A$ such that at every such $p$ the original integral singular evaluations are
$$
         d_{g,p}=p\exp^*\operatorname{loc}_v(g z_A)
                    =u_p(p+1)\iota_p(gx),\qquad g\in G.                 \tag{1}
$$
One may fix $x$ by using a single inert prime, dividing the algebraic tuple by its common Euler factor in the fixed Betti marking, and then applying the character identity to all other primes. The two nontrivial character components guarantee $x\ne0$, and the trivial component gives $\sum_g gx=0$.

Choose the prime of the normal field $A$ over each inert $p$ so that rational Frobenius is the **same** complex conjugation $c$. This is possible since all transpositions are conjugate. Then $\overline{\iota_p(y)}=\iota_p(cy)$ on the completion $K_p$ for every $y\in A$. In a fixed compatible complex embedding the algebraic number
$$
                           S_0=\sum_{g\in G}(gx)c(gx)
$$
is the strictly positive sum $\sum_g|\iota_\infty(gx)|^2$. Only the finitely many rational primes dividing its numerator or denominator can change its being a unit. Equation (1) now gives
$$
                \sum_{g\in G}d_{g,p}\overline{d_{g,p}}
                 =N_{K_p/\mathbf Q_p}(u_p)\,(p+1)^2\,\iota_p(S_0)
                           \in\mathbf Z_p^\times.                       \tag{2}
$$
This proves uniform primitivity at all sufficiently large inert primes by a fixed algebraic integer denominator argument.

## Applicability of the two-place construction to this cubic field

For clarity the fields in the [two-place cup](../notes/2026-12-11-a-positive-robert-trace-and-a-two-place-weil-cup-of-arbitrarily-large-order-at-the-study-prime.md) were initially obtained from the one-sided counting construction. Here it suffices to check the prime selection and the local identity directly at the fixed cubic field. The moduli for $A$ and the torsion field may share old primes. At an inert prime of good reduction the CM Lubin–Tate character of inertia at $K_p$ maps onto the full $\mathcal O_{K,p}^\times$ on $T_pE$ (an unramified twist does not affect inertia). Therefore $K(E[p^{a+1}])/K$ is totally ramified at this prime and has no nontrivial subextension unramified there. It is linearly disjoint from $A/K$. In particular the full Cartan including the central scalar $2$ remains available over $A$. Put $L=K(\mathfrak m_0(p^a))$ with the old and study modulus multiplied, and put $F=A K(E[p^{a+1}])$. The degree $[FL:F]$ is prime to $p$ outside a fixed finite set: $K((p^a))$ is in the Tate field by CM theory, the old ray field has fixed degree, and the CRT units cost only powers of six. Take the conjugate ray field as well if required for rational normality.

The singular row (1) gives, on the translates of $z_A$, a functional at the one fixed study place killing the whole usual group. Enlarge to the module spanned by the full usual group and all conjugate translates. Its joint translation image on $G_F$ is the full linear dual with values in $E[p^a]$ by the central scalar, the full Cartan and finite duality as in [the full-array construction](../notes/2026-12-11-independent-singular-residues-of-one-derived-robert-class-with-the-full-usual-selmer-group-locally-zero.md). Use that construction to choose $\lambda$ split in the old and study ray with determinant $1+p^a\bmod p^{a+1}$, and with exactly (1) as the finite Frobenius row in one consistent basis at $\lambda$. The radical $p^{1/p^a}$ can simultaneously be fixed: over the common abelian ray compositum the additional Kummer translations transform by $4$ under the scalar $2$, while the Selmer translations transform by $2$. Their common quotient is zero, as proved in the two-place cup construction. This prescribes the trivial Artin value of $(p)$ in the degree-$p^a$ ray at $\lambda$.

The Hilbert 90 calculation at the actual new ray, the reduction through the connected $\lambda$-kernel, and the unnormalized transfers depend only on splitting of $\lambda$ in $L$ and the original Robert distribution. They apply unchanged to $A\subset L$: the singular row of $\kappa_{A,\lambda}$ is the negative of the chosen finite Frobenius row. Thus the invariant at $\lambda$ of the Weil cup in the statement is a unit times the numerator in (2) divided by $p^a$. At the good places away from $p,\lambda$ both classes are unramified, including at $\bar\lambda$. At each bad prime the local field of $A$ is now fixed. Its local elliptic group has finite prime-to-residue-characteristic torsion. Hence outside a further fixed finite set $E(A_w)[p]=0$ there. The Weil self-duality and the local Euler characteristic give $H^1(A_w,E[p^a])=0$. The sum of all the Brauer invariants therefore gives the opposite invariant at the unique study place, completing the proof.

The trivial-character coordinate of the **linear** Robert class is zero throughout. The two nontrivial cubic components, supplied by $E_{22500}$ and $E_{144}$, account for (2). In particular (2) is a fixed-motive horizontal nonvanishing statement for a quadratic pairing in the Weil center. It does not bound the trivial-component usual Selmer group of $E_{225}$.
