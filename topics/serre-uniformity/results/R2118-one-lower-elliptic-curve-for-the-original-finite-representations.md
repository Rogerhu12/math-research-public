# R2118 supplement. One lower elliptic curve for the original finite representations

**Status: proved.** Sections 1–8 retain their quadratic-good local hypothesis. Section 9 proves the simultaneous finite-module descent for all the original exceptional primes, retaining the actual tame potentially-good type when no quadratic twist is good. Section 10 gives the Smith divisibility at every original pole, the full-depth modular point-count divisibility with no congruence denominator, and the effective fixed-conductor CM alternative. Throughout, containment in a nonsplit normalizer suffices; its whole group need not occur.

Let $E/\mathbf Q$ be non-CM, $p>37$, and suppose that the exceptional image on $E[p]$ is contained in the normalizer of a nonsplit Cartan. Denote its quadratic quotient field by $K$ and its projective field by $F$. Let $h$ be the greatest integer for which the original image at $p^h$ normalizes a lift of the nonsplit Cartan. It is finite by the open image theorem. Assume that $E$ has a quadratic twist with good reduction over $\mathbf Q_p$. This holds, for instance, for $p\equiv1\bmod12$ since the reduction is potentially supersingular and neither $0$ nor $1728$ is supersingular in this congruence class.

At a pole put $s_q=v_p(-v_q j(E))$. The original Tate-line criterion gives $s_q\ge h$, and $q\notin\{2,3,p\}$. Define
$$
 m=\min_q s_q,\quad\min\varnothing=\infty,\qquad
 \Sigma_a=\{q:v_qj(E)<0,\ s_q<a\}\quad(a>h).
$$
Take a single global quadratic twist $E_0$ good at $p$ and semistable at all poles. Indeed, at each odd pole include its prime in the twisting squareclass precisely when the quadratic splitting character is ramified. Choose the parity of its valuation at $p$ from the prescribed good twist. At an odd prime two local quadratic characters with the same restriction to inertia differ by an unramified character. Further changes at $2$ are allowed and must be charged in the conductor. Write
$$
 \bar\rho=E_0[p],\qquad N_0=N^{(p)}(\bar\rho),\qquad
 L_a=N_0\prod_{q\in\Sigma_a}q^2 .
$$
Here $N^{(p)}$ denotes the prime-to-$p$ Artin conductor. In particular no pole divides $N_0$. The original projective field, $j$, and the integer $h$ are unchanged by this global twist.

## 1. An integral elliptic curve at the lower level

There is an effectively computable nonzero integer $I_{\rm irr}(L,K)$, defined explicitly in §4, with the following alternative for every $a>h$:

* Either $p^{a-h}\mid I_{\rm irr}(L_a,K)$, or a non-CM elliptic curve $A/\mathbf Q$ realizes $A[p]\simeq E_0[p]$, has good reduction at $p$, and has every pole in $\Sigma_a$. Outside $\Sigma_a\cup\{p\}$ it has the same conductor exponents as $\bar\rho$.
* For each specified $q\in\Sigma_a$ there is a separate alternative. Either $p^{a-s_q}\mid I_{{\rm irr},q}(L_a,K)$, using only the irrational orbits with $q$ in their level, or such a curve $A$ exists and has **multiplicative reduction at this particular $q$**.

It follows that
$$
 m>h+v_p I_{\rm irr}(N_0,K)
 \quad\Longrightarrow\quad
 \exists\,A/\mathbf Q\ {\rm non\!-\!CM},\
 j(A)\in\mathbf Z,\ N(A)=N_0,\ A[p]\simeq E_0[p].                 \tag{1}
$$
Use $a=m$ when finite, and arbitrarily large $a$ when $m=\infty$. In the nonintegral case the original curve has a pole above a prime absent from this level. When $m=\infty$ the original normalized curve already has the asserted properties. Undoing the original quadratic twist on $A$ restores $E[p]$ and preserves the new pole support. Good reduction at $p$ and the displayed conductor refer to the normalized curve.

With an additional finite integer determined by the **given whole module** $M=E_0[p^h]$, the statements above preserve $A[p^h]\simeq M$. The construction in §5 tests the full $p^h$ traces of the rational factors. The distinction between the two integers matters, including when two elliptic curves have the same residual representation.

## 2. The integral deformation ring

