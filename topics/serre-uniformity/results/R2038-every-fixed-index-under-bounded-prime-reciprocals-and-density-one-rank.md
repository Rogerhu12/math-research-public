# R2038：有界素因子倒数和下全部固定指数层及密度一近满秩

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。对任一原非 CM $E/\mathbf Q$、异常 $p>37$，置 $N=p+1$，令 $W_E$ 为 R2030 的同一个实际六层伴随上全部 $N$ 个原邻点生成的有理 Mordell–Weil 空间，$C$ 为原全旋转群。对每个固定 $h\ge1$ 和有理 $B\ge0$，存在可计算的 $p_0(h,B)$，使
$$h\mid N,\quad p>p_0(h,B),\quad\sum_{r\mid N,\ r\ {\rm prime}}1/r\le B$$
推出 $W_E$ 含有精确阶 $N/h$ 的全部旋转特征。原 $J$、分母及原商域均不受限制；这推广了 R2035 的固定指数部分。

由此每个固定指数的缺失素数集在全部素数中自然密度零。令 $d(p)=\sup_E(1-\dim W_E/(p+1))$，无原点时取零，则 $\sum_{p\le X}d(p)=o(\pi(X))$。任给 $\epsilon>0$，除零密度素数集外，同一素数的所有原点秩至少 $(1-\epsilon)(p+1)$；反射固定域中至少 $(\dim W_E-2)/2$。这没有排除已有这些旋转层的异常原点。

## A. 必要的真系数与有限倒数集

这里用阶乘规范 $P_k=k![T^k]Z=(f^2D)^{k-1}f^2$；与 R2032 的普通系数只差显式阶乘。取
$$y^2=x^3-1/108,\quad Dx=2y,\quad Dy=3x^2,\quad Df=g,\quad Dg=-xf/4,$$
基点 $f=1$，$a_k=P_k(x,y,1,g)/k!$。R2030、R2035 的同一实际标记桥给：若 $N/h$ 缺失，$(n,N)=1$，$hn<p-5$，则 $P_{hn}=0\bmod p$。堆栈 $\bar J=0,1728$ 分别取 $e=3,2$；剩余 $g=0$ 时先在真实非零源坐标除掉 $z^{d_k}$，$d_k=(k-1)\bmod e$，然后得到 $a_{hn-d_{hn}}(x,y,1,0)=0\bmod p$。所除二项式及单位在 $p>hn+5$ 可逆。

对满足倒数和界的无界反例列，取对角子列使每个固定素数 $r\mid N$ 的真值最终稳定。极限集 $S$ 满足 $\sum_{r\in S}1/r\le B$；每个与 $S$ 互素的固定 $n$ 给上述必要方程，任何有限组都在同一原点成立。每个固定单位进程 $n\equiv u\bmod L$ 内，$S$-free 正整数有正自然密度：先 CRT 去掉有限多素数，再由尾并界 $\sum_{r\in S,r>R}1/r$ 控尾。

## B. 复解析及 CM 余点的全部排除

## 2. 一个有限代数集合

在非堆栈情形取特征零代数集合 $V_S$，由原椭圆方程、$xy\ne0$ 及所有 $S$-free $n$ 的 $P_{hn}(x,y,1,g)=0$ 定义；开条件可加 $u xy=1$。在堆栈 $g\ne0$ 情形改加 $x=0$ 或 $y=0$ 与 $v g=1$。Hilbert 基定理允许以后只用有限多个 $n$。

