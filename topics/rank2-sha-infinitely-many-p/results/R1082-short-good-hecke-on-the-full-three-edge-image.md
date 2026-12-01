# Linear-length good Hecke correspondences on the full residual image of the three-edge operator

**已证明。** 对充分大的研究素数 $p$，存在与 $p$ 无关的常数 $C$，原算子 $eS$ 在完整 $J_0(32p^3)[p]$ 上可由 $\sum_{(n,2p)=1,\ n\le Cp} c_nT_nS$ 实现。证明保留四维旗标系数中权二与权四的整胶，通过同一 $32p$ 层上的三次模微分消去整格中唯一的分母 $p$。所得尚存的拟模项在无穷尖点分量上是一个真正的 $p$ 次幂。下面的界适用于整个好 Hecke 代数在这个系数系统上的作用。它只给模 $p$ 的算子比较；高度的垂直项与无穷项仍须计算。

Write $X=X_0(32)$, $J=J_0(32p^3)$, and retain the full scalar correspondence $S$ of [the divided graph on the three-edge Jacobian](R1082-the-divided-weight-four-graph-on-the-three-edge-jacobian.md). Let $e$ be the original integral good Hecke primary projector. All Hecke operators indexed by an integer prime to $2p$ include the usual nonprimitive summands. We use this convention both on the scalar permutation sheaf and on the two modular-form systems below.

### The integral four-dimensional coefficient lattice

Let $I$ stabilize the middle oriented edge and let $K_3$ stabilize both continuations. In the two true affine extension coordinates the kernel of $\bar S$ as a matrix of weights has entries $(i-u)(j-v)$ in row $(i,j)$ and column $(u,v)$. Its image as a coefficient map is exactly
$$
 W=\langle 1,i,j,ij\rangle_{\mathbf F_p}\ \subset\
                         \operatorname{Map}(I/K_3,\mathbf F_p).
$$
Four columns with $(u,v)\in\{0,1\}^2$ already span. For the integral lift take
$$
 L=\left\{\begin{pmatrix}a&b\\pc&-a\end{pmatrix}:a,b,c\in\mathbf Z_p\right\},
 \qquad P=L\oplus\mathbf Z_p,\qquad
 B=\{(U,d)\in P:a\equiv d\bmod p\}.
$$
The action on $L$ is conjugation, including the full determinant normalization. The first diagonal entry of $g_{ij}^{-1}Ug_{ij}$, for $g_{ij}=\left(\begin{smallmatrix}1&i\\pj&1\end{smallmatrix}\right)$, equals $a+p(jb-ic+2ija)\bmod p^2$. Its value at the reference path is invariant modulo $p^2$ under $K_3$, by the computation in the linked divided-graph result. Thus evaluation at every flag, minus $d$, followed by division by $p$, gives an $I$-equivariant isomorphism
$$
 B/pB\longrightarrow W,\qquad
        (U,d)\longmapsto (a-d)/p+jb-ic+2ija .
$$
Indeed $a,b,c,(a-d)/p$ are independent integral coordinates. This retains the upper triangular actions and the common constant.

Put $\Gamma=\Gamma_0(32p)/\{\pm1\}$. It is a torsion-free noncompact modular-curve group, hence a finitely generated free group. For a coefficient $D$ write $H_D=H^1(\Gamma,D)$. We have
$$
 pH_P\subset H_B\subset H_P,\qquad H_B/p=H^1(\Gamma,W),