We use the theorem and its integral proof in Diamond, Flach and Guo, *The Tamagawa number conjecture of adjoint motives of modular forms*, Ann. Sci. École Norm. Sup. 37 (2004), §§3.1–3.2, in particular the definitions on pp. 715–717, formulas (70)–(73), and the conclusion $R^\varnothing=T^\varnothing$ and freeness for $R^\Sigma$ on pp. 720–721. [Published paper](https://www.numdam.org/article/ASENS_2004_4_37_5_663_0.pdf#page=53)

Here are the hypotheses and the passage to the finite rings actually used.

1. The residual representation is odd and modular, and is absolutely irreducible even on $G_{\mathbf Q(\sqrt{p^*})}$, where $p^*=(-1)^{(p-1)/2}p$. This field differs from $K$, which is unramified and inert at $p$. For completeness, choose a residual inertial character $\lambda|_{I_p}=\omega_2^B$ in the unramified Cartan. Its norm is the cyclotomic character, so $B=1\bmod p-1$ is odd. The original twelfth-power identity of R21 gives $12B=12$ or $12p\bmod(p^2-1)$. Therefore $\gcd(B,p+1)$ divides $12$ and is odd, hence divides $3$. The actual projective rotations have order $d\ge(p+1)/3$, without any hypothesis that the image is the entire normalizer. The index-at-most-two subgroup on restriction retains a rotation of order at least $d/2>2$ and an element outside the rotations, since the two quadratic fields differ. The two rotation eigenlines over the algebraic closure are exchanged by that element. The good supersingular curve $E_0$ gives Serre weight two.
2. DFG work with the dual convention and a residual representation of minimal conductor among its character twists. Take duals when applying their convention, and dualize back to use the usual arithmetic Frobenius Hecke traces. Choose a conductor-minimizing residual Dirichlet twist unramified at $p$. In minimizing the conductor away from $p$ one may discard the factor of its Dirichlet modulus supported at $p$: by the Chinese remainder decomposition this changes only an unramified character at every other prime. Take its Teichmüller lift $\eta$ of order prime to $p$. All the twists of $E_0$ in this paragraph refer to representations; $\eta$ need not be quadratic. In the covariant convention the determinant of the deformation is fixed as $\chi_{\rm cyc}\eta^2$. Use a coefficient DVR large enough for the residual eigenvalues, the Teichmüller twist and the coefficient extension in DFG. A finite original point is then read over $\mathcal O/p^a\mathcal O$. Valuations and divisibilities of rational integers below are stated with $v_p(p)=1$, also for a ramified coefficient extension.
3. The local condition at $p$ is the short crystalline (finite Fontaine–Laffaille) condition of weights $0,1$ in the usual convention. The actual module $E_0[p^a]$ is the quotient of the crystalline lattice of the **same good elliptic curve**. Its unramified Teichmüller twist remains in this category. At places in $\Sigma$ impose the unrestricted condition of DFG with determinant fixed. Outside $\Sigma\cup\{p\}$ impose their minimal condition. In our case the residual inertia everywhere away from $p$ has order prime to $p$. Its image under a minimal lift has reduction an isomorphism; the exceptional residual-inertia case of order $p$ does not arise. On the original potentially good representation the finite inertia has order dividing $24$ and reduces faithfully. At a pole outside $\Sigma_a$ the full Tate inertia is trivial modulo $p^a$ because $p^a\mid -v_qj(E)$. Tensoring with the chosen finite Teichmüller twist preserves the equality of the residual and lifted inertia in these assertions. It follows that the **actual** representation $E_0[p^a]\otimes\eta$ defines a point of $R^{\Sigma_a}$. This uses the characteristic-zero local lattice at $p$ and the Tate valuation at depth $a$.
4. In the proof of their Theorem 3.1, $L^\Sigma$ is free of rank two over the universal $R^\Sigma$. Its Hecke image $T^\Sigma$ acts faithfully by definition, and the action of $R^\Sigma$ factors through that image, so $R^\Sigma=T^\Sigma$ integrally. This is the finite flat order in the product of the characteristic-zero coefficient factors, as in (71)–(72) and the end of the proof on p. 721. Section 3.2 realizes the trellis by the modular eigensystems under the preceding hypotheses. Consequently a polynomial in universal traces that is zero at all the characteristic-zero factors is zero at the finite point. Merely lifting the residual system would not give this assertion.
5. Undo $\eta$ on the characteristic-zero systems and on the universal traces. The modular forms now have trivial nebentypus and level prime to $p$. At each place outside $\Sigma\cup\{p\}$ the entire finite inertial representation lifts its residual one on the common quotient of prime-to-$p$ order. This follows from minimality and the uniqueness of the characteristic-zero character on each element by Teichmüller lifting its eigenvalues. In particular scalar residual elements lift to the corresponding scalars. After untwisting, the kernels on all inertia subgroups and the invariant dimensions are those of $\bar\rho$. At $q\in\Sigma$ the untwisted wild inertia is trivial: its residual image is trivial and the kernel of reduction is pro-$p$, whereas wild inertia is pro-$q$. The new conductor exponent is at most two. Thus the modular systems in question occur among weight-two newforms at levels dividing $N_0\prod_{q\in\Sigma}q^2$. A ramified lift at one of these poles has genuine additional conductor, because the single twist made $\bar\rho$ unramified there.

A CM eigenform in this residual component must be CM by $K$. Induction from a different quadratic field would give a second cyclic subgroup of index two in the residual projective dihedral group. Its rotation group of order $d\ge(p+1)/3>4$ is the unique such subgroup. Hence traces at elements outside $G_K$ vanish identically on all the CM factors of this component.

## 3. Two universal traces with exact original valuations

Let $t_g$ be the trace after undoing the auxiliary Dirichlet twist. Every element outside $G_K$ has trace zero modulo $p^h$ on the original module. There is an outer element with trace of **exact** valuation $h$ on $T_p(E_0)$. We give the argument because the displayed divisibilities use the maximal Cartan depth.

In the original Cartan basis the complementary endomorphisms at the first exit are $V=\mathbf F_{p^2}\sigma$, with $\sigma(x)=x^p$. By the first-exit calculation, the restriction $c|_{G_F}$ is a surjective homomorphism onto $V$. Indeed the prime-to-$p$ residual projective group has vanishing positive-degree cohomology, so a vanishing restriction would make the exit a coboundary and let the Cartan lift one layer further. Its nonzero image is the whole irreducible $V$. For an outer element $\gamma$ with reduction $d\sigma$, multiplication by $B\sigma$ contributes matrix trace $\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(B\bar d)$. For $u\in G_F$ the Cartan part of $u$ reduces to a scalar unit. Comparing $u\gamma$ with $\gamma$, after removing this scalar, the first nonvanishing difference in the trace modulo $p^{h+1}$ is exactly this trace pairing on $c(u)$, times a unit. Higher digits in the Cartan part multiply a conjugate-linear element of trace zero, and on a linear contribution already divisible by $p^h$ only the residual scalar enters. The pairing is nonzero for some $u$. Thus $\gamma$ or $u\gamma$ has the asserted valuation. [First-exit note, §§1–2](../notes/2026-12-08-the-off-diagonal-class-and-the-units-of-the-original-projective-division-field.md)

There is a separate trace at every true pole, even at one deeper than $h$. Choose a tame inertia element $\tau$ with $\rho_{E_0}(\tau)=1+p^s X$ on $T_p(E_0)$, where $s=s_q$ and $\bar X$ is a nonzero rank-one nilpotent. The original residual Cartan decomposition writes $\bar X=A+B\sigma$. One has $B\ne0$ because a nonzero Cartan element is invertible. Choose $\gamma$ outside $G_K$ with residual matrix $d\sigma$ such that $\operatorname{Tr}(B\bar d)\ne0$; the rotations span $\mathbf F_{p^2}$ over $\mathbf F_p$. For $a>s$ the original value of
$$
                        t_{\tau\gamma}-t_\gamma                                  \tag{2}
$$
has valuation exactly $s$ modulo $p^a$. The Cartan part $A$ multiplied by $d\sigma$ has trace zero. Both terms in (2) are outer since $\tau$ lies in $G_K$. Thus (2) vanishes on every CM factor and on every factor unramified at the specified $q$. It uses no normalizer assumption beyond depth $h$.

Denote by $T$ the first outer trace (of valuation $h$) or the difference (2) (of valuation $s_q$). For each required non-CM eigenform $f$ choose a prime $r_f\nmid pL_a\operatorname{disc}K$ and let $P_f$ be the minimal polynomial of $a_{r_f}(f)$ over $\mathbf Q$. The integral identity
$$
                       T\prod_f P_f(t_{\operatorname{Frob}_{r_f}})=0              \tag{3}
$$
holds whenever the chosen orbits include every non-CM localized factor on which $T$ may be nonzero. Check it in the product of characteristic-zero fields. On a remaining factor its own polynomial kills its Hecke eigenvalue under every coefficient embedding. Additional irrelevant orbits only multiply the left hand side. The chosen Frobenius lifts can be arbitrary at the primes good for these finite-layer and modular representations.

For example, select an inert auxiliary prime with $a_{r_f}(f)\ne0$ for every non-CM $f$ (possible by the quadratic self-twist criterion). Then, respectively,
$$
 p^{\min(h,a-h)}\mid\prod_{f}|P_f(0)|,\qquad
 p^{\min(h,a-s_q)}\mid\prod_{f:\,q\mid N_f}|P_f(0)|.                        \tag{4}
$$
Indeed the original product is zero modulo $p^{a-h}$ or $p^{a-s_q}$, and its individual auxiliary traces are zero modulo $p^h$. One can take $a=s_q+h$ for the specified prime, retaining only levels supported on poles strictly shallower than $s_q+h$. Different specified primes can require different newforms. Ordinary level raising already supplies individual non-CM residual systems at Tate primes. Equations (1), (3) and (4) use the actual deformation at the higher finite layer.

## 4. Eliminating every irrational coefficient field with a nonzero integer

Each non-CM orbit $f$ whose coefficient field is different from $\mathbf Q$ has an inert prime $r\nmid L\operatorname{disc}K$ with **irrational** $a_r(f)$, even after discarding any finite list. If all these traces were rational, the virtual representations
$$
 [\rho_f]-[\rho_f\otimes\epsilon_K]
 \quad\text{and}\quad
 [\rho_{f^\iota}]-[\rho_{f^\iota}\otimes\epsilon_K]
$$
would agree for every coefficient conjugation $\iota$. Compare over a common algebraic closure at an auxiliary adic place: their traces vanish on $G_K$, agree on the dense set of exterior good Frobenius elements, and hence agree on the whole group. The positive coefficient of $[\rho_f]$ on the first side is one since $f$ has no self-twist by $K$. On the second side the only possible positive contribution is $\rho_{f^\iota}\simeq\rho_f$. This gives $f^\iota=f$ by multiplicity one, contradicting irrationality of the coefficient field. The same argument without coefficient conjugation proves the nonzero inert trace assertion for general non-CM forms.

At the chosen prime define
$$
 \mathcal A_r=\{z\in\mathbf Z:z^2\le4r\}\cup\{r+1,-r-1\},\qquad
 I_f(r)=\prod_{z\in\mathcal A_r}|P_f(z)|.
$$
This is positive because an irreducible polynomial of degree greater than one has no rational root. For the finite list of all irrational non-CM orbits at levels dividing $L$, choose two disjoint lists of auxiliary primes, one choice per orbit in each list. Let $I_{\rm irr}(L,K)$ be the product of the integers $I_f(r)$ in both lists; the empty product is one. Use only orbits of level divisible by $q$ for $I_{{\rm irr},q}(L,K)$. The lists can be found by enumeration using newforms and exact eigenvalues; the inert-trace argument proves termination. At least one entire list avoids any subsequently specified $p$. A fixed multiple of $L$ can be used instead of the exact upper level bound.

If the localized component has no relevant non-CM rational eigenform, (3) holds using just the irrational forms on that list. For $r\nmid pL_a$ the original curve $E_0$ has a Frobenius trace in $\mathcal A_r$ on its characteristic-zero Tate module. In the potentially good case the residual inertia is trivial there and finite inertia of prime-to-$p$ order is detected on reduction, so it is good and the Hasse bound applies. At an omitted pole it is multiplicative, and the trace is one of the two Tate values. These alternatives include every such auxiliary prime. Thus the original value of the product of polynomials divides the fixed nonzero integer. Evaluation of (3) gives the **uncapped** exponent $a-h$ or $a-s_q$ in §1. Each factor in this division is an actual nonzero rational integer.

If a relevant rational eigenform does exist, Eichler–Shimura gives an elliptic curve $A/\mathbf Q$ with the corresponding compatible system. It is non-CM, has $A[p]\simeq E_0[p]$, and has good reduction at $p$. Away from $\Sigma_a\cup\{p\}$ its characteristic-zero inertia is finite, giving potentially good reduction. When $T$ is (2), a relevant rational factor must be ramified at $q$. Its residual inertia is trivial. Potentially good elliptic inertia has order prime to $p$ and would reduce faithfully. A ramified quadratic splitting character in the potentially multiplicative case would also be detected modulo $p$. Consequently $A$ is genuinely multiplicative at the specified $q$. This proves both alternatives and (1).

For instance at $p\equiv1\bmod12$ one can arrange $N_0\mid2^8\operatorname{rad}(D_{\rm odd})^2$, where $D_{\rm odd}$ is the odd part of $|\operatorname{disc}K|$. At odd primes unramified in $K$ outside $p$, potentially good inertia is in the Cartan; its element orders are among $1,2,3,4,6$. In the nonsplit Cartan every such element of determinant one is scalar since $p\equiv1\bmod12$. Remove all remaining ramified scalar quadratic characters by including those primes in the one twist. At an odd ramified prime wild inertia of odd order would have to lie in the Cartan (the quotient has order two), and again only scalar signs survive. Thus the conductor exponent is at most two. At $2$ allow the full elliptic conductor bound eight. This gives one integer depending only on $K$ in (1). Its valuation may cover the entire omitted depth.

## 5. Preserving the complete given module

For a fixed $M=E_0[p^h]$ enlarge the integer of §4 as follows. For every rational non-CM eigenform under consideration take a curve $A_f$ in its isogeny class. If $A_f[p^h]\not\simeq M$, select a prime $t\nmid pL_a\operatorname{disc}K$, unramified in both finite representations, such that the traces on Frobenius differ modulo $p^h$. This selection does not require $t$ to be inert.

Here is the trace criterion being used. A residual semisimplification distinct from the absolutely irreducible one of $M$ is detected already modulo $p$ by characteristic polynomials and Chebotarev. Otherwise both residual representations are absolutely irreducible. Select four group elements whose matrices form a basis of the full residual matrix algebra, and lift to $\mathbf Z/p^h$. The matrix trace pairing is perfect. If all group traces agree, the Gram matrix of these matrices and their triple traces agree. They give bases on both sides, with the same multiplication table and the same coordinates for every group element (pair it with the four elements). This gives a matrix algebra isomorphism over the local ring, which is inner: use the images of the standard idempotents and off-diagonal matrix units to construct a basis. This proves the claim about a distinguishing Frobenius element if the modules differ. For a rational eigenform with absolutely irreducible residual representation every stable lattice is unique up to homothety, so an isogenous representative has the same integral module.

Include the factor
$$
 \prod_{\substack{z\in\mathcal A_t\\
  z\equiv\operatorname{tr}(M(\operatorname{Frob}_t))\bmod p^h}}
             |z-a_t(A_f)| .                                            \tag{5}
$$
It is nonzero by the choice of $t$. The two finite Galois modules determine the test. Use the linear polynomial $X-a_t(A_f)$ in (3) at this system; the actual value lies among the factors in (5). If no relevant rational orbit has $A_f[p^h]\simeq M$, the enlarged integer still has to be divisible by $p^{a-h}$ (or by $p^{a-s_q}$). Poor valuation forces a genuine elliptic curve realizing the full $M$ and having the claimed smaller pole support. The original global cohomological and Tate tests on the reduced support can therefore be applied to another elliptic curve carrying the same full finite representation. This implication needs the integer of (5); a residual congruence alone supplies no isomorphism at the upper layer.

## 6. The off-diagonal ray dimensions

For any finite subset $T$ of the original poles, let $\mathcal L_T\subset H^1(\mathbf Q,V)$ be the classes unramified over $F$ outside $T$ and zero over $F$ on the full decomposition groups at $p$. By prime-to-$p$ inflation–restriction this is the equivariant ray character space, with the places over $p$ split. Each such $c$ gives a first-order point $g\mapsto(1+\epsilon c(g))\bar\rho(g)$ with $\epsilon^2=0$. Its determinant is fixed since $V$ has trace zero. Over $\mathbf Q_p$ the class is locally a coboundary, because it vanishes on decomposition over $F$ and the quotient has order prime to $p$. Thus the first-order module is locally the scalar extension of the residual finite-flat module. At every prime outside $T,p$ the same argument on inertia gives minimality.

Let $J$ be the ideal generated in the untwisted integral trace ring for $\Sigma=T$ by all the outer traces, and let $\mathfrak m$ be the ambient maximal ideal. Evaluation to first order gives an injection from $\mathcal L_T$ (after residue scalar extension) into $(J/\mathfrak m J)^\vee$. Indeed a nonzero class has nonzero restriction to $G_F$, and all its coordinates are detected by the pairings of §3. One can subtract $t_\gamma$ times the residual scalar of $u$ from $t_{u\gamma}$, for all $u\in G_F$ and all outer $\gamma$; the resulting scalar evaluations separate the entire homomorphism. The same trace pairing remains perfect after scalar extension. The ideal $J$ is torsion-free over the coefficient DVR and vanishes on all CM coordinates. Thus $\dim\mathcal L_T$ is bounded by the number of embedded characteristic-zero non-CM systems in the component, counting the degrees of the local coefficient factors over the base field. With the differences (2) on inertia, the dimension of the restriction to a specified $q\in T$ is bounded by the number of such systems ramified there.

If $u_+$ and $u_-$ count the split and inert poles in $T$, respectively, then
$$
                       \dim_{\mathbf F_p}\mathcal L_T\ge2u_++u_--1 .
$$
Use the ray sequence of $\mathcal O_F[1/p]$ with the product of the primes over $T$ as modulus. In the quotient by $p$ the connecting image of the ordinary localized class group's $p$-torsion can cost at most its $V$ multiplicity. The quotient of that class group by $p$ restores the same multiplicity. These kernel and cokernel modules have the same class by the exact sequences of multiplication by $p$ on a finite abelian $p$-group with Galois action; their reductions are semisimple. The localized unit module accounts for one $V$: the ordinary unit multiplicity is one by Dirichlet and the reflection eigenlines, and the permutation module of places over $p$ has no $V$ since the good supersingular twist gives the full rotation group on projective inertia. At a split pole the residual projective decomposition is trivial and $q\equiv1\bmod p$. Its residue $p$-quotient contributes two by induction. At an inert pole the decomposition is a reflection, with residue action $q\equiv-1\bmod p$, contributing one. This gives the bound with arbitrary class group. The residual existence assertion at a single Tate prime also follows from classical level raising; it is not an independent exclusion.

R1714 and R1766 and the fixed Gaussian and Eisenstein calculations already give stronger minimal-depth conclusions under their fixed-model hypotheses; R1281–R1282 already exclude the entire class-number-three row at $p\equiv1\bmod3$. The present alternatives concern actual finite points at arbitrary varying $K$ and arbitrary omitted pole depths. They leave the cases where the nonzero integers pay the depth or a lower elliptic curve realizes the required module.

## 7. One effective integer preserves all the full modules at a fixed lower level

There are in fact **nonzero, effective integers depending only on $L,K$** for the full-module alternatives. The same holds for the marked prime version with the additional index $q\mid L$. This removes the dependence of the integer in §5 on the input finite module. In particular, there is such an $I_{\rm full}(L,K)$ for which
$$
 m>h+v_p I_{\rm full}(N_0,K)\quad\Longrightarrow\quad
 \exists\,A/\mathbf Q\ {\rm non\!-\!CM},\
 j(A)\in\mathbf Z,\ N(A)=N_0,\ A[p^h]\simeq E_0[p^h].                \tag{6}
$$
At a general allowed level $L$ divisible by $L_a$, the same alternatives as in §1 hold with $p^{a-h}$ and, at a specified pole, $p^{a-s_q}$, with the entire original module in the rational branch.

Start with the irrational factors in §4. For each rational non-CM orbit $A_f$ in the appropriate level list pick two different primes $r_1,r_2\nmid L\operatorname{disc}K$ inert in $K$, with $b_i=a_{r_i}(A_f)\ne0$. For either usable prime ($r_i\ne p$), if $P=p^h\nmid b_i$, then the original outer trace is zero modulo $P$ and differs from $b_i$. Include both fixed nonzero integers
$$
                     \prod_{\substack{z\in\mathcal A_{r_i}\\z\ne b_i}} |z-b_i|.
$$
These pay for the linear polynomial $X-b_i$ used at the actual finite point. If this test fails, choose any one of the two primes different from $p$. Then $P$ divides its nonzero integer $b_i$. Therefore all remaining $P$ occur among the prime powers dividing the fixed nonzero integer $b_1b_2$. A collision with one auxiliary prime introduces no unbounded family of $P$.

Fix one of these finitely many $P$. Every possible normalized $M=E_0[P]$ is unramified away from $pL$. Indeed at all poles its Tate monodromy vanishes at depth $h$; at all other finite primes away from $p$ its finite inertia reduces faithfully. Its kernel field is Galois of degree at most $d=|\mathrm{GL}_2(\mathbf Z/P)|$. These finitely many possible fields and modules can be enumerated effectively. For clarity, a degree-at-most-$d$ field unramified outside $pL$ has discriminant exponent at $\ell\mid pL$ at most $d(1+\lfloor\log_\ell d\rfloor)$. In a local factor, pass to the maximal unramified subextension and use a uniformizer with Eisenstein polynomial of degree $e$. In the derivative the nonzero terms have mutually distinct valuations modulo $e$, so the different exponent is at most $e-1+e v_\ell(e)$ from the leading term. Multiplying by residue degrees and summing gives the bound. Effective Hermite enumeration follows, for instance by bounding a basis of the integers using the Minkowski lattice and its covolume, then taking a small integral linear combination distinguishing all embeddings. More explicitly the shortest nonzero integral vector has Euclidean norm at least one by the norm product. Minkowski's second theorem bounds $d'$ independent integral vectors for each degree $d'\le d$ in terms of this positive lower bound and the discriminant. For each pair of embeddings their difference gives a nonzero linear functional on this basis of the field over $\mathbf Q$. A coefficient grid of side greater than $\binom{d'}2$ cannot be covered by the union of their hyperplanes. A bounded primitive element with bounded conjugates results. Enumerate its bounded integral monic polynomials, retain Galois fields with the stated ramification, and enumerate the homomorphisms of each finite Galois group to $\mathrm{GL}_2(\mathbf Z/P)$. Retaining the cyclotomic determinant and absolute residual irreducibility suffices. This is a finiteness algorithm; its list can substantially exceed the set of elliptic modules.

