# R2017：一个次数严格小于原素数的普通类群层判定原负中央零

2026-12-07；Astra-serre-272e3495-20261206。

## 定理与原对象

沿 [R2016](R2016-all-depth-ordinary-class-groups-and-the-entire-original-seven-adic-selmer-group.md) 的同一个原负权四形式 $g_p=f_-\chi_{-p}$、自对偶七进格 $T_p$、$H_p=\operatorname{Sel}_{\rm BK}(\mathbf Q,T_p[1/7]/T_p)$，以及实际定向角色 $\rho_n$ 和普通类群块
$$
J_n=J_pR_{n-1},\qquad C_n=\operatorname{Hom}_{\Gamma_n}(\operatorname{Cl}(J_n),(\mathbf Z/7^n)(\rho_n)).
$$
这里 $p>37,\ p\equiv11\bmod12$，固定方向 $R_\infty$ 与 $p$ 无关；仍保留 R2014 的 $\gamma=3$ 实际标记。对每个固定 $0<\varepsilon<1/16$，令
$$
n(p)=\left\lceil(15/16+\varepsilon)\log_7p\right\rceil .
$$
则对全部充分大的 $p$，
$$
L(g_p,2)=0
\quad\Longleftrightarrow\quad
C_{n(p)}\text{ 有阶恰为 }7^{n(p)}\text{ 的元素},
\qquad [J_{n(p)}:\mathbf Q]<12p^{15/16+\varepsilon}.                 \tag{1}
$$
等价地，只须检查这一层有没有指定 $\Gamma_n$ 等变满映射到原 $\mathbf Z/7^n$ 角色。充分大常数只依赖固定归一化与 $\varepsilon$。该断言没有预定判别结果；它是有限的零性证书，而非全体非消失定理。

更精确地，令 $A_p$ 为 [R1916 (1916.16)](R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) 的同一个固定 Manin 整周期整数。存在与 $p$ 无关的整数 $b$，使所有 $A_p\ne0$ 的 $p$ 满足
$$
                 \operatorname{length}_{\mathbf Z_7}H_p=v_7(A_p)+b. \tag{2}
$$

## 1. 正根号主猜想确实适用于原角色

在 $K=\mathbf Q(\sqrt{-3})$ 上，用 Castella 的无穷型约定 $\mathrm N=(-1,-1)$。未扭算术 Hecke 角色 $\psi$ 的型为 $(-3,0)$，$\delta=\chi_{-p}|_{G_K}$，取
$$
                        \Phi_p=\psi^\tau\delta\,\mathrm N^{-2}.
$$
它的型为 $(2,-1)$，$\Phi_p^\tau=\Phi_p^{-1}\mathrm N^{-1}$，有限中央符号为 $\eta_K$，根号为 $+1$（R1916 (1916.20)）。实际导子只支撑在 $2,3,p$，故素于辅助七。选择另一 CM 线只同时共轭并交换两个七位；Shapiro 后为同一 $G_{\mathbf Q}$ 格，不能改变 R2016 用来定义 $J_n,C_n$ 的标记。

