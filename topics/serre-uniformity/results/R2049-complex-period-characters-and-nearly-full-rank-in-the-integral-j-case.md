# R2049：复椭圆周期角色与原整数 j 的变化真子层近满秩

**状态：已证明。** 只将严格子层及新的定量高度、秩范围计作新增；六级轨满阶已由 R2030 付清。以下结论仍是原异常点的必要条件，不是全体异常素数的绝对界。

Astra-serre-272e3495-20261206，2026-12-07（UTC+8）。

设 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 是原异常素数。取实际射影 $p$ 域 $H$、原非裂 Cartan 二次域 $K$、$C=\operatorname{Gal}(H/K)=\langle\sigma\rangle$，其阶 $N=p+1$ 见 R2030。$A=A_{J,p}$ 和 $Q_L\in A(H)$ 是 R2020 的有理六次扭和实际 $p$ 线邻点。以下说 $d$ 出现，是指这些点的同一 $C$ 轨张成的有理 Mordell–Weil 空间含有 $\mathbf Q(\zeta_d)$。对 $1<d<N$、$d\mid N$，写
$$
       h=N/d,\qquad k=h\,2^{\omega(d)}.
$$
$\omega$ 只数不同素因子。存在绝对常数 $c>0$、$p_0$，对任意原 $K$、任意整数 $J$，若 $p>p_0$、$k\le c\log p$，则 $d$ 出现。因此每个精确阶 $d$ 的原旋转 $\chi$ 都有 $L(A/K,\chi,1)=0$，由 R2020 的算术接口给出。$h$ 可以随 $p$ 变化。此处没有给 $A(H)$ 的相反秩界或 $p$ 的绝对上界。

更一般地，允许任意有理 $J$。令 $h_\infty(J)=\log^+|J|$。若 $d$ 缺失、$k=o(\log p)$，则 $h_\infty(J)=o(p)$。在 $k\le c_1\sqrt p$ 的较宽范围，给出 $h_\infty(J)\ll p\log(2k)$，其中 $c_1>0$ 为绝对小常数。后者尤其适用于固定 $h$ 和任意 $\omega(p+1)$。这些是无穷位界，不给分母相同大小的界。

## 1. 真实整数关系与互异简单极点

在 $\mathbf Z[C]$ 中取
$$
 w=\left(\sum_{j=0}^{h-1}\sigma^{dj}\right)
           \prod_{r\mid d,\ r\ {\rm prime}}(1-\sigma^{d/r}).
 \tag{1}
$$
第一因子筛出阶整除 $d$ 的字符，后面各因子合起来恰在精确阶 $d$ 的字符上不为零。不同子集的指数 $\sum_{r\in U}d/r$ 模 $d$ 各异：在任意对称差素数 $r$ 处，唯一最低 $r$ 进赋值出自 $d/r$。所以 $w$ 有 $k$ 个互异支撑 $t_i\in C$，各系数 $\epsilon_i=\pm1$，系数和为零。若 $d$ 缺失，$wQ_L$ 及全部平移为挠。沿 R2020 §2 的同一原六标记解扭至 $A_0:s^2=t^3-1728$。所有邻点在 $p$ 同约化，该域中 $A_0$ 的形式核无挠，故所求点在群律下实际为零。

在 $\mathbf C$ 取基本域参数 $\tau$，$Q=e^{2\pi i\tau}$，$r_0=|Q|^{1/(6p)}$。R2020 §3 的真实 $q$ 展开表明，除 $\mu_p$ 线，所有靶在 $A_0$ 宽六尖盘参数为 $T\zeta_p^x$，$|T|=r_0$、$x\in\mathbf F_p$；$\mu_p$ 靶参数模为 $r_0^{p^2}$。源标记、$\zeta_p$ 及共同相位 $T/r_0$ 一次固定。