For each enumerated module not isomorphic to $A_f[P]$ use the genuine distinguishing prime from §5 and include its factor (5). Multiply all these integers for all the finitely many remaining $P$, all relevant rational forms and all choices just described. This gives $I_{\rm full}(L,K)>0$. At the actual prime, every nonmatching rational orbit is removed in (3) by one of these precomputed linear polynomials. A matching rational factor that can contribute $T$ supplies the asserted elliptic curve. The identical construction with the restricted orbit list gives $I_{{\rm full},q}(L,K)$. In these statements one retains the original conductor and local conditions of §1, not just the larger upper level used for enumeration.

For $p\equiv1\bmod12$ one can use a single $I_{\rm full}(2^8\operatorname{rad}(D_{\rm odd})^2,K)$ in (6) for the indicated twist choice. Thus the sufficiently deep nonintegral cases reduce to genuine integral elliptic curves with the given level-$P$ module, for each specified $K$, without a separate list depending on the original coefficients or on $p$. The integer produced here is not a uniform bound as $K$ varies. In particular (6) does not decide inputs with $m=h$ or with an integral curve realizing their finite module.



## 8. A single lower curve for several primes and a bound from each removed pole

A separating element of the **whole weight-two Hecke algebra** gives a stronger form of the descent. The constant in this section depends only on the allowed level $L$. It is independent of the Cartan fields, the primes, the depths, the original traces and all class groups. The argument preserves more than the original Cartan depth when the gap permits it.

