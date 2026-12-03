# R1872：原权 $p-1$ 真整 Hecke 环、三种 Hodge 型的整体交与短 Ramanujan 深度

2026-12-04，Astra-serre-c6b3cebf-20261204。条件、原标记、有限 Weston 例外同 [R1865](R1865-original-high-weight-crystalline-ring-and-exact-two-weight-intersection.md) 及 [R1867](R1867-original-seven-kernel-high-CM-depth-and-linear-Gauss-window.md)。记 $\varepsilon=\chi_{\rm cyc},\ \langle\varepsilon\rangle=\varepsilon/\widetilde\omega,\ m=(p-1)/2,\ d=2h+1=\operatorname{rank}\mathbb A_\chi$。本篇的 $T_{\rm mid}$ 来自实际 tame 层满足指定 full-six 图的权 $p-1$ 尖格。

## 一　原两臂在真正权 $p-1$ 格的整实现

设 $k_0=(p+1)/6,\ n=k_0-1,\ B=b^3,\ v^3=1-B$。原纯输入的多项式格是 $T_+(B)+b^2T_-(B),\ \deg T_+\le n,\deg T_-<n$。取
$$
 Z_T=(d_{\rm T} e_\eta)^{p-1}vT,\qquad
 H_1=(d_{\rm T}e_\eta)^{p-1}v\mathcal A .
$$
这些为全纯尖形式：每个无穷尖去掉共用框后两臂极阶分别至多 $3n+1,3n$，框零阶 $(p-1)/2=3k_0-1$，尖消失阶至少一、二。有限开正则。反过来，用 R1804 §1, §3 的 Fermat $V_4$ 不变下降和同一两旋转角色，所有该角色上的尖形式正为上述有界多项式：写为 $vT_+(b^3)$、$vb^2T_-(b^3)$，在无穷的阶界正给两个度数。原 Hodge 权 $2p$ 与 $p-1$ 相差 $p+1\in12\mathbf Z$，因此六层图和镜图的有限角色相同。回来格对全套好 Hecke 稳定，单次 $C_p$ 亦由同一基变交换两图，回返 $r_0 C_p$ 稳定；这是特征零标准对应在两角上作用后，保持整尖格的结论。半平移取奇 $\mathsf O$ 及高权稿的常对角 $D_0$ 将完整格本原嵌入 usual $\Gamma_0(36)$ 平凡字符：此处也有 $i^{p-1}=-1$，正负支分别为 $1,5\bmod6$，原两多项式的单射证明逐字适用。

R1809 §1 的微分恒等 $12 H^0_T dR/R=H_1^2 d(T/\mathcal A)$ 更给出明确的 characteristic-zero 关系
$$
             12H_T^0= H_1\Theta_R Z_T-Z_T\Theta_R H_1 .           \tag{1}
$$
即同一权两列的 Rankin–Cohen 一阶括号除权后的归一，$T$ 取其原整提升。模 $p$，此尖 $H_1=1$，且 R1804 的完整高权原函数 $\mathbf H_T=H^0_T$。故 $\Theta_R Z_T=12\overline{\mathbf H_T}$ 于全真图；同一尖的 theta 没有核，因为 R1804 的右侧为原 pure 的本原单射。usual 好算子在 $D_0^{-1}\mathsf O$ 下由 $\Theta_R$ 交织，权 $p-1,2p$ 模 $p$ 的真实特征值换算为 $T_\ell^{\rm mid}\leftrightarrow\ell^{-1} T_\ell^h$（标准 Fourier 两除数公式）。注意 (1) 没有令 $p\,Z[T]$ 的整高权补消失。

同一宽六尖模 $p$ 有 $Z_T=T/A$。R1809(4–6) 所核 CF.1 的尖 Frobenius 给
$$
 [R^j](\bar q T/A)=\epsilon^j[R^{pj}](T/A),\qquad
                     \epsilon=\zeta_6^{j_0}\quad\bmod p.
$$
中权标准 $C_p$ 的另一除数项带 $p^{p-2}$，故 $r_0 C_p$ 在该格的模 $p$ 恰对应 $+\bar q$。经过上面同一固定对角回 usual 图，所读对象就是实际 $X_m=T_p^{\rm mid}$，这里不除 $p$。因此在对应原 CM 块，usual good 像 $T_{\rm mid}$ 及其忠实格的约化作用仍为 $k[q]/q^d$ 的对偶正则模。提升一个循环元、用交换性，得到整正则模；整交换子是 $T_{\rm mid}$，故 $X_m\in T_{\rm mid}$ 并在模 $p$ 生成。特征零 good 半单及两臂变号给
$$
 T_{\rm mid}=W[X_m]/(X_m G_m(X_m^2)),\quad
                 G_m\text{ 首一},\quad \deg G_m=h,\quad G_m(0)\ne0. \tag{2}
$$
真 CM ideal theta 为 $f_{p-2}$ 的同图旧向量，$p-2\equiv3\bmod6$ 保原 $\epsilon_3$ 及满六角色；模 $p$ 亦可由 $\ell a_\ell(f_{p-2})\equiv a_\ell(f_{2p-1})$ 核定。实际 CM 系的 $a_p=0$，故是 (2) 唯一零根。其余 usual $a_p$ 全互異、成 $\pm$ 对。