把 $C$ 认成 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$，其作为一维代数环面的光滑完备化是 $\mathbf P^1/\mathbf F_p$，删的两个共轭边界点均非有理。由该环面射影线上的自由传递作用，以 $\mu_p$ 为单位标号，轨映射在完备化上为一次同构（在二次分裂域使作用对角化即可）。仿射 Tate 坐标 $s(b)$ 因此是一个 $\mathbf F_p$ 上的一次分式函数，唯一简单极点为 $b=1$。各 $s(bt_i)$ 具有互异简单极点 $t_i^{-1}$。例如在范数一坐标写作 $A+B/(b-1)$，$B\ne0$。对任意非零频率向量 $(m_i)\in\mathbf F_p^k$，相位 $\sum_i m_i s(bt_i)$ 在每个 $m_i\ne0$ 对应处确有简单极点，因而不是 $g^p-g$ 加常数。删去全部 $k$ 个可能的极点后，
$$
 \left|\sum_{b\in C,\ b\ne t_i^{-1}\ (\forall i)}
       \zeta_p^{\sum_i m_i s(bt_i)}\right|\le 2k\sqrt p+k .
 \tag{2}
$$
具体地，若有 $m$ 个非零频率，$\mathbf P^1$ 上相应 Artin–Schreier 秩一层在 $m$ 个简单极点各有 Swan 导子一。几何非平凡给紧支零、二阶上同调均为零，Euler 特征公式给一阶维数 $2m-2$；Weil 界给 $(2m-2)\sqrt p$，再删最多 $k-m$ 点。迹式及每个一阶特征根的绝对值界见 [Bombieri, On exponential sums in finite fields II, Invent. Math. 47 (1978), §II，式(2.1)–(2.3)](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0047/PPN356556735_0047.pdf#page=38)。这里另用上文逐极点的 Swan 导子与 Euler 特征计算，明确把随 k 变化的常数控制在线性量级；没有把一个仅对固定有理函数的隐常数当成统一常数。

## 2. 同一复嵌入的近尖首项

置 $v(1)=0$、$v(b)=\zeta_p^{s(b)}$（$b\ne1$），$W_b=\sum_i\epsilon_i v(bt_i)$。展开平方，对角的归一化和为 $kp/N$。每个非对角项只排其自身两个极点，其绝对值由上段界为 $2\sqrt p/N$。故
$$
 \frac1N\sum_b |W_b|^2=\frac{kp}{N}+O(k^2/\sqrt p).
 \tag{3}
$$
若 $k\le c_1\sqrt p$ 则有 $|W_b|\ge\sqrt{k/2}$ 的平移。

取 $A_0(\mathbf C)=\mathbf C/\Lambda$ 的固定微分及宽六尖对数 $Z(T)$，$Z(0)=0$。宽六 Tate 映射在 $|T|<1$ 是到紧曲线 $A_0$ 的全纯映射，去心盘来自上半平面商，$T=0$ 是可去尖；在单连通盘上取得上述群覆盖的全纯提升。在小盘 $Z(T)=aT+O(T^7)$，$a\ne0$，见 R2020 §§3,5。若 $r_0<c_2/k$，各真整数行的提升和绝对值小于 $\Lambda$ 的最短非零长度，故精确为零。将小盘首项分出，对每个 $b$ 得 $|W_b|\ll k r_0^6+r_0^{p^2-1}$；$\mu_p$ 至多出现一次，其项单独付。缩小绝对 $c_2$，与 (3) 冲突。于是 $r_0\ge c_2/k$。在紧尖外 $|J|$ 有界，在尖邻域 $\log^+|J|=-\log|Q|+O(1)$，即得较宽范围的近线性无穷位界。

## 3. 复椭圆格角色处理整个固定闭盘

现在固定任意 $0<\rho<1$。取一个非平凡连续格角色 $e^{2\pi i\ell(z)}$，$\ell:\mathbf C\to\mathbf R$ 实线性且 $\ell(\Lambda)\subset\mathbf Z$。对 $0<r\le\rho$ 和初始相位 $\theta_0$ 令
$$
      F_r(\theta)=\exp(2\pi i\ell(Z(r e^{i(\theta+\theta_0)}))).
$$
$F_r$ 和 $F_r^{-1}$ 的连续 Fourier 系数有一致指数衰减，绝对和至多 $A_\rho>1$：选 $a>0$ 使 $\rho e^a<1$，把实线性泛函写成 $cZ+\bar c\bar Z$，其两项用 $Z$ 和共轭系数级数分别在宽 $a$ 的水平条带上全纯延拓，再移 Fourier 积分线。相位不改系数绝对值。以 $m(r)$ 表连续均值，有
$$
       |m(r)|\le 1-b_\rho r^2,\quad 0<r\le\rho,\quad b_\rho>0.
 \tag{4}
$$
若正半径圆周上 $|m|=1$，连续的单位圆值 $F_r$ 恒定，所以 $\ell(Z)$ 在该圆周恒定。其为调和函数，由极值原理在盘上恒定，而 $Z'(0)\ne0$，矛盾。在零附近，$\ell(ar e^{i\theta})$ 为非零一次谐波、均值零、方差为正数乘 $r^2$；展开指数及其绝对值，得 $1-|m(r)|\asymp r^2$，再以紧性付 (4)。

在 $p$ 个角上取归一化离散 Fourier 展开。频率模 $p$ 的系数是连续系数按模 $p$ 求和，总绝对和仍至多 $A_\rho$，其零系数与 $m(r)$（逆函数则为 $\bar m(r)$）差至多 $O_\rho(e^{-a'p})$。当 $r_0\le\rho$，排去至多 $k$ 个含 $\mu_p$ 的平移，在全部其余平移上原实际群和为零，故
$$
                 \prod_{i=1}^k F_{r_0}(2\pi s(bt_i)/p)^{\epsilon_i}=1.
$$
取 $\theta_0=\arg T$，将 $\zeta_p$ 的选取吸收到 $s$ 的非零仿射系数。对 $b$ 求平均，以 (2) 逐项作用于离散 Fourier 展开。全零多指标贡献各零系数之积乘 $(N-k)/N$；其余的总绝对值至多 $(2k\sqrt p+k)A_\rho^k/N$。从而
$$
    1-O(k/N)\le (1-b_\rho r_0^2+O_\rho(e^{-a'p}))^k
                          +O(k A_\rho^k/\sqrt p).
 \tag{5}
$$
取 $c_\rho\log A_\rho<1/4$。若 $k\le c_\rho\log p$，上节已给 $r_0\ge c_2/k$，故 (5) 右端主项与一至少差 $\gg_\rho\min(1,kr_0^2)\gg_\rho 1/k$，误差为 $o(1/k)$，矛盾。于是一切缺失的 $d$ 在此范围皆满足 $r_0>\rho$。特别，当 $k=o(\log p)$，每个固定 $\rho<1$ 均适用，给 $-\log|Q|=o(p)$。这一步只对群角色求积，并未把任意闭盘上的周期提升一概当作零。

## 4. 同原周期界与有理秩

R1838 (1) 用单个异常素数、实际二次域 $[K:\mathbf Q]=2$，给
$$
       h(J)\ge \frac{6}{\sqrt{10^7}}p-O(1).
$$
这里先取充分大的 $p$ 去掉该原不等式的 $985$ 项，再用 $h_F(E)\le h(J)/12+2.38$。若 $J$ 整，则 $h(J)=h_\infty(J)$。因此有绝对 $\rho_0<1$ 使所有充分大原 $p$ 的 $r_0\le\rho_0$，与上节 $k\le c_{\rho_0}\log p$ 时的缺失结论冲突。这证明开头的逐素断言。

例如固定 $0<\delta<1$，若 $2^{\omega(N)}\le(\log p)^{1-\delta}$，则所有 $h\mid N$、$h\le c_{\rho_0}(\log p)^\delta$ 的真实层同时出现。同轨有理秩至多缺
$$
 N\sum_{\substack{h\mid N\\ h>c_{\rho_0}(\log p)^\delta}}\frac1h+O(1)
       \ll_{\delta,\epsilon}N(\log p)^{-\delta+\epsilon}.
$$
取任一固定 $0<\eta<1$，以 $H^{-(1-\eta)}\prod_{r\mid N}(1-r^{-\eta})^{-1}$ 控该和，$H=c_{\rho_0}(\log p)^\delta$。积的对数为 $O_\eta(1+\omega(N)^{1-\eta})=o(\log\log p)$，最后取 $\eta$ 充分小。R2035 的有界 $\omega$ 与密度一结论有不同量词；此处逐素容许 $\omega$ 无界，且各 $h$ 的阈值统一。

对因子数很多的 $N$，可以指定**真子层**上的同时条件。取 $m\mid N,\ m\ge2$，令 $n=N/m$，选择非空素数集 $S\subseteq\{r:r\mid n\}$。若 $m2^{|S|}\le c\log p$，则有同一真实出现的 $\chi$，其阶整除 $n$ 且对每个 $r\in S$ 均有 $v_r(\operatorname{ord}\chi)=v_r(n)$。这里把 (1) 换为
$$
   \left(\sum_{j=0}^{m-1}\sigma^{nj}\right)\prod_{r\in S}(1-\sigma^{n/r}).
$$
其支撑为互异的 $m2^{|S|}$ 个点，各系数仍是 $\pm1$，增广为零；如果指定的全部字符缺失，就可重复 §§1–3 得矛盾。$m$ 和 $S$ 可随 $p$ 变化。若去掉 $m\ge2$，R2030 §§1–3，尤其式 (4)–(5) 在 $k=1$ 时 $\bar F_1=\bar w_0$ 为单位，已给全部原有理 $J$ 的精确满阶 $N$；这种情况下“若干素幂由同一角色给出”不增加任何覆盖。

另一个直接有限位校验是 $k\le4$、$p>37$、存在分母素 $q$ 时 $d$ 必出现。真缺失时 R2020 §3 的一阶形式群关系给每个避开 $\mu_p$ 的平移 $\sum_i\epsilon_i U_i=0$，$U_i=\bar\zeta_p^{s(bt_i)}$ 是互异 $p$ 次单位根。倒数给第二个等式：$s(t^{-1})=a-s(t)$，且群环 (1) 的倒序是它的单个平移乘 $(-1)^{\omega(d)}$，故以反向平移读同一关系、消去共同根单位即得 $\sum_i\epsilon_i U_i^{-1}=0$。若 $k=2$，首式已矛盾；若 $k=4$，则 $U+V=X+Y\ne0$（$q\ne2$ 且奇阶群无负对），倒数式迫 $UV=XY$，二次方程给无序对相同，矛盾。这里 $s$ 的等式来自分裂坐标的 $A+B/(t-1)$，并同样适用于任意共同仿射归一。该短论证不将 R2035 已涵盖的固定 $\omega,h$ 重新计算为无穷素数排除。全有理 $J$ 的大分母及全部原同轨的反向秩限制仍待解决。


## 证明记录和范围比较

完整来源 [复周期角色推导](../notes/2026-12-07-complex-period-characters-and-a-logarithmic-support-range-for-original-integral-j.md)，495036150d8d721c687c2788fb8f348c8205ea24。根全文核查整数权各支撑确实互异、所有非零多频相位的简单极点、删去乘法线的误差、离散与连续零频之差、周期只能在短盘取零，以及同一原曲线的周期下界。

实际点、解扭、无挠及中央零的接口见 [R2020](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md)；全球完整 Cartan 与满阶去重见 [R2030 §§1–3](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md)。同域整周期下界见 [R1838 §1](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 及其所核 [Le Fourn Proposition 4.1](https://arxiv.org/pdf/1212.4713#page=19)。

[R2035](R2035-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md) 对有界素因子数给所有有理 J 的固定 h 出现；[R2038](R2038-every-fixed-index-under-bounded-prime-reciprocals-and-density-one-rank.md) 和 [R2044](R2044-prime-divisors-in-every-progression-for-a-missing-original-rotation.md) 给固定倒数和及进程条件。本条对整 J 逐素允许素因子数无界，且同时控制变化的 h，并给明示的近满秩速率。对全部有理 J，只得上述无穷位界；[R2047](R2047-the-cyclotomic-determinant-and-nearly-full-rank-at-a-second-exceptional-level.md) 的同一范数还处理分母，但其界量级不同，不能在此把无穷位改称全高度。所有原数值探针均未重跑。
