# R1082：完整双腿张量的紧支撑算术提升与共同Frobenius响应

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原整双腿的算术提升与全cochain共同响应已证明；主目标未完成。** 两个单腿不各自固定时，整体不变张量仍有唯一Hc²提升，并沿实际有限图回原杯积。原CM投影的全谱替换、ordinary图的compact代表以及最终非零仍须分别支付。

Use the two physical $q$-frame correspondences, balanced sheaf and diagonal cycle of R1082. Work over $F_0=\mathbf Q(\mu_q)$ on the specified Weil component and over a finite coefficient field $k$ of characteristic $p$, $p\nmid 389qd$. The Fourier factors on the group of order $q$ are scalars in $k$ after extension. Fix either additive-coordinate pair $(n,-n)$ occurring there. Tate lines below carry the original trace and balanced coefficient map. This argument concerns the geometric and Galois operations on the complete coefficient modules. It does not require the two theta Hecke idempotents.

## The arithmetic degree-two class

Let $Y_i$ be the actual smooth affine modular curves of the three legs, with their indicated lisse coefficient sheaves. Multiple Weil components cause no change, as every component is affine and nonproper. Work with the full $q$ level required for the maps, and keep the two different $389$ arrows. Write $C_i=H^1_c(\overline Y_i,\mathcal L_i^\vee(1))$ for the geometric compactly supported dual to $H^1(\overline Y_i,\mathcal L_i)$. The conventions for symmetric and divided powers use the indicated dual sheaf. In all formulas the physical compactly supported maps may first be composed with individual tame or Hecke direct-summand maps.

Let $k_r=\mathbf F_{r^2}$ at a good residue place of $F_0$, with the roots defining the marked maps in $k_r$. Every continuous section of a lisse sheaf on a connected component which vanishes on a nonempty open subset vanishes on that component. This gives $H^0_c(\overline Y_i,\mathcal L_i^\vee(1))=0$. Künneth with field coefficients gives
$$
 H_c^1(\overline Y_2\times\overline Y_3,\mathcal L_2^\vee(1)\boxtimes\mathcal L_3^\vee(1))=0,\qquad
 H_c^2(\overline Y_2\times\overline Y_3,\mathcal L_2^\vee(1)\boxtimes\mathcal L_3^\vee(1))
 = C_2\otimes_k C_3.
$$
Here and below the common finite coefficient and Tate factors can be carried through the formula. Since $\operatorname{cd}_p(k_r)=1$, restriction induces an isomorphism
$$
 H^2_c((Y_2\times Y_3)_{k_r},\mathcal L_2^\vee(1)\boxtimes\mathcal L_3^\vee(1))
 \ \simeq\ (C_2\otimes_k C_3)^{\operatorname{Fr}_r^2}.
 \tag{1}
$$
It applies to the **entire** invariant tensor. In particular, once the actual tensor of a Frobenius correspondence belongs to $C_2\otimes C_3$, it may be inserted even if it has no decomposition into individually invariant simple tensors. The construction of that compact tensor is a separate requirement; this lifting statement alone does not turn an arbitrary ordinary graph into a compact coevaluation. On invariant simple tensors (1) is the external product of the unique arithmetic compactly supported degree-one lifts, by restriction and uniqueness.

Write $\alpha\in C_1^{\operatorname{Fr}_r^2}$ for the first true compactly supported insertion, lifted by the corresponding degree-one isomorphism. For each additive translation $u$ in the second frame define
$$
 j_u:Y^1\longrightarrow Y_2\times Y_3,\quad
 P\longmapsto(\theta_P(P),\,\theta_Q(\tau_u P)).
$$
These maps include the original fixed level transfers, or else one first writes those transfers by their own finite correspondences. If the first projection of such a map is finite, the full map is proper: factor it as the closed graph over the separated third-leg target followed by a base change of the first finite morphism. The same argument works term by term on a common finite correspondence cover. Pull back the unique arithmetic class $\widetilde M$ in (1) along $j_u$, weight the resulting classes by the actual $e_{-n}$ coefficients, and cup with the original $e_n\alpha^Q$. The balanced contraction followed by the arithmetic compact-support trace of the curve lies in $H^1(k_r,k(1))$ in the trace convention, evaluated at arithmetic Frobenius with the chosen Tate basis. Equivalently the trace is written with that basis already absorbed. For a product of invariant labels this is the previous physical three-leg cup, including its signs and the $1/q$ in each additive projector. There is no transfer divided by $q-1$. For a general invariant tensor this gives the same evaluation by the arithmetic projection formula, without selecting individual arithmetic lifts of noninvariant labels.

## One global arithmetic class for each framed diagram

Form the original ordinary-cohomology Gysin image of the diagonal on the product of three affine curves, taking all three marked correspondences and their additive weights. Artin vanishing on the individual affine curves and Künneth give
$$
 H^4(\overline{Y_1\times Y_2\times Y_3},\mathcal L_{[1,2,3]})=0,\qquad
 H^3(\overline{Y_1\times Y_2\times Y_3},\mathcal L_{[1,2,3]})
 =H^1(\overline Y_1,\mathcal L_1)\otimes H^1(\overline Y_2,\mathcal L_2)
   \otimes H^1(\overline Y_3,\mathcal L_3)
