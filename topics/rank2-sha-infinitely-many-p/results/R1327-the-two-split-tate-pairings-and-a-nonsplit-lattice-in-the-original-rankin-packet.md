# R1327 — 原 Rankin 包的两处分裂 Tate 配对与非分裂格

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-split-tate-pairings-and-a-nonsplit-lattice-in-the-original-rankin-packet.md)。以下保留全部证明正文。

# The two split local Tate pairings of the cubic unit and a nonsplit lattice in the original Rankin packet

Let $K=\mathbf Q(\sqrt{-3})$, $s_0=\sqrt[3]{3}>0$, $D=K(s_0)$, $C=\operatorname{Gal}(D/K)$ and $\eta(g)=g(s_0)/s_0$. Set $\chi=\eta^2$. Use $A:y^2=x^3-72$, $B:y^2=x^3-8$ and $E:y^2=x^3-648$, with their rational Tate representations $V_i$ in the arithmetic Frobenius convention. The fixed physical CM embedding gives Hecke characters $\psi_E=\psi$, $\psi_A=\psi\eta$, $\psi_B=\psi\eta^2$. Write $\rho=\operatorname{Ind}_K^{\mathbf Q}\eta$. Thus $\rho$ is the two-dimensional irreducible representation of $S_3$, and $V_A\otimes\rho=V_E\oplus V_B$. The original ordinary comparison at a marked CM point $x$ supplies the local scalar
$$
 D_p(x)=\log_p\langle b\rangle F'_p(0).
$$
Here $b$ is the principal-unit generator in the Mellin variable. Infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ forces this scalar to vanish. In the normalized ratio of the two old Heegner tests the equal-embedding Hom character is $\psi_B/\psi_E=\chi$.

[Original ordinary comparison](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md). [The weight-zero quotient and its CM types](../notes/2026-12-08-the-ordinary-heegner-quotient-as-a-weight-zero-function-and-its-cm-character.md).

## The arithmetic line and its dual unit

Take a rational prime $p>3$ split in $K$, and $L=\mathbf Q_p$ with a choice of embedding of the cubic roots of unity into $L$. Let
$$
 e_\chi=|C|^{-1}\sum_{g\in C}\chi(g)^{-1}g,\qquad
 \epsilon=s_0^2-2,\qquad u_\chi=e_\chi(\epsilon\otimes1).
$$
Products in unit groups are written additively after tensoring. For $v\mid p$ in $K$ let $U_v$ be the direct sum over $w\mid v$ in $D$ of the local unit groups, $p$-adically completed and tensored with $L$. The natural maps to local units give
$$
 \dim_L e_\chi(\mathcal O_D^\times\otimes L)
 =\dim_L e_\chi U_v=1,\qquad
 \operatorname{loc}_v u_\chi\ne0 \quad\text{at both }v\mid p.                 \tag{1}
$$

Indeed $D$ has signature $(0,3)$, so the unit rank is two. The norm of $\epsilon$ to $K$ is $9-8=1$, while $0<s_0^2-2<1$ at the chosen real embedding of $\mathbf Q(s_0)$. Hence its rational $C$-span is a nonzero quotient of the augmentation representation of $C_3$, irreducible over $\mathbf Q$ of dimension two. In particular the first two conjugates of $\epsilon$ are multiplicatively independent modulo torsion. Their logarithms under every fixed $p$-adic embedding of $D$ are $\mathbf Q$-linearly independent: any vanishing integral combination would give a local unit of logarithm zero, thus a root of unity, and the algebraic product would already be torsion globally. The Baker–Brumer theorem makes these logarithms linearly independent over the algebraic numbers. The linear combination defining $u_\chi$ is nonzero over $\mathbf Q(\mu_3)$ after using the sole norm relation. Its local logarithm is therefore nonzero at every such embedding. Finally the local logarithm identifies $U_v$ with $D\otimes_K K_v$ as $L[C]$-module since $K_v=\mathbf Q_p$. The normal basis theorem gives the regular representation, including when $v$ is inert of degree three in $D$.

