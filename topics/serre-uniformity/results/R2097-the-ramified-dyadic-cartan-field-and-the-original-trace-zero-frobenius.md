# R2097 — 原二分歧 Cartan 域的迹零元素、绝对排除与局部校准

## 1. 全部原曲线上的定理

固定非 CM $E/\mathbf Q$ 及一个原异常素数 $p>37$，其模 $p$ 像包含于非分裂 Cartan 正规化子。写真实二次商
$$K=\mathbf Q(\sqrt{-d}),\qquad d>0\text{ 平方自由},$$
并假设 $2$ 在 $K$ 分歧。记 $e_2$ 为同一原曲线在素外 Tate 模上的有限线性几何惯性阶。以下必要分类不依赖高度、类数、分子、分母或任何支撑上界。

| 原根数 | 原二进惯性 | 对原 $p$ 的必要条件 |
|---|---|---|
| $d$ 奇，$d\equiv1\bmod4$ | $e_2=8$，四元数群 | $p\equiv3\bmod4$ |
| $d\equiv2\bmod8$ | $e_2=4$，循环群 | $p\equiv5,7\bmod8$ |
| $d\equiv6\bmod8$ | 不可能 | 排除全部 $p>37$ |

因此整个 $K=\mathbf Q(\sqrt{-d})$、$d\equiv6\bmod8$ 原域族已排除。这里没有要求 $K$ 等于二挠符号域。存活偶根数的局部域只能是 $\mathbf Q_2(\sqrt{-2})$ 或 $\mathbf Q_2(\sqrt{-10})$，但本表不声称这些剩余条件充分。

这不是全题绝对异常素数界：二未歧/二分裂的商，以及表中剩余两行，仍须继续处理。

### 1.1 偶根数的原 $J$ 精确单位

在 $d$ 偶的存活行，总有
$$
 v_2(J)=6,\qquad J/64\equiv5\bmod8,\qquad
 t_2=\sqrt[3]J\equiv20\bmod32. \tag{2}
$$
这里 $t_2\in\mathbf Q_2$ 是唯一当地立方根。与 R1940 相比，(2) 现在也支付 $p\equiv7\bmod8$；不加分母条件。

### 1.2 奇根数八阶惯性的真实三挠号

在 $d$ 奇的行，$t_2$ 仍存在，并有实际当地字段等式
$$
 K_2=\mathbf Q_2\!\left(\sqrt{-3(t_2^2+12t_2+144)}\right). \tag{3}
$$
特别 $v_2(J)\in\{3,6,9\}$，下表给出全部允许的单位条件，其中 $u$ 为奇二进整数：

| $d\bmod8$ | $t_2=2u$ 或 $8u$ | $t_2=4u$ |
|---|---|---|
| $1$ | $u\equiv1\bmod4$ | $u\equiv3\bmod8$ |
| $5$ | $u\equiv3\bmod4$ | $u\equiv7\bmod8$ |

表外输入在此二分歧八阶分支全部排除；表内仍只是必要条件。

## 2. 核心论证与原始来源核对

