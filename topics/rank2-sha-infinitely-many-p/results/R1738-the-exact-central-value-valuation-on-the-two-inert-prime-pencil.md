# R1738 — The exact central-value valuation on the two-inert-prime pencil

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-central-value-valuation-on-the-two-inert-prime-pencil.md)。以下保留全部证明正文。

# The exact central-value valuation on the two-inert-prime pencil

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $\omega=dx/(2y)$. Choose a generator $\Omega_E$ of its CM period lattice for $\omega$. We use the ideal character $\psi_E$ of $E/K$. Write $s_p=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. No finiteness assumption on the entire original primary is made.

Let $p$ be a sufficiently large inert rational prime and $j\ge1$. Choose distinct rational primes $q_1,q_2$ inert in $K$, prime to $30p$, such that $p^j\mid q_i+1$. Require that localization of $E(K)/p$ onto the two finite Kummer lines at the primes of $K$ over $q_1,q_2$ be surjective. Let $\theta$ be a ring class character of the product of the two cyclic ring class quotients of order $p^j$, with restriction of order $p^j$ on **each** quotient. Fix embeddings into $\mathbf C$ and $\overline{\mathbf Q}_p$ on algebraic numbers. Write $e=\varphi(p^j)$, $\varpi=\zeta_{p^j}-1$, and $v_\varpi=e v_p$. In particular $v_\varpi(\varpi)=1$. Then
$$
 \min_{q_1,q_2,\theta}
 v_\varpi\!\left(L(\psi_E\theta,1)/\Omega_E\right)=s_p+2.             \tag{1}
$$
Here $v_\varpi(0)=+\infty$ and the values inside the valuation are algebraic. For every prescribed $a\ge1$ there is a single pair $q_1,q_2$ attaining equality for **every** $1\le j\le a$ and **every** such $\theta$. One pair can serve a prescribed finite list of inert study primes with their individual depth bounds.

The constant two counts the two primes of ramification. In particular, at any one tested depth an admissible value of valuation two proves $\Sha(E/\mathbf Q)[p^\infty]=0$. By the parity used in the elementary-pencil theorem, valuation less than four also suffices. Formula (1) gives no estimate uniform in $p$ that makes such values occur at infinitely many study primes.

## The primitive variety and its residual condition

Put $D/K$ equal to the cyclic field cut out by $\theta$ and let $D^-/K$ be its degree-$p^{j-1}$ subfield. Choose $\sigma$ generating $\operatorname{Gal}(D/K)$. Set
$$
 A=\ker\!\left(\operatorname{Res}_{D/K}E\longrightarrow
                       \operatorname{Res}_{D^-/K}E\right),
 \qquad L=K(\zeta_{p^j}).
$$
The arrow is summation on each fiber. Over $D$ its kernel is the product of copies of $E$ with multiplicity lattice
$$
 I=(\sigma^{p^{j-1}}-1)\mathbf Z[\operatorname{Gal}(D/K)]
                  \simeq\mathbf Z[\zeta_{p^j}].
$$
The isomorphism sends a polynomial class to its product with the displayed generator. Its annihilator is $\Phi_{p^j}(\sigma)$. This is an integral description of a connected kernel. Descent of the endomorphisms of the split product now gives
$\operatorname{End}_K(A)=\operatorname{End}_{\mathcal O_K[\sigma]}(\mathcal O_K\otimes I)=\mathcal O_K[\zeta_{p^j}]=\mathcal O_L$; the two discriminants are coprime. Thus $[L:\mathbf Q]=2\dim A$, and $A$ is simple over $K$ up to isogeny. Its Serre–Tate character runs through $\psi_E\theta$ and its conjugates as the embedding of $L$ varies. Using the dual-character convention for cohomology conjugates these characters. Because $\theta$ is anticyclotomic and the set of primitive characters is closed under all conjugations, all the local valuations below apply with the displayed convention.

