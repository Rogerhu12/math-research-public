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


## 补证：One split prime attaining the full Selmer order in both tame directions

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md)。以下保留全部证明正文。

# One split prime attaining the full Selmer order in both tame directions

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p$ be a sufficiently large inert study prime. Put $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $r=\dim_{\mathbf F_p}S=2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. Fix any integer $a\ge1$. A positive-density set of rational primes $q$ satisfies
$$
 q\text{ splits in }K,\qquad q\equiv1\bmod p^a,\qquad
                       \operatorname{Fr}_q|_V=-1.                    \tag{1}
$$
For the primes constructed below, the following holds simultaneously at every $1\le j\le a$.

* For every primitive order-$p^j$ character $\theta_-$ of the ring class quotient of conductor $q$ over $K$, the actual value $L(\psi_E\theta_-,1)/\Omega_E$ has $\pi_j$-valuation $r$.
* For every primitive order-$p^j$ Dirichlet character $\chi$ modulo $q$, the actual value $L(E,\chi,1)/\Omega_E$ has the same valuation $r$.

Here $\pi_j=\zeta_{p^j}-1$, $v_{\pi_j}(\pi_j)=1$, and $\Omega_E$ generates the CM period lattice. The associated primitive trace kernels over $\mathbf Q$ on both sides have rank zero and their whole $p$-primary Tate–Shafarevich groups are elementary of dimension $r$ over $\mathbf F_p$. The density may depend on $p$ and $a$.

For any original admissible split prime with $p^j\mid q-1$, the valuation of the first value is at least $r$ by the [all-character bound](../notes/2026-12-10-a-common-valuation-bound-for-every-prime-to-p-character-of-p-power-order.md), including the possibility of a zero value. Thus (1) attains the precise minimum using a **single** conductor in the original ring class direction.

## Two actual extensions of the same residual module

Write $J=[\sqrt{-3}]$, $\varepsilon=\chi_K$, and write the Weil pairing $e$ additively. We work with the two equivariant pairings
$$
 b_+(v,w)=e(v,w)\in M_+=\mu_p,\qquad
 b_-(v,w)=e(Jv,w)\in M_-=\mu_p\otimes\varepsilon .
$$
They are respectively alternating and symmetric. Write $\xi_+$ for the additive order-$p$ character of the Dirichlet extension, and $\xi_-$ for the additive order-$p$ character over $K$ of the ring class extension, extended to $\mathbf Q$ as a cocycle with coefficients $\mathbf F_p(\varepsilon)$. It is zero on the chosen complex conjugation. At degree $p^j$ the Dirichlet field is real. In the ring class case take a reflection subfield of degree $p^j$. Form the relative primitive trace kernel of $E$ for the last degree-$p$ step in each field. One can equivalently start with the quotient by the previous diagonal subvariety: multiplication by $\tau-1$ on the permutation lattice, where $\tau=\sigma^{p^{j-1}}$, identifies the quotient with the trace kernel; in the dihedral case use $J(\tau-\tau^{-1})$ to descend this identification up to a prime-to-$p$ isogeny.

The rotation factor is $\mathbf Z_p[\zeta_{p^j}]$. In the Dirichlet case $\lambda_+=\sigma-1$ is a uniformizer over $\mathbf Q$. In the dihedral case use $\lambda_-=J(\sigma-\sigma^{-1})$, defined over $\mathbf Q$, as in the [all-depth pencil](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md). It generates the maximal ideal of the degree-$\varphi(p^j)$ local order: the extension in which it is defined has that ramification degree, and its normalized valuation is $1/\varphi(p^j)$. Both residual modules identify with $V$. Modulo the square of the uniformizer, write their cocycle actions on pairs in $V\oplus V$ as
$$
          (u,v)\longmapsto(gu,gv+\xi_\pm(g)J_\pm gu),
                      \qquad J_+=1,\quad J_-=J.                     \tag{2}
$$
Indeed rotations act by $(1+z)^m=1+mz\bmod z^2$, $z=\sigma-1$. Inversion of rotations negates $z$ at the dihedral reflection; applying $J$ to the second coordinate gives (2). The map from the top to the bottom induced by the uniformizer differs at most by a unit. These computations at order two depend only on the conductor character reduced to its order-$p$ quotient. Every choice of generator scales its cocycle by a nonzero constant.

We will arrange complete splitting over $K$ in both selected extensions at a prescribed finite set of old places. At $p$ the original good finite Kummer condition consequently has finite lifts to (2): after at most unramified quadratic base change the permutation lattice splits, and a residual lift in the first coordinate is finite in the product. Transfer descends the lift, since two is a unit. At $q$, (1) gives $H^0(\mathbf Q_q,V)=H^0(\mathbf Q_q,V^*(1))=0$, hence $H^1(\mathbf Q_q,V)=0$. Thus the residual Selmer space at this prime is unchanged in either direction. At the other fixed bad primes the residual cohomology is zero for large $p$. Elsewhere good unramified isogenies give the unramified condition. Consequently the residual Selmer space of **each** of the two new varieties is the whole $S$.

## Realizing the two lifting pairings at one prime

