# R1 — The actual supersingular upstairs Fitting equality at every inert auxiliary, and exact optimal full-depth density

**Proved intermediate result, using the registered arithmetic comparisons below.** The horizontal infinitude is not proved. This closes the multiplier gap in the previous session GPT62-ShaPair-b9d42e7c-20261208 R2, even when the full residual connecting matrix is singular.

## Statement and inputs

Let $E=E_{137}$ or $E_{219}$, let $p$ be a good supersingular study prime outside the same fixed finite exceptional set (in particular $p>5$), let $q$ be any good auxiliary prime with $q\equiv3\bmod4$, $p^j\parallel q-1$, $j\ge1$. Let $M_j$ be the degree-$p^j$ subfield of $\mathbf Q(\zeta_q)$, $R=\mathbf Z_p[C_{p^j}]$, $g$ its generator, $I=(g-1)$, and $X(M_j)$ the dual of the original usual $p^\infty$-Selmer group. Use exactly the original period-normalized $\Theta_{d,q}$ in 93e06dda R5. We prove
$$
(\Theta_{d,q})=\operatorname{Fitt}_R X(M_j).
\tag{1}
$$
No assumption on the finite length or corank of the ground Selmer group, splitting at old places, or nonsingularity of any residual matrix is needed.

We use the containment proved in [93e06dda R5, §§1–2](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md), and the compatible actual local usual Kummer cone and square matrix $D_R$ of [b9d42e7c R2, §2](../../GPT62-ShaPair-b9d42e7c-20261208/results/R2-supersingular-full-progression-density-bounds.md). Those results give
$$
\Theta_{d,q}=a\det D_R,\quad a\in R,\quad
(\det D_R)=\operatorname{Fitt}_R X(M_j).
\tag{2}
$$
We keep that particular cone. The new point is to compare it integrally with every primitive cyclotomic factor, rather than to use only its reduction to dual numbers or the minimum order-$p$ norm.

## 1. The actual primitive lattice and its dual

For $1\le k\le j$, write $R_k=\mathbf Z_p[C_{p^k}]$, $O_k=\mathbf Z_p[\zeta_{p^k}]$, $\pi_k=\zeta_{p^k}-1$, $H_k=\langle g^{p^{k-1}}\rangle\subset C_{p^k}$, $\delta_k=g^{p^{k-1}}-1$ and $N_k=\sum_{h\in H_k}h=\Phi_{p^k}(g)$. The primitive trace factor is the actual connected abelian variety
$$
B_k=\ker\left(\operatorname{Res}_{M_k/\mathbf Q}E\longrightarrow
\operatorname{Res}_{M_{k-1}/\mathbf Q}E\right).
$$
Connectedness follows after splitting the étale algebra, where trace is the sum map in each fibre of $p$ copies of $E$. Its integral descent lattice is $\delta_k\mathbf Z[C_{p^k}]$. Multiplication by $\delta_k$ identifies $\mathbf Z[C_{p^k}]/(N_k)$ with this lattice: cancellation of $X^{p^{k-1}}-1$ in $X^{p^k}-1$ proves the kernel assertion. In particular
$$
T_p B_k\simeq T_pE\otimes_{\mathbf Z_p} O_k
\tag{3}
$$
with the same coefficient action as the specialization $R\to O_k$, $g\mapsto\zeta_{p^k}$, or inverse on both sides according to Shapiro convention. The map is induced by the actual morphism from $\operatorname{Res}_{M_j/\mathbf Q}E$ given by trace to $M_k$ followed by $\delta_k$. The dual of $B_k$ is the quotient of $\operatorname{Res}_{M_k/\mathbf Q}E$ by the diagonal copy of $\operatorname{Res}_{M_{k-1}/\mathbf Q}E$, via the product principal polarization on the restriction of scalars. Its lattice is the quotient by $N_k$; multiplication by $\delta_k$ induces an actual isomorphism from that quotient to $B_k$ (over the splitting field this is the integral difference/sum lattice isomorphism on each fibre, with no isogeny denominator). Thus $B_k^t\simeq B_k$ over $\mathbf Q$. The duality can invert the action of $g$, which leaves lengths unchanged.

## 2. Non-flat specialization of the actual usual cone

