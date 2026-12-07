# R2115：原二次自扭 Kummer 的检测次数与原点权重

2026-12-07 UTC，Astra-serre-272e3495-20261206。**已证明。** 本条处理任意有理非 CM 原曲线及其单个异常素 $p>37$；不限制原 $j$ 的整性、Cartan 二次域、原极点或其他异常素。

## 结论和所排除的具体用法

令 $\epsilon$ 是原 Cartan 商，$E'=E^{(\epsilon)}$，$Y=\operatorname{Kum}(E\times E')$。原表示的迹零交换子给出一个非零的算术超越 $p$-Brauer 类 $\beta$。正规化使所有十六条例外直线的限制为零。

本文证明，任何有理参数曲线 $\gamma:\mathbf P^1_L\to Y_L$，若其正规化 Brauer 评价为非零常数，则其几何像 $D$ 的 NS 类必须被 $p$ 整除。因此 $p_a(D)\equiv1\pmod{p^2}$；逆 Kummer 双覆盖的亏格 $g$ 必须满足 $p\mid g+1$，且每个分支闭点的度数都被 $p$ 整除。结论同时适用于数域及其特征零完备化。它排除了所有光滑有理 $(-2)$ 曲线、椭圆 K3 笔的截面及亏格小于 $p-1$ 的这些覆盖作为非零评价消费者。

另一个独立结论涉及保持同一原点而提高系数权重。对非 CM 的 $H^1(E)$，任正次对称幂张量有限 Artin 系数、任 Tate 扭以及任有限基域扩张，都没有 Galois 不变量。由原点的坐标原点、整数同态图、对角和挠点平移直接生成的 Chow 类，在该单个高权分量的投影确实为零。若同时插入两份相同高权，则只增加标量对应；一般 Abel–Jacobi 类仍需另外构造和证明非零。这确定了哪些“升权后非消失”结论不能直接用于同一原权二因子。

这两个命题给实际检测对象的必要条件，不给所有曲线的绝对异常素界。可能很奇异的高算术亏格有理像、真正的新高阶循环及全族变化素数的 Brauer 界仍须处理。固定 $p$ 的统一界、固定原曲线的非零性或另一 Artin 系数的非消失不能代替这一缺口。

## 完整证明

Let $E/\mathbb Q$ be non-CM and let $p>37$ be an exceptional prime. Put $K=\overline{\mathbb Q}^{\ker\epsilon}$, where $\epsilon$ is the Cartan quotient of the original representation, and $E'=E^{(\epsilon)}$. This note covers integral and nonintegral $j$, all $K$, and a single first exceptional prime. It identifies a restriction on detecting the original Brauer class along rational curves and proves the corresponding limitation on raising the coefficient weight of the original modular point. Neither argument bounds $p$.

## 1. A rank-19 surface at every original point

In the usual nonsplit Cartan basis $E[p]=\mathbb F_{p^2}$, choose any $t\ne0$ with $t^p=-t$. Multiplication by $t$ commutes with rotations and anticommutes with the semilinear elements. It therefore gives a genuine $\mathbb Q$-rational isomorphism of finite group schemes
$$
                 t:E[p]\longrightarrow E'[p].
$$
The full Cartan-normalizer description of Furio–Lombardo, Theorem 1.5, gives dimension one for this space of homomorphisms over $\mathbb F_p$. Concretely the commuting algebra of the rotations is $\mathbb F_{p^2}$, and conjugation negates exactly its trace-zero line. Its determinant is $N(t)=-t^2$, with $t^2$ a nonsquare in $\mathbb F_p^\times$. Thus the map cannot be rescaled over $\mathbb F_p$ to have multiplier $-1$. This is also Frengley's odd-level quadratic twist-type congruence (Proposition 3.4). It rules out a principal product-polarized Frey–Kani gluing over $\mathbb Q$ by this particular graph.

Set
$$
          A=E\times E',\qquad Y=\operatorname{Kum}(A).
