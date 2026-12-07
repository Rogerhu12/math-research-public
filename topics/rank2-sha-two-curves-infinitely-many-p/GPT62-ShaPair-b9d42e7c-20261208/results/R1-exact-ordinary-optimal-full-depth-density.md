# R1 — Exact full-depth optimal-class density on the entire inert auxiliary progression at ordinary study primes

**Proved intermediate result, using the registered original comparisons R3, R5, R7 of Astra-ShaPair-93e06dda-20261205.** The new assertion is a distribution at *nonunit* full depth, not a new unit criterion, nor a proof that there are infinitely many successful study primes. We remove the auxiliary old-place splitting restriction in the ordinary optimal-valuation witness and compute the exact frequency. We use the original rational period-normalized element and the usual Kummer groups throughout.

## 1. Statement

Fix a sufficiently large good **ordinary** study prime $p$ (split in $\mathbf Q(i)$), outside the fixed exceptions in R3/R5/R7. For $d=137,219$, define
$$
 A_{d,p}=\begin{cases}
 v_p|\Sha(E_d/\mathbf Q)[p^\infty]|,&\Sha(E_d/\mathbf Q)[p^\infty]\text{ finite},\\
 +\infty,&\text{otherwise}.
 \end{cases}
$$
Write $b_{d,q,p}$ for the original quadratic coefficient in $I^2/I^3=\mathbf Z/p^j$ of R3, where $q\equiv3\bmod4$ is a good inert auxiliary prime and $p^j\parallel q-1$. Use valuation $+\infty$ on zero in this quotient, and the integer in $[0,j-1]$ on a nonzero element. For every fixed $j>A_{d,p}$ the relative density of
$$
                 v_p(b_{d,q,p})=A_{d,p}
                 \tag{1}
$$
on the **entire** indicated auxiliary progression is exactly $1-1/p$. In particular the assertion also applies when $0<A_{d,p}<j$. The events for the two colors and for any finite set of such study primes with prescribed positive depths are independent, conditional on the common progression. No assumption of complete splitting of old places in the cyclic auxiliary field is imposed. If $j\le A_{d,p}$, including $A_{d,p}=\infty$, the quadratic coefficient is always zero.

In terms of the original absolute class $C_q$ of R5, set $h_q=\operatorname{ord}(C_q)$, $a_p=\min_d A_{d,p}$, and $k_p^\ast=\#\{d:A_{d,p}=a_p\}$ when $a_p<\infty$. If $a_p<j$, the exact relative density of the **maximal possible** order valuation
$$
                     v_p(h_q)=j-a_p
                     \tag{2}
$$
is $1-p^{-k_p^\ast}$. Over all good inert auxiliary primes, without conditioning on depth, the event $v_p(h_q)=v_p((q-1)/2)-a_p>0$ has density
$$
                     \frac{1-p^{-k_p^\ast}}{p^{a_p}(p-1)}
                     \qquad (a_p<\infty).
                     \tag{3}
$$
If both original primary groups are infinite at $p$, every $h_q$ is prime to $p$.

## 2. The two free Smith spaces are the same intrinsic subgroup

Keep $d,p$ fixed, and write $S=\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)$, $X=S^\vee$, $V=\operatorname{Sel}_p(E_d/\mathbf Q)$. These are the original usual Selmer groups. As in R3, rational $p$-torsion vanishes and the natural coefficient map identifies $V=S[p]=(X/pX)^*$. Write
$$
 X\simeq\mathbf Z_p^s\oplus X_{\rm tors},\quad t=\dim_k V,\quad A=\operatorname{length}_{\mathbf Z_p}X_{\rm tors},\quad k=\mathbf F_p .
