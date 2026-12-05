# R90 supplement — The full unmarked ordinary Mellin transform and simultaneous nonzero prime-index coefficients

Continue the unmarked first-layer computation for $d=137,219$ with their actual negative old maps at the fixed Gaussian CM mother $x_0$. Work first at a single sufficiently large $p$ completely split in a fixed common old Galois field $L_0$, including both realisations of the R89 reference. For each $d$ identify both the native negative target $E_{311d}$ and the rank-one reference target $E_{311}$ over the chosen local old field with the **same** elliptic curve $A=E_{0,d}$ and its same connected CM line. Use the fixed integral refinements of R89 for the profiles $\tau,\tau'=\tau(\chi_d\circ N)$; in particular the second profile for $219$ has its own old $2$-vector. Work on one common fixed old cover using one full old representative system and the same marked mother. Absorb all changes of old trace, isogenies and fixed clearings into the respective fixed maps, and transport one Néron differential $\omega_A$ to both. The maps to $A$ will be denoted $\Psi_i$, $i=d,*$ for the native and reference profiles. Returning from $\Psi_d$ to $\Phi_d^-$ multiplies its differential by a fixed nonzero old scalar, a unit at the places in question. Let $H_i=\Psi_i^*\omega_A/d\log w$ on the same Serre–Tate disk at $x_0$, and let $\mu_i$ be its bounded measure on $\mathbf Z_p$. All the preceding identifications, including the splitting of the degree-$p$ Hecke polynomial and its ordinary unit root $\alpha$, are common on this disk. Use the same target logarithm $\log_A$ with differential $\omega_A$ even when $Y_{i,0}=\Psi_i(x_0)$ has nonzero reduction.

Let $\Gamma=1+p\mathbf Z_p,\ T=[1+p]-1$. Label its group action *physically*: $\sigma_b$ is the element of the local anticyclotomic group whose inertia exponent on the roots of unity, after the common unramified base change, is $b\in\Gamma$. Define the actual bounded Mellin series
$$
 \mathcal P_i(T)=\int_{\mathbf Z_p^\times}
       x^{-1}(1+T)^{\,\log\langle x\rangle/\log(1+p)}\,d\mu_i(x)
                   \ \in\breve{\mathbf Z}_p[[T]].                    \tag{1}
$$
For a finite-order wild $\chi$, we write $\mathcal P_i(\chi)$ for evaluation at $T=\chi(1+p)-1$; extend $\chi$ trivially on $\mu_{p-1}$. By the same finite-layer local Shapiro and residual $H^0,H^2$ argument as in the first-layer result, the inverse limit under trace of the actual connected local Kummer lattices is free of rank one over $\Lambda=\mathbf Z_p[[\Gamma]]$. Indeed at every degree-$p^n$ layer the finite group-ring complex is a free line in degree one, residual dimensions $(0,1,0)$; all transition maps are induced by augmentation of group rings. A compatible basis may be chosen by successively lifting a generator. Its augmentation generates $E_A(\mathbf Q_p)^\wedge_p$. Select such a basis $e$. Write $B_i(T)\in\Lambda$ for the two localized true integral R86/R89 negative families in this basis; these are **defined using the actual $\sigma_b$ action**. If starting with an inverse-action convention for Shapiro, apply the common involution to its two coefficient series to obtain these $B_i$.

Then the following is an identity of bounded measures, with no truncation:
$$
                         B_*(T)\mathcal P_d(T)=
                         B_d(T)\mathcal P_*(T).                       \tag{2}
$$
Moreover $B_*(0)\mathcal P_*(0)\ne0$, and relative to the chosen integral basis $v_p(B_*(0))=v_p(\mathcal P_*(0))$. Therefore
$$
             \operatorname{ord}_T\mathcal P_d
                  =\operatorname{ord}_T B_d
                  =\operatorname{ord}_{(T)} z_d ,                    \tag{3}
$$
where the last term is taken on the negative *global* rank-one norm line. The native series is nonzero even if the positive usual primary group is infinite. A rational quotient of the two reference series that is a unit at the augmentation has not been assumed to be an integral power-series unit.

