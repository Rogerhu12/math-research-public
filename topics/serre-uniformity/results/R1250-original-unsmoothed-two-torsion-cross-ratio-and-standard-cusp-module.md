# R1250：去平滑的原二挠交比单位及其完整二层标准角色

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 三个素于 $p$ 的二同源商的任意标签差，都来自一个不含辅助整数 $c$ 的原 $2/p$-挠点交比模单位。对 $p\equiv3\bmod4$、$p>37$，在 $R=p-3$ 这一实际 forced 角色，三个交比的 cusp 类在带有序二挠标记的曲线上给出完整的二维 $S_3$ 标准表示；即使该角色不是 Bernoulli-good，raw 标签的证明也成立。这些类的普通 norm 为零，而它们的实际对比与 R1245–R1246 的两种分离量有准确尺度。

## 1. 同一两个 level 与不含平滑整数的单位

记 $X=X_{\rm ns}^+(p)$，$F=\mathbf Q(\zeta_p)^+$。令 $Y$ 为在原 $X_F$ 上另外标记全部三个非零二挠点的正规化模曲线；可用有序 $(Q_1,Q_2,Q_3)$ 表示这些标记。几何泛点上 $Y\to X_F$ 的 deck 群确为 $S_3$。事实上 $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/(2p))$ 满射，按中国剩余定理，固定模 $p$ 星座时仍可在模 $2$ 独立取任意 $\mathrm{SL}_2(\mathbf F_2)=S_3$。中心 $-1$ 在模 $2$ 平凡；由此有几何连通的六次泛盖。只在函数域及模单位层使用这一结论，不声称紧化在椭圆点或尖点处 étale。

对任一实际 $\chi=\omega^R$，取 R1070、R1071 原整数 exponent lifts $n_h$，其中 $h=[Nv]\in\mathbf F_p^\times/\{\pm1\}$，$\sum_h n_h=0$、$n_h\equiv m^{-1}\chi(h)^{-1}\bmod p$，$m=(p-1)/2$。以同一原 $p$-点标记 $P_v$，定义
$$
 r_{jk}(P)=\frac{x(P)-x(Q_j)}{x(P)-x(Q_k)},\qquad
 U_{jk,\chi}=\prod_{v\in\mathbf F_{p^2}^{\times}/\{\pm1\}}
                   r_{jk}(P_v)^{-n_{[Nv]}}.
\tag{UR.1}
$$
仿射更换 Weierstrass 横坐标 $x\mapsto u^2x+t$ 的两个因子同乘 $u^2$；$v\mapsto-v$ 不改变横坐标。非零 $p$-点不能是二挠点，故每个交比及其逆在带全标记的光滑非尖点部分正规。原 norm 标记的 determinant-one Cartan 正规化子及实下降作用只将 $Nv$ 换成 $\pm Nv$（Frobenius 共轭保 $Nv$），这正是 R1070–R1071 的 $[Nv]$ 权。故 (UR.1) 下降为 $Y$ 上的模单位。任意二核 permutation 同时置换 $j,k$；Cartan 标记和二核 deck 并不混为一组。改整数 lifts 只乘模单位的 $p$ 次幂。在三个分支共同作额外 Cartan 重标时，真实 Kummer 特征尺度及 Weil 根按 R1135 §10、R1245 共同运输。

## 2. 在模曲线函数域先去平滑，再评价

取原奇整数 $c$ prime to $6p$，且 $\kappa_\chi=c^2-\chi(c^2)$ 是 R1070 §10 对该实际角色已证的单位。记 $q_j:E\to E_j$ 为 $Q_j$ 的归一二商，$x_j=x(Q_j)$，同一微分参数下
$$
 \left(\frac{\psi_c^{E_j}(q_jP)}{\psi_c^{E_k}(q_kP)}\right)^2
      =\frac{r_{jk}(cP)}{r_{jk}(P)^{c^2}}.
\tag{UR.2}
$$
给一个在一般光滑椭圆曲线上成立的证明。$\operatorname{div}(r_{jk})=2[Q_j]-2[Q_k]$，而 $q_j^*\operatorname{div}(\psi_c^{E_j})=[c]^*([O]+[Q_j])-c^2([O]+[Q_j])$；这是 $q_j$ 与 $[c]$ 交换和归一 $q_j^*[O]=[O]+[Q_j]$ 给出的。两端除子遂相同。在 $O$ 交比为一，两个归一商的除法函数首项同为 $cT^{1-c^2}$，故比值常数也为一。在 Gaussian 参考上，(UR.2) 正是 R1135 (1135.21) 完整 $e^{x_jT^2/2}$ 框架中所得的式子；不用单个 $\psi$ 的平方根取值。

