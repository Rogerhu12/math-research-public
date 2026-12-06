# 原负标签零性由一个次数严格次线性的七进类域层决定

沿 [七全塔的原整比较](2026-12-06-an-all-depth-class-group-test-over-the-fixed-seven-adic-direction.md) 的 $\rho_n,J_n,C_n$ 及 $H=\operatorname{Sel}_{\rm BK}(\mathbf Q,V/T)$，固定原 $p\equiv11\bmod12$。令 $f=f_-$，$g=f\chi_{-p}$。对每个固定 $0<\varepsilon<1/16$，写
$$
 n(p)=\big\lceil(15/16+\varepsilon)\log_7p\big\rceil .
$$
则对充分大 $p$，
$$
 L(g,2)=0\quad\Longleftrightarrow\quad
 C_{n(p)}\text{含有阶 }7^{n(p)}\text{ 的元素},\qquad
 [J_{n(p)}:\mathbf Q]=12\cdot7^{n(p)-1}<12p^{15/16+\varepsilon}. \tag{1}
$$
若原整数 $A_p$ 如 [R1916 (1916.16)](../results/R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) 且 $A_p\ne0$，则存在一个只依赖固定归一化的整数 $b$，使
$$
                         \operatorname{length}_{\mathbf Z_7}H=v_7(A_p)+b. \tag{2}
$$
(1) 的域次数界独立于七处射类域的驯素数部分是否含七因子，无须先计算中央值。式 (1) 给出每个充分大 $p$ 的同一层零性判别；它不预断实际哪一种类群出现。

## 用根号正的反圆分主猜想

此节的 $\ell=7$ 是固定系数素数。用 Castella 的复无穷型约定，$\mathrm N$ 的型为 $(-1,-1)$。设 $\psi$ 为 $f_-$ 的未扭算术 Hecke 角色，型 $(-3,0)$，$\delta$ 为 $\chi_{-p}$ 向 $K$ 的基变换，置 $\Phi=\psi^\tau\delta\,\mathrm N^{-2}$，型 $(2,-1)$。与原 $G_{\mathbf Q}$ 模的关系是取 CM 一线，或取其共轭并同时交换 $v,\bar v$；诱导后为同一整格。全塔稿中 $x(2P)=\omega x(P)$ 所选的域与标记保持不动。下面允许用其共轭只是对同一 $G_{\mathbf Q}$ 群作 Shapiro 比较，两线不是两个独立判别。$\Phi^\tau=\Phi^{-1}\mathrm N^{-1}$，在 $\mathbf A_{\mathbf Q}^\times$ 上的有限中央符号为 $\eta_K$，因为 $f_-$ 的 nebentype 平凡且二次扭保持之。R1916 (1916.20) 给根号 $+1$。实际导子仅在 $2,3,p$ 分歧，故素于七。令 $K_\infty^-/K$ 为反圆分 $\mathbf Z_7$ 塔，$\Lambda=\mathbf Z_7[[\operatorname{Gal}(K_\infty^-/K)]]$。这条证明用的反圆分塔与 (1) 给域的 $\langle\rho_h\rangle$ 方向须区分。

