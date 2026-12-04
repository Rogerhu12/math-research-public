# R1899：原全部 CM 闭点迹的局部整性与真实 CM 指数

2026-12-05，Astra-serre-c19f8e22-20261205。保持原活跃最高 cuspidal 非 CM 简单商及全部标记；以下为完整纸面证明。

取 R1008、R1010、R1011、R1218、R1224、R1877、R1897 的同一 $J=J_{X_1}$、$K=\mathbf Q(\zeta_3)$、$L=K(\sqrt[3]4)$、$\iota:X_1\to X_4$、$\delta,N=1+\delta+\delta^2,c_0,c_1,D_0$。$c=\iota(c_1)$ 及 $c_{0,4}=\iota(c_0)$，$K(c)=L$，$\delta$ 固定 $c_{0,4}$。明确 $D_0=(3-N)[c_1-c_0]$。固定实际活跃的最高 cuspidal 非 CM 一次重数简单商 $q_C$，$q_CN=0$，$\beta=q_C((p-1)D_0)$ 非挠。记 $F_0=\operatorname{End}_{\mathbf Q}^0(C)$；以下系数在 $C(\mathbf Q)/\mathrm{tors}\otimes\mathbf Q=F_0\beta$ 中读取。$T(x)=\operatorname{Tr}_{\mathbf Q(x)/\mathbf Q}[x-c_0]$ 为几何非尖闭点 $x$ 的最小完整有理迹。下证对每个 CM 闭点，$q_CT(x)/\beta\in\mathcal O_{F_0}\otimes\mathbf Z_{(p)}$。CM 域异于 $K$ 时下文第零节给 $q_CT(x)=0$；第一节以后取同域 $K$。$p>37$，$p\equiv 11\bmod12$。

## 零　异域 CM 点的完整有理迹

### 0.1 canonical 源模型上的完整 CM 点域

R1008 (3–4) 取 Brau–Jones 的 canonical $X'(6)$，$j=2^{10}3^3u^3(1-4u^3)$，$H_6=\{(\vartheta(g),g):g\in\mathrm{GL}_2(\mathbf F_3)\}$、$\ker\vartheta=Q_8$。与 $N_{\rm ns}(p)$ 作中国剩余乘积，规范化是 canonical Shimura 模曲线 $X_4$；$X_1$ 则经 $\iota$ 才同构。取任意虚二次域 $K'$ 及该开紧层上的任一带标记 $K'$-CM 几何点 $y$。Nekovář §2.3 的 $[z,b]$ 让有限 adelic 标记 $b$ 任取，§2.4 给整个 $M_H$ 上的互反律 $\operatorname{rec}_{K'}(a)[z,b]=[z,\widehat t(a)b]$；Prop. 2.5 识别 $M_H$ 和中心商 $N_H$ 上完整点的最小 $K'(y)$ 为 $K'^{\rm ab}$ 的子域。因而 $M=K'(y)$ 是有限阿贝尔扩张。并未只用椭圆曲线的 $j$ 或遗忘某处标记。这包括原 $2,3,p$ 的允许标记及任意 CM 导子。

### 0.2 所有异域无权有理迹准确落入甲板范数

