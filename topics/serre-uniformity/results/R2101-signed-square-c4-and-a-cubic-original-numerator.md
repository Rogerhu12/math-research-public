# R2101 — 立方分子的原曲线不能有正或负平方 $c_4$

## 1. 完整分支定理

设 $E/\mathbf Q$ 非 CM，$j(E)=m/n$ 既约，$n>0$。若 $m$ 为有符号整数立方且
$$c_4(E)\in\mathbf Q^{\times2}\cup-\mathbf Q^{\times2},$$
则对**所有**素数 $p>37$，
$$\bar\rho_{E,p}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_p). \tag{1}$$
不限制实际商域、分子或分母支撑、二三处型、$J$ 的符号及分母是否平方。

因 [R15](R15-ramification-splitting-and-cube-numerator.md) 对每个原异常 $p\equiv1\pmod3$ 迫既约分子为立方，另一直接表述为：
$$
c_4(E)\in\pm\mathbf Q^{\times2},\quad p>37,\quad p\equiv1\pmod3
\quad\Longrightarrow\quad \bar\rho_{E,p}\text{ 满射}. \tag{2}
$$
(2) 不预先假设 $m$ 立方；(1) 对 $p\equiv2\pmod3$ 也有效。$c_4$ 的这两个平方类在有理坐标变换和二次扭下不变，故不是某个特选整模型的条件。

## 2. 正平方：全部系数行和原三处约束

$c_4$ 为平方等价于 $J(J-1728)$ 为非零平方。用同一原 $J$ 写
$$
J=\frac{432(a+b)^2}{ab},\quad J-1728=\frac{432(a-b)^2}{ab},
\quad (a,b)=1,\quad ab(a+b)(a-b)\ne0.
$$
在假设原异常后，Tate 律给 $n=B^p$ 且 $2,3\nmid n$。于是
$$
i=v_2(ab)\le4,\quad j=v_3(ab)\le3,\quad
|m|=2^{4-i}3^{3-j}(a+b)^2.
$$
立方条件留下 $i=0,1,4$ 和 $j=0,3$，且
$$a+b=2z^3\ (i=0),\qquad a+b=z^3\ (i=1,4).$$
在 $2,3$ 外，$a,b$ 的各素指数都是原 $p$ 的倍数。

[Bennett–Vatsal–Yazdani，刊本](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/02082230C74B8B61E7F5916E85643E76/S0010437X04000983a.pdf/ternary_diophantine_equations_of_signature_p_p_3.pdf) 的准确三个接口如下。root 已直接核 §2 的归一化、Theorem 1.5、Corollary 3.3、Lemma 3.4、Proposition 4.1：

| 原系数行 | 真实方程及已核消费者 |
|---|---|
| $i=0$ | $x^p+3^j y^p=2z^3$，$j=0,3$；Theorem 1.5 的可能 $\alpha=1$ 例外不出现 |
| $i>0,\ j=3$ | 选含 $27$ 的一边为 $b$；Frey 曲线 $Y^2+3zXY+bY=X^3$ 的模 $p$ 降级为 $2$ |
| $i>0,\ j=0$ | 原 $E[2]$ 在 $\mathbf Q_3$ 的真实不动根迫 $2+b-3z\equiv0\pmod9$；同一 Frey 构造降级为 $18$ |

后二行的原始命题均排除 $|xy|>1$，唯一低指数例外为五、七，均不在 $p>37$ 内。这里没有把 Frey 曲线的 $p$ 挠表示认作原 $E[p]$；它只是原整数恒等式的已发表无解消费者。

### 2.1 为何对所有 $p$ 都有那个真实三进根

最后一行 $3\nmid ab$。与原 $E$ 同 $j$、同二挠场的模型是
$$E':y^2=x^3-3x+2(a-b)/(a+b).$$
其二挠符号为 $[3ab]$，所以惯性含换位。若实际 Cartan 商 $K$ 在三处未歧，则真潜好惯性在 $E[p]$ 上位于循环 Cartan；这个有限几何惯性作用在大于 $37$ 的挠点上忠实。因此其二挠作用循环且含换位，只能是 $C_2$。整个分解群正规化这个换位，故固定第三个根。

若 $K$ 在三处歧，$q\ge5$ 的正 $J-1728$ 赋值均偶，极点处商未歧，原 $p$ 处亦未歧，故 $K$ 只能是 $\mathbf Q(\sqrt{-3})$ 或 $\mathbf Q(\sqrt{-6})$。后一域已由 [R2097](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) 对全部原 $p>37$ 排除。

