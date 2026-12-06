# 不限 $p+1$ 的素因子时，原六层邻点在密度一的素数上渐近满秩

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原异常素数，$J=j(E)$，$N=p+1$。在[实际六层伴随](2026-12-07-the-true-half-order-neighbors-and-the-ordinary-logarithm.md)上令 $W_E$ 为全部 $N$ 个原 $p$ 线邻点在 $A_{J,p}(H)\otimes\mathbf Q$ 内的张成，$C$ 是阶 $N$ 的原旋转群。各个 $N$ 的有理旋转型均由精确阶指定，出现一次就包括全部共轭复特征。令 $r(E,p)=\dim_{\mathbf Q}W_E$。

**定理。** 固定 $h\ge1$。$h\mid p+1$ 且存在原 $E$ 使 $W_E$ 缺失精确阶 $(p+1)/h$ 的素数，在所有有理素数中自然密度零。令
$$d(p)=\max_E\left(1-\frac{r(E,p)}{p+1}\right),$$
在无原 $E$ 时置零。则 $\sum_{p\le X}d(p)=o(\pi(X))$。特别地，对任意 $\epsilon>0$，除素数中的一个零密度集外，**同一素数上的每一原点**都有 $r(E,p)\ge(1-\epsilon)(p+1)$；所选复共轭反射的固定域中秩也至少 $(r(E,p)-2)/2$。精确阶给出的中央零沿用 R2020。这里的密度以全体素数为分母；没有分母、原 $K$ 或 $\omega(p+1)$ 约束。本证明不给结论阈值或全素数排除。

## 1. 同一原点的必要系数和素数极限

用[固定指数稿](2026-12-07-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md) §1、§4 的有理递推
$$y^2=x^3-1/108,\quad D x=2y,\quad D y=3x^2,\quad Df=g,\quad Dg=-xf/4,\quad P_k=(f^2D)^{k-1}f^2,$$
以及 $a_k=P_k(x,y,1,g)/k!$。真 $J$ 与 $x$ 由 $J=1728\cdot108x^3$ 在剩余域中对应。若阶 $N/h$ 缺失，$(n,N)=1$，则每个 $k=hn<p-5$ 有
$$P_k(x,y,1,g)=0\pmod p.\tag{1}$$
这些 $g,x,y$ 来自同一原点。在堆栈 $\bar J=0,1728$，分别记 $e=3,2$ 和 $d_k=(k-1)\bmod e$ 的最小非负余数。若剩余 $g=0$，则前稿的整解析 $F_k$ 在**非零的原**盘坐标 $z$ 处先除 $z^{d_k}$ 再取剩余，给
$$a_{k-d_k}(x,y,1,0)=0\pmod p.\tag{2}$$
此处 $a_j(x,y,1,0)$ 表示上列 $P_j(x,y,1,0)/j!$。清去的二项式和单位对 $p>k+5$ 可逆。普通或超奇目标、以及小惯性情形下的全 $C$ 标号均在所引原文中已付。

若固定 $h$ 的异常集有正上密度，选 $X_i\to\infty$ 和固定一种余类情形：非堆栈、两堆栈各自的 $g\ne0$ 或 $g=0$。该情形的坏素在 $[1,X_i]$ 内有比例趋于 $\delta>0$。每个坏素选一个见证原点。将归一化的坏素计数看作有限模数可逆剩余类的相容圆柱测度，取弱极限 $\mu$。由每个固定进程的素数定理，$\mu$ 被 Haar 概率的 $\delta^{-1}$ 倍支配。严格地对每个有限模数可丢掉整除该模数的有限素数，或将各素数在自身的局部坐标任取单位后嵌入 $\widehat{\mathbf Z}^{\times}$。因此可选支撑内一点 $b$ 使
$$ S=\{q\text{ 素数}:b\equiv-1\bmod q\},\qquad \sum_{q\in S}1/q<\infty.$$
这是因为该和的 Haar 期望为 $\sum_q1/(q(q-1))<\infty$。对任何**有限**组 $S$-free 指标 $n$，存在含 $b$ 的开闭圆柱 $U$，使其中充分大的原素 $p$ 对这组 $n$ 同时有 $(n,p+1)=1$。于是(1)或(2)的任何有限组在 $U$ 内可用于同一原点。在任何固定进程 $n\equiv u\bmod L$、$(u,L)=1$ 内，$S$-free 正整数有正自然密度。先筛掉有限多 $q$ 用 CRT，再用无条件上密度至多 $\sum_{q\in S,\ q>R}1/q$ 控尾即可，有限乘积有正极限。