The endomorphism $\sigma-1$ corresponds to $\varpi$. Its kernel is the diagonal $E[p]$, since the relative trace on a diagonal point is multiplication by $p$. Let $k=\mathcal O_K/p=\mathbf F_{p^2}$. At each $q_i$ the cyclic local extension is totally and tamely ramified. The reduction of the relative trace is multiplication by $p$ on the common residue curve. The $p$-primary points lift uniquely through the formal kernel at $q_i$, and the residue curve has all its $p$-torsion rational since its Frobenius is $[-q_i]$. Thus the $p$-primary local points of $A$ are exactly $E[p]$. Their Kummer line is transverse: over $D$ an inverse under $\sigma-1$ of a diagonal $T\in E[p]$ has entries $iT$ up to sign, indexed by $i\bmod p^j$. They have relative trace zero on every fiber since $p$ is odd. The line therefore restricts to zero in $D$ and has $k$-dimension one. It is complementary to the unramified Kummer line for $E$.

At $p$ the field $D$ splits, since the inert rational ideal $(p)$ is principal with rational generator in both ring class groups. In the split product the integral matrix for $\sigma-1$ has Smith factors $1,\ldots,1,p$. Thus its Kummer condition on the diagonal kernel is the finite condition for $E[p]$. At good unramified places away from $p$ the condition is unramified. At $2,3,5$ the residual CM inertia contains a nonidentity scalar of order prime to $p$. The invariants of $E[p]$ and its Tate dual vanish there, hence the full local $H^1$ vanishes. These statements also follow from the local computations in the [auxiliary quotient](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md).

In the globally relaxed group at $q_1,q_2$, global reciprocity against $E(K)/p$ forces both localizations into the finite lines. Indeed those two lines are self-annihilating in the local Tate pairings, and the points fill their direct sum by hypothesis. Intersecting with the transverse lines gives zero at both places. Subtracting the unique class of an original point with prescribed finite localizations gives
$$
 \operatorname{Sel}_{\varpi}(A/K)
   \simeq\ker\!\left(\operatorname{Sel}_p(E/K)\longrightarrow
                  \bigoplus_{i=1,2} H^1_f(K_{q_i},E[p])\right)
   \simeq \Sha(E/K)[p].                                               \tag{2}
$$
Here the point map is injective as well, since $E(K)/p$ has dimension two over $k$. Restriction to the $+$ part and multiplication by $[\sqrt{-3}]$ between the two signs show that the right hand side has $k$-dimension $s_p$.

## The individual value and the two local factors

Suppose first that $L(\psi_E\theta,1)\ne0$. Burungale–Flach, Proposition 3.1 and Remark 6, give simultaneous nonvanishing at the embeddings of $L$. Their Theorem 1.2 gives rank zero, finite $\Sha(A/K)$ and the $\mathcal O_L$-ideal identity for the leading value. There is a unique prime $\mathfrak P$ of $L$ over $p$, with uniformizer $\varpi$. Both the point torsion and dual point torsion have trivial $\mathfrak P$-part: over $K_p$ the two varieties are split products of $E$, which has good supersingular reduction and $E(K_p)[p]=0$. Indeed its reduction has $(p+1)^2$ points and its formal $p$-torsion has positive valuation less than one. At $q_i$ inertia on the multiplicity lattice is generated by a primitive $p^j$-th root. The connected reduction is unipotent: potential good reduction excludes a torus, and the rational Tate module at $p$ has no inertia invariants, excluding an abelian part. Consequently the geometric component group's $p$-primary is the inertia-invariant torsion, exactly one copy of $\mathcal O_L/\mathfrak P$. The Frobenius $[-q_i]$ acts trivially on it, so that copy is rational. At $2,3,5$, inertia acting on the original torsion has prime-to-$p$ scalar different from one, and $D/K$ is unramified. The same argument excludes $p$-primary components there. All remaining places have good reduction. Hence the two ramified auxiliary factors each contribute length one.