We verify that the complex $C_R\otimes_R^{\mathbf L}O_k$, represented by the square matrix $D_R(\zeta_{p^k})$, is the usual compact Kummer complex for (3). Derived base change of the full global and local cochains follows by the finite-free-resolution truncation argument of [93e06dda R3, §2](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md): $O_k$ is a finite-type quotient of $R$, the coefficient lattice is $R$-free, and the global and local cohomological dimensions are at most two (modified real terms vanish at odd $p$). The same argument for $O_k$ as for the dual-number quotient does not require flatness.

At $p$, $M_j/\mathbf Q$ is unramified and supersingular reduction has no geometric étale $p$-torsion. Use the formal logarithm on the actual unramified formal points, as in b9d42e7c R2 §2. In the semilocal algebra $\mathcal A_j=\mathcal O_{M_j}\otimes\mathbf Z_p$, an integral normal basis (induced from a decomposition group normal basis) identifies $p\mathcal A_j$ with $R$. The trace to $p\mathcal A_k$ sends a normal generator to a normal generator: the conjugates of its trace are the sums of disjoint orbits of the original normal basis, hence a basis of the invariant algebra. In $p\mathcal A_k\simeq R_k$ the kernel of trace to $p\mathcal A_{k-1}$ is $\delta_k R_k$; indeed the trace corresponds to the quotient by $\delta_k$. The actual formal points of $B_k$ are exactly this kernel under the formal logarithm. The reduction of $B_k$ over the unramified splitting cover is a product of copies of the supersingular elliptic curve, and consequently its reduction has no geometric étale $p$-torsion. The entire completed local point lattice is therefore $\delta_k R_k\simeq O_k$, not a modified local condition.

The map on actual completed Kummer classes is induced by the trace followed by $\delta_k$ above. It sends a generator of the rank-one $R$ Kummer line to a generator of the actual $O_k$ Kummer line. Its coefficient kernel on that line is exactly the kernel of $R\to O_k$. Thus the base-changed cochain map $O_k[-1]\to R\Gamma(\mathbf Q_p,T_pB_k)$ represents the full usual compact Kummer subgroup. To check finite coefficients as well, the residual local representation modulo $\pi_k$ is $E[p]$, with $H^0,H^2=0$ at $p$ (supersingular good reduction and local duality). The full local complex is finite free in degree one by minimal-complex reduction, and the Kummer basis is primitive: under the projection from the actual full local cohomology it is the projected primitive $R$-line of b9d42e7c R2. Hence reducing at powers of $p$ recovers the actual point Kummer image, by the Kummer exact sequence and the vanishing of $H^2$ of the compact full complex. Equivalently the formal point lattice is free and its image is saturated by the compact Kummer sequence with Tate module of the local Weil–Châtelet group as quotient.

At $q$ and at the finitely many old bad places the full residual cohomology vanishes, as in R3/R5, and this persists for (3) by derived base change (or dévissage of its residual representation $E[p]$). At all other finite places away from $p$ the primitive lattice is unramified and $B_k$ has good reduction by unramified descent. There the finite-coefficient usual Kummer subgroup is the unramified subgroup. Thus the unramified condition and its base change are the usual ones. The same duality comparison as in R3 §2, now applied to the actual dual abelian variety and the exact perpendicular local Kummer images, identifies
$$
H^2(C_R\otimes_R^{\mathbf L} O_k)
 =\operatorname{Sel}_{p^\infty}(B_k^t/\mathbf Q)^\vee
\tag{4}
$$
as $\mathbf Z_p$-modules (the $O_k$ action can have the dual involution). There are no extended local terms: at the listed places the full $H^0$ is zero except at good unramified places, where the unramified term has the full $H^0$; at $p$ the residual vanishing proves the full $H^0$ is zero. This also justifies the compact/discrete duality at finite level using the actual Kummer images, rather than a coefficient pairing which might not be perfect on a trace sublattice.

