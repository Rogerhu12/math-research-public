# R2109 — 有限原商的正密度极点证书与同类双极点

## 1. 全部原曲线上的有限证书

本页保留同一原非 CM 曲线 \(E/\mathbf Q\)、它的真实非裂 Cartan 二次商 \(K\)，以及 \(J=j(E)\) 的真实极点。新的结论是这些必要同余产生的自然密度、有限 Frobenius 条件、参数覆盖及双极点原族；R21 的十二次签名、R2009 的同类理想相除原理不重复登记。

给定任意有限非空虚二次域表 \(\mathcal K\)，存在一个可作有限算术检验、且有正自然密度的有理素数集 \(\mathcal Q(\mathcal K)\)。若 \(J\) 在一个 \(q\in\mathcal Q(\mathcal K)\) 有极点，则原 \(E\) 不可能在任何 \(p>37\) 有属于该表的实际 Cartan 商。不限制极点深度、其他分母素数或曲线。

具体地，要求 \(q>3\) 在每个 \(K\) 分裂。取 \(\mathfrak q\mid q\)，令其类阶为 \(h\)，并计算
\[
 \mathfrak q^h=(\alpha).
\]
对每个在 \(K\) 惰性且整除 \(q-1\) 的 \(p>37\)，检验
\[
                        \alpha^{12}\ne1\pmod{p\mathcal O_K}.              \tag{2109.1}
\]
所有域的检验均通过即为该集合。全局单位、共轭素理想和 Frobenius 的一致方向选择都不影响结果。只需分解一个整数 \(q-1\) 并作有限类群、主理想和有限域运算。

证明的原曲线入口很短。真裂极点的 Tate Frobenius 有两个 \(\mathbf F_p\) 特征值，却属于非裂 Cartan，故为标量，\(q\equiv1\pmod p\)。真实 \(\lambda^{12}(\mathfrak q)=1\)，对主理想的 R21 签名给 \(\alpha^{12}=1\)，与 (2109.1) 相反。此处不借用任意给定 \(K\) 上并不存在的有理 CM 曲线。

因此，固定任意有限奇素数集 \(S\)，对二挠符号域的奇分歧只在 \(S\) 的**所有**原曲线，一套这样的极点就排尽全部 \(p>37\)：由 R1318（含三处），全部实际 \(K\) 的奇分歧也只在 \(S\)，候选域表有限。例如
\[
                J=1728+d(a/b)^2,\qquad (a,b)=1,
\]
固定任意带号平方自由 \(d\)，只要 \(b\) 有一个认证素 \(q\nmid6d\)，便排尽全部 \(p>37\)；其他分母及 \(v_q(b)\) 任意。

## 2. 所有理想类、有限 Frobenius 条件与真实密度

固定 \(K\) 和任一普通理想类 \(C\)，类阶 \(h\) 不作大小限制。取 \(\mathfrak d\in C^{-1}\)，\(\mathfrak d^h=(b)\)，\(D=N\mathfrak d\)。对每个惰性 \(p>37\)，选取素于 \(p\) 的代表；在范数 \(D\) 的剩余纤维中令
\[
 m_{p,C}=\#\{x\in\mathbf F_{p^2}^{\times}:
          x^{p+1}=D,\ x^{12h}=b^{12}\},\qquad
 d_{p,C}=\frac{m_{p,C}}{p^2-1}.
\]
其中 \(m_{p,C}\) 为零或 \(\gcd(12h,p+1)\)。在该理想类的次数一素理想中，(2109.1) 的精确相对自然密度为
\[
                         \prod_{p>37,\ p\ {\rm inert}}(1-d_{p,C})>0.
\]
类主元的换法不改比例。主类的相对密度统一大于 \(0.94\)；一般类的正下界允许依赖 \(h\)。不同域之间不擅作独立性假设，有限多域同时通过仍有正自然密度。

任意固定有限 Galois Frobenius 限制也可以纳入。把它的有限分歧素 \(T\) 所涉及的上述射线扩张一次加入；存在一个通过这些有限坏素检验的允许 Frobenius 共轭类，是正密度的充要有限条件。剩余素数用避开 \(q\equiv1\) 的有限圆分条件及一致尾估计处理。

特别设 \(D_*=\operatorname{lcm}_{K\in\mathcal K}|\Delta_K|\)。若预先指定
\[
 P_0>37,\quad P_0\nmid D_*,\quad
 P_0+1>12\sum_{K\in\mathcal K}\exp\mathrm{Cl}(K),
\]
则对**每个** \(a\ge1\)，都有正密度认证极点 \(q\equiv1\pmod{P_0^a}\)。这是同一局地单位群上各投影的并集估计，不假设多个二次域射线扩张彼此独立。

这里和后文所称指定深度的 Tate 兼容，仅指明确列出的 \(q\equiv1\pmod{P_0^a}\) 及 \(P_0^a\mid v_q(J)\) 条件；不宣称任意所列曲线同时满足所有局地 Kummer 单位条件，更不宣称存在异常椭圆曲线。

## 3. 两个类数一域及正平方 \(c_4\) 的参数计数

记 \(I=\mathbf Q(i)\)、\(M=\mathbf Q(\sqrt{-3})\)。在有理素数 \(q\equiv1\pmod{12}\) 中，以下各行的精确相对密度为 \(\prod_{p>37}(1-d_p)\)。

| 原应用和使用的剩余单位群 | \(p\equiv1\pmod{12}\) | \(p\equiv5\pmod{12}\) | \(p\equiv7\pmod{12}\) | \(p\equiv11\pmod{12}\) |
|---|---:|---:|---:|---|
| primitive 短式，R2107 的同一有理 CM 曲线 | \(0\) | \(6/(p^2-1)\) | \(4/(p^2-1)\) | \(10/(p^2-1)-24/((p^2-1)(p+1))\) |
| 一般 \(I,M\) 原商，完整 R21 剩余群 | \(0\) | \(6/(p^2-1)\) | \(4/(p^2-1)\) | \(24/(p^2-1)-144/((p^2-1)(p+1))\) |
| 正平方 \(c_4\)，并用 R2101 与 \(M\) 中 \(\nu^6=1\) | \(0\) | \(6/(p^2-1)\) | \(0\) | \(18/(p^2-1)-72/((p^2-1)(p+1))\) |

表格各项是**失败概率**。所有三种认证集的相对密度均大于 \(0.94\)。对任意固定、素支撑在 \(p>37\) 的整数 \(m\)，再条件于 \(q\equiv1\pmod{12m}\)，精确比例变为
\[
 \prod_{p\mid m}(1-(p-1)d_p)
 \prod_{\substack{p\nmid m\\p>37}}(1-d_p)>0.
\]
当两域均惰性，真正共同局地像是
\[
 (x,y)\longmapsto(xy,xy^p),\qquad
 \#\operatorname{im}=(p^2-1)(p+1);
\]
两分量具有相同有理范数。表中交项来自此像内的单位对计数，不来自把两域错误相乘。

正平方 \(c_4\) 写 \(t=r/s\)，\((r,s)=1,s>0\)，\(J=1728s^2/(s^2-r^2)\)。只要 \(r-s\) 或 \(r+s\) 有一个第三行认证素因子，便全排 \(p>37\)。对任意 \(\eta>0\)，在 \(|r|,s\le X\) 内没有这种单极点证书的本原参数对只有
\[
                    O_\eta\!\left(\frac{X^2}{(\log(2X))^{0.47-\eta}}\right).
                                                                    \tag{2109.2}
\]
同一结论在每个固定可行本原同余类成立，常数允许依赖该类。指数控制的是**证书失效的参数数目**，不把它误称每一曲线的满射证明。

## 4. 两极点共用一个签名的严格原曲线消费者

任意固定 \(K\)，如果两个真实裂极点 \(q,r\) 的选定素理想同类，写
\[
                       \mathfrak r/\mathfrak q=(s).
\]
对所有惰性 \(p>37\) 且 \(p\mid\gcd(q-1,r-1)\)，若
\[
                            s^{12}\ne1\pmod p,                    \tag{2109.3}
\]
则同一个原 \(\lambda^{12}\) 不可能在两个极点都取一。把 (2109.3) 对全部候选 \(K\) 实行即可排尽原曲线的全部 \(p>37\)。这个相除原理已是 R2009；本页新消费者有以下完整量词。

存在无穷多个负平方自由 \(d\)，奇分歧无界，并且可以预先要求任意给定有限非空集中的每个 \(v\ge5,\ v\equiv2\pmod3\) 都整除 \(d\)。对每个这样的 \(d\)，有一个正密度素数集 \(P>37\)，使对每个 \(a\ge1\) 都有无穷对不同素数 \(q,r\equiv1\pmod{P^a}\)。对这些对及每个
\[
 J=1728+d\left(\frac{u}{(qr)^T}\right)^2,\qquad
 u\ne0,\quad (u,qr)=1,\quad T>0,\quad P^a\mid T,
\]
原曲线在全部 \(p>37\) 满射。括号分母还可插入素于 \(qru\) 的其他因子。

同时在 \(K=\mathbf Q(\sqrt d)\)，这两个素理想属于同一个阶恰三的非主类；**每个单点**的主理想十二次签名检验都通过，甚至可分别延拓为到模 \(P^a\) 的理想字符，保持范数及共轭律，并把相应单点送入核。但两个字符不能选成同一个。构造在 \(K\) 的两剩余标架相差一个原始九次单位根，所以相除后 (2109.3) 已在模 \(P\) 失败。该表述只涉及理想字符的分别兼容，不假设任何单点来自异常曲线。

若固定一个任意 \(K\) 及任意类 \(C\)，在 \(C\) 中范数至多 \(X\) 的次数一素理想有序对（去同一有理素数的对）中，(2109.3) 排尽全部 \(p>37\) 的精确相对自然密度为
\[
 \prod_{p>37,\ p\ {\rm inert}}\left(1-
 \frac{\gcd(12,p+1)}{(p-1)(p^2-1)}\right)>0.999.
\]
这是理想对空间的密度。条件于两范数都为一模一个固定惰性素数支撑整数时，该整数的每个素因子处把失败因子换成 \(\gcd(12,p+1)/(p+1)\)，仍严格小于一。

## 5. 完整性、无限尾和根复核

四份冻结稿全文置于下方，root 全部直接阅读并独立核数学；有限素数和、固定维数以外没有运行新的原异常素数探针。

