# R1608：原 fixed-P 全共链的首 p 总收缩及同一 I/pI 上的公共行消去

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。
全文纸证；未执行数学程序。

**已证明的范围。** 本篇将 R1595 的完整 analytic reader 与 R1602 的完整 CM 静态 reader 放回同一个原相对 Picard 覆盖。无支撑尾、正则化链、三条 CM 支撑、两条支持接口、全部 connected-line／Weil 轨及 cusp 的覆盖逐一核清，得到原规范周期的完整 $W/p^2$ 求和式。

在这个完整求和中，R1566 的公共数 $\kappa_\Delta$ 准确乘整个首层周期，不仅乘某个节点。故它可用同一个 $1-p\widehat\kappa_\Delta$ 对整条 period 行作单位归一。此操作保持原 $I$、$M^{\rm sat}$ 及所有 $z_j\bmod pI$。余下 CM 差常数为
$$
\boxed{\quad
\delta_C=-\frac32q_p(2)-\frac{15}{8}
           +\frac1{4\binom{m-1}{(m-1)/2}^{\,2}}\quad\text{于 }\mathbf F_p.
\quad}
\tag{1608.1}
$$
完整行仍使用原实际 $F=\nu(\Omega)\bmod p^2$ 和原高 Hodge jets。本篇不把 regular 修正扩大为任意 $V$，不从该有限求和式推出原末列非包含。

## 1. 同一点、同一纯格与两层周期

保持原
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad r_*=m-1,\quad
L=r_*/2,
$$
$$
e=p^2-1,\quad e_0=e/2,\quad
\varpi^e=p,\quad \pi_0=\varpi^2,\quad
a=m^2,\quad \varepsilon=\pi_0^m.
$$
固定几何点仍为
$$
P=(p-1)D_0,\qquad D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}].
$$
$\mathcal P$ 表 R1542/R1560 的实际最高纯 $W$-格，区别于这个点 P。
每个 $\Omega\in\mathcal P$ 保持原最高算术角色，并满足 $E_m\Omega=\Omega$。
定义
$$
\mathcal L_2(\Omega)=
\pi_0^{-a}\langle E_m\log P,\Omega\rangle\bmod p^2W,
\qquad
\mathcal L_0(T)=\overline{\mathcal L_2(\Omega)},\quad
T=S(\bar\Omega).
\tag{1608.2}
$$
R1196/FP 给第一式整性；R1542 的
$S:\mathcal P/p\mathcal P\simeq V$ 使第二式与提升无关。
两个 natural deck 都保留，包括正块的 $kA$。

全程使用同一字面 Hasse、actual Honda map、Hodge frame、Igusa 根和原固定参考。写
$$
F=\nu(\Omega)\bmod p^2,\qquad
F=\widetilde T+pT_1,
$$
其中 $\widetilde T$ 按 R1560.17 已定 $W$-基的系数提升选取。
这里没有重新选择 $T_1$。

## 2. 合并 transition 必须在真实 pP 的深层 log 内