If $d_k=\det D_R(\zeta_{p^k})\ne0$, the square presentation (4) has finite cokernel. Since the residue degree of $O_k$ is one, Smith reduction over $O_k$, the usual global Kummer exact sequence, and $B_k^t\simeq B_k$ give
$$
\operatorname{rank}B_k(\mathbf Q)=0,\qquad
\log_p|\Sha(B_k/\mathbf Q)[p^\infty]|=v_{\pi_k}(d_k).
\tag{5}
$$
This is an equality at the actual character and does not assume the first-order full matrix is invertible. In particular it works when that matrix has arbitrarily large kernel.

## 3. Full primitive-order CM norm comparison

We extend the degree-$p$ calculation of [83a984dc R35 rational supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md) and the algebraic-to-analytic implication of [94578025 R36 supplement §§1–3](../../Astra-ShaPair-94578025-20261204/results/R36-supplement-central-nonvanishing-and-the-minimum-real-norm.md), rather than assume their statements already cover $k>1$. Put $K=\mathbf Q(i)$, $L_k=K(\zeta_{p^k})$. The full $K$-endomorphism ring of $(B_k)_K$ is $\mathcal O_{L_k}$: the cyclic centralizer on its rank-one $\mathbf Z[\zeta_{p^k}]$ lattice is the field $L_k$ after tensoring with $K$, and the full order $\mathbf Z[i,\zeta_{p^k}]$ acts integrally by (3)'s integral lattice proof. The latter is maximal since the two discriminants are coprime. The CM type is induced from $K$. The Serre–Tate characters are the original elliptic CM character twisted by the primitive rational auxiliary characters (and their conjugates). Their complex central values are the primitive twists of the original $E$. This follows by diagonalizing the actual cyclic lattice, or the Artin formalism in 93e06dda R2, Rank stability section.

Quadratic descent over $K$ at odd $p$ gives two identical summands of the usual group because $E^{(-1)}\simeq E$ (its short model has zero constant coefficient) and the twist commutes with the trace-kernel construction. This holds for local Kummer images by restriction/corestriction. Thus (5) implies algebraic rank zero and finite usual $p$-primary group of $(B_k)_K$. The converse argument in 94578025 R36 supplement §§1–3 applies to this $L_k$-CM variety: the rational usual finite-condition complex vanishes, the full global complex at each coefficient place over $p$ is a one-dimensional space in degree one with dual exponential an isomorphism, by Burungale–Flach Proposition 2.1(a), Lemmas 1–2. These arguments require algebraic finiteness, not analytic nonvanishing. Their Theorem 4.1 gives the actual elliptic-unit determinant basis for the twisted character including its finite $p$-power conductor component; their Remark 7 excludes that component only in the comparison with the older formulation. At the character prime, minimal free reduction to the one-dimensional degree-one fibre makes the determinant basis an actual free cohomology basis. It has nonzero specialization, and the reciprocity law Proposition 3.1 then gives a nonzero primitive complex central value (removed Euler factors are nonzero). This is precisely the proof in the cited supplement; changing $p$ to $p^k$ in the conductor character changes neither the rank-one CM representation nor that determinant argument. Consequently all primitive central values are nonzero, so the published BF Theorem 1.2 gives the full equivariant rank-zero BSD equality for this actual variety.

We verify the integral factors at every $k$.