[原 Fabry 稿 §2](../notes/2026-12-07-the-density-of-the-original-half-order-rotations-and-fabrys-gap-theorem.md)将任一复解实现为真实的 $Z(T)=\sum_{k\ge1}a_kT^k$，$dZ=c_0\eta(\tau)^4d\tau$，$T(\tau_0)=0,T'_Z=1,T''_Z=-2g$。由于消失的 $hn$ 具有正自然密度，Pólya–Fabry 定理排除非同心圆：这种收敛圆上只有一个奇点，而支集的 Pólya 最大密度小于一。故每个复解的 $T$ 均为非零常数乘 $(\tau-\tau_0)/(\tau-\bar\tau_0)$。由一次求导得到
$$
 g=\frac{Z''_\tau/Z'_\tau-2/(\bar\tau_0-\tau_0)}{2Z'_\tau}
   =\frac{(\pi i/3)E_2^*(\tau_0)}{2Z'_\tau(\tau_0)},\qquad E_2^*=E_2-\frac3{\pi\operatorname{Im}\tau}.\tag{3}
$$
这也直接排除堆栈但 $g\ne0$ 的复解。

非堆栈的 $V_S$ 是零维或空。若在复代数曲线上有正维分支，其投影 $(x,y)$ 不能固定：在一个固定普通曲线基点，通过固定 $dZ=dx/(2y)$ 的均匀化，满足同心条件的归一化 $T$ 唯一，因为任意两个在该点归一化的圆盘同构相同；换实 Möbius 上半平面参数不改变此结论。也可直接在级六曲线上作一次局部提升来读(3)。若投影非常数，则在光滑非分歧弧上 $g$ 是 $\tau_0$ 的全纯函数；式(3)右端对 $\bar\tau_0$ 的偏导处处非零，因为 $Z'_\tau$ 全纯无零而 $1/\operatorname{Im}\tau$ 的偏导非零。矛盾。故非堆栈一切可能的 $j$ 形成一个有限的代数数集合，含全部共轭。

## 3. 复乘点的普通辅助素数

先证明在同心 CM 点有以下进程延拓。令其复乘域为 $M$，选 $n_0\ge2$ 且 $a_{n_0}\ne0$。对除有限个外的**每个在 $M$ 分裂的辅助素数** $\ell$ 都有
$$a_n\ne0\quad(n\ge2,\quad n\equiv n_0\bmod{\ell-1}).\tag{4}$$
把同心参数写成 $T=c(\tau-\tau_0)/(\tau-\bar\tau_0)$。对 $dZ/dT$ 逐项 Taylor 展开，$a_{r+1}$ 非零等价于 $\delta_2^{(r)}\eta^4(\tau_0)$ 非零。确切地若 $u=T/c$，则
$$\frac{dZ}{du}=c_0(\tau_0-\bar\tau_0)(1-u)^{-2}\eta^4((\tau_0-\bar\tau_0u)/(1-u)).$$
对右边的归一化权二部分，第 $r$ 次导数在 $u=0$ 是 $(\tau_0-\bar\tau_0)^r(2\pi i)^r\delta_2^{(r)}\eta^4(\tau_0)$。此式由链式法则或逐阶 Maass 升权得到，常数均非零。用 $F(\tau)=\eta(6\tau)^4\in S_2(\Gamma_0(36))$ 和 $\tau_0/6$，对应导数只多 $6^r$，复乘域保持 $M$。

在定义该 CM 点、级结构、复乘和一件固定非零代数微分的数域上工作。除去有限素后模型有好约化，该微分生成 Hodge 格，$\ell$ 分裂即为普通，亦可排除序导子。Mori 在 split matrix case 的 [Definition 1.8、Proposition 2.11、Theorem 3.6](https://arxiv.org/pdf/math/0406388#page=25) 说明，在同一代数标架 $\omega$ 计算的复、普通 $p$ 进两种升算子的值均是同一代数值 $c_r$。对任取的 $\ell$ 上素位，以 Igusa 微分为标架的整数 Serre–Tate 展开为 $G(u)\in\widehat{\mathcal O}^{\,\rm nr}[[u]]$，并且
$$ (\mathcal D^rG)(0)=\Omega_\ell^{2+2r}c_r,\qquad
 \mathcal D=(1+u)\frac d{du},\qquad \Omega_\ell\in(\widehat{\mathcal O}^{\,\rm nr})^\times .$$
这里的 $u$ 来自 $\widehat{\mathbf G}_m$，对数参数为 $\log(1+u)$。公式上的整性是 $G(u)$ 的整性，不要求其对数幂级数系数整。由于固定 $c_{n_0-1}$ 是非零代数数，除有限个 $\ell$ 外是单位。特征 $\ell$ 中 $\mathcal D^\ell$ 为导子，在生成元 $u$ 上等于 $\mathcal D$，经连续性二者在整个幂级数环相等。故所有正的 $r\equiv n_0-1\bmod{\ell-1}$ 的左边都是单位；以同一 CM 分拆返回复数即得(4)。这里不需要 $\ell$ 在级结构定义域完全分裂，也不把不同 $\ell$ 的周期单位彼此认成一个数。

设 $d=|\mu(M)|\in\{2,4,6\}$。固定指数稿 §3 给每个非堆栈基点一个 $(n_0,d)=(h,d)$、$a_{n_0}\ne0$ 的指标。堆栈 $g=0$ 时 §4 给一个 $n_0\equiv h-d_h\bmod d$、$a_{n_0}\ne0$：$i$ 取 $1$ 或 $3$，$\rho$ 取 $1$ 或 $4$。可以在这两项选择中始终令 $n_0\ge2$。确切地，若表中用到 $a_1$，考虑 $k\equiv1\bmod d$ 的投影。所有 $d$ 个圆盘旋转均由 $M^\times/\mathbf Q^\times$ 实现，因为 $x/\bar x$ 映到每个指定范数一的 $d$ 次根（Hilbert 90）。若此投影只有有限多个非零项，则其对 $\tau$ 的导数是有理函数，同时是 $\eta^4|_2\gamma$ 的有限和，故为某一共同同余级的尖形式。一个周期有理函数是常数；尖性迫它为零，与 $a_1\ne0$ 矛盾。

取进程所需的 $\ell$ 可以避开(4)中的全部有限异常素数。若 $M=\mathbf Q(i)$ 取 $\ell\equiv5\bmod8,\ 2\bmod3$；若 $M=\mathbf Q(\sqrt{-3})$ 取 $\ell\equiv3\bmod4,\ 4\bmod9$；其余 $M$ 取 $\ell\equiv3\bmod4,\ 2\bmod3$。故 $\ell-1$ 的二、三初级部分之积恰为 $d$。对每个 $r\ge5$ 整除 $hn_0$（堆栈改为 $h(n_0+d_h)$）选可逆且不等 $1$ 的模 $r$ 类。可同时令 $\ell$ 在 $M$ 分裂：$d=4,6$ 已自动；其余若基本判别式有 $r\ge5$ 因子，该 $r$ 上在非 $1$ 单位中平方和非平方两种皆可选（包括 $r=5$），足以调全局二号；若仅支于 $2,3$，余下的域为 $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-6})$，在已给的 $3\bmod4$ 中用模八的 $3,7$ 互换即可。CRT 和 Dirichlet 定理给无穷多此类素数。