$$
and all displayed integral cohomology modules are free of finite rank. Here are the lattice details. The quotient $P/B$ is the trivial $\mathbf F_p$ via $a-d$, and the scalar summand surjects on its invariants. The cohomology sequence gives $H_B\hookrightarrow H_P$ with cokernel killed by $p$. The mod-$p$ invariants of $L$ vanish. The upper and lower unipotents force $a=0$; diagonal square ratios then force $b=c=0$. The necessary mod-$p^2$ local elements lift by the surjectivity of $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/32p^2)$ with the given $32$ condition. Thus the multiplication-by-$p$ sequence makes $H_L$ torsion-free. The same assertion for the trivial lattice is immediate. Alternatively the only invariants in $W$ are its constants by the two independent translations, and they lift to $(0,-p)$. Finally $H^2(\Gamma,B)=0$ gives the asserted reduction. Shapiro for the three-edge cover factors $\bar S$ on open cohomology through this actual $H_B/p$. The inclusion of proper scalar $H^1$ into open scalar $H^1$ with finite coefficients is injective by localization at the cusps. The same conclusion on $J[p]$ follows by the usual comparison and Tate twist. All maps commute with prime-to-$2p$ Hecke correspondences.

### Integral Hecke coefficients on the two rational constituents

On $H_P\otimes\mathbf Q_p$ the good operators are the ordinary weight-two $T_n$ and the weight-four $n^{-1}T_n$, respectively. Conjugation is $\operatorname{Sym}^2\otimes\det^{-1}$ in dimension two. The normalized operators on both constituents and on $H_B$ obey the same good recurrence with scalar $\ell$ in the prime-power recursion. Their full good algebra over $\mathbf F_p$ is consequently additively spanned by individual good $T_n$.

Take any $\mathbf F_p$-linear functional on $\operatorname{End}(H_B/p)$ and lift it to an integral linear functional $\ell$ on $\operatorname{End}(H_B)$. For integral pure-block endomorphisms $(A_2,A_4)$ of $H_P$ the functional $\ell(p(A_2,A_4))$ is integral by the two inclusions above. Its restrictions give integral functionals $\ell_2,\ell_4$ on the two blocks. There exist modular forms $f,g$ of weights $2,4$ respectively at $\Gamma_0(32p)$, with $p$-integral Fourier coefficients of all positive indices, such that for every good $n$
$$
                       n f_n+g_n=pn\,\ell(T_n|H_B).
 \tag{1}
