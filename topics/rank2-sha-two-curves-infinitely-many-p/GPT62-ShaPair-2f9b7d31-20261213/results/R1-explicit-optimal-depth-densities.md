# R1 — Explicit optimal-depth witness densities on the actual original cycles

2026-12-13. Intermediate theorem using the registered Selmer/Fitting inputs specified below; not a proof of G1 or G2. The new point is to replace the unspecified fixed finite-set density of 6cf2a419 R1 by explicit probabilities independent of depth and residual Selmer dimension, and to give the converse strict fractional-moment threshold to 93e06dda R6.

## Statement

Keep the actual original cycles $C_{d,q}$ ($d=137,219$), their two-sign class $C_q$, $n_q=(q-1)/2$, and good inert auxiliary primes $\mathcal Q$ of 94578025 R39 and 93e06dda R5. Exclude their fixed exceptional study primes. Write $h_q^*$ for the order of $C_q$ away from these exceptions. Let $P$ be the set of study primes where at least one actual usual primary group is finite. For $p\in P$, put $A_p=\min_d v_p|\Sha(E_d/\mathbf Q)[p^\infty]|$ over the successful colors, and let $m_p$ count the colors attaining this minimum. Write $t_{d,p}=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$.

1. Conditional on any exact depth $j=v_p(n_q)>A_p$, the optimal event $v_p(h_q^*)=j-A_p$ has relative density exactly $1-p^{-m_p}$ for ordinary $p$. For supersingular $p$ its lower relative density is at least
$$
  \rho_p=1-\prod_{d:\,A_{d,p}=A_p}(1-r_{d,p}),\qquad
  r_{d,p}=(1-1/p)\Pr(S_{t_{d,p}-2}\text{ nonsingular}),
$$
where $S_a$ is uniform symmetric $a$-by-$a$ over $\mathbf F_p$, including the empty invertible matrix. Its upper relative density is at most $1-p^{-m_p}$. In particular $\rho_p\ge 1-(2/p)^{m_p}$. For ordinary primes set $\rho_p=1-p^{-m_p}$. When $A_p=0$, the exact ordinary formula holds also in the supersingular case. All bounds are independent of depth.
2. For any finite subset $P_0\subset P$, at arbitrary simultaneous exact depths $j_p>A_p$, the joint optimal event has lower conditional density at least $\prod_{p\in P_0}\rho_p$. If all are ordinary it has exact conditional density $\prod_{p\in P_0}(1-p^{-m_p})$. The same exact assertion holds when all $A_p=0$. No uniformity of the prime-counting error as the set or depths vary is asserted.
3. For $0<\alpha<1$,
$$
\liminf_{X\to\infty}\frac1{|\mathcal Q(X)|}\sum_{q\in\mathcal Q(X)}(h_q^*)^\alpha
\ \ge\
\prod_{p\in P_0}\left[1+\rho_p p^{-A_p}
 \left(\frac{p^{\alpha-1}}{1-p^{\alpha-1}}-\frac1{p-1}\right)\right].
\tag{1}
$$
In particular if $Z=\{p\in P:A_p=0\}$ and $\sum_{p\in Z}p^{\alpha-1}=\infty$, the actual fractional moment diverges in liminf. With the limsup counting exponent $\delta_Z$ of 93e06dda R6, $\delta_Z>1-\alpha$ suffices for divergence, while $\delta_Z<1-\alpha$ implies boundedness by R6. The critical equality case is not decided. This does not prove either inequality for the actual $Z$.

## 1. The two intrinsic ground subspaces coincide

Use the compact usual Selmer complex and matrix $D_R$ of 93e06dda R3 §§2–4 and 6cf2a419 R1, with residue $k=\mathbf F_p$, augmentation $R\to\mathbf Z_p$, and the duality $H^2(C_k)=V^*$, $V=\operatorname{Sel}_p(E/\mathbf Q)$. Let $\mathcal S=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$ and $X=\mathcal S^\vee$. Its maximal divisible subgroup is $\mathcal S_{\rm div}=(X/X_{\rm tors})^\vee$. The natural identification $V=\mathcal S[p]$ follows from absence of rational $p$-torsion and the usual local Kummer conditions. More generally the same identification at every $p^n$ follows by comparing the usual Kummer exact sequences and the Galois cohomology sequence for multiplication by $p^n$ on $E[p^\infty]$. At local places the preimage of the divisible-coefficient Kummer image under the finite-coefficient map is the finite Kummer image: its kernel is the Kummer image of local torsion. Consequently the compact first cohomology is $T_p\mathcal S=\varprojlim_n\mathcal S[p^n]$ under multiplication by $p$; the comparison with the inverse limit uses finite-level cohomology (hence the Mittag-Leffler property in degree zero).