对 $K=\mathbf Q(\sqrt{-3})$，二处惰而 $v_2J=4-i\in\{0,3\}$。赋值零时，[R20 §6](R20-exact-quotient-field-and-small-unit-tests.md) 的同 $j$ 好二扭模型有 $a_2=-1$，直接矛盾。赋值三时，原每个二处 Frobenius 提升都是外陪集；[R1940 §§2–3](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) 允许各自取保留该提升的全歧好约化扩张，Hasse 迫真实 $\mathbf F_2$ 迹为零。

取唯一二进立方根 $t_2=2u$、$u$ 奇。真三挠分拆的旋转二号为
$$[-3(t_2^2+12t_2+144)]=[-3(u^2+6u+36)].$$
迹零且行列式二的模三 Frobenius 在 $\mathbf F_3$ 上有两个不同特征根，因此在非裂三 Cartan 外。对**每个**二处 Frobenius 提升均如此，迫该二号为唯一未歧非平类 $[5]$。然而右侧奇单位模八只能为 $3$ 或 $7$。矛盾。故三歧的两种 $K$ 都排完，三进根成立；这一步没有预设 $p\bmod4$ 或 $p\bmod3$。

令 $b\equiv1\pmod3$。若 $3\nmid z$，根模三为零，代入迫 $9\mid a-b$，进而 $b\equiv4\pmod9$；若 $3\mid z$，把根乘 $z$ 后的单位立方同余迫 $b\equiv7\pmod9$。两者都精确给 $2+b-3z\equiv0\pmod9$，完成降到 $18$ 的缺项。

### 2.2 正平方的整边界

$n=1$ 使 $|ab|\mid432$。枚举这组**有限且已证明完整**的互素因子，仅有非零立方值 $J=-216,1728$。root 独立执行整数枚举核得同一集合；下面保留可复核代码。$1728$ 为 CM。$-216$ 的模型 $y^2=x^3-3x+6$ 只在二三处可能坏，四个可能虚商都使 $23$ 惰；root 实际点数给 $a_{23}=-6$，排全部 $p>37$。由此正平方全部整、非整输入均已付清。

## 3. 负平方：原分母就是完整 $(2,6,p)$ 方程