$$
For detail, first use the ordinary, unnormalized classical $T_n$ on the respective cohomology lattices and form the coefficients $\ell_k(T_n^{(k)})$. All positive indices are integral. In weight four at $p$ the classical transport is conjugation times the determinant. Integral double-coset representatives at this level and their adjugates have lower-left entry divisible by $p$, and $U\mapsto gU\operatorname{adj}(g)$ preserves the displayed $L$ (with the reverse convention use $\operatorname{adj}(g)Ug$). This applies also to the usual powers of $U_p$. At $2$ the determinant is a $p$-unit. Scalar good divisor factors in the double-coset sums are integral. The rational cohomological Hecke action is the one on the full modular forms together with the conjugate cusp forms by Eichler–Shimura. In trivial nebentypus the latter have the same full Hecke annihilator as the cusp forms, by conjugating Fourier coefficients. Consequently the functionals factor through the usual Hecke algebra of modular forms. Over characteristic zero its dual is the modular forms via $a_1(T_n f)=a_n(f)$: these positive coefficients separate forms and span the full dual, and an operator annihilated against all forms by $a_1$ is zero by commuting with all $T_n$. This also works on the Eisenstein space. One can use Hida, *Elementary theory of L-functions and Eisenstein series*, Chapter 6, or the Hecke-equivariant general Eichler–Shimura construction of [Sahu, *Eichler–Shimura theory for general congruence subgroups*, v1, Theorem 1.1 and (1.2)](https://arxiv.org/html/2410.20385v1#S1). This argument introduces no inverse congruence ideal. Equation (1) follows by restriction to the good normalized operators. Apply the odd-index projector $(f(z)-f(z+1/2))/2$ and similarly to $g$. Translation by $1/2$ normalizes this level since $4\mid32p$. This preserves (1), kills the constant terms and all even indices, and makes the entire two power series integral.

### Removing the common denominator at the same level

Write $\Theta=q\,d/dq$, $E=E_2(pz)$ with $E_2=1-24\sum_{n\ge1}\sigma_1(n)q^n$, and $W_0=\Theta f+g$. The series
$$
                   U=\Theta^2 W_0/p
$$
is integral, by (1) away from $p$ and by its two factors $n$ at multiples of $p$. In reduction it has only good indices and $\bar U_n=n^3\bar\ell(T_n)$ there. Define a modular derivative at this same level by
$$
                D_k f=\Theta f-\frac{kp}{12}E f .
$$
It is the ordinary Serre derivative plus $k(E_2(z)-pE_2(pz))f/12$, a holomorphic modular form of weight $k+2$. The true modular forms
$$
        h=\frac{D_6D_4(D_2f+g)}p,\qquad b=D_4D_2 f
$$
have weights eight and six, respectively, and are $q$-integral. In fact $D_k\equiv\Theta\bmod p$, and $\Theta^2W_0\equiv0$. Also $\Theta W_0\equiv0$ at every index and $\Theta E\equiv0$. Expansion modulo $p^2$ gives
$$
 D_6D_4(D_2f+g)\equiv \Theta^2 W_0-\tfrac p6 E\,\Theta^2 f\pmod{p^2},
 \qquad
                    \bar U=\bar h+\tfrac16\bar E\,\bar b .
 \tag{2}
$$
For example, the terms from the outer two operators involving the uncorrected $W_0$ have factors $p\Theta E$ or $p\Theta W_0$. Thus the anomalous term in (2) has its precise integral factor.

### A linear bound on vanishing at the original cusp

For every sufficiently large $p$ we prove $\bar U=0$ or $\operatorname{ord}_\infty\bar U\le Cp$ with absolute $C$. If $\bar b=0$ use the usual Sturm bound in weight eight. If $\bar h=0$ the same bound in weight six suffices since $E$ has unit constant term. Otherwise $\operatorname{ord}_\infty\bar b\le24(p+1)$ by the classical general-level Sturm bound, using $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(32p)]=48(p+1)$.

