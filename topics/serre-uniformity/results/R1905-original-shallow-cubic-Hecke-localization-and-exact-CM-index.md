# R1905　原浅三次剩余 Hecke 极大理想的全部系数本位与实际 CM 指数

日期：2026-12-05。保 [R1857](R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md)、[R1897](R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md)、[R1904](R1904-original-unweighted-CM-Hecke-order-and-unsaturated-Mordell-Weil-quotients.md) 的充分大 $p\equiv11\pmod{12}$、非极大浅三次、同一真实有理 $X=x(w_*)$、同一非 CM 一次重数非挠商 $q_C$、$\beta$ 与 $F_0$。本条确定一个指定 Hecke 极大理想下的整个实际有限商；不给其它极大理想或整个全局指数的上界。

令 $A\subset F_0$ 为所有 $(N,6p)=1$、$N\equiv1\pmod3$ 的原 canonical even good 对应在此块上的标量 $c_N$ 生成的 $\mathbf Z$ 序，含一。R1036、R1224 给 split-good 标量生成整个 $F_0$；特征值整，故 $A$ 满秩且有限自由。

沿 R1904，记原四个实际格为 $G_{\rm im}^0,G_{\rm CM}^0,H_{\rm im},H_{\rm CM}$。它们都是 $A$ 模：even good 对应保持有理 CM 除子，基点修正 $T_Nc_0-\deg(T_N)c_0$ 为 deck 不变，在 $q_C$ 的无挠像中被杀；原有理像则由 $q_CT_N=c_Nq_C$ 保持。端环与这些标量在 $F_0$ 中交换。

设 $\bar\chi:A\to\overline{\mathbf F}_p$ 为 R1857 原 CM 剩余 even 角，$\mathfrak m=\ker\bar\chi$。R1687 (5)–(8) 的同一 Teich 恒等式模 $p$ 给
$$
\bar\chi(c_N)=N^{-(m+1)}a_N(g_3)\pmod p\in\mathbf F_p,\qquad
m=(p-1)/2,\quad g_3=\eta(3z)^8 .
\tag{1}
$$
固定权四 ideal-theta 系数为整数，所以 $A/\mathfrak m=\mathbf F_p$。这里只用 even good $N$；不删 inert-return 相位后再推广到 odd 算子。

记 $\widehat A_{\mathfrak m}$ 为 $A\otimes\mathbf Z_p$ 的该完备直因子，$F=\operatorname{Frac}(W)$。必要时可有限未分歧扩大原 $W$；下文整同构与 Smith 指数不因这一步改变。

## 1. 同一剩余角上的所有系数共轭具有原类型

取任意 $\sigma:F_0\hookrightarrow\overline{\mathbf Q}_p$，在 $A$ 上约化为 $\bar\chi$。R1011 §§2–5、R1036 §§5–6、R1224 §§2–4 用同一 canonical 权二 $\pi$ 及其 $\eta_{-3}$ 扭曲构造原 $C$。$F_0$ 是 $F_\pi$ 中由 split-good 生成的中心。将 $\sigma$ 延到 $F_\pi$，得同一新形式的系数共轭 $f^\sigma$；换 paired 代表只添 $\eta_{-3}$。

这里的二维 $\rho_\sigma$ 是 canonical $f^\sigma$ 的标准 Deligne 表示。构造 $C$ 时的三次 $\kappa_4$ 扭只用于识别该来源，不再乘到这份二维表示上。它非 CM、中央角色平凡、行列式圆分、HT 权为 $\{0,1\}$，使用 R1705 §§1–2 的同一正向规范。

在 $K_0=\mathbf Q(\sqrt{-3})$ 分裂的 $\ell\nmid6p$ 上，剩余迹由 (1) 与 $\operatorname{Ind}_{K_0}^{\mathbf Q}\bar\Psi_m$ 相同。$K_0$ 的一次素理想 Frobenius 在每个有限商的共轭类中稠密：剩余次数二素理想的密度为零，而 Chebotarev 各类密度为正。因此
$$
(\bar\rho_\sigma|_{G_{K_0}})^{\rm ss}
=\bar\Psi_m\oplus\bar\Psi_m^c .
$$
也可用迹与平方迹在 $p>2$ 下同时比较特征多项式。

$K_0$ 在 $p$ 未分歧二次，$I_p\subset G_{K_0}$。R1705 给实际两个惯性角
$$
\omega_2^h,\quad\omega_2^{ph},\qquad
h=1+(p-1)m,\quad h\equiv3\pmod{p+1}.
\tag{2}
$$
两角不同且被 Frobenius 交换。即便起初只知 $G_{K_0}$ 半单化，$\bar\rho_\sigma|_{G_{\mathbf Q_p}}$ 也绝对不可约：任一稳定直线的惯性角必须是上述一个且须被 Frobenius 固定，矛盾。有限野 $p$ 群的不变量非零，且正规性使其为全局部群稳定子空间，故野惯性平凡，局部 End 仅标量。