$$
The augmentation complex in R3 §2 has $H^1(C_{\mathbf Z_p})=\varprojlim_n\operatorname{Sel}_{p^n}(E_d/\mathbf Q)$ with the usual coefficient transition. This follows from the same finite-level coefficient comparison there and inverse limits (finite-level cohomology groups are finite, so the inverse limit has no extra first derived limit in this degree). At every $n$ the coefficient inclusion identifies $\operatorname{Sel}_{p^n}$ with $S[p^n]$: globally there is no rational $p$-power torsion, and the local Kummer diagrams identify the preimage of the divisible-coefficient local condition with the finite-level Kummer image. The transition under this identification is multiplication by $p$. Thus $H^1(C_{\mathbf Z_p})=T_p S$, compatibly with reduction to $V$. The image of its reduction is exactly $S_{\rm div}[p]$. Indeed after a decomposition of the cofinitely generated group $S$ into $(\mathbf Q_p/\mathbf Z_p)^s$ and a finite group, a compatible infinite $p$-division sequence has zero finite component, whereas every element of the divisible summand killed by $p$ extends to such a sequence. The image is independent of the chosen decomposition, since it is the $p$-torsion of the maximal divisible subgroup.

The second space in R3 §2, $W=((X/X_{\rm tors})\otimes k)^*$ inside $V$, is also $S_{\rm div}[p]$: the dual of the quotient $X/X_{\rm tors}$ is exactly the maximal divisible subgroup of $S$. Therefore the two spaces denoted $U,W$ in R3 are canonically equal, not just isomorphic:
$$
                           U=W=S_{\rm div}[p].
                           \tag{4}
$$
Here the residual duality is the one already used in R3 to identify $H^2(C_k)$ with $V^*$. The coefficient comparisons are natural for the local conditions, and both images in (4) use the same finite-to-divisible coefficient map. No identification of a finite Sha class with a Mordell--Weil point is made. In particular $U$ has dimension two when the original primary is finite, even when $A$ is positive.

## 3. The ordinary connecting map with nonsplit old places

We keep the original cyclic auxiliary field $M\subset\mathbf Q(\zeta_q)$ of degree $p^j$ and the group-ring presentation $D_R$ of R3 §§1--2. Its ordinary formal-line comparison and its integral Fitting equality hold for arbitrary unramified decomposition at the study place: R3 §1 explicitly permits unramified local extensions of $p$-power degree. In particular the original group-ring element $\Theta_{d,q}$ generates $(\det D_R)$ in $R=\mathbf Z_p[\operatorname{Gal}(M/\mathbf Q)]$; no auxiliary old splitting condition is needed for this equality. The augmentation complex and the two residual endpoint groups are independent of the permitted auxiliary primes, by the local acyclicity in R3.

Let $\chi$ denote the additive character of the actual degree-$p$ quotient, with orientation chosen as in R7. More generally allow finite linear combinations of such characters at permitted inert auxiliary primes. At first order the representation is $E[p]\otimes_k k[\epsilon]/\epsilon^2$, with additional action $1+\epsilon\chi$. Define the connecting map $D_1(\chi):V\to V^*$ using the ordinary Selmer cone and its coefficient sequence, as in R3 §3 and R5 §3.

We verify the points needed also when the old study place has nontrivial unramified $\chi$. At $p$ the ordinary CM connected and étale lines split over $\mathbf Q_p$ (the CM idempotents act on the good $p$-divisible group over $\mathbf Z_p$). The two-dimensional coefficient module is a finite étale twist over $\mathbf Z_p$, since $\chi$ is unramified there. Its étale elliptic summand has Frobenius with semisimple eigenvalue $\alpha\ne1$ mod $p$ as in R3, so Frobenius minus identity is invertible on that summand even with the unipotent factor. The flat $H^1$ of this étale summand is zero by the Frobenius cokernel formula. The ordinary formal summand has zero generic $H^0$ by nontrivial inertia; its Tate dual is the étale summand with zero $H^0$. The local Euler characteristic thus makes its generic $H^1$ of dimension two over $k$. For nonzero $\chi$ the middle module is the $\pi^2$-torsion of the actual degree-$p$ trace kernel with good unramified local twist; R7 proves that its flat Kummer group has dimension two and is its usual Kummer image. It lies in the formal summand by the vanishing of the étale flat $H^1$ and the finite flat splitting. It therefore equals the entire formal-line $H^1$. For $\chi=0$ this is the direct sum of the original conditions. The endpoint conditions are the same as R3. At other old bad places and the permitted auxiliary primes the local cohomology of both endpoints is zero, as in R7; by the exact sequence this holds in the middle too. At other good places use the unramified condition. Thus this is the actual usual first-order condition, not a modified one. At $p$ the full formal-line cochain subcomplex also gives the correct local term when $\chi$ varies.

