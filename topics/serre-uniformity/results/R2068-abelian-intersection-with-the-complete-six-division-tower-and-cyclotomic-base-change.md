# R2068：完整六分裂塔与大素数幂塔的阿贝尔交，及圆分底上的至多二次余交

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

**主定理。** 有绝对常数 $C$，使对所有非 CM 椭圆曲线 $E/\mathbf Q$ 和素数 $p>C$，
\[
 L_6=\mathbf Q(E[2^\infty],E[3^\infty]),\qquad
 L_p=\mathbf Q(E[p^\infty]),\qquad W=L_6\cap L_p
\]
的 $W/\mathbf Q$ 为有限阿贝尔扩张。若模 $p$ 像满，则 $W\subset\mathbf Q(\zeta_p)$；若原 $p$ 异常、二次正规化子商为 $K$，则
\[
                 W\subset K\mathbf Q(\sqrt{p^*}),
 \qquad p^*=(-1)^{(p-1)/2}p.                              \tag{1}
\]
特别完整 $2^\infty$ 塔与完整 $p^\infty$ 塔的最后 $D_8$ 余型亦已排除，完整 $3^\infty$ 塔同样适用。$C$ 不依赖 $E$、$K$、原二挠号或原分母；本条含 R1332 的非有效常数，未在此给出数值阈值。

置 $A=\mathbf Q^{\rm ab}$，即全部圆分域的合成，则
\[
                  [(L_6A)\cap(L_pA):A]\le2.               \tag{2}
\]
模 $p$ 像满时该交就是 $A$。若 (2) 的度数恰为二，则原曲线在 $p$ 的势好指数必须为四，因而
\[
            p\equiv3\pmod4,\qquad
            p\mid\operatorname{disc}\mathbf Q(\sqrt{J-1728}).
                                                               \tag{3}
\]
所以在 $p\equiv1\pmod4$，或原二挠符号域在 $p$ 未分歧时，两塔在 $A$ 上线性不交。特别原二挠号为 $\mathbf Q(\sqrt2)$ 的任意原点具有这个不交性；本条没有由此排除该原点的孤立异常素数。

主证明使用同一原惯性元在两小 Tate 模上的同步中心平方。后面的圆分基变换是额外证明，未由“在 $\mathbf Q$ 上交阿贝尔”形式推出线性不交。

## 1. 完整六塔的原共同商

For every sufficiently large prime $p$ and every non-CM elliptic curve $E/\mathbf Q$, the extension
$$
 W=\mathbf Q(E[2^\infty],E[3^\infty])\cap\mathbf Q(E[p^\infty])
$$
is finite and abelian over $\mathbf Q$. If the mod-$p$ image is full, $W\subset\mathbf Q(\zeta_p)$. For an original exceptional $p$, with nonsplit Cartan quotient field $K$, one has
$$
 W\subset K\mathbf Q\!\left(\sqrt{(-1)^{(p-1)/2}p}\right).
$$
The bound on $p$ is absolute. A mixed cubic character and a central quadratic character can both occur at the level of abstract subdirect products; we treat them separately. The proof below uses the original-field statements R2054–R2056 and R2062. No quadratic sign restriction from a different moduli problem is substituted for the actual fields.

Write $F_\ell=\mathbf Q(E[\ell])$, $F_{\ell^\infty}=\mathbf Q(E[\ell^\infty])$, $M=\mathbf Q(\sqrt{-3})$, $k=\mathbf Q(\sqrt{J-1728})$, $J=j(E)$. All finite quotients of the two small towers have orders supported at $2,3$. Thus the pro-$p$ congruence kernel has trivial image in $W$, which is finite. Solvability gives the determinant assertion when the mod-$p$ image is full. In the other case its image is the full nonsplit Cartan normalizer, its rotation subgroup comes from the cyclic linear Cartan, and $p$ is inert in its quadratic quotient $K$. The mod-three image is the full $\mathrm{GL}_2(\mathbf F_3)$ for noncubes $J$, and the full nonsplit normalizer $C_8\rtimes_3 C_2$ for rational cubes $J$. We use R2054 and R2056 to exclude an $S_3$ subfield common to $F_p$ and either of the **first** layers $F_2,F_3$ for all sufficiently large $p$. [R2056, §§5–6](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md).