The unit Kummer class descends uniquely to
$$
 k_\chi\in H^1(K,L(\chi^{-1})(1)).
$$
After restriction to $D$ its unit coordinate, before restoring the external character, is $u_\chi$. This follows from the $\chi$-eigenvalue and restriction-inflation for $D/K$ in characteristic zero.

The line $H^1(K,L(\chi))$ is one-dimensional. Every nonzero class $\lambda$ on this line satisfies
$$
 I_v(\lambda)=\operatorname{inv}_v
   \bigl(\operatorname{loc}_v k_\chi\smile\operatorname{loc}_v\lambda\bigr)
   \ne0\quad(v\mid p),\qquad
 I_{\mathfrak p}(\lambda)=-I_{\bar{\mathfrak p}}(\lambda).                   \tag{2}
$$
The order of the two cup factors fixes a common sign. To prove this together with the dimension statement, first restrict to $D$. A cocycle becomes an additive character $\lambda_D$ of the abelianized Galois group with
$\lambda_D(ghg^{-1})=\chi(g)\lambda_D(h)$. It sees the $e_\chi$ component of the idele units. Under global class field theory, a pair of linear forms on $e_\chi U_{\mathfrak p}$ and $e_\chi U_{\bar{\mathfrak p}}$ arises in this manner exactly when its sum annihilates the image of the global $e_\chi$ unit line. In fact the ray class exact sequence for conductor supported over $p$, followed by inverse limit and rationalization, gives the semilocal units modulo the closure of the global units, up to the finite ideal class group. No other finite place contributes a ramified additive character on units: at $\ell\ne p$ the pro-$\ell$ subgroup and the finite residual units both have zero image in $L$. Conversely this accounts for every rational additive Galois character after restricting to $D$. Restriction-inflation gives the indicated equivariance and the converse descent. By (1) the single relation has two nonzero coordinates. Its annihilator is one-dimensional and a nonzero functional there is nonzero on each local image of $u_\chi$.

Under local reciprocity the evaluation of the additive character on the Kummer unit gives the invariant of their cup up to the same sign. More explicitly, summing the evaluations over $w\mid v$ after restriction to $D$ multiplies the invariant over $K_v$ by $\sum_{w\mid v}[D_w:K_v]=3$. This holds in both splitting types of $v$ and keeps every local component. The sum over the two places of $K$ is zero by the unit relation, or by global reciprocity since the two classes are unramified on $D$ away from $p$ and restriction has invertible degree. This proves (2). In particular both individual local numbers persist even when the entire global sum is zero.

For $p$ completely split in $D$, choose one embedding of $D$ above each $K$-place. If $l_v=\log_{p,w}(u_\chi)$, an isotypical local functional is a scalar times that chosen logarithm on $e_\chi U_v$. Normalizing the first scalar to one gives the two coefficients $(1,-l_{\mathfrak p}/l_{\bar{\mathfrak p}})$. They apply to the two isotypical local coordinates, with (2) recovered after the common factor coming from restriction and the choice of local reciprocity convention. This agrees with the slope construction in Betina–Dimitrov, Proposition 1.3. The completely split primes have density $1/6$ by Chebotarev. Formula (2) holds at all split primes $p>3$, and makes no assertion that the invariants are $p$-adic units for an integral normalization.

There is a simultaneous bound at these fixed unit coordinates without a normalization varying by arbitrary powers of $p$. For the functions $l_{v,\chi}$ themselves and their inverse-character counterparts, the coefficient vectors have entries in $K$ and the tensors of the fixed units are nonzero by the rational $C$-span calculation above. Each Frobenius $\sigma\in\operatorname{Gal}(D/K)$ fixes the coefficients entry by entry. Consequently [R1240](R1240-bounded-depth-of-fixed-algebraic-logarithmic-forms-and-finite-families.md), applied to both fixed forms and the finitely many eligible Frobenii, shows that the upper prime density of split $p$ having valuation at least $S$ in any of their logarithms at any eligible place tends to zero as $S$ tends to infinity. On a positive-lower-density subset of the totally split primes, a single fixed $S$ therefore bounds all these valuations strictly from above. In the normalization with coefficient one at the first place this bounds the valuation of both numbers in (2), since the factor three is a unit. The theorem does not prescribe a depth such as two or three.