For clarity we compare the period in the ideal identity with the original $\Omega_E$. Use Burungale–Flach, Definition 1, equation (22), and choose generators at $\mathfrak P$ of the differential and Betti lattices. This makes the auxiliary period ideal a unit at $\mathfrak P$. Over $D$ the identification with $E\otimes I$ is an isomorphism of abelian varieties. At a place of $D$ above $p$ it extends to the integral models, since $D$ splits at $p$ and the models have good reduction. Both invariant differentials and integral Betti cohomology of the split product use the **dual** multiplicity lattice $I^\vee=\operatorname{Hom}_{\mathbf Z}(I,\mathbf Z)$. The Betti identification is integral already over $\mathbf C$. For example the lattice $\mathcal O_{K_p}\otimes I^\vee$ in the trace identification is the inverse different of $L_{\mathfrak P}/K_p$ on both sides. Thus the scalar for the multiplicity lattice cancels in (22). The factor $\mathfrak D_{K/\mathbf Q}^{-1}$ in the differential lattice and the real trace used by the period map for $E$ contribute only $p$-units. More explicitly, use an integral basis of $I$ on both split sides. Over $D$ the differential comparison is that for $E$ tensored with the identity matrix in its dual basis. A rational $\mathfrak P$-generator of the descended differential lattice differs from a split generator by an algebraic unit above $p$, by the integral model comparison. The same holds for the Betti generator. This works at each place of the splitting field above $p$ and each embedding of the coefficient field. The $\tau$-component of the resulting period divided by $\Omega_E$ (or its conjugate) is therefore an algebraic $p$-unit. The period lattice of $E/\mathbf Q$ is stable under conjugation, hence $\overline{\Omega_E}/\Omega_E$ is a CM unit. No division by a character projector of denominator $p^j$ enters. Algebraicity of the quotient by this fixed period follows also from Proposition 3.1, Remark 6. The quotient need not itself be in $L$.

Putting these comparisons into Theorem 1.2 gives the individual equality
$$
 v_\varpi\!\left(L(\psi_E\theta,1)/\Omega_E\right)
     = 2+\operatorname{length}_{\mathcal O_{L,\mathfrak P}}
                         \Sha(A/K)[\mathfrak P^\infty].               \tag{3}
$$
By (2) its right hand side is at least $2+s_p$, with equality precisely when the entire new primary is killed by $\mathfrak P$. Zero central values satisfy the lower bound as well.

## Attainment without assuming an analytic converse

Use the pair in the [all-depth elementary pencil](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md). For every primitive mixed direction there, $A$ is the base change of its relative trace kernel $H_j$. The comparison from the integral primitive quotient to the kernel in that proof is prime to $p$. Its theorem gives rank zero and a finite primary killed by the uniformizer over $\mathbf Q$. Over $K$, restriction identifies the plus part with the rational group and $[\sqrt{-3}]$ exchanges the two signs isomorphically on $p$-primary groups. The endomorphism used in that theorem becomes $[\sqrt{-3}](\sigma-\sigma^{-1})$, a unit times $\varpi$. Thus the whole new primary over $K$ is elementary too. The same rational Selmer vanishing holds for the dual by isogeny. This argument does not require the primary of the original curve to be finite.

We detail the nonvanishing needed before applying (3). Let $V=V_p(A^t)$ with its $L_{\mathfrak P}$-structure and let $S$ contain $p$, the ramified places and infinity. The finite Selmer spaces of $V$ and $V^*(1)$ are zero by the preceding paragraph. Each local $H^2$ for $V$ is zero by local duality and the finiteness of local point torsion. The global $H^2$ is then zero by Poitou–Tate, since the strict group for the dual embeds in its finite Selmer space. The global $H^0$ vanishes and the Euler characteristic gives dimension one for $H^1(\mathcal O_{K,S},V)$ over $L_{\mathfrak P}$.

Use the characterwise two-variable main conjecture of Johnson-Leung–Kings (Theorem 5.2 and Corollary 5.3 in the arXiv version), equivalently the specialization setup of Burungale–Flach, Theorem 4.1 and equation (39). Use the finite character and the weight character of the two free variables belonging to $V(-1)$ as in (39). The finite character is allowed to have $p$-power order. Localize the two-variable coefficient ring at the characteristic-zero specialization. Its perfect global complex has residue cohomology only in degree one, of dimension one as just proved. A minimal finite free complex over the local ring therefore has one free term in degree one. The elliptic-unit determinant of the main conjecture generates this line. The smoothing denominators are units here: for example take the rational ideal $(11)$ away from the conductors, for sufficiently large $p$. Its norm is $121$, the elliptic Frobenius has absolute value $11$ and the ring class character is trivial on rational principal ideals. Thus the actual smoothed elliptic-unit class specializes to a nonzero class of $H^1(\mathcal O_{K,S},V)$. This argument uses vanishing of the rational Selmer spaces to identify the determinant specialization with a cohomology class. It does not apply a theorem that already assumes the desired central value is nonzero.

