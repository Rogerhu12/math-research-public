# R1944 — One rational three-torsion reference and the exact usual ideal at both types of study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md)。以下保留全部证明正文。

# One rational three-torsion reference and the exact usual ideal at both types of study prime

Use
$$
 E:y^2=x^3+225,\qquad R_+:y^2=x^3+5625,\qquad C:y^2=x^3+9,
               \qquad K=\mathbf Q(\sqrt{-3}).
$$
The curve $R_+$ is the rank-zero reference of [the complete signed operator](R1510-the-full-signed-comparison-operator-and-its-first-p-triangular-reads.md), whose primitive CM central value is nonzero. The arithmetic and analytic ranks of $E$ are two. The old reference $y^2=x^3-1800$ is used in the cited comparison proofs. In this note the subscript $+$ always specifies the displayed different reference.

There are fixed algebraic tables, with fixed denominators, giving the original rational diagonal row $f_E$, a rational diagonal row $f_+$ with $f_+(1)=1$, and a crossed row $f_C$. For **every sufficiently large study prime** $p$, split or inert in $K$, take any nonempty even set $S$ of different inert auxiliary primes with $p^h\mid t+1$ for all $t\in S$. Write $M_E(S),M_+(S)$ for the complete diagonal mixed moments, using the full first sphere and the full ray $p$-group at every letter. Then
$$
 M_+(S)\in(\mathbf Z/p^h)^\times
       \quad\Longrightarrow\quad
 (M_E(S))=\operatorname{Fitt}_{0,\mathbf Z/p^h}\mathcal S_h(S),     \tag{1}
$$
where $\mathcal S_h(S)$ is the usual rational $p^h$-Selmer group with transverse conditions at $S$, exactly as in [the inert exact ideal theorem](../notes/2026-12-11-the-exact-usual-fitting-ideal-of-each-full-inert-mixed-coordinate.md). Thus the point determinant formula and the full primary profile of [R1934](../notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md) hold at both study-prime types with this reference. The simultaneous full-depth construction of [R1940](../notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md) also holds for an arbitrary finite set of sufficiently large study primes of either type.

## 1. The fixed cubic crossed packet

Write $\psi_n$ for the arithmetic Hecke character of $y^2=x^3+n^2$. Cubic twisting gives
$$
        \psi_{15}=\psi_3\Omega,\qquad
        \psi_{75}=\psi_3\Omega^{-1},\qquad \Omega^3=1 .             \tag{2}
$$
Here $\Omega=\psi_{15}/\psi_3$ is the nontrivial finite anticyclotomic cubic character for the ratio five. The product relation follows since $15\cdot75/3^2=5^3$. It includes the old marking at three. The character is trivial on rational ideles and supported at the old primes. Use $\operatorname{AI}_K(\psi_3/\sqrt{\operatorname{N}})$ with old toric character $\Omega$, choosing the inverse convention if needed. Its two primitive CM Rankin factors, in opposite auxiliary twists, are those of $E$ and $R_+$.

All three rows can be transferred to the quaternion algebra ramified at $3,\infty$. Here is a local check of the crossed packet. The local root numbers of $E$ and $R_+$ agree everywhere. At two their coefficients are odd squares and hence sixth powers in $\mathbf Q_2$, so their local representations agree. At five their tame cubic characters are inverse nontrivial characters, trivial on rational residue scalars. The trace-line calculation of the local Gauss sum gives the same value for both characters, since their value on the trace-zero line is one and their uniformizer values agree by the common rational central restriction. Thus the local root numbers agree at five. They agree at every good place and at infinity. At three equality follows from the product formula and the two global positive signs, recorded for this reference in R1510. The local Rankin sign for the crossed pair is consequently one everywhere. Since $\Omega(-1)=1$, the criterion of [Cai–Shu–Tian §3A](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) gives the quaternion sign $\eta_K(-1)$. This is precisely the algebra just stated, as in the diagonal calibration.

