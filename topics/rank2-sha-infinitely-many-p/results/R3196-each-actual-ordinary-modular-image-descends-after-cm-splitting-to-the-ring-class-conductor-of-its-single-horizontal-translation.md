# R3196 — Each actual ordinary modular image descends after CM splitting to the ring class conductor of its single horizontal translation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-each-actual-ordinary-modular-image-descends-after-cm-splitting-to-the-ring-class-conductor-of-its-single-horizontal-translation.md)。以下保留全部证明正文。

# Each actual ordinary modular image descends after CM splitting to the ring class conductor of its single horizontal translation

Let $H_0=K_{(M)}$, $K=\mathbf Q(\sqrt{-3})$, with fixed old $M$ sufficiently divisible for both ordinary rows, the cusp fields away from $p$, and $E_1:y^2=x^3+1$. Use the strong split old ray and the [bounded-exponent splitting](../notes/2026-12-13-a-fixed-degree-three-depletion-splits-both-genuine-ordinary-modular-quotients-into-cm-elliptic-powers-with-uniformly-bounded-isogeny-exponent.md), taking an actual isogeny $w_D:A_{D,p}^+\to E_1^g$ over $K_{(Mp)}$. For $i\ge1$ let $F_i/H_0$ be the cyclic extension of degree $\varphi(p^i)$ attached to the ratio of the two split units modulo $p^i$. This is the ring class condition at $p$ with the old ray marking retained; the two reciprocal choices of the ratio give the same field.