Away from $p$ the local rational groups $H^1$ vanish at finite places in $S$ by local duality, the Euler characteristic, and the vanishing of both local invariant spaces. At $p$ the kernel of the dual exponential is the finite local condition here: the good crystalline representation has no Frobenius eigenvalue one in the corresponding dual, by the Weil bounds. Hence the dual exponential of the localized global class is nonzero. Proposition 3.1 of Burungale–Flach, Kato's reciprocity formula, now gives the nonzero imprimitive central value, hence the primitive one. The omitted Euler factor at the inert $p$ is $1+1/p$ and the representation is ramified at the conductors. Formula (3) applies. Its right hand length is $s_p$ by (2) and the elementary-primary property. This proves (1), including the simultaneous statement.

The primary references for the period, reciprocity law and ideal identity are [Burungale–Flach](https://arxiv.org/pdf/2206.09874) and [Johnson-Leung–Kings](https://arxiv.org/pdf/0804.2828). For comparison, in [Jaswal, §9.2 and Theorem 1.6](https://hexagonmath.org/pdf/2612.00903v1) the tame prime splits in $K$, $p\mid q-1$, and $p\nmid\#E(\mathbf F_q)$. Its residual quadratic coefficient has different local conditions from the two totally ramified inert-prime characters in (1).


## 补证：A common valuation bound for every prime-to-p character of p-power order

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-common-valuation-bound-for-every-prime-to-p-character-of-p-power-order.md)。以下保留全部证明正文。

# A common valuation bound for every prime-to-p character of p-power order

Let $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, fix a generator $\Omega_E$ of the original period lattice and fix a sufficiently large inert study prime $p$. Write $k=\mathcal O_K/p$, $s=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$ and $r=2+s$. For any finite-order Hecke character $\theta$ of $K$ of exact order $p^j>1$ and conductor prime to $30p$, set $L=K(\zeta_{p^j})$, $\pi=\zeta_{p^j}-1$, $v_\pi=\varphi(p^j)v_p$. Then
$$
                 v_\pi\left(L(\psi_E\theta,1)/\Omega_E\right)\ge r.      \tag{1}
$$
All prime divisors of the conductor and all local orders are allowed. In particular $\theta$ can be anticyclotomic, a Dirichlet character pulled back by norm, or neither. The convention for a zero value is $+\infty$. For each fixed $j$ equality is attained by the [two-inert-prime pencil](../notes/2026-12-10-the-exact-central-value-valuation-on-the-two-inert-prime-pencil.md).

There is a sharper individual lower bound. Let $S_\theta$ consist of the finite places where $\theta$ is ramified. Put $p^{j_v}=|\theta(I_v)|$, and let $\alpha_v$ be the good arithmetic CM Frobenius on $T_pE$. With any lift of Frobenius at $v$, put
$$
 c_v=\min\{p^{j-j_v},v_\pi(\alpha_v\theta(\operatorname{Fr}_v)-1)\},
 \qquad
 h=\operatorname{rank}_k
     \left(\operatorname{Sel}_p(E/K)\to
                         \bigoplus_{v\in S_\theta} H^1_f(K_v,E[p])\right).
$$
Choose the labeling of the primitive multiplicity factor so its Tate character is $\psi_E\theta$. Conjugating all entries or relabeling the cyclic generator gives the corresponding conjugate value. Then
$$
                 v_\pi\left(L(\psi_E\theta,1)/\Omega_E\right)
                         \ge r+\sum_{v\in S_\theta} c_v-h.             \tag{2}
$$

## Residual conditions and components