$c_4\in-\mathbf Q^{\times2}$ 给互素正整数 $U,V$，
$$J=\frac{1728U^2}{U^2+V^2},\qquad 0<J<1728.$$
三不除 $U^2+V^2$。两者同奇时既约分子的二赋值为五，与立方条件矛盾；所以它们一奇一偶，所示分式已经既约。于是 $m=12^3U^2$ 立方迫 $U=X^3$，而 $n=U^2+V^2>1$。原 Tate 律直接给
$$V^2+X^6=B^p,\qquad V,X,B>0,\qquad(V,X)=1.$$
[Bennett–Chen，Algebra & Number Theory 6 (2012)，页709，Theorem 1](https://msp.org/ant/2012/6-4/ant-v6-n4-p04-s.pdf#page=4) 排除所有指数 $\ge3$ 的这种正本原解。root 已直接核刊本原定理。这里不遗留二三系数、整分母、局部型或类群假设。

## 4. 冻结证明、去重及继续量词

正平方源 dc62c12b75a4a01de4cd7f40205e4900de0f331f，blob fc71f77e3355e5ff861a0b61ef60bdca367ea08f，[原 note](../notes/2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md)；负平方源 6b09f9f3ab3d5bc1527b6481733834e087137254，blob 159ce49fa155f2f7739cce1cd581830f2f123778，[原 note](../notes/2026-12-07-the-negative-square-invariant-and-the-complete-two-six-denominator-equation.md)。两源均 root 全文核读，kummer 完整独审。

R2065 已排的是 $J-1728$ 的正、负平方二号支；本条是 $c_4$ 的两个平方类及真实立方分子的条件，不能将二者混同。R2100 的固定支撑短式族亦不覆盖这里任意增长的参数。一般 $c_4$ 平方类，以及 $p\equiv2\pmod3$ 且非立方分子的两个平方类，仍未全部排除。

## 5. 完整正平方证明

### A square $c_4$ and a cube numerator on the original rational curve

Let $E/\mathbf Q$ be non-CM, $p>37$ prime, and $J=j(E)=m/n$ in lowest terms with $n>0$. If $m$ is a signed integer cube and $c_4(E)$ is a rational square, then the action on $E[p]$ is surjective. In particular **every exceptional $p\equiv1\bmod3$ excludes a square $c_4(E)$**, by [R15, (1.2)](R15-ramification-splitting-and-cube-numerator.md). For $p\equiv2\bmod3$ the statement assumes only a cube numerator, with no cube condition on $n$. The quadratic Cartan field, all supports and both signs of $J$ can vary. Squareness is invariant under rational changes of Weierstrass coordinates and quadratic twist.

#### Rational parameters and the original denominator

Write $\Delta$ for the discriminant of a rational model. The identities $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ give $[J(J-1728)]=[c_4]$ in the rational squareclass group. The excluded CM values $0,1728$ let us use a rational square root of $1-1728/J$ and write
$$
 J=\frac{432(a+b)^2}{ab},\qquad J-1728=\frac{432(a-b)^2}{ab},
 \qquad (a,b)=1,\quad ab(a+b)(a-b)\ne0.                 \tag{1}
$$
Indeed take $(a-b)/(a+b)=\sqrt{1-1728/J}$. The model
$$
 E':Y^2=X^3-3X+2(a-b)/(a+b)                              \tag{2}
$$
has exactly this $j$ and the same two-division field as $E$.

Assume an exceptional prime. By [R2](R2-exact-tate-local-criterion.md), every prime dividing $n$ is $\pm1\bmod p$, and $n=B^p$, $B\in\mathbf Z_{>0}$. In particular $2,3\nmid n$. Since $(ab,a+b)=1$,
$$
 i=v_2(ab)\le4,\quad j=v_3(ab)\le3,\quad
 n=|ab|/(2^i3^j),\quad |m|=2^{4-i}3^{3-j}(a+b)^2.       \tag{3}
$$
Here and below $v$ of a signed nonzero integer means the valuation of its absolute value. We can write $a=A x^p$, $b=B' y^p$ with $A,B'>0$ coprime, $AB'=2^i3^j$, and $x,y$ signed, coprime to each other and to $6$. Thus $|xy|>1$ exactly when $n>1$.

If $i>0$, then $a+b$ is odd and the cube numerator forces $i=1$ or $4$. If $j>0$, then $3\nmid a+b$ and the cube numerator forces $j=3$. Since $3-j$ is always a multiple of three, the cube condition in (3) gives
$$
 a+b=\begin{cases}2z^3&i=0,\\ z^3&i=1,4,\end{cases}
 \qquad z\in\mathbf Z\setminus\{0\}.                    \tag{4}
$$
This includes negative sums. For $i=0$ one uses $v_2(a+b)\equiv1\bmod3$. All large primes dividing $a+b$ have valuation a multiple of three.

#### The nonintegral cases

We use Bennett, Vatsal and Yazdani, *Ternary Diophantine equations of signature $(p,p,3)$*, Compositio Math. **140** (2004), 1399–1416, Theorem 1.5, Corollary 3.3, Lemma 3.4 and Proposition 4.1. [Published article and proof](https://doi.org/10.1112/S0010437X04000983)

* If $i=0$, interchange $a,b$ as necessary. The primitive equation is $x^p+3^j y^p=2z^3$, with $j=0$ or $3$. Theorem 1.5 applies with $C=2$ and exponent one on its right-hand coefficient. Its possible exceptional pair of coefficients with the power of $3$ on the left equal to one never occurs. This excludes $|xy|>1$.
* If $i>0$ and $j=3$, choose $b$ to be the side divisible by $27$. The equation $Ax^p+B'y^p=z^3$ is primitive in the precise sense that $Ax,B'y,z$ are pairwise coprime. In the notation of the cited paper $C=1$, $v_3(B')=v_3(b)=3$, $p\nmid AB'C$. Its Frey curve $Y^2+3zXY+bY=X^3$ has residual weight two, trivial character and level $2$ by Corollary 3.3 and Lemma 3.4. Proposition 4.1 excludes this level for $p>37$, $|xy|>1$.
* Suppose $i>0$, $j=0$. We prove below that (2) has a rational two-torsion point over $\mathbf Q_3$. Replacing $(a,b,z)$ by $(-a,-b,-z)$ makes $b\equiv1\bmod3$, keeping (1) and (2) fixed. The rational root gives the following congruence for the auxiliary Frey curve:
$$
                         2+b-3z\equiv0\bmod9.               \tag{5}
$$
If $3\nmid z$, then $a\equiv b\equiv1\bmod3$. The monic cubic in (2) is integral over $\mathbf Z_3$ with reduction $X^3$. Its rational root belongs to $3\mathbf Z_3$; inserting it shows $a-b\equiv0\bmod9$. Now $z\equiv-1\bmod3$, $2b\equiv z^3\equiv-1\bmod9$, hence $b\equiv4\bmod9$. If $3\mid z$, multiply the rational root by $z$. It solves $X^3-3z^2X+2(a-b)=0$, and belongs to $\mathbf Z_3^\times$. Since $a+b=z^3\equiv0\bmod{27}$, its cube is $4b\bmod9$. Unit cubes are $\pm1\bmod9$, so $b\equiv7\bmod9$. Both cases prove (5). This time $\operatorname{rad}^{*}(AB')=2$ and (5) makes the three-part of the residual conductor $9$ in Corollary 3.3. Lemma 3.4 gives level $18$ and Proposition 4.1 again gives $|xy|=1$. The exceptional exponents five and seven in that proposition lie outside the statement. None of these steps identifies the Frey representation with $E[p]$.

#### Why the original cubic has a root at three

In the final case $3\nmid ab$. The quadratic sign of the three roots of (2) is the squareclass $[J-1728]=[3ab]$, ramified at $3$. Thus the image of inertia on these roots contains a transposition. If its image is of order two, the entire decomposition group normalizes this transposition in $S_3$ and fixes its remaining root. This already proves the local assertion whenever $p\equiv1\bmod3$: $E$ is potentially good at $3$ and its geometric inertia acts faithfully on $E[p]$. Indeed the finite geometric group embeds on the prime-to-three Tate module and reduction modulo $p>37$ is injective on this group (its order divides $24$). Its $p$-image is in the determinant-one part of the nonsplit normalizer, of order $2(p+1)$, prime to three.

For arbitrary $p$, let $K$ be the actual imaginary quadratic Cartan quotient. If $K$ is unramified at three, geometric inertia acts through the cyclic Cartan on $E[p]$ and hence its image on $E[2]$ is cyclic. This again gives the transposition case. Suppose instead that $K$ ramifies at three. Formula (1) excludes every prime $q\ge5$ from ramification in $K$. At $q=p$ the field is unramified by [R5](R5-quadratic-self-twist-and-inertness.md). At $q\mid n$, Tate projective inertia is trivial by R2. At the remaining $q\ne p$ one has $v_q(J-1728)$ even by (1). For a potentially good elliptic curve at $q\ge5$, an inertia element outside the Cartan has determinant one and square $-1$, hence order four. The finite tame geometric group is cyclic of order dividing $4$ or $6$. Order four would make $v_q(\Delta)$ odd by the tame formula $12/(12,v_q(\Delta))$, whereas $J-1728=c_6^2/\Delta$ gives even valuation. Consequently $K=\mathbf Q(\sqrt{-3})$ or $\mathbf Q(\sqrt{-6})$. [R2097](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) excludes the second field for every original $p>37$.

In the first field two is inert, and (3) gives $v_2(J)=4-i\in\{0,3\}$. Neither value is possible. If $v_2(J)=0$, the good local quadratic twist in [R20, §6](R20-exact-quotient-field-and-small-unit-tests.md) has trace $-1$ over $\mathbf F_2$, but an inert Frobenius in the normalizer has trace zero. If $v_2(J)=3$, every lift of Frobenius at two lies outside the Cartan. Each lift is a genuine degree-one Frobenius on a good model over a finite totally ramified extension as proved in [R1940, §§2–3](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). Its trace is zero modulo $p$ and thus exactly zero by Hasse. Write $t_2^3=J$ in $\mathbf Q_2$, $t_2=2u$ with $u$ odd. The rational partition of the four three-torsion lines has quadratic rotation character of squareclass $-3(t_2^2+12t_2+144)$, by the explicit resolvent of R1940 §3. The trace-zero Frobenius lifts on $E[3]$ have two distinct eigenvalues in $\mathbf F_3$, so every one is outside the nonsplit three-Cartan. Their common negative character forces it to be the unramified quadratic character of squareclass $5$. But the displayed radicand divided by $4$ is congruent to $3$ or $7$ modulo eight. This contradiction excludes ramification in $K$ at three in the final case. Only the trace-zero implication at an **already inert** dyadic prime is used here, for both congruence classes of $p$ modulo four.

#### The integral boundary

If $n=1$, formula (3) gives $|ab|\mid432$. The complete list of nonzero integer cubes $432(a+b)^2/(ab)$ with $(a,b)=1$ is $-216,1728$. For reproducibility the following exact integer operations perform the entire bounded calculation; the bound $|J|\le432(432+2+1)<60^3$ follows from (1) and $1/432\le|a/b|\le432$.

~~~python
from math import gcd

cubes = {t**3 for t in range(-60, 61) if t}
values = set()
for prod in range(1, 433):
    if 432 % prod:
        continue
    for a in range(1, prod + 1):
        if prod % a or gcd(a, prod // a) != 1:
            continue
        for b in (prod // a, -(prod // a)):
            j = 432 * (a + b)**2 // (a * b)
            if j in cubes:
                values.add(j)
assert values == {-216, 1728}
q = 23
square_residues = {x*x % q for x in range(1, q)}
character_sum = 0
for x in range(q):
    v = (x**3 - 3*x + 6) % q
    if v:
        character_sum += 1 if v in square_residues else -1
assert -character_sum == -6
~~~

The value $1728$ is CM. For $J=-216$ use $Y^2=X^3-3X+6$, of discriminant $-13824$, good outside $2,3$. Its twists have the same projective image and quadratic Cartan quotient; the latter must be one of $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$. The prime $23$ is inert in all four. Its actual trace $-6$ contradicts the required zero modulo $p>37$. This also covers every exceptional prime when $J$ itself is a rational cube and the reduced denominator is one.

The generalized Fermat arguments in the earlier [R19 literature note](../notes/2026-11-12-fermat-literature-and-quadratic-factorization-resume2.md) concern the fixed Gaussian congruence and the specialized equation $X^3-27W^2=cZ^p$. The present proof uses two rational linear factors on the full square-$c_4$ locus and the rational root on the actual original curve at three.

## 6. 完整负平方证明

### Negative-square $c_4$ is impossible for every original curve with a cubic reduced numerator

Let $E/\mathbf Q$ be non-CM and let an exceptional prime $p>37$ have image in the normalizer of a nonsplit Cartan. Write $J=j(E)=m/n$ in lowest terms with $n>0$. If $m$ is an integer cube, then
$$
                            c_4(E)\notin-\mathbf Q^{\times2}.        \tag{1}
$$
This applies to every exceptional $p\equiv1\bmod3$, by [R15, §§5–6](R15-ramification-splitting-and-cube-numerator.md). It permits any sign field of $E[2]$, any Cartan field and any denominator. The assertion is independent of the rational model: an admissible change of variables multiplies $c_4$ by a fourth power and a quadratic twist multiplies it by a square.

Indeed, as $J\ne0,1728$, the standard invariant identity gives
$$
              \frac{J}{J-1728}=\frac{c_4^3}{c_6^2}.
$$
If $c_4\in-\mathbf Q^{\times2}$, take positive relatively prime integers $U,V$ with this ratio equal to $-(U/V)^2$. The original invariant then satisfies
$$
                          J=\frac{1728U^2}{U^2+V^2}.
$$
In particular $0<J<1728$. The denominator on the right is relatively prime to $U$. It is also prime to $3$: a sum of two squares divisible by $3$ has both entries divisible by $3$. If $U,V$ are both odd, their two squares sum to $2\bmod 8$, and $v_2J=5$. The reduced numerator then has valuation five at two, contrary to its being a cube. This parity exclusion uses only the numerator hypothesis.

Consequently one of $U,V$ is even. The displayed fraction is now in lowest terms, since $U^2+V^2$ is odd and prime to both $3$ and $U$. Thus $m=12^3U^2$ and $n=U^2+V^2$. The first identity and the numerator hypothesis imply $U=X^3$ for a positive integer $X$. The second gives $n>1$. The original Tate denominator criterion says $n=B^p$ with $B>1$ an integer. We have obtained
$$
                           V^2+X^6=B^p,\qquad \gcd(V,X)=1 .
$$
Theorem 1 of Michael A. Bennett and Imin Chen proves that $a^2+b^6=c^n$ has no solution in positive integers with $\gcd(a,b)=1$ for any integer $n\ge3$. It applies with precisely the original denominator exponent and no residual factor of $2$ or $3$. This proves (1). [Bennett and Chen, *Multi-Frey $\mathbf Q$-curves and the Diophantine equation $a^2+b^6=c^n$*, Algebra & Number Theory 6 (2012), p. 709, Theorem 1](https://msp.org/ant/2012/6-4/ant-v6-n4-p04-s.pdf#page=4). [Original denominator criterion](R2-exact-tate-local-criterion.md).

The conductor and class-group discussion in the [earlier Fermat literature note](../notes/2026-11-12-fermat-literature-and-quadratic-factorization-resume2.md) concerns different signatures and the restricted Frey curves of R19. The present application needs the complete $(2,6,n)$ theorem. It complements the positive-square argument using the signature $(p,p,3)$; no local root-number or level-lowering hypothesis from that argument is needed here.