$$
with the fixed Tate factors. The degree-four Hochschild–Serre filtration therefore starts in degree one. The first edge map lands in $H^1(G_{F_0},H^3)$: there are no incoming differentials there, and targets of possible outgoing differentials have degree at least three, above the global $p$-cohomological dimension. Retain the indicated first-leg quotient and denote this actual class by $z_n$. At a good residue place the geometric $H^4$ is still zero and $\operatorname{cd}_p(k_r)=1$, so the edge is an isomorphism. Restriction, smooth proper compactification with the cusp boundary, the marked correspondences and duality are compatible at good reduction. Consequently for every invariant insertion of the preceding paragraph the actual arithmetic cup is precisely
$$
 \langle \alpha\otimes M,\ z_n(\operatorname{Fr}_r^2)\rangle.
 \tag{2}
$$
One can also obtain (2) by moving each $j_u$ across the proper Gysin pairing before applying the edge map. This retains the order of the two legs and the original antisymmetric pairing. The construction of the affine edge before the theta projections is already explicit in Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, §3.2, Remark 3.17(iii)–(iv), in the construction of the diagonal class. The additional point in (1) is its compactly supported dual on the **product**. For affine vanishing see also the Stacks Project, [Theorem 59.83.10(2)](https://stacks.math.columbia.edu/tag/03SC), equivalently the statement labelled Tag 0A54 in §59.83.

The ray action is taken on the full underlying $k$-space, with $R=k[C_p]$, $X=\sigma-1$. Thus $D=\sum_b b\sigma^b=-\sigma X^{p-2}$ and $N=\sum_b\sigma^b=X^{p-1}$ hold before the ordinary matrix trace. For any ray scalar $u=u_0+u_1 X+\cdots$, one has $uD=u_0D-u_1N$. Equations (1) and (2) apply to both insertions independently. The previously proved cancellation of the unsigned correction on an original localized family uses the sum of the two physical additive coordinates and its true augmentation and norm inputs.

## Simultaneous arithmetic Frobenius evaluation

Let $W$ be the direct sum of the complete finite coefficient modules on which the finitely many classes $z_n$ just constructed take values. Enlarge the splitting field $L/F_0$ of $W$ by any desired finite Galois marking fields. Retain any additional finite coefficient cocycles by taking a direct sum. On $G_L$ each cocycle is a homomorphism and is independent of the choice of coboundary. The extension obtained by killing all these restrictions is finite elementary abelian over $L$. It is normal over $F_0$. One may take a normal closure over $\mathbf Q$ as well after including the finite list of conjugates.

For any finite subgroup $H\subset\operatorname{Gal}(L/F_0)$ of order prime to $p$, the preimage in this extension splits over $H$. Choose one section. Since $H^1(H,W)=0$, subtract a single coboundary so that all components vanish on this section. For any fixed $\delta$ in the elementary abelian kernel and $g$ in this copy of $H$, the cocycle identity now gives
$$
 z_n((\delta g)^2)=(1+g)z_n(\delta).
 \tag{3}
$$
Without the chosen representative this equality holds modulo $(g^2-1)W$. Thus (2), used with actual Chebotarev primes having representative $\delta g$, tests the **same** vector $z_n(\delta)$ at every such prime. The invariant insertion is taken at the corresponding prime and marking, so it kills the coboundary. Require $g$ to satisfy the prescribed congruences, determinant, quadratic orientations and Frobenius eigenvalues. Only compatible elements of $H$ are used. In the rational version take a prime over $r$ with the prescribed representative in the normal closure; $g$ fixes $F_0$ and the prime then has the desired Weil component. The normal closure above does not alter (3) on $G_{F_0}$.

One can choose the averaged input as an actual group element: the product of all the conjugates of $\delta$ by the chosen section, raised in the elementary abelian kernel to the reciprocal of $|H|$ modulo $p$, gives $\delta_H$. It satisfies $z_n(\delta_H)=|H|^{-1}\sum_{h\in H}h z_n(\delta)$ for every $n$. This also applies with a specified rational-point Kummer class adjoined to the same direct sum. A nonzero response of that Kummer class does not alone prove a nonzero response of $z_n$. The full geometric Gysin and the signed insertion are required in (2). A double-leg class can pair trivially with this entire collection of arithmetic insertions.

Sources: https://link.springer.com/article/10.1007/s40687-026-00651-w and https://stacks.math.columbia.edu/tag/03SC .

## Scope of the full insertion

The signed and unsigned operators are the exact matrices of [the original full-ray oriented marker](R1082-moving-full-ray-oriented-matrix-marker.md). The physical additive diagrams and their \(q^{-1}\) coefficients are [the two original additive coordinates](R1082-two-additive-whittaker-coordinates-of-original-derivative.md). Their complete \(R\)-module is retained before taking any ordinary \(k\)-linear matrix trace.

For the global edge, the other possible degree-four filtration term is \(H^2(G_{F_0},H^2)\). The canonical first edge used above is the quotient by that deeper filtration; after restriction to a finite residue field the deeper term vanishes because its \(p\)-cohomological dimension is one. Thus no choice of a splitting of the global Hochschild–Serre filtration is being made.

The lemma supplies the unique arithmetic lift of an already specified geometric compact tensor. A later construction of a full Frobenius graph reader must still prove that its actual graph has such a compact representative and that its tame and ray maps match the original ones. A nonzero unrelated Kummer response does not establish the nonzero value of the original diagonal class.