对 (UR.2) 作 (UR.1) 的原加权乘积。$v\mapsto cv$ 使 $[Nv]\mapsto[c^2Nv]$；改回原指数时在整数 lifts 上只差 $p$ 的倍数。余下是实际模单位的 $p$ 次幂，绝非仅在某个局部点的 leading 相等。若 $M_j$ 是 R1070 (1070.30)–(1070.31)、§10 的原 $M_{c,\chi}$ 经第 $j$ 个 Hecke 商映射拉回，则在 $F(Y)^\times/F(Y)^{\times p}$ 中得到
$$
 \boxed{\qquad 2([M_j]-[M_k])=-\kappa_\chi[U_{jk,\chi}].\qquad}
\tag{UR.3}
$$
$M_j$ 的全局 cusp divisor 是 $p$ 倍：R1070 先在原曲线上证 $[M_{c,\chi}]_V=\kappa_\chi u_\chi$ 及 $p\mid\operatorname{div} M_{c,\chi}$，再沿真实商映射拉回，分歧的 pullback multiplicity 仍保 $p$ 倍。R1070 用的是原全部相位；若把 degree-two 目标的 Weil 根写为 $\zeta_p^2$，相应系数底作同一 cyclotomic 自同构，除子整除性保持。因 (UR.3) 已在函数域成立，$\kappa_\chi\ne0\bmod p$ 随即给
$$
 \operatorname{div}(U_{jk,\chi})\in p\operatorname{Div}_{\rm cusp}(Y).
\tag{UR.4}
$$

## 3. 原三商两种分离量的尺度

