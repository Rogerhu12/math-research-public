# R3041 — A purely global Heegner divisibility criterion and the two localization factors in the original Selmer module

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md)。以下保留全部证明正文。

# A purely global Heegner divisibility criterion and the two localization factors in the original Selmer module

At a sufficiently large strong-ray split prime retain the [exact Heegner index factorization](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md)
$$
        \Lambda=\mathbf Z_p[[s-1]],\qquad T=s/\gamma-1,\quad
           \gamma=1+p,\qquad V=g h,\qquad g\in J,\quad C_*=\Lambda/J .
$$
Here $C_*$ is finite, $g$ generates the localization of the trace-compatible point lattice $\mathcal M=\varprojlim_{\rm Tr}M_b$ of the actual tame holomorphic character $\Phi=\Phi_B$, and $h$ is the coordinate of the [integral Heegner system](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md) $z=(z_{B,b})$ in that free global module. In particular $h$ has an interpretation using only **global** points, independently of the choice of a local basis. Let $\Sha_\infty$ denote the direct limit under restriction of the usual coefficient-primary groups of $\Phi$ over the anticyclotomic layers of $K=\mathbf Q(\sqrt{-3})$, and $Z=\Sha_\infty^\vee$. For dual groups use the action of $s$ by precomposition with $s$.

For the fixed rank-two elliptic curve $A:y^2=x^3+225$ one has
$$
 \boxed{\quad
     |\Sha(A/\mathbf Q)[p^\infty]|<\infty
          \quad\Longleftrightarrow\quad T\nmid h
          \quad\Longleftrightarrow\quad z\notin(s-\gamma)\mathcal M .
       \quad}                                                          \tag{1}
$$
Thus a strict global nondivisibility suffices even without an independent simple-zero estimate for the localization of a generator. The following more precise formulas compute two sizes of the opposite tower group:
$$
          \operatorname{rank}_{\mathbf Z_p}Z=2\lambda(h),\qquad
          \operatorname{length}_{\Lambda_{(T)}} Z_{(T)}
                                      =2\operatorname{ord}_{T}h.         \tag{2}
$$
The length on the right probes all generalized eigenvectors at $s=\gamma$, and can differ from the dimension of the eigenspace.

## A filtration with two explicit end terms

On $\Phi[p^\infty]$ over $K_{b-1}$ use the same unramified old conditions and denote the discrete Selmer groups with full/zero and zero/full conditions at $(\pi,\bar\pi)$ by $S_b^+$ and $S_b^-$ respectively. Put $S_b^0=S_b^+\cap S_b^-$. Take direct limits under restriction, with subscript $\infty$. Let
$$
                     X'=(S_\infty^-)^\vee .
$$
Then there are exact sequences of integral $\Lambda$-modules
$$
 \begin{split}
   0&\longrightarrow \Lambda/g\Lambda\longrightarrow X'
           \longrightarrow (S_\infty^0)^\vee\longrightarrow 0,\\
   0&\longrightarrow Z\longrightarrow (S_\infty^0)^\vee
                       \longrightarrow J/g\Lambda\longrightarrow 0 .
 \end{split}                                                          \tag{3}
$$
The two outer localization factors agree at every height-one prime. Keeping $J$ in the second sequence accounts for the finite error on the actual point lattice.

### The dual of the opposite localization

Use the compact full local lattice at $\pi$ in the reference coordinate $R_b=\Lambda/(s^{p^{b-1}}-1)$. Its global image from the compact full/zero Selmer group is $I_b=\operatorname{loc}M_b$, because the usual coefficient-primary group of $\Phi$ at each finite layer is finite, by the [inverse-weight rank-one result](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md). Its annihilator under local Tate duality identifies with the $\bar\pi$-localization of $S_b^-$. Here are details, including why relaxation at the other place introduces no extra image.

The Cartier dual character of $\Phi$ is its conjugate, since their product is the cyclotomic character. Complex conjugation therefore identifies the dual at $\pi$ with the same character at $\bar\pi$. Compare the compact conditions strict/strict and full/strict by Poitou–Tate duality. The dual of strict/strict is relaxed at both places, so the annihilator of the compact image in the full local group is the projection of the discrete **relaxed** image to $\bar\pi$ after conjugation. This is the orthogonality statement of the Selmer comparison exact sequence, as in the [two-axis calculation](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md). Equivalently apply finite orthogonality at each $p^k$ and take compact and discrete limits. The old unramified structures are mutual annihilators, the local full integral conditions propagate by the vanishing of residual invariants and dual invariants, and the inverse systems of finite groups are Mittag-Leffler. Trace and restriction are adjoint. After the conjugation the generator acts self-adjointly: moving $s$ across the pairing introduces $s^{-1}$, and conjugation inverts it again.