## Excluding a mixed cubic quotient

An $S_3$ quotient of the $p$-normalizer is its unique rotation cubic with reflection, so $p\equiv2\bmod3$. Denote its field by $L$, whose quadratic subfield is $K$. If $J$ is a rational cube, $v_p(J)$ is a multiple of $3$. As $E$ is potentially good and $p>3$, its geometric inertia on the prime-to-$p$ Tate modules has order $e$ dividing four in this case: $v_p(\Delta_{\min})=3v_p(c_4)-v_p(J)$ is a multiple of three and $e=12/\gcd(12,v_p(\Delta_{\min}))$. Thus the joint two- and three-adic inertia has order prime to three. But the actual $p$-Cartan character on the inertia of a good-reduction extension of ramification index $e$ is the restriction of a fundamental character of level two or its $p$-th power by R21. The restriction still maps nontrivially to the cubic quotient of $\mathbf F_{p^2}^\times$, since $e$ is prime to $3$ and $3\mid p+1$. Hence $L$ cannot be in the joint tower. [R21, (4.2)–(4.3)](R21-twelfth-power-signature-and-cm-twists.md).

Suppose $J$ is not a cube. Let $\mathcal N$ denote the kernel of specialization of the joint tower to $F_2F_3$. It is a closed subgroup of a pro-$2$ group times a pro-$3$ group, so is the product of its two pure factors. Indeed taking powers tending to $1$ in $\mathbf Z_2$ and $0$ in $\mathbf Z_3$, or the other way around, separates the coordinates. Both pure factors are normal in the global group. Its pro-$2$ factor maps trivially to $S_3$. A nontrivial image of its pro-$3$ factor would be $A_3$ with the nontrivial conjugation character $\chi_K$. At the last three-adic layer on which that character-valued quotient is nonzero, it is a one-dimensional equivariant subquotient of $M_2(\mathbf F_3)$ under conjugation by the full $\mathrm{GL}_2(\mathbf F_3)$. The map on the graded subgroup is $1+3^iA\mapsto A\bmod3$ for $i\ge1$; if $\chi_K$ did not factor through this mod-three group, it could not act in this quotient to begin with. The only one-dimensional constituent is trivial. To see this directly, split off the scalar matrices by trace. The trace-zero part is irreducible: with $E_{12},E_{21},D=\operatorname{diag}(1,-1)$ as basis, invariance under $\operatorname{diag}(-1,1)$ projects onto the $D$ and off-diagonal parts. Conjugating $D$ by the upper and lower unipotents yields the two root matrices. A nonzero off-diagonal vector yields a nonzero diagonal component by one of those conjugations. This proves irreducibility also in characteristic three. Consequently $L\subset F_2F_3$.

