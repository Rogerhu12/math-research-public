# R2189 — An integral first-character bound in every bounded mixed unipotent path level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-integral-first-character-bound-in-every-bounded-mixed-unipotent-path-level.md)。以下保留全部证明正文。

# An integral first-character bound in every bounded mixed unipotent path level

Fix $E=E_{225}$ and $B=K=\mathbf Q(\sqrt{-3})$, and a sufficiently large ordinary $p$. Write $V_i$ for either rational $p$-adic CM line of $V_pE$, $T_i$ for its lattice and $\psi_i$ for its **full** $p$-adic character. Put
$$
 C=B(E_{\rm tors}),\qquad C'=C\big(p^{-\infty}E(\mathbf Q)\big).
$$
These fields are Galois over $B$ and $C/B$ is abelian. We take *all* positive integers $N$ prime to $p$, with no exclusion at the old primes and no bound on $N$. In particular the levels can contain the entire fixed old twisting field of [R2184](../notes/2026-12-11-a-single-adelic-path-field-unrestricted-ray-towers-and-mixed-torsion-puncture-covers.md). On $Y_N=E\setminus E[N]$ take a rational tangent at the origin and every rational marked point belonging to $Y_N$. All statements are unchanged for subfamilies of these points. The same upper bound applies to another rational curve with full CM over $B$ and the two independent ordinary inertia factors; we use $E_{225}$ for the comparison with the original missing corank.

Give the two genus-one generators of the rational $p$-adic unipotent fundamental group weight one and the puncture loops weight two. Let $\Omega_k$ be the compositum with $C'$ of the fields of the **whole path groupoid through weight $k$** on the above objects, at all the indicated mixed levels. Thus it includes the actual tangent action, the displacement of each path from the tangent to a mark, and hence every path between the objects. Put $Q_k=\operatorname{Gal}(\Omega_k/C')$.

**Theorem.** For $k\ge1$, every continuous $G_B$-equivariant additive homomorphism
$$
                Q_k\ \longrightarrow\ T_i/p^nT_i
$$
has image killed by $p^{e_p(k)}$, where
$$
        M=\left\lfloor\frac{k-1}{p-1}\right\rfloor,\qquad
                       e_p(k)=M+v_p(M!).
$$
Equivariance means conjugation on the source and the original $\psi_i$-action on the target. Every such homomorphism to $V_i$ is zero. If only the tangent actions, including their outer quotients, are retained, one can instead use $M=\max(0,\lfloor(k-2)/(p-1)\rfloor)$. These bounds hold on the *single compositum over all* the indicated levels and rational points, without a condition of independence on the points.

In particular a normalized relative CM homomorphism of exact order $p^n$ cannot be detected until $k\ge1+(p-1)M_n$, where $M_n$ is the least $M\ge0$ with $M+v_p(M!)\ge n$. Since $v_p(M!)\le M/(p-1)$, this implies
$$
                         k\ \ge\ 1+\frac{(p-1)^2}{p}\,n.               \tag{1}
$$
All the actual finite geometric $p$-quotients of nilpotence class $\le c$ on these curves and their corresponding path quotients are included at weight $2c$. Thus (1) also gives a lower bound on the geometric class necessary to detect such a class at precision $p^n$. In particular no new first-character quotient of even order $p$ is detected through weight $p-1$.

For completeness, if *all* $N$ with $v_p(N)\le b$ are admitted for fixed $b\ge1$, the same rational vanishing holds, and a valid integral exponent bound for the full groupoid is
$$
                    (k-1)b+v_p((k-1)!) .
$$
Thus no fixed finite torsion level, even one divisible by $p$, supplies a nonzero exact first-character map at any fixed unipotent truncation beyond the ordinary point field.

## Surface Lie algebra and the first outer derivation

Let $H=V_pE$ and $\Sigma=E[N]$. Write $D=\Sigma$ for its finite translation group acting on $Y_N$. With the positive weight convention the graded Lie algebra of the geometric rational unipotent group has degree-one part $H$. Degree two is spanned by the peripheral classes $z_T$ for $T\in\Sigma$, with
$$
                         \sum_{T\in\Sigma}z_T=-[x,y]
$$
for a symplectic basis $x,y$ of $H$. The orientation choices can be made simultaneously. This follows from the topological presentation of a torus with $|\Sigma|$ punctures, whose single relation is the product of the handle commutator and the peripheral loops. Eliminating one peripheral generator makes the group free. On taking its unipotent Lie algebra the other peripheral logarithms are independent generators of weight two, and the eliminated one has initial form as displayed. The usual free Lie algebra then gives the described degree-two space, including $[x,y]\ne0$. The weight filtration is intrinsic: the peripheral loops have weight two, and modulo their normal closure and commutators the quotient is the filled genus-one homology. The surface comparison is compatible with the geometric pro-$p$ group and its rational unipotent completion. Translation acts identically on $H$, and permutes the $z_T$ simply transitively. In particular the fixed part of degree two is the line spanned by $[x,y]$.