At old places take the complete trivial torus lines for the diagonals and the complete $\Omega$ line for $C$. At all other finite places take the spherical line. Local multiplicity one gives a nonzero one-dimensional line in each automorphic representation. On a sufficiently small common old level the good Hecke equations are rational and the torus-character equations are algebraic. Hence the diagonal rows can be chosen rational and the crossed row in a fixed number field. Normalize $f_+(1)=1$ using the nonzero central reference value and class number one, and retain exactly the original normalization of $f_E$.

The rational torus normalizer interchanges $\Omega$ and $\Omega^{-1}$. Coefficient conjugation has the same action since $C$ is a rational curve. Their composite is an antilinear involution on the old one-dimensional line. Rescale it once to make the two actions agree. Thus centered crossed arrays satisfy $\overline{\Theta_C}=\Theta_C^\iota$, where $\iota$ inverts all labels. The diagonal arrays have the analogous fixed normalizer signs. All fixed rescalings have only finitely many prime divisors.

The constants comparing these three Waldspurger identities with the marked Robert identities are fixed nonzero algebraic numbers. The only issue beyond the old quadratic comparison is that the three adjoint representations can differ. Their critical CM adjoint values are algebraic multiples of the corresponding CM periods squared, by [Bannai–Kobayashi, Corollary 2.11](https://arxiv.org/pdf/math/0610163), the classical Damerell theorem. The unitary adjoint values at one are nonzero by the zero-free line for the nontrivial Hecke character, and the quadratic factor is nonzero. Petersson pairings of the fixed definite rows are algebraic finite class sums. Finally the three curves are isomorphic over $\overline{\mathbf Q}$, so their Néron CM period ratios are algebraic up to the fixed ideal markings. The archimedean factors are the same. These observations pay the ratios of the constants without a nonzero central value of $E$ or $C$. Calibrating the diagonal constant for $R_+$ at the empty conductor pays their absolute value in the original algebraic coordinates. We exclude the finite prime support of these constants and the fixed row denominators once and for all.

## 2. All three curves are nonanomalous

Each displayed curve has the rational point $(0,n)$ of order three. For a good prime $p>3$, reduction injects this torsion. If $p$ divided the number of residue points, Hasse's bound for sufficiently large $p$ would force that number to be exactly $p$. This contradicts divisibility by three. Thus
$$
       p\nmid\#E(\mathbf F_p)\#R_+(\mathbf F_p)\#C(\mathbf F_p)      \tag{3}
$$
at every sufficiently large good prime, including the ordinary primes. The same nonanomalous assertion persists over any unramified extension of $p$-power degree, since an eigenvalue becoming one on a $p$-power over the residue field was already one.

For split study primes, choose one CM factor over $K$. Its usual local conditions equal full at one of the two study places and zero at the other, after the finite exclusions in (3). The local quotient at the latter is free of rank one, and $p\exp^*$ in the fixed differential coordinate is an integral surjection with that usual kernel. This follows by duality with the point lattice $p\mathbf Z_p$, since the trace pairing on the unramified completion is unimodular. The absence of local invariants and dual invariants makes the assertion exact after reduction. At inert $p$ use $p\exp^*/(p+1)$ as before. These normalizations differ from primitive interpolation only by group-ring units. In the split case their study Euler factor has augmentation $\#A(\mathbf F_p)$ for $A=E,R_+$, hence is invertible by (3). This is the local calculation of [the two-type comparison](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md).

## 3. The common sign at both study-prime types

Let $G=\prod_{t\in S}G_t$ be the product of the full ray $p$-groups, $X_t=\sigma_t-1$, and $X_S=\prod X_t$. Form the two full Robert arrays $Z_E,Z_+$ and project them in characteristic zero by
$$
             Z_A^\circ=\prod_{t\in S}(1-N_t/|G_t|)Z_A,\qquad
                            N_t=\sum_{g\in G_t}g .
$$
These arrays are integral. Omitting letters contributes their factors $1+1/t$ to the pushforward, since each rational inert prime splits in every other ray factor. These factors cancel the displayed denominators. Every nonempty correction has zero coefficient at $X_S$ modulo $p^h$, since $[X_t]N_t=\binom{|G_t|}{2}$ is divisible by $p^h$. This argument applies at both types of study prime, retaining the invertible ordinary study factors from Section 2.

At auxiliary characters nontrivial at every letter, use (2) and the fixed old comparisons. The unaveraged local factor is $t$ at each letter for all three packets, as in the original two-prime calculation. On the omitted-character loci both sides vanish after the indicated projection. Fourier inversion gives
$$
 \Theta_{AB}\Theta_{AB}^{\dagger}
       =\mathcal U_{AB}\left(\prod_{t\in S}t\right)
                      Z_A^\circ (Z_B^\circ)^\iota ,
                   \quad AB=EE,++ ,E+ .                          \tag{4}
$$
The symbol $\Theta_{E+}$ means the crossed table $\Theta_C$, and $\dagger$ includes coefficient conjugation. Every $\mathcal U_{AB}$ has unit augmentation by Sections 1 and 2. We also have the unsquared comparison
$$
                    \Theta_C\Theta_C^\iota
                              =c\,\Theta_E\Theta_+                 \tag{5}
$$
with a unit $c$ at every allowed study prime.

We give the full change needed in the common-sign proof. For inert study primes the signed even-radius recurrence and the value at zero are unchanged, since all three adjacency eigenvalues are zero and the old cubic character is trivial on the rational generator at $p$. The normalized value at zero is $(p+1)\Theta_A$. For split study primes put $\eta=\Omega(\mathfrak p)$ at a chosen orientation, and write $\alpha$ for the unit root of $C$. Then
$$
             \alpha_E=\eta\alpha,\qquad
             \alpha_+=\eta^{-1}\alpha,\qquad
             \alpha_E\alpha_+=\alpha^2 .                           \tag{6}
$$
Let $s\in G$ be the auxiliary-label translation made by a horizontal apartment edge. The horizontal multipliers are $s$ for both diagonals and $\eta s$ for the crossed row. Reversing conventions replaces $\eta,s$ by their inverses. The ordinary recurrence of [R1922 §1](../notes/2026-12-11-ordinary-sign-rigidity-and-the-single-missing-digit-at-an-anomalous-reference-prime.md) gives
$$
 F_A(0)=e_A\Theta_A,\qquad
   e_A=(1-\alpha_A^{-1}L_A)(1-\alpha_A^{-1}L_A^{-1}),
$$
with $L_E=L_+=s$ and $L_C=\eta s$. By (6),
$$
                          e_Ce_C^\iota=e_Ee_+ .                    \tag{7}
$$
All these factors have unit augmentation by (3). The ordinary scale factors at primitive wild characters also cancel by (6).

For either study type, multiplying opposite crossed Waldspurger identities and comparing with the two diagonals therefore gives a square identity for the corresponding wild power series, with a fixed algebraic unit scalar. This uses the same four primitive CM values, including zero values, and all the extra inert factors cancel separately. At each fully ramified auxiliary character it holds on infinitely many wild characters and hence as a power series by Weierstrass preparation.

To choose the same square root on all auxiliary characters, divide every zero-marginal series by $X_S$ in the ring
$$
                       O'[X_t:t\in S]/(N_t:t\in S)
$$
for a common finite coefficient ring $O'$. Every fully ramified auxiliary specialization has the same residual map $X_t=0$. Both divided diagonal series have nonzero images at this map. The proof of [the simultaneous mixed-series theorem](../notes/2026-12-11-simultaneous-transcendence-under-finite-translations-of-all-even-inert-logarithm-sets.md) applies to $f_+$ as well. Its old full-torus level has the same norm quotient. Its value one at the positive base class and a good inert adjacency of eigenvalue zero show that it is nonconstant on the positive component modulo every sufficiently large $p$. Differences of translates of each logarithm span the augmentation space on the complete first sphere, so inserting each letter preserves this nonconstancy. Cornut–Vatsal on the study ray then gives a nonzero mixed series, using the even signed normalization at inert $p$ and the ordinary edge normalization at split $p$. Only these two separate nonvanishing assertions are needed here.

Consequently the product of the two divided diagonal series is nonzero modulo the maximal ideal. Reducing the two possible square-root identities there forces a single sign for every auxiliary character. Multiplying back and specializing the wild variable to zero proves (5), by cancelling $(p+1)^2$ in the inert case or (7) in the split case. It places no bound on $|S|$.

Taking coefficient $X_S^2$ in (4) and (5), the zero marginals force one power from each factor at every letter. The cyclic relations have no coefficients through degree two modulo $p^h$. The normalizer turns the crossed conjugate mixed coefficient into the same coefficient up to a unit. Thus if $z_A=[X_S]Z_A$, these identities give
$$
                       M_+^2\sim z_+^2,\qquad
                       M_E M_+\sim z_E z_+ \pmod {p^h}.            \tag{8}
$$
Here $\sim$ means equality up to multiplication by an invertible coefficient. In particular a unit $M_+$ gives a unit $z_+$ and $(M_E)=(z_E)$, preserving the full depth.

## 4. The exact usual lattice and simultaneous choice of primes

For either study type the actual canonical Robert Kolyvagin system for $E$ is a basis at each finite precision. Apply the high-weight descent of the exact ideal theorem. At split $p$ take one integral CM factor and the congruent weight $1+(p^2-1)p^{h-1}$. Congruence of characters holds here too. The same Johnson-Leung–Kings determinant and absolutely convergent high-weight value give a high-level basis. Some higher component has a unit evaluation, which descends on its image and extends by self-injectivity. This proves primitivity of the actual low-level system. The finite core hypotheses use the nontrivial residual CM character, the cyclotomic direction and the same vanishing local terms at the fixed bad places.

Extend any auxiliary product to a relaxed core. The singular rows at its added primes, the finite projections along the transverse lines at $S$, and the surjective study quotient of Section 2 form the square localization matrix of the exact ideal theorem. Its determinant generates the zeroth Fitting ideal of its kernel, and is the actual scalar $z_E$ up to a unit, by the Stark transition and regulator. All raw derivative corrections on $S$ vanish because the cross Frobenius elements are trivial there. At inert $p$ the kernel is the unramified scalar extension of $\mathcal S_h(S)$. At split $p$, restriction to $K$ decomposes into the two CM factors interchanged by conjugation. Taking either factor identifies the kernel with $\mathcal S_h(S)$ itself, by restriction and corestriction at the quadratic extension and the ordinary local conditions. Thus (8) gives (1) over $\mathbf Z/p^h$.

The usual reference group is zero for all sufficiently large $p$, by its rank-zero CM central value. Its canonical group is a line with primitive empty Robert class. At an inert auxiliary prime where that class has nonzero finite value, its one-letter class is transverse and finite at the study place. Indeed all the primitive one-letter values have negative sign, so the full Robert array is a multiple of the norm. Its derivative has zero study functional. Normalize these one-letter classes by the rational local Tate pairing. Global duality gives the alternating matrix of their cross evaluations, just as in [the reference sequence construction](../notes/2026-12-11-one-infinite-sequence-with-every-even-reference-moment-primitive-and-arbitrary-selmer-rows.md).

The independent Chebotarev prescriptions there and in R1940 remain available. At split study primes work with both CM characters over $K$ before imposing rational conjugation. They and their reference counterparts are pairwise distinct except for the prescribed conjugate pairs. The reference differs by the nontrivial cubic character of five, unramified at study inertia. That character remains nontrivial modulo $p$, and study inertia excludes its identifying a character with the opposite CM component. Central-scalar restriction to the common abelian torsion field is injective, giving the same joint independence of point rows and reference classes. Exact split depths are imposed by an element $(1+p^H b,1)$ in the two local unit factors, with $b$ a unit, followed by complex conjugation. Its rational determinant is $-1-p^H b$. At inert study primes use the norm construction in R1940. The targets at different study primes have coprime orders, so the choices are simultaneous.

This supplies one infinite auxiliary sequence for any finite list of either study type with all even reference moments units and all the required point rows. The alternating graph proof of the primary profile is over the rational local Tate pairing and is independent of the study-prime type. Therefore every admitted pair has truncated valuation
$$
 v_{p,h}(M_E(q,r))
    =\min\left\{h,\log_p|\Sha(E/\mathbf Q)[p^\infty]|
                         +2v_{p,h}(\det F_{q,r})\right\}.
$$
This equality includes an infinite usual primary. It extends the range of the exact original test. Establishing nonzero original moments at some depth for infinitely many different study primes is still necessary.