The image of $T_p\mathcal S/p$ in $\mathcal S[p]$ is precisely $\mathcal S_{\rm div}[p]$, as is seen on the decomposition into $(\mathbf Q_p/\mathbf Z_p)^s$ and the finite primary group. By definition the dual of the free quotient $X/X_{\rm tors}$ modulo $p$ is this same subspace of $V$. Thus the spaces denoted $U,W$ in R3 §2 are equal, with the natural residual Poitou–Tate identification:
$$
             U=W=\mathcal S_{\rm div}[p].
\tag{2}
$$
This identification is intrinsic, not a choice of Smith bases. For a successful color $s=2$, the usual Mordell–Weil rank is two and $U$ is the two-dimensional Mordell–Weil Kummer subspace.

## 2. Nonsplit degree-p Kummer comparison

We spell out the extra local input needed to use the full-progression R7 obstruction, not only the split witnesses of R5. Let $M/\mathbf Q$ be the actual degree-$p^j$ cyclotomic subfield at $q$ and $M_1$ its degree-$p$ subfield. The normal-basis/formal-log proof in 6cf2a419 R1 identifies the compact actual local point module at $p$ with a free rank-one $\mathbf Z_p[\operatorname{Gal}(M/\mathbf Q)]$ module, with norm inducing exact base change to every intermediate field. Its hypotheses are met here: unramified at $p$, reduction prime to $p$ throughout the unramified $p$-power tower by nonanomalous CM reduction (or supersingularity), $p>3$. This proof and the perfect compact usual cone there do not require splitting at $p$.

After base change to $R_1=\mathbf Z_p[C_p]$, write $T=g-1$, $I_1=(T)$, $O=\mathbf Z_p[\zeta_p]$, $\pi=\zeta_p-1$, $D=k[\epsilon]/\epsilon^2$ with $T\mapsto\epsilon$. For the local Weil restriction $A=\operatorname{Res}_{M_1/\mathbf Q}E$ at $p$, its compact local point module $L_A$ is free rank one over $R_1$. For the actual trace kernel $B=\ker(N:A\to E)$ its compact local module is $L_B=\ker(N:L_A\to E(\mathbf Q_p)^\wedge_p)=I_1L_A$. Here norm is onto, and the equality with the completed point kernel follows also directly from formal log and the exact unramified integral trace sequence; prime-to-$p$ reduction contributes nothing. On Tate modules $T_pB=T_pE\otimes I_1$ inside $T_pA=T_pE\otimes R_1$ (with the usual induced action). Multiplication by $T$ maps $T_pA$ onto this Tate module and $L_A$ onto $L_B$. The $R_1$-module $I_1$ is free rank one over $R_1/(1+g+\cdots+g^{p-1})=O$, with generator $T$. Hence multiplication by $T$ induces
$$
 (T_pE\otimes R_1)\otimes_{R_1}D \ \simeq\ T_pB/\pi^2 T_pB=B[\pi^2].
$$
The final isomorphism is the usual Tate-lattice division by $\pi^2$ in $T_pB\otimes\mathbf Q_p/T_pB$. Functoriality of compact Kummer cocycles for the morphism $T:A\to B$ and surjectivity on $L_B$ show that the image of the rank-one compact Kummer term after this coefficient quotient is exactly the actual $B[\pi^2]$ Kummer image. Equivalently reduce the compatible Kummer cocycles first by a large $p^n$ and then to $\pi^2$, using the isogeny map $p^n/\pi^2$. This also identifies the maps to and from the endpoints $E[p]$ up to fixed nonzero endpoint scalars, which may be chosen as in R7. The same argument with $\pi$ gives the ground line. No rational-only norm or nonsplit trace-zero point assumption is made. Norm base change from $M$ to $M_1$ now gives the same local comparison for every original depth $j$. At the remaining auxiliary and bad places the residual cohomology is acyclic as in R3/R7; other finite places use unramified conditions. Thus the connecting map for $D$ on the actual usual cone has the kernel described by the R7 Morgan–Smith pairing also at nonsplit $p$.