设 $K'\ne K$，令 $\widetilde M=M\overline M$，复共轭以固定复嵌入取。$M/K'$ 及 $\overline M/K'$ 阿贝尔，故 $\widetilde M/K'$ 阿贝尔；$K'/\mathbf Q$ 二次且复共轭交换两因子，所以 $\widetilde M/\mathbf Q$ 正规。若 $L\subset\widetilde M$，$LK'/K'$ 是其阿贝尔子扩张。可是 $L/\mathbf Q$ 的群 $S_3$ 唯一二次子域是 $K$，$L\cap K'=\mathbf Q$，故 $\operatorname{Gal}(LK'/K')=S_3$，矛盾。于是 $L\cap\widetilde M$ 为 $L$ 的真正规子域，只能是 $\mathbf Q$ 或 $K$。令 $D=L\widetilde M$。由 $\operatorname{Gal}(D/\widetilde M)\simeq\operatorname{Gal}(L/L\cap\widetilde M)$，可取三阶 $\tau$ 限制到 $L$ 为 $\sigma:\alpha\mapsto\zeta_3\alpha$。它固定 $y$。对 $x=\iota^{-1}y$，$\tau^i x=\delta^i x$。所有绝对 Galois 元素共轭 $\delta$ 至 $\delta$ 或 $\delta^{-1}$，所以 $G_{\mathbf Q}x$ 整个最小轨道对甲板稳定。$\delta$ 的固定点必须位于 $b=0$ 或 $\infty$，故 $j=0$ 或尖点；$K'\ne K$ 的非尖 CM 点不会如此。全轨道遂分为真三元组。选每组一代表 $x_i$，在几何 Jacobian 已准确有
$
                 T(x)=\sum_i N[x_i-c_0],\qquad q_CT(x)=0.
$
不需对扭点除以轨道次数；适用于所有这样的 $K'$、导子及完整标记。


## 一　$K$ 的 p 导子为正则全部消去

在 $p$ 处 $K_p/\mathbf Q_p$ 未分歧二次。以 $\mathcal O_{K_p}$ 为标准顶点，$\mathcal O_{K_p}^\times/\mathbf Z_p^\times$ 在距 $r$ 的球上传递：距 $r$ 的顶点对应 $\mathbf P^1(\mathbf Z/p^r)$，每个本原向量都是 $\mathcal O_{K_p}$ 单位，乘法可将其带到 $1$。故局部 CM 格可乘 $K_p^\times$ 化成 $\mathcal O_r=\mathbf Z_p+p^r\mathcal O_{K_p}$，其乘法环正是 $\mathcal O_r$。$r\ge1$ 时，于基 $1,p^r\omega$ 上，$1+h p^r\omega$ 的模 $p$ 矩阵是 $\left(\begin{smallmatrix}1&0\\h&1\end{smallmatrix}\right)$；$h\in\mathbf Z_p$ 给整个阶 $p$ 幺幂群。其余处取一的 CM idèle，由 Nekovář §2.4 的完整点互反作用在同一局部格和 full-$p$ 基上。它固定其他完备标记、Weil pairing；且 $\sqrt[3]4\in\mathbf Q_p$，故 $p$ 在 $L/K$ 分裂，此作用固定 $\iota$ 的扭同构。$r\ge1$ 时 $j\ne0,1728$。因此最小有理轨道可按 [R1900](R1900-original-nonCM-closed-point-trace-and-unipotent-orbits.md) 的真实 $U$ 项链范数分组。这里只引用其分支范数证明：该证明所用的自同构条件是 $\operatorname{Aut}E=\{\pm1\}$，已由 $r\ge1$ 支付；不将其非 CM 定理不加说明地套给 CM 点。R1218 的原 $e_{V_m}e_{N_p}$ 消 $U$ 范数，分量尖点定常后 $v_0((3-N)T(x)\otimes1)$ 挠，最终用活跃槽及 $F_0\beta$ 得 $q_CT(x)$ 挠。此步允许任意其他导子或 $2,3,p$ 标记。

## 二　同一 toric 平均与完整原迹

以下 $r_p=0$。写 $y=\iota(x)=[z,bg]$ 于原 canonical $X_4$ 的 adelic 标记；$[z,b]=c$，Skolem–Noether 及同一虚二次型给这样的 $g$。使用 $c$ 的实嵌入和同一 $K$-环面 $T=K^\times/\mathbf Q^\times$，把 $b$ 吸收入各局部环面嵌入。$\kappa(\sigma)=\sigma(\alpha)/\alpha$。对 $\epsilon=\pm1$，取外系数 $\zeta=\zeta_3$，
$$
 E_\epsilon=\tfrac13\sum_{j=0}^2\zeta^{-\epsilon j}\delta^j,
 \quad P_\epsilon(g)=\int_{T(\mathbf Q)\backslash T(\mathbb A_f)}
 \kappa(t)^\epsilon [z,tg]\,dt .
