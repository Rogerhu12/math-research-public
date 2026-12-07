# R2100 — 原分母的同一理想类、双边本原除子及完整短式族

## 1. 同一原曲线的精确理想类约束

设 $E/\mathbf Q$ 非 CM，$J=m/n$ 既约，$n>1$。令 $P$ 为同一原曲线任意一组异常素数 $\ell>37$ 的真实非分裂 Cartan 正规化子整层 $\ell^{b_\ell}$ 的乘积。原整层 Tate 律给 $n=B^P$，$B>1$。

对任意 $(t,n)=1$、$|t|<2n$，置
$$
F=\mathbf Q(\sqrt{t^2-4n^2}),\qquad
\xi=\frac{t+\sqrt{t^2-4n^2}}{2n}.
$$
原 $\xi$ 确定同一个理想类 $[\mathfrak c]$，其精确阶
$$g\mid\gcd(P,\exp\operatorname{Cl}(F)).$$
令 $N=P/g$。对每个 $e\mid N,\ e>1$，存在互异的两枚素数 $r_e^-,r_e^+$，满足
$$
(r_e^-)^2\mid 2n-t,\quad (r_e^+)^2\mid2n+t,\quad
2e\mid r_e^\pm-\left(\frac{D_F}{r_e^\pm}\right). \tag{1}
$$
所有这些素数避开 $2nD_F$，跨两个符号及全部 $e$ 均互异。若任一坐标平方自由，则 $g=P$，所以同一个 $\operatorname{Cl}(F)$ 元素有精确阶 $P$。

若 $0<J<1728$ 且 $432\mid m$，取 $t=m/432-2n$，则 $F=\mathbf Q(\sqrt{c_4(E)})$；两坐标是
$$m/432,\qquad(1728n-m)/432.$$
因此每一侧的平方部分至少有 $\tau(P/g)-1$ 个互异素因子。若某一侧没有素数 $r$ 满足 $\ell\mid r-\chi_F(r)$，则整个原深度 $\ell^{b_\ell}$ 必整除 $g$，不只是整除类数一次。

对任意非整 $J$，依次取 $c=\lfloor J\rfloor-1,\ldots,\lfloor J\rfloor+2$ 和 $t=m-cn$，得到四个实际虚二次域、四个精确类及八个不同邻近整数上的平方除子。跨这四次检验的见证素数仍全部互异；不假设四域类数有一致上界。

## 2. 已完整排除的无限原曲线族

下列每个整短式的非 CM、非奇异成员，对每个素数 $p>37$ 都有满 $\mathrm{GL}_2(\mathbf F_p)$ 像；$C$ 任意整数：

| 原短式 | 参数范围 |
|---|---|
| $y^2=x^3+x+C$ | 全部 $C$ |
| $y^2=x^3+3x+C$ | 全部 $C$ |
| $y^2=x^3+3d s^2x+C$ | $d\in\{19,43,67,163\}$，$s\ne0$ 的素因子全在 $6d$ 中 |
| $y^2=x^3-3x+C$ | $C\equiv3\pmod6$ |

前三行及其全部有理二次扭由 (1) 的双边见证给出。对于一般 $y^2=x^3+Ax+C$、$A>0$，若 $F=\mathbf Q(\sqrt{-3A})$ 在 $2,3$ 都不裂，那么 $432\mid m$，(1) 的两枚素数分别来自 $A,C$ 且避开 $6D_F$。若任一侧不存在所需见证，原全部 $\ell$ 深度就必须由同一个类阶支付。表中六个域的类群均平凡，且 $A$ 的素因子不能提供见证，因此原异常不存在。

### 2.1 六个类群与小素分解的短证书

这里无需引用类数一域的完整分类。对 $d=1,3,19,43,67,163$，基本判别式分别为 $-4,-3,-19,-43,-67,-163$。Minkowski 的二次域界保证每个理想类有范数至多 $(2/\pi)\sqrt{|D_F|}$ 的整理想。其上界分别小于 $2,2,3,5,6,9$。相应需要检查的有理素数是：

| $d$ | 界内的有理素数及类型 |
|---|---|
| $1,3$ | 无范数 $\ge2$ 的理想需要检查 |
| $19$ | $2$ 惰 |
| $43$ | $2,3$ 惰 |
| $67$ | $2,3,5$ 惰 |
| $163$ | $2,3,5,7$ 惰 |