Choose representatives $x$ of $S$ linearly. For each sign choose bilinear cochains $f^\pm_{x,t}$ with
$$
                      df^\pm_{x,t}=b_\pm(x\cup t).
$$
These primitives exist: over $K$ the two cups vanish locally by isotropy of the Kummer condition and its stability under $J$. Brauer reciprocity and injectivity of restriction in degree two across $K/\mathbf Q$ prove global vanishing for both coefficient modules. For $b_+$ choose the cochains with $f^+_{x,t}-f^+_{t,x}=-e(x,t)$ pointwise. For $b_-$ take $f^-_{x,t}+f^-_{t,x}=-b_-(x,t)$ pointwise. The identities follow by taking the coboundary of the pointwise pairing and symmetrizing since $p$ is odd. All governing cocycles, cochains and representations factor through a finite Galois quotient. Let $\Sigma$ include the primes ramified there, the old bad primes and $p$.

Put $L_0=\mathbf Q(E[p])$. The residual image over $K$ is the nonsplit Cartan for large inert $p$ by the CM ideal character and the Chinese remainder theorem. The image over $\mathbf Q$ is absolutely irreducible, contains the scalar $-1$, and has order prime to $p$. For each prime of $K$ above $\Sigma$ choose a generator; also take their conjugates and the underlying rational primes. Adjoin to $K(\mu_{p^a})$ the $p^a$-th roots of this finite Galois-stable list (include unit multiples or conjugate generators as needed) to obtain $W$, Galois over $\mathbf Q$. Write $L_1=L_0W$. The extension $W/K(\mu_p)$ has $p$-power degree, whereas $L_0/K(\mu_p)$ has prime-to-$p$ degree. The automorphism $-1$ on $L_0$ fixes $K(\mu_p)$, so it extends to $L_1$ acting identically on $W$.

Restriction on $S$ to $G_{L_0}$ is injective by the scalar criterion. Joint evaluation over $L_0$ has image $\operatorname{Hom}_{\mathbf F_p}(S,V)$: this is a submodule of $V^{\dim S}$ stable under the matrix algebra generated by the absolutely irreducible residual image, and a proper such submodule would give a nontrivial linear dependence of the restricted cocycles. The same image is obtained over $L_1$. Indeed the lift of $-1$ centralizes $\operatorname{Gal}(L_1/L_0)$ by its identity action on $W$, whereas it acts by $-1$ on the evaluation module. No nonzero quotient of the latter can be lost. Start with an element acting as the specified lift on $L_1$, and multiply on the left by an element of $G_{L_1}$ to ensure that all $x$ evaluate to zero. Call the resulting element $\gamma$. It acts trivially on $M_+$ and $M_-$. The values $f^+_{x,t}(\gamma)$ form a symmetric matrix, and the $f^-_{x,t}(\gamma)$ an alternating matrix, after choosing coordinates in $M_\pm$.

On $G_{L_1}$ the coefficient actions are trivial. Multiplication of $\gamma$ by $[h_1,h_2]$, for $h_i\in G_{L_1}$, leaves every $x(\gamma)=0$ and adds to each matrix the entries
$$
 -b_\pm(x(h_1),t(h_2))+b_\pm(x(h_2),t(h_1)).
$$
For two different basis indices use evaluations supported on those indices respectively. For fixed nonzero $v\in V$ the map
$$
                    w\longmapsto(e(v,w),e(Jv,w))
$$
is an isomorphism onto the two scalar coordinates: $v,Jv$ are independent since $p$ is inert. Thus one can assign both off-diagonal entries at once, with their respective symmetries. For a single basis index take both evaluations supported on that index. The two diagonal entries produced are $-2e(v,w)$ and zero. Products of the commutators give arbitrary symmetric and alternating matrices independently. Since $r$ is even by the parity statement for this curve, choose a nondegenerate matrix in each space.

Chebotarev in the common governing quotient for $L_1$, the cochains and the cocycles yields positive density of $q$ and a choice of place realizing the modified $\gamma$. Such $q$ satisfy (1) and are outside $\Sigma$. Every chosen old generator is a $p^a$-th power modulo both primes over $q$. Thus each of these old places splits over $K$ in both desired cyclic extensions: for the Dirichlet quotient this follows by reduction of the rational prime, for the ring class quotient by the ratio of the conjugate residues of an ideal generator. The latter uses $h_K=1$ and the fact that the global unit ambiguity has order prime to $p$. All chosen $x$ vanish literally on the local decomposition group at $q$, since they are unramified and vanish on the chosen Frobenius.