$$
平均 Haar 质量一，$\kappa$ 沿实际互反膨胀。其非平凡性给所示加权除子次数零，因此减任一有理基点不改。$P_\epsilon(1)=E_\epsilon(c-c_{0,4})$，因 $\sigma c=\delta^{-1}c$。令 $D=L K(y)$，则 $D/K$ 阿贝尔，$D=L(x)$。$d=[\mathbf Q(x):\mathbf Q]$，取复共轭 $s$，即使 $D/\mathbf Q$ 不正规，下式也只是按 $K$ 的两个嵌入求和：
$$
 \frac{1}{d}(1-N/3)T(x)=\frac{1+s}{2}\iota^{-1}_*
                   \sum_{\epsilon=\pm1} E_\epsilon P_\epsilon(g).\tag{1}
$$
确实 $K$ 上 Galois 元对 $\iota^{-1}$ 的作用添 $\delta^{j}$，且 $E_\epsilon\delta^j=\zeta^{\epsilon j}E_\epsilon$。$D$/最小点域的倍数随归一迹消去。

在塔上右平移取 $(R(h)f)([z,t])=f([z,th])$。对 canonical 自守简单商的模参数 $f$，$f(P_\epsilon(g))$ 是所示 toric 线性泛函作用于 $R(g)f$。群平均与 Hecke 双陪集按此约定均实际右换标；基点差在非平凡加权均值下为零。可将塔中所有有限映射先用尖点作 Abel 基点，各尖点间的差在张量 $\mathbf Q$ 后也为零。以下算子的比较只需在原 canonical $\pi$、$\pi\otimes\eta_{-3}$ 及所需系数共轭的 Hodge/自守表示上进行；R1036、1224 给这批表示包含原 $q_C$ 经 $\iota$ 后的全部来源。$\delta$ 及 Galois 共轭保持这批 paired 表示。

## 三　所有 good 素的实际轨道因子

在 $\ell\nmid6p$，原水平为极大紧群。$\kappa$ 在此无分歧。左乘 $T(\mathbf Q_\ell)$ 后，$g_\ell$ 表示距固定顶点（惰性）或距 split apartment 的一指定顶点 $r_\ell\ge0$ 的标准格；所乘的 idèle 对 $P_\epsilon$ 只给三次根单位。惰性时由上节本原向量论证，紧单位在半径 $r$ 的球上传递；分裂时 $r\ge1$ 且垂足固定的点对应 $\mathbf P^1(\mathbf Z/\ell^r)$ 中两坐标均为单位者，对角环面单位传递。各非零 $r_\ell$ 的紧轨道大小
$$
 d_\ell=(\ell-\eta_{-3}(\ell))\ell^{r_\ell-1}.
$$
记 $D_r$ 为该无权轨道和，$D_0$ 此段指初顶点。在惰性情形 $D_1=T_\ell D_0$；分裂时还须减去两条 apartment 邻点，分别为 $t_+,t_-$ 平移，其 toric 平均给 $\kappa(t_\pm)^{\pm1}$ 单位（依右平移约定）。两种情形逐树边计数均给 $D_2=T_\ell D_1-(\ell-\eta_{-3}(\ell))D_0$，$D_{r+1}=T_\ell D_r-\ell D_{r-1}$ 对 $r\ge2$。因此在 $P_\epsilon(g)$ 遇到的每个原 good 高导子可用真整 Hecke 多项式及三次根单位代替，唯一平均分母是显示的 $d_\ell$。不同 good 素可依次作用；$D_{\rm good}=\prod_{r_\ell>0,\ell\nmid6p}d_\ell$。