**Primitive Fourier comparison.** For $v\ge2$ the local unmarked new layer is the degree-$p^{v-1}$ quotient of the actual $(\mathbf Z/p^v)^\times$ split-torus downward rays. On the full ordinary disk these are the points with primitive roots $\zeta_{p^v}^a$ as multiplicative deformation parameters, with a common change of primitive root at each $v$ if the chosen descending ray or compatible frames change. The proof is the Serre–Tate CM conductor test of the first-layer result: after transporting the fixed old level along the dual canonical chains, the inverse-Frobenius canonical parent is $x_0$ on this old-split disk. The inertia action on $a$ is ordinary multiplication. The finite $\mu_{p-1}$ cofactor is summed before working in the wild quotient. In particular the pair of profiles uses *the very same* permutation $a\mapsto c_v a$ of rays; neither the choice of an old coefficient on the fixed parent nor its Hodge denominator changes the geometric ray. A fixed old repetition is included in $\Psi_i$, and both expressions below take the full tame fibre. This is equivalent to tracing the actual quotient of the old finite units on both sides, with any fixed prime-to-$p$ clearing included consistently.

Write $L_i(w)=\log_A(\Psi_i(w))$. From the integral differential expansion one has on this disk
$$
              L_i(w)=L_i(1)+
                  \int_{\mathbf Z_p}(w^x-1)x^{-1}\,d\mu_i(x).
$$
At $x=0$ use $\log w$. The coefficient bound $\lvert 1/j\rvert_p$ at degree $j\ge1$ proves convergence at every fixed $p$-power root. For a wild character $\chi$ of exact conductor $p^v$, multiplying by $\chi(a)$ and summing over **all** $a\in(\mathbf Z/p^v)^\times$ therefore gives
$$
 \sum_a\chi(a)L_i(\zeta_{p^v}^a)
   ={\mathfrak g}(\chi)\mathcal P_i(\chi^{-1}),\qquad
 {\mathfrak g}(\chi)=\sum_a\chi(a)\zeta_{p^v}^a\ne0.                  \tag{4}
$$
Indeed all constants cancel, for a unit $x$ reindex $a$ by $ax$, and for a nonunit the inner sum vanishes by primitivity, using translations by the innermost subgroup of units. At $x=0$ the omitted logarithm of a root is zero. The usual finite additive Fourier transform of a primitive character has the nonzero Gauss sum indicated, for example by orthogonality and invertibility of the finite Fourier transform.

For a point $Y$ at the wild level put $L_\chi(Y)=\sum_{a\in\Gamma/\Gamma^{p^{v-1}}}\chi(a)\log_A(\sigma_aY)$. Thus $L_\chi(\sigma_bY)=\chi(b)^{-1}L_\chi(Y)$. In the specialisation $z_{i,v}$ of the genuine compatible point system, the older term in $\alpha^{-v}(Y_{i,v}-\alpha^{-1}Y_{i,v-1})$ vanishes after applying $L_\chi$, since it is invariant under the last degree $p$. The other term is exactly the left side of (4) times $\alpha^{-v}$ and the common phase $\chi(c_v)^{\pm1}$ fixed by the choice of primitive root. This uses the scalar $\alpha$ of $A$, with no substitutions of roots for different twists or normalised $p$-part traces. Evaluating the *module identity* $B_* z_d=B_d z_*$ at this level and applying $L_\chi$ consequently yields (2) evaluated at $\chi^{-1}$; the inverse on the eigenvalue of $\sigma_b$ and the inverse in (4) are both retained. If instead the universal coefficient action is used on the $B_i$ side, that side carries the single common involution specified above.

The resulting bounded-series identity holds in $\breve{\mathbf Z}_p[[T]]$: every nontrivial finite wild character is covered, at arbitrarily large conductors. A nonzero bounded power series over the complete unramified DVR has only finitely many zeros in $|T|<1$: after removal of the common uniformizer power use Weierstrass preparation at its least index with unit coefficient. There is no division by a possibly vanishing individual Fourier value, nor any assertion that $\alpha^v\chi(c_v)$ by itself interpolates analytically.

**Reference calibration.** From the old-split full vertical trace and the two horizontal arrows at the fixed canonical parent,
$$
 \mathcal P_i(0)=L_i(1)-\frac1p\sum_{\zeta^p=1}L_i(\zeta)
                       =\frac{p+1-a_p(A)}p\,\log_A(Y_{i,0}).          \tag{5}