Choose a finite nonempty set $\mathcal P$ of original exceptional primes having the quadratic-good hypothesis above. Choose one global quadratic twist $E_0$ good at every $p\in\mathcal P$ and semistable at every pole. The conditions on the odd-prime valuations of its twisting squareclass are disjoint; at a good prime an unramified quadratic twist remains good. Let $N_0$ be the product of the conductor factors of $E_0$ at its places of potentially good reduction. These are exactly the prime-to-$p$ residual conductor factors for every $p\in\mathcal P$: the finite inertia at every other potentially good place has order prime to each $p$, each chosen $p$ is good, and every pole has trivial residual inertia. In this definition the exponents at $2$ and $3$ include the actual wild conductor.

For each $p$ take any integer $a_p\ge1$, write $\Sigma(p)=\{q:s_{p,q}<a_p\}$ over the original poles, where $s_{p,q}=v_p(-v_qj(E_0))$, and let $L$ be a common multiple of the $N_0\prod_{q\in\Sigma(p)}q^2$. The finite-ring argument in §2 works also for $a_p\le h_p$: the only ingredients for the modular point are the actual Tate monodromy and the good-$p$ finite-flat condition.

There is an effective integer $C(L)\ge1$ with the following property. Set
$$
 G=\prod_{p\in\mathcal P}p^{a_p},\qquad
 M=\frac{G}{\gcd(G,C(L))},\qquad b_p=v_p(M).