另一方面 $K$ 类数一，$T(\mathbf Q)\backslash T(\mathbb A_f)$ 用单位 idèle 表示，核为全局单位 $\mathcal O_K^\times/\mathbf Z^\times$ 的像：若单位 idèle 是 $K^\times$ 与有理中心 idèle 的乘积，以有理数支付后者全部有限赋值，则余下的 $K$ 因子为全局单位。其阶整除三。Nekovář Prop. 2.5 的标记点稳定子在各 good 素的单位投影正是上面的局部格稳定子；不同 good 素不被原 $H_6$ 关联。$2,3$ 联合剩余标记（包括任意深的格及其局部环面显示）只添 $2,3$ 幂因子：惰性 dyadic 单位除首层 $\mathbf F_4^\times$ 为 pro-$2$，ramified triadic 单位除剩余、中心后为 pro-$3$，非单位陪集指标至多二。$p$ 导子为零时环面单位在项链上的轨道大小整除 $p+1$；加 $L$ 的 $\kappa$ 指标至多三。因此
$$
    v_p([D:K])=v_p(D_{\rm good}),\qquad
    v_p(d)=v_p(D_{\rm good}),                                  \tag{2}
$$
后二式用 $D=L(x)$，$[D:\mathbf Q(x)]\le6$。故 (1) 去掉归一迹后全部 good 处分母恰被原最小点的次数支付。

## 四　坏处实际 test vector 的共同单位

置 $S=\{2,3,p\}$，$H_S$ 为原 $H_6$ 图群与 $N_p$，$T_S=\prod_{v\in S} K_v^\times/\mathbf Q_v^\times$ 为紧群。以质量一平均定义 $e_H$ 和 $P_{T,\epsilon}=\int_{T_S}\kappa(t)^\epsilon R(t)dt$。约定保证上一节 toric 泛函在 $P_{T,\epsilon}$ 后不变。$r_p=0$ 意味 $g_p$ 可乘左侧环面后取于 $\mathrm{GL}_2(\mathbf Z_p)$。若 $g_p$ 暂未取整，共同左乘的 $\kappa_p=1$。

在任一上述 canonical $\pi$ 的 $S$-局部张量，原 $H_S$ 不变线 $W_0$ 维一。Tunnell–Saito 对不可约 smooth 无限维 $\pi_v$ 及中心匹配角色给 $\dim\operatorname{Hom}_{K_v^\times}(\pi_v,\kappa_v^{\pm1})\le1$；环面模中心紧，平均故给每处相应像维数至多一，$P_{T,\epsilon}$ 的 $S$-张量像亦至多一。这里只需该乘数一定理。下面核它在 $W_0$ 的准确重叠，不从非零推单位。

$T_p\subset H_p$ 在原基准最优格中，$\kappa_p=1$，贡献一。R1010 §3 对每个实际非 CM canonical $\pi$ 给 $\pi_2$ 未分歧主系列或未分歧扭 Steinberg，有限 $2$-型的相关部是 $\operatorname{Std}_2$，$\pi_3$ 恰为导子二的深度零超尖点，$K(3)$-型是 $\operatorname{Std}_3=\operatorname{Std}_2\circ\vartheta$。图群不变线在 $\operatorname{Std}_2\otimes\operatorname{Std}_3$；即使 $2$ 处另有平凡分量，也不能同 $\operatorname{Std}_3$ 配成不变线。R616 (18–21) 的**同一 $c$ 标记**把两处 $C_3$ 对齐。其不变张量 $w$ 的两个相反特征分量互由图群反射交换，均非零。$T_2$ 及 $T_3$ 单位陪集上 $\kappa_2(\zeta)=\zeta,\kappa_3(\zeta)=\zeta^{-1}$，故每个 $\epsilon$ 的单位平均挑出其中恰一分量。$H_6$ 再平均给 $w/2$，因为对角循环群固定所选分量和其反射，另外半数交换二者。$T_2$ 没有额外赋值陪集；$T_3$ 的另一个陪集由 $s_3=\sqrt{-3}$ 表示，determinant 赋值奇。R616 §4.2 的 $\mathrm c$-Ind from $Z\mathrm{GL}_2(\mathbf Z_3)$ 实现中，$K(3)$-有限型支撑在 $Z\mathrm{GL}_2(\mathbf Z_3)$，其行列式赋值偶；平移的支撑相离，投回原 $H_6$ 不变线为零。这一论证对 $\pi_3$ 的未分歧扭不改。故另一半质量给零，$T_3$ 单位半质量给第二个 $1/2$。于是
$$
  e_H P_{T,\epsilon}e_H|_{W_0}=\tfrac14\,\operatorname{id},
  \qquad P_{T,\epsilon}R(g_S)v=c_{g,\epsilon}P_{T,\epsilon} v
       \quad(v\in W_0),                                            \tag{3}