Take **an individual** original marked source and **an individual** unit numerator $v$ at depth $i$ in the [actual modular logarithm](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md). Write $D'=n(v/p^i)D_r$ for its translated target and $j_D$ for its cusp-based map. There is a cusp correction, chosen once per $p$ and independent of $r,i,v$, for which
$$
                    w_D j_D^{\,0}(D')\in E_1(F_i)^g,\qquad
           j_D^{\,0}(D')-(p-1)j_D(D')\ \text{is torsion}.               \tag{1}
$$
The same assertion holds after any of the target diamonds and for the canonical-isogeny marking in the shorter orbit. In particular the actual tuples for the [single top orbit](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md), after this prime-to-$p$ change and the splitting, lie in $E_1(F_b)^{gm_D}$. Each of the two top tuples has **exact** field $F_b$ over $H_0$, including the tame part. The lower bound uses the [exact field of the logarithm tensor](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md). The direct calculation below proves the stronger individual geometric upper bound before any Fourier sum or projection to one eigen-differential.

## The translation fixes the first horizontal vector

Over $\mathbf Q_p$, choose an integral basis $e_1,e_2$ for the CM Tate module of the old source with $e_1$ its marked connected generator and $e_2$ in the opposite horizontal eigenspace. This choice is permitted at arbitrarily deep finite level: the ordinary correspondence requires the connected generator alone, and an integral shear of a determinant-compatible complement preserves that marking. The split CM eigenspaces are integral direct summands. In the lattice description with the constant period first, the translation replaces the lattice by
$$
                \mathbf Z_p e_1+
                      \mathbf Z_p(e_2+(v/p^i)e_1).
$$
For a torus element with unit eigenvalues $t_1,t_2$ on the respective lines, the only new off-diagonal coefficient is $\pm(t_1-t_2)v/p^i$. Thus this target lattice is preserved precisely when $t_1/t_2\equiv1\bmod p^i$. The remaining connected generator on the target is represented by $e_1/p$, so on it the torus multiplies by $a=t_1\bmod p=t_2\bmod p$. There is no need for a congruence modulo $p^{2i}$; that higher exponent results from conjugating an arbitrary matrix before aligning the two split lines. On the old components take the trivial old ray action. The same calculation applies on the canonical quotient source: the isogeny rescales only a horizontal basis vector and the torus still acts diagonally. By CM reciprocity, an old-normalized Artin element $\sigma$ satisfying this ratio condition acts on the target by the diamond $\langle a\rangle$. We use the convention in which a scalar acting on the marked generator gives this diamond; reversing Artin and diamond throughout gives the same cancellation below.

If the initial cusp divisor is $\infty$, replace its multiple $(p-1)\infty$ by $\sum_{d\in\Delta_p}\langle d\rangle\infty$ for the order-$p-1$ tame diamond group. This degree-$p-1$ divisor is diamond invariant and is invariant under old-normalized Galois. Indeed on the $p$ cusp marking Galois acts by a cyclotomic diamond, and the old marking is fixed over $H_0$. Equivalently take the multiplicative Tate cusp with its complete orbit of primitive $p$ generators. Manin–Drinfeld makes the difference a torsion cusp class. Define $j_D^0(D')$ by taking the image of $(p-1)D'$ minus this divisor. Then the assertion
$$
                           \sigma j_D^0(D')=\langle a\rangle j_D^0(D')
                                                                         \tag{2}
$$
holds for actual abelian points.

## The same diamond in the splitting isogeny

For every such $\sigma$ one has
$$
                     \sigma(w_D)=w_D\langle a\rangle^{-1}.              \tag{3}
$$
This can be checked on an auxiliary rational Tate realization. On an old-normalized ideal with generator $\beta$, the holomorphic Hecke character of the source differs from that of $E_1$ by $\omega_p(\beta)^{-1}$ and the fixed old factor, which is one here. On the conjugate component the finite ratio is $\omega_p(\bar\beta)^{-1}$. When the two residues agree and equal $a$, both finite ratios are the eigenvalue of the same diamond, including after every coefficient embedding. This is the diamond convention from the inducing character $\beta/\omega_p(\beta)$ on rational old-normalized integers. The two infinite-type parts are precisely the two scalar CM characters of $E_1$. Transport via $w_D$, which respects the geometric center, identifies the latter actions. It follows that the Galois action on the source is the action on $E_1^g$ times this source diamond. The usual action on a homomorphism is $\rho_E(\sigma) w_D \rho_A(\sigma)^{-1}$, yielding (3). It suffices to check the old-normalized ideals away from all levels and the auxiliary prime, by reciprocity and continuity. Combining (2) and (3) proves (1). The same identities hold for a diamond translate, since diamonds commute.

The subgroup fixing a given ratio at $p$ is exactly the local subgroup defining $F_i$. Old-normalized generators realize all ratios by Chinese remaindering, so its index over $H_0$ is $\varphi(p^i)$. In particular no second wild direction and no second order-$p-1$ factor are needed for the transported individual points.

## The exact field and an actual bound on global division

Apply (1) to all terms in each top tuple $\mathscr Q_{D,b}$. The resulting tuple $R_{D,b}$ differs from $(p-1)w_D\mathscr Q_{D,b}$ by torsion. Its logarithm in the transported algebraic differential gives $(p-1)L_{D,b}$, with the same chosen holomorphic CM row and old coefficients. Splitting the product gives a tensor with algebraic coefficients and point factors the coordinates of $R_{D,b}$. The cited tensor theorem proves its injective logarithm preimage has a nonzero faithful primitive character, and exact field $F_b$ with Galois acting on point factors while fixing the tensor coefficients. If all the coordinates of $R_{D,b}$ lay in a smaller field over $H_0$, that tensor would have the same smaller field. This proves the claimed exactness for the actual tuple. In particular a nonzero point coordinate survives and the tuple is nontorsion.

For each fixed $p$, with the product canonical height on the fixed $E_1$ factors,
$$
                    \widehat h(R_{D,b})\ll_{p,D}1+b\log p.             \tag{4}
$$
This follows from the linear-depth height bound of the top-orbit construction, since the actual isogeny is fixed as $b$ varies, torsion does not affect height and the additional scalar is $p-1$. Consequently if $\alpha\in\mathcal O_K$ and
$$
          R_{D,b}=[\alpha]S+\text{torsion},\qquad
                       S\in E_1(K^{\rm ab})^{gm_D},
$$
then
$$
                    |{\rm N}_{K/\mathbf Q}\alpha|\ll_{p,D}1+b\log p .
                                                                         \tag{5}
$$
At least one coordinate of $S$ is nontorsion. Its canonical height is bounded below by a positive constant depending only on the fixed $E_1/K$, by [Baker's theorem on abelian extensions](https://arxiv.org/abs/math/0212132). The height multiplier for the scalar CM endomorphism is its norm. In particular the depth of true division of this actual tuple by either $\pi$ or $\bar\pi$ in the entire abelian extension is at most $\log_p(1+b\log p)+O_{p,D}(1)$, and division by the integer $p$ has half that upper bound on its logarithmic term. This remains a global divisibility statement on actual coordinates. The original local index measures containment after a selected differential and a linear combination of Galois translates, which does not by itself give the divisibility in (5).