所有无限乘积都付了无条件一致尾。固定二次域的射线 Brun–Titchmarsh 给 \(p\le X^{1/4}\) 段 \(O_K(X/(p^2\log X))\)。root 直接读 [Deshouillers–Gun–Ramaré–Sivaraman, arXiv:2210.11051, Theorem 3, p.2](https://arxiv.org/pdf/2210.11051#page=2)：其分母为 \(\log(X/(u(K)N\mathfrak m))\)，在这里 \(N\mathfrak m=p^2\le X^{1/2}\)，对固定 \(K\) 适用；也直接读 [Wong 的同一一般射线界, p.769](https://www-math.nsysu.edu.tw/~pjwong/stuff/CyclicityAP.pdf)。大 \(p\) 段对于真实单位可用格点；一般理想类则用固定多项式的 resultant 及范数曲线，保留没有全局单位提升的剩余根。并未擅用 \(p\le\sqrt q+1\) 于一般类。

有限 Frobenius 条件用 \(\gg1/\log Y\) 的保留密度压过 \(O(1/Y)\) 尾；先固定 \(Y\)，再令 \(X\) 趋无穷。多个域的组合不假定独立。两类数一域的不同 \(p\) 块只在 \(F=\mathbf Q(\zeta_{12})\) 上使用独立性：每块只在各自 \(p\) 歧化，交域处处未歧而 \(h_F=1\)。

对 (2109.2)，Selberg 最优权的 \(|\lambda_d|\le1\) 来自将每个 \(k\le z/d,(k,d)=1\) 乘所有 \(e\mid d\) 注入 \(G(z)\)，并非略去权大小。因认证素至少十三，余项的 \(6^{\omega(w)}\le w\) 给 \(z^4\) 界。去掉 \(q\mid s\) 的素只损失 \(O(1+\log\log\log(3X))\) 的倒数和，对所有 \(s\le X\) 一致。height 独立核对了全部固定同余类与误项。

root 实际整数循环得第三稿有限和分子 \(5\,005\,730\)，共同保守尾 \(0.008758876241935722\)，总坏比例上界 \(0.05881617624193572<0.059\)。双极点稿四个完整模十二级数给坏比例上界 \(0.0008123047490810633<0.001\)。这些是证明用的固定算术证书。

global 又独立全文核双极点构造：在同一个 \(F_0\) 的局地 Teichmüller 单位群中，每对不同二次域的投影 \((xy,xy^P)\) 对 \(H^1\times H^1\) 满射；固定 \(K\) 分量为 \(\zeta_9\) 后，各另一投影仍均匀，所以并集界合法而无需三重独立。用于选择 \(P\) 的根式大域**不加入**后续 \(q,r\) 的 Frobenius 条件；后者只有 \(F_0\)、各 \(K_i(P^a)\) 和圆分域，全部分歧支撑为 \(D_*P\)。因此再避开其他 \(p\mid q-1\) 的圆分条件确实相容。

本页没有排除无认证极点的原曲线，也没有从密度一、任意深度兼容或双极点原族推出整个课题完成。任意变化的二挠分歧、一般两接触和任意大参数仍须在 open/GAPS 中保留。

## 6. 冻结全文：一般域、全部类及有限 Frobenius

源 commit c5de2316d49cf42e369d108fe33fe97d57f00848，blob c15e8ffb95e447c5fddeb626df9e35d1eb48f3ea；[原稿](../notes/2026-12-07-a-single-denominator-prime-for-any-finite-list-of-original-cartan-fields.md)。

### A single denominator prime for any finite list of original Cartan fields

Let $\mathcal K$ be any finite nonempty list of imaginary quadratic fields. There is an effectively testable set $\mathcal Q(\mathcal K)$ of rational primes with positive natural density such that the following assertion holds. If an elliptic curve $E/\mathbf Q$ is non-CM and $j(E)$ has a pole at a single $q\in\mathcal Q(\mathcal K)$, then no prime $p>37$ can be exceptional for $E$ with Cartan field in $\mathcal K$. Both the curve and its other denominator primes can vary. The pole exponent is arbitrary. For a specified field the calculation below works in **every ordinary ideal class**, with an exact convergent density and with no restriction on the class number. The ordinary principal class alone gives a relative density greater than $.94$ uniformly in the field.

In particular, fix any finite set $S$ of odd primes and allow all non-CM $E/\mathbf Q$ whose two-division sign field has odd ramification only in $S$ (this includes a trivial sign). There is one positive-density set of primes $q$, depending only on $S$, such that **every** such $E$ having $q$ in its $j$-denominator is surjective modulo **every** $p>37$. One can equally prescribe just the odd primes at which the original Cartan fields are allowed to ramify. This is a sufficient one-pole obstruction; it does not treat curves with no such pole.

#### An algebraic test independent of the curve

Fix $K$ with discriminant $\Delta_K<0$. For $q$ split in $K$, take a prime $\mathfrak q\mid q$, its ideal class $C$, its order $h$, and any generator $\alpha$ of $\mathfrak q^h$. Call $q$ good for $K$ when, for **all** $p>37$ inert in $K$ and dividing $q-1$,
$$
                             \alpha^{12}\not\equiv1\pmod {p\mathcal O_K}.             \tag{1}
$$
Conjugating the whole construction or changing the generator has no effect: all global units have order dividing twelve. The class group, the generator and the divisors of $q-1$ can all be computed. The simultaneous set $\mathcal Q(\mathcal K)$ consists of the primes split and good in every field in $\mathcal K$, omitting the finitely many primes $\le3$.

For a genuine exceptional $p$ with this Cartan field, $p$ is inert in $K$. The $p$-local potential supersingularity rules out $q=p$ at a pole. The original Tate representation at $q$ has two diagonal characters with Frobenius values $s,sq$, $s=\pm1$, after its quadratic splitting twist; this assertion about a chosen Frobenius lift still holds if that twist is ramified. Its image is in a nonsplit Cartan at $q$ split in $K$. Since its Frobenius has an $\mathbf F_p$-rational eigenline, it is scalar, whence $q\equiv1\bmod p$. At a Tate prime the inertia is scalar of order at most two. Thus the twelfth power of the chosen Cartan character $\lambda$ has value one on $\mathfrak q$.

For a principal ideal $(a)$ prime to $p$, global reciprocity gives $\lambda^{12}((a))=a^{12}$ or $\bar a^{12}$ modulo $p$, up to changing both Frobenius conventions to their inverses. Indeed R21, Theorem A gives that the character is unramified off $p$ and that on $p$-inertia its exponent relative to the level-two fundamental character is $12$ or $12p$. Under local Artin reciprocity a $p$-adic unit acts in that fundamental character by its residue, up to inverse and the two residue field embeddings. Apply the principal idèle relation; the complex infinite place makes no contribution. This argument uses no global CM elliptic curve with CM by $K$. Taking $a=\alpha$ and using $(\alpha)=\mathfrak q^h$ gives $\alpha^{12}\equiv1\bmod p$. Thus a good pole rules out the original $p$. The reference with the exact local signature is [R21, Theorem A and §§4–5](R21-twelfth-power-signature-and-cm-twists.md).

Finally, every odd prime which ramifies in an original $K$ ramifies in the two-division sign field by [R1318, AS.1 and its ramification argument](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). This uses inertia, including at three; it does not assert equality of the two fields. There are finitely many imaginary quadratic fields with odd ramification in $S$, since the $2$-part of a fundamental discriminant divides eight. Applying the simultaneous assertion to this list proves the stated consequence.

#### Density in each ideal class

Write $w=|\mathcal O_K^\times|$. Fix $C$ of order $h$. For any one inert $p$, choose an integral ideal $\mathfrak d$ in $C^{-1}$ coprime to $p$, set $D=N\mathfrak d$, and write $\mathfrak d^h=(b)$. In $H_p=(\mathcal O_K/p)^\times$ put
$$
 m_{p,C}=\#\{x\in H_p:\ N_{\mathbf F_{p^2}/\mathbf F_p}x=D,\quad
                                      x^{12h}=b^{12}\},\qquad
 d_{p,C}=\frac{m_{p,C}}{p^2-1}.                                                     \tag{2}
$$
Here and below norms or coefficients appearing in a residue field are reduced modulo $p$. In this formula $\mathfrak d$ can be replaced independently for each $p$; $d_{p,C}$ is independent of that choice.

Indeed, for $\mathfrak q$ in $C$ put $(\pi)=\mathfrak d\mathfrak q$, so that $N\pi=Dq$ and $\alpha$ may be taken as $\pi^h/b$. The Artin symbols of prime ideals in $C$ in the ray class field $K(p)$ fill a fibre of size $(p^2-1)/w$ over the ordinary class field $H_K$. Multiplication by $\mathfrak d$ identifies that fibre with $H_p/\mathcal O_K^\times$. The event $q\equiv1\bmod p,\ \alpha^{12}\equiv1\bmod p$ is exactly the subset in (2) divided by the free action of those $w$ roots of unity. This proves the claimed fraction and invariance. Its numerator is either zero or $\gcd(12h,p+1)$, since the solutions to the norm equation form a torsor for the cyclic norm-one group. In particular
$$
               0\le d_{p,C}\le \min\{1/(p-1),12h/(p^2-1)\}<1.                      \tag{3}
$$
The fields $K(p)$ are abelian over $K$, contain $H_K$, and ramify only at their own modulus. For any finite collection, the intersection of one $K(p)$ with the composite of the others is $H_K$: it contains $H_K$ and is everywhere unramified and abelian over $K$. Hence all residue choices are independent conditional on the same ideal class $C$. Chebotarev gives the finite avoidance products. Conjugation identifies the counts for $C$ and $C^{-1}$. Higher residue degrees are negligible among the prime ideals of $K$. Therefore the rational primes split with class pair $\{C,C^{-1}\}$ have the same relative good density as the degree-one prime ideals in $C$, namely
$$
                             \prod_{\substack{p>37\\p\ {\rm inert\ in}\ K}}
                                                (1-d_{p,C}) .                       \tag{4}
$$
The removal of the infinite tail is proved below.

The lower bound in (4) is $\gg1/\log(2h)$ with an absolute implied constant. For $p\le12h$ use the first bound in (3) and Mertens's product theorem for the rational primes: the ratio $(1-1/(p-1))/(1-1/p)=1-1/(p-1)^2$ has a uniformly positive product for $p>37$. For the tail use $\log(1-d)\ge-2d$ and the second bound in (3), whose sum even over all integers above $\max(37,12h)$ is absolutely bounded. In particular any fixed $K$ has a positive, explicit relative density in every one of its classes, even if its class group has arbitrarily many generators.

For $C=1$ take $\mathfrak d=(1)$, so $m_{p,1}=\gcd(12,p+1)$. The factors have the values $2,6,4,12$ in the rational classes $1,5,7,11\bmod12$. Ignoring inertness only decreases the lower bound in (4). By integral comparison the sum of all the removed fractions is bounded by
$$
 \sum_{(a,g)=(49,2),(41,6),(43,4),(47,12)}
     g\left((a-1)^{-2}+\frac1{12(a-1)}\right)<.059.
$$
Here the first candidate in the class $1\bmod12$ is taken as $49$ even though it is composite. This proves the uniform principal-class assertion.

#### A tail estimate without choosing a root of unity in $K$