惰性素数的素理想就是 $(q)$、范数 $q^2$，因此这些小范数理想均主。逐项平方剩余计算证明上述惰性；此外 $d=1$ 时 $2$ 歧、$3$ 惰，$d=3$ 时 $2$ 惰、$3$ 歧，其余四域的 $2,3$ 均惰。于是所用六域全部类数一且两处不裂。

### 2.2 整 $j$ 边界全部付清

在上述不裂条件下，归一比例 $4A^3:27C^2=U:V$ 有 $(U,V)=1$，且 $3\nmid U+V,\ v_2(U+V)\le2$。若 $J$ 整，则 $U+V\mid1728$，故只剩 $J=864,432,1296$。可用模型 $(A,C)=(3,2),(9,18),(9,6)$；它们只在 $2,3$ 可能坏。

每个真实异常商只能是 $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$ 之一，$23$ 在四域都惰。root 对同一个 $\mathbf F_{23}$ 逐点实际核算，得到：

| $(A,C)$ | 零值数 | 非零平方数 | 非平方数 | $a_{23}$ |
|---|---:|---:|---:|---:|
| $(3,2)$ | $1$ | $13$ | $9$ | $-4$ |
| $(9,18)$ | $1$ | $14$ | $8$ | $-6$ |
| $(9,6)$ | $1$ | $7$ | $15$ | $8$ |

三个迹均非零且绝对值小于 $p>37$，与原外陪集迹零矛盾。二次扭只变共同标量号，不改变所需排除。这是固定证明证书，没有扩扫原异常素数。

第四行另有直接完整证明：其既约分母为 $C^2-4$，两个正因子 $|C|-2,|C|+2$ 互素且差四。原 Tate 律迫它们分别为 $p$ 次幂，而不同正 $p$ 次幂的差至少 $2^p-1>4$。

## 3. 原始定理与根核查

完整源固定自 d6dc6882218ebcd3bb18773530e704228503c508，blob 47c44229328174f8d45104bb818342c133407029，[原 note](../notes/2026-12-07-the-original-intermediate-quadratic-field-and-two-primitive-divisors-at-each-exceptional-depth.md)。root 已全文核读算术，kummer 完整独审通过。