Let $D/K$ be the cyclic extension cut out by $\theta$, and $A/K$ the kernel of the relative trace from the degree $p^j$ Weil restriction of $E$ to the degree $p^{j-1}$ subrestriction. The primitive lattice $I=(\sigma^{p^{j-1}}-1)\mathbf Z[\operatorname{Gal}(D/K)]$ gives $A[\pi]\simeq E[p]$, with $\operatorname{End}_K(A)=\mathcal O_L$, as in the two-prime calculation. Its period comparison with $\Omega_E$ works also when $D/K$ is unramified at $p$ without being split: pass to the finite unramified completion of $D$ over $K_p$. Good Néron models commute with this étale extension. On the split model the differential and Betti lattices still both use $I^\vee$. The ratio of the chosen integral lattice generators is a unit after this extension and thus has valuation zero at the original place. This is equivalently computed over the ring obtained by extending the unramified scalars of the DVR $\mathcal O_{L,\pi}$; the trace dual of $I$ is present on both sides. All character conjugates have the same unit comparison. The point torsion and dual point torsion have no $p$-part, already by the unchanged prime-to-$p$ inertia scalar at a prime of bad reduction of $E$.

At the primes outside $S_\theta$, the $\pi$-Kummer condition on the diagonal $E[p]$ is the original finite condition. At $p$ both abelian varieties have good reduction. The generic fiber isomorphism on the finite flat kernels extends over $\mathcal O_{K_p}$ by full faithfulness in absolute ramification degree one, less than $p-1$. For an abelian scheme the integral Kummer image is the flat $H^1$ of the isogeny kernel: the torsor obstruction in $H^1$ of the abelian scheme vanishes over the Henselian ring with finite residue field. This identifies the two conditions without dividing by the unramified extension degree. The other places are good unramified places or old places with zero residual cohomology. The sum of the two original rational signs over $K$ gives $\dim_k\operatorname{Sel}_p(E/K)=r$. Classes zero at every member of $S_\theta$ thus give a subspace of $\operatorname{Sel}_\pi(A/K)$ of dimension $r-h$.

For $v\in S_\theta$ inertia acts on the multiplicity line with character of order $p^{j_v}$. The connected reduction is unipotent by potential good reduction and absence of rational inertia invariants on $V_p A$. Over the strict Henselization the $p$-primary component group is therefore the full invariant torsion and is isomorphic to $\mathcal O_{L,\pi}/\pi^{p^{j-j_v}}$. Frobenius acts there as multiplication by $\alpha_v\theta(\operatorname{Fr}_v)$, so its rational group has length exactly $c_v$. Changing the lift of Frobenius has no effect modulo the displayed power. The dimension of the **original** finite local condition at this place is $h_v=\dim_k E(k_v)[p]$, equal to one when $\alpha_v\equiv1\bmod p$ and zero otherwise. Since $\theta$ has $p$-power order, $c_v\ge h_v$ in every case. In particular $\sum c_v\ge\sum h_v\ge h$.

If the central value is nonzero, Burungale–Flach, Theorem 1.2, gives rank zero and the ideal identity. The residual Selmer subgroup just constructed lies in $\Sha(A/K)[\pi]$. The only possible nonzero $p$-primary component groups are those explicitly computed at $S_\theta$. This yields (2) and hence (1). When using the cohomological character in that theorem, the left hand side is written with the conjugate Hecke character. Its complex-conjugate period differs by a CM unit, and the action of coefficient conjugation on the local scalar does not change $c_v$: $\alpha_v\in K$, $\pi$ is the unique prime over $p$, and the congruence is carried to the conjugate congruence. More generally any generator of the primitive character orbit gives the same lengths, by coefficient-field conjugation and the unit period comparison.

For example, for a primitive Dirichlet character of conductor prime to $30p$ and order $p^j$, automorphic induction converts (1) into the same lower bound for the ordinary twisted central value of $E/\mathbf Q$. A Gauss sum of this character, if present in the modular-symbol normalization, is a $p$-unit: it and its conjugate counterpart are integral and their product is the conductor up to a root of unity. The bound also applies to the anticyclotomic character used at a split prime in the tame theta element. Formula (1) alone does not determine which rational split primes attain the minimum in a prescribed direction.

The period and ideal conventions, including the dual variety, are those of [Burungale–Flach, Definition 1 and Theorem 1.2](https://arxiv.org/pdf/2206.09874).