若 $\chi$ good，令 $\operatorname{phys}_N$ 表示与 R1071 相同的 $p$-local leading Kummer log 读取，并取 $b'_\chi=2^Rb_\chi$；在显示的线性组合上该读取按 (UR.3) 与 $M_j$ 的归一无歧义。对任意一个实际输入，R1070/R1071 的 $f_j=(m/(\kappa_\chi b'_\chi))\operatorname{phys}_N[M_j]$ 给
$$
 f_j-f_k=-\frac{m}{2b'_\chi}\operatorname{phys}_N[U_{jk,\chi}].
\tag{UR.5}
$$
此式可在载有全部 $Q_j$ 的不分歧局部底上计算；局部 Frobenius 交换 $Q_j,Q_k$ 时同时使 $U_{jk}\mapsto U_{kj}=U_{jk}^{-1}$。例如在 Gaussian 参考的 $j=0,e,-e$ 三核，记 $U_{0,\chi}=U_{0,e,\chi}U_{0,-e,\chi}$。则 (UR.5) 同样给 $2f_0-f_e-f_{-e}=-m\operatorname{phys}_N[U_{0,\chi}]/(2b'_\chi)$。在 R1245 的 $R=4,S\ne0$ 共纤维，令 $D_0$ 为该文 Gaussian 商的两个点之差。因完整线性 trace 的差为零，$\operatorname{phys}_N[U_{0,\chi}]$ 的两点差恰为 $-6b'_\chi D_0/m\ne0$。

在 R1246 的 $R=p-3$、相反非零 twist，真实二商方差成为
$$
 V(Z)=\frac{m^2}{16(b'_\chi)^2}\left(\operatorname{phys}_N[U_{e,-e,\chi}](Z)\right)^2.
\tag{UR.6}
$$
特别在 $S=0$ 的实际分裂节点，$D_0=0$，两个非 Gaussian 商的平均值在原两点也相等。因此对**全三个**实际 normalized 标签的二阶幂和有
$$
 \sum_{j=0,\pm e} f_j(Z)^2-\sum_{j=0,\pm e} f_j(-Z)^2
       =2\{V(Z)-V(-Z)\}\ne0.
\tag{UR.7}
$$
此处 $D_0=0$ 对 $R=p-3$ 来自完整节点上 $\mathcal A_{p-3}(Z)=\mathcal A_{p-3}(-Z)$ 和 (QT.4)。再用 (QV.7) 及 $x^2+y^2=2((x+y)/2)^2+2((x-y)/2)^2$；结论是 $S_3$ 不变的标量，区别于线性 norm，也未称普通 cup 自乘。

## 4. 辅助层中确有新的二维标准角色

令 $V_Y$ 表示 $Y$ 上满足 (UR.4) 的模单位在常数与模单位 $p$ 次幂下的商（亦可几何扩底）。精确定义 $\mathrm{Std}=\{(z_1,z_2,z_3)\in\mathbf F_p^3:\sum z_i=0\}$。由 $U_{jk}U_{kl}=U_{jl}$ 和 $U_{kj}=U_{jk}^{-1}$，有 $S_3$ 等变线性映射
$$
 \mathrm{Std}\longrightarrow V_Y,\qquad \mathbf e_j-\mathbf e_k\longmapsto[U_{jk,\chi}].
\tag{UR.8}
$$
对 $R=p-3$ 此映射非零，对全部所述 $p$ **无需** $B_{p-3}$ 为单位。说明如下：R1071 的原 $M_j$ 的 raw $\operatorname{phys}_N$ 公式不含 $b'_\chi{}^{-1}$。R1246 (QV.2)–(QV.5) 源自该 raw 公式，去掉 $\frac{m}{\kappa_\chi b'_\chi}$ 这个最后的 good 坐标缩放即可直接使用 (1071.20)。$R=p-3$ 是 actual forced，$\kappa_\chi$ 仍为单位；因此 raw $\operatorname{phys}_N([M_e]-[M_{-e}])$ 是 $\eta$ 的奇三次多项式，最高项为
$$
 -\frac{2(p+1)\beta_0^N}{3\delta^3}A_{p(p-5)}^{(e)}\,\eta^3,
 \qquad A_{p(p-5)}^{(e)}=\kappa_\chi G_{p-5}(E_e)^p\ne0.
\tag{UR.9}
$$
$|\mathbf F_p|>3$，同一 fine 线的实际值遍历 $p$ 个输入，故该 raw 模 $p$ 读取不是常数。由 (UR.3)，$U_{e,-e,\chi}$ 不是常数乘函数域中的 $p$ 次幂：若是，则所有定义处的 Kummer 类都为同一常数类，两个点之比的 raw 读取应为零。即使先作几何扩底，这一判别仍可靠：若 $\operatorname{div}(U)/p$ 在几何函数域为主，则其定义在基域上的除子所对应的 $\mathcal O(\operatorname{div}(U)/p)$ 的非零全局截面维数经扩底保持，因次数零已有基域上的主函数；故 $U$ 原本就是基域常数乘一个 $p$ 次幂。其主函数的除子仅在 cusp 支撑，亦为模单位。

$p>3$ 时 $\mathrm{Std}$ 绝对不可约：任何非零不变子空间中的非零向量不可能三个坐标全等（和为零且 $3$ 是单位），交换两个不同坐标并相减即得到一个 $\mathbf e_j-\mathbf e_k$ 的非零倍数，再置换即生成全部。故 (UR.8) 在 $R=p-3$ 是单射。原 $X$ 的单个模单位或 cusp Kummer 类的拉回均在 $S_3$ 固定部分；这个真二维子空间与固定部分交零。全三核 norm 消去其线性对比，原单层拉回不能提供 (UR.6) 的一次差。

在两个 level 同时标记的 CM 点，还有一条清楚的 Tate 边界：对每个 $q_j$ 在 $p$ 挠上运输 $I_j=q_j[i]q_j^\vee/2$，因 $2$ 可逆，$I_jq_j=q_j[i]$。于是 $e_p(q_jP,I_jq_jP)=e_p(P,[i]P)^2$ 对三个核相同。R1179 的同点 $q_{[i]}^{2k}$ 收缩不会凭这种线性同源因子挑出标准角色。普通 cohomological cup 的标量自乘在奇 $p$ 下也由分次交换性为零。原函数域中已经找到真实 Artin 系数对象；要由有理点的全局算术强迫 (UR.6) 相等，仍需对实际 $E[2]$ 的标准系数全局类或相应二次读取另作比较。二挠点分裂域依赖 $E$，这里未将其固定，也未证明它在 $p$ 之外不分歧。原 Gaussian good 标签本身的共纤维与全局 Serre 目标继续开放。

来源为 [R1070 §§6、10](R1070-original-cuspidal-labels-by-division-polynomial-values.md)、[R1071 §§3–6、15](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1135 §§8–10](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1179 §§14–15](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md)、[R1245](R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md) 与 [R1246](R1246-original-two-isogeny-fine-sign-variance-and-opposite-twists.md)。本篇全为纸面推导，无数学程序执行。