For an element of $G_C$ the geometric action is trivial on the graded Lie algebra: it fixes all the torsion labels and the two Tate-module lines, and the cyclotomic orientation is trivial. Its first possible infinitesimal outer action is therefore represented by a degree-one derivation $\delta$, modulo the inner derivations $\operatorname{ad}H$. It is tangential at each marked puncture, so $\delta(z_T)=[v_T,z_T]$ for some $v_T\in H$. Its outer class is fixed by $D$ since all translations of this punctured curve are defined over $C$. Taking a rational average over $D$ gives an exactly $D$-equivariant representative, still tangential. The values $\delta(H)$ now belong to the invariant degree-two line. Since
$$
                 H\ \simeq\operatorname{Hom}(H,\bigwedge^2 H),
                  \qquad v\mapsto \big(h\mapsto[v,h]\big),
$$
subtract an inner derivation with $D$-invariant inducing vector to arrange $\delta(H)=0$. By translation the tangential expressions can be taken with the same vector $v$ for all $T$. Apply $\delta$ to the displayed surface relation. It gives $[v,[x,y]]=0$. In the freely generated Lie subalgebra on $x,y$ the two degree-three brackets $[x,[x,y]]$ and $[y,[x,y]]$ are independent. Hence $v=0$. The outer first derivation vanishes.