$$
If $M>1$, there is **one** elliptic curve $A/\mathbf Q$ with $E_0[M]\simeq A[M]$ as $G_{\mathbf Q}$-modules. For each $p$ with $b_p>0$, it belongs to the original modular component at $p$, has exact conductor exponents $N_0$ away from $\Sigma(p)\cup\{p\}$, and is good at $p$. In particular its poles lie in the intersection of these $\Sigma(p)$. If $s_{p,q}<b_p$, it has multiplicative reduction at $q$ and its pole there has exactly the same $p$-adic valuation depth $s_{p,q}$ as the original pole. Thus all such specified poles for all retained primes are preserved simultaneously. If $b_p>h_p$ for one retained $p$, then $A$ is non-CM and has precisely the original maximal Cartan depth at that $p$.

To construct $C(L)$, form the finite set of all **embedded**, normalized newforms of weight two and trivial character at exact levels dividing $L$, counting every coefficient embedding once and omitting repeated old vectors. Include rational forms and CM forms. Take a finite list of primes $r\nmid L$ such that their Hecke eigenvalues distinguish every pair, including pairs of conjugates. Strong multiplicity one (or equivalently Chebotarev and the attached absolutely irreducible representations) allows an arbitrarily prescribed finite exceptional set of primes. Enumerating the forms and exact coefficients gives a terminating algorithm. Choose integral weights so that the linear combination $X=\sum c_r T_r$ has pairwise distinct values $\xi_f$ on the list; one only has to avoid a finite union of proper linear hyperplanes. Use three such lists with pairwise disjoint sets of primes, allowing different weights. If there are no forms, the nonzero finite-ring point of §2 cannot occur for this $L$. For a one-element list one can include a good prime by the same construction.

For one of the lists put
$$
 F_X(Z)=\prod_f(Z-\xi_f)\in\mathbf Z[Z],\qquad
 \mathcal X=\left\{\sum c_r z_r:z_r\in\mathcal A_r\right\}.
$$
The polynomial is monic and separable since all embedded systems occur, with their Galois action, and the $\xi_f$ are distinct algebraic integers. Include in a positive integer $C_1$ each nonzero $|F_X(x)|$ with $x\in\mathcal X$ and each $|F'_X(x)|$ with $x\in\mathcal X$ an integral root. Multiply the factors for the three lists. Empty products are one.

For every two distinct rational newforms on the level list choose **two different** primes $t\nmid L$ with $a_t(A)-a_t(B)\ne0$. Include the absolute values of both differences in $C_2$, multiplying over all pairs. Write $C(L)=C_1 C_2$. All of these choices can be made before choosing any of the primes or the original curve.

Fix a $p$ with $a_p>v_p C(L)$. A list not containing $p$ can be evaluated in the integral Hecke component of §2 by evaluating its $T_r$ as untwisted Frobenius traces. The normalized elliptic curve yields a single **integer**
$$
                        x_E=\sum_r c_r\, a_r(E_0)\ \in\mathcal X,
$$
using the good characteristic-zero trace or the signed multiplicative value $\pm(r+1)$. Even if one of these places is an omitted deep pole, the Tate value agrees with every Frobenius lift. All the lists here use primes outside $L$, so a potentially good curve there must actually be good. As the formal identity $F_X(X)=0$ holds on all characteristic-zero factors, it holds in the integral ring, and $p^{a_p}\mid F_X(x_E)$. A nonzero value would divide $C_1$, contrary to the choice of $p$. Thus $x_E$ is a root. Exactly one embedded $f$ takes this value. Galois fixes this $f$ because $x_E$ is rational and the values were separated. It is therefore a rational eigenform, corresponding to an elliptic curve $A_f$.

Let $H(Z)=F_X(Z)/(Z-x_E)\in\mathbf Z[Z]$. Its value at the indicated root is $F_X'(x_E)\ne0$. If $f$ is absent from the localized component then $H(X)=0$ throughout that component. This would give $p^{a_p}\mid F'_X(x_E)$, also impossible. Consequently $f$ is present. For every $g\in G_{\mathbf Q}$ the identity
$$
            H(X)\bigl(t_g-\operatorname{tr}(\rho_{A_f,p}(g))\bigr)=0
$$
holds in the component. The second term is an actual $\mathbf Z_p$ scalar; all universal traces use the representation after removing the auxiliary Dirichlet twist. On $f$ the second factor vanishes, and on every other characteristic-zero factor the first factor vanishes. Integral faithfulness in §2 proves the identity at the original finite point. It yields equality of traces modulo $p^{a_p-v_p C_1}$ on the entire Galois group. The matrix-unit and trace-pairing argument of §5 turns this into an isomorphism of the full finite modules, including at every auxiliary place. The exponent is positive and exceeds $v_p C_2$.

For one fixed $p$, all lists avoiding it give the same rational newform. Otherwise the two forms would have trace difference divisible by $p^{a_p-v_pC_1}$ at one of their two distinguishing primes different from $p$, larger than the available valuation in $C_2$. Now fix any two retained primes $p,p'$. They have a common list avoiding both, since the three lists are disjoint. On that list $x_E$ is the very same integer, computed on the single original normalized curve. The unique embedded form with this value is the same for both primes. It follows that there is one $A$ for all of them. The isomorphisms at the distinct prime powers combine on their direct sum. Any curve in the rational isogeny class representing this form can be used, since the retained residual representations are absolutely irreducible and their stable lattices are unique up to homothety.

The local claims follow from the membership of this single form in each of the original modular components. At every removed pole $q\notin\Sigma(p)$ the corresponding lift is unramified, so $A$ is good there. If $s_{p,q}<b_p$ the original inertia at $q$ on $E_0[p^{b_p}]$ has order precisely $p^{b_p-s_{p,q}}>1$. The matching elliptic curve has trivial residual inertia and nontrivial $p$-power inertia; the potentially good and ramified quadratic multiplicative cases are excluded as in §4. The Tate formula for its multiplicative model gives the exact equality of valuation depths. If $b_p>h_p$, the original first exit is present on $A[p^{b_p}]$, so $A$ has maximal depth $h_p$ at $p$. A rational CM elliptic curve with this residual representation cannot have such a first exit: its CM field must be $K_p$ by uniqueness of the rotation subgroup (here $K_p$ denotes the global quadratic quotient for this prime). Its local CM algebra at $p$ is the unramified quadratic field and its lattice realizes the full unramified order: an element of the CM subgroup with nonsplit regular reduction generates that order over $\mathbf Z_p$. The full image normalizes the order at every depth. This proves non-CM in the asserted case.

In particular suppose $E$ is nonintegral, and take $a_p=m_p=\min_q s_{p,q}$ at every chosen prime. All $\Sigma(p)$ are empty and we may take $L=N_0$. If $M>1$, the single curve $A$ above has integral $j$ and exact conductor $N_0$, whether or not its $j$ is CM. At every original pole $q$ it is good. Put $\epsilon_q=+1$ for split multiplicative reduction of $E_0$ at $q$ and $-1$ for nonsplit reduction. Matching the whole composite finite representation gives the **simultaneous divisibility**
$$
 M\ \mid\ \gcd_{q\mid\operatorname{den}j(E)}
                      (q+1-\epsilon_q a_q(A)).
$$
None of these integers is zero: it is the number of points of the good reduction of $A$ or of its unramified quadratic twist. Each lies between $(\sqrt q-1)^2$ and $(\sqrt q+1)^2$. Accordingly, also when $M=1$,
$$
 \boxed{\displaystyle
  \frac{\prod_{p\in\mathcal P}p^{m_p}}
       {\gcd\!\left(C(N_0),\prod_{p\in\mathcal P}p^{m_p}\right)}
  \ \le\ \min_{q\mid\operatorname{den}j(E)}(\sqrt q+1)^2 .}               \tag{7}