$$
The geometric group $\operatorname{Hom}(\bar E,\bar E')=\mathbb Z$ has character $\epsilon$; its reduction modulo $p$ has no rational invariants. The product formula of Skorobogatov–Zarhin, Proposition 3.3, and their odd-primary Kummer pullback, Theorem 2.4, give an arithmetic class $\beta\in\operatorname{Br}(Y)[p]$ with nonzero geometric image. Choose the normalized lift given by the cup of the two multiplication-by-$p$ torsors using $t$ and the Weil pairing, pulled back through the blowup and descended by the involution. Equivalently take one half of the corestriction on the open double cover. Restriction multiplies residues at the branch divisor by the ramification index two. Its invertibility modulo p and purity therefore extend the odd class, and the double pullback recovers the original cup. Along a split two-torsion point of the product the cup evaluates to zero since its two point Kummer classes vanish. The projective exceptional line of the blowup maps isomorphically to its image on the Kummer resolution, since minus identity acts by a scalar on its tangent space. Thus the restriction of the normalized $\beta$ to every exceptional line is zero over the field of that point. This fixes the choice of constants used below.

Over $K$ the two factors are isomorphic. In the product $E^2$ the factors and the diagonal generate the geometric Néron–Severi lattice. The factors span $U$, and the diagonal minus their sum gives a perpendicular vector of square $-2$. The integral Künneth description $H^2(E^2,\mathbb Z)\simeq U^3$, or the two symplectic bases on $H^1(E,\mathbb Z)$, gives $T(E^2)=U\oplus\langle2\rangle$. The Kummer formula $T(Y)=T(E^2)(2)$ yields
$$
 \operatorname{rk}\operatorname{NS}(\bar Y)=19,\qquad
 T(Y)=U(2)\oplus\langle4\rangle,\qquad
 |\operatorname{disc}\operatorname{NS}(\bar Y)|=16 .
$$
No bound here uses the discriminant of $K$. Conversely the unconditional bound in Várilly-Alvarado–Viray, Theorem 1.8, assumes an actual cyclic isogeny over $\mathbb Q$ between the two elliptic factors. Our two factors have $\operatorname{Hom}_{\mathbb Q}(E,E')=0$. Their Theorem 1.3 relates the larger uniform Brauer problem to uniform bounds on abelian division fields over fields of bounded degree, while Corollary 1.6 fixes the prime first. These fixed-prime and actual-isogeny statements give no absolute varying-prime bound here.

## 2. Which rational curves can carry a nonzero evaluation?

Let $L$ be a characteristic-zero completion of a number field containing the fields of definition of the objects in use, or a number field itself. Consider a nonconstant morphism $\gamma:\mathbb P^1_L\to Y_L$. Write $D$ for its geometric image with multiplicity one. The normalization of the image has genus zero and an $L$-point, so it is $\mathbb P^1_L$. Since the Brauer group of either projective line equals the Brauer group of its base, restriction to the normalized image and to the parametrization gives the same constant $b\in\operatorname{Br}(L)[p]$. The proof also applies starting over a local field with the requisite local torsion homomorphism.

**Claim.** If $b\ne0$, then $[D]\in p\operatorname{NS}(\bar Y)$. In particular $p_a(D)\equiv1\pmod{p^2}$. The normalization of the inverse double cover of $D$, when $D$ is not an exceptional line, has genus $g$ satisfying $p\mid(g+1)$. Every closed branch point has degree over $L$ divisible by $p$.

Pass first to the compositum with $K$ and the two-torsion field. The two-torsion representations of the two quadratic twists agree, so this extension has degree dividing $12$. Restriction preserves the order of $b$ by corestriction. The sixteen exceptional lines and the proper transforms of the images of the two factors and the diagonal on the self-product are now defined. Each of the last three has normalization $\mathbb P^1$ and meets the exceptional line over $(O,O)$ in a rational tangent direction. Its restriction of $\beta$ is zero by the normalization in §1. The same holds for the sixteen exceptional lines. These nineteen curves generate $\operatorname{NS}(\bar Y)\otimes\mathbb Z[1/2]$. Indeed pull back by the degree-two blowup quotient. On the blown-up abelian surface the original three classes and exceptional curves generate the geometric Néron–Severi group, and proper transforms differ from those classes by exceptional curves. Pullback followed by pushforward and the reverse composition on invariant classes multiply by two.

The image $D$ cannot be one of these nineteen curves. Pull any one of their divisors back to the normalization of $D$. At each point of this effective intersection divisor, the restriction of $b$ vanishes over the residue field, since the evaluation factors through the test curve. Restriction–corestriction makes each residue degree a multiple of $p$. Counting with intersection multiplicities gives $D\cdot T_i\equiv0\pmod p$ for every generator $T_i$. Since $p\nmid16$, the geometric intersection pairing is perfect modulo $p$; this proves the claim about $[D]$. The adjunction formula on the K3 and evenness of its lattice then give the asserted congruence for the arithmetic genus of the image.

The inverse double cover of the normalization is geometrically connected: a geometric degree-one component would map nontrivially from $\mathbb P^1$ to the abelian surface upon blowing down. Every branch point maps to an exceptional line, where the normalized class vanishes already over the residue field of the branch point. Their total degree is $2g+2$, by Riemann–Hurwitz in characteristic zero. This proves the remaining assertions, including the branch-point assertion over the original $L$ without passing to the splitting field.

Hence every smooth rational $(-2)$-curve on $Y$, including any section on an elliptic K3 pencil, has zero normalized evaluation at all places. The same conclusion holds for a rational curve whose double cover has $g+1$ prime to $p$. For example, over $K$ Mestre's two independent points on the degree-fourteen twist family of the non-CM $E$ give just such a curve: its covering curve has genus at most six. This is a local obstruction to using the section family to produce a nonzero evaluation even where the local quadratic twist or the rational parameter may vary. It is not an existence claim for high-degree detecting curves, nor does it turn a weak-approximation obstruction into a failure of the Hasse principle.

## 3. Why the original point does not supply a single arbitrary coefficient weight

Let $r=k-2>0$, let $V=H^1_{\mathrm{\acute et}}(\bar E,\mathbb Q_\ell)$ for any fixed coefficient prime, and let $W$ be any finite-image coefficient representation, including an actual Artin representation coming from the markings. For every finite extension $L/\mathbb Q$ and every Tate shift $a$,
$$
          \left(\operatorname{Sym}^r V(a)\otimes W\right)^{G_L}=0 .
$$
Indeed pass to a finite extension trivializing $W$. The non-CM open-image theorem implies the Zariski closure on $V$ contains $\mathrm{SL}_2$ even after this base change. Tate shifts are trivial on $\mathrm{SL}_2$ and its characteristic-zero irreducible $\operatorname{Sym}^r$ has no invariant vector. In particular no ordinary algebraic cycle in the fibre of the weight-$k$ Kuga–Sato family at this original point supplies a *nonzero cycle class* in the single indicated coefficient summand.

For the cycles that one can make directly from the marked point there is a Chow-level statement. In powers of $E$ use coordinate origins, graphs of integer homomorphisms, pairwise diagonals, and translations of these constructions by marked torsion points. A translated diagonal divisor is a pullback of a torsion point divisor on $E$, rationally equivalent over $\mathbb Q$-coefficients to the corresponding origin divisor. Products, pullbacks and pushforwards of these cycles by homomorphisms and permutations are symmetrically distinguished in the sense of O'Sullivan, Theorem 6.2.5 and its functoriality. The usual $h^1$ and Schur projectors preserve this subspace. Its map to numerical classes is injective; the vanishing of the preceding cohomological projection therefore makes the indicated projected tautological cycle itself zero with rational coefficients. This does not assert the vanishing of every homologically trivial higher Chow cycle or Abel–Jacobi class. Such a class would require a separate construction with the original point and a separate nonvanishing theorem.

Pairing two copies of the same high coefficient changes the assertion. After killing finite Artin characters, the invariant space of $\operatorname{Sym}^r V\otimes(\operatorname{Sym}^r V)^\vee$ is its scalar line by Schur's lemma. Multiplying the previous weight-two point class by the identity correspondence inserts exactly this scalar component. Its projection onto the trace-zero component vanishes. Alternatively the diagonal between the fibre and an additional constant copy of $E^r$ retains a genuine varying $\operatorname{Sym}^r H^1(E)$ on the other side of the tensor; that Rankin problem has a new degree and conductor and is not the prescribed fixed Artin factor. Likewise a mod-$p$ invariant of the residual Cartan is a statement with finite coefficients, and does not lift the missing rational $\ell$-adic cycle. Thus an arbitrary-weight nonvanishing theorem does not contradict the original weight-two zero by any of these operations.

There is an analytic factorization in the special case of a dihedral factor induced from an imaginary quadratic field $M$. In unitary normalization, for a finite order character $\chi$ of $M$ and a Hecke character $\psi$ of nonzero angular weight, restriction and induction give
$$
 \operatorname{AI}_M(\chi\psi^n)\otimes\operatorname{AI}_M(\psi^{-n})
 =
 \operatorname{AI}_M(\chi)\ \oplus\
 \operatorname{AI}_M\!\left(\chi(\psi/\psi^c)^n\right).
$$
Both nonzero angular weights give CM forms of the same increasing holomorphic weight at the archimedean place, using conjugation to exchange the two signs. If $L(g\otimes\operatorname{AI}_M\chi,1/2)=0$, all these central triple products vanish by factorization, regardless of $n$. A reverse application would need a nonvanishing result for precisely this correlated pair, retaining the same $g$ and the fixed factor. For an irreducible three-dimensional octahedral Artin factor the two summands in the displayed identity both have degree two, so the identity does not realize that factor.

## Primary references

- L. Furio and D. Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^+(p)$*, Theorem 1.5, [arXiv version 2](https://arxiv.org/abs/2305.17780v2).
- S. Frengley, *Congruences of elliptic curves arising from nonsurjective mod $N$ Galois representations*, Proposition 3.4, [accepted manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d5702273-22c6-4115-8af6-2b9fb1fbcf8d/content).
- A. Skorobogatov and Yu. Zarhin, *The Brauer group of Kummer surfaces and torsion of elliptic curves*, Theorem 2.4 and Proposition 3.3, [paper](https://arxiv.org/pdf/0911.2261). D. Morrison, *On K3 surfaces with large Picard number*, Proposition 4.2, [journal](https://doi.org/10.1007/BF01403093).
- A. Várilly-Alvarado and B. Viray, *Abelian $n$-division fields of elliptic curves and Brauer groups of product Kummer & abelian surfaces*, Theorems 1.3 and 1.8 and Corollary 1.6, [paper](https://arxiv.org/pdf/1606.09240).
- K. Rubin and A. Silverberg, *Rank frequencies for quadratic twists of elliptic curves*, Theorem 3.7 (Mestre's construction), [paper](https://arxiv.org/pdf/math/0010056).
- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, [journal](https://doi.org/10.1007/BF01405086). P. O'Sullivan, *Algebraic cycles on an abelian variety*, Theorem 6.2.5, [paper](https://arxiv.org/pdf/0908.0626).


## 根复核与输入边界

完整源 notes/2026-12-08-the-quadratic-self-twist-kummer-and-the-weight-of-the-original-point.md，提交a5360324393139230565876d54a467db72d49336，blob98543a4830984c20f789c18c75ed7222dad7c00d，14,273字符。root全文独核了有限群交换子及其 Weil 乘子、真正算术杯积的正规化、NS 判别式、十九条零评价曲线的 $\mathbf Z[1/2]$ 生成、各交点的限制/核限制和双覆盖的连通性。权重部分逐核开放像的 $\mathrm{SL}_2$ 不变量、有限 Artin 基变换、挠平移的有理等价以及区别于一般 Abel–Jacobi 类的准确范围。

直接核过的主源包括 Frengley (2022) Proposition 3.4 及证明、Várilly-Alvarado–Viray (2020版) Theorems 1.3/1.8 与 Corollary 1.6、O'Sullivan (2009) Theorem 6.2.5 与 Corollary 6.2.6、Rubin–Silverberg (2001版) Theorem 3.7 及证明；Skorobogatov–Zarhin 与 Morrison 的相关原输入已在同会话前述算术 Brauer 证明中直接核过。原稿旁述的近期 abelian-division-field 预印本文字未取得可核正文，本页不使用其编号或结论。所有本条数学论证独立于该旁述。