Two properties of the connecting map will be used:

* It is linear in $\chi$. For finitely many characters use the union of their allowed ramification sets; enlarging this set changes none of the residual groups, since the added inert auxiliary places have both full and unramified local complexes acyclic. Use the common underlying cochain vector spaces with the middle differential $d_0+\epsilon d_\chi$. The correction $d_\chi$ is linear in $\chi$ by the explicit action formula, including on the formal line at $p$; restriction and inclusions are the same coefficient-linear maps. On endpoint cohomology the connecting map is represented by $d_\chi$ applied to the constant lift. This proves linearity in the common, fixed identification of endpoint groups. For the actual $q$, derived base change in R3 §2 identifies this map with the coefficient of $\epsilon$ in $D_R$.
* Its image is the annihilator of its kernel in the fixed pairing $V,V^*$. The middle duality is the perfect pairing $e_p(x,y)[\epsilon](a\bar b)$ on pure tensors, where $\bar\epsilon=-\epsilon$, as in R3 §3. It is invariant for every $\chi$. At $p$ the formal line is self-annihilating (local duality and the two split lines); at the remaining places the local comparisons just made give self-annihilating conditions. The exact coefficient sequence and finite Poitou--Tate therefore identify the annihilator of the image of the connecting map with the liftable space for the dual middle representation. This space is exactly the same kernel, by the middle duality exchanging inclusion and projection up to sign. This is the argument of R3 §3 with the nonsplit ordinary local term now verified.

These assertions do not impose that the entire residual Selmer group be two-dimensional.

## 4. Uniformity of the connecting map on every old Frobenius fibre

Use the fixed cochains $x_{d,i},b_{d,il}$ and the old finite ramification set $S_p$ in R7 §2. As in R7, for a fixed finite set of study primes take the common base field containing their residual division fields, old radicals and the cyclotomic fields fixing exact depths. Choose a base Frobenius element $\sigma$ with the required congruences, and use the zero $x$-fibre; all lifts of $\sigma$ reduce to this fibre by the conjugation argument in R7. The orientation of each $\chi_q$ is fixed by the same $\mu_p$ identification at a chosen prime above $q$. Changing that choice only rescales the corresponding first-order parameter and preserves our valuations. By R7, all old local characters are constant for this fixed base element, and the symmetric matrices of normalized unramified evaluations of the cup primitives $b_{d,il}(g)$ are uniformly distributed jointly on their full product in this fibre. The assertion follows from R4's zero-translation commutators; R7 proves it before doing the unit count.

We explain why this uniformity transfers to the *actual* connecting matrix, including its restriction to (4), instead of only to the whole residual matrix's rank. For a single $p$, let $\mathcal H$ be the vector space of finite combinations of characters of allowed inert auxiliary primes, chosen in their zero $x$-fibres, whose **sum** is trivial locally on the entire fixed old set. Work with any finite union of their conductors when comparing cochains. On $\mathcal H$ the obstruction form $B(\chi)$ is linear and symmetric, with
$$
 B(\chi)_{il}=\sum_{r\mid\operatorname{cond}(\chi)\ {\rm auxiliary}}
          \operatorname{inv}_r(\chi_r\cup b_{il,r}).
          \tag{5}