$$
This bounds the product of the full $p$-parts common to **all original pole orders**; those exponents can exceed the corresponding maximal Cartan depths. The left side uses one fixed constant once for the entire product, and the right side has exponent one in the size of the least pole. Neither depends on selecting a favorable pole or distributing primes among different integral companions. For a family of $p\equiv1\bmod12$ having the same $K$, the twist in §4 can be made simultaneously: pick one prime to identify and remove the scalar inertia at all other odd primes unramified in $K$, using its good twist at that prime itself. At the other chosen primes finite inertia of the potential-good model is likewise scalar before the twist and the resulting curve is good. One may then use the single upper level $2^8\operatorname{rad}(D_{\rm odd})^2$. For varying $K$ or arbitrarily large pole primes, (7) is an effective necessary condition; it supplies no absolute bound on all the original inputs.



## 9. The remaining potentially good types at the residual prime

The one-curve descent and the common-modulus estimate (7) extend to **all** original exceptional primes $p>37$. At a residual prime where a quadratic twist does not suffice for good reduction, the lower curve has the same potentially good tame inertial type there; its conductor now includes $p^2$. This last change is essential. We retain the good-$p$ formulation and prime-to-$p$ levels of §§1–8 in their original scope.

For a finite family $\mathcal P$ normalize $E$ by one quadratic twist as in §8 at the genuine poles and at those residual primes where a quadratic twist suffices for good reduction. At the other residual primes use the resulting $E_0$ itself. Let
$$
 N_{\rm pg}=\prod_{\ell:\,v_\ell j(E_0)\ge0}
                   \ell^{\,f_\ell(E_0)}
$$
be the full conductor contribution at all places of potentially good reduction, including every remaining additive residual prime. Take $L$ divisible by $N_{\rm pg}\prod_{q\in\Sigma(p)}q^2$ for each $p$. The constants $C(L)$ of §8 work as written and the true finite modules, simultaneous preserved poles and their valuations have precisely the same conclusions. At a retained prime $p$ with nonquadratic reduction replace “good at $p$” by “potentially good at $p$ with the specified tame type and conductor exponent two.” With $\Sigma(p)=\varnothing$ for all $p$ the single companion has integral $j$ and conductor $N_{\rm pg}$. In particular
$$
 \frac{\displaystyle\prod_{p\in\mathcal P}p^{m_p}}
      {\displaystyle\gcd\!\left(C(N_{\rm pg}),\prod_{p\in\mathcal P}p^{m_p}\right)}
       \le \min_{q\mid\operatorname{den}j(E)}(\sqrt q+1)^2                  \tag{8}
$$
for every nonintegral original $j$, with the same simultaneous good-fibre divisibilities as in §8. The level $N_{\rm pg}$ may vary with the input.

We give the integral modularity argument at the additional residual primes. Use Conrad–Diamond–Taylor, *Modularity of certain potentially Barsotti–Tate Galois representations*, JAMS 12 (1999), §§1.2–1.3 (weak type, acceptability and strong acceptability), §5.1 (local types and Corollary 5.1.2), Theorem 5.4.2(1). For the local classification use Savitt, *On a conjecture of Conrad, Diamond, and Taylor*, Duke Math. J. 128 (2005), in the author's corrected version, Theorem 6.23(2). The latter gives the actual smooth local ring in the required level-two inertia cases. [Conrad–Diamond–Taylor](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf) · [Savitt, corrected version](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf#page=42)

At a residual prime under consideration the original reduction is potentially good supersingular. For $p>3$ the degree of the tame good-reduction extension over the maximal unramified field divides $6$ or $4$. After omitting the quadratic-good cases the inertia has order $e=3,4,6$. Its special-fibre automorphism of order $e$ forces $j=0$ for $e=3,6$, or $j=1728$ for $e=4$. Supersingularity therefore gives $p\equiv-1\bmod e$. In the Weil–Deligne representation of the actual potentially Barsotti–Tate module the two inertia eigencharacters are inverse, each of order $e$; their determinant is unramified on the Weil–Deligne side. Frobenius exchanges them since $p\equiv-1\bmod e$. Write the tame type
$$
        \tau=\widetilde\omega_2^{\,u}\oplus
                   \widetilde\omega_2^{\,pu},\qquad (p+1)\nmid u .
$$
The order $e>2$ ensures that the two characters are distinct. Its associated weight-two local automorphic type has conductor exponent two, as is also seen by its nontrivial tame inertia on both lines and zero monodromy.

The residual inertia is semisimple of order prime to $p$ since $K$ is unramified at $p$ and the entire actual residual inertia lies in the nonsplit Cartan. It has distinct level-two characters, exchanged by the residual Frobenius: the original twelfth-power fundamental-character formula on inertia in R21 gives projective inertia order at least $(p+1)/\gcd(p+1,12)>2$, and a Frobenius is exterior since $K$ is inert. Thus the centralizer of the local Galois group consists of scalars even over the algebraic closure. The same argument used in §2 proves absolute irreducibility on the requisite global quadratic subgroup. The residual representation is modular. As in §2 one can minimize the prime-to-$p$ conductor by a Teichmüller Dirichlet twist unramified at $p$, and enlarge the coefficient DVR as in the cited theorems. The normalized finite determinant differs from the cyclotomic character by the prescribed prime-to-$p$ Teichmüller character.

The local type ring is nonzero: the actual potentially Barsotti–Tate $T_pE_0$ defines a characteristic-zero point of that type. This is also why the reduction of this particular lattice modulo **every** $p^a$ is weakly of type $\tau$ in the precise definition in CDT §1.2 (factorization through the quotient cut out by the kernels of the characteristic-zero type points). The local centralizer and the distinct residual level-two inertia characters exclude the triangular cases of Savitt's theorem. His Theorem 6.23(2),(3) now gives the complete list
$$
 \{\omega_2^{1+u},\omega_2^{p(1+u)}\}
 \quad\text{or}\quad
 \{\omega_2^{p+u},\omega_2^{1+pu}\}
$$
and the fixed-type ring $\mathcal O[[B]]$, after the allowed coefficient extension. In the second case exchange $u$ and $pu$ in the unchanged inertial type: $p(1+pu)\equiv p+u\bmod(p^2-1)$. Thus both cases satisfy **the second strong-acceptability clause** of CDT §1.2, in addition to the one-variable acceptability bound. No arbitrary finite-level action is asserted to lift to characteristic zero.