非堆栈时 $(h,\ell-1)=(n_0,\ell-1)$，因此 $hn\equiv n_0\bmod{\ell-1}$ 有单位类 $n$ 解。取此类中一个充分大的 $S$-free $n$，(1)的特征零方程和(4)矛盾。堆栈时先令 $n\equiv1\bmod12$，于是 $d_{hn}=d_h$。$n_0+d_h\equiv h\bmod d$ 确保在 $\ell-1$ 的二、三部分上兼容；在 $\ell-1$ 的其它部分，$h$、$n_0+d_h$ 都可逆。遂可令 $hn-d_h\equiv n_0\bmod{\ell-1}$，而 $n$ 是模 $\operatorname{lcm}(12,\ell-1)$ 的单位。再取 $S$-free $n$，(2)和(4)矛盾。这证明 $g=0$ 堆栈亦无复解；非堆栈 $V_S$ 的所有点均非 CM。



## C. 整导数周期、普通辅助素数与有效阈值

## 1. 辅助特征中的整多项式周期

设 $y^2=x^3-1/108$，$P_k(x,y,1,g)$ 是所引文章实际比较的 $k!a_k$。令 $\Theta=q\,d/dq$，$F=\eta^4$，$a^6=1/(108\cdot1728)$。在形式级数域中写
$$ x=\frac{a^2E_4}{F^2},\qquad y=\frac{a^3E_6}{F^3},\qquad g_{\rm aff}=-\frac{aE_2}{2F} .$$
$F^6=\Delta$ 和 $E_4^3-E_6^2=1728\Delta$ 给上述椭圆方程。Ramanujan 方程给 $\Theta x=-Fy/(3a)$、$\Theta y=-Fx^2/(2a)$；因此 $dZ=dx/(2y)=-F\,dq/(6a q)$。取在基点单位归一的仿射参数 $T=(dZ/d\log q)_0(\log q-\log q_0)$，则 $Z_T'(0)=1$、$Z_T''(0)=2g_{\rm aff}$，并且在级数环中有
$$ P_k(x,y,1,g_{\rm aff})=(-6a)^{k-1} F^{-k}\Theta^{k-1}F.\tag{1}$$
此式也可由 $f^2=dZ/dT=F/F_0$、$D f=g$、$Dg=-xf/4$ 直接核对。$\Theta E_2=(E_2^2-E_4)/12$ 给最后的线性方程。任意基点斜率 $g$ 由 $T\mapsto T/(1+(g-g_{\rm aff})T)$ 得到，因而有整系数恒等式
$$ P_k(g)=\sum_{i=0}^{k-1}{k-1\choose i}(k)_{\underline i}
             (g-g_{\rm aff})^i P_{k-i}(g_{\rm aff}),\qquad
 (k)_{\underline i}=k(k-1)\cdots(k-i+1).\tag{2}$$