For the actual tangent section at $O$, the remaining possible first derivation is inner, $\operatorname{ad}w$ for $w\in H$. That section sends the chosen peripheral loop at $O$ to its cyclotomic power and fixes it over $C$. Thus $[w,z_O]=0$ in degree three. If there is just one puncture, use $z_O=-[x,y]$ and the preceding calculation. Otherwise choose $O$ as one of the free weight-two peripheral generators, eliminating a different puncture in the surface presentation. Its brackets with the two independent elements of $H$ are independent. This proves $w=0$. The tangent automorphism starts at shift at least two. For the one-puncture filtration and peripheral normalization see also [Ishii, §§2–3](https://arxiv.org/pdf/2312.04196). The argument uses the full action and then projects to a finite weight, so it applies even when a truncated algebra by itself has lost its degree-three relation.

A path from the tangent to a rational mark has displacement in the geometric unipotent group. Its weight-one projection is exactly the ordinary Kummer displacement of the mark, by filling the holes and transporting the origin lift in the multiplication covers of $E$. Therefore on $G_{C'}$ every such displacement starts at weight two, simultaneously for every rational mark and every $N$. The argument also covers rational torsion marks outside the deleted set. Changes of reference paths conjugate the descriptions and do not affect the weight bounds.

## Scalar action and the integral bound

At the two places over a sufficiently large ordinary $p$, local inertia on the CM representation realizes the two independent copies of $\mathbf Z_p^\times$ on the two lines. The other line is unramified at the given place. This follows from the ordinary CM formal group or from the two local CM reciprocity characters. Good reduction at $p$ makes each inertia act trivially on all prime-to-$p$ torsion. Choose one inertia element at each place so that their product $\sigma\in G_B$ acts on $T_pE$ as the scalar $a$, where $a$ is a topological generator of $\mathbf Z_p^\times$ with $v_p(a^{p-1}-1)=1$. It fixes *all* of the prime-to-$p$ puncture labels in every $Y_N$ under consideration. Hence on the weight-$j$ graded geometric Lie algebra it acts as $a^j$, since the two handle classes have scalar $a$ and each oriented peripheral has scalar $\det(aI)=a^2$. We do not require it to fix $C'$ pointwise. It normalizes $G_{C'}$, as required for conjugation equivariance.

Filter the compact image $Q_k$ by requiring tangent automorphisms to raise generator weights by at least $j$ beyond the identity, and path displacements to have weight at least $j$. This gives normal subgroups $Q_{\ge j}$. The preceding section shows $Q_k=Q_{\ge2}$. For a finite set of coordinates the quotient $Q_{\ge j}/Q_{\ge j+1}$ embeds additively in a direct sum of homogeneous degree-$j$ derivation spaces and geometric weight-$j$ spaces. Indeed the initial displacement on each Lie generator is linearized by composition, as are the initial path displacements; applying a shift-$j$ automorphism to a path of positive weight makes no difference in degree $j$. For all the coordinates together the embedding is in the product of these spaces. The filtration has the same finite length uniformly in the number of coordinates. In particular this step does not exchange tensoring with $\mathbf Q_p$ and taking an infinite product.

Conjugation by $\sigma$ on every one of these associated additive groups is multiplication by $a^j$: for derivations subtract the source weight from the target weight, and for paths use their own weight. The extra conjugation and changes of paths under $\sigma$ only affect higher weights, as their geometric parameters have weight at least one. The filtered groups are compact pro-$p$ groups inside the product of rational unipotent groups (including their positive automorphism groups). Consequently their closed additive sections are $\mathbf Z_p$-modules, and this scalar action has its usual integral meaning. There are no nonzero layers beyond $j=k$ for paths or $j=k-1$ for tangent automorphisms.

Let $f:Q_k\to T_i/p^nT_i$ be as in the theorem. For $h\in Q_{\ge j}$ its conjugate by $\sigma$ agrees with the $a^j$-power of $h$ modulo $Q_{\ge j+1}$. Equivariance thus gives
$$
                  (a^j-a)\,f(Q_{\ge j})\subseteq f(Q_{\ge j+1}).
$$
Multiplying these inclusions for $2\le j\le k$ annihilates the whole image. For $n'>0$,
$$
 v_p(a^{n'}-1)=
 \begin{cases}
 0 & (p-1)\nmid n',\\
 1+v_p\!\left(n'/(p-1)\right) & (p-1)\mid n'.
 \end{cases}
$$
The sum of the valuations of the factors is exactly $M+v_p(M!)$. This also proves rational vanishing since none of the factors is zero. With $v_p(N)\le b$, choose the same type of product of local inertia elements but with scalar $a=1+p^b$. It fixes the bounded $p$-power part of all labels too. Now $v_p(a^{j-1}-1)=b+v_p(j-1)$, giving the second bound.

For the assertion about genuine geometric nilpotent quotients, the free pro-$p$ group on the handle and the independent puncture generators modulo its $(c+1)$st closed lower central subgroup embeds into its rational $p$-adic nilpotent completion of class $c$. One can see this by collecting successively in Hall basic commutators of length at most $c$ with $\mathbf Z_p$ exponents. In the rational free nilpotent group the same commutators have independent leading terms in each lower central degree. Their ordered $\mathbf Z_p$-products give the compact completion of the discrete free nilpotent group, hence the pro-$p$ quotient just described. Every Lie word of ordinary length $\le c$ has weight at most $2c$. Identity on the weight-$2c$ based action thus implies identity on this integral class-$c$ quotient and on the corresponding displacement torsors, first for the rational ordinary-length quotient and then by the embedding for its compact subgroup. This uses the based action, so no issue about a rational inner automorphism of an integral lattice arises. All stable finite geometric $p$-group covers of class $\le c$ and their based path actions factor through these data.

## Comparison with the actual missing usual directions

Over $B=K$ take the two rational independent points of $E_{225}$ spanning a finite-index subgroup of its rational free part. They are also independent over $\mathcal O_K$: conjugating any CM relation and subtracting separates the two rational coefficient rows. The standard quadratic conjugation decomposition and CM isogeny identify the $K$-Mordell–Weil space with their $K$-span, since $E(K)\otimes\mathbf Q$ is generated by the rational points and their $\sqrt{-3}$-multiples. Indeed complex conjugation has the rational points as its plus space and multiplication by $\sqrt{-3}$ interchanges its two eigenspaces. Thus the original usual positive corank yields a class in $H^1(B,V_i)$ outside the span of their two Kummer classes, by the [ordinary CM decomposition used in R2139](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md).

Restriction from $H^1(B,V_i)$ to $G_C$ is injective. Its kernel comes from the abelian group $\operatorname{Gal}(C/B)$, whose first cohomology with this nontrivial character vanishes by the usual central-element argument over $\mathbf Q_p$. Over $G_C$ the restrictions are additive and the classical point field $C'/C$ has Galois group embedded in two copies of $T_pE$, by division of the rational generators. One can use actual generators of the free Mordell–Weil group here, including all rational torsion divisions in $C$. Conjugation on the image is the ordinary Tate action. After tensoring with $\mathbf Q_p$ its $\psi_i$-multiplicity is at most two, and the two independent Kummer classes already give that many independent functionals by injectivity of restriction. Therefore precisely their rational span is killed on $G_{C'}$. A class outside it gives a nonzero continuous homomorphism $G_{C'}\to V_i$, equivariant for $G_B$.

Its compact nonzero image is a lattice in the one-dimensional line. Normalize that image to $T_i$ and reduce modulo $p^n$ to get exact order $p^n$, for every $n$. This normalization is on the fixed relative field; no claim about a uniformly primitive integral global representative across different primes is needed. If the relative class were detected in $\Omega_k$ it would factor through $Q_k$, so (1) is necessary. Its rational class cannot be detected at *any* finite uniform weight, no matter how many prime-to-$p$ mixed levels are used simultaneously. A sufficient route to the original goal is now to prove that, at infinitely many ordinary $p$, all original strict first-character classes beyond the point field admit a detector at a finite uniform rational weight, or at every precision $p^n$ with weights violating (1) for at least one $n$ per normalized class. No such upper bound on the degree of an actual detector is proved here. A homomorphism out of an inverse limit need not factor through a single finite uniform weight merely because all its finite reductions are detected.
