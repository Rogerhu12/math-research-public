# R2 — Unramified usual Kummer bases and the full-progression supersingular optimal-valuation density bounds

**Proved intermediate result.** We extend R1's full Frobenius-fibre argument to supersingular study primes, without replacing the usual Kummer condition at the study prime by a signed one. In the supersingular Fitting comparison the multiplier is only known to be a unit when the full residual connecting matrix is nonsingular. Accordingly this result gives an exact density for a sufficient event and an exact density for a necessary event, not an unjustified equality between them.

## 1. The quantitative assertion

Use the original notation of [R1](R1-exact-ordinary-optimal-full-depth-density.md), and now fix a sufficiently large good **supersingular** study prime $p$. For a color $d$ with finite usual primary group write
$$
 A_d=v_p|\Sha(E_d/\mathbf Q)[p^\infty]|,\qquad
 t_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).
$$
Fix any depth $j>A_d$. Among the entire good inert auxiliary progression $q\equiv3\bmod4,\ p^j\parallel q-1$, let $F_d$ be the actual event $v_p(b_{d,q,p})=A_d$. Define
$$
 P_n(p)=\prod_{r=1}^{\lceil n/2\rceil}(1-p^{-(2r-1)}),\qquad P_0(p)=1 .
$$
Its lower and upper relative natural densities satisfy
$$
 (1-1/p)P_{t_d-2}(p)
 \ \le\ \underline\delta(F_d)
 \ \le\ \overline\delta(F_d)
 \ \le\ 1-1/p .                                                \tag{1}
$$
In particular the lower bound is at least $1-2/p$, independently of $t_d$, $A_d$, and $j$. For $t_d=2$ the two bounds coincide with the unit-class density of R7. For $t_d>2$ we do not claim the natural density of the actual event exists.

More generally put $a=\min_d A_{d,p}$ as in R1, treating an infinite primary as $A_{d,p}=\infty$, and suppose $a<j$. Let $J=\{d:A_{d,p}=a\}$, $k^\ast=|J|$, and let $F$ be the event $v_p(\operatorname{ord}C_q)=j-a$. Then
$$
 1-\prod_{d\in J}\bigl(1-(1-1/p)P_{t_d-2}(p)\bigr)
 \ \le\ \underline\delta(F)\ \le\ \overline\delta(F)
 \ \le\ 1-p^{-k^\ast}.                                          \tag{2}
$$
The sufficient and necessary matrix events in these bounds have their joint product distributions when finitely many ordinary and supersingular study primes and their depths are prescribed simultaneously. This means a joint sufficient density, not independence of the unknown actual full-depth event outside the sufficient matrices. If $j\le a$, the original $p$-part of $C_q$ is zero by the ground Fitting comparison.

## 2. A free local usual Kummer basis for arbitrary unramified decomposition

Let $M$ be the actual degree-$p^j$ cyclic subfield of $\mathbf Q(\zeta_q)$, $P=\operatorname{Gal}(M/\mathbf Q)$, $R=\mathbf Z_p[P]$, and $\mathcal T=T_p E_d\otimes_{\mathbf Z_p}R$ with its Shapiro action. Put $L=M_w$ at one study place and $H=\operatorname{Gal}(L/\mathbf Q_p)\subset P$. The extension $L/\mathbf Q_p$ is unramified. The following argument includes the split case $H=1$.

The reduction group $E_d(k_L)$ has no $p$-part: a supersingular elliptic curve has no geometric étale $p$-torsion. Hence the $p$-completed local points equal the formal group points $\widehat E_d(p\mathcal O_L)$. The formal logarithm gives an $H$-equivariant isomorphism
$$
                   \widehat E_d(p\mathcal O_L)\simeq p\mathcal O_L .
                   \tag{3}
$$
For the integrality in (3), the invariant differential has integral Taylor coefficients and constant 1. Integrating it gives $\log(T)=T+\sum_{n\ge2}c_nT^n/n$ with $c_n\in\mathbf Z_p$. On $p\mathcal O_L$, every higher term divided by $x-y$ in the difference $\log(x)-\log(y)$ has valuation at least $n-1-v_p(n)\ge1$ for odd $p$. Thus the nonlinear part is a strict contraction; successive substitution gives an inverse on the complete ball. The formal homomorphism identity and equivariance give the stated group isomorphism.