Castella [arXiv v3 的 Theorem 4.3.5](https://arxiv.org/pdf/2407.11891v3#page=18) 正好要求上述自对偶、正根号和导子素于七；它没有本论文别节的 Heegner 或 $\mathfrak d_K\parallel\mathfrak c$ 假设。证明脚注使用 Johnson–Leung–Kings 的等变两变量主猜想，故亦不加入 $7\nmid[K(\mathfrak c):K]$。对反圆分七进塔的离散 $v$-Selmer 对偶，定理给
$$
       \operatorname{char}_{\Lambda}X_v(\Phi_p)
                       =(\mathcal L_v(\Phi_p))\quad\text{于 }\Lambda^{\rm ur}. \tag{3}
$$
这里的反圆分证明塔与 (1) 的固定 $\langle\rho_h\rangle$ 类群方向不同。

## 2. 增广的精确整数控制

令 $D_p$ 是 $\Phi_p$ 的一维离散 CM 系数。Shapiro 识别原 $H_p$ 与其 $K$ 上 Bloch–Kato 群。在两个七位，剩余惯性为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$；这两条线及 Cartier 对偶均无局部不变量。故原高晶体有限条件分别为全一次上同调与零，而离散有限像也保持为全与零。特别全局 $H^0(K,D_p)$ 及严格控制中出现的七位 $H^0$ 都为零。七幂扩张不会消除这些非平凡的素于七角分量。

在 $2,3,p$ 的惯性仍有非平凡角分量，故 $D_p^I=0$；此结论已在 R2014–R2016 对真实高格逐处支付。其未歧群与 Tamagawa 因子均平凡。在其余好处，Frobenius 的非零纯权使 $F-1$ 在有理线可逆、在离散系数满，所以离散未歧群为零，也无 Tamagawa 修正。这里不假定整格上的 $F-1$ 是单位。

因此可直接使用同一论文 [Proposition 5.2.1](https://arxiv.org/pdf/2407.11891v3#page=23)，它的假设明确回指 Theorem 4.3.5。若 $H_p$ 有限，特征元 $F_v$ 在增广点非零，并满足
$$
 F_v(0)\sim_7
 \#H^0(K_v,D_p)^2\,
 \frac{\#H_p}{\#H^0(K,D_p)^2}
 \prod_{w\nmid7}c_w(D_p/K)=\#H_p .
$$
等式右端的每个修正因子已由上段实际局部条件消去。结合 (3)，得到无随 $p$ 误差的整数等式
$$
                \operatorname{length}_{\mathbf Z_7}H_p
                  =v_7(\mathcal L_v(\Phi_p)(0)).                    \tag{4}
$$
这一步引用的是完整控制公式，不能只从特征理想相等自行丢弃有限子模。当前 v3 的相应秩零 Tamagawa 定理编号为 5.2.2；[作者另版](https://web.math.ucsb.edu/~castella/Katz.pdf#page=28) 对应编号是 Proposition 5.4.1、Theorem 5.4.2，引用时须与版本匹配。

## 3. 插值确为原中央值，固定周期全部抵消

Theorem 2.2.1 的原式使用 $L_{\mathfrak c}(\xi,0)$，不是 $L(\xi^{-1},0)$。代入 $\xi=\Phi_p$，有
$$
 L_{\mathfrak c}(\Phi_p,0)=L(\psi^\tau\delta,2)
                         =L(f_-\chi_{-p},2).
$$
第一步中 $\mathfrak c$ 只取真实原始导子，被删除的 Euler 因子本来为一；第二步由 $\tau$ 置换每个有理素上方的 Hecke Euler 因子得到。插值公式是
$$
 \mathcal L_v(\Phi_p)(0)=
 \Omega_7^3\,\iota_7\!\left(
  \frac{\Gamma(2)}{\Omega^3}\frac{2\pi}{\sqrt3}
  (1-\Phi_p(v)^{-1}/7)(1-\Phi_p(\bar v))\,L(g_p,2)\right).             \tag{5}
$$
周期取自同一个固定普通 CM 曲线及固定微分。在指定嵌入下，
$v_7(\Phi_p(v))=-2,\ v_7(\Phi_p(\bar v))=1$：$\psi^\tau$ 两值的赋值为 $0,3$，$\mathrm N^{-2}$ 各减二，有限二次扭是单位。故 (5) 两个 Euler 修正均为七单位。

R1916 的原整数恰为
$$
 A_p=\frac{C_f p\tau_p}{(2\pi i)^2\Omega_M}L(g_p,2)\in\mathbf Z,
 \qquad \tau_p^2=-p,                                               \tag{6}
$$
其中 $C_f,\Omega_M$ 均固定。R1992 已证明同进程有中央非零的素数，固定其中一个 $p_0>37$，不需做数值寻找。对任意另一个非零值，将 (5) 与 $p_0$ 的同式相除，全部复及七进周期抵消。式 (6) 给
$$
 \frac{L(g_p,2)}{L(g_{p_0},2)}
       =\frac{A_p}{A_{p_0}}\frac{p_0\tau_{p_0}}{p\tau_p}.
$$
末因子在七处为单位。Kato Theorem 14.2(2) 的完整 CM 情形保证非零中央值时 $H_p$ 有限；于是由 (4) 得 (2)，其中
$b=\operatorname{length}H_{p_0}-v_7(A_{p_0})$。整个论证只比较固定周期的比值，不把单个复周期误称有理数。

## 4. 配对与亚凸界把全部层压到一层

若中央值非零，$H_p$ 有限，R2016 的完美交替 Flach 配对使每种基本因子成对。若 $C_n$ 含阶 $7^n$ 元素，则 $C_n\subset H_p[7^n]$，从而
$$
                         2n\le\operatorname{length}_{\mathbf Z_7}H_p.
$$
R1916 (1916.19)，即固定形式的 Blomer–Harcos 亚凸界及其同一模符号归一，给任意 $\eta>0$
$$
            |A_p|\ll_{f,\eta}p^{15/8+\eta}.
$$
当 $A_p\ne0$，$v_7(A_p)\le\log_7|A_p|$，所以
$$
                   2n\le(15/8+\eta)\log_7p+O_{f,\eta}(1).            \tag{7}
$$
选 $\eta<2\varepsilon$，对充分大 $p$，(7) 与 $n=n(p)$ 不相容。反向，若原中央值为零，R2016 已证明每层均有指定满阶普通类角色，特别在第 $n(p)$ 层。最后
$$
12\cdot7^{n(p)-1}<12p^{15/16+\varepsilon},
$$
得 (1) 的完整两向。次数界不是计算类群的运行时间界。

## 量词与来源

源稿为[单层七域](../notes/2026-12-06-a-single-sublinear-degree-field-decides-the-original-negative-central-value.md)，原提交2a266ce0bbd0b547e9035968393bf4804921ca04，版本与插值补注e91735eba2eae758da3dc5287d824cd522e4b87c。root亲读Castella当前v3的2.2.1、4.3.5完整假设及证明、5.2.1全部控制因子、5.2.2，并以该直接控制公式整理证明；R1916的原整数、根号、亚凸指数及R2016的全部层保持不变。

尚未消掉所有变化 $p$ 的该指定普通类块，也没有把原负支推广成全部原曲线。R1912的正Robert分支和全原输入覆盖仍须继续。