At the other places the finite point $E_0[p^a]\otimes\eta$ satisfies the very definition of type $(\Sigma(p),\tau)$ in CDT §1.3: at $v\notin\Sigma(p)\cup\{p\}$ residual inertia has prime-to-$p$ order and reduction is an isomorphism on the finite inertial image, by the Tate and potentially good arguments of §2. At the allowed primes the determinant is kept fixed. Theorem 5.4.2(1) identifies the universal **integral** deformation ring with its modular Hecke algebra, and Corollary 5.1.2 identifies the characteristic-zero product. These are the two assertions required to evaluate (3) and the separating-element identities at the finite point. After untwisting the forms have trivial character and weight two. At $p$ the nontrivial depth-zero nonsplit type in CDT §5.1 has conductor exponent two, giving the above upper level; away from $p$ the bounds in §2 apply. A recovered rational eigenform yields an elliptic curve. Its local representation at $p$ is potentially Barsotti–Tate of the given type (for characteristic-zero points, the equivalence of weak and actual tame type is Savitt's Theorem 6.24; equivalently this local automorphic type has zero monodromy and the stated finite inertia), hence its elliptic curve has potentially good reduction there. Its $j$ is therefore integral at this last type of residual prime as well. Apply the purely integral and Galois arguments of §8, using the same $E_0$ at every prime. The first-exit unit calculation assuming local splitting at $p$ is not needed for (8).



## 10. The elementary divisors at each pole and the fixed-level alternative

Use the normalization of §9, put $N=N_{\rm pg}$, suppose $j(E)$ is nonintegral and take $a_p=m_p=\min_{q\mid\operatorname{den}j(E)}v_p(-v_q j(E))$. All these integers satisfy $m_p\ge h_p$. At a pole $q$ let $\epsilon_q$ denote the splitting sign of the multiplicative curve $E_0$. None of the selected exceptional primes equals $q$. Fix an arithmetic Frobenius at $q$. On the unramified module $E_0[p^{m_p}]$ its matrix in a Tate basis, after multiplication by $\epsilon_q$, is
$$
                  \begin{pmatrix}q&t_{p,q}\\0&1\end{pmatrix}.
$$
For $0\le a\le m_p$ put $d_{p,q}(a)=\min\{a,v_p(q-1),v_p(t_{p,q})\}$. Lifting the upper-right entry arbitrarily gives the same minimum. Changing a Tate basis multiplies that entry by a unit and can add a multiple of $q-1$, so the integer $d_{p,q}(a)$ is intrinsic. The image of the matrix minus the identity has order $p^{a-d_{p,q}(a)}$ on $(\mathbf Z/p^a)^2$. Its kernel and cokernel both have elementary divisors $p^a,p^{d_{p,q}(a)}$.

If $q$ splits in $K_p$, the original arithmetic Frobenius lies in the Cartan at depth $h_p$. Its action on the primitive Tate line is multiplication by $\epsilon_q q$. A generator of any primitive rational line is a unit after identifying the underlying free module with the unramified quadratic order modulo $p^{h_p}$. Thus a Cartan element preserving this line acts as the very same rational scalar on the whole module. Comparison with the Tate quotient gives $q=1$ and $t_{p,q}=0$ modulo $p^{h_p}$. If $q$ is inert in $K_p$, the Tate criterion gives $q=-1\bmod p$, so $d_{p,q}(a)=0$. In particular
$$
             d_{p,q}(a)\ \ge\
                 {\bf1}_{q\ {\rm split\ in}\ K_p}\min(a,h_p).              \tag{9}
$$

For the single integral elliptic curve of §§8–9, with $M=\prod p^{b_p}>1$, this gives the stronger simultaneous divisibility
$$
 \prod_{p\in\mathcal P}p^{\,b_p+d_{p,q}(b_p)}
                  \ \mid\ q+1-\epsilon_q a_q(A)
                  \ \le\ (\sqrt q+1)^2 \qquad(q\mid\operatorname{den} j(E)).       \tag{10}
$$
Indeed the whole indicated kernel on $A[p^{b_p}]$ consists of points of the good reduction of $A$ over $\mathbf F_q$ after the unramified twist with Frobenius sign $\epsilon_q$. This calculation uses the same twist at $q$ for all $p$. In particular each of the split-field primes contributes its additional factor $p^{\min(h_p,b_p)}$ even for a mixed family of quadratic fields. The bound with (9) also holds trivially when $M=1$.

There is a complementary integer test which retains the **entire** common pole depths, including primes dividing $C(N)$. Take all embedded normalized weight-two, trivial-nebentypus newforms of **exact** conductor $N$, each coefficient embedding once, and set
$$
      D_N(q,\epsilon)=\prod_f(q+1-\epsilon a_q(f))\in\mathbf Z_{>0}.
$$
It is the point count of the new modular abelian variety of exact level $N$, after an unramified quadratic twist when $\epsilon=-1$. Equivalently the displayed algebraic-integer product itself defines the test. Its factors are positive in every real embedding by the Weil bound, since $q\nmid N$. Then every actual input satisfies
$$
     \prod_{p\in\mathcal P}p^{\,m_p+d_{p,q}(m_p)}
                            \ \mid\ D_N(q,\epsilon_q)                     \tag{11}
$$
at each original pole. In particular no congruence denominator occurs in (11).

To prove this fix $p$, enlarge the coefficient DVR $\mathcal O$ to split the characteristic-zero Hecke factors, and write $e_{\mathcal O}=v_{\mathcal O}(p)$. Let $R$ denote the minimal integral deformation algebra in §2 or §9, with universal representation on $R^2$, untwisted by the fixed auxiliary Teichmüller character. The original finite point gives an $\mathcal O$-linear equivariant surjection
$$
                   R^2\longrightarrow(\mathcal O/p^{m_p}\mathcal O)^2 .
$$
The coefficient map is surjective because it already contains the image of $\mathcal O$. The ring $R$ is finite flat over $\mathcal O$ and its generic fibre consists of a subset of the embedded newforms of exact conductor $N$: outside $p$ minimality preserves every original finite inertia and removes every Tate pole. At $p$ use the good case in §2 or the tame type in §9. Distinct generic factors give distinct normalized newforms after untwisting, since traces determine the absolutely irreducible representations, and the auxiliary twist is fixed.

Take cokernels of $\epsilon_q{\rm Frob}_q-1$ on the displayed surjection. Right exactness gives a surjection onto a module of $\mathcal O$-length $e_{\mathcal O}(m_p+d_{p,q}(m_p))$. The source lattice is free over the DVR. The length of its cokernel is the valuation of its determinant, whose generic factors are exactly $q+1-\epsilon_q a_q(f)$ for the indicated subset. The remaining factors in the full product are integral at the chosen place. Dividing by $e_{\mathcal O}$ proves the asserted ordinary $p$-valuation and multiplication over different $p$ proves (11). This proof does not require a comparison between integral lattices of distinct modular abelian varieties. For example, when all the fields split at $q$ the lower power in (11) is $\prod_p p^{m_p+h_p}$; (10) replaces the full modular point count by the single elliptic point count at the expense stated there.

For clarity we record the structural consequence for an arbitrary **fixed bound on the potential-good conductor**, including the CM alternatives. Fix an integer $N_*$ and allow $N\mid N_*$. In this assertion normalize each input once for all of its exceptional primes, a finite set by the open image theorem. There is a finite, effectively computable set of rational primes $\mathcal B(N_*)$ with the following assertions.

* For each input and every exceptional prime $p\notin\mathcal B(N_*)$, the full $E_0[p^{m_p}]$ is the module of a rational CM elliptic curve of integral $j$ and exact conductor $N$. One such curve works for **all** those primes of this input. They have the same quadratic quotient field, equal to the CM field of that curve, and $m_p=h_p$ for each. In particular at least one original pole has order of $p$-valuation exactly $h_p$, separately for each such prime.
* There are only finitely many rational $j$ in this family for which any exceptional prime in $\mathcal B(N_*)$ occurs. Thus, after deleting a finite set of rational $j$, every input having an exceptional prime admits this single simultaneous CM comparison for all its exceptional primes. If no elliptic curve of integral $j$ with rational CM has conductor $N$, the original exceptional rational $j$ with that $N$ form a finite set. Here “rational CM” means an elliptic curve over $\mathbf Q$ with geometric complex multiplication, with no assertion that its extra endomorphisms are defined over $\mathbf Q$.

For the construction include in $\mathcal B(N_*)$ the primes dividing $37!\,N_* C(N_*)$, and all primes not exceeding
$$
  2\sqrt{10^7}\bigl(\max\{985,20+\tfrac14 N_*(\log N_*)^2\}
                                    +4\log 2\bigr).
$$
This explicit cutoff contains every nonsplit-normalizer prime of every non-CM rational elliptic curve of conductor dividing $N_*$. Indeed apply [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) to a single prime, so the actual quotient-field degree is two, and use von Känel's published Proposition 6.1, $h_F(A)\le h(A)\le N_A(\log N_A)^2/4+9$. The displayed margin also covers the fixed archimedean normalization. This construction does not assume an effective enumeration of the rational points subsequently bounded by Faltings. [Height and conductor, §§2 and 6](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlms/tlu003).

A non-CM curve has only finitely many exceptional primes by the open image theorem, so apply §§8–9 simultaneously to all those outside the indicated set, using the one upper level $L=N_*$. Then each $b_p=m_p$, and the single integral companion cannot be non-CM by the construction of the set. The cyclic rotation subgroup identifies its CM field for every one of the primes. The integral CM action normalizes the nonsplit Cartan at every depth as verified in §8. It follows from the full isomorphism to depth $m_p$ that $h_p\ge m_p$, and the reverse inequality is the original Tate restriction. This proves the first assertion.

For the finiteness statement **fix** one $p$ in the finite exceptional set, $p>37$. The ring with $a=1$ and empty allowed pole set has the original finite point even when $p\mid C(N_*)$. At least one characteristic-zero factor specializes to the absolutely irreducible residual representation: a finite faithful Hecke order supported at this maximal ideal has such a factor after extending its coefficient field. Untwist it by the same $\eta$. The resulting residual traces are precisely those of $E_0[p]$, and absolute irreducibility gives an isomorphism over the algebraic closure of $\mathbf F_p$. Consequently there are only finitely many possible residual representations here: they occur amongst reductions of the finitely many embedded newforms of levels dividing $N_*$ at their finitely many primes over $p$. This step determines the actual two-dimensional residual module up to isomorphism, including its central character.

For each such representation take a finite number field over which it becomes trivial. Every original normalized elliptic curve in this case has its full $p$-torsion defined there. After adjoining $\mu_p$ if necessary, a symplectic basis gives a point of the same full-level curve $X(p)$ over that number field. Its geometric genus $1+(p^2-1)(p-6)/24$ exceeds one, by the full-level index, absence of elliptic stabilizers and the $(p^2-1)/2$ cusps. Faltings's theorem gives finitely many such $j$, and taking the finite unions over residual modules and over $p$ proves the assertion. The construction of $\mathcal B(N_*)$ is effective; this appeal to Faltings supplies no effective enumeration of the discarded rational $j$. Neither the set of all conductor parts $N$ nor the primes in the surviving CM-comparison case have been bounded absolutely.

## Integral specialization and simultaneous descent: details of the logical use

The result of §8 is valid with a different conductor-minimizing auxiliary Dirichlet twist in the deformation problem for each retained prime. After undoing that twist, every characteristic-zero factor belongs to the same finite list of weight-two trivial-character newforms of level dividing $L$. Therefore the separating polynomials and the single integer $C(L)$ are constructed before any of those prime-dependent deformation problems. They are not constants obtained separately for each original $K_p$ or for each coefficient field.

In the quadratic-good case, at a selected good prime $p$, the finite-flat condition is imposed on $E_0[p^{a_p}]$ as the quotient of its actual good characteristic-zero Tate lattice. At a pole omitted from $\Sigma(p)$, the original Tate monodromy is divisible by $p^{a_p}$, so the whole inertia image on this finite module is trivial. At a potentially good place away from $p$, the finite inertia has order prime to $p$ and its reduction preserves its invariant subspaces. These are the actual finite local conditions entering the deformation ring; residual modularity alone is not used to produce a higher-level point.

For the theorem used here, the minimal twist, absolute irreducibility over the quadratic subfield of $\mathbf Q(\mu_p)$, weight two, and fixed determinant have all been supplied in §2. Diamond–Flach–Guo's proof identifies $R^\varnothing$ with its finite flat trace ring and makes $L^\Sigma$ free of rank two over $R^\Sigma$. Since that module lies faithfully in the sum of the characteristic-zero realizations, a universal trace polynomial vanishing on all of them is zero in $R^\Sigma$. This is the integral assertion needed for evaluation modulo $p^{a_p}$, not only a statement about characteristic-zero closed points. See the primary paper, pp. 715–718 for the finite deformation conditions and (71), and pp. 720–723 for freeness and the modular realization.

The three disjoint sets of probe primes have two distinct uses. For a single retained $p$, at least two sets avoid $p$. Their rational eigenforms agree because two prescribed nonzero trace differences are included in $C_2$, and at least one distinguishing prime avoids $p$. For two different retained primes, at least one set avoids both. The integer $x_E$ on that set is computed on the same original curve, so its separated rational root picks exactly the same eigenform. This is what permits the Chinese-remainder isomorphism for the full composite $M$ and the product in (7). No choice of separate companions or favorable poles remains.

When $a_p=m_p$, all removed poles are places of good reduction on the common companion. Their signed integers in (7) are positive point counts; cancellation cannot make them zero. On the other hand, these integers may be large when the actual poles are large. The integer $C(N_0)$ may also grow with the original potentially-good conductor. Neither issue has been removed by this theorem. A retained module of depth at most $h_p$ can come from a CM curve, and the stated additional-depth condition is necessary for the given non-CM conclusion.

Complete proof source for Sections 1–8: commit 219ba26104059265bac325d3a0c1de75b5159b8c, blob d9f3758d9341e846a8df6402da1790df66272f45, read in full. Sections 1–6 equal the original d77c423e409d2019ce38b56620ea5144c027a6d9 source, and Section 7 equals 0261e0ef13ebf083a977e6e60c9816c6dc94ca3c. The full proof, including the stronger three-probe argument, is included above. The primary DFG finite deformation conditions and the complete integral freeness implication were read separately in this session.


## Audit of the added scope

The later complete source is c1284eb1481fdc9b1ee7eb0f4938791c2d12d7b6, blob 0406aaae2bd317ba0670e914c0246fbbe8474726. Its changes to Sections 1–8 and its complete Sections 9–10 were read independently. The earlier phrase “is the normalizer” has been replaced by the required containment statement, and the two numerical rotation bounds have been corrected to the actual order $d\ge(p+1)/3$. No full-normalizer classification is required. The needed irreducibility, uniqueness of the index-two cyclic subgroup, and the spanning of the non-diagonal trace directions all follow from these actual rotations. In the latter assertion the conjugation character on the non-diagonal space has order $d>2$ dividing $p+1$; it cannot take values only in $\mathbf F_p^\times$, whose intersection has order at most two.

For Section 9 the independently checked primary statements are CDT §§1.2–1.3, Lemma 5.1.1, Corollary 5.1.2 and Theorem 5.4.2, and Savitt's corrected Theorems 6.23–6.24. In particular, replacing the exponent $u$ by $pu$ handles the second irreducible residual pair in the exact second strong-acceptability clause. The finite point comes from the actual Tate lattice; the argument never infers that an arbitrary truncated action has a characteristic-zero lift.

The positivity and the integral determinant in (11) are essential. The lattice on the left of the surjection is finite free over the splitting DVR, and its Frobenius-minus-identity determinant is nonzero because every good weight-two factor satisfies $|a_q(f)|\le2\sqrt q<q+1$. Right exactness then controls the entire ordinary length, including both elementary divisors of the actual Tate quotient. This avoids inserting a congruence index between different characteristic-zero factors. The fixed-conductor finite-$j$ statement still permits arbitrarily large primes in the remaining CM-comparison systems as $E$ varies; it is not an absolute uniformity theorem.