Choose an integral normal basis generator $\theta$ for $\mathcal O_L/\mathbf Z_p$: lift a generator of the normal basis of its finite residue field. The determinant of the conjugate basis is a unit by reduction, so the lift is a basis. Also $\operatorname{Tr}_{L/\mathbf Q_p}\theta$ is a unit since the sum of the residue normal basis elements is nonzero by their linear independence. Consequently the local point lattice in (3) is free rank one over $\mathbf Z_p[H]$ with generator $p\theta$, and its trace sends that generator to a basis of $p\mathbf Z_p$. Inducing over all study places gives
$$
 K_R:=\bigoplus_{w\mid p}E_d(M_w)^\wedge_p\simeq R,\qquad
       K_R\otimes_R\mathbf Z_p \xrightarrow{\ \sum\operatorname{Tr}\ }
          E_d(\mathbf Q_p)^\wedge_p
       \quad\text{an isomorphism}.                              \tag{4}
$$
The augmentation is the usual sum of local traces; the normal basis argument verifies this even when $p\mid |H|$. We use the inverse Shapiro convention if needed, which does not affect (4).

For the full local compact cochain complex $C_p=R\Gamma(\mathbf Q_p,\mathcal T)$, use the perfectness and derived coefficient comparison of R3 §2 (applied to the full local coefficient module). Its reduction to $k=\mathbf F_p$ has cohomology only in degree one, of dimension two: $H^0$ and $H^2$ vanish by the absence of rational local $p$-torsion and local duality, and the local Euler characteristic gives $2$. A minimal finite free complex over the local ring $R$ therefore gives
$$
                            C_p\simeq R^2[-1].
$$
The usual compact Kummer map from (4) to $H^1(C_p)$ is injective. Its reduction modulo the maximal ideal of $R$ is nonzero and is the original residual Kummer line: under Shapiro, augmentation on cohomology is corestriction, on points it is the trace in (4), and the ground generator maps to its nonzero Kummer image modulo $p$. Thus this is a primitive rank-one direct summand of the local cohomology. Represent its basis by an actual cochain, defining a map $R[-1]\to C_p$. At finite $p^n$ this maps to the actual Kummer image: reduce the compact Kummer classes, use (3)--(4) to identify point quotients, and use $H^2(C_p)=0$ for the cohomology reduction. Augmentation to $\mathbf Z_p$ gives the usual ground line by (4).

It remains important to identify the base change of this map to the *nonflat* quotient $D=k[\epsilon]/\epsilon^2$, $g\mapsto1+\epsilon$. The local models of $\operatorname{Res}_{M/\mathbf Q}E_d$ and the degree-$p$ trace kernel $B$ are abelian schemes over $\mathbf Z_p$: their defining étale algebras are unramified. After the finite étale splitting cover their $p$-torsion coefficient modules are respectively $E_d[p]\otimes_k k[P]$ and, for $B[\pi^2]$ with $\pi=\zeta_p-1$, $E_d[p]\otimes_k D$ as in R7 §1. The quotient map $k[P]\twoheadrightarrow D$ defines a map of finite flat group schemes after that cover (scalar entries in $k$ act on the elliptic $p$-torsion); equivariance of the coefficient map descends it over $\mathbf Z_p$. This identifies the coefficient projection on Galois cohomology. The projected compact Kummer classes are flat classes, because the original point Kummer images are flat and the coefficient projection is a map of flat group schemes. Their image is the usual $B[\pi^2]$ Kummer condition, by R7's flat comparison: the projected rank-one $D$-module is injective by primitivity and has dimension two over $k$, and R7 proves that the flat Kummer subgroup has exactly that dimension. Thus the entire Kummer condition, not merely a subspace, is preserved in this derived base change.