## 二　同一残余盘与两个精度一的整体交

把中权表示整扭
$$
   \Xi=\varepsilon\langle\varepsilon\rangle^m
      =\varepsilon^{m+1}\widetilde\omega^{-m}.
$$
其行列式变为 $\varepsilon^{2p-1}$，模 $p$ 扭为 $\bar\varepsilon$，与 §一真 Hecke 交织相同。中权局部型由 $(0,p-2)$ crystalline 整扭而来。其 mod $p$ algebraic/smooth $K$-type 仅 $\det^{m+1}\det^{-m}\operatorname{Sym}^{p-3}=\det\operatorname{Sym}^{p-3}$。在同一不受限的局部环中，由 Emerton–Gee Th.3.1.6 及前稿的 multiplicity-one 正规性证明，中权 unframed fixed determinant 环为 $W[[T]]$，闭特殊纤维等于原低权和高权两个盘。$2,3$ 位置整扭未歧，均为相同最小条件。取通常全局中权变形环，模 $p$ 因此是原 $k[q]/q^d$。§一实际中权 good 像给此全局环的满商（绝对不可约、特征零在 $p$ 为 tame level 晶体、在 $2,3$ 首非平凡惯性由 R1714 的同一个 $Nw-\mathrm{AdFr}$ 条件排掉）。其为 $W$ 自由秩 $d$，故整同构 $R_{\rm mid}^{\rm gl}=T_{\rm mid}$。

记 $\mathfrak R$ 为三个问题共同的全局背景环，$J_l,J_h,J_m$ 为整低权扭、高权、中权扭定义理想。前稿已证 $\mathfrak R/(J_l+J_h)=\mathbb A_\chi/p^2$。另有
$$
      \mathfrak R/(J_m+J_h)=\mathfrak R/(J_m+J_l)
                                      \simeq k[q]/q^d.            \tag{3}
$$
证明：模 $p$ 由共同特殊纤维。高端 CM 比值 $x^{2p-1}$，中端比值 $x^{p-2}$，$x=a/a^\sigma$；标量整扭不改比，其有序比的商 $x^{p+1}$。在 $t_0\in\mu_{p^2-1}$ 处配对角相同且可取两角剩余相异，在真实 LT 惯性元 $t=t_0(1+pz)$ 规定 $z-z^\sigma$ 为单位，则上角/下角比率的首差为 $p(p+1)(z-z^\sigma)$；同 determinant 下两角各分担其一半与负一半，故原 trace 首差为 $p$ 倍单位。低、高原 CM 已在 $p^2$ 一致，同一个首差对低端也成立。用 R1865 §4 的构造：中权未歧二次自扭在其局部切向反号，取余陪集 $s$ 的通用迹作其盘参数 $Y$，中权盘内上述惯性 $g$ 的迹 $S_g(Y)\in W[[Y^2]]$。$F_g={\rm tr}(g)-S_g({\rm tr}(s))\in I_m$ 在高、低 CM 截面各为 $p$ 倍单位；在每个整全局目标环上 $F_g\in pT_i$ 且 $F_g/p$ 的增广单位，故为全环单位。这证 (3)。没有声称任一指定特征系可自己整升另一权的特征系。

## 三　较短 Ramanujan 数的真实谱解释

由 (2) 的余切与上节 $R=T$，如高权稿的 Bloch–Kato 整切线证明，
$$
 {\rm length}_W H_f^1(K,(E/W)((\ell/\ell^\sigma)^{p-2}))
    =v_pG_m(0)=\sum_{\{\pm f\}}2v_p a_p(f_{\rm mid}).
$$
取共轭比值及与高权七核稿相同的 Kummer/transfer；此时 Tsuji 的 $k=p-1,\ j=p-3$，tame 指数 $k-pj=4p-1-p^2\equiv4p-2\bmod(p^2-1)$。与高权具有相同模 $p$ finite 线，原真实七单位同样为全局整生成元。其完整 $p$-挠迹给 $D_p^j s_C$，本原参考族仍为 $D_p^j(2x(Q)), Q\in E[p+1]^\times$。这里 $j=p-3<p$，在所需窗 $F,G$ 皆整，$j!$ 单位；Lagrange 公式直接给 $[s^{p-3}]\Xi_m(s)x_Q(s)$ 且 $\Xi_m(0)\ne0$。原 Verschiebung 极阶 $2p+(p-3)(p-1)$ 与超过此数的实际 prime-to-$p$ 扭点，给其中一者单位；原低有限商测试的多项式计数亦给该族含一个本原元。因此归一的整 finite 商像为 $W$。水平七核因子 $7((\alpha/\bar\alpha)^{p-2}-1)$ 与权 $2p$ 同剩余且为单位。故
$$
                     v_pG_m(0)=v_p(c_{p-3}),                     \tag{4}
$$
$c_j$ 为 R1867 的单个 Ramanujan 有理系数。原 $p\mid\eta$ 等价于该数被 $p$ 整除，但 (3) 只付中权的一位共同精度。整体 $N_{y_0}$ 的真实 GH、临界、上尾、正 $p$ 补和共享 $\delta$ 的矛盾仍待。