We spell out why these cochain matrices control the finite lifts. A lift of $x$ in (2) needs $dy=-\xi_\pm\cup J_\pm x$. At $q$ choose local bottom lift zero. At $\Sigma$, the local character is a coboundary $du_v$ since it becomes zero over $K$. Take $y_v=-u_vJ_\pm x$ in the splitting of (2) by a locally fixed embedding after quadratic extension. This is finite at $p$ as above. At all remaining places choose unramified lifts. A global cochain solution $y$ exists: the obstruction is locally trivial in $H^2(\mathbf Q,V)$, and its Tate–Shafarevich subgroup vanishes. The dual locally trivial $H^1$ group restricts to a homomorphism on $G_{L_0}$ zero on Frobenius elements, hence zero, and inflation from the residual image vanishes. By finite-module Poitou–Tate, the defects $y-y_v$ can be corrected by a global cocycle into the local Kummer conditions exactly when their local Tate pairings sum to zero against every $t\in S$. This uses the self-dual residual conditions and Kummer exactness on the bottom copy of $V$. The expression $e(y\cup t)-\xi_\pm\cup f^\pm_{x,t}$ is a global cocycle. Reciprocity leaves only $\operatorname{inv}_q(\xi_\pm\cup f^\pm_{x,t})$: the expressions at $\Sigma$ are coboundaries and all other terms are unramified. At $q$, the second factor is unramified and the first is nonzero on tame inertia, giving the indicated matrix up to a common nonzero scalar for each sign. Hence in both directions the image of the $\lambda_\pm^2$-Selmer space in the residual space is zero. This is the signed version of the [fixed-cochain calculation](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md), here with no residual localization loss and independently prescribed matrices.

## The two valuations and the first surviving coefficient

The absence of residual lifts excludes any positive Mordell–Weil rank or divisible primary on the primitive factor. A finite cyclic factor of length at least two would also give a nonzero residual lift by Kummer exactness. Thus its whole primary is elementary of residual dimension $r$ in either direction. The argument works for all $j\le a$, since the two-step deformation and its local conditions used only the reduced order-$p$ character.

On base change to $K$ these factors are the actual relative trace kernels for the two cyclic extensions of $K$. Restriction identifies the plus group with the rational group, and $[\sqrt{-3}]$ exchanges signs by a $p$-unit. The $\mathcal O_{K(\zeta_{p^j}),\pi_j}$-length is therefore $r$. At the two primes above $q$, Frobenius on the original residual curve is $-1$, so the rational $p$-primary component groups have length zero, as in the all-character calculation. The extensions split at $p$. The characteristic-zero elliptic-unit determinant specialization, dual exponential and Kato reciprocity in the [mixed pencil proof](../notes/2026-12-10-the-exact-central-value-valuation-on-the-two-inert-prime-pencil.md) give nonvanishing from the rank-zero and finite-primary statements. Burungale–Flach's ideal identity then gives $v_{\pi_j}=r$ in each case with the original elliptic period. In the Dirichlet case automorphic induction identifies the value over $K$ with $L(E,\chi,1)$.

There is a direct group-ring consequence in the anticyclotomic direction. Form the actual theta element at $q$ on its cyclic order-$p^j$ ring class quotient by grouping the ideal coefficients by their Artin symbols. This is the same construction as [Jaswal, equations (2.4) and (9.1)](https://hexagonmath.org/pdf/2612.00903v1), retaining the quotient of order $p^j$. The torsion-point formula (9.1) stays integral over an unramified extension at $p$: its marked curve and torsion have good reduction and order prime to $p$, and its denominator divides a product of $q$ and fixed old factors. The argument for integrality is termwise before grouping, so increasing the order of the quotient does not change it. For a direct check at a nonzero mark $T$ of order dividing $N$ prime to $p$, choose an integer $b\equiv1\bmod N$ with $p\nmid b(b-1)$. The normalized Kronecker zeta is periodic, and its additive linear corrections cancel in the multiplication formula, giving $(1-b)E_1^*(T)=b^{-1}D\log\psi_b(T)$, where $D$ is the invariant derivation and $\psi_b=\sigma(bz)/\sigma(z)^{b^2}$. The prime-to-$p$ subgroup $E[b]$ and $T$ have disjoint reductions since $bT=T\ne0$. Thus $\psi_b$ is an integral unit at the reduction of $T$ (its leading coefficient $b$ is a unit) and the logarithmic derivative is integral. All marks in (9.1) are nonzero. This proves the needed unramified integrality independently of the order of the quotient. At every primitive character its evaluation is the primitive central value divided by the chosen real period, which differs from $\Omega_E$ by an algebraic $p$-unit. The only omitted bad Euler factors are one there. Write the element as $\sum c_i\sigma^i$ and put $M_k=\sum_i c_i\binom{i}{k}$ with representatives $0\le i<p^j$. If $\varphi(p^j)>r$, evaluation at $\sigma=\zeta_{p^j}$ shows
$$
                       M_0,\ldots,M_{r-1}\equiv0,\qquad
                       M_r\not\equiv0\pmod p.                        \tag{3}
$$
Indeed the coefficients are integral over an unramified field, $p$ has $\pi_j$-valuation $\varphi(p^j)$, and among the terms of degree at most $r$ the unit coefficients have distinct valuations. Changing a generator of the cyclic group does not change the order. Arbitrarily large $j$ allow (3) even when $r\ge p-1$, using binomial coefficients without factorial denominators. In particular, for $r<p-1$ the original order-$p$ ring class quotient itself has first nonzero coefficient exactly in degree $r$. This gives a comparison at each study prime; a bound uniform in $p$ forcing degree two infinitely often is still required for vanishing of the original primary.