At the other places use the same usual local comparisons as R5 §2. Its full cohomology vanishes at old bad places and at $q$, and good unramified conditions apply elsewhere. Take the global cone with this $R[-1]$ local Kummer map at $p$. The proof of perfectness, base change and compact/discrete Poitou--Tate in R3 §2 and R5 §2 now applies unchanged: the new map identifies the actual local Kummer image over $M$, at all finite $p^n$, at augmentation, and at $D$; the local Kummer subgroups are exact perpendiculars by usual local duality. There are no extended $H^0$ errors at $p$ or the listed other places. This gives a minimal square presentation $D_R:R^t\to R^t$ for the usual $X(M)$ with exactly the ground Smith matrix at augmentation, and with the first-order coefficient equal to the actual usual connecting map. In particular the two free spaces equal $S_{\rm div}[p]$ also in this case by R1 §2. No ordinary formal-line representation is substituted at supersingular $p$.

## 3. The actual first-order map on a fixed old-character fibre

There is one difference from R1: in the supersingular case a local cochain representing the flat Kummer line at $p$ can depend on the unramified local character. We give the needed affine comparison rather than assume linearity in varying local characters.

For any finite combination of permitted rational auxiliary characters $\chi$, use the first-order module $W_\chi=E_d[p]\otimes_k D$ with action $1+\epsilon\chi$. At $p$ its flat group scheme and flat Kummer line depend only on $\lambda=\chi|_{G_{\mathbf Q_p}}$. This is exactly the unramified descent of R7 §1, also for a degree-$p$ extension cut out by a composite conductor character. The local proof there uses only the unramified local twist. For nonzero $\lambda$, the local point and flat argument of R7 gives dimension two; for zero $\lambda$ the condition is split. The coefficient projection of the flat Kummer group onto the ground Kummer line is onto and its kernel is the inclusion of that line, by the point Kummer exactness in R7. Multiplication by $\epsilon$ is this projection followed by inclusion. Hence the middle local Kummer group is free of rank one over $D$.

Fix one residual cocycle $\kappa$ spanning the ground line, and for each local $\lambda$ choose a middle Kummer basis cocycle $\kappa_\lambda$ reducing to $\kappa$; the surjection just proved gives the cohomology lift, and subtracting a lifted coboundary makes the reduction agree on cochains. At $\lambda=0$ use the constant cocycle. This defines a local map $D[-1]\to R\Gamma(\mathbf Q_p,W_\chi)$ depending only on $\lambda$. It gives the same connecting map as the local construction in §2 for the actual $q$: the two cocycles giving the same free rank-one Kummer submodule differ by a change of basis by a $D$-unit congruent to 1 and a coboundary after normalizing their residual basis. The primitive map from §2 can be normalized by a unit of $R$ first and a coboundary to have precisely the chosen residual cocycle. The homotopy comparing the two cocycle maps reduces to zero since its residual coboundary is zero and $H^0(\mathbf Q_p,E_d[p])=0$. Thus the comparison of cones induces the identity on both coefficient endpoints, and the connecting map is unchanged.

Denote that connecting map $D_1(\chi):V\to V^*$. Use a common union of auxiliary ramification sets for finitely many characters; residual complexes do not change by the acyclicity already used in R1. As graded cochains these complexes are fixed, and the correction to the global and full local differentials is linear in $\chi$. The correction to the local inclusion at $p$ is the first-order part of the fixed $\kappa_\lambda$, hence constant on a fixed $\lambda$-fibre and zero for $\lambda=0$. The connecting map is the cohomology class of the first-order differential applied to a constant lift. It follows that
$$
 D_1(\chi+\eta)=D_1(\chi)+D_1(\eta)
                 \quad\text{if }\eta|_{G_{\mathbf Q_p}}=0,         \tag{5}
$$
including the case of two characters with the same old restrictions by taking their difference. This is all the additivity needed; no assertion of a linear choice of $\kappa_\lambda$ over different $\lambda$'s is made.