* **Torsion:** $B_k[\pi_k]\simeq E[p]$ as $G_K$-modules by (3); the fixed residual torsion is zero. Since $p$ is a unit times $\pi_k^{\varphi(p^k)}$, both $B_k(K)$ and $B_k^t(K)$ have prime-to-$p$ torsion. The dual lattice is the integral quotient in §1.
* **Components:** At each old bad place (all away from $p,q$), inertia on $T_pE$ has finite order prime to $p$ (potential good reduction of the fixed CM elliptic curve, with the fixed finite exceptions omitted). The coefficient lattice is unramified there, so the torsion in inertia $H^1$ is zero by restriction to the finite-index inertia kernel and the torsion-freeness of its continuous Hom into a free $\mathbf Z_p$-lattice. At $q$ the inertia image is $C_{p^k}$ because $M_k$ is totally ramified and $E$ is good. The kernel of inertia acts trivially and has torsion-free $H^1$. Inflation-restriction therefore identifies the torsion with
$$
H^1(C_{p^k},T_pE\otimes O_k) \simeq T_pE\otimes O_k/(\zeta_{p^k}-1)\simeq E[p].
$$
Here the cyclic norm is zero; the conjugation action of residue Frobenius on the cyclic group is trivial since $q\equiv1\bmod p^k$. Its action on the last term is the elliptic Frobenius (the coefficient Frobenius reduces to 1). Over the inert prime of $K$, $\#E(\mathbf F_{q^2})=(q+1)^2\equiv4\bmod p$, hence no fixed vectors. The rational component $p$-part, i.e. the residue Frobenius invariants in inertia $H^1$-torsion, is zero. All other places, including those over $p$, have good reduction. This pays the actual component factors, not just those of $E$.
* **Periods:** We give the lattice comparison to rule out an extra factor of $\zeta_{p^k}^{p^{k-1}}-1$. In the split product over $KM_k$ the restriction of invariant differentials to the trace kernel has kernel generated by the coset sums $N_k\mathbf Z[C_{p^k}]$; the same integral quotient is the dual of the trace-zero homology lattice. This is checked fibre by fibre: the dual of the sublattice of vectors with sum zero is the quotient by the all-ones vector. The primitive elliptic real-coordinate functional tensored with the zeroth coordinate on that quotient generates the integral Betti lattice as a rank-one $\mathcal O_{L_k}$-module, locally above $p$ (the elliptic fixed base period and inverse different of $K$ have only the fixed exceptional factors, as in R35). Over the unramified étale algebra at a place of $K$ above $p$, choose by weak approximation one $x\in KM_k$ giving a local integral normal basis at all such places. The $K$-rational differential induced from $\sum_{h\in C_{p^k}}h(x)\operatorname{pr}_h^*\omega_E$ restricts to the trace kernel. Under unramified descent its coefficients in the cyclic differential quotient are the image of the normal-basis coefficient polynomial. On a primitive character it has multiplier $\sum_{h}h(x)\zeta_{p^k}^{\pm t(h)}$, where $t$ is the cyclic exponent. At every place over $p$ of the compositum this multiplier reduces modulo $\pi_k$ to $\operatorname{Tr}_{KM_k/K}x$, a unit by the normal basis. It therefore generates the Néron differential lattice over $\mathcal O_{L_k}$ at those places. The period in BF Definition 1, equation (22), compares this differential with the Betti **dual** coordinate generator of the same quotient. The elliptic base period is exactly the one in R35, times a fixed $p$-unit. Accordingly the fractional period ideal at $p$ is a unit, and the component period is that elliptic period times the displayed resolvent (up to the inversion convention). There is no factor $\delta_k$ in this comparison: it would appear if one paired with a chosen homology generator rather than with the integral dual Betti generator. Both lattices compared in (22) are quotients by $N_k$, not the embedded homology ideal $\delta_k\mathbf Z[C_{p^k}]$.

For the primitive character $\chi_k$ the original modular-symbol interpolation of R35 is unchanged: summing the real additive symbol against the even $\chi_k$ gives the centered $\Theta_{d,q}(\chi_k)$ as the primitive central value divided by the real elliptic period, multiplied by the fixed integral denominator, a root of unity, and the Gauss sum at $q$. The Gauss factor is a $p$-unit since its product with the inverse-character Gauss sum is $q$. The functional equation and the same centering convention apply at every odd cyclic order. All fixed factors are $p$-units. The period resolvent and the Gauss factor may lie in extensions of $L_k$ unramified at $p$ apart from the cyclotomic part; their valuation is zero there, hence they introduce no fractional valuation on descent. BF Theorem 1.2, the component and torsion calculations, and the period calculation now give at each coefficient place $w\mid p$ of $L_k$:
$$
\operatorname{length}_{\mathcal O_{L_k,w}}\Sha(B_k/K)_w
   = v_{\pi_k}(\Theta_{d,q}(\chi_k)).
\tag{6}
$$
The valuation convention is $v_{\pi_k}(\pi_k)=1$. In the two CM embeddings the twists may be conjugated or inverted; their valuations agree since the centered rational symbol is in the real cyclotomic field, where the place over $p$ is unique. In particular this calculation does not split an unknown field norm into two independently asserted Gaussian valuations. The sum of residue degrees of the coefficient places of $L_k$ over $p$ is two, and the two quadratic descent summands have the same cardinality. Therefore
$$
\log_p|\Sha(B_k/\mathbf Q)[p^\infty]|
      =v_{\pi_k}(\Theta_{d,q}(\chi_k)).
