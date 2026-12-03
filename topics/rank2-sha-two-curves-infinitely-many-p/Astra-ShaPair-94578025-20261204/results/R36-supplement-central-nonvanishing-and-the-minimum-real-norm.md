# R36 supplement — Central nonvanishing and the exact minimum of the original real norm

**Status: proved intermediate result.** For each sufficiently large fixed study prime p, [R36](R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md) supplies a positive-density set of the same inert auxiliary primes q for both original curves. On this set all nontrivial order-p Dirichlet twists of both curves have nonzero central complex L-value. The actual trace kernels have finite entire usual Tate–Shafarevich groups. In the real, symmetrized original Mazur–Tate convention of [R31](R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md), with the degree-p quotient, one has

$$v_p N_{\mathbf Q(\zeta_p)^+/\mathbf Q}(S_{d,q}(\chi))=t_d/2,
\qquad t_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).\tag{1}$$

For arbitrary good inert q with p dividing q−1 for which that norm is nonzero, its valuation is at least t_d/2. Thus (1) is the actual simultaneous minimum, not a proposed nonvanishing hypothesis. The unknown t_d is retained; nothing here bounds it by 2 as p varies.

## 1. From the constructed usual finite group to the CM rational complex

Retain M, B_d and varpi from R36. Put K=Q(i), L=K(zeta_p), and A=(B_d)_K. The quadratic (-1)-twist of E_d is isomorphic to E_d over Q: its short equation has zero constant coefficient and the x coefficient is unchanged by the quadratic twist parameter -1. Twisting commutes with the constant trace-kernel lattice. Therefore B_d^{(-1)} is isomorphic to B_d. For odd p, restriction and corestriction identify the two eigenspaces of the usual p-primary Selmer group over K with the usual groups over Q for B_d and B_d^{(-1)}. This assertion holds for the actual local Kummer images: after degree-two restriction these images descend by the same invariants argument as the local points. R36 consequently gives finiteness of A(K) and of Sha(A/K)[p^infinity]. Isogeny to the dual preserves these finiteness assertions.

The full K-endomorphism ring of A is O_L. Indeed its descent lattice over KM is the augmentation ideal of Z[C_p], isomorphic to Z[zeta_p]. All geometric endomorphisms of the original elliptic curve are defined over K. The centralizer of the irreducible cyclic action in Mat_{p-1}(K) is K(zeta_p), and multiplication by Z[i,zeta_p] is already integral on the augmentation lattice. This order is O_L, since the discriminants 4 and p^{p-2} are coprime; the endomorphism order cannot be larger than the maximal order. Thus A is K-simple, has CM by L with [L:Q]=2 dim A, and its CM type is induced from K.

For a place w of L above p, let V be the corresponding component of T_p(A^t) tensor Q_p. It is a one-dimensional L_w-representation. The rational usual finite-condition complex vanishes under the preceding algebraic finiteness assumption. The local quotient complexes away from p vanish rationally, and at p the quotient is concentrated in degree one, where the dual exponential is the differential-space isomorphism. As the CM type is induced from K, this differential space has L_w-dimension one. Thus, for a finite set S containing all relevant bad primes and p,

$$D_0=R\Gamma(\mathcal O_K[1/S],V)\simeq L_w[-1],\qquad
\exp^*\circ\operatorname{loc}_p:H^1(D_0)\xrightarrow{\sim}\mathcal D_w.\tag{2}$$