使用 Castella《Tamagawa number conjecture for CM modular forms and Rankin–Selberg convolutions》作者稿 [§4.3.2, Theorem 4.3.5](https://arxiv.org/pdf/2407.11891#page=18)。该条对 $\psi^\tau\chi\mathrm N^{-r}$ 的正根号情形只要求本文已核的自对偶和导子素于系数素数；特别无需 $7\nmid[K(\mathfrak c):K]$。证明用 Johnson–Leung–Kings 的等变两变量结果，见该定理证明脚注。其结论是离散 $v$-Selmer 对偶 $X_v(\Phi)$ 为挠，且在 $\Lambda^{\rm ur}$ 中
$$
                 \operatorname{char}_\Lambda X_v(\Phi)
                           =(\mathcal L_v(\Phi)). \tag{3}
$$
$\mathcal L_v$ 是取 $\Phi$ 原始导子所得 Katz 元。我们不用该文另节的良对、Heegner 假设或对 $\mathfrak d_K\parallel\mathfrak c$ 的应用。

## 增广处的整长度

为免从特征理想直接丢掉有限误差，给 (3) 中该表示的整控制。用 $D$ 表示 Castella 的一维离散原系数 $W_{\psi^\tau\delta}(2)$，$U=\operatorname{Hom}(D,\mu_{7^\infty})$ 是其 Cartier 对偶紧格。$D$ 与真七进 CM 中央线一致，若相差复共轭则同时调换两七位。$v,\bar v$ 的有限条件分别是全和零：有理层由晶体权及 $H^0,H^2$ 消失给出，离散层由当地 $H^2(T_D)=0$ 使全的像仍为全，其中 $T_D$ 是 $D$ 对应的整格。具体两处剩余惯性为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$，它们及 Cartier 对偶均无不变量；反圆分的有限七幂层上仍是如此。在 $2,3,p$ 惯性内有阶素于七的非平凡角分量；所有七幂层的当地 $H^0,H^2$ 都为零，离七局部 Euler 特征给 $H^1$ 也为零。其他好处为未歧条件：惯性平凡，且在每个有限层上 Frobenius 的特征值仍有非零纯权，故离散层上的未歧群为零。

取 $S$ 为上述坏素、两个七位和无穷位，对紧格取互补局部条件，在 $v$ 取零，在 $\bar v$ 取全。其 Iwasawa 复形可写为
$$
 \mathcal C=\operatorname{Cone}\!\left(
 R\Gamma(G_{K,S},\,U\otimes\Lambda^\#)\longrightarrow
 R\Gamma(K_v,\,U\otimes\Lambda^\#)\right)[-1].
$$
$\Lambda^\#$ 是反向正则作用；$S$ 外的未歧条件已包括在 $G_{K,S}$ 内，其余 $S$ 中离七位不产生修正。此复形完美且派生基变换相容，见 [Nekovář《Selmer complexes》§§8.4–8.10，特别 Proposition 8.10.1](https://www.numdam.org/item/AST_2006__310__R1_0.pdf#page=198)；此处仅用了全局、当地常见复形的基变换及其锥。亦可直接核对 Castella [作者网页本 Proposition 5.4.1、Theorem 5.4.2](https://web.math.ucsb.edu/~castella/Katz.pdf#page=28)，即 [arXiv v3 的 Proposition 5.2.1、Theorem 5.2.2](https://arxiv.org/pdf/2407.11891v3#page=26)。两版的假设都回指 Theorem 4.3.5；作者网页本 (5.11)、(5.15)–(5.18) 列出基变换中的当地核与 Tamagawa 因子；在这里所有相关零阶群都因上述非平凡角分量而消失。有限层 Poitou–Tate 使它的二阶群为互补离散 Selmer 的 Pontryagin 对偶。用完整局部复形作零/全条件时可能出现的零阶局部项为零（严格一端的余惯性非平凡）。取逆极限或用 Iwasawa 对偶即得 $H^2(\mathcal C)=X_v(\Phi)$，至多取群环反演惯例，它固定增广。在增广特化同理有 $H^2(\mathcal C\otimes_\Lambda^{\mathbf L}\mathbf Z_7)=H^\vee$；这里亦用了上面的整有限条件和 Shapiro。

在闭点 $(7,\gamma-1)$ 上，全局 $H^0$ 及严格七位 $H^2$ 均为零，故锥的上同调仅在次数 $1,2$。其 Euler 特征为零，因为虚二次域的全局秩一剩余模取 $-1$，$K_v=\mathbf Q_7$ 的当地项也取 $-1$。完美性与极小自由模型于是给出一个真正的等阶方阵 $M$，使 $\mathcal C$ 由 $\Lambda^a\xrightarrow{M}\Lambda^a$ 表示。由 (3)，余核挠；在高度一离散估值环上取 Smith 标准形得 $(\det M)=\operatorname{char} X_v(\Phi)$。因此当 $H$ 有限时有无误差的等式
$$
       \operatorname{length}_{\mathbf Z_7}H=v_7(\det M(0))
                                      =v_7(\mathcal L_v(\Phi)(0)). \tag{4}
$$
这也解释了为什么本处不需对有限子模或余不变量另乘一个随 $p$ 的数。$\Lambda^{\rm ur}$ 上单位特化仍为单位。

## 原始插值与同一个模符号整数

Castella [§2.2, Theorem 2.2.1 及 Remark 2.2.3](https://arxiv.org/pdf/2407.11891#page=8) 对 $\Phi$ 的 $(2,-1)$ 型给
$$
 \mathcal L_v(\Phi)(0)=
   \Omega_7^3\ \iota_7\!\left(
        {\Gamma(2)\over\Omega^3}{2\pi\over\sqrt3}
        (1-\Phi(v)^{-1}/7)(1-\Phi(\bar v))L(g,2)\right). \tag{5}
$$
两个周期始终取同一个固定普通 CM 椭圆曲线及其微分。原定理的 L 因子写作 $L_{\mathfrak c}(\xi,0)$，第一 Euler 因子才取 $\xi(v)^{-1}$。这里 $\xi=\Phi=\psi^\tau\delta\,\mathrm N^{-2}$，故 $L(\Phi,0)=L(\psi^\tau\delta,2)=L(\psi\delta,2)=L(g,2)$；中间等式逐个交换共轭素理想，利用 $\delta^\tau=\delta$。原文 Proposition 2.3.1 的 (2.1) 也采用同一规范。括号中为插值定理的代数量。模的完整素因子都是 $\Phi$ 本身的分歧素，所删 Euler 本来为一。在 $v$ 的嵌入下 $v_7(\Phi(v))=-2,\ v_7(\Phi(\bar v))=1$：在 $\psi^\tau$ 上分别是 $0,3$（七处分裂并以共轭 CM 素元的立方计），$\mathrm N^{-2}$ 各减二，有限扭为单位。故两个括号因子都是七单位。特别是插值中的 $7$ 不产生随 $p$ 的修正。

选择任何一个已知中央非零的同进程素数 $p_0$（R1992 的半密度已保证存在）。将 (5) 与 $p_0$ 的同式相除后，全部复与七进周期抵消。由 R1916 (1916.16) 的固定 Manin 整周期及其整对称平方多项式，
$$
 A_p={C_f p\tau_p\over(2\pi i)^2\Omega_M}L(g,2)\in\mathbf Z,\qquad
 \tau_p^2=-p.
$$
因此 $L(g,2)/L(g_{p_0},2)=(A_p/A_{p_0})\,p_0\tau_{p_0}/(p\tau_p)$；有理素 $p,p_0$ 及两个 Gauss 和全是七单位。对 $A_p\ne0$，由 Kato Theorem 14.2 和 (4) 得 (2)，其中 $b=\operatorname{length}H_{p_0}-v_7(A_{p_0})$。归一化只需作这一遍固定比较；不需要将某个单独的复周期视为有理数。

## 单层判别

若 $L(g,2)\ne0$，则 $H$ 有限并带完美交替 Flach 配对。$C_n$ 的满阶元素在 $H$ 里给阶 $7^n$；基本因子成对，故 $2n\le\operatorname{length}H$。R1916 (1916.19) 的 Blomer–Harcos 界给每一 $\eta>0$ 有 $|A_p|\ll_{f,\eta}p^{15/8+\eta}$，于是
$$
                2n\le(15/8+\eta)\log_7p+O_{f,\eta}(1).
$$
取 $\eta<2\varepsilon$，这与 $n=n(p)$ 对充分大 $p$ 矛盾。反向，原高中央零则全塔定理已证明每一层都有等变满阶角色。代入 $[J_n:\mathbf Q]=12\cdot 7^{n-1}$ 即得 (1)。这个次数界是域次数，不是计算普通类群的运行时间界；它保留原浅析取的全部先行假设和另一正标签。