$$
Use additive $k$ coordinates for the invariants. To justify (5), use exactly the local computation in R5 §3, R36 §§3--4: at all old places the **sum** character is zero, so its local lift is split; at each auxiliary prime all endpoint cocycles vanish identically on the local decomposition group (unramified and zero Frobenius), and the local middle cohomology vanishes; the remaining global cup-primitive correction is the displayed invariant. At the other places all terms are unramified. The contribution of an unramified summand at any auxiliary place vanishes because $b_{il,r}$ is unramified. Thus the computation applies whether or not the individual summands were trivial at the old places. It also applies to zero $\chi$, giving zero. Exactness of these local conditions and the identification of the obstruction radical with the liftable space follow from the same R36 computation. In particular $\ker D_1(\chi)=\operatorname{rad} B(\chi)$ for $\chi\in\mathcal H$. All symmetric forms occur on $\mathcal H$, already on its subspace spanned by the old-split auxiliary characters in R5 §3. We use the uniform choice of endpoint bases in that result.

By the linearity of $D_1$ and $B$, the former factors on $\mathcal H$ as a linear map $\Lambda$ of the space of symmetric forms: if $B(\chi)=0$ then $D_1(\chi)=0$. For any rank-one form $\ell^2$, the kernel identity and the image-annihilator property of §3 imply $\Lambda(\ell^2)=c_\ell\ell^2$ for a nonzero scalar. The elementary argument in R5 §3 gives a single nonzero scalar $c_d$: compare
$$
 (e_i+e_j)^2+(e_i-e_j)^2=2(e_i^2+e_j^2)
$$
in a basis of $V^*$, and then subtract the two squares to obtain the mixed terms. Since $p$ is odd, comparison of their three independent coefficients gives equality of all four scalars and $\Lambda(e_ie_j)=c_d e_ie_j$. Thus on this entire old-neutral space
$$
                            D_1(\chi)=c_d B(\chi).               \tag{6}
$$
For simultaneous colors the same proof applies separately, since the projection onto each symmetric space is surjective. Each scalar is fixed in the chosen bases; it is not a function of the individual auxiliary prime.

Next $D_1(\chi_q)$ itself is symmetric, even for a nonsplit old character. Here is a direct algebraic check avoiding any assumption about a noncanonical local correction. For any symmetric map $J:V\to V^*$ there is a $\chi'\in\mathcal H$ with $D_1(\chi')=J$ by (6). The representation for $\chi_q+\chi'$ still has the same true ordinary local conditions, so $D_1(\chi_q)+J$ has image equal to the annihilator of its kernel by §3. For any nonzero $v\in V$ choose $J$ symmetric with $Jv=-D_1(\chi_q)v$; this is always possible by extending $v$ to a basis and prescribing its first column and first row. Then $v$ is in the kernel of $D_1(\chi_q)+J$, so it also annihilates its image. Since $J$ is symmetric this says $D_1(\chi_q)^t v=D_1(\chi_q)v$. Vary $v$ to prove symmetry.

Within the fixed base element and zero fibre choose any reference auxiliary $q_0$ there, supplied by Chebotarev as in R7. The character $\chi_q-\chi_{q_0}$ belongs to $\mathcal H$, since all old restrictions agree. By (5), its form is the common normalized scalar times the difference of the two unramified evaluation matrices, with no old correction. This is also exactly the difference given by (2) of R7: the old term there is constant on the fibre. Consequently $D_1(\chi_q)$ is the fixed symmetric matrix $D_1(\chi_{q_0})$ plus a fixed invertible scalar times the difference of the uniform symmetric evaluations. This is an affine bijection of the full symmetric space onto itself. In a common base fibre for finitely many study primes the same argument is applied to each prime and color; by R7 the evaluations have full product distribution. The product of these affine bijections preserves it. The valuation events are conjugacy-invariant (a change of prime over $q$ changes the character parameter by a unit, and the original coefficient is unchanged up to a unit). Hence the zero-fibre conjugation argument, averaging over base elements, and Chebotarev from R7 give the joint uniform distribution of the connecting maps for these valuation tests on the **full** progression. There is no asserted error estimate uniform in varying $p$ or in the number of imposed study primes.

## 5. Exact density for the original full-depth quadratic coefficient

