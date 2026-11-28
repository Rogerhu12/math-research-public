# R1221：原实际纯 Hodge 图的单位秩与 CM 饱和线的准确首中心

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；root / global_route / o2_high_coefficient。

**已证明，保持原 $p=12g-1=6n+5>37$ 行。** 在 R1218 的同一个实际模型、R1220 的同一个 Hodge 标记内，new 部分 Hodge 矩阵 $T$ 的全部 $2n$ 个非零 Smith 因子都是单位，另有一条饱和核。用原实际 CM 商的映射，这条核准确是最高 CM Hodge 线的饱和格。经 R1219 的实际整同构运输，它的模 $p$ 首中心恰为 $k\,A(b)$。

本篇不将某条未本原化的 CM 商拉回称为单位，也不将整条特征零 CM 线认作一个任意选择的 $\Omega_A$ 提升。结论是同一实际模型中的饱和格及其准确模 $p$ 坐标。

## 1. 原格、Hodge 图与真实返回

仍置
$$
m=(p-1)/2=3n+2,\quad a=m^2,\quad
e_0=m(p+1),\quad R=W[\pi_0],\quad \pi_0^{e_0}=p.
$$
写 $M_-=M_{\mathcal H,-a}$、$M_+=M_{\mathcal H,a}$。R1220 在同一第二 PD 评价中已给实际 Hodge 图
$$
\operatorname{Fil}_{\mathcal H,R}
=\{y+\pi_0^{2m}Ty:y\in R M_-\},\qquad
T\in\operatorname{Hom}_W(M_-,M_+).
\tag{1221.1}
$$
按这张图将 $y\in M_-$ 认作实际余切向量
$\eta_y=y+\pi_0^{2m}Ty$。R1219 的实际整同构于是记为
$$
\mathcal D:M_-\xrightarrow{\sim}P_{\rm all},\qquad
\mathcal D y=\pi_0^{-2m}f^*\eta_y.
\tag{1221.2}
$$
这里只通过已经证明的图识别和格等式改写记号。

R1218 的同一特殊 crystalline 映射满足
$$
A=f_k^*,\qquad
A_a:M_+\xrightarrow{\sim}M_{g,a},\qquad
A_{-a}=pA'_{-a}.
\tag{1221.3}
$$
以下的 $\operatorname{red}$ 总是原完整特殊曲线的 Hodge 约化，而不是只在某个仿射尾取值。

## 2. 合法延长一阶的 PD 比较

取
$$
S=R/(\pi_0^p),\qquad p=2m+1.
$$
它的特征为 $p$。在 $I_1=(\pi_0)$ 上定义
$$
\gamma_j(x)=x^j/j!\ (j<p),\qquad
\gamma_j(x)=0\ (j\ge p).
\tag{1221.4}
$$
这是 nilpotent PD 结构。低次数的阶乘都是单位；加法、乘法和迭代的越界式两边总次数至少 $p$，由 $I_1^p=0$ 消失。它与 $W$ 的标准 $p$-PD 相容。

还必须核它与 R1220 的第二 PD 标记一致。在子理想
$I_2=(\pi_0^{2m})$ 上，(1221.4) 对 $j\ge2$ 全为零。R1220 的 usual divided powers 约化到 $S$ 后也如此：$j=2,\ldots,p-1$ 时直接由次数；$j\ge p$ 时用
$$
v_{\pi_0}\gamma_j(\pi_0^{p-1})
\ge p-1+(j-1)(p-3)/2\ge p.
$$
所以两套 PD 在 $I_2$ 上相同。经原标记
$\mathcal H_{R/\pi_0^{2m}}\simeq\mathcal H_k\times_kR/\pi_0^{2m}$，
它们给的是同一个 $M_{\mathcal H}\otimes_WS$ 评价，不是两个无关系的平凡化。

在第一 PD 评价中，原实际 $f$ 的矩阵准确为 $A\otimes_WS$。将 (1221.1) 代入：
$$
f^*\eta_y=A_{-a}y+\pi_0^{2m}A_aTy
=\pi_0^{2m}A_aTy\quad\text{于 }S.
$$
第一项在 $S$ 中为零，因为 $A_{-a}=pA'_{-a}$。因此按已付实际整性除 $\pi_0^{2m}$，再取模 $\pi_0$，得到
$$
\boxed{\quad
\operatorname{red}(\mathcal D y)=\bar A_a\,\bar T\,\bar y.
\quad}
\tag{1221.5}
$$
这是完整归一后的实际来源。不能只在 $R/\pi_0^{2m}$ 中作这个除法；本节多保留的那一阶正是所需精度。