The image-annihilator property holds for every $\chi$ by the middle pairing and flat Kummer self-orthogonality of R7 §1 and the coefficient duality argument of R3 §3: $\operatorname{im}D_1=(\ker D_1)^\perp$. On the old-neutral subspace $\mathcal H$ of R1 §4 the local twists are split and the cochain formula (5) of that proof applies, giving the same linear scalar identification $D_1=c_d B$ there, by the rank-one argument of R5 §3. Given a fixed $\chi$ and any symmetric matrix $J$, we can therefore add an old-neutral $\eta$ with $D_1(\eta)=J$; equation (5) shows that the new map is $D_1(\chi)+J$. Applying its image-annihilator property with $Jv=-D_1(\chi)v$ proves that $D_1(\chi)$ is itself symmetric, exactly as in R1.

Within a fixed base Frobenius and zero $x$-fibre of R7, differences $\chi_q-\chi_{q_0}$ are old-neutral, so (5) gives the affine comparison of R1 §4. The cochain evaluations are uniform jointly on the full product of symmetric spaces by R7 §2, and the affine transformations are invertible. All rank tests considered below are invariant under conjugation and the choice of primitive character. Thus Chebotarev gives the same full uniform symmetric matrices, jointly for finitely many study primes and colors, including now the supersingular study primes. This step compares the true Kummer cones, not a signed first-order model.

## 4. When the supersingular Fitting multiplier is a unit

Use the original upstairs usual Fitting inclusion (3) in R5 §1, for any allowed inert $q$:
$$
                     \Theta_{d,q}=a\,\det D_R,\qquad a\in R .
                     \tag{6}
$$
We do not replace it by an equality on arbitrary auxiliary primes. With $t=\dim_k V$, the ground Smith augmentation is zero modulo $p$ entrywise. If the **full** $D_1(\chi_q)$ is invertible, then at an exact order-$p$ character, $\varpi=\zeta_p-1$,
$$
 D_R(\chi_q)\equiv\varpi D_1(\chi_q)\pmod{\varpi^2},
 \qquad v_\varpi\det D_R(\chi_q)=t .                            \tag{7}
$$
This is the same specialization as R5 §4, since $p$ has $\varpi$-valuation $p-1$.

To check the other side of (6) with no old splitting requirement, consider the actual degree-$p$ trace kernel $B$ with $\pi=\sigma-1$. The first-order usual conditions of §2 are exactly those of the actual $B[\pi^2]$ sequence. Its residual endpoint is the original $V=\operatorname{Sel}_\pi(B)$ by R7. Invertibility of the connecting map forces the image of $\operatorname{Sel}_{\pi^2}(B)$ in $\operatorname{Sel}_\pi(B)$ to be zero. Since $B(\mathbf Q)[\pi]=E_d(\mathbf Q)[p]=0$, the finite coefficient groups inject into the usual divisible-coefficient group with images its respective torsion subgroups (the usual Kummer diagrams, as in R36 §5). If a class of order $\pi^r$, $r>1$, existed in that group, multiplication by $\pi^{r-2}$ would give a $\pi^2$-class with nonzero projection to the residual group, a contradiction. Hence the full group is exactly $k^t$. It follows that $B(\mathbf Q)$ has rank zero and its usual primary Sha has order $p^t$.

We have checked the scope of the two registered arithmetic inputs to the norm argument:
* [R36 central-nonvanishing supplement](../../Astra-ShaPair-94578025-20261204/results/R36-supplement-central-nonvanishing-and-the-minimum-real-norm.md), §§1--3: its proof starts with rank zero and finite primary group of the actual trace kernel, applies quadratic descent and the CM determinant/elliptic-unit specialization, and establishes nonzero order-$p$ central values. These algebraic hypotheses have just been proved; none of the specialization steps needs complete splitting of the old places.
* [R35 rational modular-symbol supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md), commit 3c8f64fd2e558af9306d6c8fb7275f43bb142fba: its actual local and norm identity applies at every good inert $q$ with $p\mid q-1$, since $p\nmid\#E_d(\mathbf F_q)=q+1$. In particular its Néron period argument at the study place explicitly uses a normal integral basis of an arbitrary unramified étale algebra, not a split algebra.