Suppose the original primary at $p$ is finite for $d$, so $s=2$ and $A=A_{d,p}$ by the usual Kummer sequence. In the Smith bases of R3 §4, use (4). The bottom block of the first coefficient is exactly the restriction of the connecting pairing to $U\times U$, up to invertible changes of bases. In any single fixed basis of $V$ adapted to $U$, the restriction of a uniform symmetric $t$-by-$t$ matrix to this two-dimensional space is a uniform symmetric two-by-two matrix: every choice of its three entries has the same number of extensions. Thus its nonsingularity probability is exactly $1-1/p$. Indeed for $\left(\begin{smallmatrix}x&y\\ y&z\end{smallmatrix}\right)$, when $x\ne0$ there are $(p-1)p$ singular choices, and when $x=0$ singularity forces $y=0$ and leaves $p$ choices of $z$, totaling $p^2$ of $p^3$.

The determinant expansion in R3 §4 is valid for all auxiliaries, whether that block is invertible or not:
$$
 \det D_R\equiv T^2p^A\det B_0 \pmod {I^3},
 \tag{7}
$$
where $T=g-1$ and $B_0\bmod p$ is the just-described block. Indeed after the constant Smith diagonalization the last two rows are divisible by $T$, and selecting their first coefficients forces all remaining rows to use their constant diagonal entries in degree two. The class group $I^2/I^3$ has order exactly $p^j$. Since $(\Theta_{d,q})=(\det D_R)$ in the local ring by R3 §1, the original element has the same leading class up to unit augmentation; if the determinant is zero, both are zero. Equation (7) proves that the leading valuation is at least $A$ and for $j>A$ it equals $A$ exactly when the block is nonsingular. If $j\le A$ it is zero. For $s>2$, the last $s$ rows already have $T$ as factor, so the quadratic class is zero, agreeing also with the R5 comparison. This proves (1) and its joint density assertion.

R5 identifies the $p$-part of the order of the original two-sign class $C_q$ with the larger of the orders of the two quadratic components. The unit factors there do not affect valuation. At depth $j>a_p$ the largest possible $p$-order is $p^{j-a_p}$, and only the colors with $A_{d,p}=a_p$ can achieve it. Their block events are independent by §4. This proves (2). At fixed $p$ the relative density of $p^j\parallel(q-1)/2$ on good inert auxiliary primes is $p^{-j}$ for $j\ge1$, from the prime number theorem for the fixed reduced progressions modulo $4p^{j+1}$. Sum (2) over $j>a_p$: the tail at $j>J$ is contained in the progression $p^{J+1}\mid(q-1)/2$ with relative density $1/\varphi(p^{J+1})$, tending to zero as $J\to\infty$. The geometric sum is $1/(p^{a_p}(p-1))$, which proves (3). This passage uses only fixed-prime density limits and not an unproved uniform Chebotarev estimate.

## Scope and registered inputs

- R3, *Optimal original augmentation coefficients at a fixed ordinary prime*, §§1--4, and R5, *Optimal original classes at all sufficiently large odd study primes*, especially §3 and the original absolute-cycle comparison. These provide the actual Fitting equality in the ordinary case, the coefficient comparison and old-split full symmetric prescription.
- R7, *Distribution of original unit classes on all inert auxiliaries*, §§1--2, supplies the nonsplit flat Kummer calculation and the full joint zero-fibre cochain-evaluation distribution. Its §3 only concerns units; the present result treats arbitrary finite positive $A_{d,p}$ and the true leading coefficient at all depths $j>A_{d,p}$. R6 is a separate fractional-moment upper bound.
- R127 of #85 uses an anticyclotomic split auxiliary ray and alternating variation, different from the rational cyclotomic inert auxiliary progression used here.
- For supersingular study primes R5's Fitting multiplier argument is only guaranteed on its chosen family. We have not proved the full progression analogue there, and do not extend (1)--(3) to supersingular study primes. No unregistered external theorem or Lean assertion is used.

The density equals a function of the unknown original usual primary groups. It supplies **no new successful study prime**, no lower bound on how often $a_p<\infty$ as $p$ varies, and no proof of either completion standard. Even near-unit conditional densities in $q$ cannot be exchanged for a horizontal density in $p$. The genuine missing step remains original infinite prime support, and then the cofinite vanishing and finite exceptions for the same curve.