原 FP.2--3 给
$$
M'=a+2e_0+1,\qquad
g_{ij}=1+x_{ij},\quad x_{ij}\in \pi_0^m O_{\mathcal X_{R/\pi_0^{M'}}}.
$$
这些是真正同一线丛的相对 transitions。先同时取其 p 次幂，令
$$
y_{ij}=g_{ij}^p-1,\qquad J=\pi_0^{mp}R/\pi_0^{M'}.
$$
因 $3mp-M'=m^2-m-1>0$，有 $J^3=0$；于是
$$
\ell_2(1+y)=y-y^2/2
$$
是该深层 sheaf 的群同构。特别，合并两个相邻合法接口时，先在这个 $J$ 中使用
$$
\ell_2(g_1^pg_2^p)=\ell_2(g_1^p)+\ell_2(g_2^p).
$$
其后才取完整 Čech 类、施行实际 $dE_m$，并作共同的除 p：
$$
\mathcal L_2(\Omega)=
\pi_0^{-a}
\left\langle
\frac1p\,dE_m[\ell_2(g_{ij}^p)],\Omega
\right\rangle
\pmod{p^2}.
\tag{1608.3}
$$
这是 FP.8 的原式。既不在原浅理想 $\pi_0^m$ 上使用二项 log，也不逐个局部 summand 先除 p。

相对覆盖的细化、真实 frame 变化和一条正则化链的收缩均在该完整复形中进行。中间 frame 是同一个零上链，两个方向严格相消。对实际 finite-flat norm 使用 $\ell_2\operatorname{Nm}=\operatorname{Tr}\ell_2$；不反除 norm 的次数。若某个静态因子仅在 Laurent annulus 上表示，则先保留两接口在同一相对复形中的整体，再用原收敛 annular log／有限截断作 residue 比较。这不为单独非 $1+\pi_0^m$ 的静态函数赋予一个 Picard 类。

## 3. 全部边、常数和 cusp：没有新待选过渡

### 3.1 无支撑尾及其整条链

R1018 §6 的 vertical twister 先令中心系数为零。边上的系数差等于外侧子树的 divisor degree。无 $D_0$ 支撑的尾及其附着有理链的 flux 全为零；在该尾、节点与相邻 ordinary 中心上，canonical rational section 1 是同一个非消失 frame。

中心实际 frame 是
$$
G(b_{\rm lift})^{-2},\qquad
G(b)=\frac{(b-1)^2}{b^2+b+1}.
$$
对每个无支撑节点 s，尾侧取与原模 $\pi_0^m$ 平凡化相容的实际常数
$G(\mathcal B_s(0))^{-2}$。其真实相对过渡恰为
$$
g_s^{\rm an}(t)=
\frac{G(\mathcal B_s(t))^2}{G(\mathcal B_s(0))^2},
\qquad t=\widehat\vartheta_s\varepsilon\beta_{\rm act}^{d}
\quad\text{至已付 raw 精度}.
\tag{1608.4}
$$
$\mathcal B_s(0)$ 不被换成 Teichmüller 点。旧 $p\mathcal R_s$、物理换框和有界根的首 p 位均留在该真正 $\mathcal B_s$、$F$ 及原 node 运输中。

### 3.2 三条支持 CM 的两个接口

在 $\xi^3=1$ 处，R1442/R1446 的 $e_D^N/e_N$ 与 $e_N/e_I$ 按 §2 的顺序合并。其乘积准确为
$$
\frac{e_D^N}{e_I}
=\eta_{\star,\xi}^{-ma_\xi}\gamma_{1,\mathfrak c}^{6ma_\xi}
\frac{G(b_{\rm lift})^2}{\mathcal V_N^{6ma_\xi}},
\quad a_1=2,\quad a_\zeta=a_{\zeta^2}=-1 .
$$
R1602.9--11 将它分成同一 analytic 单位
$$
g_\xi^{\rm an}(t)=
\frac{G(b_\xi(t))^2}{C_\xi t^{6a_\xi}}\in1+t^3W[[t^3]]
\tag{1608.5}
$$
和完整静态因子
$$
\text{同一刚化常数}\cdot
\frac{\beta_{\rm act}^{6a_\xi d}}
 {(\mathcal V_N/\varpi^2)^{6ma_\xi}} .
\tag{1608.6}
$$
$\varepsilon^{6a_\xi}=\varpi^{12ma_\xi}$ 与同一 vertical 幂相消。
$\mathcal V_N$ 包含 R1446 的 actual $U_N$；本式没有仅用它的约化。
两个接口已经在 (1608.6) 中，不在末求和中再计一次。
源、微分、CM embedding、刚化常数和 Weil 根先同时运输，才作这项分拆。

### 3.3 常数和未支持交叠

先在原 compact-type **商模型**上看 $\Omega$ 的 annular residues。
每个分量的 residue 定理说明它们在 dual graph 上组成一个 1-cycle。
该图为树，故每条边的 residue 为零；细分出的有理链亦然。
这是一条实际 generic／整 dualizing 恒等式，不仅是特殊纤维 residue 模 p 消失。

将这条等式沿实际 finite annular pullback 拉回，full node 的 residue 仍为零；作 level 置换时，同时拉回相应共轭 quotient。这里无需断言 full-level 整张 dual graph 仍是树。
因此每个已运输的常数过渡在 (1608.3) 中贡献
$\log(c)\operatorname{Res}\Omega=0$。
Teichmüller 有限字符先在同一分支规范中处理，不另选其 log。

除了三个支持 CM 点，中心主化函数没有其它水平零极；在各 cusp 有 $G\to1$。
原 $\Omega$ 来自 holomorphic 纯格，其 cusp dualizing 系数无新增 logarithmic pole。
因而该处没有额外支持边或留下的 cusp residue。
这不是从一个 SS blowup 上的整性反推底上无极，而是使用原实际线丛的 divisor 和原 holomorphic 格。
R1018 的 section 1、R1196 §4.1 的完整主化以及三 CM 的上述乘积穷尽整个覆盖。

## 4. 原整 trace 先保留，再作节点轨计数

本节补足从裸 full-node residue 到原商的整归一。R1595.12 本身尚未包含这个算子；不能只由模 p 的旧结果猜其首 p 因子。

令
$$
\widetilde N=N_{\rm ns}\subset\mathrm{GL}_2(\mathbf F_p),\qquad
Z=\mathbf F_p^\times,\qquad
N=\widetilde N/Z,\qquad
|\widetilde N|=2(p^2-1)=2e,\quad |N|=2(p+1).
$$
原 R1030 §§1、3 和 R1195.1、§7 的 normalized pull--push 在 projective 图上恰用
$$
e_N=\frac1{2(p+1)}\sum_{n\in N}n .
$$
原 central 角色平凡。若在本篇的未除 scalar、全部 Weil 的 raw 图计算，则还要同时保留原 scalar quotient 的 $d=p-1$ 层；其整 trace 与上式组成的分母准确为
$$
d\cdot2(p+1)=2e,
$$
不是先将 $p+1$ 化为一。若已经在 projective 图做过 scalar 下降，就不再除 d。以下统一在原 raw 图保留这个完整 $2e$ 分母。

这个算子是 R1196/FP 的真实 Picard pull--push。因为原纯 $\Omega$ 被 $E_m$ 固定，而该整角在 Serre 配对上自伴，可先将 $dE_m$ 从完整源类移到 $\Omega$ 上。此后 $\pi^*\Omega$ 已为 $e_N$ 固定，central 角色平凡；不再对它或 local reader 重施一次 $e_N$ 或中央 character 公式。有限角参考内部的全部系数已在原实际 $\Omega$／R1467 reference 中。

令 $\mathcal S_{\rm gen}$ 为 $A(s)=0$ 的所有几何点，包括 $s=0$，不含三个 $s^3=1$ 的支持点。在原 raw full 图中，每个这样的节点纤维有 e 个节点：d 个 Weil 分支，每支 $p+1$ 个 $\mathbf F_p$ 方向。R1018 的稳定子及 R1602 §4 的全轨计数给 $\widetilde N$ 传递，节点稳定子阶二；所以各 full annulus 到该原商 annulus 的局部分歧为二。

支持 CM 使用同一张原 good fine 图再作实际三次下降。其节点纤维仍由上述 e 个 full 节点组成，原 $\mu_3$ 在每个节点提供另外一次局部分歧三。因此相同 raw 来源到原 CM 粗尾的 degree 为 $6e$、每个 annulus 分歧为六。这里使用原 R1208/R1442 的真实图，不把一个只同 $j$ 的曲线当作覆盖。若先保留其它已规定的 prime-to-p six-level étale sheets，则 trace 分子与覆盖 degree 同时保留那些 sheets，不能只加其中一边。

在几何点记号中，完整局部 trace 因而首先是
$$
\boxed{\quad
\mathfrak T_s((R_\nu)_\nu)=\frac1{2e}\sum_{\nu\mid s}R_\nu,\qquad
\mathfrak T_\xi((R_\nu)_\nu)=\frac1{6e}\sum_{\nu\mid\xi}R_\nu.
\quad}
\tag{1608.6a}
$$
这里 $R_\nu$ 是源、微分、frame 都拉回之后的 residue；不额外再乘 annular ramification。若采用闭点而非全部几何点，则相应使用剩余域 trace，二者不能叠加。这是有限 trace--Serre residue 的整恒等式；所有显示分母均为 p 单位，保其在 W 中的原值。

还须证明同一轨上的 residue 确相同，才能消去 e。设 f 是原 full-$p$ 基，$\ell=f^{-1}(C_{\rm conn})$。换基 $f\mapsto f\circ n$ 时
$$
\ell\mapsto n^{-1}\ell,\qquad
f\circ n(Sn^{-1}\ell)=f(\pm S\ell),\qquad nSn^{-1}=\pm S .
$$
因此用于原 quotient 的**物理核线**仍是同一个 $f(S\ell)$；源椭圆曲线、目标 quotient、原六标记及其 $b_{\rm lift}$ 同时不变。所选 level generator 及 Weil 根随 n 运输，不能把 $\ell$ 移动却固定 $Q=S\ell$。这在实际整模问题上成立，不仅在特殊纤维上成立。

原 $D_0$、twisted line bundle 和中心 $G(b_{\rm lift})^{-2}$ 来自同一个商；$\Omega$ 也是该商的实际拉回。故完整过渡乘微分的 residue 在对应节点严格相同。无支撑 analytic 单位是这个过渡的同一实际常数归一，常数差由 §3.3 杀掉。CM 处先使用 (1608.5)--(1608.6) 的合并过渡；若分拆的 canonical eigenframe 随 n 带 prescribed character，它只改变已运输的 W 常数，由同一个 residue 零消去。因此合并的 $\mathcal A_\xi+\mathcal S_\xi$ 在全轨同值；无需以单个未运输 raw 公式预设此结论。

于是 (1608.6a) 中 e 个相等项分别给
$$
\frac e{2e}=\frac12,\qquad \frac e{6e}=\frac16
\quad\text{在 W 中精确成立}.
\tag{1608.6b}
$$
这里所有 $p+1$ 及 $p-1$ 都先作为整数保留，故没有遗漏一个 $1+p$ 归一。CM 也可先 full→$(U,V)$ 除二、再除三，但不得再重复除六。

analytic 的所有 source 次数由 R1567 与 R1595 给全：$1\le h\le m$ 取原模 $p^2$ 系数，$m+1,m+2$ 取 actual critical；其余 $h<p$ 按原 pure normal 消失；$h=p$ 保留 R1586 的真正外 p；$p+j$ 的整个 $1\le j\le m+1$ 卷积保留；$2p$ 的有效外 p 项由同一 leading exact normal 消失，其余高项按完整 FP 多项式截止。这里没有将 ordinary $\nu_0$ 当成原 fixed-P 测试；使用的是 R1563 的同 connected-line normal 读取。

静态 (1608.6) 在原 full framing 中权为零。与之配对的 integral packet normal 满足 $N\equiv m\bmod(p+1)$。当前窗口的首层与一次 p 层，正是 R1602.26 的 $N=m$ old/top 及 $\Gamma_{m+p+1}$。可能因 log 的 p 分母进入的二 p leading residual，已由 R1602 §§2--3 的全节点极界、全部 Weil 分次及 $\overline E_m\mathcal W_2=0$ 严格消去。共同参考的值则仍为 R1602 的已求值，并未由 Cartier 零另设为零。

所以 §3 的每个实际 transition 在当前窗口已被下列 local reader 覆盖。

## 5. 原规范周期的完整有限求和

令 $\mathcal A_s(\Omega)$ 为 R1595.12 的完整 full analytic reader，支持 CM 处按 R1595 §7 使用 (1608.5) 的 good-frame 版本。
令 $\mathcal S_\xi(\Omega)$ 为 R1602.26 的完整 full 静态 reader。
两者都使用同一实际 $\Omega$，而不是在各节点另取提升。

先保 (1608.6a) 的完整算子，原 (1608.2) 是
$
\sum_{s\in\mathcal S_{\rm gen}}\mathfrak T_s((\mathcal A_{s,\nu})_\nu)
+\sum_{\xi^3=1}\mathfrak T_\xi((\mathcal A_{\xi,\nu}+\mathcal S_{\xi,\nu})_\nu).
$
再用 §4 的实际全轨同值和精确整数计数，得到
$$
\boxed{\quad
\mathcal L_2(\Omega)=
\frac12\sum_{s\in\mathcal S_{\rm gen}}\mathcal A_s(\Omega)
+\frac16\sum_{\xi^3=1}
 \{\mathcal A_\xi(\Omega)+\mathcal S_\xi(\Omega)\}
\pmod{p^2}.
\quad}
\tag{1608.7}
$$
证明是 (1608.3) 的 Čech–Serre 配对：§3 穷尽边与支持，常数／链／cusp 的相应项为零；§4 先保完整整 trace，再由真实换基箭头与全轨计数给唯一的局部分歧因子；R1595、R1602 分别求完该 analytic 和 static 字面源。
加法性在完整 pP log 中使用，故未遗漏乘积里的非加性项或 $X^p$ 混合进位。

作为同源尺度核对，约化模 p 后，负 deck 正好返回 R1209.1 的全 SS／CM 端点式，正 deck 返回 R1213 的同一运输；静态首项保持 R1602.23 的 $\overline S_\xi=2c_M^{-r_*}S_{0,\xi}$。因此这里没有另乘一个未指定的 Serre、ramification 或 period 单位。

为说明该式是可直接使用的有限 reader，下面列出全部输入。
原 $F=\nu(\Omega)\bmod p^2$ 给 R1563/R1567 的实际 $\mathfrak B_{N,s}(F)$，包含 literal
$H(\mathcal B_s(0))/p$；$T=S(\bar\Omega)$ 给原物理 $\Gamma_{j,s}(T)$。
令 $h=m-N$，并保持 R1567.4 的字面整 $\widehat R_h$，则
$$
\mathcal J_{N,s}=
\frac{\widehat R_h}{4}\mathfrak B_{N,s}(F)
+pR_h\left\{\Gamma_{N,s}\mathcal K_N
-\frac9{4(N+3)}\Gamma_{N+p+1,s}\right\},
$$
$$
\mathcal K_N=\kappa_\Delta-\frac98+\frac14\mathsf H_{N+2}
+\frac34(\mathsf H_m-\mathsf H_h),\qquad 0\le N\le m-1 .
\tag{1608.8}
$$
其完整 analytic 合成为
$$
\begin{aligned}
\mathcal A_s={}&
\sum_{h=1}^m\widehat\vartheta_s^h\lambda_{h,s}\mathcal J_{m-h,s}\\
&+pR_m\left\{
m\bar\lambda_{m+1,s}\vartheta_s^{m+1}\Gamma_{p,s}
+2\bar\lambda_{m+2,s}\vartheta_s^{m+2}\Gamma_{p-1,s}
-\frac85\vartheta_s^p\bar\lambda_{1,s}^{\,p}\Gamma_{m+1,s}\right.\\
&\hspace{19mm}\left.
+r_*\sum_{j=1}^{m+1}\vartheta_s^{p+j}\bar\lambda_{p+j,s}
       \frac{(j)_{m+1-j}}{a_{m+1-j}}\Gamma_{m+1-j,s}
\right\}\pmod{p^2}.
\end{aligned}
\tag{1608.9}
$$
CM 处 $\lambda_h=0$ 除非 $3\mid h$，但高段 $j\equiv1\bmod3$ 仍须保留。
所有 $\lambda$ 是同一实际 analytic unit 的有限系数；
R1595.14 给其高段物理显式，CM 处读 (1608.5)，不用 $r_s^{-1}$ 普通写法。

静态的全部 $\widehat S_{\beta,\xi},\widehat S_{V,\xi}$、$S_{2,\xi}$、
$\ell_m$、$\gamma_{m,\xi}$、$v_{m,\xi}$ 保持 R1602.22--26。
尤其 $\widehat S_\xi=\widehat S_{\beta,\xi}+\widehat S_{V,\xi}$ 不改成任意模 p 提升，
$S_{2,\xi}$ 使用 R1597 修正后的 actual 值。
式 (1608.7)--(1608.9) 与 R1602.26 因而只含原固定物理数据和同一个实际 F；没有独立可选的 local old/top 常数。

## 6. 公共 kappa 精确乘整个首层行

置
$$
\kappa_\Delta=
3q_p(2)-\frac34q_p(3)-\frac78-\frac1{4\binom{r_*}{L}^{\,2}},
\qquad
\kappa_C=\frac32q_p(2)-\frac34q_p(3)-\frac{11}4.
$$
其差就是 (1608.1)。

先逐节点核公因子，而不假定某个输入的首层已零。
(1608.8) 中含 $\kappa_\Delta$ 的部分准确为
$p\kappa_\Delta R_h\Gamma_{N,s}$。
同一 actual leading normal 给
$$
\overline{\mathfrak B_{N,s}}=4\Gamma_{N,s},
$$
所以它就是 $\mathcal J_{N,s}$ 的首层乘 $p\kappa_\Delta$。
analytic 的其余行都已带 p，不另产生这项。

静态写 $\kappa_C=\kappa_\Delta+\delta_C$。
R1602.26 中抽出的公共部分为
$$
p\kappa_\Delta
(\overline S_{\beta,\xi}+\overline S_{V,\xi})\gamma_{m,\xi}.
$$
同一 old 规范给
$\overline{\mathfrak B_{m,\xi}}=4c_M^{-r_*}\gamma_{m,\xi}$；
因此它正是静态首项
$\widehat c_M^{r_*}\widehat S_\xi\mathfrak B_{m,\xi}/4$
的约化乘 $p\kappa_\Delta$。
这个核对保留 $\gamma_m=c_M^{r_*}\Gamma_m$，不在不同 convention 间省去 c_M。

定义 $\mathcal A_s^0$：在 (1608.8)--(1608.9) 中只将
$$
\mathcal K_N\ \text{替成}\
\mathcal K_N^0=-\frac98+\frac14\mathsf H_{N+2}
+\frac34(\mathsf H_m-\mathsf H_h).
$$
定义完整静态剩余：
$$
\boxed{\begin{aligned}
\mathcal S_\xi^0={}&
\frac{\widehat c_M^{r_*}\widehat S_\xi}{4}\mathfrak B_{m,\xi}\\
&+p\gamma_{m,\xi}
\{\overline S_{\beta,\xi}(mr_*\mathsf H_m-\ell_m)
 +\overline S_{V,\xi}(\delta_C-\ell_m)\}\\
&+2p c_M^{-r_*}S_{2,\xi}^{\rm actual}
\left\{\gamma_{m,\xi}(\mathsf H_{m+2}-11/6)
-\frac{c_M^{r_*}}{m+3}\Gamma_{m+p+1,\xi}\right\}
\pmod{p^2}.
\end{aligned}}
\tag{1608.10}
$$
所有 actual F、literal lifts 和物理高 jets 维持原值。

按 (1608.7) 同样加权求和，记所得为 $\mathcal L_2^0$。
由于公因子是同一个 $\kappa_\Delta\in\mathbf F_p$，全部轨 trace 与它相容，故
$$
\boxed{\quad
\mathcal L_2^0(\Omega)
=\mathcal L_2(\Omega)-p\kappa_\Delta\mathcal L_0(T)
=(1-p\widehat\kappa_\Delta)\mathcal L_2(\Omega)
\pmod{p^2}.
\quad}
\tag{1608.11}
$$
最后任选同剩余的整 $\widehat\kappa_\Delta$；结果不依该选择。
这在整个实际 $\mathcal P/p^2\mathcal P$ 上成立，不仅对某一条 whole 向量。
它也表明显示公式给真正 W/p² 线性行，即使某个中间 Teich 系数提升不单独加法。
显式剩余 $\delta_C$ 中的 $q_p(3)$ 抵消；不据此宣称 actual F 或物理 jets 中的一切算术依赖均消失。

## 7. 在原整理想内归一，不扩大 regular 允许格

R1560 的同一整正则基中写完整实际 period 向量与原 Abel 向量
$$
v=xe_*+q_{\rm H}ye_*,\qquad
c_j=X_je_*+q_{\rm H}Y_je_*,
$$
$$
\mathcal R=\mathbb A^{\rm ev}/\operatorname{Ann}(q_{\rm H}),\quad
x_0=x\bmod\operatorname{Ann}(q_{\rm H}),\quad
I=(x_0,y),\quad z_j=yX_{j,0}-x_0Y_j.
\tag{1608.12}
$$
取 $\alpha=1-p\widehat\kappa_\Delta\in W^\times$。
仅为计算同一 period 行，令辅助向量 $v^0=\alpha v$；
(1608.11) 是该单位行归一的当前有限精度。它不声称几何点已换成另一个点。
原所有 $c_j$、$\Phi$、$\vartheta$ 和基保持不动。

整地有
$$
x_0^0=\alpha x_0,\qquad y^0=\alpha y,\qquad
I^0=I,\qquad z_j^0=\alpha z_j .
$$
因此在同一个 I 内，
$$
\boxed{\quad z_j^0-z_j=-p\widehat\kappa_\Delta z_j\in pI.\quad}
\tag{1608.13}
$$
这里没有使用 $I/pI\hookrightarrow\mathcal R/p\mathcal R$。
未饱和行参数 $\mu(r)=(ry,-rx_0)$ 同乘 $\alpha$，故其像 M 与
$M^{\rm sat}$ 都不变。全部 inactive 因子和原 $\mathcal R$ 的非半单结构保留。
R1560 的原末门因而仍准确为
$$
z_1\notin\sum_{j=2}^{n}Wz_j+pI.
\tag{1608.14}
$$

对任意 $\Omega,\Omega'\in\mathcal P$，线性性给
$$
\mathcal L_2^0(\Omega+p\Omega')-\mathcal L_2^0(\Omega)
=p\,\mathcal L_0(S(\bar\Omega'))\pmod{p^2}.
\tag{1608.15}
$$
所以即使给定 $\Omega$ 的首层为零，也不能任选 $\Omega'$ 清掉其 first-p regular 部分。
若两条提升都属于原饱和 whole-MW 格 $\mathcal M$，其同底差为 $p\mathcal M$，此时才有
$\mathcal L_0(S(\bar\Omega'))=0$。
允许的 regular 像仍是
$$
V_{\mathcal M}=S(\mathcal M/p\mathcal M)\subset V.
$$
这也明确区分“公共行归一”和“替某个 whole 向量改选提升”。

## 8. 实际有限 Hecke 输入给同一个总行

为在原格内使用 (1608.7)，取 R1560 的实际全局参考
$$
F_*=\widetilde T_e+p\widetilde{\mathcal R}_{\rm PP}(T_e),
\qquad
\exists!\ \Omega_*\in\mathcal P_+/p^2\mathcal P_+,\quad \nu(\Omega_*)=F_*.
$$
其存在先由真全局纯格付清，不由逐 SS 任取亚纯 lift 推出。
对 $a\in\mathbb A/p^2\mathbb A$，使用原有限生成
$N\le12p,\ (N,6p)=1$ 及同一物理 good-Hecke 核，置
$$
F_a=\Psi_*(a)=\sum_N a_N^{\rm H}\mathscr K_NF_*
=\nu(\iota(ae_*)).
\tag{1608.16}
$$
将 F_a 及其首中心代入 (1608.8)--(1608.10)，再作 (1608.7) 的完整求和，
得到一条有限 W/p² 行
$$
\Lambda^0(a)=\mathcal L_2^0(\iota(ae_*)).
\tag{1608.17}
$$
任何两种有限 Hecke 表达都给同一个值，因为 (1608.16) 属于原 actual
$\nu(\mathcal P/p^2\mathcal P)$；不要求任意 meromorphic 函数上的 Hecke 核具有额外关系。

whole-MW 仍只代
$$
a_{r,s}=-d_\zeta(q_{\rm H}^2r+q_{\rm H}s),
\qquad (r,s)\in M^{\rm sat},
$$
按 R1560.27 的真实整嵌入读取。
对这些实际输入，原整 period 的消失给 $\Lambda^0(a_{r,s})=0$。
不能先在 ambient $\mathcal R/p\mathcal R$ 解一条较大的残核再称其为
$M^{\rm sat}$，也不能从某一个 local summand 的单位推该受限全行非零。

本篇付清了原 fixed-P 的全源／全边／全部 normal 的模 p² 总读取及可合法消去的公共行。
它把最后的配对留在同一个 actual finite-Hecke 输入和同一个 $I/pI$ 内；
尚未证明 (1608.14)，也未把只读到 p² 的数据用来反推一个更深非饱和理想的全部原像。

## 来源与核验

- R1018 §6、R1196 §§3--4.1：原完整 divisor、section 1、树形 twister、相对 Picard 类及实际 pull--push。
- 原 fixed-P-next-p 札记 FP.2--11：必须先真实取 p 次幂，再在 $J^3=0$ 取二项 log、全类投影并除 p；字面 FP 多项式和原一次变形。
- R1442/R1446、R1597、R1602：原 CM 两接口、完整 actual VN、全部 Weil 运输、actual 静态两核与整参考求值。
- R1546/R1555、R1563/R1567、R1586/R1595：同一个纯格的全 normal、literal $H_0$、实际 old/top、两 critical、高源及完整截止。
- R1560：真正全局参考、有限 physical Hecke、同一 I／饱和行及 $V_{\mathcal M}$。
- R1030 §§1、3、R1195.1 与 §7：projective N 的精确 $2(p+1)$ 分母及全配对分支的原 pull--push；本篇 §4 另显写 raw scalar 层、e 个节点及同值证明，不能把裸 R1595 reader 先叫作已平均。
- O2 已回读 R1018 §6、R1196 §4.1、R1446.18--23，窄核 section 1／两个接口、原 quotient 树的 residue 零及一次 ram2/6；另核所有 local leading 的公共 $\kappa_\Delta$、(1608.1)、单位行归一在原 I 内的同余和 (1608.15)。其余基与 pairing 保持不动，未据此断全行非零。

全文纸证，没有新数值探针。


**root 独核。** 回读 R1018 §6、R1196 §§3–4.1、R1030 §§1、3、5 及 R1195.1、§7，核同一线丛的全部支持与完整 pull–push。R1595 的裸 residue 原本把 trace 留在式外；本篇 §4 已显式补 $1/(2e)$、$1/(6e)$ 的整求和，先用 $nSn^{-1}=\pm S$ 运输物理核、全 Weil 及六标记，再由每轨 $e$ 个节点消去整数 $e$；未把 $p+1$ 模 $p$ 后沿用至 $p^2$。常数项的零只从原 compact-type 商树的 residue 1-cycle 得到，再拉回，未称 full-level 图为树。逐式核 (1608.8–10) 的全部高源、literal lifts 和 $c_M$，公共 $\kappa_\Delta$ 确乘完整首层；单位行操作只缩放辅助 period，保持原 Abel 列、$I$、$M^{\rm sat}$ 及 $z_j\bmod pI$。原实际 $V_{\mathcal M}$、高 jets、inactive 与末列非包含均未取消。未执行数学程序。
