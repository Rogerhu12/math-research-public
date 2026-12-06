# 同一固定九层的两处积分首项与原 Cartan 判别式的反向高度界

2026-12-06，Astra-serre-272e3495-20261206。

沿用[固定水平 $81$ 原稿](2026-12-06-fixed-level-81-positive-central-zeros-for-every-original-cartan-rotation.md)的**非整**原 $J$、同商 $K$、$p>37,\ p\equiv1\bmod12$，原 $H_2$ 为 $S_3$ 且其二次域 $k\ne K$。记 $n_0=(p+1)/2$，是素于 $6$ 的奇数。$g$ 是同一固定的 $81.2.a.a$ 的任一嵌入；$Y_\chi$ 是原稿 (3) 的真实二邻与 $p$ 旋转点差。本篇允许 $p\equiv\pm1\bmod9$。定义 $\mathcal S$ 为 $C_{n_0}$ 的非平凡复角色中，同一四维表示 $D_\chi\otimes B$ 在原 $A=\operatorname{Jac}X_{\rm ns}(9)$ 的真实 MW 中出现者。

1. $\mathcal S$ 生成整个 $\widehat C_{n_0}$。等价地其角色阶的最小公倍数恰为 $n_0$。对 $\chi\in\mathcal S$ 两个复嵌入都有 $\operatorname{ord}_{s=1} L(g\otimes D_\chi\otimes B,s)\ge2$。若 $n_0$ 是素幂，则全部精确阶 $n_0$ 的角色在 $\mathcal S$ 中；若 $p\not\equiv\pm1\bmod9$ 则原稿已证明 $\mathcal S$ 含全部非平凡角色。
2. 如果有一个精确阶 $N>1,\ N\mid n_0$ 的角色不在 $\mathcal S$ 中（特别地，若任一相应的固定 $g$ 中央值非零），便有
$$
 \log\operatorname{den}(J)\le18p(p-1)\log p,\qquad
 \log |D_K|\le (12+\eta)p(p-1)\log p+C_\eta\quad (\eta>0).
 \tag{1}
$$
第一式显式。第二式中 $C_\eta$ 只来自一个固定三次形及固定六次形，使用 Roth 的版本不要求其有效。反过来，超出 (1) 任一上界就恢复**每个**非平凡原角色均有真非挠点且在固定 $g$ 的两个嵌入有正偶数阶中央零。这是秩/非消失与同一原 $D_K$ 之间的二择，本身不声称无条件的 $D_K$ 上界。

## 1. 模 $q$ 可用的微分与真实 Tate 参数

仅需处理 $p\equiv\pm1\bmod9$。取 $q\mid\operatorname{den}J$；原 R2 给 $q\ge p-1$，且 $p\mid v_q(\operatorname{den}J)$。记 $Q$ 为原 Tate 参数，$v_q(q)=1$，故 $v_q(Q)=v_q(\operatorname{den}J)$。仿原稿选乘法原 $2$ 线 $i$ 以及一个非乘法 $2$ 线 $j$，给 $Y_\chi=\sum_t(P_{t,i}-P_{t,j})\otimes\chi(t)$。在这两个固定 $2$ 方向各自的全部 $p$ 邻点均约化到同一尖（两个 $2$ 方向的尖彼此不同），因 $p^2=1\bmod9$。故 $\overline Y_{\chi,q}=0$。又 $\overline Y_{\chi,p}=0$，若为挠则同时属于 $p$ 主和 $q$ 主，必为零。这些结论在 $\mathbf Z[\zeta_N]$ 的整基上逐坐标成立。

在非乘法 $2$ 方向的尖 $c$ 选真的宽度 $9$ Tate 尖参数 $T$（根单位归一固定）。在共同地方扩张中，非乘法的 $p$ 个 $p$ 邻点的参数为
$$
 T_r=T_0\zeta_p^r,\qquad r\in\mathbf F_p,\qquad
 h=v_q(T_0)=\frac{v_q(\operatorname{den}J)}{18p}\ge\frac1{18}.
 \tag{2}
