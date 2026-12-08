# R1344 — 整 Ohta 模块及两种权一纤维

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-integral-ohta-module-and-its-two-weight-one-fibers.md)。以下保留全部证明正文。

# The integral Ohta module on the four Gaussian branches and its two weight-one fibers

Fix a sufficiently large prime $p$ completely split in $D=\mathbf Q(i,(34/3)^{1/4})$. Put $\mathcal O=\mathbf Z_p$, choose $i\in\mathcal O$, and put $\Lambda=\mathcal O[[X]]$, where weight one has $X=0$ and the principal unit $1+p$ has universal value $1+X$. The four ordinary CM branches and the weight-one representation $\rho$ are those of the [Gaussian dihedral packet](../notes/2026-12-08-four-ordinary-cm-branches-and-a-nonsplit-gaussian-rankin-lattice.md). In a joint residual frame $V=\mathcal O^2$ their positive ordinary directions have the following representatives:
$$
v_1=(1,0),\quad v_2=(0,1),\quad v_3=(i,1),\quad v_4=(-i,1).
$$
On each branch use the ordinary CM induced representation $W_j$ over $\Lambda$, with its two standard integral inducing columns. The indicated positive vector is primitive and lies on a direct summand over $\Lambda$ (use the inducing basis on the corresponding branch). Choose the branch frames reducing to the common frame of $V$. The action on $W_j/XW_j$ is precisely $\rho$. These assertions apply to the dual conventions of Ohta and KLZ used in the packet: on inertia one inducing summand is unramified and the other carries the universal principal cyclotomic character at the weight-one component.

Let $H_{\rm full}$ be the original localized integral ordinary parabolic cohomology at the residual Artin representation. It is the non-Eisenstein summand; the boundary quotient is zero. Project its generic fiber onto the four indicated eigensystems, and let $H$ be its *image* there. In particular no assertion about further irreducible components through other characteristic-zero points over the same residual prime is necessary. Denote by $T\subset\Lambda^4$ the [actual image of the Hecke algebra](../notes/2026-12-08-the-integral-normalization-conductor-of-the-four-gaussian-weight-one-branches.md). Use a single generator $v$ of the full $F^+H_{\rm full}$ over the localized parabolic Hecke algebra. Multiplicity one on the four generic constituents identifies their spaces with $\operatorname{Frac}(\Lambda)W_j$. On each constituent fix the scalar in this identification by sending the image of $v$ to the vector $v_j$ just specified. This is possible generically because positive ordinary cohomology has Hecke rank one and the sequence is exact after generic projection. The following statements include the proof that this generically defined normalization is integral.

## The integral image

Write $\widetilde H=\bigoplus_{j=1}^4 W_j$. Then
$$
 H=\{(h_j)\in\widetilde H:\ \text{there is }M\in\operatorname{End}_{\mathcal O}(V)
                       \text{ with }h_j(0)=M v_j\text{ for all }j\}. \tag{1}
$$
Thus $\widetilde H/H\simeq (\Lambda/X)^4$ and its zeroth Fitting ideal over $\Lambda$ is $(X^4)$. This is a statement for cohomology; the normalization quotient of the Hecke algebra itself has zeroth Fitting ideal $X^3(\delta,X)$, with $\delta$ the difference of the two unramified CM slopes. The cohomology image has no additional elementary divisor depending on $\delta$.

