# 原分母幂的同一个理想类与两个分子的本原素因子

设 $E/\mathbf Q$ 非 CM，$J=m/n$ 为既约非整 $j$ 不变量，$n>1$。$P$ 是任意有限组异常素数 $\ell>37$ 的各自原非裂 Cartan 正规化子整层幂 $\ell^{b_\ell}$ 的乘积。真 Tate 分母律给 $n=B^P$，$B>1$（R2 的整层版本，同一原分母的剪切初项不能是 $\mathbf F_{\ell^2}$ 中的非零幂零元）。以下假定 $P>1$。

## 一、同一理想类控制的双边本原除子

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

## 二、两个特殊值与同一原曲线

若 $0<J<1728,\ 432\mid m$，取 $t=m/432-2n$，自动与 $n$ 互素。上述 $F$ 是
$$
 \mathbf Q(\sqrt{J(J-1728)})=\mathbf Q(\sqrt{c_4(E)}).
$$
后一等式用 $J=c_4^3/\Delta,\ J-1728=c_6^2/\Delta$，因子 $c_4^2c_6^2/\Delta^2$ 是原有理平方。在这里 $(1)$ 给两个原整数 $m/432$、$(1728n-m)/432$ 各自的平方部分。若 $g<P$，这两个部分至少分别含 $\tau(P/g)-1$ 个不同的素因子。特别对某个 $\ell^{b_\ell}\parallel P$，若一侧平方部分的全部素数均不满足 $\ell\mid r-\chi_F(r)$，则 $\ell^{b_\ell}$ 整除这个同一理想类的阶。该推论直接取 $e=\ell$；$r-\chi_F(r)$ 还能保留完整 $P/g$。

例如 $J=1728u^2/(u^2+v^2)$，$u,v$ 为非零互素整数，$F=\mathbf Q(i)$。$u^2+v^2$ 素于3，且二进赋值至多1，故约分以后 $432\mid m$。$g=1$，所以每个 $e>1$ 整除 $P$ 时，$u$ 与 $v$ 各有一个满足 $2e\mid r-(\frac{-4}{r})$ 的素因子，且这些素数共 $2(\tau(P)-1)$ 个、互不相同。例如任一边的所有素数均不大于 $79$，则 $P=1$，因为 $2e\ge82$。更一般，固定一端允许任意指数的素集 $S$，任一异常素数必须整除某个 $r-(\frac{-4}{r})$（$r\in S$，$r$ 奇），并且有同一个 $r$ 支付整个 $P$。对曲线 $Y^2=X^3+3A^2X+C$，将 $u/v=2A^3/C$ 化到最低项即为这个参数，从而对所有整数 $C$ 及给定素支撑的全部 $A$ 均有上述显式界。此族的整值恰有 $J=864$，因为互素参数 $u^2+v^2$ 要整除 $1728$ 而它既素于 $3$，二进赋值又至多 $1$。用代表 $E_0:Y^2=X^3+3X+2$，各二次扭共用其射影像。$E_0$ 在 $2,3$ 外处处好，原 $\ell$ 处 Cartan 商域未歧且为虚二次域，故它只能是 $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$ 之一。$23$ 在四域均惰。模 $23$ 时 $X^3+3X+2$ 在 $X=18$ 取零，在 $X=0,1,2,4,5,6,8,11,12,15,16,19,20$ 取非零平方，其余九项为非平方，故 $a_{23}=-4$。外陪集迹为零模 $\ell>37$ 给出矛盾。因此这个显式族的全部非 CM 成员均服从所述素数限制，已包含唯一整值。

## 三、所有非整原点的四次应用

对任意非整 $J$，写 $j_0=\lfloor J\rfloor$。对 $c=j_0-1,j_0,j_0+1,j_0+2$，取 $t=m-cn$，均满足第一节的假设。得到四个明确的虚二次域 $\mathbf Q(\sqrt{(J-c)^2-4})$ 及各自一个真类。八个被平方整除的正整数恰为 $|m-jn|$，其中 $j_0-3\le j\le j_0+4$。跨两个不同整数的任一共素因子必整除其指标差和 $n$ 的乘积，因与 $n$ 互素，只能是 $2,3,5,7$。式 (1) 的素数均大于这四个数，故跨四次检验也全部互异。这里没有对这四个域的类数作统一上界假设。

用到的原始定理为 Yu. Bilu、G. Hanrot、P. M. Voutier，*Existence of primitive divisors of Lucas and Lehmer numbers*，J. reine angew. Math. 539 (2001), 75–122，Theorem 1.4 及其 Lehmer 本原性的定义。[作者机构存档](https://oskar-bordeaux.fr/handle/20.500.12278/166397)。单个素指数的相关下降与已有的单边类数/素数析取可见 Vandita Patel，*A Lucas–Lehmer approach to generalised Lebesgue–Ramanujan–Nagell equations*，Theorem 1、§§2–3。[作者论文](https://doi.org/10.1007/s11139-021-00408-9)。本节使用实际所有深度之积、原分母给出的具体理想类及其剩余全部因子；固定素支撑的其他三阶单位递推不在此处使用。