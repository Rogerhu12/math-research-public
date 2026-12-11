# R1931 — The exact usual Fitting ideal of each full inert mixed coordinate

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-usual-fitting-ideal-of-each-full-inert-mixed-coordinate.md)。以下保留全部证明正文。

# The exact usual Fitting ideal of each full inert mixed coordinate

Use $E:y^2=x^3+225$, $R:y^2=x^3-1800$, $K=\mathbf Q(\sqrt{-3})$. Let $p$ be a sufficiently large inert study prime and $S$ any nonempty finite **even** set of distinct inert rational auxiliary primes with $p^h\mid t+1$ for every $t\in S$, $h\ge1$. Use full cyclic ray groups at each letter. Let $M_E(S),M_R(S)$ be the two bounded-alphabet diagonal moments of [the infinite sequence theorem](../notes/2026-12-11-one-infinite-sequence-with-every-even-reference-moment-primitive-and-arbitrary-selmer-rows.md), with each log a surjection onto $B=\mathbf Z/p^h$.

Write $\mathcal S_h(S)$ for the Selmer group of $E[p^h]$ over $\mathbf Q$ with **usual** local conditions, changing just the places in $S$ to transverse. Here the transverse condition is defined after restriction to $K_t$, as the kernel of restriction to the local extension in the full ray $p$-field at $(t)$. Thus every letter reads the same local line regardless of the other letters. We prove
$$
    M_R(S)\in B^\times \quad\Longrightarrow\quad
    (M_E(S))=\operatorname{Fitt}_{0,B}\mathcal S_h(S).            \tag{1}
$$
In particular the valuation, with zero assigned $h$, equals
$\min(h,\log_p|\mathcal S_h(S)|)$. This works throughout the sequence in the cited theorem and at every permitted depth. It does not require prior finiteness of the usual primary group.

## 1. The actual Kolyvagin system is a basis at every precision

Put $O=\mathcal O_{K,p}$, $A=O/p^h$, and use the CM rank-one lattice $T$ of $E$ over $K$ with the orientation $O(\chi_{\rm cyc}\psi^{-1})$ of [R1452](R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md). Use its canonical structure, full at $p$, and the full prime set there. We use the checked hypotheses and the high weight construction in the section on the actual Robert system and its first Fitting ideal of R1452. For clarity we give the extra descent for **generation**, since the first Fitting ideal alone might be zero.