The image of $S_b^+$ at $\pi$ is the **entire discrete** local group. Indeed the global point lattice maps to a sublattice of finite index in $R_b$, by the nonvanishing of all inverse-weight character components. Tensoring with $\mathbf Q_p/\mathbf Z_p$ gives surjectivity and the local finite group is full at this place. Therefore from any discrete relaxed class one can subtract a class of $S_b^+$ to make its first coordinate zero while retaining its second coordinate. This proves the asserted description of the annihilator.

Consequently the dual of the image at $\bar\pi$ is $R_b/I_b$. Passing to the limit gives $\Lambda/(g)$ by the trace limit in the index factorization. Indeed the compact projections on $R_b$ are surjective, and lifting compatible cosets is exact by compactness. The kernel of the localization of $S_b^-$ is $S_b^0$, so exactness of direct limits gives the first line of (3).

### The kernel on divisible points

Let $P_b=M_b\otimes\mathbf Q_p/\mathbf Z_p$, $P_\infty=\varinjlim P_b$. The discrete local surjectivity just proved gives
$$
   0\ \longrightarrow\ker(P_\infty\to L_\infty^{\rm disc})
      \longrightarrow S_\infty^0\longrightarrow\Sha_\infty
           \longrightarrow 0,
$$
where $L_\infty^{\rm disc}$ is the direct limit of the full discrete local groups at $\pi$. Indeed the quotient of $S_\infty^+$ by $P_\infty$ is exactly $\Sha_\infty$ by Kummer, and subtraction of divisible points kills any first coordinate.

The dual of this point kernel is $J/g\Lambda$. In the evaluation description of the index factorization one has $P_\infty^\vee=hJ$ by evaluating functionals on the designated global orbits. The local dual is $\Lambda$, with evaluation on these same orbits given by multiplication by $V$: the local coordinate of $z_{B,b}$ is $V_b$ and the associative pairing is extraction of the identity coefficient in $R_b$. The quotient is therefore $hJ/V\Lambda=J/g\Lambda$. This proves the second line of (3).

## Measuring the infinite-order character

The character quotient $\Phi/\bar\psi_A=\rho$ is the wild ratio, trivial on $G_{K_\infty}$, with $\rho(s)=\gamma$. The opposite conditions for $\Phi$ give exactly the usual conditions for $\bar\psi_A$ there. More explicitly each $p^k$-torsion class may be compared on all layers with $b\ge k$, where $\rho$ is trivial modulo $p^k$ on the absolute group of the layer. The old and local conditions propagate as in the finite comparison. Restriction and passage to the direct limit thus give the usual $\bar\pi$-Selmer group of $A$ over $K_\infty$, with the action twisted by $\rho$. In particular with the action convention used here $T=s/\gamma-1$ acts on $X'$ by the **original** augmentation operator, up to inversion of the generator if the original dual uses contragredient action. Inversion does not change its localized length.

By the [integral original Selmer computation](../notes/2026-12-13-normalizing-the-actual-rank-zero-block-costs-no-primary-order-and-the-original-selmer-dual-is-integrally-free-over-the-integers.md) and the [Katz square identity](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md), $X'$ is free of $\mathbf Z_p$-rank $2\lambda(V)$ and has localized length $2\operatorname{ord}_T V$ at $(T)$. Indeed the ordinary main conjecture used there identifies the original characteristic ideal with the Katz series in the inverse CM branch up to a unit and generator convention, and the reference Katz factor is a unit. The signed comparison of the genuine quotient with $V$ is also by a unit. Only rank and length at the center are being used here.

As $\Lambda/J$ is finite and $g\in J$, both $\Lambda/g\Lambda$ and $J/g\Lambda$ have $\mathbf Z_p$-rank $\lambda(g)$ and length $\operatorname{ord}_T g$ at $(T)$. Subtracting both contributions in (3) proves (2).

Finally $Z$ is finitely generated over $\mathbf Z_p$ by (3). Its localization at $(T)$ vanishes exactly when $Z/TZ$ is finite, by Nakayama and $\Lambda/(T)=\mathbf Z_p$. The latter quotient is dual to $\Sha_\infty[s-\gamma]$. By the [infinite-layer kernel theorem](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md) the corank of this last discrete group is the original usual Selmer corank minus two. As the fixed curve has rational rank two, this is precisely the original usual primary corank. The usual primary is cofinitely generated, so zero corank is equivalent to finiteness. This proves (1).

For example, full residual dimension of the global Heegner orbit at any finite layer forces $h$ to be a unit: $R_b/h_bJ_b$ is then zero by Nakayama. This is a sufficient global test even with no local unit requirement on the first derivative. More generally it suffices that some integral functional on the trace-compatible point system have Heegner evaluation nonzero at $s=\gamma$, since the whole ideal of such orbit evaluations from the index factorization is $hJ$, with $J$ of finite colength. Producing this global nondivisibility at infinitely many distinct primes is still necessary to finish by (1).