$$
Indeed the horizontal canonical quotient and its inverse horizontal point on the old level are the arithmetic Frobenius and inverse Frobenius of the fixed parent, up to the trivial central diamond, so **both are $x_0$**; the first vertical margin is $(a_p(A)-2)Y_{i,0}$. This argument applies on the common old cover with the central diamond split and all original old weights already inside $\Psi_i$. R86(6) likewise gives $B_i(0)e(0)=(1-\alpha^{-1})^2Y_{i,0}$ in the connected completed point module in this raw vertical normalisation. An equivalent common fixed tame repetition in the definitions multiplies both evaluations by its unit. R89 supplies a nontorsion fixed $Y_{*,0}$. Its local logarithm is nonzero and the corresponding base element has finite divisibility. Since $v_p(\log_A e(0))=1$, $p\nmid p+1-a_p(A)$ and $1-\alpha^{-1}$ is a unit, (5) proves the reference assertion even when the rank-one reference point is itself locally divisible by $p$. At the original parent $\mathcal P_d(0)=0$ by its genuine empty-star torsion.

To see the last equality and nonvanishing in (3), the compact negative global line localised at $(T)$ is free of rank one; some generator has augmentation a nonzero multiple of the fixed negative rank-one rational point, by Agboola–Howard Appendix A as used in R86 §1. The connected local logarithm of that fixed nontorsion point is nonzero. Hence global-to-local on these lines has $T$-order zero. The nonzero unmarked global negative class follows from the R86 §2 un-divided height product for the two genuine fixed test vectors. This point does *not* need positive finiteness: the positive anticyclotomic Selmer dual is torsion and its Katz characteristic series is nonzero (Agboola–Howard Th. 2.4.17), the negative derivative has a nonzero leading value at augmentation by the rank-one height calculation, and the actual local test-vector factors have nonzero augmentation. Thus the product of the two original negative norm classes is not identically zero. Equations (2)–(5) now yield (3).

**Consequences for the fixed coefficient sequence.** Put $m=p-1,\ b_k=b^-_{d,k}$ in the fixed old algebraic normalization (1) of the unmarked first-layer result. Its Igusa period is a unit; changing from the mixed characteristic local $H_d$ here to that normalization only introduces that unit power and a fixed old unit. If the original positive primary group is infinite, the integral two-$T$ result there gives $\operatorname{ord}_T z_d\ge2$. Consequently
$$
 \mathcal P_d\in T^2\breve{\mathbf Z}_p[[T]],\qquad
        \int_{\mathbf Z_p^\times}x^{-1}\log\langle x\rangle\,d\mu_d(x)=0
                            \quad\hbox{in characteristic zero}.        \tag{6}
$$
The constant mass vanishes in all cases by (5); differentiation of the bounded series (1) at zero gives the second equality. In particular, for every ordinary integer $j\ge1$ with $e=v_p(j)$,
$$
                         v_{\mathfrak P}(b_{jm-1})\ge2(e+1).           \tag{7}
$$
Indeed the unit part of $\int x^{jm-1}\,d\mu_d$ equals $\mathcal P_d((1+p)^{jm}-1)$; its argument has valuation $1+e$. The nonunit part has valuation at least $jm-1\ge2+2e$ at our large primes. This is correction at *every* $p$-adic depth of the principal Teichmüller branch, and is not a statement about the other tame characters.

More precisely, at every fixed eligible $p$ write $r=\operatorname{ord}_T z_d\ge1$. Its finiteness follows from (3). Let $c$ be the valuation of the coefficient of $T^r$ in $\mathcal P_d(T)$; it is finite and nonnegative. For all $e$ sufficiently large (depending on $d,p$) and **every** $j$ of valuation $e$, the true fixed algebraic coefficient satisfies
$$
                    v_{\mathfrak P}(b_{jm-1})=r(e+1)+c.              \tag{8}
$$
The $T^r$ term is strictly the unique term of least valuation after replacing $T$ by an argument of valuation $e+1>c$, by boundedness. The error on $p\mathbf Z_p$ has valuation at least $mp^e-1>r(e+1)+c$ for all sufficiently large $e$. This proves (8) without an exchange between two variable primes. For instance $r$ can be recovered as the asymptotic slope of the valuations of the same coefficient table along the actual indices $m p^e-1$. In the positive finite case R86 identifies it with either of the two equal augmentation Jordan lengths; no first-order height nondegeneracy is assumed.