## 2. 一个有限代数集合

在非堆栈情形取特征零代数集合 $V_S$，由原椭圆方程、$xy\ne0$ 及所有 $S$-free $n$ 的 $P_{hn}(x,y,1,g)=0$ 定义；开条件可加 $u xy=1$。在堆栈 $g\ne0$ 情形改加 $x=0$ 或 $y=0$ 与 $v g=1$。Hilbert 基定理允许以后只用有限多个 $n$。

[原 Fabry 稿 §2](2026-12-07-the-density-of-the-original-half-order-rotations-and-fabrys-gap-theorem.md)将任一复解实现为真实的 $Z(T)=\sum_{k\ge1}a_kT^k$，$dZ=c_0\eta(\tau)^4d\tau$，$T(\tau_0)=0,T'_Z=1,T''_Z=-2g$。由于消失的 $hn$ 具有正自然密度，Pólya–Fabry 定理排除非同心圆：这种收敛圆上只有一个奇点，而支集的 Pólya 最大密度小于一。故每个复解的 $T$ 均为非零常数乘 $(\tau-\tau_0)/(\tau-\bar\tau_0)$。由一次求导得到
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

## 4. 同一圆柱内剥去有限的非复乘 $j$

空集情形取 $H=1$；否则取全部 $V_S$ 的 $j$ 值的整系数平方自由多项式 $H$。由零点定理，某个 $H(1728\cdot108x^3)^m$ 是定义方程的有理多项式组合，清分母得到固定非零整数倍的恒等式（堆栈情形在相应的移位理想内使用 $H=1$）。选择 §1 的圆柱 $U$，只需保证此恒等式实际用到的有限多个 $n$ 对其中原素为 $S$-free 所给的合法指标。除有限素外，故 $U$ 内每一见证点都满足 $H(\bar J)=0$。

对 $H$ 的每个不可约因子和其一根 $j_0$，取定义于 **$\mathbf Q(j_0)$** 的一条该 $j_0$ 的椭圆曲线 $E_0$。避开首项、判别式、整数化标架的指数及坏素后，$\bar J\in\mathbf F_p$ 为该因子的根便给余度一素位 $w$，$\overline{j_0}=\bar J$。原 $J$ 超奇，故 $E_0\bmod w$ 超奇，$p>3$ 给 $a_w=0$。由 Serre 的[开像定理](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf)，对固定非 CM $E_0$ 的 $\ell_0$ 进开像，迹零子集 Haar 测度零。对各 $\ell_0^a$ 的有限商先用 Chebotarev 后令 $a\to\infty$，得范数不大于 $X$ 的此类素理想数 $o(\pi(X))$。因 $Nw=p$，投到有理素数仍有同样的界。有限多个因子取并，给圆柱内坏素上密度零，与 $b\in\operatorname{supp}\mu$ 矛盾。这一论证只用过 $H$ 在 $\mathbf F_p$ 有实际根，不将较大水平标记定义域的素位当成余度一。

## 5. 从逐指数密度到同一个轨的秩

所有 $h\le L$ 的坏素之并仍有密度零。其余素数上，同一轨的不足维数至多
$$\frac{N-r(E,p)}{N}\le \sum_{\substack{h\mid p+1\\h>L}}\frac{\varphi(N/h)}{N}
 \le\sum_{\substack{h\mid p+1\\h>L}}\frac1h.$$
对 $p\le X$，$h>\sqrt X$ 部分一致为 $O_\epsilon(X^{-1/2+\epsilon})$，用通常的除数函数界即可。$L<h\le\sqrt X$ 用 Montgomery–Vaughan [The large sieve, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) 在类 $-1\bmod h$，给素平均上界 $O(\sum_{h>L}1/(h\varphi(h)))$。该尾和趋零。先取 $X\to\infty$ 再取 $L\to\infty$ 即得定理，反射固定部分对阶大于二的每个有理层贡献一半。