取**辅助**素数 $\ell\ge5$，$\ell\equiv2\bmod3$。$F(6\tau)$ 是权二级 $36$ 的归一化新形式，在该素的系数为零（其 $q$ 指数都为 $1\bmod 6$）。[Martin–Ono, *Eta-quotients and elliptic curves*, Theorems 1–2](https://uva.theopenscholar.com/files/ken-ono/files/026_8.pdf)。Hecke 递推 $b_{\ell m}=-\ell b_{m/\ell}$ 说明连被 $\ell$ 除的全部指数也都没有非零剩余系数。因此
$$\Theta^{\ell-1}F=F\bmod\ell\tag{3}$$
在 $\mathbf F_\ell((q^{1/6}))$ 中成立，包括常规比较 $\Theta^rF\equiv\Theta^sF$ 的 $r=0$ 边界。$1/6$ 是单位。

设 $1\le t<\ell$，$k\ge t$，$k\equiv t\bmod{\ell(\ell-1)}$。令 $\mathcal A_\ell(E_4,E_6)$ 表示权 $\ell-1$、$q$ 展开为 $1$ 的 Hasse 不变量。$\ell>3$ 时它是 $E_4,E_6$ 的加权齐次多项式：非奇异 Weierstrass 曲线上可用 $\left[X^{\ell-1}\right](X^3+uX+v)^{(\ell-1)/2}$ 在固定不变微分下计算，延期到尖点用 Tate 曲线的乘法形式群给 $q$ 展开 $1$。令
$$ H_\ell(x,y)=\mathcal A_\ell(x,y)^2 .$$
则在 $\overline{\mathbf F}_\ell[x,y,g]/(y^2-x^3+1/108)$ 中有
$$
 \boxed{\quad P_k(x,y,1,g)=H_\ell(x,y)^{(k-t)/(\ell-1)}P_t(x,y,1,g).\quad}\tag{4}
$$
证明时先在 $q$ 端代入(2)。$t\le i<\ell$ 的二项式模 $\ell$ 为零，因为 $k-1$ 的低位为 $t-1$；$i\ge\ell$ 的降阶乘为零。$i<t$ 的两个系数与 $k=t$ 时相同。将(3)用于(1)可知这些项均只差公因子 $(-6a/F)^{k-t}$。$q$ 端有
$$(-6a/F)^{\ell-1}=(-6a)^{\ell-1}\mathcal A_\ell(E_4,E_6)^2/F^{\ell-1}
     =(-6)^{\ell-1}\mathcal A_\ell(x,y)^2=H_\ell(x,y) .$$
第二个等号用 $4i+6j=\ell-1$ 的每个单项式，最后用 Fermat。由于 $x(q)$ 有非零极阶，当地 $q$ 展开从上列整椭圆曲线坐标环单射，增添自由变量 $g$ 仍单射。这就将(4)从 $q$ 端还原成多项式恒等式，特别对所有斜率以及 $g=0$ 成立。在 $\bar j=1728\cdot108x^3$ 为普通的点，$H_\ell$ 是单位。换 $(x,y)$ 的六层标架只乘非零权标量；所需单位性仅依 $j$。

## 2. 负一进程中能使同一个非 CM 代数点普通

设 $E_0$ 定义于数域，非 CM，$m$ 是 $12$ 的倍数。存在无穷多有理素数 $\ell\equiv-1\bmod m$ 以及其上一素位，使 $E_0$ 好普通。这里特意证明有理素数同余，不把数域中余度较大的素理想按其下有理素数计密度。

取有限 Galois 扩张 $L/\mathbf Q$，包含 $E_0$ 的定义域、所需有限个代数参数及 $\zeta_m$。在绝对 Galois 群取实际阶二的复共轭 $c$。令 $\rho$ 为 $G_L$ 在 $E_0$ 的一个固定 $t_0$ 进 Tate 模上的射影表示，$t_0$ 与这里的指标 $t$ 无关。由 [Serre 开像定理](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf)，$\rho$ 与 $\rho^c(u)=\rho(cuc)$ 都在 $\mathrm{PGL}_2$ 中 Zariski 稠密。其联合像的闭包之恒等分量 $D$ 在代数闭包上亦满射两因子；由 Goursat 引理及 $\mathrm{PGL}_2$ 无非平凡正规代数子群，$D$ 是全积，或是某个自同构的图。特征零的 $\mathrm{PGL}_2$ 的每个代数群自同构均为内自同构，故图写作 $(A,VAV^{-1})$。$c$ 交换两坐标，保 $D$，故图情形 $V^2=1$ 于射影群。

$\rho((cu)^2)=\rho^c(u)\rho(u)=BA$。在全积上 $BA$ 可任取；在图上 $BA=(VA)^2$ 亦不恒有 $(BA)^{12}=1$。真实联合像与 $D$ 的交稠密，故可取实际 $u\in G_L$ 使 $\rho((cu)^2)^{12}\ne1$。在某个有限 $t_0$ 幂商仍如此。用有限 Galois 正规闭包同时记录 $L$ 和该幂的表示；Chebotarev 选在某个素位的 Frobenius 等于 $cu$ 的像，无穷多此类 $\ell$ 上的 $L/\mathbf Q$ Frobenius 等于 $c|_L$，所以 $\ell\equiv-1\bmod m$ 且余度恰二。排掉有限坏素。在此 $L$ 位 $E_0$ 的 Frobenius 之射影第十二幂非恒等，所以普通：在 $\mathbf F_{\ell^2}$ 上、$\ell>3$ 的超奇特征值为 $\ell$ 乘有界阶根单位，特征根比的阶整除 $12$，标量重根时真实 Frobenius 也半单。[Waterhouse, *Abelian varieties over finite fields*, Theorem 4.1](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf#page=17)。故可取得所需 $\ell$，并可避开任何指定有限集。

## 3. 剥去全部剩余代数点

若原定理失败，取反例素数对角子列，使每个固定的 $r\mid p+1$ 真值最终稳定。极限素数集 $S$ 满足 $\sum_{r\in S}1/r\le B$。对于每个被 $S$ 中所有素数互素的 $n$，实际缺阶迫 $P_{hn}=0$（在堆栈 $g=0$ 时用 $a_{hn-d_{hn}}=0$，$d_k=(k-1)\bmod e$ 来自对非零原坐标先真除）。上述为全部在同一原点成立的有限性相容方程。[密度一稿 §2–3](../notes/2026-12-07-density-one-near-full-rank-of-the-original-six-level-neighbor-orbit.md)已独立证明，在 $\sum_{r\in S}1/r<\infty$ 的假设下，非同心的复解和同心 CM 解全不存在，两种堆栈均已排尽。此处只调用期望密度之前的解析和 CM 命题，逐原素的有效阈值另行给出。

若仍有非堆栈真理想，Hilbert 零点定理给一组**代数数** $(x,y,g)$，$xy\ne0$，所有 $P_{hn}$ 同时为零。它有非 CM 的 $j_0=1728\cdot108x^3$。取 $t$ 如下：$h$ 奇取 $t=1$，$P_1=1$；$h$ 偶且 $g\ne0$ 取 $t=2$，$P_2=2g$；$h$ 偶且 $g=0$ 取 $t=4$，$P_4=-y\ne0$。应取 $\ell>t$、$P_t$ 在所选素位为单位；除去固定有限素即可。在上一节取 $m=12ht$。取同 $j_0$ 的一条实际非 CM 椭圆曲线，得到某个 $\ell$ 及各标架均整的 $\ell$ 上素位，且 $H_\ell(x,y)$ 为单位。

令 $D=\ell(\ell-1)$。$\ell\equiv-1\bmod 12ht$ 表明 $D$ 的二部分正好为 $2$、三部分为 $1$。任意 $r\ge5$ 整除 $ht$ 均不除 $D$，因为 $\ell$ 和 $\ell-1$ 分别模 $r$ 为 $-1,-2$。故 $(h,D)=(t,D)$，并且 $hn\equiv t\bmod D$ 有单位剩余类 $n$ 解。$\sum_{r\in S}1/r<\infty$ 保证此单位进程包含无穷多个 $S$-free $n$（有限乘积与尾和）。取 $hn\ge t$。按(4)，$P_{hn}$ 在此辅助素位是单位；其在原代数基点为零，矛盾。此处 $\ell$ 与被研究的异常素数 $p$ 完全独立。

## 4. 阈值有效性

对每个 $L$ 枚举不大于 $L$ 的素数子集 $S_L$，只保留倒数和不大于 $B$ 的集合。用 $n\le L$、$(n,\prod_{r\in S_L}r)=1$ 对各类原点写出前稿五种相应多项式理想：非堆栈，两个堆栈各取 $\bar g\ne0$ 或 $\bar g=0$；后一类使用真除后的已登记移位系数。工作于 $\mathbf Q$ 上，开条件加反元。若任意大 $L$ 仍有真理想，取同一情形及成员关系稳定的对角子列，得到倒数和 $\le B$ 的 $S$；这时一切有限个极限方程仍有公共解，与 §§1–3 矛盾。故某个 $L$ 的所有理想均为单位。有限 Gröbner 运算与 Bézout 清分母给原 $p$ 的有效阈值，取超过 $hL+5$ 以及清分母整数的全素因子。没有运行阈值搜索或原异常素数探针。


## D. 无条件的素数密度与同轨秩

可直接用 C 的有效阈值。令 $S(p)=\sum_{r\mid p+1}1/r$。对 $p\le X$，$r\le\sqrt X$ 用 Brun–Titchmarsh 在 $-1\bmod r$ 的界，素平均被绝对常数倍的收敛级数 $\sum_r1/[r(r-1)]$ 控制；$r>\sqrt X$ 每个 $p$ 至多两项，贡献 $O(X^{-1/2})$。所以 $S(p)$ 的素平均有绝对上界。固定 $B$ 后，超过有效阈值的缺失素数必有 $S(p)>B$，其上密度 $O(1/B)$；令 $B\to\infty$ 得固定指数缺失自然密度零。

固定 $L$，所有 $h\le L$ 的缺失素数之并仍为零密度。其它素数上同一个轨的不足维数至多
$$\frac{N-\dim W_E}{N}\le\sum_{h\mid p+1,\ h>L}\frac{\varphi(N/h)}N\le\sum_{h\mid p+1,\ h>L}\frac1h.$$
对 $p\le X$，$h>\sqrt X$ 部分由通常除数界一致为 $O_\epsilon(X^{-1/2+\epsilon})$；$L<h\le\sqrt X$ 部分的素平均由 Brun–Titchmarsh 至多为绝对常数倍的 $\sum_{h>L}1/[h\varphi(h)]$。其尾趋零，先取 $X\to\infty$ 再取 $L\to\infty$ 得秩结论。精确阶大于二的每个有理旋转层在反射下固定维数恰一半，低两层总维数至多二。仍不能从 $S(p)\le B$ 单独推出全部该类素数上的一致近满秩：许多大素因子可使除数尾没有上述一致性；本段是逐素平均结论。

## E. 来源与适用边界

整导数周期、负一进程普通约化和阈值算法在 `2d2825bcf68fb0b7395d16fb65bf30f070374f45`，CM 余点排除及秩尾在 `69f3363ac342afc1b2eb12d25226a1a02c8983f8`。全部所需桥已在正文给出；没有运行原异常素数探针，也未声称已计算具体阈值。

关键一手来源为 A. Mori，*Power series expansions of modular forms and their interpolation properties*（2009 版），[Definition 1.8、Proposition 2.11、Theorem 3.6](https://arxiv.org/pdf/math/0406388#page=25)；Y. Martin、K. Ono，*Eta-quotients and elliptic curves*（1996），[Theorems 1–2](https://uva.theopenscholar.com/files/ken-ono/files/026_8.pdf)；W. C. Waterhouse，*Abelian varieties over finite fields*（1969），[Theorem 4.1](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf#page=17)；H. L. Montgomery、R. C. Vaughan，*The large sieve*（1973），[Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)。Fabry 与原固定旋转消去引用 R2033、R2035 的完整证明。本条是实际缺失层的必要算术限制，不是全题统一排除。