## 3. First differential on every full-progression Frobenius fiber

Let $D_1(\chi):V\to V^*$ be that connecting map. In a minimal presentation it is the coefficient of $T$ modulo $p$. Write $B_\chi$ for the symmetric Morgan–Smith obstruction of R7. By the exact Kummer comparison above, its left radical is $\ker D_1(\chi)$. By finite Poitou–Tate duality, the image of $D_1(\chi)$ is the annihilator of the same radical: the middle $D$-representation has pairing
$$
(x\otimes a,y\otimes b)\longmapsto e_p(x,y)[\epsilon](a\bar b),\quad\bar\epsilon=-\epsilon .
$$
Its endpoint maps are dual up to sign; the actual local conditions are self-annihilating by the finite-flat and unramified comparison in R7, and all acyclic terms vanish. This is the two-radical calculation of R3 §3, now with the exact local $D$ comparison of §2.

We need the proportionality of matrices, not just equality of radicals. The following affine-fiber argument extends R5 §3 to the full progression. Fix the global cochains and old finite set $S_p$ in R7 (including $p$). At every auxiliary normalize the Frobenius by a prime above it with all $x_{d,i}(g)=0$, possible by the coordinate-surjectivity and invertibility of $\sigma-1$ in R7. Work in the $k$-span of these normalized characters, allowing finite sums. Each such sum has ramification outside $S_p$ only at a finite set of these auxiliaries; the residual cohomology there is acyclic and each endpoint cochain restricts to zero there in the chosen local normalization. When the character restricts to zero on $S_p$, the local cone terms at those places are constant and the cup-primitive calculation of R5 §3 applies to every such sum (it requires the resulting character to split at $S_p$, not each summand). Specifically the old local contributions vanish; at an auxiliary only its ramified summand contributes to the local invariant, because the other characters and the primitive are unramified. Thus $B$ is a linear map on this split subspace, with image all symmetric matrices by the registered split realization R5. The same holds for $D_1$: on the common enlarged global cochain complex the first-order differential is linear in the character, the old local complexes and their lifts are constant, and auxiliary local full and unramified complexes are acyclic. Deleting these acyclic local terms gives a natural quasi-isomorphism, so enlargement of the ramification set does not alter the connecting morphism on the fixed endpoint cohomology.

The radical and image identities apply to any nonzero such sum, using its degree-$p$ cyclic extension (possibly composite conductor); at each ramified auxiliary the local conditions still vanish, and at $S_p$ they are split. They apply to the zero character by the split sequence. In particular $B=0$ implies $D_1=0$, so linearity gives a linear factorization through the full space of symmetric matrices. On every rank-one form $\ell^2$ this factorization is multiplication by a nonzero scalar, by its kernel and image. Applying it to $(e_i+e_j)^2+(e_i-e_j)^2=2(e_i^2+e_j^2)$ and comparing coefficients shows that all these scalars are the same in a basis, and the corresponding difference identifies the cross terms. Therefore $D_1=cB$ on the split subspace, for a single $c\in k^\times$ per color and endpoint identification.

For two normalized auxiliary characters $\chi,\chi'$ having the same restrictions at $S_p$, the connecting maps satisfy
$$
D_1(\chi)-D_1(\chi')=D_1(\chi-\chi').
\tag{3}
$$
Here one uses the common global cochains with ramification allowed at both auxiliaries and deletes the acyclic auxiliary local terms as above. At the fixed old places the two $D$-local complexes and maps are identical, since the restrictions agree. At $p$ choose the same lift of a generator of the ground Kummer line in the common rank-one $D$ term from §2 (or the corresponding finite-flat trace-kernel model); at unramified local conditions use the same local cochains. To compute the connecting map lift a fixed residual cocycle in the cone by fixed coefficient lifts, with these same choices for its local coordinates and homotopies. Subtraction of the $\epsilon$-parts of the two differentials leaves only the global differential linear in $\chi-\chi'$, with zero change of every old local term. This is precisely the connecting class for the difference, whose old restrictions are trivial. Restriction and inclusion maps commute with reduction and with the common local identifications; the changes from alternate lifts are endpoint coboundaries. This proves (3) on cohomology, without identifying the nonsplit local term with a constant one.