$$
第二式由第一式非零与上述秩一。施 $e_H$ 得 $c_{g,\epsilon}$ 恰为
$4e_HP_{T,\epsilon}R(g_S)e_H$ 于 $W_0$ 的本征值。这里取不到的 $\pi$ 不作猜测；所需每个实际 $\pi$ 具有上述原有限型。

(3) 的双平均是实际 $p$ 整的 canonical Hecke 对应，系数在 $\mathbf Z_{(p)}[\zeta_3]$。理由是 $2,3$ 处所有有限紧模指标仅含 $2,3$ 素因子，任意深的 $g_2,g_3$ 也如此。$p$ 处 $T_p\subset H_p$ 且 $\kappa_p=1$，可在左侧 $e_H$ 后删除其平均；$g_p\in\mathrm{GL}_2(\mathbf Z_p)$，双陪集度在有限 $N_p$ 中整除 $2(p+1)$，因为其同余核 $K(p)$ 为极大紧群的正规子群。因此各归一双陪集只除 $p$-单位。这个共同对应对全部相关 $\pi$ 有定义，不从一个特征值倒推出某个整算子。

## 五　从 canonical local 作用回到同一 rational C

以下把 test vector 上的 Hecke 算子运输到点除子时，取对求值 $f(P)$ 的代数转置。具体若 $(R(h)f)(P)=f(Ph)$，则点算子将 $P$ 送到 $Ph$；两次右平移的复合在两侧的算子次序相反。对有限平均逐项使用同一系数，转置不作复共轭，也不另改 $\kappa$ 的号。下列 $A_{g,\epsilon}$ 在点侧始终表示这个转置，所以 $f(A_{g,\epsilon}P)=(R(A_{g,\epsilon})f)(P)$ 按此字典成立。

令 $A_{g,\epsilon}$ 为 (3) 的坏处真对应乘第三节的全部清 $d_\ell$ good 对应，包含左乘环面所生的三次根单位。由上述 $f$ 的 toric 平均、逐处投影及 (3)，在各相关 $\pi$ 的 canonical 商准确有
$$
       D_{\rm good}P_\epsilon(g)
       = A_{g,\epsilon}P_\epsilon(1).
$$
可先对每个模参数及其所需同源共轭验证；这些算子用右平移的协变 Hecke 约定，若换逆约定，两个加权分支同步交换。此式张量 $\mathbf Q$ 判等，最后的 $p$ 整性另由 (2),(3) 证明。为允许外面 $E_\epsilon$，先在稳定 paired 集合（包含 $\pi\otimes\eta_{-3}$）核等，不能只在一个会被 $\delta$ 移走的孤立成分核。

在 canonical 模型置 $A=\sum_\epsilon E_\epsilon A_{g,\epsilon}E_\epsilon$。仅共轭**外系数** $\zeta_3\leftrightarrow\zeta_3^{-1}$ 而保持几何 $\delta$，两项交换，故 $A$ 落在 $\operatorname{End}_K(J_4)\otimes\mathbf Z_{(p)}$；源 Hecke 均为 canonical 有理双陪集。夹投影使 $A$ 与 $\delta$ 交换，故 $A'=\iota^{-1}A\iota$ 已定义在 $K$（$\operatorname{Gal}(L/K)$ 的 cocycle 仅为 $\delta$）。$A_{\mathbf Q}=(A'+{}^s A')/2$ 是真正 $\mathbf Q$-有理 $p$ 整对应。合 (1) 及 $P_\epsilon(1)=E_\epsilon(c-c_{0,4})$，沿原 $q_C$ 得
$$
 q_CT(x)=\frac{d}{D_{\rm good}}\,q_C A_{\mathbf Q}[c_1-c_0]
         =\frac{d\,h}{3(p-1)D_{\rm good}}\,\beta .