**Simultaneous characteristic-zero nonvanishing at prime indices.** Fix once one eligible *anchor* $\ell$ completely split in the common old field, large enough for both constructions, so the two measures above exist and are nonzero for $p=\ell$. Put $m_0=\ell-1$; enlarge $L_0$, if necessary for notation only, by taking a Galois closure unramified at this chosen $\ell$. In the splitting set
$$
        \{P\text{ prime}:\ P\ \text{splits completely in }L_0,\
                                     P\equiv1\bmod m_0\},
$$
which has positive natural density, a relative-density-one subset satisfies the **simultaneous** conclusions
$$
                         b^-_{137,P-2}\ne0,\qquad
                         b^-_{219,P-2}\ne0                            \tag{9}
$$
as elements of the original old coefficient field. This conclusion does not give their valuations at $P$.

Here is the density argument. For each row the restricted analytic function on $j\in\mathbf Z_\ell$
$$
                F_d(j)=\mathcal P_{d,\ell}((1+\ell)^{m_0j}-1)
$$
is nonzero by (3). It is a convergent restricted series (the argument lies in $\ell\breve{\mathbf Z}_\ell$); its zero set on $\mathbf Z_\ell$ is finite by Strassmann or preparation, since composition with the invertible analytic parameter cannot yield the zero function. Outside the union of radius-$\ell^{-A}$ residue balls around these finitely many zeros of either row, the valuations of both $F_d(j)$ are bounded, by continuity and compactness. For $P=1+m_0j$, $j>0$, the nonunit error in the moment has valuation at least $m_0j-1=P-2$. Thus apart from finitely many small $P$, neither true coefficient in (9) vanishes on that complement. In the prescribed splitting set, $P\bmod\ell^A$ is equidistributed on the unit residues. Indeed $L_0(\mu_{m_0})$ is unramified at $\ell$, whereas $\mathbf Q(\mu_{\ell^A})$ is totally ramified there, giving trivial intersection, and Chebotarev yields the asserted distribution. Each discarded $j\bmod\ell^A$ corresponds to a single possible residue $P\bmod\ell^A$, as $m_0$ is an $\ell$-unit. Their relative upper density is at most the fixed total number of zero centres divided by $\varphi(\ell^A)$. Sending $A$ to infinity proves (9).

In fact a positive-density subprogression in the same splitting set has *both anchor valuations fixed and explicit from (8)*: choose any sufficiently large fixed $e$ for both rows and require $v_\ell((P-1)/m_0)=e$. Then for each $d$, $v_{\mathfrak l}(b^-_{d,P-2})=r_{d,\ell}(e+1)+c_{d,\ell}$. This makes no appeal to independent $\ell$-adic tests on multiple samples of one Mellin branch. The needed cross-prime question is whether the *moving* $P$-adic place can have valuation one infinitely often, or whether (6) itself can be excluded on a sufficiently large collection of those $P$. The fixed anchor proves the characteristic-zero nonvanishing in (9) while leaving this separate valuation question open.


**Exact characteristic-zero first derivative under the usual condition.** The order in (3) also combines with a *specific* prior usual anticyclotomic comparison. Let $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. On the complete positive CM Selmer space the anticyclotomic Bockstein pairing has dimension $2+\delta$, with a nondegenerate restriction to the two-dimensional rational Mordell–Weil block. We recount exactly what is used, to distinguish the full height from a local Mordell–Weil regulator.

The session's R32 integral-anticyclotomic-regulator supplement (2) already records the exact order two in the finite case. The two-curve transfer is [4ec5 R9, §4](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md); compare [a091 R45, (2)](../../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md), blob 008c2e7151c852ae309b627b02f1c022a139d285. In its sources, [mother R37, (24)–(27)](../../../rank2-sha-infinitely-many-p/results/R37-cm-period-reciprocity-nonvanishing.md) (blob 4a081d2cad7b7739703f0985eb81c7b16b6d31e4), $j_p=h^-([i]P,Q)$ uses the ordinary unit-root splitting and the difference of the two primes' global characters. For two independent rational points $P,Q$ on the actual Gaussian curve, (24) expresses $2h_{\mathfrak p}([i]P,Q)$ as the value of a fixed algebraic linear form on two logarithms in the generalized Jacobian for the modulus $O+P+Q+[i]P+[i]Q$. Symmetry of the Coleman–Gross height converts both nonlinear logarithm terms into the third-kind difference in (24). The linear form has nonzero restriction to the torus (four distinct residues). The modulus points are integrally independent, and $P,Q$ are independent over $\mathbf Q(i)$, by complex conjugation and rational independence. Hence those two lifts have algebraic group hull exactly the square generalized Jacobian, by the argument in mother R37 §3. Its compactness adjustment and the $p$-adic analytic subgroup theorem show $j_p\ne0$. The proof applies to the two given $j=1728$ curves as verified in 4ec5 R9 §4.