原 $\pi_p$ 是深度零超尖点 $V_m$。系数共轭后 type 参数为
$$
M_t=(p-1)t,\qquad
t\equiv u m\pmod{p+1},\quad u\in(\mathbf Z/(p+1))^\times,
$$
参数容许取负。这是 R1218 的 $E_0=\mathbf Q(\zeta_{p+1})^+$ 有限 character 投影的真系数共轭。$m$ 为奇数且 $\gcd(m,p+1)=1$，所以所有 $t$ 均奇。潜在 BT 的真实 Weil type 是
$$
\widetilde\omega_2^{M_t}\oplus\widetilde\omega_2^{pM_t}.
$$
$\eta_{-3}$ 在 $p$ 未分歧，不改此 type。

[Savitt 修订原文 Theorem 1.4(2)–(3)，亦 Theorem 6.23(2)–(3)](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf) 对这个不可约剩余局部表示给出准确必要条件：$h$ 或 $ph$ 等于 $M_t+1$ 或 $M_t+p$，模 $p^2-1$ 理解。因
$$
ph\equiv p-(p-1)m\pmod{p^2-1},
$$
逐项除去 $p-1$ 得
$$
t\equiv m,\ m-1,\ 1-m,\ -m\pmod{p+1}.
$$
中间两值为偶，故
$$
\boxed{t=\pm m,\qquad V_t=V_m.}
\tag{3}
$$
这里比较完整惯性指数，没有以射影惯性阶代替。

## 2. 所有这些泛特征都回到原整较小 deck

固定 R1218 的系数槽 $e_\iota$，不随 $\sigma$ 移动。先延拓 $\sigma$ 到 canonical 系数域，再用 (3) 的真实 $V_{\pm m}=V_m$，才回到该固定槽。

原 $2,3,H_6$、new 及 $N_p$ 固定方向条件被系数共轭保持，后者在 $V_m$ 一维。R1036 (18)–(21) 给两端 $H_6$ 各一次、$\pi^\sigma$ 及其 $\eta_{-3}$ 扭都在同一原谱。三次扭保持该谱与维数。R1218 的 Serre tensor、实际 image 及指定槽在特征零因此包含每个 $\sigma$ 对应的非 CM Hecke 线。$e_{V_m}e_{N_p}$ 在该线为一，原 new projector $1-N_\delta/3$ 在对应 paired new 空间为一。R1224 (8)–(10) 的固定槽恢复同一份 $J$，没有增加 MW 复制。以上不需要任何简单商 Néron 格饱和。

具体在真实完整 $\Lambda\otimes F$ 中取相应全 good 特征 $\phi$。R1268 给 $\ker Q_{\mathcal H}$ 恰为原 CM 线；故此非 CM 特征的 $q=Q_{\mathcal H}$ 值非零。Deck 交换 $\phi$ 与 $\phi\otimes\eta_{-3}$；两者不相同，否则所有 odd 值、包括 $q$ 均为零。因此向两个 deck 的投影都非零，特别在真实
$$
Y=q\mathcal R e
$$
中有该 even 特征。所有 even good 值仍为 $\sigma(c_N)$；奇算子在扭曲两臂变号，没有被当作全局有理作用。R1224、R1877 在 paired 平面上识别的正是同一 $F_0$ 标量。

令
$$
S=W\otimes_{\mathbf Z_p}\widehat A_{\mathfrak m}.
$$
这是有限自由 $W$ 模，且为局部环：$\widehat A_{\mathfrak m}/p$ 的根基幂零、余域 $\mathbf F_p$；未分歧扩标量后余域为 $k=W/p$，根基仍幂零。固定 $W\hookrightarrow\overline{\mathbf Q}_p$，$S[1/p]$ 的全部几何特征正是上节所有位于 $\mathfrak m$ 的 $\sigma$，包含扩标量后的每个分支；并非只取已活跃的一条 $\psi$。

将 $\mathcal R$ 内真实 even 矩阵同时在这些特征上取值，得到良定义 $W$ 代数映射
$$
\mathcal R\longrightarrow S .
$$
确实，任一矩阵关系在 $Y$ 上为零，故在所有上述泛特征上为零；$S[1/p]$ 可分，关系在其中为零，$S$ 无挠使其整地为零。另一方面 $S$ 由全部真实 $c_N$ 及 $W$ 整生成：$A$ 是这些元素生成的有限整序，完备化和取直因子不改变有限整基的张成。故该映射满。