$$
因为原 $J$ 中 $C$ 恰一次，$A_{\mathbf Q}$ 在它的有理同源因子以某 $h\in F_0$ 作标量；取原整 Tate 格的特征多项式、清一共同 $p$ 单位分母，故 $h$ 在全部 $p$ 位整。$q_C N=0$ 给 $q_C[c_1-c_0]=\beta/(3(p-1))$。由 (2) 全部前因子亦 $p$ 整。无需假所选 $C$ 模型的端环为极大，也没有将点的 $p$ 整性加强为真 $\mathcal O'$ 生成。

综上，异域、同域 $p$ 正导子、同域 $p$ 零导子列尽。全部 CM 最小无权有理迹在 $F_0\beta$ 的系数都在所有 $p$ 位整。故 R1897 的负本位分支若有真实 $X$，其 $q_C[X-c_1]$ 超出由这些 CM 迹、端态及 $p$ 单位分母所张成的局部整闭包。此结论并不证明它超出整个非 CM 有理像或原指数素于 $p$。

## 六　真实 CM 指数的下界

令 $H_{\rm CM}=\mathcal O'\langle q_CT(z): z\text{ 为原全部CM闭点}\rangle$（取无挠像），与 R1897 的 $H_{\rm im}$ 同时置于 $F_0\beta$。$\beta=3(p-1)q_CT(c_1)$，故 $\mathcal O'\beta\subset H_{\rm CM}\subset H_{\rm im}$ 同秩。每个 $t_z=q_CT(z)/\beta$ 或零，或为第五节的 $p$ 整有理对应 $A_{\mathbf Q}$ 的标量乘 $d/(3(p-1)D_{\rm good})\in\mathbf Z_{(p)}$。给任何原有理 $Z\in J(\mathbf Q)$，$q_C A_{\mathbf Q}Z=h q_C Z$，所以 $t_z$ 保持 $H_{\rm im}\otimes\mathbf Z_p$。所有 $\mathcal O'$ 组合亦保持。若 $X$ 为 R1897 的实际原点，$\lambda_X\beta\in H_{\rm im}$，于是 $\lambda_X(H_{\rm CM}\otimes\mathbf Z_p)\subset H_{\rm im}\otimes\mathbf Z_p$。将两格系数投至 $\lambda_X$ 负赋值的全部 $F_0$ 本位，R1897 的格行列式给
$$
 v_p[H_{\rm im}:H_{\rm CM}]\ \ge\sum_{\mathfrak p\mid p,\ v_{\mathfrak p}(\lambda_X)<0}
                    f_{\mathfrak p}(-v_{\mathfrak p}\lambda_X).
$$
此为未经饱和的真实群指数。将 CM 系数格在任一 $p$ 本位张为最大整环模则准确为 $\mathcal O_{F_0,\mathfrak p}$，因含 $\beta$ 且全整；R1897 给指定低域的整闭包指数恰 $p^{f_{\mathfrak p}s/r}$。浅三次 $v_\pi(z)=4$ 时，$p^2$ 整除未经饱和的 $[H_{\rm im}:H_{\rm CM}]$。

## 七　标准惰性辅助导子的准确系数

以下保留一个可直接检验的细化，不以它替代上面的全 CM 证明。