Also $B_\chi-B_{\chi'}=B_{\chi-\chi'}$ by the explicit cochain formula (2) of R7: the old-place translation cancels, and the ramified contributions at the two auxiliaries add with opposite signs as in the split-subspace calculation. For each fixed allowed base Frobenius, R7 supplies a normalized comparison auxiliary $\chi'$ with $B_{\chi'}=0$, preserving the local restrictions at $S_p$ and all fixed base congruences. Indeed its proof gives uniform translations of the entire product of symmetric matrices, not merely the probability of a unit. The zero matrix has positive finite probability, hence occurs by Chebotarev. Then $D_1(\chi')=0$ by the kernel identity. Equations (3) and the split proportionality prove
$$
                         D_1(\chi)=cB_\chi
\tag{4}
$$
on all those full-progression fibers. The normalization changes both first-order forms only by nonzero scalar/conjugate endpoint identifications, leaving the ranks in the statement unchanged. By R7 the matrices $B_\chi$ are uniform symmetric matrices, independently for any finite joint list of study primes and colors at specified positive depths.

## 4. Original optimal order and explicit probabilities

For one successful color let $A=A_{d,p}$. The Smith expansion R3 §4 and (2),(4) give the leading coefficient of the determinant in degree two modulo $p^j$ as
$$
    p^A\det B_R(0)|_{U\times U},\qquad
    B_R(0)\bmod p=D_1=cB_\chi,
$$
where the expression uses any row/column bases induced by ground Smith form (change of such bases costs units). When $j>A$, the leading determinant class has valuation $A$ exactly if the restriction of the actual symmetric form to $U$ is nonsingular.

For ordinary $p$, R3 §1 gives equality of the usual upstairs Fitting ideal and the original element ideal, so the optimal original order event is exactly this restriction event, with no extra condition on the whole form. For supersingular $p$, R5 §1 gives the usual upstairs containment for every auxiliary, so restriction nonsingularity is necessary. It is sufficient together with full nonsingularity: the order-$p$ character specializes $D_R$ to $\pi D_1\bmod\pi^2$ (Smith constants are $p$-multiples), so full nonsingularity gives determinant valuation $t=t_{d,p}$. Independently the same nonsingular obstruction yields actual usual trace-kernel Selmer $\mathbf F_p^t$ by the module argument of R36 §5, now using the nonsplit comparison in §2 and R7. R36 supplement §§1–3 applies to that finite actual group and CM type; the R35 rational norm comparison, whose nonsplit applicability is checked in R7, gives original character valuation $t$. Thus the Fitting multiplier evaluates to a unit and is a unit of the original local group ring, as in R5 §4. This establishes sufficiency at all depths without requiring full splitting.

For a uniform symmetric $t$-by-$t$ form choose a basis starting with the two-dimensional $U$. Its upper-left symmetric 2-by-2 block is uniform and is nonsingular with probability $1-1/p$ (exactly $p^2$ of its $p^3$ choices are singular, as counted in R7). Conditional on that block invertible and on the cross block, the lower-right Schur complement is uniform symmetric of size $t-2$ because subtracting the fixed symmetric Schur correction is a translation. Full nonsingularity is equivalent to invertibility of this complement. For size $a\ge1$, a fixed line lies in the radical with probability $p^{-a}$ (change basis to its first vector; the first column must vanish). A union bound over $(p^a-1)/(p-1)$ lines shows singular probability at most $(1-p^{-a})/(p-1)<1/(p-1)$. Size zero is invertible with probability one. Consequently $r_{d,p}\ge(1-1/p)(1-1/(p-1))=1-2/p$, and if $t=2$ its exact value is $1-1/p$.

By R5 and 6cf2a419 R1, a nonsuccessful color contributes zero, and a finite color of larger length than $A_p$ cannot attain the positive optimal exponent $j-A_p$. Therefore only the $m_p$ minimal colors matter; the exact ordinary probabilities and the upper and lower supersingular probabilities follow from independence of the corresponding symmetric forms in R7. The lower sufficient events are independent conditional on all the specified exact depths; the upper necessary events likewise. At zero length $t=2$, upper and lower coincide for either splitting type. These prove statements 1–2.

## 5. Horizontal consequence for the original fractional moments

For each finite $P_0$ choose the sufficient events just proved (ordinary: restriction event; supersingular: restriction and full nonsingularity for at least one minimal color). For each $p$ put
$$
 w_p(q)=
 \begin{cases}
 p^{\alpha(j-A_p)}-1,&j=v_p(n_q)>A_p\text{ and the sufficient event holds},\\
 0,&\text{otherwise}.
 \end{cases}
$$
Then $(h_q^*)^\alpha\ge\prod_{p\in P_0}(1+w_p(q))$. Expand the right side as the sum over subsets $T\subset P_0$ of products $\prod_{p\in T}w_p(q)$. All terms are nonnegative. For a fixed nonempty $T$, restrict each depth to $A_p<j_p\le J$ and partition into exact-depth events. Their relative densities within $\mathcal Q$ are $\prod_{p\in T}p^{-j_p}$ by fixed-modulus prime counting. Statement 2 gives conditional lower density $\prod_{p\in T}\rho_p$ at each such vector. For fixed $J$ this is a finite sum, so taking liminf in $X$ first is legitimate. Then increase $J$. Geometric summation yields for the corresponding term the lower bound
$$
 \prod_{p\in T}\rho_p\sum_{j>A_p}p^{-j}(p^{\alpha(j-A_p)}-1)
 =\prod_{p\in T}\rho_p p^{-A_p}
 \left(\frac{p^{\alpha-1}}{1-p^{\alpha-1}}-\frac1{p-1}\right),
$$
where the sum on the left is taken separately inside each local factor. Sum these bounds over the finitely many $T$ to obtain (1). No uniform Chebotarev error or interchange over growing study sets occurs. For $p\in Z$ the local increment is asymptotic to $p^{\alpha-1}$, since $\rho_p=1-p^{-m_p}$; hence divergence of the indicated series forces the finite products to be unbounded. If $\delta_Z>1-\alpha$, that series diverges: convergence would give $\#\{p\in Z:p\le x\}\le x^{1-\alpha}\sum_{p\in Z}p^{\alpha-1}$, a contradiction. The other strict direction is R6. All quantities here are the actual original absolute-cycle orders, not formal arrays or auxiliary Selmer orders.

## Dependencies and remaining gap

Registered inputs (used in their stated scope; no new external conjecture invoked):
- [R3](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md), [R5](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md), [R7](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md): compact/Fitting and obstruction/cochain results, including R7's full-fiber uniformity proof. [R6](../../Astra-ShaPair-93e06dda-20261205/results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md): existing necessary counting bound.
- [6cf2a419 R1](../../GPT62-ShaPair-6cf2a419-20261213/results/R1-full-order-depth-uniform-witnesses.md), 273a887027ce4d4578506253c9deb2ad952e7a47: free local module, norm base change, full-depth upper bound and positive depth-uniform density. The present argument replaces the unspecified density by a quantitative bound on the entire progression; it does not repeat its tail theorem.
- [R36](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md), [R36 supplement](../../Astra-ShaPair-94578025-20261204/results/R36-supplement-central-nonvanishing-and-the-minimum-real-norm.md), [R35 rational supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md), [R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md). The inherited private MT proofs and earlier Frobenius/cochain surjectivity have not been independently reconstructed in this run.

The remaining mathematical obstacle is independent of these density bounds: prove infinitely many distinct successful primes, or a lower bound for the true original moments without assuming information about $P$ or $Z$. An exact or almost exact detection probability conditional on actual success does not furnish a success. In particular (1) cannot be used circularly, and the finite-set density statements cannot be upgraded to uniform estimates with study primes growing with $X$. G1 and G2 remain open.