完整证明固定自提交 2635763dba672d276f0c97e2c64a9c0ae07e17ab，blob 979483cb5193fb8e111691629a54d3a9c19a2752，
[原 note](../notes/2026-12-07-the-trace-zero-element-at-two-and-an-excluded-class-of-original-cartan-fields.md)。
root 全文核读最初 74bbdbc1 版本，并核新增三挠号/单位段；kummer 独立核对当地诱导、两惯性实现及全部单位表。root 另全文核读 R15、R1940，以及 [Freitas–Kraus 原 Proposition 6、Table 5 的 C4 行、Proposition 8 及其证明 pp.33–34](https://arxiv.org/pdf/1607.01218)。

取 $F=\mathbf Q_2,L=K_2,t=\sqrt{-d}$。原线性表示在 $\mathbf F_{p^2}$ 上由 $G_L$ 的角色 $\phi$ 诱导，外陪集将其值变为 $p$ 次幂。由真正转移映射及诱导行列式，
$$
 \phi(\bar t)=\phi(t)^p,\quad
 \bar t=-t,\quad
 \phi|_{F^\times}=\varepsilon_{L/F}\det\rho|_{F^\times}.
$$
二处圆分行列式在单位 $-1$ 上为一，故
$$
 \phi(t)^{p-1}=\phi(-1)=(-d,-1)_2
        =-\left(\frac{-1}{d_{\rm odd}}\right). \tag{4}
$$
这一步是原**线性**表示的恒等式，不能以任取的射影角色或别的二次域替换。$t$ 的原射影像因而是标量或非分裂 Cartan 的唯一对合，两者都在整个射影正规化子的中心。

若 $d$ 偶，$t$ 是 $L$ 的均匀子，其 Artin 提升是原 $\mathbf Q_2$ 的一次 Frobenius。保持这一个提升的有限全歧好化给同一 $\mathbf F_2$ 模型的整数迹 $a$，$|a|\le2$、行列式二。若 (4) 为正，原矩阵标量，于是 $p\mid a^2-8$，与 $p>37$ 矛盾。因此 $d\equiv2\bmod8$。非标量迹零给 $X^2+2$ 在 $\mathbf F_p$ 不可约，即 $(-2/p)=-1$。

若这时惯性为四元数，其同一射影 $V_4$ 在 $p$ 挠上被上述中心元完全中央化；但该一次 Frobenius 在三挠四线上的符号由 $\det=2\bmod3$ 给奇号，而 $S_4$ 中正常 $V_4$ 的中央化群就是全偶的 $V_4$，矛盾。故偶根数必须为四阶惯性。奇根数时 $t$ 是单位，(4) 是非平对合，四阶惯性在 $G_L$ 中的射影核却平凡，因此反而必须八阶；其 Cartan 内四阶线性元迫 $4\mid p+1$。

对偶根数，$c=\phi(t)$ 与真实外惯性元 $i$ 满足 $cic^{-1}=-i$，故原局部挠点域非阿贝尔。FK **Proposition 8** 与 Table 5 的 C4 行给 (2)，没有假设全局 $J$ 是立方。其唯一当地三挠分划的旋转号为未分歧二次域。

对奇根数八阶分支，取一次 $g\in G_{K_2}$。它在同一几何 $V_4$ 上非平，在原 Cartan 内的射影像因此为四阶。原 $\mathbf F_2$ 模型给 $a^2\equiv4\bmod p$，所以 $a=\pm2$；三挠投影遂为奇四循环。它和三挠惯性生成真 $D_8$。三挠与 $p$ 挠的旋转号在惯性上都以 $g$ 固定的唯一 $C_2$ 为核，并且都杀 $g$，故是同一个当地二次号。R1940 §3 的真实分划预解式给 (3)。直接除去 $t_2^2+12t_2+144$ 的偶平方因子，余下单位依次为 $5+6u$、$2+3u$、$5+6u$，得到表；$t_2$ 奇、$v_2(t_2)=4$ 或更大时给分裂/未歧号，与本分支冲突。

## 3. 对 R2096 二歧入口的必要更正

令 $k=\mathbf Q(\sqrt{J-1728})$ 为原二挠符号域。偶根数行写 $t_2=4u$，$u\equiv5\bmod8$，则
$$
 \frac{J-1728}{128}=\frac{u^3-27}{2}\equiv1\bmod4.
$$
所以 $k_2$ 的平方类为 $2$ 或 $10$，而 $K_2$ 的平方类为 $-2$ 或 $-10$。两号的乘积平方类只能是 $-1$ 或 $-5$，均在二处分歧。因此
$$
 e_2=4,\quad 2\mid\operatorname{disc}K
 \quad\Longrightarrow\quad
 (\varepsilon_k\varepsilon_K)|_{I_{\mathbf Q_2}}\ne1. \tag{5}
$$
奇根数分支已经有 $e_2=8$。于是 [R2096 定理 B](R2096-the-true-dyadic-sign-and-positive-numerator-conductors-for-varying-cartan-fields.md) 所列的二歧四阶且匹配惯性入口，对**全部原曲线为空**。该稿的条件谱估量作为抽象蕴含保留，但不能再计作任何新原曲线的导子窗、整性或高度覆盖；本次同步更新其页首及五元。R2096 定理 A 的二惰三惯原输入及证明继续有效。

### 3.1 共同原二号的直接全排与剩余单位

若原 $K=k$，偶根数 $d$ 的整支立即为空：$d\equiv6\bmod8$ 已排，$d\equiv2\bmod8$ 时 (5) 又排掉相等二号。这不要求 $J$ 立方或分母平方。

若 $K=k$ 且二仍分歧，只能是奇 $d\equiv1\bmod4$ 的八阶行，并且 $v_2J=6$。确实 $t_2=2u$ 时 $J-1728$ 的二赋值为三，使 $k_2$ 的判别式指数为三，与奇根数的 $K_2$ 指数二不符；$t_2=8u$ 时 $(J-1728)/64\equiv5\bmod8$，使 $k_2$ 未歧，也矛盾。余下 $t_2=4u$，由
$J-1728=64(u-3)(u^2+3u+9)$
及 (3)，相等二号恰要求
$                          [u-3]=[-3]\quad\text{于 }\mathbf Q_2^\times/\mathbf Q_2^{\times2}.
$
因此 $d\equiv5\bmod8$ 时必 $u\equiv23\bmod32$；$d\equiv1\bmod8$ 时必 $v_2(u-3)$ 为偶数且至少四，去掉该二幂后的单位为 $5\bmod8$。这里列的是仍需处理的实际单位条件，不断言这些条件存在全局原点。

## 4. 新旧范围

[R15 的互反表](R15-ramification-splitting-and-cube-numerator.md) 已排 $p\equiv3\bmod8$ 的偶 $d$，并在 $p\equiv5\bmod8$ 迫偶部 $d_{\rm odd}\equiv1\bmod4$；[R1940](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) 已排 $p\equiv1\bmod8$ 的二分歧，并给 $p\equiv1\bmod4$ 的原 (2) 型。这里新增的绝对域排除是 **$p\equiv7\bmod8$ 的 $d\equiv6\bmod8$ 行**；合并旧行才得全 $p$ 的排除。奇偶根数的准确惯性群、八阶支的真三号与单位表，以及 (5) 的原入口全空校准均按真实原对象陈述。不把旧行重复计算，也不由这些局部排除宣称全题完成。

## 5. 完整证明

### The ramified dyadic Cartan field and the Frobenius of its trace-zero element

Let $E/\mathbf Q$ be non-CM and $p>37$ an original exceptional prime with image in the normalizer of a nonsplit Cartan. Write its actual quadratic Cartan field as $K=\mathbf Q(\sqrt{-d})$ with $d>0$ squarefree. Assume $2$ ramifies in $K$ and put $e_2=|\rho_{E,p}(I_2)|$, the finite linear inertia order. Then the following table holds. Its rows list necessary conditions.

| Original radicand | Dyadic linear inertia | Necessary residue of $p$ |
|---|---|---|
| $d$ odd, $d\equiv1\bmod4$ | Quaternion of order eight | $p\equiv3\bmod4$ |
| $d\equiv2\bmod8$ | Cyclic of order four | $p\equiv5,7\bmod8$ |
| $d\equiv6\bmod8$ | No such exceptional representation | All $p>37$ excluded |

In particular every imaginary quadratic field $\mathbf Q(\sqrt{-d})$ with squarefree $d\equiv6\bmod8$ is excluded for every such $p$. An even radicand that survives has $K_2=\mathbf Q_2(\sqrt{-2})$ or $\mathbf Q_2(\sqrt{-10})$. There is no integrality, sign-field, height, class-number, or denominator hypothesis. The other rows are not asserted to be sufficient. The proof uses the *linear* representation at two to determine whether the Artin image of the trace-zero element is scalar. It then compares the same degree-one Frobenius with the actual reduction of the curve.

#### 1. A local induction identity

Write $F=\mathbf Q_2$, $L=K_2$ and $t=\sqrt{-d}\in L$. Let $C_{\rm lin}=\mathbf F_{p^2}^\times$ be the original linear nonsplit Cartan and $\overline C=C_{\rm lin}/\mathbf F_p^\times$. Write local reciprocity with uniformizers giving arithmetic Frobenius; equivalently one may invert the convention throughout. The restriction to $G_L$ acts on $\mathbf F_{p^2}$ by multiplication by a character $\phi$. An element outside $G_L$ conjugates these multipliers via $c\mapsto c^p$. Over $\mathbf F_{p^2}$ the two-dimensional representation is induced from $\phi$; equivalently its two geometric Cartan eigenlines are exchanged by the outside coset. This description remains valid for the determinant calculation even if the two restricted characters locally agree: normalize the second basis vector using a chosen outside element applied to the first global Cartan eigenvector.

Use the same symbol $\phi$ for the character of $L^\times$ given by local reciprocity. Conjugation on $L/F$ gives $\phi(\bar x)=\phi(x)^p$. Transfer from $G_F^{\rm ab}$ to $G_L^{\rm ab}$ corresponds to the inclusion $F^\times\hookrightarrow L^\times$. The determinant formula for an induced character gives
$$
 \phi\big|_{F^\times}=\varepsilon_{L/F}\,\det(\rho_{E,p})\big|_{F^\times}.
$$
Indeed for an element in the subgroup the transfer multiplies the two conjugates, and for an outside element its transfer is its square while the exchange of the two eigenlines supplies a minus sign in the determinant. The mod-$p$ cyclotomic determinant at $2$ is unramified, so its value on the rational unit $-1$ is one. Since $\bar t=-t$, this yields the exact local identity
$$
 \phi(t)^{p-1}=\phi(-1)=\varepsilon_{L/F}(-1)
             =(-d,-1)_2=-\left(\frac{-1}{d_{\rm odd}}\right),       \tag{1}
$$
where $d_{\rm odd}=d/2^{v_2d}$ and the final symbol is the Jacobi symbol. In the last equality, $(2,-1)_2=1$ and $(u,-1)_2=(-1)^{(u-1)/2}$ for an odd unit $u$, applied to $u=-d_{\rm odd}$. Thus the projective image of $t$ is scalar when the right side is $+1$ and is the unique involution of $\overline C$ when it is $-1$. In the latter case $c=\phi(t)$ has $c^p=-c$ and its multiplication matrix has trace zero. Either way its projective image is central in the full projective Cartan normalizer.

#### 2. Geometric inertia and one genuine residue-degree-one lift

The curve is potentially good at $2$. Indeed potential multiplicative reduction has only scalar projective inertia in the exceptional normalizer: the unipotent group of the Tate representation is a $p$-group and the normalizer is prime to $p$. Such reduction would leave the Cartan quadratic quotient unramified. On a good special fiber the finite geometric inertia acts faithfully on the prime-to-two Tate modules. In particular modulo $p$ its kernel is unchanged. An ordinary elliptic special fiber in characteristic two has geometric automorphisms only the elliptic signs and cannot give this ramification. In the supersingular case the quotient of its geometric automorphism group by those signs is $A_4$. The original projective inertia lies in $A_4$ and has a quotient of order two since $L/F$ ramifies. Its only possibilities are a cyclic group of order two and the normal Klein four. An outside inertia element has determinant one and trace zero in the linear representation, so its square is $-I$. In the first case linear inertia is cyclic of order four. In the second it is quaternion of order eight: the nontrivial projective involutions lift to linear order four in determinant one, and $-I$ is the unique element of linear order two. These statements also follow from the geometric binary tetrahedral automorphism group.

If $d$ is odd and $2$ ramifies, $d\equiv1\bmod4$. Then $t$ is a unit in $L$ and (1) gives a nontrivial projective image of its inertia. In the cyclic-order-four case the entire projective inertia of $G_F$ surjects isomorphically on $\operatorname{Gal}(L/F)$, so the projective inertia of $G_L$ would be trivial. This contradiction gives $e_2=8$. The nontrivial projective involution in $I_2\cap\overline C$ then lifts to an element of linear order four in $C_{\rm lin}\cap\mathrm{SL}_2(\mathbf F_p)$, a cyclic group of order $p+1$. Hence $4\mid p+1$.

If $d$ is even, then $v_L(t)=1$ since $L/F$ is ramified quadratic. Choose a lift $g\in G_L$ of $\operatorname{rec}_L(t)$ that is an arithmetic Frobenius lift of residue degree one. Its closed residue subgroup is that of $F$ as well. For instance, lift the specified abelianization class: the unramified degree factors through abelianization, so every such lift has that degree. Let $c=\rho(g)$, viewed as multiplication by $\phi(t)$. There exists a totally ramified finite good-reduction field of $E/F$ whose absolute Galois group contains the particular $g$ as a Frobenius lift. To see this, quotient $G_F$ by the kernel of the finite geometric inertia action. In this quotient the procyclic subgroup topologically generated by the image of $g$ maps isomorphically onto the whole unramified quotient $\widehat{\mathbf Z}$ (the generator has degree one). It has finite index and its inverse image in $G_F$ has inertia acting trivially. The corresponding field is totally ramified, has residue field $\mathbf F_2$, and has good reduction by Néron–Ogg–Shafarevich. Hence the specified $c$ has characteristic polynomial $X^2-aX+2$ modulo $p$ for an actual integer $a$ with $|a|\le2$.

If (1) were $+1$, $c$ would be scalar. Then $p\mid a^2-8$, impossible since $p>37$. Consequently (1) is $-1$, which gives $d_{\rm odd}\equiv1\bmod4$ and $d\equiv2\bmod8$. Moreover $c$ has trace zero and norm $2$ and is nonrational in $\mathbf F_{p^2}$. Thus $X^2+2$ is irreducible over $\mathbf F_p$, giving $(-2/p)=-1$, equivalently $p\equiv5,7\bmod8$.

It remains to determine the inertia type in the even case. If $e_2=8$, the same geometric quaternion inertia induces its full projective Klein four on $E[3]$. Indeed a finite group of order eight injects under reduction on the $3$-adic Tate module, since the congruence kernel is pro-three. The only projective scalars on $E[3]$ are the central elliptic signs. The geometric kernel on inertia after projectivizing is identical at $3$ and at $p$. This common quotient is equivariant for conjugation by the chosen $g$. On $E[p]$ its action is trivial since $\overline c$ is central by (1). But on $E[3]$ the degree-one Frobenius has determinant $2=-1\bmod3$. In $\mathrm{PGL}_2(\mathbf F_3)=S_4$ it is therefore odd, whereas projective inertia is the normal Klein four of double transpositions (its determinant is trivial). The centralizer of that Klein four in $S_4$ is exactly the Klein four, all even. This is a contradiction. This argument compares the two realizations of the same finite prime-to-two geometric automorphisms with the very same Frobenius lift. It does not compare reduction of the curve's $2$-torsion with a characteristic-two special fiber.

#### 3. An independent principal-idèle check

Write $\lambda:G_K\to\overline C$ for the projective rotation. On rational idèles this anticyclotomic character is trivial, locally at each rational prime by transfer in a dihedral group. For a split place this means on the diagonal pair. Thus its value at the local torus element $t$ has order dividing two at every rational place. Identify the unique order-two value with the sign $-1$. At the original prime $p$, inert in $K$, principal units map trivially to $\overline C$. The map on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ has odd index, one or three, by the actual exceptional inertia theorem. It sends the residue of $t$, the unique nontrivial involution, to the involution. The factor at infinity is trivial.

For an odd $q\mid d$, $q\ne p$, $t$ is a local uniformizer. A lift of its Artin image is a degree-one Frobenius with multiplication image $c$ satisfying $c^p=\pm c$. Choose a generator modulo the wild $q$-inertia lifted to an outside inertia matrix $i$; it has determinant one and $i^2=-I$. The tame Frobenius relation gives $cic^{-1}=i^q$ modulo wild inertia. The commutator is the scalar $c/c^p=\pm1$. The wild $q$-group, including at $q=3$, cannot contain $-I$, so the sign is exactly $(-1)^{(q-1)/2}$. This is the factor of $\lambda_q(t)$.

For odd $q\nmid pd$, $t$ is a local unit (a pair at a split prime). The only possible nontrivial factor comes from projective inertia of even order. In the potentially multiplicative case projective inertia is trivial. In the potentially good case the Cartan contains inertia since $K$ is unramified at $q$. Its cyclic image then has projective even part only in the linear order-four case. At $3$ a nontrivial wild cubic and a commuting order-four elliptic automorphism cannot occur together: a cyclic group of linear order twelve cannot act as geometric elliptic automorphisms. If the linear order-four generator is $i$, the tame relation on it gives $i\mapsto i^q$ under Frobenius. Inside the linear Cartan a Frobenius commutes with $i$; outside it acts by $i\mapsto i^p=i^{-1}$ since $i$ has determinant one and order four. Hence the split case gives $q\equiv1\bmod4$, the inert case $q\equiv3\bmod4$. In the split case $t$ has components $s,-s$; their quotient is $-1$, killed by the tame quadratic character of $\mathbf F_q^\times$ when $q\equiv1\bmod4$. In the inert case the order-two class of the trace-zero residue belongs to the squares of the group of order $q+1$ since $4\mid q+1$. It too is killed. If the inertia has no even part, triviality on $t$ follows already from its order at most two. Thus the product formula at the principal idèle $t$ gives
$$
          \lambda_2(t)=-\prod_{q\mid d_{\rm odd}}(-1)^{(q-1)/2}
                     =-\left(\frac{-1}{d_{\rm odd}}\right).
$$
This checks the phase in (1) by a second route. The local induced-determinant proof of (1) does not need this calculation or the odd-index bound at $p$.

#### 4. Comparison with the earlier dyadic and ramified-prime restrictions

R15 §1(2) already forces $d$ odd for $p\equiv3\bmod8$ and $d_{\rm odd}\equiv1\bmod4$ for even $d$ and $p\equiv5\bmod8$. For $p\equiv7\bmod8$ its table imposed no additional parity condition. R1940 Theorem A excludes ramification at $2$ for $p\equiv1\bmod8$ and gives, for $p\equiv1\bmod4$ with dyadic ramification, $p\equiv5\bmod8$, $v_2J=6$ and its precise unit and denominator-sign conditions. Thus the elimination of $d\equiv6\bmod8$ for $p\equiv7\bmod8$ and the even-versus-odd distinction in the actual inertia groups are the changes here. The older R119 Gaussian bound is at ramified odd $q\ge5$, $q\equiv1\bmod4$. Its same-residue-field principle is also used at two in R1940 §2, but R119 supplies no $q=2$ trace-zero-element test. The earlier signed ring-class test at two concerns a matched sign on $I_{K_2}$ and conductor-dependent inequalities. The preceding absolute restriction makes no assumption on that sign and uses no conductor window.

[Original odd-prime restriction and reciprocity table](R15-ramification-splitting-and-cube-numerator.md) · [Original dyadic Frobenius classification](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) · [Ramified odd Gaussian bound](R119-ramified-prime-gaussian-frobenius-square-bound.md) · [Signed varying-field conductor test](../notes/2026-12-07-the-dyadic-sign-and-an-integral-numerator-bound-for-a-varying-cartan-field.md).


#### 5. The original dyadic $j$ and its three-division marking

Write $s=\sqrt[3]J$ when the local cube root exists. In either ramified-inertia row of the theorem it does exist in $\mathbf Q_2$. On the four projective $3$-torsion lines the projective inertia is a subgroup of the normal Klein four: the determinant on inertia is one and the inertia group is a $2$-group. Thus the action on the three pairings is unramified, and Frobenius transposes two pairings and fixes the third since its determinant is $2\bmod3$. Over $\mathbf Q_2$ the three-partition splitting field is $\mathbf Q_2(\zeta_3,\sqrt[3]J)$, with $\mathbf Q_2(\zeta_3)$ the unramified quadratic field. A cubic extension arising from a valuation of $J$ prime to three would be ramified, whereas all dyadic units are cubes. The unique local cube root corresponds to the fixed pairing. In its stabilizer $D_8\subset S_4$ the nonsplit $3$-Cartan rotation sign has square class
$$
            [-3B(s)],\qquad B(s)=s^2+12s+144.                       \tag{2}
$$
This is the local four-root resolvent calculation in R1940 §3: for the chosen pairing $\{12\mid34\}$ the product of the ordinary permutation sign and the two-block sign has kernel the cyclic rotation subgroup. The square class remains correct when the local group is a proper subgroup of $D_8$. [Local three-division calculation](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md).

For $e_2=4$ the element $c$ from §2 anti-commutes with the actual outside inertia generator $i$ since $c^p=-c$. The full linear torsion field over $\mathbf Q_2$ is therefore nonabelian. Freitas–Kraus Proposition 8 and its proof (author PDF pp. 33–34) give
$$
             v_2J=6,\qquad J/64\equiv5\bmod8,\qquad s\equiv20\bmod32 .
$$
This applies as well at $p\equiv7\bmod8$. One can check the local three-mark here directly. The chosen degree-one Frobenius has trace zero, so on the four $3$-torsion lines it is a transposition. The inertia is a commuting double transposition. With the first transposition $(12)$ the latter must be $(12)(34)$; this is precisely the square of the rotation $(1324)$ of the fixed pairing $\{12\mid34\}$. Thus the local $3$-Cartan character is the unramified quadratic character. [Freitas–Kraus, Proposition 8](https://arxiv.org/pdf/1607.01218#page=34).

If $k$ is the sign field of $E[2]$, its local square class is $[J-1728]$. Put $s=4u$ with $u\equiv5\bmod8$. Then $(J-1728)/128=(u^3-27)/2\equiv1\bmod4$. The possible local square classes of $k$ are $2$ and $10$, while the possible classes of $K$ are $-2$ and $-10$. Their product has class $-1$ or $-5$, both ramified at two. In particular the conditional ramified-dyadic case in §4 of the [varying-field sign test](../notes/2026-12-07-the-dyadic-sign-and-an-integral-numerator-bound-for-a-varying-cartan-field.md), which required $e_2=4$ and $\varepsilon_k\varepsilon_K$ unramified there, is empty for all original curves. Its independent inert-dyadic conductor estimate retains the scope given there.

For $e_2=8$ there is an additional identification
$$
                       K_2=\mathbf Q_2\big(\sqrt{-3B(s)}\big).       \tag{3}
$$
Take a degree-one Frobenius $g\in G_{K_2}$; such a lift exists as $K_2/\mathbf Q_2$ is ramified. By the mod-$3$ determinant argument in §2, it acts nontrivially on the common projective inertia $V_4$. Its $p$-projective image is a rotation $v$. Conjugation by $v$ sends an inertia reflection $h$ to $v^2 h$. The only rotations in $V_4$ are $1$ and the involution, so $v^2$ must be that involution. It follows that $v$ has order four. Thus on the same true good special fiber over $\mathbf F_2$ the Frobenius trace satisfies $a^2\equiv 2\det(g)=4\bmod p$, since its two eigenvalues have ratio of order four. The Hasse bound gives $a=\pm2$. On the projective $3$-torsion this Frobenius is a four-cycle: its determinant is $-1\bmod3$ and its trace is nonzero, so it is an odd permutation and cannot be a projective involution. The corresponding local $3$-image contains normal $V_4$ and that four-cycle and lies in the pairing stabilizer, hence is $D_8$. At both primes $3,p$, the rotation subgroup meets the common inertia $V_4$ in its unique order-two subgroup fixed by $g$; the faithful geometric comparison makes this a comparison of actual inertia characters. At both primes $g$ itself is a rotation. The two characters agree on inertia and this Frobenius, hence on the full local decomposition group. This proves (3).

The formula has the following explicit consequences, with $u$ an odd dyadic unit. Here $d$ is odd and $d\equiv1\bmod4$.

| $d\bmod8$ | Possibilities for $s=\sqrt[3]J$ |
|---|---|
| $1$ | $2u$ or $8u$ with $u\equiv1\bmod4$, or $4u$ with $u\equiv3\bmod8$ |
| $5$ | $2u$ or $8u$ with $u\equiv3\bmod4$, or $4u$ with $u\equiv7\bmod8$ |

Indeed $B(s)$ must have odd unit part $3d\bmod8$. For $s=2u$ or $8u$ the unit is $5+6u\bmod8$; for $s=4u$ it is $2+3u\bmod8$. For $s$ odd or $v_2s=4$ the unit is $5\bmod8$, and for $v_2s\ge5$ it is $1\bmod8$, excluding these cases. Potentially good reduction gives $v_2s\ge0$. These are necessary constraints on the original local invariant, not assertions of global realization.