If $L$ is contained in neither single factor, the two kernels of the projections from $\operatorname{Gal}(F_2F_3/\mathbf Q)$ have commuting nontrivial normal images in $S_3$. These images must both be $A_3$. Thus $K$ lies in both factors. The unique quadratic subfield of $F_3$ is $M$ since the abelianization of $\mathrm{GL}_2(\mathbf F_3)$ is its determinant. On the $F_2$ side the nonzero rotation forces the full $S_3$ and $k=K$. The intersection $F_2\cap F_3$ is $M$, since the only larger normal possibility would be all of $F_2$, reducing to the excluded single $F_3$. Over $M$ the compositum has group $C_3\times\mathrm{SL}_2(\mathbf F_3)$. The unique cubic quotient of the second factor is the splitting field $H_J=M(\sqrt[3]{J})$ viewed over $M$, by $\mathrm{SL}_2(\mathbf F_3)=Q_8\rtimes C_3$ and the physical partition of the four three-lines. Hence the non-single-factor field $L$ is one of the two mixed lines in the actual plane $F_2H_J/M$, with $K=k=M$. This is precisely the whole mixed-plane branch excluded for all sufficiently large $p$ by R2062. It uses its characteristic-zero parameter and height conclusions for the original $E$, not a statement about unrelated cubic fields. [R2058, description of the actual plane](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md). [R2062, formal commit](https://github.com/Rogerhu12/math-research-public/commit/823c7d5c8d358f648dcc1eeaf0876e7ca74e20d3).

## Remaining group and the simultaneous central element

Let $B$ be the image of the linear $p$-Cartan in $\operatorname{Gal}(W/\mathbf Q)$. Its two-primary part is generated by $p$-inertia, as this cyclic Cartan inertia surjects under determinant onto $\mathbf F_p^\times$ and therefore has index prime to $p-1$. If $p\equiv2\bmod3$, any $3$ in $B$ would give the excluded $S_3$ quotient. If $p\equiv1\bmod3$, the $3$-part would also be generated by $p$-inertia. The prime-to-$p$ geometric inertia order at $p$ is $1,2,3,4$ or $6$, simultaneously on both Tate modules; a factor $3$ requires a supersingular fiber with $\bar J=0$, impossible when $p\equiv1\bmod3$. Thus $B$ has order at most four. If its order is at most two, the quadratic normalizer characters are $\chi_K$ and the quadratic determinant, giving the claimed biquadratic bound.

If $B$ has order four, the actual prime-to-$p$ geometric inertia at $p$ has order four. Its good fiber has $j=1728$ and must be supersingular, so $p\equiv3\bmod4$. Conjugation by the reflection is then inversion on $B$, giving the remaining putative group $D_8$ of order eight; the image of $p$-inertia generates its rotations. Write $z$ for their square. The square of an actual geometric inertia generator acts on $T_2E$ and $T_3E$ by the *simultaneous* matrix $(-I_2,-I_3)$, which maps to $z$. The scalar $-I_p$ has trivial image, being a fourth power in the cyclic Cartan. The mod-two action of this inertia generator is a transposition since $(I+2A)^2=I\bmod4$. Thus $p$ ramifies in $k$; by Lemos's exclusion of a rational $2$-isogeny the mod-two image is $S_3$. The abelianization field of this $D_8$ is
$$
 W_0=K\mathbf Q(\sqrt{-p}).
$$
Indeed these are the two independent quadratic normalizer characters. A $2$-group quotient kills the pure pro-three kernel of the projection to $F_{2^\infty}F_3$ (it is a subgroup of the congruence kernel on the three side alone). We now work with its image group $H\subset G_2\times G_3$, where $G_2$ is the integral two-adic image and $G_3$ is the mod-three image.

## Odd primes outside $3p$ in the original signs

First let $q\nmid6p$ ramify in $K$. An inertia element outside the $p$-Cartan has determinant one, hence square $-I_p$. This cannot be a place of potentially multiplicative reduction, since the whole mod-$p$ inertia would then be scalar. At potentially good reduction both small Tate modules read the same finite geometric automorphism and its square is the actual $[-1]$; faithfulness on $E[p]$ follows from $p>37$. This gives the incompatible common images of $(-I_2,-I_3)$ and $-I_p$. Therefore $W_0$ is unramified outside $2,3,p$.

Now suppose $q\nmid6p$ ramifies in $k$. In the potentially good case an element of finite geometric inertia reducing to a transposition on $E[2]$ has order divisible by four. Otherwise its odd power giving its unique involution would be $[-1]$, trivial modulo two. Thus there is a true geometric element with square $[-1]$, whose image in $D_8$ has order four. This contradicts the unramifiedness of $W_0$.

In the potentially multiplicative case $-v_q(J)$ is odd. On both prime-to-$q$ Tate modules the same quadratic scalar twist gives a Tate uniformization. One can choose tame inertia with a unit two-component and zero three-component: the prime-to-$q$ tame character surjects onto the product of these components, and the unit factor of the Tate parameter has all required roots in an unramified extension. Its action on $E[p]$ is scalar (thus trivial in $D_8$), and on $T_2E,E[3]$ it is $(T^{b},1)$ up to the common sign, with $b\in\mathbf Z_2^\times$. Here $T$ generates the upper root subgroup. Multiplying if needed by the actual simultaneous central element gives $(T^b,1)\in H$ with central image. Taking powers yields the entire pure upper root subgroup. A conjugate under $H$ has primitive fixed line independent modulo two; the two full root subgroups therefore generate $\mathrm{SL}_2(\mathbf Z_2)\times1$ in $H$, all with central image.

There is a unique nontrivial character of $\mathrm{SL}_2(\mathbf Z_2)$ in $\{1,z\}$, namely reduction mod two followed by permutation sign. In fact the standard matrices $S,T$ topologically generate it and $S^2=(ST)^3$ forces their character values to agree. Multiplying the homomorphism $H\to D_8$ by the central character $z^{\operatorname{sgn}_2}$ if needed (the sign here is written additively) makes $\mathrm{SL}_2(\mathbf Z_2)\times1$ lie in the kernel. This adjustment preserves the image of $(-I_2,-I_3)$ and preserves surjectivity: the images modulo $\langle z\rangle$ still fill $C_2^2$, and no proper subgroup of $D_8$ surjects onto it.

After this adjustment the quotient factors through a subdirect product $H'\subset\mathbf Z_2^\times\times G_3$. The common quotient defining a subdirect product of these two groups is abelian of exponent at most two: the abelianization of $G_3$ is $C_2$ or $C_2^2$ in its two respective cases. Both $G_3$ contain $a$ of order eight with $a^4=-I_3$ (the nonsplit Cartan at three). Choose any lift $(d,a)\in H'$. Then $(d^2,1)\in H'$ since the common quotient has exponent two. This is central, so $(d^4,1)$ has trivial image in $D_8$. The exponent of $D_8$ also makes $(d,a)^4=(d^4,-I_3)$ trivial in the image. This forces $(1,-I_3)$ to have trivial image, although it is the image in $H'$ of $(-I_2,-I_3)$ which must map to $z$. This contradiction excludes the potentially multiplicative case as well.

It follows that $k$ ramifies only at $2,3,p$, with $p$ necessarily present. In particular $D_2=|\operatorname{disc}k|\le24p$.

## Eliminating the simultaneous eight-group

If $K\ne\mathbf Q(i)$ then $K\not\subset k(i)$. In fact $p$ ramifies in each of $k$ and its product with $\mathbf Q(i)$ whereas $p$ is unramified in $K$. The original disjoint-field estimate of R1318 gives $D_2\gg p^2/\log^4p$ for all rational $J$, contradicting $D_2\le24p$ for large $p$. [R1318, (AS.1)](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md).

It remains to consider $K=\mathbf Q(i)$. If $k$ is imaginary, its sign $\delta$ is odd. If its conductor is even use the odd/even-conductor $\delta$ row of R1947. If its conductor is odd use $\xi=\delta\chi_{-4}$, even with even conductor. In either case removing $p$ leaves conductor at most $24$. R1947 gives $J$ integral with $1+h(J)\ll p\log^3(2p)$. The same original Gaussian CM comparison gives $1+h(J)\gg p^2$ on integral $J$, a contradiction. If $J$ is a rational cube, independently of the sign of $k$, R1332 gives $D_2\gg p^{4+\eta}$ for this $K$ because its set of positive valuations away from $2,3$ not divisible by three is empty, again a contradiction. [R1332, (GQ.2)](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md). [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). [Mixed-period integral lower bound](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md).

In the remaining case $k$ is real and $J$ is not a cube. Since $p$ ramifies in $k$, it is different from $\mathbf Q(\sqrt2)$ and R1327 gives $G_2=\mathrm{GL}_2(\mathbf Z_2)$. All its quadratic characters are generated by the determinant characters and $\operatorname{sgn}_2$, because the latter is the only nontrivial character on $\mathrm{SL}_2$ as just proved. Its elementary quadratic subfield is $\mathbf Q(i,\sqrt2)\,k$, which does not contain $M$: $p$ ramifies in every quadratic subfield using the $k$ factor, and $M$ ramifies at three. Since the only quadratic subfield of $F_3$ is $M$ and every nontrivial quotient of the solvable $\mathrm{GL}_2(\mathbf F_3)$ has a quadratic quotient (its abelianization is a quotient of $C_2$), the two fields $F_{2^\infty},F_3$ are disjoint and $H=G_2\times G_3$.

Any $2$-group image of $\mathrm{GL}_2(\mathbf F_3)$ is cyclic of order at most two: the images of the upper and lower unipotents of order three vanish and these generate $\mathrm{SL}_2(\mathbf F_3)$. Hence the $G_3$ factor has central image in $D_8$: it commutes with the other factor and with its own cyclic image. In particular $-I_3$ maps to one. The $G_2$ factor maps onto $D_8$ (a proper subgroup together with the center cannot generate $D_8$), and $-I_2$ maps to $z$. Here is the full two-adic calculation. With the standard topological generators $S,T$ of $\mathrm{SL}_2(\mathbf Z_2)$, write their images $s,t$. The relations $s^2=(st)^3=z$ imply $st=z$ (cubing is a bijection on each cyclic subgroup of exponent dividing four), hence $t=s$ and $s$ has order four. The image of $\operatorname{diag}(u,1)$ conjugates $s$ to $s^u$, by the true relation with the upper unipotent $T$. Thus the rotation-sign character is the determinant modulo four, cutting $\mathbf Q(i)$. If $u=1\bmod4$, that diagonal image commutes with $s$ and also with the reflection given by $u=-1$, so is central. Modulo the center, the remaining nontrivial character on $\mathrm{SL}_2$ is the original mod-two permutation sign, up to addition of the determinant character. Consequently the abelianization field is exactly $\mathbf Q(i,k)$. The central $G_3$ factor disappears in the abelianization. Therefore $\mathbf Q(i,k)=K\mathbf Q(\sqrt{-p})$. Since $k$ is real it equals $\mathbf Q(\sqrt p)$. The $\xi$ row now has odd sign and odd conductor $p$, whose part away from $p$ is one. The very same incompatible upper and lower integral height bounds conclude the proof. [Full two-adic calculation](../notes/2026-12-07-abelian-intersection-of-the-full-two-power-and-large-prime-division-towers.md). [R1327, §1](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md).


## 2. 全部圆分域上的公共部分

本节给 (2)–(3) 的完整证明。所有 Galois 群均取连续拓扑，导群取闭包。令
\[
 B=L_6A,\qquad S=L_p\cap B,\qquad H=\operatorname{Gal}(S/\mathbf Q).
\]
由于涉及的域全为 $\mathbf Q$ 上 Galois，正常子群格的模律在有限商中给
\[
             (L_pA)\cap B=A(L_p\cap B)=AS .
\]
过有限子扩张取极限仍成立。$S\cap L_6=W$。

群 $\operatorname{Gal}(B/L_6)$ 是 $\operatorname{Gal}(B/\mathbf Q)$ 的中心子群：后者嵌入
$\operatorname{Gal}(L_6/\mathbf Q)\times\operatorname{Gal}(A/\mathbf Q)$，
而第二因子阿贝尔。限制给到 $S$ 的像恰是 $\operatorname{Gal}(S/W)$，故这个核在 $H$ 中心。由主定理 $W/\mathbf Q$ 阿贝尔，$H$ 至多二步幂零。

此外 $\operatorname{Gal}(B/\mathbf Q)$ 的导群在 $L_6$ 上忠实，因为其在阿贝尔因子 $A$ 上平凡。$L_6$ 的全部有限 Galois 商阶只含二、三，故 $H'$ 是 pro-$\{2,3\}$ 群。在 $p$ 塔到首层的 pro-$p$ 核的像 $P$ 与 $H'$ 相交平凡。于是
\[
             H'\ \simeq\ (H/P)'.
\]
这里 $[P,H]\subset P\cap H'=1$，故无隐藏的中心扩张交换子；右边是模 $p$ 群的一个二步幂零商的导群。

若模 $p$ 群为 $\mathrm{GL}_2(\mathbf F_p)$，其 $\mathrm{SL}_2(\mathbf F_p)$ 在 $p>3$ 完美，在二步幂零商中像必平凡，故 $H'=1$。若模 $p$ 群为
\[
 N=C\rtimes\langle c\rangle,\quad
 C=\mathbf F_{p^2}^\times,\quad c^2=1,\quad cxc^{-1}=x^p,
\]
则 $N'=C^{p-1}$ 是阶 $p+1$ 的范数一循环群。$c$ 在其上取逆，故
\[
                 \gamma_3(N)=(N')^2,\qquad
                 N'/\gamma_3(N)\simeq C_2 .
\]
所以 $|H'|\le2$。又 $S\cap A$ 正是 $S/\mathbf Q$ 的最大阿贝尔子扩张，
\[
 \operatorname{Gal}(AS/A)=\operatorname{Gal}(S/S\cap A)=H',
\]
从而证明 (2)，同时证明所有奇旋转阶在圆分底上不能成为公共部分。

现在假设 $H'\ne1$，记其生成元为 $z$。设原 $E$ 在 $p$ 的势好指数为 $e$；由原非裂正规化子惯性，$e\in\{1,2,3,4,6\}$，且 $K$ 在 $p$ 未分歧。取真实 $g\in I_p$，使 $\det(\bar\rho_p(g))$ 的 Legendre 号为负。该选择存在，因为行列式是全射的模 $p$ 圆分特征；$\bar\rho_p(g)\in C$。若写 $C=\langle x\rangle$，则 $\bar\rho_p(g)=x^a$ 的 $a$ 为奇数。在通用二步幂零商中，对任一原反射提升 $h$，
\[
                     [g,h]\longmapsto z .
\]
确实 $[x^a,c]$ 是 $C^{p-1}$ 生成元的奇次幂，模其平方不平凡。这一计算在任何导群仍非平凡的二步商中成立。

若 $e\ne4$，则 $e\mid6$。几何惯性在每个素于 $p$ 的 Tate 模上由同一势好纤维自同构给出，故 $g^3$ 在两小 Tate 模上同时为标量 $+1$ 或 $-1$。它在 $L_6$ 上的作用因而中心化整个 Galois 群，在 $A$ 上也中心化，遂在 $H$ 中心。可是二步群内
\[
                        [g^3,h]=[g,h]^3=z,
\]
矛盾。因此 $e=4$。此时好特殊纤维有 $j=1728$，原非裂惯性要求其超奇异，所以 $p\equiv3\bmod4$。

上述 $g$ 在两小 Tate 模上的像必须有阶四；否则其立方仍为标量，重复同一矛盾。故在 $T_2E$ 上 $g^2=-I_2$。如果模二像为一，则 $(I+2B)^2\equiv I\pmod4$，与 $-I_2\not\equiv I\pmod4$ 矛盾。其模二像只能是一个换位，故真实模二符号在 $I_p$ 非平凡，即 $p\mid\operatorname{disc}k$。这证明 (3)。复共轭、$p$ 惯性和两个小 Tate 模均是同一原曲线的实际作用，未引入分别存在但无法同时实现的矩阵。

## 3. 来源与未完成量词

完整六塔源稿 [2026-12-07-abelian-intersection-of-the-complete-six-power-and-large-prime-division-towers](../notes/2026-12-07-abelian-intersection-of-the-complete-six-power-and-large-prime-division-towers.md)，冻结于 8d3c509386daa4b7488a659c96a4fa6f6578725a；完整二塔先行源 [2026-12-07-abelian-intersection-of-the-full-two-power-and-large-prime-division-towers](../notes/2026-12-07-abelian-intersection-of-the-full-two-power-and-large-prime-division-towers.md)，冻结于 8a8f72f1725c75e3b386e0f6b538ed88b6fc68c0。两份全文均由 root 核过，global/height 作独立核查；圆分底推论由 kummer 提出并由 root 按上述连续群证明再核。

依赖的原覆盖分别为 [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md)、[R2056](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md)、[R2062](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md)、[R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)、[R1332](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md)、[R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 及 [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)。满二进像判断还核了 [Dokchitser–Dokchitser 的原定理](https://arxiv.org/pdf/1104.5031)：实 $k$ 与 $p\mid\operatorname{disc}k$ 排除其模四、模八例外。没有把仅有相同二次子域当成相同三次域；真正两个混合三角由 R2062 单独支付。

本条排除了小除法塔向原大素塔提供任何非阿贝尔公共商，并限制圆分基变换后的余交；它依旧容许一枚孤立异常素数、变化二号与大原导子。全部原 Serre 一致性完成量词继续开放。