Outside the fixed period denominators these give $v_p N_{\mathbf Q(\zeta_p)^+/\mathbf Q}S_{d,q}(\chi_q)=t/2$, and hence $v_\varpi(\Theta_{d,q}(\chi_q))=t$ in the R5 normalization. Comparison with (7) shows that $a(\chi_q)$ is a unit. Since residual character evaluation is residual augmentation and $R$ is local, $a$ itself is a unit. This proves Fitting equality on the full-matrix invertibility event without restricting the old Frobenius.

## 5. The density sandwich

Suppose $s=2$ and $A=A_d<j$. By the ground Smith calculation (4) of R1, the first block $B_0$ in the determinant expansion is the restriction of the uniform symmetric connecting form to the two-dimensional $U=S_{\rm div}[p]$. The original coefficient of (6) is, modulo $p^j$, the determinant leading coefficient $p^A\det B_0$ times the augmentation of $a$ (up to the fixed unit normalizations). Consequently:
* nonsingularity of $B_0$ is necessary for valuation exactly $A$;
* simultaneous nonsingularity of $B_0$ and the entire connecting matrix is sufficient, by §4.

This gives the upper bound in (1) from the symmetric two-by-two count in R1. For the lower bound, a uniform symmetric matrix in a fixed basis adapted to $U$ has independent uniform blocks $B_0,C,H$ with block form
$$
                   \begin{pmatrix}B_0&C\\C^t&H\end{pmatrix}.
$$
On the event $B_0$ invertible, its Schur complement $H-C^tB_0^{-1}C$ is uniform on the symmetric $(t-2)$-by-$(t-2)$ space conditional on $B_0,C$. Thus the probability of both required nonsingularities is $(1-1/p)P_{t-2}(p)$, where $P_n$ is the nonsingularity probability for a uniform symmetric matrix of size $n$.

For completeness the formula for $P_n$ is elementary. For $n\ge2$, if the first diagonal entry is nonzero (probability $1-1/p$), remove its Schur complement; the remaining symmetric block is uniform. If it is zero but the first off-diagonal row is nonzero (probability $p^{-1}(1-p^{-(n-1)})$), a basis change on the remaining coordinates depending only on that row makes it $(u,0,\ldots,0)$ with $u\ne0$. The first two-by-two block is then invertible regardless of its second diagonal entry; condition on its entries and the remaining cross-block, and again the symmetric Schur complement is uniform. If the whole first row is zero the matrix is singular. Therefore
$$
 P_n=(1-1/p)P_{n-1}+p^{-1}(1-p^{-(n-1)})P_{n-2}.
$$
With $P_0=1,P_1=1-1/p$, induction gives $P_{2r}=P_{2r-1}=\prod_{l=1}^r(1-p^{-(2l-1)})$. The uniform simpler bound follows by a union bound: a fixed nonzero vector is annihilated by a uniform symmetric $n$-by-$n$ matrix with probability $p^{-n}$, since specifying its first column after an invertible basis change is surjective. There are $(p^n-1)/(p-1)$ projective lines. Thus $P_n\ge1-(1-p^{-n})/(p-1)$, which yields $(1-1/p)P_{t-2}\ge1-2/p$.

Both the necessary and sufficient matrix events are conjugacy-invariant finite Chebotarev tests with the exact probabilities just computed, by §3. Taking liminf and limsup of the sandwiched actual event proves (1). Using the original larger-of-two-orders rule of R5, take the unions over precisely the minimizing colors; the product distribution of their sufficient and necessary matrix events gives (2). The same product argument works for finitely many study primes, using R1 for the ordinary case. We do not claim a uniform Chebotarev error in those primes.

## Scope

The original primary lengths $A_d$ remain unknown as $p$ varies. This result gives a high relative frequency of genuinely optimal full-depth witnesses **when the primary is finite**, and a necessary upper bound, even at supersingular primes and even without old splitting. It does not manufacture a successful $p$. A possible difference between the two bounds in (1) is exactly the unit-multiplier issue when the full matrix is singular but the free block is nonsingular; it is not resolved here. No additional external theorem is imported beyond the registered comparisons quoted in the proof. Both original goals remain open.
