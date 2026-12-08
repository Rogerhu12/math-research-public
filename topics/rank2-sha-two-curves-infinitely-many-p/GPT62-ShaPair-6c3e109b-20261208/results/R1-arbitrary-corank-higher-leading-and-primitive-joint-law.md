# R1 — Exact higher-depth leading law for arbitrary original Selmer corank, and its joint primitive minimum

**Proved intermediate result relative to the registered arithmetic inputs below.** Unlike the rank-two law in 4b0f8ac9 R1, this does not assume finite ground primary Sha. It uses the actual original usual Selmer presentation and its original period-normalized Mazur–Tate element. It is not horizontal nonvanishing.

## 1. Statement

Fix an eligible good odd study prime p, outside the fixed exceptional set of 93e06dda R3/R5 and the full upstairs Fitting comparison, and d=137 or 219. Write the *original* compact dual
$$
X_d=\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)^\vee
 \simeq \mathbf Z_p^{s_d}\oplus\bigoplus_{i=1}^{f_d}\mathbf Z_p/p^{a_{d,i}},
\qquad A_d=\sum_i a_{d,i},\quad t_d=s_d+f_d.
$$
Here A_d is the torsion length of the dual, even when the usual primary Sha is infinite; s_d=2 is equivalent to finite primary. The finite part A_d is not defined to be infinity when s_d>2.

For the full good inert auxiliary progression q=3 mod 4 with p^j exactly dividing q-1, put R=Z_p[C_{p^j}], I=(g-1). Let b_d be the actual coefficient of Theta_{d,q} in I^{s_d}/I^{s_d+1}, identified with Z/p^j by (g-1)^{s_d}. Put L_d=min(j,v_p(b_d))-A_d if A_d<j, and take a zero b_d to have truncated valuation j. In the following probabilities assume A_d<j. For n>=0 let T_n(m) be the determinant valuation tail for an n by n Haar-uniform symmetric matrix over Z_p, with T_n(m)=1 for m<=0, T_0(m)=0 for m>0.

Then on this full auxiliary progression (relative natural density):
$$
 \Pr(L_d\ge m)=T_{s_d}(m),\qquad 0\le m\le j-A_d. \tag{1}
$$
Both original colors have independent laws in (1), with different s_d,A_d allowed. In particular for each color the optimum has density
$$
 P_{s_d}=\prod_{i=1}^{\lceil s_d/2\rceil}(1-p^{-(2i-1)}). \tag{2}
$$
The statement includes the case of arbitrarily many genuine divisible Sha directions. The distribution of the actual free-block Smith invariants at any fixed depth a<=j is that of a uniform symmetric matrix over Z/p^a.

There is an additional joint law with the actual primitive-character minimum. Suppress d, let s=s_d, f=f_d, t=s+f, A=A_d. Let M be the event that each nontrivial primitive character (of each order p^k, 1<=k<=j) of the original Theta has valuation exactly t, normalized by v_{zeta_{p^k}-1}(zeta_{p^k}-1)=1. Define
$$
 \rho_n(\ell)=p^{-n(n+1)/2}{n\brack\ell}_p
      p^{(n-\ell)(n-\ell+1)/2}P_{n-\ell},
 \quad 0\le\ell\le n,
$$
where the Gaussian binomial counts ell-dimensional subspaces, and P_0=1. Put
$$
 Q_f(\ell)=
 \begin{cases}
 P_{f-\ell}\prod_{i=0}^{\ell-1}(1-p^{i-f})&\ell\le f,\\
 0&\ell>f .
 \end{cases}
$$
Then for 0<=m<=j-A,
$$
 \Pr(M\ \text{and}\ L_d\ge m)
   =\sum_{\ell=0}^{s}\rho_s(\ell)Q_f(\ell)T_\ell(m-\ell). \tag{3}
$$
The two colors' joint pairs in (3) are independent at fixed p,j. This is not a statement about a growing p or a growing j in the prime-counting limit.

## 2. Arithmetic inputs, and the canonical free block without finiteness