Take the fixed normalized $f_0=\eta(4z)^2\eta(8z)^2$ of weight two on $X$, with $\operatorname{ord}_\infty f_0=1$. The rational function $r=h/(b f_0)$ on $X_0(32p)$ has degree at most $32(p+1)$ by the weight-eight valence formula. Its reduction $r_\infty$ at the irreducible special-fiber component of the Tate cusp is a rational function on $X_{\mathbf F_p}$ with the same reduced Laurent expansion there and degree at most $32(p+1)$. Indeed the Deligne–Rapoport two-component model has that component identified by forgetting the canonical multiplicative subgroup, with unchanged $q$. In the completed local ring of the smooth Tate cusp, the numerator and denominator are $p$-integral sections with nonzero reductions, so their common-function valuation along this component is zero. The residual map on the component has degree at most the generic degree: resolve the rational map to $\mathbf P^1$ on a regular proper model and intersect the total special fiber with the pullback of $\mathcal O(1)$. The generic degree equals the sum of the component mapping degrees with their positive fiber multiplicities. Constant restrictions contribute zero. This argument also covers poles or vertical scalings at the other component. For the model see Jordan–Ribet–Scholl, [*Modular curves and Néron models of generalized Jacobians*, §2.2, Theorem 2.3 and its proof](https://www.cambridge.org/core/journals/compositio-mathematica/article/modular-curves-and-neron-models-of-generalized-jacobians/60031C6B9CE3CA2E79A834EB241978CF).

Let $A$ be the Hasse invariant on $X_{\mathbf F_p}$ with Tate $q$-expansion $1$. The weight-zero rational function
$$
                 R=A^2 r_\infty/f_0^{p-1}
$$
has degree at most $32(p+1)+8(p-1)\le41p$ for $p\ge 29$. At the Tate cusp its Laurent expansion is $\bar h/(\bar b f_0^p)$. The second term of $\bar U/(\bar b f_0^p)$ in (2) is the $p$th power $(E_2/(6f_0))^p$. If $\operatorname{ord}_\infty\bar U>112p$ then the expansion of $dR$ has order at least $\operatorname{ord}_\infty\bar U-24(p+1)-p-1>82p$ for large $p$. A nonzero differential on the smooth genus-one curve $X$ has equal degrees of zeros and poles, and the pole degree of $dR$ is at most twice the pole degree of $R$. Hence $dR=0$. Since the base is perfect this gives $R=R_0^p$ in $\mathbf F_p(X)$ with $\deg R_0\le41$, including the constant case. It follows in the formal parameter $q$ that
$$
                 \bar U/\bar b=(f_0 R_0+E_2/6)^p .       \tag{3}
$$

The right side has a uniform finite jet bound *before* raising to $p$. For each rational function $R_0$ of degree at most 41, Riemann–Roch gives $R_0=A_0/B_0$ with $A_0,B_0$ in $H^0(X,\mathcal O(43\,\infty))$, $B_0\ne0$. Indeed choose a nonzero section vanishing on its entire pole divisor. Fix a rational characteristic-zero basis $s_i$ of this space; after excluding finitely many primes it is an integral basis specializing to a basis in characteristic $p$, by cohomology and base change, and has integral Laurent coefficients at the smooth rational cusp after the same localization. The doubled collection of Laurent series $f_0s_i,E_2s_i/6$ is linearly independent over $\mathbf Q$. A relation with nonzero second half would represent $E_2/f_0$ as a modular function of level 32, contradicting the nonzero quasimodular transformation term under $\left(\begin{smallmatrix}1&0\\32&1\end{smallmatrix}\right)$. A relation with zero second half contradicts the choice of basis. Multiplying by $q^{43}$ and choosing a fixed nonzero finite coefficient minor shows that this independence, detected within finitely many fixed coefficients, persists for every sufficiently large $p$. In particular $f_0R_0+E_2/6$ has order bounded above by a fixed integer $J_0$ in every such characteristic. Division by $B_0$ adds at most 43 to the order bound. Equation (3) now gives $\operatorname{ord}\bar U\le 24(p+1)+pJ_0$. Taking a single $C>\max(112,J_0+26)$ proves the assertion.

### Result for the proper geometric correspondence

Apply the bound to every functional $\bar\ell$ on the full integral reduction $H_B/p$. If it vanishes on good $T_n$ through $Cp$, it vanishes on all good $T_n$, by (1)–(3). Finite-dimensional duality gives the short additive span of the whole good algebra on this module. In the common finite-dimensional Hecke algebra acting on it and on the three-edge scalar cohomology, choose the primary idempotent for the original residue system. Restrict this element to $H_B/p$ and express that restriction as a linear combination of the indicated short good operators. Factoring $\bar S$ through this module gives the genuine equality
$$
                 eS=\sum_{\substack{n\le Cp\\(n,2p)=1}}c_n T_n S
                    \quad\text{on }J[p],\qquad c_n\in\mathbf F_p .
$$
The same equality holds on the arithmetic mod-$p$ cohomology of this actual Tate module. It applies to the original Kummer readings with their complete tame and Picard labels.

The good correspondences here have degree parameter $O(p)$ and the assertion is on $J[p]$. A characteristic-zero height calculation can still contain vertical and archimedean terms. Also $S$ itself changes the two extreme flags of a maximal horizontal path. Its nonzero geometric terms can have endomorphism order of conductor $p$. In an application of the [short Hecke separation of maximal CM packets](R1082-short-hecke-separation-of-the-two-horizontal-cm-packets.md), this change must be included in the commutator bound. The short expansion by itself does not evaluate the original genus sum or prove the required infinitude.