固定同一个 $c$，取 Nekovář §4 的标准兼容 CM 点 $z_n\in X_4(K_n)$，仅使用该文 $S_r$ 中互异惰性好素数乘积 $n=\ell_1\cdots\ell_r$，$r\ge1$，$K_n=K(z_n)$，$K_1=L$（下标 1 指空积）。Prop. 4.8(i–ii) 在完整点除子上给 $T_\ell z_n=u(r)\operatorname{Tr}_{K_{n\ell}/K_n}z_{n\ell}$，$u(r)=1$ 对 $r>0$；在 $F=\mathbf Q,K=\mathbf Q(\zeta_3)$，原文单位指数或两倍的 $u(0)$ 整除 6。因此
$$
 u(0)\operatorname{Tr}_{K_n/L}z_n=Hc,\qquad H=\prod_{\ell\mid n}T_\ell .
$$
各 $K_n/K$ 为阿贝尔；并不需要假定 $K_n/\mathbf Q$ 正规来作迹。$e=3-N$ 与 $H$ 交换，$ec_{0,4}=0$；R1010(4) 在真实对应循环上 $H\delta=\delta^{(-1)^r}H$。$x_n=\iota^{-1}z_n$，$\operatorname{Gal}(L/K)$ 的上述 $\sigma$ 满足 $\sigma c=\delta^{-1}c,\ \sigma\iota^{-1}=\iota^{-1}\delta$，复共轭固定 $c,\iota$。故对 $\iota^{-1}Hec$ 取 $\operatorname{Gal}(L/K)$ 迹，$r$ 奇时为零，偶时为 $3\iota^{-1}Hec$；再取共轭迹，偶时乘二。$r$ 偶时 $H'=\iota^{-1}H\iota$ 因与甲板交换降至原有理整对应；它与全部 split-good 交换，R1036、1224 的原一次重数及中心说明在 $C$ 上作用以 $h_n\in F_0$。作为实际 Jacobian 整端同态的限制本征值，$h_n$ 为代数整数（取其对整同调的特征多项式）。无需所选 $C$ 模型的端环在 $p$ 极大。

置 $d_n=[K_n:\mathbf Q(x_n)]$。$L(x_n)=K_n$，因 $K(z_n)=K_n\supset L$ 且 $z_n=\iota x_n$，故 $d_n\le6$。由 $q_Ce=3q_C$，上式在无挠商给
$$
 q_CT(x_n)=0\quad(r\text{ 奇}),\qquad
 q_CT(x_n)=\frac{2h_n}{u(0)d_n(p-1)}\,\beta\quad(r\text{ 偶}).
$$
所有 $p>37$ 处分母是单位，故各 $p$ 本位下，标准同域惰性辅助系统的真实全迹均为原 $\beta$ 的整倍数。新层非平凡特征点的无权全迹为零，不能据那些特征非消失提升成本稿所需的有理迹。本节的显式奇偶系数只针对所列标准系统；任意其他导子与坏标记的整性已由前六节另行证明。


## 来源与范围

原来源：Nekovář, The Euler system method for CM points on Shimura curves, §§2.3–2.5（带完整标记 reciprocity）及 Prop.4.8（标准范数关系），https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf 。H. Saito, On Tunnell’s formula for characters of GL(2), Compositio 85 (1993), p. 99, https://www.numdam.org/item/CM_1993__85_1_99_0.pdf 。R1008、1010 的 canonical 模型/局部型，R616 §4（仅用真实标记、角色与有限型的局部计算），R1036、1224、1877 的 paired 表示归属和原有理商。


root 已亲读原 Nekovář §§1.19、2.3–2.5、4.8、Saito 原文，以及 R616 §4、R1010 §3、R1218 §§1–3，并逐一核对局部平均的 $p$-单位分母、最小轨道次数、两个 deck 夹投影和实际有理对应下降。本文没有给 $[H_{\rm im}:H_{\rm CM}]$ 的统一上界，没有声称全部原有理像由 CM 迹生成，也未证明任意异常 $j$ 都有本篇要求的原 $X_1(\mathbf Q)$ 提升。Serre 主目标仍开放。
