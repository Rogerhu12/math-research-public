# R2 — A free usual Kummer line at supersingular unramified auxiliary places

**Status: proved intermediate result.** This removes the higher-layer splitting condition for the supersingular optimal original witness of #84 R5. It does not prove the horizontal supply of successful study primes.

Let $p>3$ be a sufficiently large good supersingular study prime for the two original curves. Retain $s_d,t_d,A_d$ of [#84 R5](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md). Let $q$ be a good inert auxiliary prime, $p^j\parallel q-1$, $M_j/\mathbf Q$ its degree-$p^j$ real cyclotomic subfield, $P_j=\operatorname{Gal}(M_j/\mathbf Q)$ and $R_j=\mathbf Z_p[P_j]$. The extension is unramified at $p$; the decomposition degree there need not be one.

**Theorem.** In #84 R5 it suffices that the old primes in the fixed cochain support (including $p$) split in $M_1$, not in $M_j$. Keep exactly the same prescribed first-order forms (nondegenerate on the full residual spaces and on the free Smith blocks). Then for both original curves the actual upstairs usual Selmer module has an integral square presentation $\mathcal D_j$, with
$$
 \operatorname{Fitt}_{R_j}X(M_j)=(\Theta_{d,q})=(\det\mathcal D_j).
\tag{1}
$$
Its augmentation is the ground usual Smith matrix, and if $j>A_d$ the original leading $I^{s_d}/I^{s_d+1}$ coefficient has valuation exactly $A_d$. All the nontrivial primitive character values at orders $p^k$, $1\le k\le j$, have the valuation $t_d$ in their respective uniformizers, as in R5.

In particular one may use a governing Frobenius field **fixed before all the depths**. Combining this with [R1](R1-polynomial-depth-window-for-actual-original-witnesses.md), Theorem B holds also for a fixed finite set of supersingular study primes at which the chosen original curve has a finite **nonzero** usual primary group. There is no longer the restriction $A_p=0$ in R1 Theorem B. Neither the constants nor the finite-prime supply are uniform as the study primes vary.

## 1. The local usual module is free at every unramified layer

We first work with either original $E=E_d$ at $p$. Let $F'/\mathbf Q_p$ be a finite unramified extension, with ring of integers $\mathcal O'$. The supersingular special fiber has no nontrivial geometric points killed by $p$, so $\#\widetilde E(k')$ is prime to $p$. The reduction sequence shows that the formal subgroup $\widehat E(p\mathcal O')$ maps isomorphically to $E(F')^\wedge_p$: at each level $p^n$ the reduction group has invertible multiplication by $p^n$, so the induced map on point quotients is bijective. Here $(-)^\wedge_p$ denotes inverse limit of quotients by $p^n$.

For clarity, the formal logarithm gives an isomorphism of this entire formal subgroup with the additive $p\mathcal O'$, not just some smaller subgroup depending on the degree. Normalize the invariant differential of the integral formal group as $(1+\sum_{i\ge1}a_i T^i)dT$ with $a_i\in\mathbf Z_p$. Its integral formal logarithm over $\mathbf Q_p$ is
$$
 \ell(T)=T+\sum_{n\ge2}a_{n-1}T^n/n .
$$
It is a formal homomorphism by invariance of the differential and equality of the constant terms. On $p\mathcal O'$ the series converges, and for $x,y$ there,
$$
 v_p\left((x^n-y^n)/n\right)
       \ge v_p(x-y)+(n-1)-v_p(n)\ge v_p(x-y)+1
\quad(n\ge2).
$$
Thus $\ell(T)-T$ is a strict contraction on this complete ideal. The inverse exists there by iteration of $x\mapsto y-(\ell(x)-x)$, and the formal homomorphism identity remains valid by convergence. This proves the desired integral isomorphism. Equivalently this is Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, IV Theorem 6.4(b), since the normalized ramification index is one. The construction commutes with all Galois actions and sends point trace to additive field trace.

Now apply it to the entire unramified étale algebra $M_j\otimes\mathbf Q_p$. Choose one prime $w$ above $p$, with decomposition group $D_w\subset P_j$. Its residue field is a finite Galois extension of $\mathbf F_p$ with group $D_w$. The finite-field normal basis theorem gives a residue normal basis vector, and lifting it to $\mathcal O_{M_{j,w}}$ gives an integral normal basis by reduction modulo $p$ and Nakayama's lemma. Place $p$ times this vector in the chosen component and zero elsewhere. Its $P_j$ translates are an integral basis of $\prod_{w\mid p}p\mathcal O_{M_{j,w}}$: translates within one component give its basis and the other cosets of $D_w$ give all other components. By the logarithm this proves the exact $R_j$-module assertion
$$
 \mathcal K_j:=\prod_{w\mid p} E(M_{j,w})^\wedge_p
          \simeq R_j .
\tag{2}
$$
Inversion on the group ring if required by the Shapiro convention preserves freeness. No division by an extension degree has occurred.

The assertion is compatible with **trace**, including when the local degree is a power of $p$. If $M_i\subset M_j$, write $H=\operatorname{Gal}(M_j/M_i)$. Pullback identifies the lower additive algebra and its ideal $p\mathcal O$ with the $H$-invariants upstairs. In the regular basis above, the invariants have the basis of coset sums, and trace of the chosen normal basis vector is exactly the sum of its $H$ translates. Consequently point trace sends a generator of (2) to a generator of $\mathcal K_i$ over $R_i$, under the natural identification
$$
 \mathcal K_j\otimes_{R_j}R_i \xrightarrow{\ \sim\ }\mathcal K_i .
\tag{3}
$$
The same proof works for $i=0$, where $M_0=\mathbf Q$ and $R_0=\mathbf Z_p$. In particular the map is not multiplied by $p^{j-i}$ on a generator. Trace of a regular basis vector is a primitive coset sum even when that degree is divisible by $p$.

## 2. The integral local cochain and its actual dual-number specialization

Put $\mathcal T_j=T_pE\otimes R_j$ with the induced diagonal Galois action. By local Shapiro, the compact Kummer map of (2) is an injection
$$
 \mathcal K_j\hookrightarrow H^1(\mathbf Q_p,\mathcal T_j).
$$
Choose a generator and represent its Kummer class by a continuous $1$-cocycle $\kappa_j$. Use the local-condition map of $R_j$-complexes
$$
 R_j[-1]\longrightarrow C^\bullet(G_{\mathbf Q_p},\mathcal T_j),
              \qquad a\longmapsto a\kappa_j .
\tag{4}
$$
Its image on cohomology is precisely the compact usual subgroup. At any finite level $p^n$ its image is the usual Kummer subgroup, as the compact Kummer map reduces to the ordinary point quotient map. The full local residual cohomology is concentrated in degree 1: $E[p](\mathbf Q_p)=0$ because the reduction has order prime to $p$ and the formal subgroup is torsion-free by Section 1, and $H^2$ vanishes by local Weil/Tate duality. The same holds over every $M_{j,w}$ for the same reason. The quotient of compact $H^1$ by the usual Kummer subgroup is the Tate module of the local Weil--Châtelet group; it is torsion-free over $\mathbf Z_p$ by the local Kummer exact sequence. At discrete levels the two usual conditions are exact orthogonal complements by local Tate duality. There are no local $H^0$ correction terms.

Under the quotient coefficient map $R_j\to R_i$, Shapiro identifies the image of the cohomology class in (4) with point trace of the generator. This is the usual functoriality of Kummer under the norm morphism of the two Weil restrictions (on the permutation lattice it sums each coset). By (3) the lower map is exactly a generator of the lower local-condition line. In particular at augmentation and residual augmentation the map is the original usual line and its reduction, not an extra multiple.

For the dual-number quotient $D=\mathbf F_p[\epsilon]/(\epsilon^2)$, $g\mapsto1+\epsilon$, factor the coefficient map through $R_1$. If $p$ splits in $M_1$, the module of local points at that layer is the tensor of the original points with the constant regular lattice. Thus (3) and the Kummer map give precisely the original local Kummer line tensored with $D$, under the identification $E[p]\otimes D$ of the representation. Any change of generator of the free $R_1$-module multiplies its image by a unit of $D$. This proves the local comparison needed for the theorem.

In fact the local comparison remains valid for the **actual** middle module at $p$ without the first-layer split assumption. We record this more general assertion because it identifies precisely what is still required for the full nonunit density. Let $A_1=\operatorname{Res}_{M_1/\mathbf Q}E$, and $B_1=\ker(\operatorname{Tr}:A_1\to E)$, the actual degree-$p$ trace kernel. The lattice of $B_1$ is $T_pE\otimes I_1$, where $I_1=(g-1)R_1\simeq\mathbf Z_p[\zeta_p]=O$ by multiplication by $g-1$ from $R_1/(N_{P_1})$. The morphism $g-1:A_1\to B_1$ is induced by the permutation action; geometrically its kernel is the diagonal $E$ and its image is the connected sum-zero kernel. Locally at $p$, both Weil restriction and this trace kernel have good reduction: over a finite unramified trivializing extension of the local étale algebra the kernel is a product of $p-1$ copies of the good abelian scheme. The reductions have no geometric $p$-torsion points since the factors are supersingular. Hence their pro-$p$ point groups are their formal subgroups. Taking the kernel of trace on the former formal subgroup of $A_1$ gives exactly the formal subgroup of $B_1$ (reduction commutes with the closed kernel embedding).

By (2)--(3), the trace on $\mathcal K_1\simeq R_1$ is augmentation times a ground generator, so this actual kernel of point trace is $I_1$. The morphism $g-1$ maps a generator of $\mathcal K_1$ to an $O$-generator of the pro-$p$ points of $B_1$. By functoriality of Kummer its cocycle is the image of the cocycle at the $R_1$ layer. The map $R_1\to D$ factors through $O/\varpi^2$ for $\varpi=\zeta_p-1$, because $p>3$. Under the lattice isomorphism just given it identifies the middle coefficient module with $B_1[\varpi^2]$ as in #84 R7. Reduction of the compact Kummer class of an $O$-generator gives the actual $\varpi^2$-Kummer class: if $Q$ is a $p$-division point of a pro-$p$ local point, then $(p/\varpi^2)Q$ is a $\varpi^2$-division point, and the corresponding cocycle is the image of the $p$-Kummer cocycle. Multiplication by $p/\varpi^2$ identifies the corresponding coefficient quotient with $B_1[\varpi^2]$. This proves that (4) specializes to the full **usual** $\varpi^2$-Kummer image even when the first layer does not split. It is not a claim that in the nonsplit case the line is a constant tensor of the ground line.

## 3. The global actual finite Selmer matrix

Use the finite compact Selmer cone of #84 R5 Section 2, but replace its split-local generator at $p$ by (4). Away from $p$, the usual comparisons in that result are unchanged. At the tame auxiliary $q$, Frobenius has trace zero and determinant 1 on $E[p]$, so its eigenvalues are not 1. At every old bad prime the excluded local torsion primes are fixed. Vanishing of local $E[p]$ invariants persists over a $p$-extension: a nonzero invariant space over the extension has a nonzero fixed vector for the finite $p$-group, which would already give a ground invariant. At these places use the acyclic local residual complexes as in R5, and at the remaining good places use the unramified conditions. All actual usual local Kummer conditions over $M_j$ are thus in the cone.

Here are the required coefficient comparisons, to make explicit why freeness of (2) is sufficient. The full global and listed local cochain complexes of the $R_j$-free Tate module are perfect of amplitude $[0,2]$, as in #84 R3 Section 2 and its proof from Nekovář, *Selmer complexes*, Props. 4.2.9 and 9.7.2. The local-condition source (4) is finite free in degree 1, so the cone is perfect of amplitude $[0,3]$. The same derived coefficient base-change proof of R3 applies: approximate a quotient coefficient ring by successively longer finite free resolutions, use the cohomological-dimension bound two on each full cochain term and the freeness of (4), and pass in every fixed degree. The class of (4) at the lower coefficients is exactly the Kummer line by Section 2. In particular augmentation, mod-$p$ augmentation and dual-number augmentation all give their actual Selmer cones; the last assertion does not use flatness of $R_j\to D$.

Local and global Poitou--Tate duality, with the usual Kummer annihilators, now identifies the degree-2 cohomology of this perfect cone with $X(M_j)=\operatorname{Sel}_{p^\infty}(E/M_j)^\vee$ exactly as in R5 Section 2. For instance at $p$ the discrete local condition dual to (4) is the usual Kummer condition by local Tate duality, and Shapiro identifies both the full and the chosen local groups at every completion. The residual degree-1 and degree-2 groups are $V=\operatorname{Sel}_p(E/\mathbf Q)$ and $V^*$; the residual degree-0 and degree-3 groups vanish by global no-invariants and duality. Minimalization over the local ring $R_j$ therefore yields the square complex
$$
 R_j^{t_d}\xrightarrow{\mathcal D_j}R_j^{t_d}
$$
in degrees 1 and 2. Its cokernel is the actual usual $X(M_j)$; augmentation presents the original ground $X_d$. The first matrix coefficient $\mathcal D_1$ over $D$ is the connecting map of the same usual dual-number extension used in R5. The ground subspaces $U,W$ of its Smith zero columns and dual zero rows are the original ones.

## 4. Only first-layer splitting enters the optimal comparison

Assume first-layer splitting of the fixed old cochain primes and the prescribed first-order forms of R5 Section 3. The actual residual sequence, including all local conditions and endpoint identifications, is now exactly the one used in that section, by (4) and Section 2. In particular its calculation of the connecting map $\mathcal D_1=c B_\chi$ with $c\in\mathbf F_p^\times$ applies: it uses only linear combinations of the degree-$p$ characters, splitting of old primes at that degree and the fixed cochains, not the higher-degree local ring. Its chosen full forms make $\mathcal D_1$ invertible and also make the Smith zero block invertible.

The supersingular upstairs **containment** $\Theta_{d,q}\in\operatorname{Fitt}_{R_j}X(M_j)$ from R5 Section 1 did not impose complete splitting at $p$ or the old primes. In its finite projection the factor $-(\sigma_p+\sigma_p^{-1})$ has residual augmentation $-2$, hence is a unit also when $\sigma_p\ne1$. Its usual-to-signed restriction and the use of the CM integral containment are otherwise unchanged. Write $\Theta_{d,q}=a\det\mathcal D_j$.

Specialize to an order-$p$ character with uniformizer $\varpi=\zeta_p-1$. The augmented constants of $\mathcal D_j$ are zero or divisible by $p$, hence
$$
 \mathcal D_j(\chi)\equiv\varpi\mathcal D_1\pmod{\varpi^2},
 \qquad v_\varpi(\det\mathcal D_j(\chi))=t_d.
$$
The true order-$p$ trace kernel is exactly the one of #52 R36, with all required old primes split at order $p$ by hypothesis and the nondegenerate prescribed obstruction. Its central nonvanishing and relative norm identity in the registered R36 supplement give $v_\varpi(\Theta_{d,q}(\chi))=t_d$, using the actual period-normalized original character value. This is exactly the argument of R5 Section 4. Hence $a(\chi)$ is a unit. Residual character evaluation is residual augmentation of $R_j$, a local ring, so $a$ is a unit. This proves (1).

Place the ground matrix in Smith form and write $\mathcal D_j=D_0+T B(T)$ for $T=g-1$. The determinant modulo $I^{s_d+1}$ is
$$
 T^{s_d}p^{A_d}\det B(0)_{\mathrm{zero\ rows,zero\ columns}} .
$$
This follows from expansion along the last $s_d$ rows, which all contain $T$; all other rows must use their nonzero diagonal constants in the degree-$s_d$ term. Its block determinant is a unit by the prescribed first-order forms. Since $I^{s_d}/I^{s_d+1}$ has exact order $p^j$ as in R3 Section 4, and $\Theta$ differs by a unit, the stated leading valuation follows. For a character of any exact order $p^k$, reduction modulo its uniformizer square gives the same $\mathcal D_1$ up to a nonzero scalar, since $v_{\varpi_k}(p)\ge2$. Thus each character has the claimed minimal valuation $t_d$.

All local and global first-order data, including only the degree-$p$ splitting of the old primes, factor through the fixed cochain field of #84 R7. The joint Frobenius prescription of R4/R5 still supplies a compatible class at one arbitrary high depth; higher radical fields are **not** needed after the class is chosen. Therefore the fixed-field construction of R1 Section 4 now applies to a chosen supersingular curve with finite nonzero usual primary group as well. Its exact depth count lower bound (2), and moment (3), hold with the same proof and $A_p$ equal to the actual finite usual primary length for every admissible fixed study prime of either reduction type.

## 5. Boundary of the new result

Section 2 pays the actual local dual-number comparison at nonsplit first layers as well. To extend the *optimal nonunit* theorem to the entire inert auxiliary progression, one would still need to compare the full connecting-map block with the translated symmetric obstruction matrices for varying old local character values, and force the integral multiplier to be a unit where the required first-order blocks are nondegenerate. The proof above uses first-layer old splitting to invoke the already registered comparison of R5 Section 3 and makes no such additional general assertion.

The new uniform window in R1/R2 supplies actual deep witnesses for fixed finite sets of successful study primes, including finite nonzero primary groups of supersingular reduction. It does not give any new successful study prime, nor any divergent normalized moment of exponent $0<\alpha<1$. The original two targets remain unproved.

**Sources used:** #84 R3 §§2--4, R4, R5 §§1--4 and R7 §1; #52 R36 and its central-nonvanishing/norm supplement, as used there. The local logarithm and integral normal basis/trace proof were given above. No conditional theorem or numerical assumption about the original Sha groups was introduced beyond the fixed-prime finite-primary hypothesis explicitly used only in the moment application.