目标的剩余特征在每个生成元上恰为原 $\bar\chi$，所以映射通过源的同一完整局部因子 $B_\chi$；没有从其它源直因子取值。R1857 的真实浅三次为
$$
B_\chi=W+\pi^2\mathcal O_K,\qquad B_\chi[1/p]=K
$$
且 $K/F$ 全分歧三次。已证的满射 $B_\chi\to S$ 在泛纤维是一个域到非零代数的满射，因而同构；整核为 $W$ 挠，而 $B_\chi$ 无挠。因此
$$
\boxed{\ W\otimes_{\mathbf Z_p}\widehat A_{\mathfrak m}
       \xrightarrow{\ \sim\ }B_\chi.\ }
\tag{4}
$$
在指定 $\psi$ 下，这是原特征值的同一嵌入，没有整插值或新幂等元假设。

由此，$F_0$ 在 $\mathfrak m$ 上只有一个 $p$ 本位，完成为 $\mathbf Q_p$ 的全分歧三次域且剩余域为 $\mathbf F_p$。多个本位会在泛纤维给多个因子；若剩余次数大于一，再有限未分歧扩大 $W$ 以分裂余域也会给多个因子，均与 $K/F$ 全分歧三次在未分歧基变换后仍为域矛盾。

## 3. 真实有限商的整个 m 部

对上述任一实际满秩 $A$ 格 $G\subset F_0\beta$，置
$$
G_{\mathfrak m}=\widehat A_{\mathfrak m}\otimes_A G .
$$
这就是 $G\otimes\mathbf Z_p$ 的该直因子。映射
$$
W\otimes_{\mathbf Z_p}G_{\mathfrak m}\longrightarrow K,\qquad
w\otimes P\longmapsto w\psi(P/\beta)
$$
整地单射，其像恰为 R1904 的 $L(G)$。因为泛纤维是 (4) 的同一个域同构，源格无 $W$ 挠；其余幂等元在 $\psi$ 下取零。没有再用 $\mathcal O_K$ 张成。取两格之商及平坦性，原有限商的整个 $\mathfrak m$ 部在 $W$ 扩标量后恰等于 R1904 的格商，而非仅满射到它。

$W/\mathbf Z_p$ 未分歧，有限 $\mathbf Z_p$ 模的每个 Smith 指数逐项保持。令 $s=v_\pi(z)-2$，则原无权商
$$
M=(G_{\rm im}^0/G_{\rm CM}^0)_{\mathfrak m}
$$
准确为：

| $s$ | 原实际 $M$ |
|---|---|
| $0$ | $0$ 或 $\mathbf Z/p$ |
| $1$ | $(\mathbf Z/p)^2$ |
| $2$ | $\mathbf Z/p^2$ 或 $\mathbf Z/p^2\oplus\mathbf Z/p$ |

$s=2$ 时原指定 $[P_X]_{\mathfrak m}$ 的阶准确为 $p^2$，因为在同一域中的 $p\lambda$ 估值为一，尚不在 $B_\chi$，而 $p^2\lambda\in B_\chi$。

对有端环的 $(H_{\rm im}/H_{\rm CM})_{\mathfrak m}$，若 R1904 的 $D\subset B_\chi$，仍为同一表；否则准确为 $(\mathbf Z/p)^s$。其它 Hecke 极大理想的实际商仍可非零。这里得到的局部完整上界没有排除原 $X$，也不能写成整个 $p$ 部分或所有异常曲线的统一上界。

## 核验入口

本条的全系数共轭来源逐项使用 [R1011](R1011-original-nonCM-half-rank-quotient-and-rational-CM-jet-transversality.md) §§2–5、[R1036](R1036-original-integral-alternating-test-and-complete-MW-annihilation.md) §§5–6、[R1224](R1224-original-pure-model-complete-MW-annihilation.md) §§2–4；剩余与真正潜在 BT 类型使用 [R1705](R1705-original-weight-two-CM-congruence-and-deep-Hurwitz-vanishing.md) §§1–2，[R1687](R1687-original-CM-first-p-coefficients-and-global-high-weight-reference.md) (2)–(8)。整正则模是 [R1268](R1268-original-integral-Hecke-regular-module-and-period-ideal-saturation.md) (11)、(17)–(19) 的实际较小 deck，不是周期理想的自由性。

root 已核 Savitt 原修订 Theorem 1.4 的两种不可约惯性指数，并回读上述 canonical 来源及浅三次范围；独立审计另外核固定系数槽、所有泛特征、整满射、无挠核与实际格商。全文纸证，无数学程序。