Use the numbering of [Burns–Sakamoto–Sano II, preprint](https://arxiv.org/pdf/1805.08448), abbreviated BSS. Take $k=1+(p^2-1)p^{h-1}$ and $T_k=O(\chi_{\rm cyc}\psi^{-k})$. By the cited construction the actual smoothed system at weight $k$ is a basis modulo $p^N$ for any $N$ exceeding both $h$ and the length of the finite $H^2$ there. The input is the single-character determinant of Johnson-Leung–Kings on the same tower and the nonzero absolutely convergent value at weight $k$. The empty-index ideal there is still nonzero at $N$ and agrees with that of a basis. We use this argument only at auxiliary conductor one to recognize the high-weight basis.

By BSS Theorem 5.2(iii) at that level, choose an index size at least the number of generators of the finite dual Selmer module. Its higher Fitting ideal is the unit ideal. Some component of this actual system therefore admits a linear evaluation which is a unit. Keep that particular squarefree product of primes. Its primes remain admissible at level $h$ and the full ray groups do not change. The Robert classes before differentiation agree after reduction by the common twisting construction in R1452. The corrected systems agree as well. The same full derivatives, ray generators and Frobenius augmentation coefficients in BSS §6.3 are reduced, with the Euler polynomials congruent at every letter. Restriction identifies the descended derivatives uniquely by absence of invariants on the auxiliary $p$-extension.

The high-level linear evaluation descends modulo $p^h$ on the image. Indeed a class killed by coefficient reduction comes from cohomology with coefficients annihilated by $p^{N-h}$, hence its value belongs to $p^h O/p^N$. Extend the descended evaluation to the low-level transverse group by self-injectivity of $A$. The low component still admits a unit evaluation. Since the low Kolyvagin system module is free of rank one by BSS Theorem 5.2(i), this proves the asserted generation on the full low prime set. The product just used to descend generation need have no relation to $S$.

## 2. One square localization matrix

Let $n=\prod_{t\in S}(t)$. Temporarily one can use any size of $S$. Let $\kappa_n$ be the actual corrected class and take the integral local functional
$$
                   D_p=\frac{p}{p+1}\exp^*
$$
in the marked differential coordinate. As in [the two-prime calibration](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md) its local map onto $A$ has kernel exactly the usual condition. In fact the logarithm identifies the completed local points with $pO$, since reduction has order prime to $p$, the extension is unramified and the trace pairing on $O$ is unimodular. Duality and reduction give the assertion, with no local invariants or degree-two obstruction.

By BSS Theorem 5.2(i) the system is the regulator of a basis of Stark systems. Extend $n$ to $nm$ with the dual group strict at $nm$ zero and
$$
             L=H^1_{\mathcal F^{nm}}(K,T/p^h)
$$
free of rank $1+\nu(n)+\nu(m)$, where $\mathcal F$ is canonical and the superscript relaxes all indicated places. This is the cofinal relaxed core property in BSS Hypothesis 4.2. One can kill the residual dual by adjoining admissible primes successively, using the central scalar restriction and Chebotarev as in R1452. The canonical conditions and their duals are cartesian, including the full and zero conditions at $p$. The core rank is one. The primes of $m$ need not be rational inert primes.

By BSS Theorem 4.6(i) the Stark component at $nm$ is a generator of the determinant of $L$ after choosing local bases. Consider the following rows on $L$.

* At each prime of $m$ take singular projection, with kernel the finite condition.
* At every prime of $n$ project onto the finite summand along the transverse summand, then use the finite–singular isomorphism and the fixed ray generator.
* Take $D_p$ of the localization at the study place.

These give a square matrix $P$. Up to a unit,
$$
                         \det P = D_p(\kappa_n).                    \tag{2}
$$
Indeed the transition from $nm$ to $n$ in BSS §4 contracts with the first list. The regulator at $n$ in §5.2 contracts with the second. Evaluation of the remaining rank-one class contracts with the last row. This calculation also works when the intermediate Selmer module is nonfree. In the exterior bidual the value on the restricted remaining rows is by definition the value on their lifts wedged with the transition rows. All the rows here already act on $L$, which is free.

The kernel is exactly the usual Selmer group over $K$ with transverse conditions at $n$. It is the scalar extension $A\otimes_B\mathcal S_h(S)$. Indeed the local ray kernel at each such place is stable under conjugation, the usual conditions commute with restriction and invariants for the quadratic extension, and the CM scalar action gives semilinear descent. Explicitly a unit of trace zero in $O$ exchanges the two conjugation eigenspaces. The rational group is the invariant part by restriction and corestriction. Smith form over $A$ gives equal zeroth Fitting ideals for the kernel and cokernel of a square matrix, including when its determinant is zero. Consequently
$$
                 (D_p(\kappa_n))=
                     A\operatorname{Fitt}_{0,B}\mathcal S_h(S).     \tag{3}
$$

## 3. Matching the full moment, including nonunit values

Write $G=\prod G_t$, $|G_t|=p^{k_t}$ with $k_t=v_p(t+1)$, $X_t=\sigma_t-1$ and $X_S=\prod X_t$. The first mixed coordinate is coefficient at $X_S$ modulo $p^h$. The axes and coefficients through degree two separately are unambiguous there by the cyclic relations. Choose generators compatible with the logs.

For each curve $C=E,R$ let $Z_C$ be the full Robert array of study functionals on all translates. The rational inert $p$ splits in this auxiliary product. Every cross Frobenius at another letter is trivial in its ray quotient, since the rational generator is a scalar there. Thus every determinant correction involving a moved letter vanishes by BSS §6.3. The raw product of the full derivatives computes the corrected class as in [the two-type calculation](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). In particular $z_E=[X_S]Z_E$ equals $D_p(\kappa_n)$ up to a unit by linearity. Write $z_R$ similarly.

For the characteristic-zero comparison replace each $Z_C$ by its projection
$$
              Z_C^\circ=\prod_{t\in S}(1-N_t/p^{k_t})Z_C,
                    \qquad N_t=\sum_{g\in G_t}g .
$$
The proof in §4 of the infinite sequence theorem applies to both curves. Omitting any set of letters contributes the product of their factors $1+1/t$ in the pushforward. This cancels all the displayed denominators in that summand. Moreover $[X_t]N_t=\binom{p^{k_t}}2$ vanishes modulo $p^h$, so every nonempty correction has zero first mixed coordinate at the required **full depth**. This proves integrality and preserves $z_C$.

Use the centered arrays $\Theta_E,\Theta_R,\Theta_{ER}$, the last before the signed trace. Let $\iota$ invert labels and $\dagger$ also conjugate coefficients. Over a common coefficient ring the two diagonal comparisons and the crossed comparison give
$$
     \Theta_{AB}\Theta_{AB}^{\dagger}
          =\mathcal U_{AB}\left(\prod_{t\in S}t\right)
                          Z_A^\circ (Z_B^\circ)^\iota ,
                   \qquad AB=EE,RR,ER.                             \tag{4}
$$
Here $\Theta_{CC}=\Theta_C$. The normalizations have unit augmentation. At a character nontrivial at every letter use the same primitive CM factorization and local calculation as for two letters. Each unaveraged factor restores $(t+1)^2$ against $t/(t+1)^2$, the old torus and period factors are fixed, and the odd-order characters are trivial on rational scalars and on the old ramified uniformizer. The omitted-character sides are both zero by the zero marginals and the projection. The crossed row is fixed by $\dagger$ in centered origins up to the fixed phase. Taking $[X_S^2]$ and using zero marginals thus gives, up to units, $M_R^2=z_R^2$ and $([X_S]\Theta_{ER})^2=z_E z_R$ modulo $p^h$.

We also have
$$
                     \Theta_{ER}\Theta_{ER}^\iota
                           =c\,\Theta_E\Theta_R                     \tag{5}
$$
with unit $c$. Here are the changes needed in [the common sign proof](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md). Use its even-radius signed series, retaining all the first spheres of $S$. The trace recurrence at $p$ commutes with each additional sphere. At fully ramified auxiliary characters the square comparison there uses (4)'s local factors at each letter on both sides and the identical primitive moving factor at $p$. It holds at all primitive wild characters of even radius and hence in power series. Divide each zero-marginal series by $X_S$ in the tensor product of the rings $O'[X_t]/(N_t)$ for a common coefficient ring $O'$. Every fully ramified auxiliary specialization reduces to the same map $X_t=0$. The divided diagonal series have nonzero images there by [simultaneous transcendence](../notes/2026-12-11-simultaneous-transcendence-under-finite-translations-of-all-even-inert-logarithm-sets.md), applied separately to these two even sets. Their product, with inversion on one factor, remains nonzero. This forces one common choice between the opposite square roots at all those specializations. Multiplying back, including the zero axes and evaluating the wild series at zero gives (5), as the two factors $p+1$ on each side are units. In particular this argument places no restriction on the size of $S$ relative to $p$.

Now $[X_S^2]$ in (5) gives $M_E M_R$ equal up to a unit to $([X_S]\Theta_{ER})^2$. If $M_R$ is a unit then $z_R$ is a unit by (4). Hence $(M_E)=(z_E)$ after the common scalar extension. Contract along the faithfully flat extension to $B$ and apply (3). This proves (1) without losing a factor of two in the valuation.