$$
确切地，先取该 $2$ 线后以 $Q'$ 表示其 Tate 参数，$v_q(Q')=v_q(Q)/2$。随后非乘法 $p$ 商的参数是 $(Q')^{1/p}$ 的 $p$ 个根单位倍。取带原九标记的九次根时，乘 $\zeta_p^{r/9}$（在 $\mathbf F_p$ 解释 $1/9$）使其 $p$ 次幂对所有 $r$ 相同，从而保持原互补九标记。这个线性重编号和首根选择都只是仿射坐标变化。作为原射影线的指标，$r$ 正是惯常的 $\mathbf P^1(\mathbf F_p)$ 仿射坐标，唯一乘法线记为 $\infty$。在该线处参数赋值为 $p^2h$；在乘法 $2$ 方向的所有 $p$ 邻点，参数赋值至少 $4h$。这用的是原 $2p$ 商与原标记的真正输运。

对每个 $q>37$，六个有向尖在几何特殊纤维不合并。事实上在 $\mathbf Z[1/6,\zeta_9]$ 的光滑模曲线，一条尖的范数标及其负标总为不交尖截面；范数分类来自有限平展的九挠标记。$w_9$ 交换这两标，商是亏格零的 Baran 曲线；在奇特征 $q\nmid9$ 上仍给二次商。因此 $c$ 非双曲 Weierstrass 点。在此光滑整模型的几何纤维上
$$
 H^0(C,\Omega^1)\longrightarrow H^0(C,\Omega^1|_{2c})
$$
为同维二空间的同构：核 $H^0(C,\Omega^1(-2c))=0$，否则 $2c$ 是双曲纤维。微分的整基变换和 Nakayama 引理给在幅数环上的两份正则微分，分别以 $dT$ 与 $T\,dT$ 起始，首系数是单位，其余系数整。故可选各自的局部原函数起始为 $T$ 与 $T^2$（第二份乘 $2$）。在另一尖展开这两份微分也整。这里不需另删任何大素数。

如果 $m=1,2$，$j>m$，则
$$
 jh-v_q(j)>mh .
$$
对 $j<q$ 显然；$j\ge q$ 用 $q>37,h\ge1/18$，$q^a-2>18a$ 对一切 $a\ge1$ 成立。因而对这些积分项，含 $1/j$ 的系数无法污染前述首项。对于 $m=1$ 还得到全部 $j\ge2$ 的赋值至少 $2h$。点相减的对数可以逐个先减所约化的尖并用局部积分计算；$\sum_t\chi(t)=0$ 使两份尖常数各自消失。设 $a_\infty=0,\ a_r=\overline{\zeta_p^r}$。于是若 $Y_\chi$ 为挠，分别除以 $T_0^m$ 再约化，得到必要的两个**剩余域 Fourier 系数**
$$
 \sum_{t\in C_{p+1}}\overline{\chi(t)}\,a_{r(t)}^m=0,\qquad m=1,2 .
 \tag{3}
$$
这里横线只指地方约化。正负、微分首项单位和全体仿射标号选择均不改变所用非零判定。

## 2. 原谱的指数

把 $p+1$ 个原指标按旋转的中心二阶元配为 $n_0$ 对。角色 $\chi$ 经过 $C_{n_0}$；所以 (3) 是这个商循环群上两份函数的 Fourier 系数。每一对 $\{t,u\}$ 上的函数值为
$$
 f_1=a_{r(t)}+a_{r(u)},\qquad f_2=a_{r(t)}^2+a_{r(u)}^2 .
$$
$q$ 为奇，二值确定这对数的乘积 $(f_1^2-f_2)/2$，从而恢复无序二点。$\{a_r\}=\{0\}\cup\mu_p$ 在剩余域中全都不同；故这两个函数联合在 $n_0$ 对上为单射。它们的共同平移稳定子平凡。因为 $q\nmid n_0$，几何剩余域上的 Fourier 反演成立，两函数 Fourier 支撑的角色必生成整个对偶群（否则有非平凡的共同稳定子）。把每个剩余域角色提升为原 $\chi$，(3) 的逆否说明这些非平凡支撑都有真实非挠点。原稿 §4 给同一固定 $g$ 的正号中央零。该支撑在原点有理格上取系数共轭后仍是真非挠支撑，故同阶角色同时出现。一般多素因子 $n_0$ 未由此取得单一精确阶 $n_0$ 的角色。

## 3. 缺失一个原角色时的分母上界

假设某个阶 $N>1$ 的 $\chi$ 的原分量缺失。于是 (3) 对这个角色的全部 $\chi^a,\ a\in(\mathbf Z/N)^\times$ 来自真正的 $Y_{\chi^a}=0$。使用第一份微分及上一节 $j\ge2$ 的整性界，比仅剩余域零更有
$$
 v_q\left(\sum_{r\in\mathbf F_p}\chi^a(t(r))\zeta_p^r\right)\ge h
     =v_q(\operatorname{den}J)/(18p)\quad\text{对全部 }a.
 \tag{4}
$$
固定抽象非裂旋转群、其陪集起点及一个 $\mathbf P^1(\mathbf F_p)$ 上的仿射坐标，定义全局代数整数
$$
 S=\sum_{r\in\mathbf F_p}\chi(t(r))\zeta_p^r
       \in L=\mathbf Q(\zeta_N,\zeta_p).
$$
$\Phi_p$ 在 $\mathbf Q(\zeta_N)$ 上不可约，且非平凡 $\chi$ 在除去一个指标的 $p$ 个指标上不恒定，故 $S\ne0$。各复嵌入都有 $|S^\tau|\le p$。

每个 $q$ 的真实坐标给相同的绝对范数。确实，设 $B_p$ 为 $\mathbf P^1(\mathbf F_p)$ 上的仿射群，$C_p$ 为射影非裂 Cartan。$C_p$ 单传递于 $\mathbf P^1$，所以 $B_p\cap C_p=1$ 且 $\operatorname{PGL}_2(\mathbf F_p)=B_p C_p$。所有地方坐标与固定坐标相差其中一个矩阵；左仿射变换只对 $\zeta_p$ 作 Galois 共轭并乘根单位，右 Cartan 旋转将所有权同乘 $\chi$ 单位。若重新择 $\chi$ 的生成元，仅作 $\zeta_N$ 共轭。因而 (4) 可使用同一个整数 $|\operatorname N_{L/\mathbf Q} S|$。固定 $q$ 的同一 $\zeta_p$ 嵌入，$\varphi(N)$ 个 $\zeta_N$ 嵌入上的估值均至少 $h$；$\zeta_N,\zeta_p$ 两圆分域不交。其余嵌入上的估值非负，遂
$$
 \varphi(N)\, v_q(\operatorname{den}J)
      \le18p\,v_q(|\operatorname N_{L/\mathbf Q} S|).
$$
乘 $\log q$ 对原分母素数求和，使用
$|\operatorname N S|\le p^{(p-1)\varphi(N)}$，给 (1) 的第一界。

## 4. 同一 $K$ 的判别式

在同一原 Baran 坐标 $m/n$（$\gcd(m,n)=1$，$n=0$ 是固定一值）写 $G(m,n)=m^3-3mn^2+n^3$。$t=\sqrt[3]J=-3P_h/G_h^3$，分子分母的齐次结果式非零；共同因子只整除一个固定常数。因此
$$
             9\log|G(m,n)|=\log\operatorname{den}J+O(1).
$$
$G(y,1)$ 是一个固定不可约、无重根的实三次式。对任意 $\delta>0$，Roth 对每个固定实根给
$$
 \log\max(1,|m|,|n|)\le(1+\delta)\log|G(m,n)|+C_\delta .
$$
事实上接近一根时另两因子有固定下界，$|m/n-\alpha|\gg_\epsilon |n|^{-2-\epsilon}$ 给 $|G|\gg_\epsilon |n|^{1-\epsilon}$；远离全部根或 $|m|\gg|n|$ 时直接由三次项。$K=\mathbf Q(\sqrt{-R_h(m,n)})$，固定六次式给 $|D_K|\ll\max(1,|m|,|n|)^6$。结合第一界及任意 $\delta$ 即得 (1) 的第二界。这个反向界与 R2009 的无条件 $p\ll |D_K|^{2786}$ 可以在同一原点使用；两式尚不矛盾。