[Betina–Dimitrov, §§1.1–1.2 and Theorems 1.6–1.8](https://arxiv.org/pdf/1907.09422).

## Realization in the non-CM Rankin family

Suppose $p$ splits completely in $D$. The cuspidal weight-one form $\theta_\eta$ has a repeated Frobenius eigenvalue. The character is non-invariant under complex conjugation, its conductor is prime to $p$, and $\eta(\mathfrak p)=\eta(\bar{\mathfrak p})=1$, as required by Betina–Dimitrov. On restricting the family without CM by $K$ to $G_K$, their Ribet lattices give special fibers in the two nonsplit extension directions. In the direction needed here one has
$$
 0\longrightarrow L(\eta)\longrightarrow R_0
    \longrightarrow L(\eta^{-1})\longrightarrow 0 .
$$
Its extension class belongs to $H^1(K,L(\eta^2))$ and spans that line. Coefficient extension to their residue field is harmless. Their Theorem 3.3(ii) supplies the non-CM component, Proposition 3.6 constructs both choices of lattice after restriction, and Theorem 3.7 identifies the corresponding universal deformation ring. The claim here concerns the reduction of a chosen $G_K$-stable lattice at the weight-one point; $\rho|_{G_K}$ itself remains semisimple.

Tensor the first lattice with the fixed physical character $\psi_A$ and induce to $G_{\mathbf Q}$. The projection formula
$$
 \operatorname{Ind}_K^{\mathbf Q}\bigl(\psi_A\otimes
          \operatorname{Res}_K\rho_{\rm family}\bigr)
   \simeq V_A\otimes\rho_{\rm family}
$$
identifies the resulting lattice generically in the Rankin family. Induction from the index-two subgroup is finite and exact and commutes with specialization. The special fiber of this choice of lattice is therefore
$$
 0\longrightarrow V_B\longrightarrow
  \operatorname{Ind}_K^{\mathbf Q}(\psi_A\otimes R_0)
  \longrightarrow V_E\longrightarrow0.                                    \tag{3}
$$
The ordering follows from $\psi_A\eta=\psi_B$ and $\psi_A\eta^{-1}=\psi_E$. Sequence (3) is nonsplit already on restriction to $G_K$: the pullback through the $\psi_E$ summand and pushout to the $\psi_B$ summand recovers $\psi_A\otimes R_0$. Thus the local pairings (2) test an off-diagonal extension present in the original pair of arithmetic representations, via the non-CM deformation of their Rankin tensor.

[Betina–Dimitrov, Theorems 3.3, 3.7 and 4.8 and Proposition 3.6](https://arxiv.org/pdf/1907.09422).

There is a Hodge-theoretic restriction on this realization. For the finite Hom character one has
$$
 H^1_g(K,L(\chi))=0.                                                        \tag{4}
$$
Here the local condition at $p$ requires a de Rham extension, and one may allow arbitrary ramification at any fixed finite set outside $p$. Restrict to $D$, so the representation is trivial. For a local field $F/\mathbf Q_p$, $H^1_g(F,L)=H^1_f(F,L)=H^1_{\rm ur}(F,L)$. One proof uses Bloch–Kato local duality: the dual of $H^1_g(F,L)$ is described by annihilation of $H^1_e(F,L(1))$, which by the exponential and Kummer sequence is precisely the rationalized unit group. The annihilator under local reciprocity therefore consists of the multiples of valuation. Away from $p$ an additive character of the local unit group vanishes as above. Every resulting global additive character on $D$ factors through its finite ideal class group and hence vanishes. Restriction to $D$ is injective with these rational coefficients. This proves (4). At a completely split $p$ one can see the obstruction to Hodge–Tate directly: on $G_{K_v}$ the two finite characters are trivial and the off-diagonal inertia character is a nonzero multiple of $\log_p\chi_{\rm cyc}$. The resulting Sen operator has a nonzero nilpotent part. Tensoring by the rank-one CM character translates the Sen weight and preserves this nilpotent part. The unit in (1) instead provides a geometric class in the *dual Tate-twisted* line.

[Bloch–Kato, *L-functions and Tamagawa numbers of motives*, §3, especially Propositions 3.7–3.8](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf).

## Comparison of the full ordinary Selmer complexes on the two Rankin lattices

There is a finite-length version of (3) which uses the actual rank-zero curve. Work over the completed discrete valuation ring $\mathscr O$ of a normalized non-CM branch at $\theta_\eta$, extending coefficients if necessary. Here the uniformizer $\varpi$ is a branch parameter, and the residue field $L'$ has characteristic zero. Let $T$ be the rank-two lattice on this branch obtained from the ordinary family before restricting to $G_K$, so that $T/\varpi=\rho$. Restriction to $G_K$ is irreducible over the fraction field: otherwise the generic irreducible representation over $G_{\mathbf Q}$ would be induced from $K$, contrary to the choice of branch. An element $g_0\in G_K$ separating $\eta$ and $\eta^{-1}$ modulo $\varpi$ has two distinct eigenvalues after lifting to $\mathscr O$ by Hensel's lemma. Choose a basis $e_1,e_2$ of its eigenvectors in $T$, with residual characters $\eta,\eta^{-1}$, respectively. All upper off-diagonal coefficients $b(g)$ of $g\in G_K$ vanish modulo $\varpi$. Their minimum valuation $h$ is positive and finite by the generic irreducibility. The $G_K$-lattice
$
 T^\sharp=\mathscr O\varpi^h e_1+\mathscr O e_2 \subset T
$
is stable. In its basis the upper coefficients are $b(g)/\varpi^h$ and the lower ones are divisible by $\varpi$. Its reduction is nonsplit: the residual upper cocycle vanishes at $g_0$ and is nonzero at some $g$, whereas the only coboundary for $\eta^2$ vanishing at $g_0$ is zero. The finite quotient $T/T^\sharp$ is cyclic over $\mathscr O/\varpi^h$ with all $h$ composition factors $\eta$. Twisting by $\psi_A$ and inducing as before gives an actual inclusion
$
 R=\operatorname{Ind}(\psi_A T^\sharp)
 \ \lhook\joinrel\longrightarrow\
 S=\operatorname{Ind}(\psi_A T)=V_A\otimes T,\qquad Q=S/R ,
 \tag{5}
$
where $Q$ has a filtration of length $h$ with every factor $V_B\otimes L'$. This also gives (3) directly. A common branch character specializing to $1$, for example the locally defined critical cyclotomic normalization, preserves all the composition factors.

Use the ordinary condition belonging to the weight-two $A$ factor. Locally at $p$ the projection formula splits the induced lattice in (5) into the two CM summands over the two primes of $K$, since $p$ is split. Take as the plus submodule the entire summand where $\psi_A$ has cyclotomic inertia. This is $V_A^+\otimes T$ for $S$, and the analogous summand for $R,Q$. It is compatible with the inclusions, quotients and all composition factors, giving $V_B^+$ and $V_E^+$ on the weight-two representations. Allow unrestricted local cohomology at bad primes different from $p$ and use the unramified condition outside a common finite set of places. Denote by $\mathcal C(M)$ the ordinary Selmer complex, the mapping fiber of global cochains to the local complex of $M^-=M/M^+$ at $p$, with the usual modified archimedean convention. On the elliptic special fibers this computes the usual rational finite Selmer condition. At a finite $\ell\ne p$, the local groups of $V_i$ vanish in degrees $0,1,2$ by finiteness of local $p$-power torsion, self-duality and the local Euler characteristic. At $p$ the unramified ordinary quotient has Frobenius eigenvalue different from $1$ by the Weil bound, even at anomalous primes. The image of $H^1(\mathbf Q_p,V_i^+)$ equals $H_f^1(\mathbf Q_p,V_i)$: $H^1(V_i^+)=H_f^1(V_i^+)$ is a line by the exponential sequence and local Euler characteristic, the map on this line is injective since $H^0(V_i^-)=0$, and the finite space of the whole curve has dimension one.

In these conventions there are quasi-isomorphisms
$
 \mathcal C(R)\ \xrightarrow{\sim}\ \mathcal C(S),\qquad
 \mathcal C(R/\varpi R)\ \xrightarrow{\sim}\ \mathcal C(V_E\otimes L').
 \tag{6}
$
For the second arrow use (3). To prove the first, $L(B,1)\ne0$ for this fixed rank-zero curve, so the rank-zero theorem gives $H^1_f(\mathbf Q,V_B)=0$. The ordinary local condition at $p$ is self-dual under the Weil pairing; at other finite places the full local complex of $V_B$ is acyclic. The groups in degrees $0,3$ vanish, and Poitou–Tate duality makes the group in degree $2$ dual to the ordinary finite group in degree $1$. Thus $\mathcal C(V_B\otimes L')$ is acyclic. The filtration of $Q$ is compatible with the local ordinary quotient, so exact triangles prove acyclicity of $\mathcal C(Q)$ by induction on $h$. Applying the exact triangle of (5) now proves the first assertion of (6). The local summand argument permits the use of the mapping fibers at each stage; equivalently one can use continuous cochains on the complete lattices and choose continuous coefficientwise sections to the finite-length quotients. A separate application to (3) proves the second assertion. These statements compare actual lattices inside one characteristic-zero branch, without an assumption on the usual Selmer dimension of $E$.

There is an explicit test for an Euler-system class with a larger local condition. For the relaxed condition dropping the condition at $p$ altogether, the same mapping fiber gives
$
 H^1_{\rm rel}(\mathbf Q,Q)\ \simeq\ H^1(\mathbf Q_p,Q^-).
 \tag{7}
$
The local target has $L'$-dimension $h$: each quotient $V_B^-$ is an unramified line with nontrivial Frobenius, has $H^0=H^2=0$ and has one-dimensional $H^1$. The isomorphism follows from acyclicity of $\mathcal C(Q)$. A relaxed global class of $S$ therefore lifts to a relaxed global class of $R$ precisely when its projected localization in this *specific* $Q^-$ vanishes; all orders through $\varpi^h$ are involved. A class already satisfying the $A$-dominant ordinary condition has its ordinary lift by (6). A comparison with a Beilinson–Flach class known only to satisfy a larger three-dimensional local condition would still have to compute (7). For instance, the CM degeneration theorem of Alonso–Omil-Pazos–Rivero imposes in Assumptions 4.1 and 5.1 $p$-distinguished residual representations on its two remaining cuspidal slots; its irregular slot is the weight-one Eisenstein series. The cuspidal $\theta_\eta$ at a completely split $p$ does not meet that other-slot assumption.

[Alonso–Omil-Pazos–Rivero, §§4–5](https://arxiv.org/pdf/2509.07564). [Ordinary Selmer comparisons and the rank-zero reference for $B$](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md).

## The weight-two-dominant residue of the actual Beilinson--Flach class

Fix a sufficiently large $p$ completely split in $D$. The rank-one elliptic curve in the present notation is $A$. Write $\alpha$ for its ordinary unit root and $\mathcal H_g$ for the full ordinary cuspidal cohomology module localized at $g=\theta_\eta$. Use the bottom class with smoothing integer $c>1$ prime to $6pN_AN_g$. In the conventions of Kings--Loeffler--Zerbes (KLZ) the three specialized indices are $(k,k',j)=(0,-1,0)$. The following calculation takes place before choosing a branch or applying the map $T^\sharp\to T$.

The localized class projected to $F^-_A\otimes\mathcal H_g$ comes from the class in $F^-_A\otimes F^+\mathcal H_g$ in KLZ Proposition 8.1.7. Betina--Maksoud--Pozzi (BMP), §§7 and 8.1, (70)--(78), give the precise module and period conventions. Ohta's dual pairing identifies the unramified crystalline periods of the twisted abstract $F^+\mathcal H_g$ isomorphically with the full localized Hecke algebra. The weight-two ordinary functional on $F^-_A$ is nonzero in characteristic zero at the classical newform of $A$; in (76) the ordinary eigenfamily maps to $1$ and its congruence denominator is regular there. Specialize the *abstract* rank-one source of the lifted local class using these characters; there is no need for an exact inclusion of specialized ordinary lines in $\mathcal H_g/\mathfrak p_g$.

KLZ Theorems 7.7.2 and 10.2.2 give the ordinary three-variable reciprocity law with the $A$-factor dominant. The sentence immediately following Theorem 7.7.2 extends its interpolation to every *classical* weight-one specialization in the second slot. Here both eigenvalues of the latter are $1$. The right side has value zero because the central Rankin value is $L(E,1)L(B,1)=0$; the old bad-prime deletion is a polynomial in inverse prime powers and the ordinary interpolation factors have no pole. In particular the ordinary unit root $\alpha$ cannot be $1$ or $p$ by the Weil absolute values. In Theorem 8.2.8 the map on the specialized rank-one cohomology group is
$
 \frac{1-\alpha^{-1}}{1-\alpha/p}\exp^* .
$
The group is for the unramified weight-zero representation with nontrivial Frobenius $\alpha$, so its finite subspace is zero and the dual exponential is an isomorphism of lines. The signs and comparison periods are nonzero, including the tame scalar extension in KLZ Remark 10.2.1. Thus the specialized lift is zero. This statement uses the ordinary cohomology and its Ohta functional before projecting onto an individual irreducible component; the separate nonvanishing assertion of BMP Corollary 8.6 assumes a nonzero *complete* central value.

Consequently, for any integral map from this Hecke module to a free branch-image lattice with residual representation $\rho$, the image of the bottom class at central weight has zero $A$-ordinary singular projection. The global image belongs to $H^1_f(\mathbf Q,V_E)$ inside $H^1(\mathbf Q,V_E\oplus V_B)$, since the finite group for $B$ is zero. This proves vanishing of the first residue of (7), for the actual image of the original bottom class. For the existence of the explicit branch morphisms in BMP Corollary 8.5 one may use their hypotheses (reg) and (sl); one does not need to assume them to specialize the abstract rank-one local source and pass its zero through a given integral map. When the change of lattice in (5) has $h=1$ the residue just computed is all of (7), so the family class itself lifts to $H^1_{\rm rel}(\mathbf Q,R)$. When $h>1$, higher coefficients of (7) remain. A reduction of a relaxed lift to $R/\varpi R$ can depend on the connecting map from $H^0(\mathbf Q,Q)$; this group is zero since all constituents $V_B$ have zero invariants. Equations (6)--(7) give no nonvanishing of the resulting $E$ class.

There is a geometric check on the ordinary directions. Poitou--Tate for $E$ identifies the annihilator of the global relaxed residue in the local finite line with the image of the rational finite Selmer group. The localization of a single nontorsion rational point is nonzero, so every relaxed global $E$ class is finite at $p$. Let a branch have residual ordinary direction $L^+$ in $\rho$. If $F_A^-\otimes L^+$ has a nonzero $E^-$ coordinate in the local splitting, a global balanced class whose residue lies in this line must have zero residue. Under (reg) and (sl), BMP Theorem 5.6(i) gives four distinct directions; the two $K$-CM ones are the two character axes. Both other branches then have zero singular residue by this argument alone. It applies irrespective of any distinguished choice of the finite scalar period. The abstract reciprocity argument also deals with a line equal to an axis. An identity with the particular Heegner system defining $F'_p(0)$, or even the nonvanishing of one of the crystalline $E$ classes just obtained, still requires another input.

[KLZ, §§7.7–8.2 and Theorem 10.2.2](https://arxiv.org/pdf/1503.02888). [BMP, Crelle 834 (2026), §§7–8](https://doi.org/10.1515/crelle-2026-0023). [Authors' accepted version, including §8](https://research-information.bris.ac.uk/files/485164908/exotic_v33.pdf).

## Position of the original derivative

For any abelian extension $H/K$ containing $D$,
$$
 H^1(\operatorname{Gal}(H/K),L(\chi))=0 .
$$
Indeed choose a central element $a$ inducing a nontrivial cubic character value. For a continuous cocycle $f$, the identity $f(ah)=f(ha)$ gives $(\chi(a)-1)f(h)=(\chi(h)-1)f(a)$. The right side is an explicit coboundary after division by $\chi(a)-1$. This applies to the compositum of all ring class fields used in the original CM system. The actual CM family itself retains the two summands throughout: for the universal anticyclotomic character $\Theta$, Mackey's formula gives
$$
 V_A\otimes\operatorname{Ind}_K^{\mathbf Q}(\eta\Theta)
 =\operatorname{Ind}_K^{\mathbf Q}(\psi_B\Theta)
  \oplus\operatorname{Ind}_K^{\mathbf Q}(\psi_E\Theta^{-1}).
$$
Thus (3) comes from the other branch. Passing from a non-CM branch to the CM branch does not in general preserve a prescribed second-order value. Betina–Dimitrov, Theorems A and B, give a CM projection whose congruence ideal is the maximal ideal $(X)$ of the weight line; by the definition of congruence ideal there is an element supported on that CM component whose image is $X$. Multiplying by the base weight parameter changes the quadratic coefficient on that component while leaving every other generic component unchanged. In particular the simple zero of at least one *finite-character* anticyclotomic Katz function of $\eta^{\pm 1}$ is consistent with both possibilities for $F'_p(0)$. A comparison of specified Euler-system elements could supply information beyond this local-algebra fact.

The arithmetic packet also specifies which elliptic Stark assertions could enter. For $g=h=\theta_\eta$, the equality $\rho\otimes\rho=1\oplus\epsilon_K\oplus\rho$ gives
$V_A\otimes\rho\otimes\rho=V_A\oplus V_{A^{(-3)}}\oplus V_E\oplus V_B$.
The quadratic twist $A^{(-3)}$ is rationally $3$-isogenous to $A$, so the four rational Mordell–Weil ranks are $1,1,2,0$. The analytic rank of $E$ is at least two by the rank-zero and rank-one theorems and its two independent points. Thus the total analytic order is at least four. Using the weight-one Eisenstein representation $1\oplus\epsilon_K$ in the last slot gives two copies of $V_E\oplus V_B$, with total central order at least four again. In Casazza–Rotger, Theorems 1.3–1.4, the Eisenstein-slot formula uses $r_{\rm an}(A/K,\eta)=1$ and, for the cuspidal theta series, a regular prime. In our packet this twisted order is at least two and the completely split primes are irregular. Dall'Ava–Horawa's balanced Theorem D concerns their rank-one case. Lauder–Rotger, §2.1, specify their irregular period in Conjecture 2.1. In addition, a nontrivial unramified cubic class character of $K$ is unavailable since $K$ has class number one. These comparisons do not identify these higher-order triple leading terms with the original marked ratio.

[Casazza–Rotger, §§1 and 4](https://arxiv.org/pdf/1802.08450). [Dall'Ava–Horawa, Theorem D](https://arxiv.org/pdf/2403.05183). [Lauder–Rotger, §2.1](https://people.maths.ox.ac.uk/lauder/papers/LR1.pdf).

A sufficient additional result would compare $D_p(x)$ on infinitely many split primes with a specified nonzero multiple of one local pairing in (2), with the coefficient independently determined to be nonzero from the original test. At present (1)–(4) construct and constrain a class with the correct Hom character and give its two nonzero local readings. They leave the value of the original CM-point quotient unresolved.