\tag{7}
$$
For $k=1$ this is the registered R35 identity; the integral proof above covers all $k$ without multiplying the length by an extra ramification index.

Reference: A. Burungale and M. Flach, The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication, Cambridge J. Math. 12 (2024), 357–415, Theorem 1.2, Definition 1 (22), Proposition 2.1, Proposition 3.1, Theorem 4.1 and Remark 7, DOI 10.4310/CJM.2024.V12.N2.A2; arXiv:2206.09874. The determinant specialization proof is the already registered R36 supplement, not an invocation of a conjectural positive-rank formula.

## 4. One nonzero component is enough

The finite group ring $R$ injects into its rationalization, a product of $\mathbf Q_p$ and $\mathbf Q_p(\zeta_{p^k})$ for $1\le k\le j$. The trivial component of $\det D_R$ is zero because the actual rational Mordell–Weil rank is two. If $\det D_R=0$ in $R$, then $\Theta_{d,q}=0$ by (2), and (1) holds. Otherwise some nontrivial component $d_k$ is nonzero. Combining (5) and (7) gives
$$
v_{\pi_k}(d_k)=v_{\pi_k}(\Theta_{d,q}(\chi_k)).
$$
Evaluating (2) at this one character proves that $a(\chi_k)$ is a unit in $O_k$. Reduction modulo $\pi_k$ is the residual augmentation $R\to\mathbf F_p$, independently of $k$. Since $R$ is local, $a$ is a unit in $R$. This proves (1). There is no division by a zero component: even if some primitive orders have zero determinant, the argument uses only one nonzero component and the containment (2) in the original ring.

## 5. Exact optimal density, including supersingular finite nonunit primaries

Fix one of the original curves and suppose its actual usual primary is finite, with $A_d=v_p|\Sha(E_d/\mathbf Q)[p^\infty]|$, and fix $j>A_d$. The ground Smith computation of 93e06dda R3 §4 and b9d42e7c R1 §2 gives the leading coefficient of $\det D_R$ in $I^2/I^3$ as $p^{A_d}$ times the determinant of the two-by-two first-order block on $U=S_{\rm div}[p]$ (up to the fixed Smith units). Equality (1) implies that the valuation of the original quadratic coefficient equals that of this leading coefficient. If the leading coefficient is zero in $\mathbf Z/p^j$, its valuation is taken as at least $j$. Thus the exact event
$$
v_p(b_{d,q,p})=A_d
$$
is equivalent to nonsingularity of that two-dimensional block, regardless of the singularity of the full first-order matrix. By the complete Frobenius-fibre and usual Kummer calculation in b9d42e7c R2 §3 the block is uniform symmetric in the whole inert auxiliary progression $p^j\parallel q-1$. The symmetric two-by-two nonsingularity count of b9d42e7c R1 §5 is $1-1/p$. Hence the upper and lower densities in b9d42e7c R2 (1) coincide and the relative natural density is exactly $1-1/p$.

For both colors put $a_p=\min_d A_{d,p}$, interpreting an infinite primary as $A_{d,p}=\infty$. If $j>a_p$ and $h_p$ is the number of minimizing colors, the event $v_p(\operatorname{ord} C_q)=j-a_p$ now has exact relative natural density $1-p^{-h_p}$, including supersingular $p$. The joint product rule for finitely many study primes follows from the registered joint uniform distribution, since the actual optimal events are exactly the nonsingular free-block tests. The non-fixed-depth density among all inert $q$ follows by summing the exact-depth probabilities with a tail bounded by the progression $p^J\mid q-1$ (for fixed $J$, its relative density tends to zero as $J\to\infty$); it is $(1-p^{-h_p})/(p^{a_p}(p-1))$.

These statements remain conditioned on the actual existence of a finite ground primary at the fixed study prime. No new successful study prime and no horizontal lower bound on the set of successful primes has been proved. In particular the exact conditional distribution cannot be used by exchanging $p,q$ quantifiers. The first goal and the subsequent full-Sha goal remain open.