**Proof of integrality on a single component.** Let $L_j$ be the image of $H_{\rm full}$ on the $j$-th generic representation in this normalization. It is a finitely generated $\Lambda$-module. The image of $\Lambda[G_{\mathbf Q,S}]$ on $W_j$ is the full matrix algebra. Indeed $\rho$ modulo $(p,X)$ is absolutely irreducible; using the matrices of $r,c$ in the Gaussian packet also gives all four matrix units directly. Applying Nakayama to the quotient of $M_2(\Lambda)$ by the $\Lambda$-span of the image proves the claim. Matrix units acting on a stable lattice give $L_j=I_j W_j$ for a single fractional ideal $I_j$. It contains $\Lambda$ because $v_j\in L_j$ is primitive. By [KLZ, Theorem 7.2.3(iii)–(v)](https://arxiv.org/pdf/1503.02888) the entire negative quotient is unramified at $p$. Choose an inertia element on which the principal cyclotomic character is $1+p$, with trivial residual finite character. In the ordinary inducing frame its difference from the identity is $X$ times the projection onto the positive summand, up to a unit if inverse reciprocity is used. On the full module its difference takes values in the original $F^+H_{\rm full}$. The latter projects to $\Lambda v_j$ on this branch. Consequently
$$
 \Lambda\subset I_j\subset X^{-1}\Lambda. \tag{2}
$$

The height-one localization at $(X)$ needs a separate argument. Complete this localization, with coefficient field $\mathbf Q_p$, and select the factor of the finite Hecke algebra at the characteristic-zero Artin point. Completion and projection to this local factor preserve the Ohta exact sequence. Theorem A and the cohomology description in [Betina–Maksoud–Pozzi, §§4.4, 7–8](https://research-information.bris.ac.uk/files/485164908/exotic_v33.pdf) give exactly the four smooth constituents through this point; their hypotheses (sl) and (reg) hold for the simultaneous CM/RM case here. The completed original cohomology on this factor is torsion-free over $R=\mathbf Q_p[[X]]$, hence embeds in the four generic representations, and is the completed weight-$(X)$ localization of the corresponding image. Its positive part is $T_R v$ and its quotient is $R$-torsion-free by KLZ Theorem 7.2.3(i),(ii). In particular $T_R v$ is $X$-saturated in this completed module. The completed Hecke algebra on the factor, by the four-branch conductor and $\delta\ne0$, is
$$
 T_R=\{(f_j)\in R^4:f_1(0)=f_2(0)=f_3(0)=f_4(0)\}.
$$
Write $e_j$ for the $j$-th coordinate idempotent. We have $X e_j\in T_R$ but $e_j\notin T_R$. If $I_j R=X^{-1}R$, take an actual vector in the completed module projecting to $X^{-1}v_j$. Multiplication by the Hecke element $Xe_j$ realizes $e_jv$ in the module. Its multiple $Xe_jv$ already belongs to $T_Rv$. Saturation now gives $e_jv\in T_Rv$, which would give $e_j\in T_R$ by generic injectivity. This contradiction, together with (2), proves $I_jR=R$. In particular the image of the *original* generator is nonzero modulo $X$ in the true branch lattice after inverting $p$. This conclusion did not assume that a generator of a saturated branch ordinary line was already the image of the original one. Finally $I_j\subset X^{-1}\Lambda$ and integrality at $(X)$ show $I_j\subset\Lambda$: for $h=f/X\in I_j$, $f(0)$ is zero in $\mathbf Q_p$ and so in $\mathcal O$. Now (2) gives $I_j=\Lambda$.

**Integral gluing.** Reduction of the orbit of $v$ modulo $(p,X)$ contains the tuples $(Mv_j)_j$ for all $M\in M_2(\mathbf F_p)$. Projection to either the pair $(1,2)$ or the pair $(3,4)$ maps this space isomorphically onto $(\mathbf F_p^2)^2$ since the two indicated columns are independent. Nakayama gives surjectivity of the image of $H$ onto each pair of full integral modules. By the computation of the ring $T$, both $(X,-X,0,0)$ and $(0,0,X,-X)$ belong to $T$ integrally. Apply these two elements to the lifts for each pair. This proves
$$
 X\widetilde H\subset H\subset\widetilde H. \tag{3}
$$
At $X=0$ the image modulo $X\widetilde H$ contains the integral submodule $S=\{(Mv_j)_j:M\in M_2(\mathcal O)\}$ by the group algebra of $\rho$. This submodule is saturated: projection onto the first two columns is an isomorphism onto $V^2$. After tensoring with $\mathbf Q_p$ the joint specialization maps factor through the maximal Hecke-ideal fiber of the actual module at the Artin point; the Hecke action on all four specialized constituents is the common character. This fiber has dimension four, by BMP Theorem 8.1 and §8.2 (equivalently the identification with $\rho^{\oplus2}$ there). Thus the joint image after tensoring is exactly $S\otimes\mathbf Q_p$. Saturation and (3) prove (1). No claim of flatness of a maximal-ideal fiber over the residual residue field was used.

## Weight-only and full Hecke specialization

Write the integral difference map $d:\widetilde H\to V^2$, with target killed by $X$, as
$$
 d(h)=(h_3(0)-i h_1(0)-h_2(0),\quad h_4(0)+i h_1(0)-h_2(0)).
 \tag{4}
$$
Equation (1) means $0\to H\to\widetilde H\to V^2\to0$ is exact as a sequence of $\Lambda[G_{\mathbf Q,S}]$-modules. In particular $H$ is free as a $\Lambda$-module of rank eight: a constant integral change of the four coordinate columns identifies it as a $\Lambda$-module with $\Lambda^4\oplus X\Lambda^4$. Tensoring this short exact sequence with $\Lambda/X$ gives
$$
 0\longrightarrow V^2\longrightarrow H/XH\longrightarrow S\longrightarrow0. \tag{5}
$$
The left term is $\operatorname{Tor}_1^\Lambda(V^2,\Lambda/X)$, equivalently $X\widetilde H/XH$. Both extremes are $\rho^{\oplus2}$ over $\mathcal O$. This proves that the weight-only fiber has rank eight. It keeps the first-order normal differences. We do not assert that (5) splits as a Galois module. In contrast, for the common character's augmentation ideal $\mathfrak p$ in the *image ring* $T$, one has $\mathfrak p H=X\widetilde H$. The inclusion from left to right follows from the zero constant terms, and the two anti-diagonal Hecke elements used in (3) give the converse. Thus $H/\mathfrak pH=S$ has rank four over $\mathcal O$. After inverting $p$ this gives the maximal Hecke-ideal fiber in BMP §8.2. Applying the extra maximal-ideal relations inside $H/XH$ kills its left term in (5).

## Patching continuous global cohomology

Let $C=\mathbf Z_p(1)$ with any common finite twist appearing in the chosen KLZ convention, or omit the common twist. Tensor (4) with the fixed rank-two Tate lattice of $A:y^2=x^3-102x$ and apply the same common twist throughout. Denote the resulting target $Q=(T_p A\otimes V\otimes C)^2$. For the original untwisted Rankin convention $Q$ splits rationally into copies of $V_B\oplus V_E$ as in the Gaussian packet; in particular $H^0(G_{\mathbf Q,S},Q)=0$. The same assertion holds for its Tate twists since the corresponding de Rham characters of $A$ are not algebraic powers of the cyclotomic character on both embeddings. The long exact sequence gives a natural isomorphism
$$
 H^1(G_{\mathbf Q,S},T_p A\otimes H\otimes C)
 \ \simeq\
 \ker\!\left(\bigoplus_j H^1(G_{\mathbf Q,S},T_p A\otimes W_j\otimes C)
   \xrightarrow {\,d_*\,}H^1(G_{\mathbf Q,S},Q)\right). \tag{6}
$$
The sequence of coefficient modules is continuously split over $\mathbf Z_p$ as topological modules (lift the two constant differences to the last two branches), which is enough to form the continuous-cohomology long exact sequence. Formula (6) keeps possible $H^2$ at the right endpoint of the continuation of this exact sequence. In the category of complexes the full assertion is that the cohomology complex for $T_pA\otimes H\otimes C$ is the homotopy fiber of the branch map to the complex for $Q$. A local Greenberg condition can be carried through this argument when its defining local coefficient complex satisfies the corresponding short exact sequence; for example use the *fixed ordinary summand of $A$* tensored through (4). The same statement for an independently selected Bloch–Kato condition at an arbitrary specialization does not follow from (6). Nor does (6) assert surjectivity from the integral cohomology of additional residual Hecke components onto this four-branch image. The original KLZ class, by functoriality, has its image in the left side of (6).

This computes the lattice containing the genuine weighted Rankin classes and its first derived weight fiber. The neighboring nonzero [Teichmüller unit specializations](../notes/2026-12-08-the-two-teichmueller-unit-specializations-on-the-original-gaussian-rankin-families.md) and the image lattice are compatible. To obtain the desired primary finiteness at infinitely many primes, one still needs control of the divisibility of the particular original class in this lattice, or an independent computation of the native elliptic component at weight one.