证明实际构造 $(\xi)=\mathfrak c^P$，取 $\mathfrak c^g=(\zeta)$ 并用虚二次域的有限单位根及 $(P,6)=1$ 调整至 $\xi=\zeta^{P/g}$。置 $b=B^g,\alpha^2=b\zeta,\beta=b/\alpha$；$(\alpha,\beta)$ 和 $(\alpha,-\beta)$ 均满足 Lehmer 对的整数性、互素性及非挠条件。每个 $e>1$ 都大于 $37$，所以 [Bilu–Hanrot–Voutier Theorem 1.4，作者原稿](https://scispace.com/pdf/existence-of-primitive-divisors-of-lucas-and-lehmer-numbers-42oopgc0q5.pdf) 的 $e>30$ 结论适用。该定义及完整阈值也由 [Patel，§2，Theorem 2](https://arxiv.org/pdf/1910.07453) 明确列出；root 已直接核读后一研究论文的该节。BHV 原稿的机器抽取有字体乱码，不把这一抽取声称为全文可读。

两列本原素使 $\zeta$ 的剩余阶分别精确为 $e,2e$，而共轭取逆；这同时排除歧素、二及跨列重复。恒等式
$$
\xi+\xi^{-1}\mp2=(\xi\mp1)^2/\xi
$$
在未歧处给原有理坐标的平方整除。一般实二次域的无限阶单位不能用这个有限单位根步骤吸收；下附实号部分只处理真正分裂的二次代数。

R2099 已给固定任一系数支撑的有效界。本条新增具体同一类阶、全部深度余因子的逐个双边证书，以及上表全部 $p>37$ 的完整排除；不把四个变化类群的大指数情形视作已排。

## 4. 完整证明

### 原分母幂的同一个理想类与两个分子的本原素因子

设 $E/\mathbf Q$ 非 CM，$J=m/n$ 为既约非整 $j$ 不变量，$n>1$。$P$ 是任意有限组异常素数 $\ell>37$ 的各自原非裂 Cartan 正规化子整层幂 $\ell^{b_\ell}$ 的乘积。真 Tate 分母律给 $n=B^P$，$B>1$（R2 的整层版本，同一原分母的剪切初项不能是 $\mathbf F_{\ell^2}$ 中的非零幂零元）。以下假定 $P>1$。

#### 一、同一理想类控制的双边本原除子

先取任意 $t\in\mathbf Z$ 满足 $(t,n)=1,\ |t|<2n$。设
$$
 F=\mathbf Q(\sqrt{t^2-4n^2}),\qquad
 \xi=\frac{t+\sqrt{t^2-4n^2}}{2n}.
$$
有一个由 $\xi$ 和 $P$ 决定的理想类，其阶 $g$ 整除 $P$；置 $N=P/g$。对每个 $e\mid N,\ e>1$，存在各一个素数 $r_e^-,r_e^+$ 满足
$$
 (r_e^-)^2\mid 2n-t,\qquad (r_e^+)^2\mid 2n+t,\qquad
 2e\mid r_e^\pm-\left(\frac{D_F}{r_e^\pm}\right). \tag{1}
$$
它们避开 $2nD_F$；遍历两列、所有 $e$ 所得素数互异。特别当 $2n-t$ 或 $2n+t$ 平方自由时，$\mathrm{Cl}(F)$ 中存在一个精确 $P$ 阶元素。

**实际理想。** $\xi\bar\xi=1$ 且 $\xi+\bar\xi=t/n$。在 $q\nmid n$，两根都是整单位。在 $q\mid n$，它们的赋值一正一负，因迹的负赋值精确为 $-v_q(n)$。在 $\mathbf Q_q$ 上二次方程的 Newton 多边形有两条单长边（或用 $n\xi$ 的方程 $Z^2-tZ+n^2=0$ 在 $q$ 有两个不同单根 $0,t$），故 $q$ 在 $F$ 裂。择零侧的一个素理想 $\mathfrak q$，令 $\mathfrak b=\prod_{q\mid n}\mathfrak q^{v_q(B)}$，$\mathfrak c=\mathfrak b/\bar{\mathfrak b}$。则 $(\xi)=\mathfrak c^P$。所称 $g$ 即 $[\mathfrak c]$ 的精确阶，$g\mid\gcd(P,\exp\mathrm{Cl}(F))$。取 $(\zeta)=\mathfrak c^g$，其范数为正有理单位，恰为1。$\xi/\zeta^N$ 是 $F$ 的单位根，阶只可能整除 $4$ 或 $6$。$N$ 素于 $6$，故可改变 $\zeta$ 的单位根因子使 $\xi=\zeta^N$，取向相反只会使类和 $\zeta$ 一并取逆。$B>1$ 保证 $\zeta$ 非挠。

**两个 Lehmer 对。** 置 $b=B^g$，取 $\alpha^2=b\zeta,\ \beta=b/\alpha$。则 $\beta^2=b\zeta^{-1}$；这两个平方在零、极两侧的赋值均非负，故 $\alpha,\beta$ 均是代数整数。$\alpha\beta=b$，$\alpha/\beta=\zeta$，且
$$
 (\alpha\pm\beta)^2=b(\zeta+\zeta^{-1}\pm2)\in\mathbf Z\setminus\{0\}.
$$
每个 $q\mid b$ 处 $\zeta+\zeta^{-1}$ 的赋值为 $-v_q(b)$，故这两个整数都素于 $b$。因此 $(\alpha,\beta)$ 与 $(\alpha,-\beta)$ 都是真 Lehmer 对。对 $e>1$、$e\mid N$ 必有 $e>37$，Bilu–Hanrot–Voutier Theorem 1.4 分别给本原素数。按其定义，本原素不整除 $(\alpha^2-\beta^2)^2$ 及前面各项。它也不整除 $b$，因为 $\alpha,\beta$ 在每个 $q\mid b$ 处一个是单位另一个非单位，Lehmer 项为单位。因此对每个所取剩余域，$\alpha/\beta$ 或 $-\alpha/\beta$ 的阶精确是 $e$；若阶较小，则归约较早的相应 Lehmer 项，分母因本原性为单位，得到矛盾。因 $e$ 为奇数，两组分别给 $\zeta$ 的精确阶 $e$、$2e$（先排 $r=2$：$\zeta$ 在 $F$ 的绝对剩余域至多 $\mathbf F_4$，阶大于37不可能）。$F$ 中的共轭作用取逆，故若 $r$ 分歧则 $\zeta\equiv\zeta^{-1}$ 矛盾。若 $r$ 未歧，阶整除 $r-\chi_F(r)$；该数为偶数，给出 (1) 的两式。一个有理 $r$ 的两个可能标记互为逆元，阶相同，从而全部所取素数互异。因 $N/e$ 为奇数，$\xi=\zeta^N$ 在两组素数分别等于 $1$、$-1$ 模素理想。由
$$
 \xi+\xi^{-1}-2=(\xi-1)^2/\xi,\qquad
 \xi+\xi^{-1}+2=(\xi+1)^2/\xi
$$
且 $r$ 未歧、$r\nmid n$，原有理数的正赋值至少2，得到 (1)。

#### 二、两个特殊值与同一原曲线

若 $0<J<1728,\ 432\mid m$，取 $t=m/432-2n$，自动与 $n$ 互素。上述 $F$ 是
$$
 \mathbf Q(\sqrt{J(J-1728)})=\mathbf Q(\sqrt{c_4(E)}).
$$
后一等式用 $J=c_4^3/\Delta,\ J-1728=c_6^2/\Delta$，因子 $c_4^2c_6^2/\Delta^2$ 是原有理平方。在这里 $(1)$ 给两个原整数 $m/432$、$(1728n-m)/432$ 各自的平方部分。若 $g<P$，这两个部分至少分别含 $\tau(P/g)-1$ 个不同的素因子。特别对某个 $\ell^{b_\ell}\parallel P$，若一侧平方部分的全部素数均不满足 $\ell\mid r-\chi_F(r)$，则 $\ell^{b_\ell}$ 整除这个同一理想类的阶。该推论直接取 $e=\ell$；$r-\chi_F(r)$ 还能保留完整 $P/g$。

例如 $J=1728u^2/(u^2+v^2)$，$u,v$ 为非零互素整数，$F=\mathbf Q(i)$。$u^2+v^2$ 素于3，且二进赋值至多1，故约分以后 $432\mid m$。$g=1$，所以每个 $e>1$ 整除 $P$ 时，$u$ 与 $v$ 各有一个满足 $2e\mid r-(\frac{-4}{r})$ 的素因子，且这些素数共 $2(\tau(P)-1)$ 个、互不相同。例如任一边的所有素数均不大于 $79$，则 $P=1$，因为 $2e\ge82$。更一般，固定一端允许任意指数的素集 $S$，任一异常素数必须整除某个 $r-(\frac{-4}{r})$（$r\in S$，$r$ 奇），并且有同一个 $r$ 支付整个 $P$。对曲线 $Y^2=X^3+3A^2X+C$，将 $u/v=2A^3/C$ 化到最低项即为这个参数，从而对所有整数 $C$ 及给定素支撑的全部 $A$ 均有上述显式界。此族的整值恰有 $J=864$，因为互素参数 $u^2+v^2$ 要整除 $1728$ 而它既素于 $3$，二进赋值又至多 $1$。用代表 $E_0:Y^2=X^3+3X+2$，各二次扭共用其射影像。$E_0$ 在 $2,3$ 外处处好，原 $\ell$ 处 Cartan 商域未歧且为虚二次域，故它只能是 $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$ 之一。$23$ 在四域均惰。模 $23$ 时 $X^3+3X+2$ 在 $X=18$ 取零，在 $X=0,1,2,4,5,6,8,11,12,15,16,19,20$ 取非零平方，其余九项为非平方，故 $a_{23}=-4$。外陪集迹为零模 $\ell>37$ 给出矛盾。因此这个显式族的全部非 CM 成员均服从所述素数限制，已包含唯一整值。

#### 三、只指定短式的一项及两个小素的分解型

更一般地，设整短式为 $Y^2=X^3+AX+C$，其中 $A>0,\ C\ne0$。令 $F=\mathbf Q(\sqrt{-3A})$，假定 $2,3$ 均不在 $F$ 裂。把 $4A^3:27C^2$ 按原比例化为互素正整数 $U:V$，则 $J=1728U/(U+V)$，$F=\mathbf Q(\sqrt{-UV})$。若 $3\mid U+V$，则 $-UV\equiv U^2\ne0\bmod3$，迫3裂。若 $8\mid U+V$，则 $-UV\equiv U^2\equiv1\bmod8$，迫2裂。因此 $(U+V,1728)\mid4$，约分后的 $m$ 自动被 $432$ 整除。

若 $J$ 非整，取第一节的同一类阶 $g$。对每个 $1<e\mid P/g$，所得两枚互异素数均不除 $6D_F$，分别整除 $A,C$，且各自满足 (1)。这是因为 $m/432=4U/(U+V,1728)$，另一边同式以 $V$ 代 $U$。故对任一 $\ell>37$，只要 $A$ 或 $C$ 有一边的所有素因子中均无 $r\nmid6D_F$ 满足 $\ell\mid r-\chi_F(r)$，则原异常深度 $\ell^{b_\ell}$ 必整除 $\exp\mathrm{Cl}(F)$。特别当 $F$ 类数为一时，这样的 $\ell$ 均不异常。比如可取 $F=\mathbf Q(\sqrt{-d})$，$d=1,3,19,43,67,163$，这些域的类数及在 $2,3$ 的分解型满足上式。所有 $Y^2=X^3+X+C$ 的非 CM 成员在每一 $\ell>37$ 有满像；前一节给出的 $Y^2=X^3+3X+C$ 也在此范围。对 $d=19,43,67,163$，取任意 $A=3d s^2$，允许 $s$ 含 $6d$ 支撑上的任意幂，则没有可作所需见证的 $r\mid A$，故全部 $C$ 的非 CM 成员仍有同一满像结论。

在上述 $2,3$ 不裂条件下，整 $J$ 迫 $U+V\mid1728$，故 $U+V$ 为2或4，只有 $J=864,432,1296$ 三个值。三个相应整短式可取 $(A,C)=(3,2),(9,18),(9,6)$，均只可能在 $2,3$ 坏。上节的同一 $23$ 在四个可能原商域皆惰。在 $\mathbf F_{23}$ 上，对三个右侧多项式，其函数值为零、非零平方、非平方的计数依次为 $(1,13,9),(1,14,8),(1,7,15)$，可用平方表 $\{1,2,3,4,6,8,9,12,13,16,18\}$ 直接核对。三个真实迹为 $-4,-6,8$，均排除所有 $\ell>37$。因此本节明确的整短式族无须另加非整假设。

#### 四、$J<0$ 或 $J>1728$ 时的分裂二次代数

若 $432\mid m$ 且 $J(J-1728)$ 为非零有理平方，则 $T=J/432-2$ 满足 $T^2-4\in\mathbf Q^{\times2}$。两根 $T=\xi+\xi^{-1}$ 均在 $\mathbf Q$。写 $\xi=a/b$ 为互素非零整数之比，有 $T=(a^2+b^2)/(ab)$，这个分式已既约，故 $|ab|=n=B^P$。改取原方程的另一根不影响下述结论。$a=x^P,\ b=y^P$ 可用有符号整数表示，且 $x/y\ne\pm1$。取 $(x,y)$ 与 $(x,-y)$ 两对，对 $1<e\mid P$ 用同一 BHV 定理，即有两枚不同奇素数在其本原剩余域 $\mathbf F_r$ 中分别使 $x/y$ 有精确阶 $e$、$2e$。因此 $r\equiv1\bmod 2e$。两个平方 $|a-b|^2,|a+b|^2$ 正是 $|m|/432,|1728n-m|/432$（依 $ab$ 的号可交换），分属两边的所有原始素数全异。若 $n=1$，则 $ab=\pm1$ 迫 $T=\pm2$，仅给已排除的特殊 $j$。

例如 $J=1728u^2/(u^2-v^2)$，其中 $(u,v)=1,\ uv(u^2-v^2)\ne0$。若 $u,v$ 一奇一偶、且 $3\mid uv$，则 $u^2-v^2$ 素于6，原分子被 $1728$ 整除。每个 $1<e\mid P$ 的两枚所需素数分别整除 $u$ 与 $v$。于是所有 $Y^2=X^3-3X+C$、$C\equiv3\bmod6$ 的非 CM 成员对每个 $\ell>37$ 都有满像：这一个具体子族也直接由原 Tate 律给出，无需 BHV。实数 $|C|\ge3$，两个正整数 $|C|-2,\ |C|+2$ 互素，积恰为既约分母 $C^2-4$，所以分别为 $P$ 次幂。但一个正 $P$ 次幂与下一个较大的正 $P$ 次幂相差至少 $2^P-1>4$，矛盾。一般 $u,v$ 的式子才给逐 $e$ 的两个本原同余。此处只处理分裂代数；一般实二次域的无限阶单位不能按第一节的有限单位根方法吸收。

#### 五、所有非整原点的四次应用

对任意非整 $J$，写 $j_0=\lfloor J\rfloor$。对 $c=j_0-1,j_0,j_0+1,j_0+2$，取 $t=m-cn$，均满足第一节的假设。得到四个明确的虚二次域 $\mathbf Q(\sqrt{(J-c)^2-4})$ 及各自一个真类。八个被平方整除的正整数恰为 $|m-jn|$，其中 $j_0-3\le j\le j_0+4$。跨两个不同整数的任一共素因子必整除其指标差和 $n$ 的乘积，因与 $n$ 互素，只能是 $2,3,5,7$。式 (1) 的素数均大于这四个数，故跨四次检验也全部互异。这里没有对这四个域的类数作统一上界假设。

用到的原始定理为 Yu. Bilu、G. Hanrot、P. M. Voutier，*Existence of primitive divisors of Lucas and Lehmer numbers*，J. reine angew. Math. 539 (2001), 75–122，Theorem 1.4 及其 Lehmer 本原性的定义。[作者机构存档](https://oskar-bordeaux.fr/handle/20.500.12278/166397)。单个素指数的相关下降与已有的单边类数/素数析取可见 Vandita Patel，*A Lucas–Lehmer approach to generalised Lebesgue–Ramanujan–Nagell equations*，Theorem 1、§§2–3。[作者论文](https://doi.org/10.1007/s11139-021-00408-9)。本节使用实际所有深度之积、原分母给出的具体理想类及其剩余全部因子；固定素支撑的其他三阶单位递推不在此处使用。


## 应用补充：同一原分母的两个Gaussian对角坐标

本补充仅再次选择本定理允许的参数 \(t\)，不另立本原素原则。对负平方 \(c_4\) 原曲线，除了两条轴 \(U,V\)，两条对角 \(U+V,U-V\) 也分别为同一最高层积的每个因子提供不同见证。这给出全 \(A\) 的新实际族
\[
                 y^2=x^3+3A^2x+(2A^3\pm B),
\]
其中 \(B\ne0\) 的每个奇素因子 \(r\) 都满足 \(r-(\frac{-4}{r})\) 无大于37的素因子；全族非CM非奇异成员在全部 \(p>37\) 满射。特别允许 \(B=1\)、任意 \(A\)，两条轴均有大素因子仍不能弥补对角的缺失。

冻结源 [height完整应用证明](../notes/2026-12-07-the-two-diagonal-gaussian-coordinates-at-negative-square-c4.md)，提交 \`8d9c78e346f2d09e3fc7d4b319bfc3ad7b8b0232\`，blob \`00878e19cc30fa571a6cf5379d47c06290755fad\`。root全文读并核两个 \(t\) 与同一 \(n\) 的互素性、两判别式同为 \(\mathbf Q(i)\)、四线之间行列式仅1或2，以及 \(4e\) 的精确模数；kummer独立复核。原文中固定常数项为单位或小支撑的轴族已经包含在本条前文，不再计为新覆盖。只记录对角条件及其新的全 \(A\) 消费。

### The diagonal Gaussian coordinates on the negative-square $c_4$ locus

Let $E/\mathbf Q$ be non-CM with $c_4(E)\in-\mathbf Q^{\times2}$, and write
$$
 J=j(E)=\frac{1728U^2}{U^2+V^2},\qquad \gcd(U,V)=1,\qquad U,V\ne0.
$$
This follows from $J/(J-1728)=c_4^3/c_6^2$. Signs of $U,V$ only interchange the two diagonal conditions below. Let $P>1$ be any product of actual exceptional nonsplit-normalizer depths $p^{b_p}$ at distinct primes $p>37$ of this same curve. For **each** $e>1$ dividing $P$, each of
$$
                         U,\quad V,\quad U+V,\quad U-V
$$
has a prime divisor $r$ for which
$$
                        4e\mid r-\left(\frac{-4}{r}\right).
$$
All $4(\tau(P)-1)$ witnesses so obtained are different. In particular one prime on each diagonal pays for the full product at once. The integral $J=864$ is already excluded in R2100 for every exceptional $p>37$.

#### A second parameter for the original denominator

Put $a=v_2(U^2+V^2)\in\{0,1\}$. Since $3\nmid U^2+V^2$ and the two parameters are coprime, the reduced denominator is $n=(U^2+V^2)/2^a$. The original Tate criterion gives $n=B^P$. We may assume $n>1$ by the integral case above, so $U\ne\pm V$.

Apply the general primitive-divisor theorem of R2100, §1, to this very $n$, first with $t=2(U^2-V^2)/2^a$, then with
$$
                             t'=\frac{4UV}{2^a}.
$$
Both parameters are integers, strictly between $-2n$ and $2n$, and coprime to $n$. Indeed $n$ is odd, coprime to $UV$, and an odd prime dividing both the sum and difference of the squares would divide both parameters $U,V$. The two quadratic discriminants satisfy
$$
 t^2-4n^2=-\left(\frac{4UV}{2^a}\right)^2,\qquad
 (t')^2-4n^2=-\left(\frac{2(U^2-V^2)}{2^a}\right)^2 .
$$
In each instance the field is $\mathbf Q(i)$ with class number one. Thus R2100 gives the two distinct primitive-divisor sequences for every $e\mid P$, $e>1$. The first choice is exactly the pair of axes already treated in R2100, §2. For the second choice we have
$$
                           2n\pm t'=2^{1-a}(U\pm V)^2.
$$
The primitive primes are odd, so they must divide the indicated individual diagonals. Within each application the primes at different indices and different signs are distinct by R2100. Across applications an odd prime dividing two of the four linear forms would divide $U$ and $V$ since their pairwise determinants have absolute value one or two. Finally $r-(-4/r)$ is a multiple of four for every odd $r$; as $e$ is odd the displayed modulus follows. This uses the joint bound at the original denominator and introduces no exceptional-image hypothesis for a second curve.

The general two-parameter primitive-divisor theorem and its original two-axis application are in [the source of R2100](../notes/2026-12-07-the-original-intermediate-quadratic-field-and-two-primitive-divisors-at-each-exceptional-depth.md). Its input is Bilu, Hanrot and Voutier, Theorem 1.4. [Authors' paper](https://oskar-bordeaux.fr/handle/20.500.12278/166397)

#### An unrestricted family of original curves

For $Y^2=X^3+3A^2X+C$ with integral $AC\ne0$, the signed ratio is $U/V=2A^3/C$. Consequently for each actual $P$ there must be an odd prime divisor of $2A^3-C$ satisfying the displayed congruence with $e=P$, and another such divisor of $2A^3+C$. The cases $C=\pm2A^3$ give the integral value previously excluded. In particular fix a nonzero integer $B$ for which, for every odd prime $r\mid B$, $r-(-4/r)$ has no prime factor exceeding $37$. Then, for all integers $A$ and either choice of sign, all nonsingular non-CM members of
$$
                         Y^2=X^3+3A^2X+(2A^3\pm B)
$$
have surjective mod-$p$ representation for every $p>37$. So do all their quadratic twists, since the projective representations coincide and R1 applies to each twist. The exponents and number of prime divisors in $B$ are unrestricted subject to the stated support condition.

For instance take $B=1$, the plus sign and $A\ge1$. The pair $U=2A^3,\ V=2A^3+1$ is primitive and $U-V=-1$. Its denominator $U^2+V^2>1$ is coprime to six, so $J$ is nonintegral and hence non-CM. Its reduced numerator $1728\cdot4A^6$ is never a cube, and the invariant $c_6=-864(2A^3+1)$ has valuation five at two and is never a cube. Thus the original cube-numerator obstruction and the cube-$c_6$ criterion do not give this family.

Even the large-prime requirement on both original axes can hold at a prescribed $p>37$ in this family. Choose distinct rational primes $r,s$ splitting completely in $\mathbf Q(\zeta_{4p},\sqrt[3]{2})$ away from $2p$. Pick $A\equiv0\bmod r$ and $2A^3+1\equiv0\bmod s$ by the Chinese remainder theorem. The latter congruence is soluble since $2$ is a nonzero cube modulo $s$. Then the two axes have distinct witnesses $r,s\equiv1\bmod4p$ to the previously stated divisibility conditions, while their difference still excludes the exception. This verifies the difference in scope without making any assertion about the primitive orders of those prescribed two axis primes.