Apply this **after** imposing positive finiteness. The exact usual Kummer sequence then makes the full rational CM Selmer space equal to the Mordell–Weil block. Under the two opposite CM projections its anticyclotomic pairing has matrix $(2\iota_p(i))^{-1}\bigl(\begin{smallmatrix}0&j_p\\-j_p&0\end{smallmatrix}\bigr)$, hence determinant $-j_p^2/4$; see [mother R40](../../../rank2-sha-infinitely-many-p/results/R40-anticyclotomic-second-coefficient-and-full-selmer.md) (blob 77e3ec44afdda70ffe6bba8f57074ebc35af7855), (11)–(14), (16)–(22), (26)–(29). [Perrin–Riou, *Mémoires SMF* 17 (1984)](https://www.numdam.org/article/MSMF_1984_2_17__1_0.pdf), Ch. V, Th. 17 (19), printed p.117 and the transposed height pencil on p.119, give the leading homogeneous determinant on this **complete** space. The specialization $s^*=-s$ is the anticyclotomic direction of R86, with a possible inversion of the one variable. Ordinary control and Agboola–Howard 2.4.17 identify its order with that of the positive anticyclotomic characteristic series. It is therefore exactly two in the finite case. As both positive Jordan lengths of R86 are at least one, they are each one; hence R86(3) and the positivity of both augmentation orders give $r=\operatorname{ord}_{(T)}z_d=1$. No regulator assertion on an unknown Sha quotient entered this implication.

In the infinite case the full space has an additional quotient and its nondegenerate Mordell–Weil subspace alone gives no contradiction. Instead (6) proves $r\ge2$ by the actual one-support reciprocity and Poitou–Tate argument. Thus, at the split-old primes in this result, the original curve has its exact no-auxiliary-prime criterion
$$
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ finite}
 \quad\Longleftrightarrow\quad
  \int_{\mathbf Z_p^\times}x^{-1}\log\langle x\rangle\,d\mu_d(x)\ne0
 \quad\Longleftrightarrow\quad
 \exists e\ge0:\ v_{\mathfrak P}\!\left(b^-_{d,(p-1)p^e-1}\right)<2(e+1).
                                                                    \tag{10}
$$
The first equivalence follows from (1), (3) and $\log(1+p)\ne0$; the second uses (7) in the infinite case and the exact slope (8) in the finite case. The threshold in (10) concerns one coefficient of the genuine fixed negative mother differential. An integral unit first residual reading in (2) of the first-layer result is stronger than the mere nonzero derivative in (10), since a primitive global point may have a divisible local logarithm. As in mother R40's (6) for the positive Katz quadratic term, neither equivalence proves that the indicated nonzero derivative occurs for infinitely many $p$.



## Scope correction and verification

This sharpens the earlier R90 work note that had left open an augmentation order greater than one under usual finiteness. The already registered ordinary anticyclotomic comparison removes that possibility: finiteness makes the **complete** rational Selmer space equal to the nondegenerate Mordell–Weil block. The additional Sha quotient is retained when finiteness has not been established. The unit first residual criterion in [R90](R90-the-actual-negative-mother-jet-at-the-first-ramified-anticyclotomic-layer.md) remains sufficient and is stronger than the nonzero characteristic-zero derivative here.

The full Mellin and prime-index draft is immutable blob `5d83fd1ab28e44973dc463b63632d29994e0f354`. The exact-if-and-only-if addition had local source Git object hash `84a6e7ddef743b1e12575ffb47b9692f0ff0f090` before this publication; it was transferred through the shared filesystem during a GitHub API rate limit, not claimed as a previously uploaded blob. The root and dedicated overall reviewer independently checked both complete texts. The root reread the session R32 regulator supplement, mother R37 in full, the complete Selmer portion of mother R40, and 4ec5 R9 §4 via native Git; it also read the published Perrin–Riou V.17 and transposed full-height pencil on printed pages 117–119. All old maps, common local target, actual physical character convention and reference divisibility are kept. Neither the exact fixed-prime equivalence nor the anchor-prime nonvanishing proves the required infinite moving-prime conclusion.