## 3. 两个矩形块与全部单位 Smith 因子

现在才取自然 deck 的两个非平凡角色。R1219 与 R1215 给
$$
\operatorname{rank}_W M_-^{(+)}=n+1,\quad
\operatorname{rank}_W M_-^{(-)}=n,
$$
而 R1220 的实际完美极化配对给
$$
\operatorname{rank}_W M_+^{(+)}=n,\quad
\operatorname{rank}_W M_+^{(-)}=n+1.
\tag{1221.6}
$$
这里上标始终是自然 cohomology 的 $\zeta,\zeta^2$，不提前翻成协变 Lie 名字。

由 R1215，原 new 纯返回格约化的唯一核为
$$
\ker\bigl(P_+\oplus P_-\longrightarrow\Lambda/\pi_0\Lambda\bigr)
\quad\text{在模 }p\text{ 后恰为 }k\,\bar\Omega_A.
\tag{1221.7}
$$
正侧其余 $n$ 个 generic 底独立，负侧 $n$ 个 generic 底全部独立；$\Omega_A$ 在全部特殊分量为零。式 (1221.5) 和 $\bar A_a$ 的可逆性遂给
$$
\operatorname{rank}_k\bar T_{\rm new}=2n.
\tag{1221.8}
$$

$T$ 保持自然 deck，所以它由两个矩形块组成：
$$
T^{(+)}:W^{n+1}\to W^n,\qquad
T^{(-)}:W^n\to W^{n+1}.
$$
每块的有理秩至多 $n$，故整个 $T_{\rm new}$ 的有理秩至多 $2n$。结合 (1221.8)，两块的秩恰为 $n$，且全部非零 Smith 因子为单位。因此
$$
\boxed{\quad
T^{(+)}\text{ 整地满射，核秩一；}\quad
T^{(-)}\text{ 为饱和单射，余核秩一。}
\quad}
\tag{1221.9}
$$
特别 $K=\ker T_{\rm new}$ 是饱和 $W$-直和因子，位于正 deck，且
$$
K/pK=\ker\bar T_{\rm new},\qquad
\mathcal D(K)/p\mathcal D(K)=k\,\bar\Omega_A
\quad\text{于 }(P_+\oplus P_-)/p.
\tag{1221.10}
$$
这里并非仅从模 $p$ 的一维核猜测特征零的核；矩形块的有理秩上界排除了一个藏在更高 $p$ 层的额外非零 Smith 因子。

## 4. 用原实际 CM 商识别这一条核

消费 R1212 §8、R575 的原完整 CM 分类：在固定的最高系数槽，new 纯部分仅有一条 CM Hodge 线，属于正自然 deck。以下使用实际映射，不从只知道 split-Hecke 的数据猜一个 CM 投影。

取原已经存在的全 CM 商 $J\to B_{\rm CM}$，其核是全部 non-CM isotypic 的对应实际阿贝尔核，因而由 $\delta$ 保持。先作与 R1218 相同的 $\mathcal O_0$ tensor，再与该文实际 $i_0:B\to J\otimes\mathcal O_0$ 复合，取这个复合的实际阿贝尔像。最后以同一个 $\iota$ 最高系数幂等元取 BT 槽，得到实际非零映射
$$
h:\mathcal H\longrightarrow\mathcal C.
\tag{1221.11}
$$
其泛纤维像正是该唯一最高 CM 成分。所有步骤保原六层、$\kappa_4$ 与 deck；泛纤维映射按原良模型 Néron 性质延伸。没有要求它在特殊纤维的 Hodge 拉回本原。

这里不从一个已知 CM 模型向新同源模型传 Hodge jumps。实际像 $\mathcal C$ 的这个 $\iota$ 槽在泛纤维非零、height 为二；纯最高类型与整 tame averaging 给其特殊晶体权 $+a,-a$ 各一线。原实际 CM 分类（R1212 §8、R390、R575）只用于其自然 deck 的 Hodge 角色为正、另一条 gap 角色为负。这个代数 deck 角色在特征零同源下保持，且因 $3$ 为单位而延续到整余切；它不先指定 Hodge 的 tame 权。

无论特殊 Hodge 位于 $+a$ 还是 $-a$，R1217 的小 PD 证明均给
$\mathcal C_{S_0}\simeq\mathcal C_k\times_k S_0$，其中 $S_0=R/\pi_0^{2m}$：两角色差首次可能出现在次数 $2m$，此前的实际 Hodge 图常值。故可用与 R1220 完全相同的第二 PD 评价，把整个实际 Hodge 写在 $M_{\mathcal C}\otimes_WR$ 内。