For fixed $K,C$ and $q\le X$ let $\mathfrak d$ now be chosen once and for all. Discard the finite $p$ dividing $D$ in the tail. For $Y<p\le X^{1/4}$ there are at most $12h/w$ relevant ray classes. The upper bound of Hinz–Lodemann, Theorem 4, for modulus $p\mathcal O_K$ of norm $p^2$, bounds their contribution for each $p$ by $O_{K,h}(X/(p^2\log X))$. Here the ray class number is $h_K(p^2-1)/w$ and $\log(X/p^2)\ge\frac12\log X$. This is the general number-field ray inequality, prior to any class-number-one specialization in the quoted paper. [Hinz–Lodemann, Theorem 4](https://doi.org/10.1007/BF01301691) · [Wong, published inequality on p. 769](https://www-math.nsysu.edu.tw/~pjwong/stuff/CyclicityAP.pdf#page=13)

For $p>X^{1/4}$ use the same $\pi$ as in (2) and write $s=\operatorname{Tr}\pi$. In $\mathcal O_K$ the integer $t$ with $\pi-\bar\pi=t\sqrt{\Delta_K}$ satisfies
$$
                   |s|,\ |t|\ll_{K,\mathfrak d}\sqrt X,\qquad
                   s^2-\Delta_Kt^2=4Dq.                                           \tag{5}
$$
The following fixed nonzero polynomial in $\mathbf Z[S]$ eliminates the changing twelfth roots even when none lifts to a root of unity of $K$:
$$
 P(S)=N_{K/\mathbf Q}\!\left(\operatorname{Res}_T(T^{12h}-b^{12},\,T^2-ST+D)\right).
$$
The norm here means the product of the polynomial and its coefficient conjugate. For each root $r$ of the first polynomial the other factor is linear in $S$ with nonzero leading coefficient $-r$, so $P$ is nonzero. For a bad pair $(q,p)$, $T=\pi\bmod p$ is a common root at $S=s$, since $q\equiv1\bmod p$, hence $p\mid P(s)$. If $P(s)\ne0$, its size is $O_{K,\mathfrak d}(X^{\deg(P)/2}+1)$, so only $O_{K,\mathfrak d}(1)$ primes $p>X^{1/4}$ occur for that $s$. For each of them (5) has at most two residue classes for $t$ modulo $p$, as $p$ is inert, $p\nmid\Delta_K$, and $q\equiv1\bmod p$. This gives $O_{K,\mathfrak d}(1+\sqrt X/p)$ possible $t$. If $P(s)=0$, there are only finitely many such integral $s$, giving $O_{K,\mathfrak d}(\sqrt X)$ possible pairs $(s,t)$, and only the count of $q$ is needed. Overall, the large-$p$ tail contributes $O_{K,C}(X^{3/4})$ possible $q$. Thus the upper density of the whole tail is $O_{K,C}(1/Y)$. This proves (4). The argument allows $p$ above $\sqrt X$ and avoids estimating $N(\alpha-\zeta)$ for roots outside the field.

#### Simultaneous exclusion and its arithmetic range

For each finite prime cutoff, all splitting and ray conditions for the finitely many fields and their finitely many ideal classes are Chebotarev conditions on a finite normal extension. The tail bound summed over this fixed list shows that the infinite intersection has a natural density. For positivity no independence between different quadratic fields is required.

Put $D_*=\operatorname{lcm}_{K\in\mathcal K}|\Delta_K|$. Choose a reduced square class $a$ modulo $D_*$ with $a\ne1\bmod p$ for each $p>37$ dividing $D_*$. Such a class can be built by the Chinese remainder theorem prime by prime; in each odd residue field at issue there are more than two units. Primes $q\equiv a\bmod D_*$ split in all $K$. Impose in addition $q\ne1\bmod p$ for every $37<p\le Y$ not dividing $D_*$. By the prime number theorem in fixed arithmetic progressions, the absolute density of this finite sieve is
$$
               \frac1{\varphi(D_*)}
                 \prod_{\substack{37<p\le Y\\p\nmid D_*}}(1-1/(p-1))
                        \gg_{\mathcal K}\frac1{\log(2Y)} .
$$
It passes all the tests through $Y$ already by the Tate residue condition. All failures above $Y$ have absolute upper density $O_{\mathcal K}(1/Y)$ as just proved. Taking a sufficiently large fixed $Y$ gives strict positivity. This argument uses no uniformity in a growing Dirichlet modulus: first take the limit in $X$ for a fixed $Y$, then choose $Y$.

For instance fix any signed nonsquare squarefree $d$ and take
$$
                          J=1728+d(a/b)^2,\qquad (a,b)=1,\quad b>0 .
$$
Its two-division sign field is $\mathbf Q(\sqrt d)$. One obtains a positive-density sieve of $q$ depending only on the odd support of $d$; for every such $q\nmid 6d$ and every $q\mid b$, all original curves with this $J$ are surjective modulo every $p>37$. The valuation of $b$ at $q$ can be prescribed arbitrarily and the other denominator primes and the numerator $a$ vary freely subject to coprimality. A rational $J$ with a pole is automatically non-CM. In the separate case of primitive short integral equations there is a sharper two-field obstruction using real CM units and an exact simultaneous product in any specified progression, proved in [the single-pole calculation](../notes/2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md).

#### Prescribed Frobenius and a preassigned Tate-compatible prime

The existence of good poles can be decided inside **any fixed finite Galois Frobenius condition**. Let $L/\mathbf Q$ be finite Galois with an allowed union of conjugacy classes. Adjoin the listed quadratic fields and require splitting there, keeping the allowed Frobenius restriction to the original $L$. Write $L$ for this enlarged field and let $T$ be the rational primes dividing its discriminant. Form $L_0$ by adjoining to $L$ each $K(p)$ for $p\in T$, $p>37$, inert in a listed $K$. Ray fields for rational moduli of imaginary quadratic fields and their Hilbert subfields are normal over $\mathbf Q$. In $\operatorname{Gal}(L_0/\mathbf Q)$ check the following finite condition: there is an allowed Frobenius element, split in all listed fields, which passes the ray tests for these finitely many $p\in T$. The condition on an element in the ray group is exactly the ideal-class fibre subset in (2), with $q\bmod p$ recovered by the residue norm, and hence is invariant under conjugation. Apart from ramified primes this condition is necessary and sufficient for the requested set of good poles to have positive natural density.

For sufficiency fix one passing conjugacy class. The field $L_0$ is unramified away from $T$. For any finite list of primes outside $T$, its intersection with the corresponding squarefree cyclotomic field is trivial since it is unramified at every finite prime of $\mathbf Q$. Thus in that class one may impose $q\not\equiv1\bmod p$ for all remaining $37<p\le Y$, with retained density $\gg_{L_0}1/\log(2Y)$. The upper density of all failures above $Y$ is still $O_{\mathcal K}(1/Y)$. Necessity follows by restricting a passing prime to $L_0$. Existence of the full natural density follows from the same finite Chebotarev limits as in (4).

As a concrete unconditional case, let $P_0$ be a prime with
$$
       P_0>37,\qquad P_0\nmid D_*,\qquad
       P_0+1>12\sum_{K\in\mathcal K}\exp\mathrm{Cl}(K).
$$
For **every** $a\ge1$ there are good poles of positive density satisfying $q\equiv1\bmod P_0^a$, simultaneously for the whole list $\mathcal K$. Take the square progression modulo $D_*$ in the preceding section, together with this new condition. Its primes pass the tests at the primes dividing $D_*$, by the choice of the square progression. Only the single additional test prime $P_0$ needs to pass finite compatibility. Fields where it is not inert impose no test. For each other $K$, condition further on any ordinary ideal class compatible with the progression. The unramified-at-$P_0$ part, including $H_K$ and $\mathbf Q(\zeta_{D_*})$, leaves the full ray kernel $(\mathcal O_K/P_0)^\times/\mathcal O_K^\times$ available: its inertia at $P_0$ already gives this full kernel. The cyclotomic congruence fixes the common tame norm to one and the high cyclotomic part only fixes a wild $P_0$-group. More explicitly, local units at the unique prime of $K$ above $P_0$ act trivially on the unramified part. Their Teichmüller factors realize every residue in the norm-one subgroup of $\mathbf F_{P_0^2}^\times$ without changing the action on $\zeta_{P_0^a}$, because their full $P_0$-adic norms are one. This makes the compatible fibre uniform on a coset of that subgroup modulo the $w$ global units. Formula (2) bounds its failure fraction by $12\exp\mathrm{Cl}(K)/(P_0+1)$. The sum over the list is less than one, so a passing conjugacy class exists. This verifies finite compatibility and proves the positive-density assertion. For a single principal ideal class one has the sharper numerator $\gcd(12,P_0+1)$ in place of $12\exp\mathrm{Cl}(K)$, even for the smaller test primes.

For $J=1728+d(a/b)^2$ above one can now prescribe $v_q(b)$ to be a multiple of $P_0^a$. These families pass the original Tate congruence and pole-exponent tests at the preassigned prime through the indicated depth, while (1) at the same $q$ excludes all exceptional primes in the entire list. The exponents and coprime numerator $a$ in the parametrization are independent of the choice of the certifying ray test.

## 7. 冻结全文：primitive 短式的同一 CM 单位及任意深度

源 commit f50a1537b75b0752d141fc8330f0cffacb27ec4c，blob 81a7bcc2917a6645b3f339a80ebf1a065d3f2918；[原稿](../notes/2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md)。

### A single pole which excludes every exceptional prime of a primitive short equation

Let $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$, and $F=IM$. For $K=I,M$ let $w_K=|\mathcal O_K^\times|$, respectively four and six. For each rational prime $q\equiv1\bmod12$, choose any generator $\pi_{q,K}$ of either prime of $K$ over $q$. Define $\mathcal G$ by the following finite test: for both $K$, and for every inert prime $p>37$ dividing $q-1$, require
$$
                     \pi_{q,K}^{w_K}\not\equiv1\bmod p\mathcal O_K.                \tag{1}
$$
Conjugation and multiplication by a unit leave the test unchanged. It can be made with the integer $\gcd(q-1,N(\pi_{q,K}^{w_K}-1))$ and inertness in $K$.

* If $q\in\mathcal G$ is a pole of $j(E)$ for a non-CM nonsingular $y^2=x^3+Ax+B$, $A,B\in\mathbf Z$, $\gcd(A,B)=1$, then the mod-$p$ representation of $E$ is surjective at every $p>37$.
* The natural density of $\mathcal G$ relative to the primes $q\equiv1\bmod12$ is
$$
             \prod_{p>37}(1-d_p)>.94,\quad
d_p=\begin{cases}
0 &p\equiv1\bmod12,\\
6/(p^2-1)&p\equiv5\bmod12,\\
4/(p^2-1)&p\equiv7\bmod12,\\
10/(p^2-1)-24/((p^2-1)(p+1))&p\equiv11\bmod12 .
\end{cases}                                                                    \tag{2}
$$
* For any fixed integer $m\ge1$ with all prime divisors $>37$, the density relative to $q\equiv1\bmod12m$ is
$$
             \prod_{p\mid m}(1-(p-1)d_p)\prod_{p>37,\ p\nmid m}(1-d_p)>0.       \tag{3}
$$
In particular the one pole can meet every scalar Tate congruence for a prescribed finite set of candidate primes before (1) excludes them. No bound on the other poles or on the exponent of this pole enters the exclusion.

#### The Frobenius of the given curve

The [single rational CM comparison](../notes/2026-12-07-one-rational-cm-curve-at-every-exceptional-depth-of-a-primitive-short-equation.md) supplies, for the given primitive equation, one rational CM curve $C_E$ with CM by $K=I$ or $M$ and an isomorphism $E[P]\simeq C_E[P]$, for the full exceptional depth product $P$. The listed curves have good reduction outside $2,3$. If $q$ is as above and $p^b\mid P$, then $q\ne p$ since the original curve is potentially supersingular at $p$. At $q$ the given primitive equation has multiplicative reduction. The unramified splitting character of the Tate curve gives a primitive vector in $E[p^b]$ of Frobenius eigenvalue $s=\pm1$, or a free rank-one quotient of that eigenvalue. More explicitly the canonical submodule has eigenvalue $sq$ and the quotient eigenvalue $s$. Transfer the quotient to $C_E[p^b]$. Over $K$ this module is free of rank one over the unramified quadratic ring $\mathcal O_K/p^b$, since $p$ is inert and the reference CM orders are maximal at $p$. A primitive functional on its underlying free rank-two module is a generator of its trace dual over that ring (the unramified trace pairing is perfect). Thus the CM Frobenius equals $s\bmod p^b$ in either choice of CM embedding. Its norm gives $q\equiv1\bmod p^b$. On the good CM curve its Frobenius generates one of the two primes above $q$ in the maximal order, since its field norm is $q$. Up to conjugation and a global CM unit this is exactly $\pi_{q,K}$. For $b=1$, the reductions of the $w_K$ global units are all distinct and exhaust the solutions of $X^{w_K}=1$ in $\mathbf F_{p^2}^\times$. This proves the first assertion. The unramified choice of $s$ is the same for all factors of $P$ at this $q$; the density argument needs only reduction at one factor at a time.

The full comparison is essential for the test at $p\equiv11\bmod12$. The twelfth power in [R21](R21-twelfth-power-signature-and-cm-twists.md) alone leaves possible roots outside $\mathcal O_K^\times$.

#### The joint ray condition

Let $K(p)$ denote the ray class field modulo $p\mathcal O_K$ for $p$ inert in $K$. Its group over $K$ is $\mathbf F_{p^2}^\times/\mathcal O_K^\times$, of order $(p^2-1)/w_K$, by ordinary class number one. It is totally ramified at the prime above $p$ and unramified elsewhere. Thus $K(p)\cap F=K$. Among primes split in $F$, failure for one field has relative density $w_K/(p^2-1)$.

For $p\equiv11\bmod12$, both quadratic fields are inert. In $F$ there are two degree-two primes above $p$. Write their residue unit groups as $H\times H$, $H=\mathbf F_{p^2}^\times$. Identify the two residue fields by keeping their embeddings of $I$ the same and reversing their embeddings of $M$. The norm maps to the residue fields in $I,M$ then take the form
$$
                            (x,y)\longmapsto(xy,xy^p).                         \tag{4}
$$
The image consists of every pair $(a,b)$ with $N_{\mathbf F_{p^2}/\mathbf F_p}a=N_{\mathbf F_{p^2}/\mathbf F_p}b$: the possible quotients $b/a=y^{p-1}$ form the whole norm-one group. It has size $(p^2-1)(p+1)$. It contains $\mu_4\times\mu_6$ since both unit groups have norm one. Norms of global units of $F$ land in these two unit groups. The discriminant of $F$ is $144$; Minkowski's bound $(4/\pi)^2(4!/4^4)\sqrt{144}<2$ gives $h_F=1$. The ray exact sequence for $F$ and norm compatibility of Artin reciprocity identify the joint ray image over $F$ with the image of (4) modulo $\mu_4\times\mu_6$. Consequently simultaneous failure has density $24/((p^2-1)(p+1))$ relative to complete splitting in $F$. Subtraction gives the last line of (2).

For each $p$ let $L_p/F$ be the composite of the applicable ray fields with $F$ (equal to $F$ if there are none). Each is abelian over $F$ and ramifies only above $p$. Its intersection with the composite of the other blocks of any fixed finite list is an everywhere unramified abelian extension of $F$, hence trivial. Chebotarev gives the finite products in (2), first for primes of $F$; prime ideals of residue degree greater than one make a negligible contribution, and each split rational prime gives four ideals. The tests are invariant under all conjugations.

Each nontrivial single-field ray extension over $F$ contains $F(\zeta_p)$ by the residue norm modulo $p$, which is onto and is trivial on global roots of unity. Conditional on $q\equiv1\bmod p$, the relative densities of the single and simultaneous failure events all multiply by $p-1$. The degrees of all the local ray blocks over $F$ are prime to $p$. They have no further intersection with $F(\zeta_{p^a})/F(\zeta_p)$ for $a\ge1$. Add these fixed cyclotomic conditions to the appropriate prime blocks; independence across different primes has the same unramified-intersection proof. This gives the finite version of (3). All its factors are strictly positive, since $(p-1)d_p\le10/(p+1)$.

#### Removing the infinite tail

Write $q\le X$. For failure at an inert $p$ we can choose $u\in\mathcal O_K^\times$ with $\pi_{q,K}\equiv u\bmod p$. Since the Gaussian and Eisenstein norms are positive definite and $\pi_{q,K}\ne u$,
$$
                          p^2\le N(\pi_{q,K}-u)\le(\sqrt X+1)^2.               \tag{5}
$$
For $Y<p\le X^{1/4}$ the number of failing $q\le X$ for each $K,p$ is
$$
                             \ll_K \frac{X}{p^2\log X}.                      \tag{6}
$$
This is the fixed-imaginary-quadratic ray Brun--Titchmarsh estimate at modulus norm $p^2\le\sqrt X$; a short elementary upper-sieve proof is given below. For $X^{1/4}<p\le\sqrt X+1$, the disk $|\pi|\le\sqrt X$ in the finite union of cosets $u+p\mathcal O_K$ contains $O_K(X/p^2+\sqrt X/p+1)$ lattice points. Summing even over integers gives $O_K(X^{3/4}+\sqrt X\log X)$. Therefore the relative upper density of the tail is $O(\sum_{n>Y}n^{-2})$, tending to zero also inside any one fixed progression of (3). This proves the natural density assertions.

For the numerical lower bound, the first possible terms in the complete progressions $p\equiv5\bmod6$ and $p\equiv3\bmod4$, $p>37$, are $41$ and $43$. Including composites and discarding the nonnegative intersection correction bounds $\sum d_p$ from above by
$$
 6\left(\frac1{40^2}+\frac1{6\cdot40}\right)
 +4\left(\frac1{42^2}+\frac1{4\cdot42}\right)<.055 .
$$
Here $\sum_{j\ge0}((a+bj)^2-1)^{-1}\le(a-1)^{-2}+1/(b(a-1))$ by comparison with an integral. Hence $\prod(1-d_p)\ge1-\sum d_p>.94$.

##### An elementary proof of the uniform upper bound

Fix an integral basis $1,\omega$ of $K$ and a unit $u$. In $\pi=u+p(a+b\omega)$ the allowed $a,b$ lie in a square of side $O_K(L)$, where $L=\sqrt X/p\ge X^{1/4}$. Enlarge to an integer square of comparable side and sieve $N(u+p(a+b\omega))$ by the split rational primes $\ell\le z=L^{1/16}$ of $K$. All of them differ from the inert $p$. Modulo each such $\ell$, the forbidden set is a union of two distinct affine lines of size $2\ell-1$. For squarefree $d$ supported on these primes put $g(d)=\prod_{\ell\mid d}(2\ell-1)/\ell^2$. The count of forbidden residue classes for $d$ is $d^2g(d)\le2^{\omega(d)}d$. Counting a square in each class gives the expected count $g(d)$ times its area in lattice points, with error
$$
                              O_K(2^{\omega(d)}(L+d)).
$$
The Selberg upper weights at range $z$ therefore give
$$
       O_K\left(\frac{L^2}{G(z)}+
                \sum_{d\le z^2}6^{\omega(d)}(L+d)\right),\qquad
 G(z)=\sum_{d\le z}\mu^2(d)\prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)},       \tag{7}