We use the usual square compact Selmer complex and its derived coefficient comparison of [93e06dda R3 §§1–2](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md), and the registered supersingular full Fitting equality of [6e9c41b7 R1 §§1–4](https://github.com/Rogerhu12/math-research-public/commit/8dc09b24dfcc5877e2a05d219c330a82c01cb9b7). For all allowed q, a square R-matrix D_R represents this complex in degrees 1,2 and
$$
(\Theta_{d,q})=(\det D_R),\qquad
D_0=D_R|_{g=1},\qquad\operatorname{coker}D_0=X_d .
$$
We also use the local usual dual-number comparisons of [4b0f8ac9 R1 §2](https://github.com/Rogerhu12/math-research-public/commit/8ed80bd13d4e9e97f1846d1b46736bdbbba31c8b), and its explicit cochain formula §§3–4. Those inputs are used with their stated scope; the full Fitting equalities and old local comparison are not independently reproved here.

Over Z_p put D_0 in Smith form, with s zero rows and columns. The determinant expansion with T=g-1 gives
$$
 \det D_R=T^s p^A\det B_{00}\pmod {I^{s+1}},
 \qquad D_R=D_0+T B(T),\quad B_{00}=B(0)_{\rm zero\ rows,zero\ columns}. \tag{4}
$$
This follows by taking a first-order entry in each zero row and constant diagonal entries in the remaining rows, exactly as R3 §4. In the presentation Z_p[T]/((1+T)^{p^j}-1), comparing degrees below s proves that T^s has order exactly p^j modulo I^{s+1}. Thus the block in (4) is needed only modulo p^j. The two generators of the same principal ideal are associates in the local ring R unless both are zero (in which case both leading coefficients vanish); hence (4) computes the truncated valuation of the original b_d. In particular if A>=j, the coefficient is zero for every q, with no distribution claim for a negative loss. The original Theta always belongs to I^s.

We make explicit an identification which does not require the primary Sha to be finite. Write S=Sel_{p^\infty}(E_d/Q) and S_div=(X_d/(X_d)_tors)^vee. It is the maximal divisible subgroup: it is divisible, its quotient in S is finite, and a divisible subgroup maps trivially to a finite p-group. As E_d(Q)[p^\infty]=0, the exact sequence for E[p^a] inside E[p^\infty] gives a canonical isomorphism
$$
 \operatorname{Sel}_{p^a}(E_d/\mathbf Q)\simeq S[p^a]. \tag{5}
$$
Indeed the global H^1 map is injective and its image is the p^a-kernel. Locally the preimage of the usual divisible-coefficient Kummer image is the usual finite Kummer image: the maps to H^1(Q_v,E_d)[p^a] commute with those into H^1(Q_v,E_d)[p^\infty], and the latter inclusion is injective. This is the local Kummer exact sequence, including any local torsion. Thus (5) holds with no local condition modified.

Passing to the inverse limit along multiplication by p on S[p^a] yields T_p S=T_p S_div: the inverse limit of a finite p-group along multiplication by p is zero. In the compact complex this limit is H^1(C_{Z_p})=ker D_0; the finite-coefficient identifications and their transition maps are the compact Kummer comparison, with inverse-limit exactness for the finite groups. Its image in Sel_{p^a} is precisely U_a=S_div[p^a], a free Z/p^a-module of rank s. On the row side, H^2(C_{Z/p^a})=X_d/p^a X_d. The dual of its free quotient (X_d/(X_d)_tors)/p^a is the same U_a by (5). Consequently the two canonical spaces of R3 §2, zero columns and dual free rows, coincide inside the ground Selmer group under the natural duality. This holds even when they are not generated by rational points; their quotient by the Mordell–Weil tensors can be nonzero.

Let a<=j and L=Z/p^a. In the dual-number coefficient ring L[epsilon]/epsilon^2, g maps to 1+epsilon. The connecting map on the usual complex is the first coefficient B(0). Its restriction to the columns U_a paired with the row-dual U_a is exactly the bilinear first obstruction form of 4b0f8ac9 R1 §2, up to the fixed orientation and invertible choices of bases. The cochain proof there uses only the local finite Kummer conditions of the two endpoint classes; rational-point origin is not used in that proof. The same finite-flat local group with unramified coefficient twist at p, ordinary or supersingular, supplies the exact local conditions and the symmetric obstruction pairing; at q and the old bad places local cohomology is zero and elsewhere the condition is unramified. Reduction to a=1 gives the full residual form on V=Sel_p(E_d/Q), of dimension t, paired by the same duality. The natural reduction of the higher form on U_a is the restriction of this residual form to U_1: the coefficient quotient and local Kummer maps commute, and the cochain connecting map reduces. Thus we can choose a common set of bases in which the higher free block is symmetric and its mod-p reduction is the upper left s-by-s block of the full symmetric residual form. Determinant valuations of (4) and of the residual presentation do not depend on these basis choices.

## 3. Joint actual cochain fibre at mixed coefficient depths

For each color choose a basis of T_p S_div and use its images x_i (i<=s) in the level-a group (5). Complete their reductions to a basis x_i (s<i<=t) of the original V at level one. These are actual usual classes. The residual classes are independent in V, even if s>2. This is the only independence needed; we never assert they are independent rational Mordell–Weil points.

We prove that the full residual form H and the higher free form H_a are jointly uniform on
$$
 \{(H,H_a)\in\operatorname{Sym}_t(\mathbf F_p)\times
 \operatorname{Sym}_s(\mathbf Z/p^a): H_a\bmod p=H|_{U_1}\}. \tag{6}
$$
For both colors the product of the spaces (6) is uniform. When a=1 the description just means the full residual form is uniform.

Here are the mixed-depth checks. Choose global normalized cocycles for all the indicated classes, and use the reductions of the higher cocycles in the level-one forms. At each common coefficient level the Weil cups of two usual classes vanish globally: all their local cups vanish by the usual Kummer orthogonality and Brauer–Hasse–Noether gives injectivity of the global Brauer group into the sum of local groups. Choose normalized primitives b_{il} of x_i cup x_l for free-free pairs at level a and other pairs at level one. For the residual free-free pairs use the reductions of the higher primitives. Reverse indices can be chosen by b_{li}=b_{il}+e(x_i,x_l), with e the additive Weil form. The indicated identity for coboundaries follows from expanding e(x_i(gh),x_l(gh)) using the cocycle equations. All cocycles and primitives factor through a finite Galois quotient. Take S_old to contain their ramification, p and the old bad places.

Put J_b=Q(i,E_137[p^b],E_219[p^b]) and let F be the compositum of J_a, Q(mu_{p^{j+1}}), and the p^a-th roots of all finite rational primes in S_old. The actual residual joint image over J_1 is the full sum of t_d copies of the two residual representations, by the R36 argument used in 4b0f8ac9 R1 §3: the joint CM division group has prime-to-p order, both representations are absolutely simple, with scalar endomorphism fields, and are nonisomorphic (trace at 5 is 2,-2 for the two colors). Restriction of the independent classes over Q is injective by averaging, and a proper semisimple image would impose a nonzero scalar relation of one color. The two representations remain distinct as constituents for this argument on the joint division group.

Over F the image at the residual level is still full. The division and cyclotomic stages over J_1 are abelian over Q(i), so their elementary abelian p-sections under conjugation have only one-dimensional constituents (conjugation through the order-two quotient, at odd p). At the rational-radical stage the corresponding elementary sections are subquotients of sums of cyclotomic lines. These are Galois-stable filtrations; a common quotient with the residual Kummer extension would have to be both a sum of the irreducible two-dimensional constituents and have only one-dimensional constituents. Therefore it is zero. This is the same disjointness argument as the earlier all-high-level proof, and works with the enlarged arbitrary S_old.

On G_F all coefficient actions are trivial. The joint mixed-depth cocycle image is an additive subgroup, hence a Z_p-submodule of the direct sum of s_d copies of E_d[p^a] and f_d copies of E_d[p], over the two colors. Its reduction modulo p is surjective by the previous paragraph (on a high-level copy the quotient modulo p corresponds to its stated residual cocycle under multiplication by p^{a-1}). Nakayama shows it is the entire mixed-depth module. In particular each pure coordinate of either exponent can be prescribed independently. We do not need high-level lifts of the f_d remaining residual classes.

Take a Frobenius fibre over any compatible base element sigma of Gal(F/Q), inert in Q(i) with the prescribed exact depth j. These base elements exist by CRT and surjectivity of Galois restriction to the cyclotomic subfield. Since q is inert, the elliptic Frobenius has trace zero and determinant q, hence 1-sigma is invertible on each residual module (determinant 1+q=2 mod p) and on each high-level module. Conjugating a lift by h in G_F shifts its entire mixed-depth cocycle vector by (1-sigma)x(h), so all vector fibres are in bijection with the zero-vector fibre. At this fibre all the cocycles restrict to zero at q, since q is outside the ramification set. The chosen mark of the auxiliary character is determined using a primitive p^a-th root and the p^a-power residue symbol. Its restrictions at old places are fixed by sigma through the rational radicals in F, and its level-one mark is the reduction of the same character.

For h,k in G_F the commutator formula for every one of the chosen primitives, at its actual coefficient level, is
$$
 x([h,k])=0,\quad
 b_{il}([h,k])=-e(x_i(h),x_l(k))-e(x_l(h),x_i(k)).
 \tag{7}
$$
It follows from the cocycle and coboundary equations, with trivial coefficient action on G_F. If the indices are not both free, take the residual reductions in (7). By the mixed-depth surjectivity just proved, choose h,k with only the two desired pure coordinates nonzero, or the same pure coordinate for a diagonal entry. The perfect Weil form and invertibility of 2 give arbitrary translations of that entry and no other entries. For two free indices a level-a translation induces precisely its own reduction in the full residual matrix; for any other pair it changes only the residual matrix. Products add the translations because their x-coordinates vanish. Thus the joint translations are precisely all pairs in the additive group (6), independently in the two colors.

For completeness, the actual cochain contribution rather than a synthetic matrix is used here. In the coefficient extension by epsilon, the differential of the constant lift of x_i has epsilon coefficient chi_q cup x_i. Pair with x_l using the primitive -chi_q cup b_{il}. At q the local lift is zero and the invariant is the marked b_{il}(g), up to the orientation unit, because b_{il} is unramified there; all other unramified contributions vanish. The old-place contribution is fixed by the local character and the fixed endpoint cochains and primitive, by the finite local Kummer comparisons in §2. This is the cochain computation of 4b0f8ac9 R1 §4, with the only change the choice of usual endpoint classes rather than rational points. It applies also at level one. Reduction of the higher calculation is literally the residual calculation on free-free pairs, including the old-place contributions. Since sigma fixes the relevant roots of unity, right multiplication of a lift by (7) shifts the actual form by the indicated translations, with fixed orientation units at the compatible levels. The actual forms satisfy (6) by the naturality in §2, so translation acts transitively on precisely this space. Consequently the distribution is uniform on the zero-vector fibre and, by conjugation, on every vector fibre. For these choices, the finite cochain fields are normal: the cocycle and cup-primitive product equations show that simultaneous vanishing of all coordinates in G_F is invariant under conjugation. Chebotarev on the resulting finite quotient gives the exact relative natural frequencies for determinant and rank events: they are conjugacy-invariant, as the change of mark rescales by units and changes of bases preserve the ranks and valuations. This proves (6) and its independence between colors. No assertion uniform in p,j or in the finite quotient discriminant is involved.

In particular the marginal higher block is Haar-uniform modulo p^a, also when s>2. From (4) with a=max(1,m)<=j this proves (1), with the zero truncation treated exactly at m=j-A.

## 4. Exact symmetric determinant and Smith recurrence

Let a uniform symmetric n-by-n matrix over Z_p have residual nullity ell. Its probability is rho_n(ell) as displayed: choose its radical subspace (Gaussian binomial choices); on the quotient choose a nondegenerate symmetric form, counted by p^{(n-ell)(n-ell+1)/2}P_{n-ell}. In each fixed residual class choose an integral congruence transformation putting the first n-ell coordinates in an invertible block and leaving a residual zero block of dimension ell. The transformed matrix is still a uniform lift of its transformed residual class. With the notation
$$
 \begin{pmatrix}C&B\\B^t&D\end{pmatrix},
$$
the Schur complement D-B^t C^{-1}B is divisible by p. Conditional on C and B, its quotient by p is Haar-uniform symmetric of size ell, since D was uniform among all lifts of its prescribed residual class. Congruence by integral invertible matrices diagonalizes the blocks C and the Schur complement. Thus there are n-ell zero Smith exponents and the remaining ell are 1 plus the Smith exponents of a fresh uniform ell-by-ell symmetric matrix. This proves the finite truncated Smith law recursively, and the determinant-tail recurrence
$$
 T_n(m)=\sum_{\ell=0}^n \rho_n(\ell)T_\ell(m-\ell)\quad(n\ge1,m>0).
 \tag{8}
$$
The ell=0 term is zero for m>0; the ell=n term involves smaller m. For n=2 it is exactly the two-dimensional tail previously proved in 4b0f8ac9. No determinant nonvanishing hypothesis is required; the recurrence is valid at any finite coefficient depth m and determines all finite-depth probabilities.

To derive P_n, border a uniform symmetric matrix of size n-1 by a uniform vector and last scalar. If the smaller block is invertible, the full matrix is invertible with conditional probability 1-1/p by the last scalar. If its nullity is one, the full matrix is invertible exactly when the new vector pairs nontrivially with its one-dimensional radical, again with probability 1-1/p. Larger nullity prevents invertibility. The probability of nullity one in size n-1 is (1-p^{-(n-1)})P_{n-2}/(p-1), from the radical count. Thus
$$
 P_0=1,\quad P_1=1-1/p,\quad
 P_n=(1-1/p)P_{n-1}+p^{-1}(1-p^{-(n-1)})P_{n-2}.
$$
Induction, separately for n even and odd, gives (2). In particular the probability is bounded below uniformly in s by the convergent product over all positive odd exponents.

## 5. Joint primitive-character minimum

The residual full connecting matrix is H up to invertible identifications of the source and dual target. Since the original presentation is minimal, D_0 mod p=0. For every character of exact order p^k, write pi_k=zeta_{p^k}-1. Its ramification index e_k=(p-1)p^{k-1} is at least two. Thus
$$
 D_R(\zeta_{p^k})\equiv \pi_k D_1\pmod{\pi_k^2},\qquad D_1=B(0)\bmod p.
$$
In particular its determinant has valuation t exactly when H is invertible; otherwise it is at least t+1 (or vanishes). The original Theta and this determinant differ by a group-ring unit whenever nonzero by §2, so the equivalence holds for the original character valuations. The event M is therefore exactly full residual invertibility, not a surrogate for it.

In (6) condition on the upper left s-by-s residual block of H having nullity ell. Choose an integral basis change over the residue field splitting off its nonsingular part. The remaining full residual matrix after Schur complementation has the shape
$$
 \begin{pmatrix}0_{\ell\times\ell}&B_0\\ B_0^t&C_0\end{pmatrix}
$$
with B_0 uniform ell-by-f and C_0 uniform symmetric f-by-f, independent: the Schur correction only translates the originally uniform lower block for any prescribed cross block. This is nonsingular exactly if B_0 has full row rank and the restriction of C_0 to ker B_0 is nonsingular. To verify sufficiency and necessity, when B_0 is onto choose a complement of its kernel on which it is an isomorphism onto F_p^ell. The first ell coordinates and that complement form a nonsingular hyperbolic-type block; eliminating it leaves exactly the restriction on the kernel (the cross block with the radical-side coordinates is zero). If B_0 is not onto, a nonzero vector in ker B_0^t is a radical vector of the entire matrix. The probability of full row rank is the displayed product in Q_f(ell); the restriction to the kernel is uniform symmetric of dimension f-ell, by surjectivity of restriction of symmetric forms. This proves the conditional probability Q_f(ell).

Conditional on the same residual block, the higher free block is uniform among its lifts and is independent of the rest of the residual full form by (6). The recurrence argument gives conditional determinant tail T_ell(m-ell). Multiplying these conditional probabilities and summing over ell proves (3). This proves the full-depth joint law for the actual original element, including when the ground corank exceeds two. For s=2 and finite primary this specializes to the earlier two-by-two loss law; the novelty is arbitrary s with genuine divisible Sha directions, higher-depth Smith laws, and their joint coupling to the full primitive minimum.

## Scope and remaining obstruction

One can now recover the original usual Selmer corank as the minimum nonzero augmentation order over allowed q at any depth j>A, with exact relative frequency (2) for the optimum at that order. R3/R5 already proved existence of this optimum; (1)–(3) strengthen the full-progression distribution, without assuming finite primary. This does not force that order to be two for any new p. In particular no original C_q quadratic component has been proved nonzero at a new study prime, and no independent across-p moment lower bound has been proved. The first target remains the original infinitely-many-p assertion, equivalently the nonzero C_q in each full exclusion progression of R5. The second target requires a single fixed curve, almost all zero primary groups and finiteness of all remaining primary groups. Neither gate is closed.

References: 93e06dda R3/R5 (original usual presentation and leading block); 6e9c41b7 R1 (full supersingular Fitting equality); 4b0f8ac9 R1 (actual higher-coefficient usual local cone and cochain computation); Morgan–Smith, The Cassels–Tate pairing for finite Galois modules, arXiv:2103.08530, for the finite pairing and duality already used in those inputs. No unproved external positive-rank BSD or nonvanishing result is introduced.