在这个评价中 $\delta$ 是常数矩阵、固定 $R$，两条本征线的差 $\zeta-\zeta^2$ 是单位。实际 Hodge 线为正 deck；它的跨本征图因此整个为零。于是对某个 $\varepsilon\in\{+,-\}$，准确有
$$
\operatorname{Fil}_{\mathcal C,R}=R M_{\mathcal C,\varepsilon a}.
$$
实际 $h^*$ 是同一第二评价中的常数特殊 crystalline 矩阵，且保持 tame 角色。如果 $\varepsilon=+$，其 Hodge 像一方面在 $R M_{\mathcal H,+a}$ 中，另一方面在
$\operatorname{Fil}_{\mathcal H,R}=\operatorname{graph}(\pi_0^{2m}T:M_-\to M_+)$ 中。两者交为零，因此 $h^*$ 在这个槽的泛纤维余切上为零。可是 $\mathcal C$ 是前述实际阿贝尔映射的泛纤维像，而所取 $\iota$ 槽非零；特征零中该实际商的余切拉回非零。这是矛盾。故方向由同一个实际 $h$ 强迫为负：
$$
\boxed{\quad
\operatorname{Fil}_{\mathcal C,R}=R M_{\mathcal C,-a}.
\quad}
\tag{1221.12}
$$
这既不用一般 $p$-同源的 jumps 不变性，也不把一个任选 BT 态射的非零误当作余切非零；使用的是显示的实际阿贝尔像。

在同一第二 PD 评价中，实际 $h^*$ 是特殊 crystalline 矩阵的常数基变换，并按 tame 角色分块。将 (1221.12) 送入 (1221.1)，得到
$$
T\,h_k^*(M_{\mathcal C,-a})=0.
\tag{1221.13}
$$
该像在反转 $p$ 后非零，因实际 CM 泛纤维映射非零。$K$ 的有理秩已经恰为一，故 (1221.13) 准确识别
$$
K=M_{-,\rm new}\cap
\bigl(h_k^*M_{\mathcal C,-a}\otimes_W\operatorname{Frac}(W)\bigr).
\tag{1221.14}
$$
右边就是这个实际模型中的 CM Hodge 饱和线。

## 5. 准确首中心与继续范围

将 (1221.14) 与 (1221.10) 合并，再读 R1214 的实际首中心同构，得到
$$
\boxed{\quad
\text{CM 饱和线在原 }P_+/pP_+
 \simeq b\,k[b^3]_{\le n}
\text{ 中的像恰为 }k\,A(b).
\quad}
\tag{1221.15}
$$
取 $K$ 的任一原始生成元，$\mathcal D$ 的像模 $p$ 是 $\Omega_A$ 的单位倍；其首中心是 $A$ 的单位倍。特征零中该线未被写成 $W\Omega_A$，因为 $\Omega_A$ 的实际提升本来可以改变；一条给定 $h^*\omega_{\mathcal C}$ 也仍可能在 $K$ 内带有公共 $p$ 因子。

原 $S_+=b(b^3-1)^n$ 的 complete-CM-profile 核与单位 $V^+(S_+)$ 保持 R1214 的结论。这里没有把“首中心为 $A$ 的饱和 CM 线”改称“profile 核为 CM”，也没有把某个单独单位改称整个 MW 的单位法向。后续可以在已经识别的真实 $T$、极化、原 log 列上继续进行整交错比较。Serre 主目标仍 OPEN。

## 来源与核验

- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md)：实际模型、两个映射及 $A_a$ 单位 / $A_{-a}=pA'_{-a}$。
- [R1219](R1219-original-actual-pure-cotangent-lattice-and-Lie-Smith.md)：同一个 $\mathcal D$ 全 deck 整同构。
- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md)：原实际极化、第二 PD 标记、Hodge 图及真实 Hecke/deck 相容。
- [R1215](R1215-original-highest-cuspidal-ambient-Hodge-saturation.md)：完整 special 约化的唯一 $\Omega_A$ 核。
- [R1212](R1212-original-arithmetic-quadratic-twist-and-highest-Frobenius.md) §8、R390、R575：原实际最高 CM 槽和唯一正 deck CM Hodge 线；新实际 image 模型的 tame Hodge 方向在 §4 由同一 $h$ 另证。

root 原证；o2 与 global_route 分别独核 $R/\pi_0^p$ 的全部 PD 关系、两评价相容、实际 $A$ 矩阵与除法精度；global_route 与 o2 另完整核实际 CM 商 / tensor / image / chosen slot、无方向小 PD 常值、零 CM 图与同一个 $h$ 反推出负 Hodge 权，再核 (1221.13)。全部为纸面证明，未运行数学程序。