$$
where the latter sum is on the split-prime support. Indeed one majorizes the sift by the square of $\sum_{d\mid N(\pi),\,d\le z}\lambda_d$, with $\lambda_1=1$. Diagonalizing its main quadratic form by $1/g(\gcd(d,e))$ gives minimum $1/G(z)$ and weights $\lambda_d=\mu(d)\prod_{\ell\mid d}(1-g(\ell))^{-1}G_d(z/d)/G(z)$, with $G_d$ restricted to indices prime to $d$. Summing the subvectors $e\mid d$ in $G(z)$ shows $|\lambda_d|\le1$. There are at most $3^{\omega(d)}$ ordered squarefree pairs with least common multiple $d$. The error in (7) is $O_K(Lz^4+z^6)$ since $6^{\omega(d)}\ll d$.

For each split $\ell$, $g(\ell)/(1-g(\ell))\ge2/\ell$. The Dirichlet series $\prod_{\ell\ {\rm split}}(1+2\ell^{-s})$ equals $\zeta_K(s)$ times a factor absolutely convergent in $\Re(s)>1/2$ and positive at one. Counting ideals of norm at most $t$ in either class-number-one field by its norm disk gives $c_Kt+O_K(\sqrt t+1)$ with $c_K>0$. Dirichlet convolution and dominated convergence thus give a positive linear asymptotic for the summatory coefficients of that product, and partial summation gives $G(z)\gg_K\log z$. Prime values at most $z$ contribute $O_K(z)$ elements separately. Thus (7) is $O_K(L^2/\log L)$, which is (6) after the bounded sum over $u$. A published ray version is Hinz–Lodemann, *On Siegel zeros of Hecke-Landau zeta-functions*, Theorem 4, as specialized in Wong, *Cyclicity and exponent of elliptic curves modulo $p$ in arithmetic progressions*, p. 769. [Hinz–Lodemann](https://doi.org/10.1007/BF01301691) · [CM specialization](https://www-math.nsysu.edu.tw/~pjwong/stuff/CyclicityAP.pdf#page=13)

#### Realizing the pole at arbitrary depth

Fix $m$ as in (3) and choose any $q$ counted there. Choose $A\equiv-3\bmod q^{m+1}$, $A\ne0$, and then choose $B\equiv2+q^m\bmod q^{m+1}$ and $B\equiv1$ modulo every prime dividing $A$. The conditions are compatible because $q\nmid A$, and they ensure primitivity. Since $q>3$,
$$
                 4A^3+27B^2\equiv108q^m\pmod {q^{m+1}}.
$$
The reduced $j$ has valuation exactly $-m$ at $q$. Varying $B$ in its progression gives infinitely many distinct rational $j$ (for fixed $A$); all have a pole and hence are non-CM. Their coefficient sizes and the other denominator primes are unrestricted. The Tate exponent and residue conditions at this chosen prime both allow every $p\mid m$ before the ray test applies.

## 8. 冻结全文：平方 \(c_4\) 的两域与参数计数

源 commit 9bbdec240a7d8ab7aa3acb0b8f9df590f43ce548，blob dd553ff4d4cc1b7414b4fa61ae021b5556feb2d6；[原稿](../notes/2026-12-07-the-gaussian-and-eisenstein-ray-tests-at-a-pole-of-a-square-c4-invariant.md)。

### Split poles for the two class-number-one quotients and a quantitative square-$c_4$ family

Let $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$, $F=IM=\mathbf Q(\zeta_{12})$. Let $q\equiv1\bmod12$ be prime. In each $K=I,M$ let $\pi_{q,K}$ generate either prime above $q$. For $p>37$ inert in $K$ put $g_p=(12,p+1)$. Consider the finite test
$$
 \pi_{q,K}^{\,g_p}\ne1\bmod p\mathcal O_K
 \quad\text{for every such }K,p\text{ with }p\mid q-1.                 \tag{1}
$$
Let $\mathcal G$ denote the set passing this test. Let $\mathcal G_+$ be the larger set obtained by omitting tests with $p\equiv1\bmod3$ and testing the Eisenstein generator against $\mu_6$ for $p\equiv11\bmod12$. Changing the generator or conjugating it preserves each test. For a prime inert in $I$ or $M$, $g_p$ is a multiple of the order of the respective unit group. Norms can be used for integer computation because $p$ is inert.

If $q\in\mathcal G$ divides the reduced denominator of $j(E)$ for a non-CM $E/\mathbf Q$, then no $p>37$ with actual Cartan quotient $I$ or $M$ can be exceptional. If $c_4(E)$ is a rational square, one pole $q\in\mathcal G_+$ implies surjectivity for every $p>37$. This applies to arbitrary rational denominators and does not require a quadratic twist with coprime short coefficients.

#### The original Frobenius

At a pole the curve is potentially multiplicative and the residual prime $p$ differs from $q$ by R15. At the place $\mathfrak q$ of $K$ over $q$, the image on $E[p]$ lies in the nonsplit Cartan. On a lift of arithmetic Frobenius the two Tate eigenvalues are $s$ and $sq$ for one sign $s$, allowing a ramified quadratic twisting character. Both eigenvalues lie in $\mathbf F_p$, so the Cartan element is scalar and $q\equiv1\bmod p$. Its image under the true Cartan character $\lambda$ is $s$. Apply [R21, Theorem B](R21-twelfth-power-signature-and-cm-twists.md) to the Gaussian or Eisenstein CM curve with good reduction outside $2,3$. It gives $\lambda=\psi\nu$, $\nu^{g_p}=1$, after making the CM choice of embedding. At this split good prime the CM Frobenius is an integral generator of one of the primes of norm $q$. Thus $\pi_{q,K}\bmod p$ is in $\mu_{g_p}$. This proof uses the comparison on $E[p]$.

For completeness, the restriction to $I,M$ for a square $c_4$ can be checked on the original invariant. Write $J=1728/(1-t^2)$, $t=(a-b)/(a+b)$ for coprime nonzero signed integers $a,b$. Then $J=432(a+b)^2/(ab)$ and $[J-1728]=[3ab]$. An odd prime other than three ramified in $K$ must ramify in this sign by R1318, while every such prime of $ab$ is a genuine pole and cannot ramify in $K$ by R2. Also $p$ does not ramify in $K$. The imaginary candidates have classes $-1,-2,-3,-6$. At $2$ a field defined by a square class of odd $2$-adic valuation would have to come from a ramified row of [R2102, complete table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md). For quaternion inertia put $s=\sqrt[3]{J}$ in $\mathbf Q_2$. The three rows $v_2(J)=3,6,9$ have respectively $v_2(s)=1,2,3$, and $v_2(s^2+12s+144)=2,4,4$. The local field class $[-3(s^2+12s+144)]$ is therefore a unit class. In the ramified cyclic order-four row $v_2(J)=6$, $v_2(J-1728)=7$. That would make $v_2(J(J-1728))$ odd, contrary to $[J(J-1728)]=[c_4]$. This leaves $I,M$. In addition R15 gives a signed cube numerator for an exceptional $p\equiv1\bmod3$, and R2101 excludes that possibility for a square $c_4$. It remains to justify the smaller Eisenstein test.

Suppose the actual field is $M$. Use the CM reference $E_1:y^2=x^3+1$ in R21, and retain its chosen embedding in the comparison $\nu=\lambda/\psi$. At a place away from $p$ its inertia over $M$ acts through $\mu_6$: this is the finite unit part of its CM character. For a potentially good prime $q\ge5$ the minimal discriminant valuation $v_q\Delta=3v_qc_4-v_qJ$ is even. Indeed $v_qc_4$ is even, and in $J=432(a+b)^2/(ab)$ a nonpole has even valuation at these primes. The inertia order $12/(12,v_q\Delta)$ therefore divides six. At a pole residual inertia acts by a sign, since its potential unipotent part cannot belong to a nonsplit Cartan. At two the field $M$ is inert; the table just used leaves inertia order $1,2,3$ or $6$, since an order-four row has $v_2(J(J-1728))=13$. At three the image of $I_{M_3}$ is the Cartan kernel of index two in the image of $I_{\mathbf Q_3}$, since $M_3/\mathbf Q_3$ ramifies. The latter has order dividing $12$ by potential good reduction and the geometric automorphism group in characteristic three. Hence $\nu^6$ is unramified at all finite primes away from $p$.

At $p$ the same parity of the minimal discriminant gives even $\delta=v_p\Delta$, since $p$ is a nonpole. The actual residual inertia in [R294, Theorem 294.1](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) is obtained by changing the exponent $1$ of the good reference to $1-\delta(p^2-1)/12$, up to the same Frobenius conjugation. These conjugations agree with the R21 choice because their twelfth powers on inertia would otherwise differ by the order-$(p+1)$ rotation raised to the twelfth power, which is nontrivial for $p>37$. The sixth power of the difference is trivial since $\delta$ is even. Therefore $\nu^6$ is everywhere unramified over $M$ and $h_M=1$ gives $\nu^6=1$. This proves the square-$c_4$ test as stated.

The primitive-short-equation criterion uses an actual comparison with one rational CM curve and can test the smaller group $\mathcal O_K^\times$ at $p\equiv11\bmod12$. The residual Gaussian argument here allows all of $\mu_{12}$, while the square-$c_4$ Eisenstein argument permits its reduction to $\mu_6$. In particular [R1332](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) removes the residual Gaussian cubic discrepancy under an additional positive-valuation support condition. The single-pole test above makes no such assumption.

#### Natural density and the joint norm at eleven modulo twelve

The relative natural density of $\mathcal G$ among primes $1\bmod12$ is $\prod_{p>37}(1-d_p)$, where
$$
 d_p=\begin{cases}
 0, &p\equiv1\bmod12,\\
 6/(p^2-1), &p\equiv5\bmod12,\\
 4/(p^2-1), &p\equiv7\bmod12,\\
 24/(p^2-1)-144/((p^2-1)(p+1)), &p\equiv11\bmod12.
 \end{cases}                                                        \tag{2}
$$
For $\mathcal G_+$ the $7\bmod12$ entry becomes zero and the $11\bmod12$ entry becomes $18/(p^2-1)-72/((p^2-1)(p+1))$. Both densities exceed $0.94$.

In fact for a fixed integer $m$ supported on primes greater than 37, the density conditional on $q\equiv1\bmod12m$ is
$$
 \prod_{p\mid m}(1-(p-1)d_p)\prod_{p\nmid m,\ p>37}(1-d_p)>0.        \tag{3}
$$
Use the appropriate table for each test. This permits prescribed Tate scalar congruences even before the two fields are tested.

To verify the joint factor, a class-number-one field $K$ has ray group $(\mathcal O_K/p)^\times/\mathcal O_K^\times$. Its ray extension is totally ramified at $p$ and has trivial intersection over $K$ with $F$. Conditional on splitting in $F$, the density for one bad test is $g_p/(p^2-1)$. At $p\equiv11\bmod12$, take the two components of $F$ at $p$ and identify their common residue field by keeping $I$ fixed between the two embeddings. On residue units the two norms are
$$
  (x,y)\longmapsto(xy,xy^p).
$$
The image consists of all pairs of equal norm to $\mathbf F_p^\times$, of order $(p^2-1)(p+1)$. This follows because $y^{p-1}$ runs through precisely the norm-one group. Each $\mu_{12}$ is in that group for $p\equiv11\bmod12$. Thus exactly $144$ pairs have both components in $\mu_{12}$, or $72$ pairs when the Eisenstein component is required to lie in $\mu_6$. Quotienting by $\mu_4\times\mu_6$ divides the good and total counts by the same number. More explicitly, the finite ray exact sequence for $F$ surjects from the two residue groups because $h_F=1$; the Minkowski bound is $(4/\pi)^2(4!/4^4)\sqrt{144}<2$. The global units of $F$ map into the respective global unit groups via the two norms. Artin reciprocity for the norm maps therefore gives exactly the image just counted, modulo $\mu_4\times\mu_6$. Inclusion-exclusion yields (2).

For distinct $p$, the ray blocks over $F$ are abelian and unramified away from their own $p$. Intersecting one with the composite of finitely many other blocks gives an everywhere unramified abelian extension of $F$, which is trivial. Chebotarev gives the finite products. Passing from primes of $F$ to split rational primes preserves the proportions: the conditions are invariant under conjugation and prime ideals of degree greater than one have density zero. In a nonempty block the residue norm gives the full $\mathbf F_p^\times$ quotient corresponding to $F(\zeta_p)$. Every excluded residue has norm one, whence its probability conditional on $q\equiv1\bmod p$ is multiplied by $p-1$. These blocks have degree prime to $p$. A further condition modulo $p^a$ has the same proportion. Adding these finitely many cyclotomic conditions does not affect the unramified-intersection argument, giving (3) after passage to the limit. All individual factors are positive since $(p-1)d_p\le24/(p+1)<1$.

#### The unconditional uniform tail

If a residue falls in the reductions of the global units, some generator $\pi$ satisfies $\pi=1\bmod p$. Its norm distance gives $p^2\le N(\pi-1)\le(\sqrt q+1)^2$. In the Gaussian field any remaining residue can be taken, after multiplying by a global unit, to be a nontrivial cube root of unity. Then $p$ divides the nonzero integer $\operatorname{Tr}(\pi)+1$: the trace of a Gaussian integer is even. In the Eisenstein field any remaining residue can be taken to have order four. Then $p\mid\operatorname{Tr}(\pi)$, and this trace is nonzero since a purely imaginary Eisenstein integer has norm $3b^2$, which cannot equal $q\equiv1\bmod12$. It follows in all cases that
$$
                             p\le 2\sqrt q+1.                           \tag{4}
$$

Let $q\le X$. For $Y<p\le X^{1/4}$ there are $O_K(X/(p^2\log X))$ bad $q$ per field and prime. Indeed at most 12 ray classes are needed, the norm of the modulus is $p^2\le X^{1/2}$, the ray class number is $(p^2-1)/w_K$, and the fixed-field ray Brun–Titchmarsh inequality applies with denominator $\log(X/(u(K)p^2))\gg\log X$. [Deshouillers–Gun–Ramaré–Sivaraman, Theorem 3, p. 2](https://arxiv.org/pdf/2210.11051#page=2). For $X^{1/4}<p\le2\sqrt X+1$, the possible $\pi$ lie in at most 12 translates of $p\mathcal O_K$. The count in the disk is $O_K(X/p^2+\sqrt X/p+1)$ uniformly in the translate, by bounding the two coordinates in an integral basis. Summation over all integers in this range gives $O_K(X^{3/4}+\sqrt X\log X)$. This proves that the relative upper density of the omitted tail tends to zero as $Y\to\infty$, also inside each fixed progression in (3). This argument allows residue classes that have no global unit lift.

Here is a rational certificate for the stated lower bound, which uses no exceptional-curve enumeration. Put $w(1)=0,w(5)=6,w(7)=4,w(11)=24$ on reduced classes modulo 12, and take $w=0$ on the other classes. The finite arithmetic sum
$$
 \sum_{\substack{38\le n\le336\\(n,35)=1}}
  \left\lceil\frac{10^8 w(n\bmod12)}{n^2-1}\right\rceil=5\,005\,730 .
$$
This identity can be reproduced by looping over the indicated integers and taking the integer quotient of $10^8 w+n^2-2$ by $n^2-1$. For any fixed class the tail of $\sum 1/(n^2-1)$ past $336$ is at most $1/(336^2-1)+1/(12(336-1))$ by integral comparison. Consequently $\sum_{p>37}d_p<0.059$ even in the larger table of bad primes. Since $\prod(1-d_p)\ge1-\sum d_p$, both claimed densities exceed $0.94$.

#### A quantitative certificate on rational parameters

Write $t=r/s$ with $\gcd(r,s)=1$, $s>0$. For every $q\in\mathcal G_+$ dividing $r-s$ or $r+s$, one has $q\nmid s$ and $q$ is a genuine pole of $J=1728s^2/(s^2-r^2)$. Thus, apart from the cusps and CM parameters, all curves with such a parameter have surjective image at every $p>37$. For every $\eta>0$ the number of pairs $|r|,s\le X$ with $s>0$ and with no such certificate satisfies
$$
                    \ll_\eta\frac{X^2}{(\log(2X))^{0.47-\eta}}.       \tag{5}
$$
The same bound, with a constant depending on the progression, holds in every fixed admissible congruence class.

Here are the details of the upper sieve. For an upper bound, fix $s\le X$ and omit $q\mid s$, so the two forbidden residues for $r$ are distinct. For a squarefree product $d$ of the remaining primes, the count in $[-X,X]$ is $(2\lfloor X\rfloor+1)2^{\omega(d)}/d+O(2^{\omega(d)})$. The elementary Selberg upper bound with $z=X^{1/10}$ gives $O(X/G(z)+z^4)$: the squared sieve weights have absolute value at most one, at most $3^{\omega(d)}$ ordered pairs have least common multiple $d$, and $\sum_{d\le z^2}6^{\omega(d)}\ll z^4$. Its denominator is
$$
     G(z)=\sum_{d\le z}\mu^2(d)\prod_{q\mid d}\frac2{q-2}
$$
on this prime support. To lower-bound it, put $y=z^{1/\log\log z}$ for large $z$. In the full product over $q\le y$ the mean of $\log d$ under the product weights is $\sum 2\log q/q=O(\log y)$, by the ordinary Chebyshev bound. Markov's inequality leaves at least half of the product weight on $d\le z$. The absolute prime density $\delta$ of $\mathcal G_+$ exceeds $0.94/4$. Partial summation gives $\sum_{q\le y,\,q\in\mathcal G_+}1/q=(\delta+o(1))\log\log y$. The primes dividing $s$ cost $O(\log\log\log(3X)+1)$ in this sum uniformly, by splitting at $\log(3X)$ and using $s\le X$. Thus $G(z)\ge(\log X)^{2\delta-o(1)}$ uniformly in $s$. Summing over $s$ yields (5). For a fixed progression omit its finitely many prime factors and apply the same count in a translated interval of the underlying progression variable. The exponent in (5) concerns failure of the **single-pole certificate**, a condition that is directly testable on the original denominator.


## 9. 冻结全文：同非主类双极点及共同字符

源 commit 64626135146f015d2fac875482e22300f09c73d3，blob b8794c4202b6faa93cbf39070a75c6bb5a2847a2；[原稿](../notes/2026-12-07-two-poles-passing-the-individual-rays-and-excluding-every-original-exceptional-prime.md)。

### Two denominator primes which pass the separate tests but cannot belong to a single original character

There are infinitely many signed squarefree $d<0$, with unbounded odd ramification, for which the following construction works. It can require in advance that $d$ be divisible by any given finite nonempty set of primes $v\ge5$, $v\equiv2\bmod3$.

For each such $d$ there is a positive-density set of primes $P>37$. For each $P$ in this set and **each** integer $a\ge1$, there are infinitely many pairs of distinct primes $q,r$, both $1\bmod P^a$, with the following two properties.

1. Every rational
$$
               J=1728+d\left(\frac{u}{(qr)^T}\right)^2,\qquad
               u\ne0,\quad (u,qr)=1,\quad P^a\mid T,\quad T>0,                   \tag{1}
$$
is the invariant of non-CM elliptic curves surjective modulo every prime $p>37$. Extra denominator factors coprime to $qru$ can be inserted inside the parentheses without changing the conclusion.
2. For $K=\mathbf Q(\sqrt d)$ the two chosen primes lie in the **same nonprincipal ideal class of order three**. Each prime separately passes the individual principal-generator twelfth-power test at $P$ even modulo $P^a$. Its norm and actual pole exponent satisfy the Tate tests through that depth. There is a character with the principal-ideal twelfth signature and that single prime in its kernel, for either chosen prime. No such character has both primes in its kernel, already modulo $P$. These are characters of ideals; the assertion of separate compatibility does not postulate the existence of an exceptional elliptic curve.

The first prime $q$ can be taken in a positive-density Chebotarev set, and for each such $q$ the allowable second primes also have positive density. The proof gives a finite certificate for any proposed pair, with no search for an exceptional elliptic curve.

#### The two-prime certificate

Let $\mathcal K$ be the list of imaginary quadratic fields allowed for a given two-division sign. The square class of $J-1728$ determines the sign field $k=\mathbf Q(\sqrt{J-1728})$. By R1318 every odd prime ramified in an original exceptional Cartan field is ramified in $k$, so for (1) one may take the list of **all** imaginary quadratic fields with odd ramification contained in that of $\mathbf Q(\sqrt d)$. Put $D_*=\operatorname{lcm}_{K_i\in\mathcal K}|\Delta_{K_i}|$. [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)

Require the distinct primes $q,r\nmid 6D_*$ to split in all $K_i$. For every $K_i$ choose $\mathfrak q_i\mid q,\mathfrak r_i\mid r$ in the same ideal class and compute a generator $s_i$ of the fractional ideal $\mathfrak r_i/\mathfrak q_i$. For every $p>37$ which is inert in $K_i$ and divides $\gcd(q-1,r-1)$, it suffices to verify
$$
                                  s_i^{12}\not\equiv1\bmod p.                      \tag{2}
$$
Both those rational primes differ from $p$. A generator is a unit at $p$ and its twelfth power is independent of the choice of global unit. Simultaneously conjugating the primes leaves the conclusion unchanged. One witnessing choice per field suffices.

Indeed, at each split pole the original Tate and nonsplit-Cartan argument gives $q,r\equiv1\bmod p$ and $\lambda^{12}(\mathfrak q_i)=\lambda^{12}(\mathfrak r_i)=1$. Principal idèle reciprocity on the quotient gives $s_i^{12}=1$ in the residue field, with either consistent orientation. This proves sufficiency of (2) without raising the quotient ideal to any class number. It holds for every original rational curve with the specified two poles and allowed fields. R2009 already uses two auxiliary split primes in the same nonprincipal class to obtain an effective bound in $|\Delta_K|$. Here the primes are two prescribed poles. Both single-prime tests can pass at the same prime to arbitrary depth, while their quotient excludes that prime for the displayed whole family. [R2009, §§1–2](R2009-effective-discriminant-power-bound-for-all-original-curves-with-nontrivial-cartan-class-group.md) · [R21, Theorem A](R21-twelfth-power-signature-and-cm-twists.md) · [individual ideal class test and finite-list criterion](../notes/2026-12-07-a-single-denominator-prime-for-any-finite-list-of-original-cartan-fields.md)

#### Producing unbounded discriminants and a true three-class

Choose a rational prime $\ell\ge5$ and write $1-4\ell^3=d t^2$ with $d$ signed squarefree. To require $v\mid d$ for the indicated primes $v$, choose $\ell$ by Dirichlet so $v_v(1-4\ell^3)=1$ for all of them. Indeed the cube map is invertible modulo $v$, the root of $4X^3=1$ is simple, and among its $v$ lifts modulo $v^2$ exactly one is a root. The permitted classes combine by the Chinese remainder theorem. Requiring a further $v$ outside the support of previously produced fields gives infinitely many $d$. In particular $K=\mathbf Q(\sqrt d)$ is neither Gaussian nor Eisenstein, so its units are $\{\pm1\}$.

The algebraic integer
$$
                      b=\frac {1+\sqrt{1-4\ell^3}}2
$$
has trace one and norm $\ell^3$. Its ideal and its conjugate are coprime since $b+\bar b=1$. The prime $\ell$ splits and there is a prime ideal $\mathfrak d$ of norm $\ell$ with $(b)=\mathfrak d^3$. If $\mathfrak d=(\pi)$, a choice of sign gives $b=\pi^3$, so $z=\operatorname{Tr}\pi$ satisfies $1=z(z^2-3\ell)$, an impossibility for this prime $\ell$. Thus $C=[\mathfrak d]^{-1}$ has order **exactly three**.

Choose integral ideals $\mathfrak d_j$ representing cyclic generators of the finite group $\mathrm{Cl}(K)$ as a direct sum, with orders $h_j$, and choose $b_j$ with $(b_j)=\mathfrak d_j^{h_j}$. These additional ideals will only be needed to certify that each separate test extends to a character. Let $F_0$ be the composite of $\mathbf Q(\zeta_{D_*})$ and the Hilbert class fields of the $K_i$. It is normal over $\mathbf Q$ and unramified outside $D_*$. In a fixed embedding into $\mathbf C$ choose $\beta^3=b$ and $\beta_j^{h_j}=b_j$. Then $\beta\bar\beta=\ell$ and $\beta_j\bar\beta_j=N\mathfrak d_j$ exactly. Form a finite Galois extension of $\mathbf Q$ containing $F_0$, all these radicals, $\mu_{36}$, and $\mu_{\exp\mathrm{Cl}(K)}$.

Choose $P>37$ with Frobenius conjugate to complex conjugation in this extension and $P+1>12|\mathcal K|$, excluding ramified primes and prime divisors of the fixed ideal norms. This is a positive-density condition. At an appropriate prime above $P$, Frobenius is the actual chosen conjugation. Every imaginary $K_i$ is inert, $P\equiv-1\bmod36$, and all the displayed radicals lie in the unramified quadratic completion $K_P=\mathbf Q_{P^2}$. The equalities of norms remain exact. Every global unit of $K_i$ reduces to a distinct norm-one root.

#### The first pole and its ray frame

Take a reduced square $a_*\bmod D_*$ with $a_*\not\equiv1\bmod v$ for every $v>37$ dividing $D_*$. We prescribe $q\equiv a_*\bmod D_*$, so that $q$ splits in every $K_i$ and these ramified primes will never divide $q-1$. We also prescribe its Frobenius in $H_K/K$ to be $C$. These conditions are compatible: $H_K/\mathbf Q$ is generalized dihedral, so its abelian subextensions are elementary multiquadratic. The odd-order class $C$ and the square $a_*$ both act trivially on $H_K\cap\mathbf Q(\zeta_{D_*})$. Extend the resulting common automorphism to $F_0$. Since $F_0$ is unramified at $P$ and the cyclotomic field for $P^a$ is totally ramified, one may require $q\equiv1\bmod P^a$ as well.

For a fixed prime over $q$ in this frame let $(\pi_q)=\mathfrak d\mathfrak q$. Prescribe
$$
                                  \pi_q\equiv\beta\bmod P^a                        \tag{3}
$$
up to the global units of $K$. The residue norm is compatible because $N\pi_q=\ell q$. To see that the full prescription lifts, add the ray field $K(P^a)$ to the preceding fields. Local units at the prime above $P$ realize the full residue ray kernel, since $F_0$ is unramified there and the Hilbert field has already been fixed. More explicitly one can use the local unit idèles supported at the primes above $P$ of $F_0$: the local norms from its unramified components onto $\mathcal O_{K_P}^{\times}$ are surjective. To preserve $\zeta_{P^a}$, use the norm-one subgroup. A desired ratio with norm one only modulo $P^a$ can be lifted to exact norm one by multiplying a representative by the inverse square root of its norm in $1+P^a\mathbf Z_P$. Thus (3) gives a Chebotarev set of positive density. Adjoining all the other fields $K_i(P^a)$ and fixing an arbitrary lift of this Frobenius specifies a common frame at $q$ for the next step.

#### Moving the second pole in the same class in every field

Work over $F_0$ in the composite of these ray fields and $\mathbf Q(\zeta_{P^a})$. Relative Galois groups of these ray extensions are abelian. Consider the subgroup supplied by all local Teichmüller units above $P$ whose total norm to $\mathbf Q_P$ is one. It fixes $F_0$ and $\zeta_{P^a}$. Its action on the ray group of each $K_i$ is the product of the corresponding local norms, modulo global units, by Artin reciprocity. In either geometric convention one can replace all these local units by their inverses.

Write $H=\mathbf F_{P^2}^{\times}$ and $H^1=\ker(N:H\to\mathbf F_P^\times)$. For $K_i\ne K$, their compositum over $\mathbf Q$ is biquadratic, and $P$ has two degree-two primes there. Aligning their embeddings of $K$ and reversing those of $K_i$ gives the pair of residue norms
$$
                           (x,y)\longmapsto(xy,xy^P).                              \tag{4}
$$
The image with total rational norm one is **all of $H^1\times H^1$**: given $u,v\in H^1$, solve $y^{P-1}=v/u$ and put $x=u/y$. Residue norm maps from the completions of $F_0$ above these two primes are surjective, and lifts by Teichmüller units have the corresponding norms in characteristic zero. In fact these completions have residue degree two over $\mathbf Q_P$ by the choice of complex conjugation. Formula (4) shows that after fixing the $K$ component, the component in each individual $K_i$ remains uniform on $H^1$ before taking global-unit quotients. One may count tuples in the product of all the local residue unit groups themselves; no independence of three or more projections is asserted.

Fix the component in $K$ to be a primitive ninth root $\zeta_9$. For a given $K_i\ne K$ the fraction left with twelfth power equal to one is $12/(P+1)$, unchanged on passing to the global-unit quotient. Since $P+1>12|\mathcal K|$, there is a single tuple for which every such component has nontrivial twelfth power. Denote the resulting relative Artin element by $\delta$. It fixes the Hilbert fields in $F_0$ and the entire specified cyclotomic field.

For any one of the chosen primes $q$, take the second prime $r$ with Frobenius equal in the chosen frame to $\delta$ times the first Frobenius. Conjugacy-class Chebotarev supplies this representative by choosing a prime upstairs. For every $K_i$ the two prime ideals have the same class, and, since both Frobenius elements fix $K_i$, the ray value of a generator of $\mathfrak r_i/\mathfrak q_i$ is precisely the chosen component of $\delta$ modulo global units. It fails the twelfth-power condition at $P$ in every $K_i$, including $K$ since $\zeta_9^{12}\ne1$. In $K$ itself one may take
$$
                            \pi_r\equiv\beta\zeta_9\bmod P^a,\qquad
                            (\pi_r)=\mathfrak d\mathfrak r .                       \tag{5}
$$

Finally impose $r\not\equiv1\bmod p$ for every $p>37$, $p\ne P$, dividing $q-1$. Such primes divide neither $D_*$ nor $P$. The cyclotomic field of their squarefree product intersects the prescribed Galois extension trivially, since their sets of finite ramified primes are disjoint. Hence the additional conditions still leave positive density for $r$ with $q$ fixed. No prime $p>37$ other than $P$ can now survive the two split Tate residue tests. At $P$ the genuine two-prime obstruction (2) applies to all candidate fields. The signs at two-division and the two pole valuations $-2T$ in (1) are exact because $q,r\nmid 6du$. This proves the full-curve assertion. All fields, ideal classes and generators required to certify a proposed pair are finite arithmetic data.

#### Why the two separate tests pass

In $K$ the two individual class-power generators are $\pi_q^3/b$ and $\pi_r^3/b$. By (3) and (5) their images have twelfth power one modulo $P^a$; the second differs from the first by $\zeta_9^3$ and possibly a global unit. Each prime separately is therefore **outside** the one-pole sufficient set for the actual candidate list. The common ideal quotient instead gives the value of order nine modulo global units, hence is detected already at $P$.

There is a stronger consistency check at each single point. Define a character of ideals prime to $P$, with values in $(\mathcal O_K/P^a)^\times$, by choosing for each ideal $\mathfrak a$ a presentation $(z)\prod_j\mathfrak d_j^{m_j}$ and setting
$$
               \Phi(\mathfrak a)=z^{12}\prod_j\beta_j^{12m_j}\bmod P^a.
$$
Changing an exponent by $h_j$ changes $z$ by the compensating factor $b_j^{\mp1}$, and global units are killed by the twelfth power, so $\Phi$ is well-defined. It is a ray character with the original twelfth signature on principals, and its residue norm is $(N\mathfrak a)^{12}$. It also obeys $\Phi(\bar{\mathfrak a})=\overline{\Phi(\mathfrak a)}$, by evaluating $\mathfrak a\bar{\mathfrak a}=(N\mathfrak a)$. At either chosen prime the value has order dividing three, since its cube is the individual principal generator to the twelfth power. Because $\mu_{\exp\mathrm{Cl}(K)}$ is in the local norm-one units, ordinary class characters with values in these roots evaluate onto $\mu_3$ at $C$: decompose the class group into cyclic factors, or use its perfect pairing with its character group. Twisting $\Phi$ by an appropriate such character kills its value at the single chosen prime and preserves its norm and conjugation law. The twists chosen for the two primes must differ, by (2). This is an obstruction to **one and the same** signature on the original support, not an assertion that either signature is itself an elliptic-curve representation.

#### The class-independent relative density of the pair test

For orientation, fix any one imaginary quadratic $K$ and any class $C$ (of any order). Count ordered pairs of degree-one prime ideals of norm at most $X$ in $C$, omitting the diagonal and pairs of equal rational norms. For each inert $p>37$, the two primes individually have uniform ray residues on the class fibre. Conditional on both norms being one modulo $p$, their quotient has uniform residue in $H^1/\mathcal O_K^\times$. Thus the failure fraction for the pair certificate is
$$
  e_p=\frac{\gcd(12,p+1)}{(p-1)(p^2-1)}.
$$
Distinct $p$ give independent choices for each prime conditional on the fixed class, since their ray fields intersect the other blocks in the Hilbert class field. Hence the relative natural density of the pairs ruling out every exceptional prime with this $K$ by (2) is $\prod(1-e_p)>.999$. The bound follows by dropping inertness and summing each complete progression modulo 12 as in the single-pole estimate; explicitly $\sum e_p\le\sum_{(a,g)=(49,2),(41,6),(43,4),(47,12)} g[(a-1)^{-3}+(24(a-1)^2)^{-1}]<.001$. This density counts the stated certificate, with both primes used, in ideal-pair space. For pairs required individually to have norm one modulo a fixed integer supported on inert primes $>37$, the factors at its prime divisors instead become $1-\gcd(12,p+1)/(p+1)$ and are all positive. The Hilbert class constraint remains compatible with all those norm conditions since at each prescribed prime local inertia surjects onto its rational cyclotomic factor through the norm, independently of the other factors. There is no class-order loss even in this conditioned count.

For the tail one only needs the two congruences on the rational norms. For $Y<p\le X^{1/4}$ the ordinary Brun–Titchmarsh bound gives $O(X/(p\log X))$ choices per prime before the class condition, with at most two ideals above each. For $X^{1/4}<p\le X$ the trivial bound is $O(X/p)$ per prime. Relative to the square of the count in a fixed class these contribute $O_{K,C}(\sum_{n>Y}n^{-2})+o(1)$. Fixed cyclotomic conditions likewise affect only the constant in this tail bound, and local norm-one Teichmüller units together with the principal local units give the conditioned counts at every prescribed prime power. No sample exceptional primes enter the proof.

## 10. 真 Tate 单位与任意有限 CM 射线之外的原全排族

本节补充同一原负平方参数 \(J=-432(u^2-v^2)^2/(uv)^2\)，\(u,v>0\) 互素且素于 \(6\)。若原曲线确有深度 \(P=p^h\)，每枚裂于 \(M=\mathbf Q(\sqrt{-3})\) 的真极点 \(q\) 除了 \(q\equiv1\bmod P\)，还必满足 \(432\in\mathbf F_q^{\times P}\)。这是原 Tate 扩张类的条件；仅检查 CM 范数单位或射线条件不能替代它。

令 \(d_p=v_p(432^{p-1}-1)\)，在 \(m=3,6\) 中选 \(p\nmid864+\epsilon\) 的 \(m\)，其中 \(\Phi_m(X)=X^2+\epsilon X+1\)。每个 \(a\ge h\) 都有
\[
 \operatorname{rad}\Phi_{mp^a}(432)\mid uv\quad\Longrightarrow\quad h<d_p.
\]
特别 \(d_p=1\) 时排除第一层。若 \(d_p>1\)，此式只给实际表示深度的必要上界，不能从人为选择的分母幂指数推出相同表示深度，也不据此宣称已经排掉 Wieferich 素数。

对每个 \(p>37,\ p\equiv2\bmod3\)，包括 \(d_p>1\)，下面的全局范数构造另给**第一层**排除。可先指定任大 \(B\)、任意有限 Galois 扩张 \(H/\mathbf Q\) 含 \(M,\mu_{p^a}\)，只须二处歧化指数素于 \(p\)。构造一个整本原元的范数多项式 \(f\) 及一条算术级数，使其正值的所有素因子 \(>B\) 并在 \(H\) 全裂，至少一枚使 \(432\) 非 \(p\) 次剩余，还能固定一枚 \(q_0\) 的估值恰一。取 \(u=f(n)^{p^b},v=1\)，或用第二个互素范数值使两坐标皆任大，原分母在 \(q_0\) 的估值恰 \(2p^b\)，所以全部异常候选只可能是这个 \(p\)，继而被实际 Tate 单位排除。负的非整 \(J\) 保证非CM。

\(H\) 可包含任意固定 \(M/i\) 的 \(6^c p^a\) 射线域，以及 \(\mathbf Q(A_1[p^a])\)，\(A_1:y^2=x^3+1\)。因此每个极点的 CM 射线、单位及同一比较曲线的实际有限层 Frobenius 都可预先过关。还可在任何预先固定的有限有理素数集合、任意固定 \(N\)，同时要求原 \(C[N]\) 与同一 \(A_1[N]\) 的局部辛同构。此结论展示原极点上的独立阻碍，并不声称任意原输入都含这样的范数值。

固定源为提交 d40e8b56517c203d6e636cb6cfc01e8c11356979、blob 5efdfbf8d908ec439b9b40578d8569442a690541，[完整原稿](../notes/2026-12-07-the-tate-unit-at-negative-square-poles-and-an-obstruction-beyond-the-cm-rays.md)。root全文审阅并逐项核对标量 Tate 线、圆分估值、单一全局 Hilbert 积、全部多项式因子在同一 \(H\) 全裂、简单因子及有限层辛比较。Hilbert 非退化/范数判据取 [Milne III.4.4–4.5](https://www.jmilne.org/math/CourseNotes/CFTc.pdf#page=122)，局部公式与积公式取 [Milne VIII.5.8、5.10](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=257)，两处主文均由root直接读取。无原 \(p\) 扫描。

### 完整 Tate 单位及全局范数证明


Let \(u,v\) be distinct coprime positive integers prime to \(6\). Put \(S=u^2-v^2\) and \(J=-432S^2/(uv)^2\). For an original rational non-CM curve of this invariant, every attained exceptional nonsplit-normalizer depth \(P=p^h\), \(p>37\), has quadratic field \(M=\mathbf Q(\sqrt{-3})\), with \(p\equiv2\bmod3\). All pole valuations give \(P\mid v_q(uv)\). Thus \(u,v\) are positive \(P\)-th powers. We use the [full-depth source](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) for this field and [R2](../results.md) for the multiplicative local representation. The proofs below use the original curve through its own Tate parameter.

### The fixed unit and the exact cyclotomic bound

If \(q\mid uv\) splits in \(M\), then
\[
                   q\equiv1\bmod P,\qquad 432\in\mathbf F_q^{\times P}.       \tag{1}
\]
Indeed the projective rotation at this pole belongs to the nonsplit Cartan. The local linear representation preserves the Tate line, after a quadratic twist if necessary. A multiplication in the unramified quadratic algebra modulo \(P\) preserving a primitive rank-one direct summand is scalar: a generator of that summand is a unit in the quadratic algebra. Thus the whole local action is scalar. After untwisting, the Tate representation has trivial action on the quotient, so is itself trivial. In particular \(\mu_P\subset\mathbf Q_q\) and its extension class \(t_{\rm Tate}\) vanishes in \(\mathbf Q_q^\times/\mathbf Q_q^{\times P}\). The local Tate parameter is \(J^{-1}\) times a principal unit, a \(P\)-th power since \(q\ne p\). Also \(uv\) is a \(P\)-th power and \(S\) reduces to the signed square of the other, unit coordinate. These are \(P\)-th power units modulo \(q\), including the sign since \(p\) is odd. The formula for \(J^{-1}\) proves (1). At an inert pole \(q\equiv-1\bmod P\); every \(\mathbf F_q\)-unit is then a \(P\)-th power. No choice of a CM Frobenius unit was made here.

Let \(A=432\), \(d_p=v_p(A^{p-1}-1)\) and choose \(m=3\) or \(6\), writing \(f_m(X)=X^2+\epsilon X+1\) with \(\epsilon=1\) or \(-1\), such that \(p\nmid2A+\epsilon\). The choice always exists. For each integer \(a\ge h\) define \(T_a=\Phi_{mp^a}(A)\). Then
\[
               \operatorname{rad}(T_a)\mid uv
                 \quad\Longrightarrow\quad h<d_p.                            \tag{2}
\]
Every prime \(q\mid T_a\) has \(\operatorname{ord}_q(A)=mp^a\). The only possible imprimitive divisors are among \(2,3,p\); the first two divide \(A\), while \(p\equiv2\bmod3\) precludes a root of \(f_m\) modulo \(p\). Equivalently \(T_a=f_m(A^{p^a})/f_m(A^{p^{a-1}})\equiv1\bmod p\). All these primes split in \(M\) and exceed \(mp^a\). If they divide \(uv\), (1) and their exact orders force \(mp^{a+h}\mid q-1\). Their product with multiplicity gives \(p^{a+h}\mid T_a-1\). On the other hand, with \(x=A^{p^{a-1}}\),
\[
 T_a-1=\frac{(x^p-x)(x^p+x+\epsilon)}{f_m(x)},\qquad
 v_p(T_a-1)=a-1+d_p .
\]
The second factor in the numerator and the denominator are units by construction. This proves (2). The integer \(a\) can grow independently of \(h\). When \(d_p=1\) the same divisor condition forbids \(p\) already at depth one. When \(d_p>1\), (2) bounds attained depth: a prescribed common multiple of the pole valuations does not by itself give a lift of an exceptional representation to that depth.

### A norm polynomial for every \(p\), including base-\(432\) Wieferich primes

Fix any \(p>37\), \(p\equiv2\bmod3\), any \(a\ge1\) and any bound \(B\). Let \(H/\mathbf Q\) be a finite Galois extension containing \(M,\mu_{p^a}\), with \(p\nmid e_{\mathfrak l}(H/\mathbf Q)\) at \(2\). There is an effectively constructible monic irreducible integer polynomial \(f\) of degree \([H:\mathbf Q]\), and an arithmetic progression of positive integers \(n\), with the following properties for every sufficiently large \(n\) in that progression.

* Every rational \(q\mid f(n)\) exceeds \(B\) and splits completely in \(H\).
* At least one of the actual prime divisors \(q\mid f(n)\) has \(432\notin\mathbf F_q^{\times p}\). In particular \(\operatorname{rad}(f(n))\mid uv\) excludes \(p\) at its first layer, regardless of \(d_p\).
* The progression may be chosen so that a fixed prime \(q_0>B\) divides \(f(n)\) to order exactly one. Taking \(u=|f(n)|^{p^b}\), \(v=1\) for any \(b\ge1\) then gives an infinite family with **no exceptional prime \(r>37\)**. Indeed the valuation of the reduced \(J\)-denominator at \(q_0\) is \(2p^b\), forcing any such \(r\) to equal \(p\), and the preceding obstruction excludes \(p\) already modulo \(p\). These \(J\) are genuinely nonintegral and hence non-CM.

Here \(H\) may include the ray fields of both \(M\) and \(\mathbf Q(i)\) modulo \(6^c p^a\), for any fixed \(c\ge1\), as well as \(\mathbf Q(\mu_{p^a})\). Their compositum is Galois over \(\mathbf Q\). At \(2\), local ramification in each quadratic ray field has order dividing a power of \(2\) times \(3\), by the unit filtration, also accounting for the initial quadratic extension. The compositum has inertia group injecting into the product of those inertia groups. Thus \(p\nmid e_{\mathfrak l}\). Each of the resulting pole primes splits in both CM fields and in the cyclotomic field. In each CM field it has a principal prime generator congruent to \(1\) modulo \(6^c p^a\). In particular this construction may impose the principal identity class, a stronger requirement than the allowed residual-unit alternatives in the [two-field CM-ray test](../notes/2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md). All the detecting pole primes can have arbitrarily large norm. The proof forces a failure without a search over individual \(q\) or original exceptional primes.

#### Construction and proof

At a selected \(\mathfrak l\mid2\) of \(H\), choose a residue unit \(t\) which is not a \(p\)-th power, and take its Teichmüller lift. Such units exist since \(\mu_p\) injects into the residue field. As \(v_{\mathfrak l}(432)=4e_{\mathfrak l}\) is prime to \(p\), the tame Hilbert symbol \((432,t)_{\mathfrak l,p}\ne1\). Prescribe the unit \(1\) at every other place over \(2\) and at every place over \(3\). At each place over \(p\) prescribe the class \(1\bmod p^2\mathcal O_H\); this entire ball consists of \(p\)-th powers, by the local logarithm and exponential (absolute depth \(2-1>1/(p-1)\)). Fix also \(-\gamma\equiv1\) at every rational prime at most \(\max(B,[H:\mathbf Q])\) outside \(6p\). The Chinese remainder theorem chooses an integral \(\gamma\) with \(-\gamma\) in these neighborhoods. Choose it primitive for \(H/\mathbf Q\): a nonzero ideal coset spans the full rational vector space affinely and cannot lie in the finite union of proper intermediate fields. More explicitly, translating an initial solution by integer multiples of a fixed primitive integral element times a rational integer in the modulus avoids every proper subfield with at most one excluded multiple for each. Let \(f(X)=N_{H/\mathbf Q}(X-\gamma)\).

Take \(n\equiv0\) modulo a sufficiently high rational integer consisting of these prescribed prime powers. Then \(\alpha=n-\gamma\) retains the chosen Hilbert symbols, and \(f(n)\) is prime to all of the prescribed rational primes. Every additional \(q\mid\operatorname{disc}(f)\) exceeds \([H:\mathbf Q]\); exclude the at most \(\deg f\) roots of \(f\bmod q\) by one further CRT choice. Any remaining \(q\mid f(n)\) is unramified and coprime to the index of \(\mathbf Z[\gamma]\). Its root \(n\bmod q\) gives a residue-degree-one prime of \(H\), so \(q\) splits completely because \(H/\mathbf Q\) is Galois.

The global \(p\)-Hilbert product for \((432,\alpha)\) now proves the assertion. All archimedean places are complex. All places over \(6p\) give \(1\) except the specified dyadic place. Away from \(6p\alpha\), both arguments are units at residue characteristic prime to \(p\), so their symbol is \(1\). Consequently some place dividing \(\alpha\) has nontrivial symbol. Its rational residue field is \(\mathbf F_q\); the tame formula forces \(432\notin\mathbf F_q^{\times p}\). This uses the actual local factors of a single global algebraic integer. The local norm criterion, tame formula and product law are in [Milne, Class Field Theory, Chapters III and VIII](https://www.jmilne.org/math/CourseNotes/CFT.pdf).

For the last assertion choose any positive \(n_0\) in the progression with \(f(n_0)>1\). For every \(q_0\mid f(n_0)\) its root is simple. Among \(n\equiv n_0\bmod q_0\) exactly one lift modulo \(q_0^2\) makes \(f(n)\equiv0\bmod q_0^2\); avoid that lift. This extra condition is compatible with the preceding progression because \(q_0\) does not divide its modulus. It is also possible to arrange \(|f(n)|\equiv1\bmod L\) for any prescribed fixed finite product of prime powers \(L\): at extra prime powers prescribe \(-\gamma\equiv1\) and \(n\equiv0\); at \(2,3,p\) use the same local neighborhoods to sufficiently high precision. In the selected dyadic component the norm of the Teichmüller lift is \(1\) in \(\mathbf Q_2\), since it has odd order and the only roots of unity in \(\mathbf Q_2\) are \(\pm1\). The other local components have norm \(1\) at the prescribed centers. On taking \(n\) large the polynomial is positive, so these norm congruences have the stated sign. This last choice concerns the parameter congruences only.

If both pole coordinates are wanted nontrivial, first construct \(f\) and a first \(n_1\) with value \(D_1=f(n_1)>1\) having the simple divisor \(q_0\). Before repeating the construction add every prime of \(D_1\) to the finite list of prescribed units for a second polynomial, and use any of its sufficiently large values \(D_2\). The relatively prime coordinates \(u=D_1^{p^b}, v=D_2^{p^b}\) retain the valuation \(p^b\) at \(q_0\). Every pole on both sides still satisfies all the splitting requirements. This step allows arbitrary growth of both coordinates and supplies the same absolute conclusion.

#### Preserving any prescribed finite local comparison

There is a stronger option for the one-coordinate family \(u=f(n)^{p^b},v=1\). Before choosing \(\gamma\), fix any finite set of finite rational places \(\mathcal S\), any finite torsion level \(N\ge1\), and the one CM curve \(A_1:Y^2=X^3+1\). At every \(\ell\in\mathcal S\) all constructed original curves may be required to satisfy
\[
        C[N]\big|_{G_{\mathbf Q_\ell}}\ \simeq\
             A_1[N]\big|_{G_{\mathbf Q_\ell}}
\]
with the Weil pairings preserved. The set can include \(2,3,p\). This is a statement at any fixed finite level, independent of the first-layer failure at a large prime of the varying denominator.

Indeed for a sufficiently small nonzero \(t\in\mathbf Q_\ell\), let \(x_\ell=(1+4t^3)^{1/(2p^b)}\) with value near \(1\). With \(u=x_\ell^{p^b}\) we have \(S=4t^3\). On the actual model \(C:y^2=x^3-3S^2x+2(u^2+1)S^2\), the change \(x=(2t)^2X,\ y=(2t)^3Y\) gives
\[
                        Y^2=X^3-3t^2X+1+2t^3.
\]
This is a smooth elliptic family at \(t=0\) over \(\mathbf Q_\ell\). Its finite étale scheme of symplectic isomorphisms at level \(N\) to the constant \(A_1[N]\) has the rational identity over \(t=0\), hence has a section on a sufficiently small \(\ell\)-adic neighborhood, by the étale inverse function theorem. Fix such a nonzero \(t\); with this one change of coordinates the same conclusion persists when \(f(n)\) is sufficiently close to \(x_\ell\). The argument works also when \(\ell\mid N\) since the base field has characteristic zero.

Write \(d=[H:\mathbf Q]\). By making \(t\) smaller, take the \(d\)-th root \(s_\ell=x_\ell^{1/d}\in\mathbf Q_\ell\) arbitrarily close to \(1\), using the logarithm. At all components of \(H\otimes\mathbf Q_\ell\) prescribe \(s_\ell\) as the center for \(n-\gamma\); when \(\ell=2\) multiply its selected component by the former Teichmüller lift. The resulting algebra norm is exactly \(x_\ell\), and the tame symbols and the required \(p\)-adic \(p\)-power condition are unchanged. The simultaneous CRT may use neighborhoods as small as required. All these primes give unit \(f(n)\) and are excluded from its support. This proves the finite local comparison for the same parameter and the same fixed CM curve. One may include \(\mathbf Q(A_1[p^a])\) in \(H\): its dyadic inertia has order prime to \(p\) by potentially good reduction there. Complete splitting of each pole prime then also makes the comparison curve's actual Frobenius the identity at level \(p^a\). An \(\ell\)-adic isomorphism on the whole Tate module for the specified local places is not needed.

#### 实位的同一有限层比较

若指定集合还含实位，原模型也满足同一结论。它的 \(A=-3S^2<0\)、\(B=2(u^2+v^2)S^2>0\)，且 \(4A^3+27B^2>0\)。先保持 \(B\) 而把 \(A\) 沿实线段增至零，再在 \(A=0\) 把 \(B\) 沿正实数移至一，整条路径的判别式都非零，终点为 \(A_1\)。沿此实光滑椭圆曲线路径传递有限 \(N\) 挠群，得到保 Weil 配对且与复共轭相容的同构。故上述有限素数处的构造可同时附加实位；没有声称无限 Tate 模层的局部同构。


## 应用补充：定向三阶字符与相邻范数

完整证明移至同母附页[R2109：原定向 CM 极点消费者](R2109-oriented-cubic-pole-consumers.md)，保留本正文全部已登记结论。新增真 \(\pi_-^3=1\pmod P\) 与匹配时 \(\pi_-=1\)，相邻 \(N(T),N(T+1)\) 的全大素数排除，以及通过旧单位商和 Tate 单位条件但被负相位排除的原参数族；不在检测极点声称固定 CM torsion Frobenius 恒等。
