# R2104 — 本原短方程的实际二次商与任一系数的幂次排除

## 1. 完整量词

设整数 \(A,B\) 互素，\(E:y^2=x^3+Ax+B\) 非奇异且非CM。对任一素数 \(p>37\)，如果存在一个系数 \(C\in\{A,B\}\) 满足
\[
                 p\mid v_q(C)\qquad\text{对每一个素数 }q\ge5,
                 \tag{2104.1}
\]
则 \(\rho_{E,p}\) 满射到 \(\mathrm{GL}_2(\mathbf F_p)\)。\(A,B\) 的符号、奇偶以及在 \(2,3\) 的赋值均任意；另一个系数除与它互素之外不受限制。全部有理二次扭同样成立。

特别地，只要任一个系数是非零带号的 \(2^a3^b\)，所有 \(p>37\) 均满射。一般条件(2104.1)逐个 \(p\) 使用，不能把任意系数自动写成所需幂次。该结论不覆盖所有非本原短式，也没有消去一般系数的变化支撑。

这一整组证明把奇常数、奇线性系数、偶常数的两种实际Cartan域和全部单位边界放在同一母定理；不另把其中 \(B=\pm1\) 等族登记为独立原则。

### 1.1 不依赖所选短式的判据

对任意有理 \(J\notin\{0,1728\}\)，把
\[
             -\frac{27J}{4(J-1728)}=\frac{m_0}{n_0}
\]
约分，\(n_0>0\)。它所在的有理二次扭类含一个本原整短式，当且仅当 \(m_0=a^3,\ n_0=b^2\)，其中 \(a\in\mathbf Z\)、\(b>0\)。此时 \((a,b)=1\)，\(y^2=x^3+ax+b\) 正是所需代表。

所以，只要这一立方／平方判据成立，且全部 \(q\ge5\) 的 \(v_q(m_0)\) 为 \(3p\) 的倍数，或全部 \(v_q(n_0)\) 为 \(2p\) 的倍数，就有满射。这里只检查分子在6外为立方、却不检查 \(m_0\) 的全部立方和 \(n_0\) 的全部平方，是不足的。

## 2. 全部本原短式的实际商

若某个 \(p>37\) 真异常，原Cartan商 \(K\) 只能是 \(\mathbf Q(i)\) 或 \(\mathbf Q(\sqrt{-3})\)，由下表强制；表中的行是必要条件，并不声称存在异常曲线。偶 \(B\) 时写 \(v=B/2,\ T=A^3+27v^2\)。

| 原系数 | 附加必要条件 | 实际 \(K\) |
|---|---|---|
| \(B\) 奇 | \(3\mid A,\ v_3(4(A/3)^3+B^2)\in\{0,2\}\) | \(\mathbf Q(\sqrt{-3})\) |
| \(2\parallel B\) | \(A\equiv1\pmod8\) | \(\mathbf Q(\sqrt{-3})\) |
| \(2\parallel B\) | \(A\equiv5\pmod8,\ T\equiv24\pmod{32}\) | \(\mathbf Q(i)\) |
| \(4\parallel B\) | 全部异常均已排除 | — |
| \(8\mid B\) | — | \(\mathbf Q(i)\) |

此外，即使 \((A,B)\ne1\)，当 \(A\) 奇、\(4\parallel B\)，且每个奇公共素因子都为 \(1\) 或 \(3\bmod8\) 时，也对全部 \(p>37\) 满射。此处是由原二处的平方类 \(3\) 与实际可分歧支撑矛盾，不借另一个非异常曲线的局部数据。

## 3. 同一个辅助谱与实际有限证书

主证明仅用已经直接核读的 Bennett–Skinner §2、Corollary 3.1、Lemmas 2.1、3.2–3.3，以及 Bennett–Vatsal–Yazdani Theorem 1.5、Corollary 3.3、Lemma 3.4。每一个使用层下降的式子都核了系数乘变量的两两互素、\(|ab|>1\) 和残特征处权二条件。单位情形另付完整整数证明。偶系数的统一结论保留三种实际辅助谱：

| 消费者 | 剩余辅助层 | 真原小素给的矛盾 |
|---|---:|---|
| Eisenstein商、线性系数幂次 | \(24\) | 原超奇异 \(5\) 迫线性变量被 \(5\) 整除；辅助在 \(5\) 乘性，所需 \(\pm6\) 与唯一新形的 \(-2\) 不符 |
| Gaussian商、线性系数幂次 | \(96\) | 原超奇异 \(7\) 迫平方变量被 \(7\) 整除；真辅助迹为 \(0\)，两新形迹为 \(\pm4\) |
| Gaussian商、常数幂次 | 各层整除 \(162\) | 原超奇异 \(7\) 迫幂变量被 \(7\) 整除；辅助乘性所需 \(\pm8\)，全部相应新形的 \(a_7\) 均为绝对值至多 \(5\) 的整数 |

Eisenstein商剩余的常数行只需 \(18\) 或 \(54\)；前者空间零，后者的两 \(a_5=\pm3\) 与真辅助 \(a_5=0\) 冲突。