These are precisely the rational consequences of Burungale–Flach, Proposition 2.1(a), Lemmas 1–2 and the proof following their equation (10). We use these algebraic implications, which assume finite usual groups, rather than their later Proposition 4.1, whose stated hypothesis is analytic nonvanishing. Source: [Burungale–Flach, Cambridge J. Math. 12 (2024), 357–415](https://doi.org/10.4310/CJM.2024.V12.N2.A2), [authors' v3, §2.1 and §4](https://arxiv.org/pdf/2206.09874).

## 2. The determinant basis specializes without losing the elliptic-unit element

Let phi be the Serre–Tate character in the conventions V=V_{L_w}(phi)(1) of Burungale–Flach §4.4. Use their two-variable algebra Lambda_O, finite character chi_0, specialization kappa of equation (39), and the actual elliptic-unit element z=z_{p^infinity f}. Choose f divisible by both conductor ideals appearing there. Their Theorem 4.1 identifies z with a basis of the inverse determinant of the perfect global complex. It requires f_{chi_0} dividing f, with no exclusion of order-p finite characters. The condition excluding p from the finite torsion degree occurs only in Remark 7's comparison to an earlier formulation; it is not a hypothesis of this theorem.

Localize Lambda_O at the prime ker kappa, writing R for this local ring, k=L_w for its residue field, and D for the localized perfect complex. Derived specialization and (2) give

$$D\otimes_R^{\mathbf L} k\simeq k[-1].\tag{3}$$

Here is the required commutative-algebra step, including the possible determinant/cohomology issue. Take a bounded finite free representative of D. Whenever a differential has a unit entry, change bases to isolate this entry as 1; the complex equations then make the corresponding consecutive rank-one summands a contractible direct summand. Remove it. The bounded ranks decrease, so the process terminates with every differential entry in the maximal ideal. Its reduction modulo that ideal has zero differentials, so the dimension of each graded term is the dimension of the corresponding derived-fiber cohomology. Equation (3) forces a single rank-one term in degree one and no terms in other degrees. Hence

$$D\simeq R[-1],\qquad \det_R^{-1}D\simeq H^1(D),\tag{4}$$

compatibly with the same generic determinant/cohomology identification used in the main conjecture. In particular the determinant basis z is now a basis of the free rank-one R-module H^1(D); it cannot acquire a zero or a pole under (3). Its reduction is nonzero in H^1(D_0).

This reduction is the actual specialized elliptic-unit element z_{p^infinity f}(gamma), not a characterwise rescaling. Burungale–Flach identify it immediately after equation (39), before imposing the nonzero hypothesis in their Lemma 8. Alternatively work first with an auxiliary smoothed elliptic unit: take a good ideal a of norm greater than one, prime to the conductors. The smoothing denominator Na−sigma_a has a nonzero value at this weight-one specialization, since the relevant complex absolute value of the specialized character is (Na)^{1/2} or (Na)^{-1/2}, never Na. It is therefore a unit in R. Base change of the actual smoothed cohomology class followed by division by this unit commutes with specialization, proving the same identification directly.

The reciprocity formula of Burungale–Flach Proposition 3.1 applies without a nonvanishing assumption: the period of the dual exponential of this specialized class equals the corresponding incomplete central L-value times gamma. By (2) and (4) the class and its dual exponential are nonzero, and the period map is an isomorphism. This incomplete central value is nonzero. Its removed Euler factors are nonzero: at a good place the weight-one Frobenius absolute value precludes a root equal to the place norm or to 1 at the indicated central Euler factor, and a ramified one-dimensional character contributes no Euler factor. The primitive value is therefore nonzero. Their Remark 6, or the same argument at each embedding, gives nonvanishing of every complex component.

## 3. Apply it to the actual order-p twists

Diagonalizing the actual augmentation lattice over Q(zeta_p) gives by Artin formalism

$$L(B_d/\mathbf Q,s)=\prod_{j=1}^{p-1}L(E_d\otimes\chi^j,s),\tag{5}$$

where chi is any faithful character of Gal(M/Q). Over K both CM branches occur; the (-1)-twist is the same B_d, so L(A/K,s)=L(B_d/Q,s)^2. The nonzero component values established above imply that (5) is nonzero at s=1. Every individual factor in (5) is consequently nonzero there. This proves the claimed simultaneous central nonvanishing at the positive-density q of R36.

Now that analytic nonvanishing has been proved, Burungale–Flach Theorem 1.2 applies to A and gives finiteness of its entire usual Sha. Finiteness descends to B_d/Q: the restriction kernel is contained in H^1(Gal(K/Q),B_d(K)), a finite group since B_d(K) is finite. This uses no finiteness assumption on the original Sha(E_d/Q).

## 4. Read the minimum in the original rational modular symbol

We directly use the already registered full integral comparison in session Astra-ShaPair-83a984dc-20261204, [R35 rational modular-symbol supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md), commit 3c8f64fd2e558af9306d6c8fb7275f43bb142fba. Its same degree-p trace kernel and usual local conditions give, whenever its real integer norm R_{q,p} is nonzero,

$$\log_p|\Sha(B_d/\mathbf Q)[p^\infty]|
 =2v_p(R_{q,p})-(p-1)v_p(D_d),\tag{6}$$

with D_d the fixed rational modular-symbol denominator. That result proves all Néron differential, Betti lattice and component factors in (6); these are not newly assumed to be units here. The constructed q have nonzero norm by (5). Omit the finitely many p dividing D_d. R36 makes the left side of (6) exactly t_d, proving (1). The true symmetrization in R31 and that in the quoted result differ at most by its displayed fixed denominator and the same period convention; those constants are p-units. Thus their real-norm valuations are identical. The unique symmetric normalization also follows directly from the odd-order square-root translation used in the R31 real-division supplement.

For an arbitrary good inert q with nonzero real norm, the same cited usual identification gives Sel_p(E_d/Q)=Sha(B_d/Q)[varpi]. The order of a finite O-module is at least p to the dimension of its varpi-socle: if its elementary divisors are O/(varpi^{b_i}), that dimension is their number and its logarithmic order is their sum. Hence the left side of (6) is at least t_d. This proves the stated lower bound and the actual minimum, attained simultaneously on the R36 positive-density family.

The conclusion controls a moving auxiliary object for every fixed p. A value t_d greater than 2 is entirely compatible with it. An infinite set of p with one original usual primary group finite remains unproved.