root 已从 [Cremona 原书 Table 1，54/96/162行](https://johncremona.github.io/book/fulltext/table1.pdf) 亲读模型；并对下列原始系数实际逐点重算，而非抄一个输出标签：

| 层与代表 | \([a_1,a_2,a_3,a_4,a_6]\) | \(a_5\) | \(a_7\) |
|---|---|---:|---:|
| 54a | \([1,-1,0,12,8]\) | \(3\) | \(-1\) |
| 54b | \([1,-1,1,1,-1]\) | \(-3\) | \(-1\) |
| 96a | \([0,1,0,-2,0]\) | \(2\) | \(-4\) |
| 96b | \([0,-1,0,-2,0]\) | \(2\) | \(4\) |
| 162a | \([1,-1,0,-6,8]\) | \(-3\) | \(-4\) |
| 162b | \([1,-1,1,-5,5]\) | \(0\) | \(2\) |
| 162c | \([1,-1,0,3,-1]\) | \(0\) | \(2\) |
| 162d | \([1,-1,1,4,-1]\) | \(3\) | \(-4\) |

一般 Weierstrass 点数按所有 \(x,y\in\mathbf F_q\) 直接检查
\(y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6\)，另加无穷远点。层 \(81\) 的唯一共轭轨系数域为 \(\mathbf Q(\sqrt3)\)，其真实展开有 \(a_7=2\)；root 已直接核 [81.2.a.a 的展开](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/81/2/a/a/)。

谱的完备性还由标准亏格及旧空间递推独立计算：\(g(24),g(27),g(32),g(48),g(54),g(81),g(96),g(162)\) 分别为 \(1,1,1,3,4,4,9,16\)；新维数分别为 \(1,1,1,1,2,2,2,4\)。这里用
\[
g(N)=1+\frac{[\mathrm{SL}_2(\mathbf Z):\Gamma_0(N)]}{12}
-\frac{e_2(N)}4-\frac{e_3(N)}3-\frac12\sum_{d\mid N}\varphi((d,N/d)),
\quad
g(N)=\sum_{M\mid N}\tau(N/M)\dim S_2^{\rm new}(M).
\]
原表的有理同源类数已经填满 \(27,54,96,162\) 的各新空间；层 \(81\) 的一个二次共轭轨填满其二维空间。因此没有遗漏需要另外估计的非有理 \(a_7\)。这些是固定辅助空间的证明证书，没有扩扫原异常素数。

## 4. 有效固定支撑及真实Hecke行列式

线性母稿还给出一个较广的定量消费者。在奇 \(B\) 的实际Eisenstein行，记 \(A=3u\)，\(P_0\) 为同一原曲线所选实际异常素数的无重复乘积，并令
\[
       S=\prod_{\substack{q\ge5\\P_0\nmid v_q(u)}}q .
\]
同一整数 Hecke 空间 \(S_2(\Gamma_0(24S))\) 足够容纳所有相应层降系统。若 \(q\mid u,\ P_0\mid v_q(u)\)，则原乘积的素于 \(q\) 部分整除
\[
       \det\big((q+1)^2-T_q^2\mid S_2(\Gamma_0(24S))\big)>0 .
\]
它至多为 \((q+1)^{2\dim S_2(\Gamma_0(24S))}\)。残特征整除系数时使用 BS Lemma 3.3 恢复的因子已经在 \(S\) 中；不得忽略该项。这个断言只涉及 \(P_0\)，没有擅自升为最高整层的 \(P\)。

结合 [R2099](R2099-two-effective-support-bounds-with-no-denominator-primes.md) 的固定支撑有效界：对任一固定有限素数集 \(T\) 可有效取一个整数 \(M_T\)，使本原短式的任一系数支撑于 \(T\cup\{2,3\}\)、在 \(6\) 外全部估值为 \(M_T\) 的倍数时，对所有 \(p>37\) 满射；另一个系数仍任意。这是已有有效支撑原则与(2104.1)的直接结合，不把原 \(T\) 无界时误报为绝对一致界。

## 5. 冻结源与全文证明

局部与奇常数母稿固定于提交 `a40d9491fd66be31cf0a6d36b44f47e85514acea`，blob `7a427999115ab76bd5f6691abd7951e3c3c327d6`；任一系数完整升级固定于 `27dad2a0e51b543d6ce2d553d58ad59e8c7a98f0`，blob `76b05d756749c37e75e6cd6b3f6733c39aa0b130`。root 对两份全文、原始定理接口和上列固定证书逐项核查，height/global/kummer 对相应母稿交叉独核。下面保留两稿完整证明；局部原理引用既有结果时不重复编号。

### Surjectivity on primitive short equations with an odd perfect-power constant term

Let $A,B$ be relatively prime integers, $B$ odd, and let
$$
                         E_{A,B}: y^2=x^3+Ax+B
$$
be nonsingular and non-CM. For every prime $p>37$ for which $B$ is a signed $p$-th power in $\mathbf Z$, the mod-$p$ representation of $E_{A,B}$ is surjective. The same holds for every quadratic twist of these curves. In particular every non-CM member of $y^2=x^3+Ax+1$, $A\in\mathbf Z$, and every quadratic twist has full mod-$p$ image at **every** $p>37$. The value $-1$ in place of $1$ is included. There is no condition on the reduced numerator of $j$.

We first recall the geometric local reduction, which applies to every odd $B$ coprime to $A$, independently of whether $B$ is a perfect power. Assume for contradiction that $p>37$ is exceptional. By the established reduction to the nonsplit Cartan normalizer let $K$ be its actual imaginary quadratic Cartan quotient, unramified and inert at $p$. Write
$$
 \Delta=-16(4A^3+27B^2),\qquad
 J=\frac{6912A^3}{4A^3+27B^2}.
$$
At two, $v_2(\Delta)=4$ and $v_2(J)=8+3v_2(A)>0$. The given integral model is minimal there since $v_2(\Delta)<12$. Any field of good reduction of ramification degree $e$ must have $12\mid4e$. Thus the actual finite geometric inertia has order divisible by three, and its projective image also contains an element of order three. Indeed the only geometric automorphisms becoming scalar modulo $p>37$ are $\pm1$ (a scalar inertia matrix has determinant one and reduction on this finite automorphism group is faithful). The projective group embeds in $A_4$, the geometric automorphism group modulo $\{\pm1\}$ of a supersingular elliptic curve in residue characteristic two. It also embeds in the actual dihedral projective $p$-normalizer, whose cyclic rotations contain a unique subgroup of order three. Thus this subgroup is normal in projective inertia. Its normalizer in $A_4$ is itself. Consequently projective inertia is precisely this group of three rotations and $K$ is unramified at two.

At $q\ge5$ away from $p$, every bad prime divides $4A^3+27B^2$ and divides neither $A$ nor $B$ by primitivity. It is a pole of $J$, and its original Tate projective inertia is trivial. At good primes the quotient is unramified as well. Together with the original local theorem at $p$ this shows that $K$ must ramify at three only, whence $K=\mathbf Q(\sqrt{-3})$. In particular the possible $p$ has $p\equiv2\bmod3$. If $3\nmid A$ the original model is already good at three, which is impossible. Write $A=3u$; then $3\nmid B$.

Put $T=4u^3+B^2$. It is odd, coprime to both $u$ and $B$, and $J=6912u^3/T$. If $3\mid T$ then $3\nmid u$. The prime-to-six part of $|T|$ is exactly that part of the reduced denominator of $J$. Also $j=v_3(T)\le3$, since otherwise three itself would be a denominator prime, contrary to the Tate denominator law for $p>37$. Hence for a nonzero signed integer $Z$ prime to six
$$
                            T=3^j Z^p.
$$
The original model has $v_3(\Delta)=3+j$. Ramification of $K$ at three forces the sign character of the actual three roots of the two-division polynomial to ramify there, by the odd-prime ramification inclusion of R1318. This can also be seen directly. The curve is potentially good at three, and a geometric inertia element outside the Cartan has determinant one and square $-1$ on $E[p]$. The finite geometric inertia group acts faithfully on this prime-to-three Tate marking modulo $p$, so the same automorphism has square $[-1]$ on the full two-adic Tate module. An integral automorphism that reduced to the identity modulo two would have square equal to the identity modulo four. Therefore its image on $E[2]$ is a nontrivial involution, which gives a transposition of the three nonzero points. The squareclass of their polynomial discriminant is that of $\Delta$. At the odd prime three ramification of this quadratic character is equivalent to an odd valuation. It follows that $3+j$ is odd, or
$$
                                  j=0\ \text{or}\ 2.                    \tag{1}
$$

Now take $B=b^p$. The actual equation of integers is
$$
                     (-b^2)^p+3^j Z^p=2^2u^3 .                         \tag{2}
$$
The three variables $-b^2,Z,u$ are nonzero and pairwise coprime. The point with $u=0$ has $j$-invariant zero and was excluded at the outset. Theorem 1.5 of Bennett, Vatsal and Yazdani, *Ternary Diophantine equations of signature $(p,p,3)$*, Compositio Math. **140** (2004), 1399–1416, applies with right coefficient $C^\beta=2^2$ and left three-exponent (1). For $p>37$ its only possible exceptional coefficient pattern at $C=2$ has left three-exponent one, which (1) excludes. Thus (2) implies $|b^2 Z|=1$. Here $B=\pm1$, $Z=\pm1$. For $j=0$ the resulting equation $4u^3+1=\pm1$ has no nonzero integral solution. For $j=2$, $4u^3+1=\pm9$ also has none. This proves the theorem. Quadratic twisting preserves the projective representation; a surjective image on $\mathrm{GL}_2(\mathbf F_p)$ remains full after a quadratic twist, since the determinant is unchanged and the commutator $\mathrm{SL}_2(\mathbf F_p)$ is perfect for these $p$.

The dyadic rotation argument and the odd-prime ramification inclusion are existing local restrictions. The new exclusion combines the forced ramification of the same $K$ at three with (2), which removes the exceptional coefficient pattern of the published theorem. The [positive square-$c_4$ result](../notes/2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md) instead assumes a cube numerator and uses an original rational two-torsion point over $\mathbf Q_3$ in one of its cases. The [six Eisenstein divisors](../notes/2026-12-07-six-eisenstein-primitive-divisors-for-a-rational-cube-c6.md) treat the separate locus where $c_6$ is a rational cube, including constant term two.

[Bennett, Vatsal and Yazdani, published article](https://doi.org/10.1112/S0010437X04000983).


#### The Cartan field on all primitive integral short equations

The same ramification argument, together with the full [dyadic classification](../notes/2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md), determines the only possible field without assuming any power condition on either coefficient. Keep $\gcd(A,B)=1$. For even $B$ write $v=B/2$ and $T_2=A^3+27v^2$. The complete list of necessary alternatives is
$$
\begin{array}{c|c|c}
 \text{coefficient condition}&\text{additional necessary conditions}&K\\ \hline
 B\ \text{odd}&3\mid A,\quad v_3(4(A/3)^3+B^2)\in\{0,2\}&\mathbf Q(\sqrt{-3})\\
 2\parallel B& A\equiv1\bmod8 &\mathbf Q(\sqrt{-3})\\
 2\parallel B& A\equiv5\bmod8,\quad T_2\equiv24\bmod32 &\mathbf Q(i)\\
 4\parallel B&\text{no original exception}&\\
 8\mid B&&\mathbf Q(i).
\end{array}                                                               \tag{3}
$$
Consequently every original exception on a primitive short equation has $K=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$, with the particular field determined at two. Conditions in the table are necessary.

To verify this, at every $q\ge5$ the preceding good-or-pole argument applies also when $B$ is even. Thus the only possible imaginary fields are $\mathbf Q(\sqrt{-d})$, $d=1,2,3,6$. At two none splits, and only $d=3$ is unramified. For $2\mid B$, $A$ is odd, $J=1728A^3/T_2$, and when $T_2$ is odd we have $v_2(J)=6$. Write $s=\sqrt[3]{J}=4u$ in $\mathbf Q_2$. The unit cube map is the identity modulo eight, so $u\equiv27A^3/T_2\bmod8$. For $4\parallel B$ this is $7$, and for $8\mid B$ it is $3$. The necessary order-eight inertia row gives
$$
                 K_2=\mathbf Q_2(\sqrt{-3(u^2+3u+9)}).
$$
The radicand has squareclass $3$ in the first case and $7$ in the second. None of the four possible fields has dyadic squareclass $3$, and only $\mathbf Q(i)$ has squareclass $7$.

If $2\parallel B$, $T_2$ is even and $b_0=v_2(J)=6-v_2(T_2)\le5$. By the original denominator criterion $b_0\ge0$. The dyadic table allows only $0,3,4$ in this interval, and $0$ would force a split prime at two. If $b_0=4$, the same table gives inertness and thus $K=\mathbf Q(\sqrt{-3})$. The condition $4\parallel T_2$ is equivalent to $A\equiv1\bmod8$. For $b_0=3$ write $s=2u$. The order-eight formula now gives squareclass $-3(u^2+6u+36)$, equal to $7$ for $u\equiv1\bmod4$ and to $3$ for $u\equiv3\bmod4$. Only $7$ can occur. Here $A\equiv5\bmod8$ and $u\equiv27A^3/(T_2/8)\bmod4$, giving $T_2\equiv24\bmod32$ as asserted.

The row $4\parallel B$ also yields a complete exclusion with common factors. Let $A$ be odd, $v_2(B)=2$, and suppose every odd prime dividing both $A$ and $B$ is $1$ or $3$ modulo eight. At every prime $q\ge5$ outside this common support a bad prime is still a pole. The same dyadic calculation gives $K_2=\mathbf Q_2(\sqrt3)$. For $K=\mathbf Q(\sqrt{-d})$ with positive squarefree $d$ this requires $d$ odd and $d\equiv5\bmod8$. Its prime support is contained in three and the odd common primes, whose products can only be $1$ or $3$ modulo eight. This contradiction proves surjectivity for all $p>37$. It applies, for example, to every odd $A$ and $B=4$.

#### An even constant with unrestricted powers of two and three

Suppose $(A,B)=1$, $4\mid B$, $3\nmid A$, and the prime-to-six part of $|B|$ is a $p$-th power. Then $E_{A,B}[p]$ likewise has full image for every $p>37$ satisfying this power condition. This includes coefficients divisible by arbitrarily high powers of two and three. In fact $T_2=A^3+27(B/2)^2$ is now odd, prime to three and coprime to $A$. Thus $|T_2|$ is exactly the original reduced denominator and $T_2=Z^p$ for a signed $Z$. Write
$$
      27(B/2)^2=C_0 Y^p,\qquad C_0=2^\ell3^h,\quad
         0\le\ell,h<p,\qquad Y>0 .
$$
There is a primitive solution
$$
                    Z^p+C_0(-Y)^p=A^3 .
$$
Here all products consisting of each variable and its corresponding coefficient are pairwise coprime, since $3\nmid A$, $B$ is even and $(A,B)=1$. At three the valuation of $C_0Y^p$ is $3+2v_3(B)\ge3$. In Bennett–Vatsal–Yazdani Corollary 3.3 the residual factor at three is one if $h=3$. Otherwise this valuation exceeds three and the factor is three. Only two may divide the remaining prime-to-three radical of the coefficients. Thus the residual level belongs to $\{1,2,3,6\}$ and Proposition 4.1 excludes $|ZY|>1$ at $p>37$.

For completeness even the integral alternative $|Z|=1$ is impossible here. It would give a rational point of nonzero ordinate on one of $y^2=x^3\pm27$: take $x=-3A$, $y=27B/2$ and use $A^3+27(B/2)^2=\pm1$. Both curves have rank zero. The usual rational $3$-isogeny $y^2=x^3+d\to y^2=x^3-27d$ reduces this to $d=\pm1$. After translating their rational two-torsion point the latter curves have equations $y^2=x^3\pm3x^2+3x$ with two-isogenous mates having coefficients $\mp6,-3$. In the elementary two-isogeny descent the first squareclass images are $\{1,3\}$ (the real $x$ coordinate is nonnegative, and the two-torsion point supplies $3$). On either mate the image contains $-3$ and is supported on $-1,3$. It cannot contain $-1$: the homogeneous equation would be $n^2=-u^4\mp6u^2v^2+3v^4$ with coprime $u,v$. Modulo three this forces $3\mid u$, leaving odd three-adic valuation one on the right. Thus both descent images have order two, giving rank zero. For $y^2=x^3\pm27$ the good reductions at five and eleven have orders six and twelve, since cubing is bijective there. Rational torsion consequently has order dividing six. The three-division polynomial $3x(x^3\pm108)$ has no rational abscissa other than zero, where the ordinate would square to $\pm27$. There is no rational three-torsion. The only rational affine points are therefore two-torsion with zero ordinate, as required.


### A perfect power in either coefficient of a primitive short equation

For any coprime nonzero integers $A,B$ let $E_{A,B}:\ Y^2=X^3+AX+B$ be nonsingular and non-CM. Let $p>37$ be prime. If some single $C\in\{A,B\}$ satisfies $p\mid v_q(C)$ at every $q\ge5$, then $\bar\rho_{E_{A,B},p}$ is surjective. Both coefficients may have either sign and the constant term may be even or odd. In particular every non-CM member with $A=\pm2^h3^t$ and arbitrary $B$ coprime to $A$ has surjective mod-$p$ representation simultaneously for every $p>37$. This includes the two families $Y^2=X^3\pm X+B$ with unrestricted integral $B$ subject to nonsingularity and the non-CM hypothesis.

We prove the linear-coefficient assertion for odd and even constant terms, including a determinant for partially unrestricted valuations. The final section treats the constant-coefficient alternative.

Let $p>37$ be prime. Take nonzero signed integers $u,B$ with $\gcd(3u,B)=1$ and $B$ odd, and assume that
$$
                    E:\quad Y^2=X^3+3uX+B
$$
is nonsingular and non-CM. If $p\mid v_q(u)$ for every $q\ge5$, then $\bar\rho_{E,p}$ is surjective. This includes $u=\pm2^h3^t y^p$ for arbitrary $h,t\ge0$ and arbitrary signed $y$ prime to six. The odd constant $B$ need only satisfy the indicated coprimality. The same conclusion holds for every quadratic twist.

Here is a simultaneous form when some valuations do not have the indicated divisibility. Let $P_0$ be the squarefree product of any finite nonempty set of actual exceptional primes $p>37$ for this one $E$, and define
$$
 S=\prod_{\substack{q\ge5\\P_0\nmid v_q(u)}} q,\qquad
 m(S)=\dim S_2(\Gamma_0(24S)).
$$
For every $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the part of $P_0$ coprime to $q$ divides
$$
    \det\big((q+1)^2-T_q^2\mid S_2(\Gamma_0(24S))\big)
    \quad\text{and hence is at most } (q+1)^{2m(S)}.                  \tag{1}
$$
In particular $5\mid u$ for every such curve. If $P_0\mid v_5(u)$, then $P_0\le36^{m(S)}$. This estimate depends only on the primes where divisibility of the linear coefficient fails. It uses the distinct residual primes once; (1) asserts no congruence of higher depth.

#### The original curve at two, three and five

Suppose the mod-$p$ image lies in the nonsplit Cartan normalizer. The original calculation before the perfect-power hypothesis on the constant in [the primitive short-equation note](../notes/2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) gives
$$
                  B^2+4u^3=3^j Z^p,\qquad j\in\{0,2\},\qquad
                               \gcd(Z,6uB)=1.                           \tag{2}
$$
Here $Z$ is a nonzero signed integer. Indeed the original model has discriminant $-432(B^2+4u^3)$ and $J=6912u^3/(B^2+4u^3)$. Its minimal discriminant valuation at two is four. Its finite projective inertia contains a three-cycle and embeds both in the original projective dihedral group and in $A_4$, the supersingular geometric automorphism group modulo its signs. The rotation subgroup of order three is unique in the dihedral group and is self-normalizing in $A_4$. This makes the Cartan character unramified at two. Every prime $q\ge5$ dividing the discriminant is a true pole by primitivity. On the Tate model projective inertia is unipotent, hence has trivial image in the original nonsplit normalizer at a pole. The Cartan quotient is unramified at $p$. Its imaginary quadratic field is thus $\mathbf Q(\sqrt{-3})$, ramified at three. By R1318 the two-torsion sign is then ramified at three, so $3+v_3(B^2+4u^3)$ is odd. A positive valuation of $B^2+4u^3$ at three forces $3\nmid u$, and R2 excludes a pole at three, so this valuation is at most three. The other valuations of this odd integer are those of the original reduced denominator and are multiples of $p$. This proves (2). If $3\mid u$, then $j=0$.

At five the original model has good reduction. A bad prime five would be a pole, contrary to R2 for $p>37$. The Frobenius of five lies outside the nonsplit Cartan because five is inert in $\mathbf Q(\sqrt{-3})$. Its trace is zero modulo $p$, hence zero as an integer by the Hasse bound. The Hasse invariant of $Y^2=X^3+3uX+B$ modulo five is the coefficient of $X^4$ in $(X^3+3uX+B)^2$, namely $6u$. Supersingularity forces $5\mid u$ and primitivity yields $5\nmid B$. This original local step applies before any descent on the linear coefficient.

#### An auxiliary equation of signature $(p,p,2)$

For a chosen $p\mid P_0$ write $h=v_2u,\ t=v_3u$ and $u=2^h3^t c y^p$, where $c$ is positive, $p$-power-free, supported away from six, and $y$ is a signed integer prime to six. There can be primes common to $c$ and $y$. Set $a_0=2+3h$, $b_0=3t$, and reduce the exponents prime by prime to write
$$
             2^{a_0}3^{b_0}c^3=A_2 w^p,\qquad
             A_1=3^j,\qquad Y=-wy^3 .
$$
Here $A_2>0$ is $p$-power-free and $w>0$. Then (2) gives
$$
                            A_1 Z^p+A_2 Y^p=B^2 .                        \tag{3}
$$
The three entries $A_1Z,A_2Y,B$ are pairwise coprime; this uses (2) and $jt=0$. At primes at least five, $A_2$ is supported on $S$ since $3$ is invertible modulo $p$. An exceptional $p$ that divides $A_2$ is itself a divisor of $S$. At any prime $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the even term $A_2Y^p=-4u^3$ is divisible by $q$ while $q\nmid A_2$; in particular $q\mid Y$ and $|ZY|>1$. This last fact supplies the nontriviality condition in level lowering.

If $h=1$, then $v_2J=11$, excluded by the [original dyadic classification](../notes/2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md). For $h\ge2$, the whole even term has valuation $2+3h\ge8$. With the sign of $B$ chosen as in Bennett–Skinner, §2(v), the Frey curve has multiplicative reduction at two. For $h=0$, the even coefficient has valuation exactly two; both variables are odd, and the sign of $B$ can be chosen as in §2(iii). Lemma 2.1(b) in that case gives a factor of four or eight at two, including the radical factor. At odd primes Lemma 3.2 leaves only primes dividing $A_1A_2$, each with conductor exponent one. Lemma 3.3 supplies a weight-two newform $g$ of trivial character and level dividing $24S$. If $p\mid A_2$ it restores one factor of $p$ to the prime-to-$p$ conductor, already available in $S$. If $p\nmid A_1A_2$, no restoration is required. The conductor includes only the indicated $p$-power-free coefficients; a prime transferred to $Y$ contributes no new odd factor. [Bennett and Skinner, §§2–4](https://doi.org/10.4153/CJM-2004-002-2)

#### A single Hecke operator

At each $q$ in (1) the auxiliary Frey curve has multiplicative reduction by Bennett–Skinner Lemma 2.1(b). For $p\ne q$ its mod-$p$ representation is unramified there and has trace $\pm(q+1)$ modulo $p$ on Frobenius, by the Tate description. By level lowering this is $a_q(g)$ modulo a prime of its coefficient field over $p$. View $g$ as an oldform if necessary in $S_2(\Gamma_0(24S))$. For every such $p$ the integer determinant in (1) therefore vanishes modulo $p$. Integrality follows from the usual integral Hecke lattice. It is positive whenever the space is nonzero, because the eigenvalues of $T_q$ are real and bounded by $2\sqrt q$ in every embedding. Every eigenvalue of $(q+1)^2-T_q^2$ is thus in $[(q-1)^2,(q+1)^2]$, proving the simultaneous estimate. If the space is zero the determinant is one, and the required level-lowered system cannot exist.

Under the theorem's perfect-power hypothesis, apply this with $P_0=p$, $S=1$ and $q=5$; the necessary divisibility $5\mid u$ was proved on the original curve. The space $S_2(\Gamma_0(24))$ has dimension one. Its normalized form is $\eta(2z)\eta(4z)\eta(6z)\eta(12z)$, with fifth coefficient $-2$ by direct expansion. Hence the fixed integer in (1) is $36-4=32$. No prime exceeding $37$ can divide it. Equivalently the genus-one dimension alone gives $p\le36$. R1 concludes surjectivity. [Level 24 newform and eta product](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/24/2/a/a/)

The exponent hypothesis permits the necessary factor five in the original linear coefficient: for instance $u=\pm5^p y^p$ with $\gcd(y,30)=1$ and arbitrary odd $B$ coprime to $3u$ satisfies the theorem while already passing $5\mid u$. Other primes in $y$ may be arbitrarily large or numerous. The auxiliary representation enters through its own local trace and its level-lowered newform; the original representation enters through (2), the dyadic valuation and its Frobenius at five.

Fix any finite set $T$ of primes at least five. An effective consequence for one curve and all residual primes follows from the [denominator-free support bound of R2099](../notes/2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md). The radical of $6c_4(E)$ on this integral equation divides $6\prod_{q\in T}q$ whenever all prime factors of $u$ outside six lie in $T$. Thus R2099 gives an effective constant $F_T$ bounding every actual exceptional prime, uniformly in all exponents and in $B$. Let $M_T$ be the product of the primes in $(37,F_T]$, taking the empty product to be one. Every non-CM primitive member with
$$
          u=\pm 2^h3^t\prod_{q\in T}q^{M_T e_q},\qquad h,t,e_q\ge0,
$$
has full mod-$p$ image for all $p>37$, simultaneously. Indeed any exceptional $p$ would divide $M_T$ and all the indicated valuations, contrary to the level-$24$ calculation. This permits arbitrary fixed $T$ containing five, with no bound on the number or size of its primes, and no prime-support restriction on the odd constant term other than primitivity.

#### Even primitive constant terms

We prove the assertion at the start for all the remaining primitive short equations. For odd $B$ the original character argument in the [primitive-model classification, (3)](../notes/2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) forces $3\mid A$. Indeed otherwise the original model would also be good at three, where its Cartan field has to ramify. Dividing $A$ by three preserves all its valuations at $q\ge5$, so the preceding odd-constant theorem applies.

Assume $B=2v$ is even, hence $A$ odd and $(A,v)=1$. Put $i=v_2(A^3+27v^2)$. The same primitive classification leaves the following possibilities for an actual exception. If $8\mid B$ then $i=0$ and $K=\mathbf Q(\sqrt{-1})$. If $2\parallel B$ then either $i=2$ and $K=\mathbf Q(\sqrt{-3})$, or $i=3$ and $K=\mathbf Q(\sqrt{-1})$. The row $4\parallel B$ is already excluded. In particular an odd $v$ occurs when $i=2,3$, and $4\mid v$ when $i=0$. At any $q\ge5$ with $q\mid\Delta$ this original curve has a true pole by primitivity. Neither five nor seven can be a pole by R2. Thus both give good reduction on this primitive model.

If $3\nmid A$, then $A=y^p$ with $y$ a signed integer prime to six. Indeed $A$ is odd and all exponents in its factorization are divisible by $p$. The third prime does not divide $A^3+27v^2$. Removing its two-part from this integer leaves precisely the signed original denominator by primitivity. Its prime exponents are multiples of $p$ by R2. Hence $A^3+27v^2=2^i Z^p$ and
$$
                       (-y^3)^p+2^i Z^p=3(3v)^2.                      \tag{4}
$$
The power variables and $3v$ are nonzero and pairwise coprime; in the even-coefficient case both power variables are odd. For $i=0$ Bennett–Skinner Theorem 1.1 with $C=3$ excludes (4). Equality of the two power variables would force both to be $1$ or $-1$ by primitivity, which cannot give $27v^2$. For $i=2,3$ their Theorem 1.2 with $C=3$ and $\alpha=i$ excludes $|y^3 Z|>1$. In the remaining unit case $27v^2\le1+2^i\le9$, which is impossible.

Now take $A=3u$. Here $u$ is odd, $3\nmid v$, and R2 gives
$$
                  u^3+v^2=2^i3^j Z^p,\qquad
                  0\le j\le3,\qquad jv_3(u)=0,\qquad
                  \gcd(Z,6uv)=1 .                                     \tag{5}
$$
Indeed $J=1728u^3/(u^3+v^2)$. If $3\mid u$ the denominator on the right of this expression is a unit at three. Otherwise R2 gives the upper bound $j\le3$. All other assertions follow from primitivity and the fact that $27$ is a two-adic unit. Write $t=v_3u$, $u=3^t y^p$ with $(y,6)=1$, $y$ signed. The primitive equation to which Bennett–Skinner applies is
$$
                   2^i3^j Z^p+ 3^{\,3t\bmod p}Y^p=v^2,\qquad
                   Y=-3^{\lfloor3t/p\rfloor}y^3 .                      \tag{6}
$$
Its two coefficient-times-variable products and $v$ are pairwise coprime. The prime $p$ divides neither coefficient.

If $i=2$, then $K=\mathbf Q(\sqrt{-3})$ and the good original Frobenius at five is again supersingular. Its Hasse invariant forces $5\mid u$. Thus the auxiliary curve is multiplicative at five, $5\mid Y$, and the nontriviality $|YZ|>1$ holds. The even coefficient in (6) has valuation exactly two and the power variables are odd. The residual newform therefore again has level dividing $24$ by case (iii), and its trace modulo $p$ at five is $\pm6$. The same determinant $32$ excludes this possibility.

It remains to take $i=0$ or $3$. The field is $\mathbf Q(\sqrt{-1})$, so seven is inert and the trace of the original good Frobenius at seven is congruent to zero modulo $p$. The Hasse bound makes it zero over the integers. The Hasse invariant modulo seven is the coefficient of $X^6$ in $(X^3+AX+B)^3$, which is $3B$. Hence
$$
                         7\mid B,\quad 7\mid v,\quad 7\nmid uZ .       \tag{7}
$$
If three is absent from the $p$-power-free coefficients in (6), apply Bennett–Skinner Theorem 1.1 ($C=1$) for $i=0$, and Theorem 1.2 ($C=1,\alpha=3$) for $i=3$. These exclude the nonunit solutions; primitivity rules out equal power variables in Theorem 1.1 except in the same unit boundary.

If three occurs in the $p$-power-free coefficients and $|YZ|>1$, the exact newform level is $96$. For $i=0$ both coefficient-times-variable entries are odd and $v$ is even, so §2(i) gives the factor $2^5$. For $i=3$ the even coefficient has valuation three, so §2(iv) gives this same factor, including the radical in Lemma 2.1(b). Lemma 3.2 gives a single factor of three, and Lemma 3.3 gives weight two and trivial character. The two level-$96$ newforms have eigenvalues $4$ and $-4$ for $T_7$. This fixed calculation can be reproduced with the two conductor-$96$ curves $y^2=x^3\pm x^2-2x$. Their traces at seven are opposite and of absolute value four, as a sum of seven quadratic characters shows. They exhaust the new space: the genus at level $96$ is nine, the lower new dimensions at levels $24,32,48$ are one each, and their old multiplicities at $96$ are $3,2,2$. This is also tabulated in [the conductor-$96$ table of Cremona](https://johncremona.github.io/book/fulltext/table1.pdf#page=10). On the other hand the actual Frey equation is $y^2=x^3+2c x^2+b_0x$ in case (i), and $y^2=x^3+c x^2+(b_0/4)x$ in case (iv), with $c=\pm v$ and $b_0$ the chosen coefficient-times-power entry. Both entries in (6) are units at seven by (7). The curve therefore has good reduction there and reduces to $y^2=x^3+d x$ with $d\ne0$ in $\mathbf F_7$. Its trace is zero: pairing $x$ and $-x$ interchanges opposite quadratic characters since $-1$ is nonsquare modulo seven. Congruence to either of the two eigenvalues modulo $p>37$ is impossible.

Finally $|YZ|=1$ in these last rows gives $|u|=3^t$, $Z=\pm1$. If $t=0$, (5) requires $v^2=\pm2^i3^j\pm1$ with $0\le j\le3$. Since $7\mid v$ and $v^2\le217$, its square would be $49$ or $196$. Neither is among these integers for $i=0,3$. If $t>0$, then $j=0$ and the positive sign for $u$ gives $v^2\le8$, again impossible. For $u<0$ we have $v^2=3^{3t}\pm2^i$. For $i=0$ the integer $v$ is divisible by four, and reduction modulo eight forces the minus sign and even $t$. Two positive squares would differ by one. For $i=3$ the integer $v$ is odd, and reduction modulo eight forces even $t$. The only positive odd squares differing by eight are $1,9$, whereas $7\mid v$. This completes all rows of the primitive classification.

The effective fixed-support construction using R2099 now applies to $A$ itself for every parity of $B$. With the same definitions of $F_T$ and $M_T$ using a bound for $\operatorname{rad}(6c_4)=\operatorname{rad}(6A)$, every original primitive model with $A=\pm 2^h3^t\prod_{q\in T}q^{M_T e_q}$ has full image at all primes $p>37$, simultaneously.

#### A perfect power in the constant coefficient outside six

For the same primitive original curve and every prime $p>37$, it suffices instead that $p\mid v_q(B)$ for every $q\ge5$. The two conditions on $A$ and $B$ are independent alternatives. For odd $B$, any exception gives $3\mid A$ by the original local calculation above. Thus $(B,6)=1$ and $B$ is an actual signed $p$-th power. The [primitive short-equation theorem](../notes/2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) excludes it. Its later even-constant result already includes the case $4\mid B,\ 3\nmid A$. We give the other even cases together, preserving the actual powers of two and three in the coefficients.

Suppose $B=2v$, put $h=v_2(B)$, and write $v=2^{h-1}3^s b^p$ with $b$ signed, $(b,6)=1$. Let $i=v_2(A^3+27v^2)$ as above. At five and seven the original primitive short model is good. When $K=\mathbf Q(i_{\rm G})$, $i_{\rm G}^2=-1$, it has trace zero at seven and $7\mid b$ by (7), which used only the Hasse invariant of the original curve. There are two primitive equations of signature $(p,p,3)$, according to whether three divides $A$:
$$
\begin{array}{ll}
  2^i Z^p-2^{2h-2}3^{3+2s}(b^2)^p=A^3, & 3\nmid A,\\
  2^i3^j Z^p-2^{2h-2}(b^2)^p=u^3,\quad A=3u,\ \ 0\le j\le3,
                                                    & 3\mid A .
\end{array}                                                        \tag{8}
$$
The first follows from $A^3+27v^2=2^iZ^p$, the second from (5), where $3\mid A$ forces $s=0$. The signed integer $Z$ is prime to six. Each power term is coprime to the other and to the cube variable. In particular $h=1$ if $i>0$, and $i=0$ if $h\ge3$. Move every integral $p$-th power in the coefficients into its power variable. The resulting coefficients are prime to $p$ and have support in $\{2,3\}$. The variable containing $b^2$ is still divisible by seven.

Use the Frey curve of Bennett, Vatsal and Yazdani for $A_0a^p+B_0b_0^p=c^3$, with their choice of the second summand and simultaneous signs at three. Its model is $y^2+3cxy+B_0b_0^p y=x^3$. Corollary 3.3 gives a single possible factor of two in the level and at most $3^4$, since the cube coefficient is $1$. Lemma 3.4 gives a weight-two newform of trivial character at the resulting divisor of $162$; its exceptional primes $5,7$ are absent and $|ab_0|>1$. The Frey curve is multiplicative at seven, and the coefficient-times-power term divisible by seven has valuation divisible by $p$. Its residual semisimple trace at seven is therefore $\pm8$. [Bennett–Vatsal–Yazdani, Lemmas 2.1 and 3.4, Corollary 3.3 and Proposition 4.2](https://doi.org/10.1112/S0010437X04000983)

The newforms of weight two and trivial character at divisors of $162$ have rational $T_7$ eigenvalues. To verify this finite assertion, the nonempty new levels are $27,54,81,162$, of dimensions $1,2,2,4$. Levels $27,54,162$ consist of rational newforms. At level $81$ the single quadratic orbit has $a_7=2$. The dimensions also follow from the genus formula and oldform multiplicities. Thus each $T_7$ eigenvalue is an integer of absolute value at most $2\sqrt7$, and none is congruent to $\pm8$ modulo $p>37$. This excludes both Gaussian rows in (8). [Level 81, Fourier expansion](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/81/2/a/a/) · [Bugeaud–Mignotte–Siksek, §6, the four rational forms of level 162](https://doi.org/10.4153/CJM-2008-024-9)

The remaining even row is $K=\mathbf Q(\sqrt{-3})$, $i=2$, $h=1$. The original model being good at three if $3\nmid A$ would contradict ramification of $K$ there. Write $A=3u$, hence $v=b^p$ and $3\nmid b$. The sign of the original two-division polynomial ramifies at three by R1318, so $3+j=v_3(\Delta)$ is odd and (5) gives $j=0$ or $2$. The good original Frobenius at five forces $5\mid u$, by the same Hasse invariant as before. Consequently $5\nmid Zb$. The actual equation is now
$$
                      4\cdot3^j Z^p+(-b^2)^p=u^3.                     \tag{9}
$$
For $|Zb|=1$ this gives $|u|^3\le37$, impossible since $5\mid u$. Otherwise the same BVY result applies. Its radical away from three is exactly two. For $j=0$ the factor at three is $3^2$ or $3^3$, and for $j=2$ order two on the divisible summand gives $3^3$. Thus the new level is $18$ or $54$. The first has no weight-two cuspform. The two trivial-character forms at $54$ have $a_5=3,-3$. On the given Frey model $5\mid c$ and $5\nmid B_0b_0$, so its reduction is good with $j=0$ and hence trace zero at five. This excludes (9). [Level 54, the two trivial-character newforms](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/54/)

In particular a primitive short model having **either** coefficient equal to a signed $\{2,3\}$-unit has full mod-$p$ image for every $p>37$. More generally the preceding effective fixed-support construction applies separately to $B$ using R2099 and $\operatorname{rad}(6c_6)=\operatorname{rad}(6B)$. The same conclusion holds for every rational quadratic twist by invariance of the exceptional projective image and of the determinant.

##### An intrinsic test on the rational invariant

For any rational non-CM $J$, reduce the signed rational number
$$
                  -\frac{27J}{4(J-1728)}=\frac{m}{n},\qquad n>0,\quad(m,n)=1 .
$$
The twist class admits a primitive integral short model exactly when $m=a^3$ and $n=b^2$ for integers $a,b$. Indeed the left hand side is $A^3/B^2$ on every short model, and the two powers are coprime on a primitive one. Conversely these conditions give the actual primitive curve $y^2=x^3+ax+b$ with invariant $J$. All rational curves with this $J$ are quadratic twists. It follows that every such curve is surjective modulo $p>37$ whenever either all prime-to-six exponents of $m$ are divisible by $3p$, or all prime-to-six exponents of $n$ are divisible by $2p$. The global cube and square requirements on $m,n$ remain present in both alternatives. This gives a test using $J$ alone, including cases where the original equation has nonprimitive coefficients at arbitrarily many places.
