# R150：分歧原图的完整三 polar、权与 D 尺度——全二十七系数的一参数普通回填

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 原范围及本篇增量

继续原三邻 K4、u0、零点分歧图。完整位置环、三实际邻点的排序、权与物理尺度全部保留。

引用：

- [邻值一参数与完整共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-one-neighbor-parameter-and-full-original-scale.md)；
- [全部二十七物理系数及共同三次尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
- [真实 D 尺度及完整原误差](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-scale-linear-recovery-and-complete-original-errors.md)；
- [真实 D 列给出的 eta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-eta-unit-from-true-D-column-and-common-scale.md)，blob 94ba02cc70165e6babed61e2ce43a70b084b1cb6。

本篇新增的是**整个三个五次 polar**的显式一参数公式，而非只恢复三个邻值；同时给全部权、真实 D 尺度和全 H/P 的统一旧单位分母。它不声称一参数原图已空，也不把任何 θ 首项系数或其位置范数付款。

全文只有纯恒等式和有限差商，数学程序执行0次。旧3988、3971及其它已完成/冻结输入均不重做。

## 2. 同一位置与完整 theta 记号

沿实际帧
$\bar v(t)=v_{\rm hom}(1-t,\rho-st)$，
三个真实邻位置是同一完整三次的根 $t_i$，$i=A,B,C$。保全部根、排序、重数及原齐次无穷远。定义纯位置量

$$
f_i(t)=\frac{K(\bar v(t_i),\bar v(t))}{\kappa_i},
\qquad \kappa_i=K(\bar v_0,\bar v(t_i)),
$$

$$
f_D(t)=K(\bar v_5,\bar v(t)),\qquad
h_{ij}=\frac{K(\bar v(t_i),\bar v(t_j))}{\kappa_i\kappa_j},
\qquad
\tau_i=\frac{K(\bar v(t_i),\bar v_5)}{\kappa_i}.
\tag{1}
$$

$\kappa_i$ 的逆来自实际非零邻值和真实尺度；不是一个新的纯位置范数。$f_i(0)=1$，$h_{ii}=0$。

真实 $E_*/H_4$ 匹配给三个单位 $\ell_A,\ell_B,\ell_C$，满足

$$
\ell_A+\ell_B+\ell_C=0,\qquad
\sum_i\ell_i f_i(t)=t^4+\eta t^5
\quad\text{于原商}.
\tag{2}
$$

未取商时第二式保真实 $E_*$ 向量匹配和低 H 系数误差，见 §7。eta 的单位现在使用上引真实 D 列证明；它不是纯两行模型的任意预设。

设

$$
\mathcal J=\ell_A\theta^2+2\ell_C\theta+\ell_B,\qquad
\mathcal L=\ell_A\theta+\ell_B.
$$

$\theta,\theta-1,\mathcal J,\mathcal L$ 均已由原邻值和共同尺度普通付款。记

$$
V_A=\ell_A\theta(\theta-1),\quad
V_B=\ell_B(1-\theta),\quad
V_C=\ell_C\theta,\qquad v_i=V_i/\mathcal J.
\tag{3}
$$

这些是已刊的同三根恢复，不可独立另选三个 v。

为写权，定义完整一次式

$$
\boxed{
\begin{aligned}
R_A&=(\ell_A+2\ell_B)\theta-\ell_B,\\
R_B&=\ell_A\theta-2\ell_A-\ell_B,\\
R_C&=\ell_A\theta-\ell_B,
\end{aligned}}
\tag{4}
$$

以及

$$
q_A=R_BR_C,\qquad q_B=R_AR_C,\qquad q_C=-R_AR_B.
\tag{5}
$$

注意 $R_A,R_B,R_C$ 不是其各个系数。它们的原付款来自整个 $v_i-1$：

$$
v_A-1=R_A/\mathcal J,\quad
v_B-1=-\theta R_B/\mathcal J,\quad
v_C-1=-(\theta-1)R_C/\mathcal J.
\tag{6}
$$

因此不反 $\ell_A+2\ell_B$ 或任何其它未知线性头。

## 3. 全部真实权及三个加权邻值

同一点的原 Frobenius 身份是

$$
a_i v_i(v_i-1)p'(v_i)=\xi,\qquad
p(X)=\prod_i(X-v_i),\quad \xi=-zR/2.
$$

又有 $\prod_i(v_i-1)=2\xi$ 及
$\ell_i p'(v_i)=\mathcal L^2v_i/\mathcal J$。
直接代入 (3)、(6)，给

$$
\boxed{
\begin{aligned}
a_A&=\frac{\mathcal J R_BR_C}
 {2\ell_A\mathcal L^2\theta(\theta-1)},\\
a_B&=-\frac{\mathcal J R_AR_C}
 {2\ell_B\mathcal L^2(\theta-1)},\\
a_C&=-\frac{\mathcal J R_AR_B}
 {2\ell_C\mathcal L^2\theta}.
\end{aligned}}
\tag{7}
$$

特别出现完整低式

$$
\boxed{a_i v_i=\frac{q_i}{2\mathcal L^2}.}
\tag{8}
$$

全部分母是旧单位。式(7)没有新的 $v_i-1$ 分母，但原范围仍保 (6)，不因此把其零面添进原图。

由 $\ell_C=-\ell_A-\ell_B$ 直接相乘，有

$$
q_A+q_B+q_C=\mathcal L^2,
\tag{9}
$$

与真实一矩 $\sum_i a_iv_i=1/2$ 一致。三矩的普通逆来源仍是已刊共同三根 Lagrange 身份，不用 (9) 单独替代其它两矩。

## 4. 整个三 polar 的显式低 theta 形式

真实三个归一化邻 polar 是

$$
Q_i(t)=v_i f_i(t)
=A_{\rm pol}(t)+v_iB_{\rm pol}(t)+(v_i^2-v_i)C_{\rm pol}(t).
\tag{10}
$$

由同一完整三次的 Lagrange 插值，

$$
C_{\rm pol}=\sum_i\frac{v_if_i}{p'(v_i)},\quad
B_{\rm pol}=\sum_i\frac{v_i^2f_i}{p'(v_i)},\quad
A_{\rm pol}=z\sum_i\frac{f_i}{p'(v_i)}
\quad\text{于原商}.
\tag{11}
$$

这里 B 的未取商 $e_1-1$ 误差在 §7 明列。

以共同尺度及 (2)–(3) 代入，得到三个**完整五次多项式**：

$$
\boxed{
C_{\rm pol}(t)=\frac{\mathcal J}{\mathcal L^2}(t^4+\eta t^5),
}
\tag{12}
$$

$$
\boxed{
B_{\rm pol}(t)=
\frac{
-\ell_A^2\theta(1-\theta)f_A(t)
+\ell_B^2(1-\theta)f_B(t)
+\ell_C^2\theta f_C(t)}
{\mathcal L^2},
}
\tag{13}
$$

$$
\boxed{
A_{\rm pol}(t)=
\frac{\ell_A\ell_B\ell_C\theta(1-\theta)}
 {\mathcal J\mathcal L^2}
\{f_A(t)-\theta f_B(t)-(1-\theta)f_C(t)\}.
}
\tag{14}
$$

它们使用同一 t、同三位置根，不是逐系数任意拟合。$B_{\rm pol}(0)=1$ 由 (9) 同类二次恒等式直接给；A、C 在0的值为零。原分歧使三个 $f_i'(0)$ 同为 omega，故准确保 $B_1=\omega$ 与 A 的低阶原误差。

(12) 还将真实 $C_4\mathcal L^2=\mathcal J$ 和
$C_5=\eta C_4$ 同时回填。由于 eta 已付，两系数皆为单位，但其它系数/单头不因此付款。

## 5. 三角迹与真实 D 尺度的完整一参数式

取

$$
\mathscr T(\theta)=
\sum_{i<j}q_iq_jh_{ij}.
\tag{15}
$$

每个 $q_i$ 对 theta 至多二次，因此 $\deg_\theta\mathscr T\le4$；这里只是上界，保全部降次与头零。由 (8) 及真实形状 Gram
$M_{ij}=v_iv_jh_{ij}$，

$$
\boxed{\Lambda_\triangle=
\sum_{i,j}a_ia_jM_{ij}
=\frac{\mathscr T}{2\mathcal L^4}.}
\tag{16}
$$

上引 D 尺度稿已由完整原 Nw 和旧 $n,d,R,\delta_{\rm sc},g_D$ 付款 $\Lambda_\triangle$，所以**整个实际 $\mathscr T$** 是单位。这不是支付它的最高系数，也不是支付其未知位置范数。

为写 n、d、R，令

$$
\begin{aligned}
\mathscr E&=2\ell_A\ell_B\ell_C\theta(\theta-1),\\
\mathscr N&=\ell_A(\ell_B-\ell_C)\theta
            +\ell_B(\ell_C-\ell_A),\\
\mathscr D&=\mathscr E-\mathcal J\mathscr N,\qquad
\mathscr R=2\mathcal J\mathscr N-\mathscr E .
\end{aligned}
\tag{17}
$$

原三次系数 $2nz=\sum_{i<j}v_iv_j$ 与 (3) 给

$$
\boxed{
n=\frac{\mathcal J\mathscr N}{\mathscr E},\quad
d=\frac{\mathscr D}{\mathscr E},\quad
R=\frac{\mathscr R}{\mathscr E}.
}
\tag{18}
$$

因此 $\mathscr E,\mathscr N,\mathscr D,\mathscr R$ 全由原单位的**准确完整像**付款。没有反它们的系数或删掉最高次降落。

上一短稿的真 D 列和共同尺度给

$$
g_D=\frac{\mathcal J}{\mathcal L^2}\eta.
$$

把 (16)、(18) 代入完整 Nw 恢复

$$
\delta_{\rm sc}=-\frac{2n\Lambda_\triangle}{dR g_D},
$$

得到

$$
\boxed{
\delta_{\rm sc}=
-\frac{\mathscr N\,\mathscr T\,\mathscr E}
 {\mathscr D\,\mathscr R\,\eta\,\mathcal L^2}.
}
\tag{19}
$$

分子对 theta 至多7次，分母至多8次；这些上界只描述输入，不是排除零头的理由。全部分母已有原付款。

真实第四 polar 为

$$
Q_D(t)=\delta_{\rm sc}f_D(t).
\tag{20}
$$

它的尺度在 (19) 已由原 Nw 恢复，不是为了拟合其它三条 polar 任意指定。

## 6. 全矩阵、全27及共同三次尺度的回填

用 (3)、(7)、(18)–(20) 构造

$$
M_{ij}=v_iv_jh_{ij},\quad
M_{iD}=\delta_{\rm sc}v_i\tau_i,\quad M_{DD}=0,
$$

$$
D_M=M\operatorname{diag}(a_A,a_B,a_C,d),\quad
\mathbf d_M=D_M1,\quad F_M=\tau\mathbf d_M/2.
\tag{21}
$$

这些仍是完整真实形状矩阵。具体三角低迹也可直接写为

$$
(\mathbf d_M)_i
=v_i\left\{\sum_j\frac{q_j}{2\mathcal L^2}h_{ij}
                +d\delta_{\rm sc}\tau_i\right\},
$$

$$
(\mathbf d_M)_D=\delta_{\rm sc}\sum_i\frac{q_i\tau_i}{2\mathcal L^2},
\qquad
F_M=\frac{\Lambda_\triangle}{2}
+d\delta_{\rm sc}\sum_i\frac{q_i\tau_i}{2\mathcal L^2}.
\tag{22}
$$

对 $r=1,2,3$，完整三邻矩多项式为

$$
\boxed{
\tau_\triangle Q(t)^r
=\frac{\sum_i q_iV_i^{r-1}f_i(t)^r}
 {2\mathcal J^{r-1}\mathcal L^2}.
}
\tag{23}
$$

再加真实 D 项 $d\delta_{\rm sc}^rf_D(t)^r$，得到完整四活动迹，不遗漏非邻活动点。

按原公式

$$
P(Q)=\tfrac12\tau Q^3-\tfrac32(\tau Q)(\tau Q^2)+(\tau Q)^3,
$$

$$
N_M(Q)=\tfrac12\tau((\mathbf d_M-F_M)Q^2)
-\tau Q\,\tau(\mathbf d_MQ)
+F_M(\tau Q)^2+\tfrac14\tau(QD_MQ),
\tag{24}
$$

恢复的是完整十六和十一系数，不从若干节点评价推断其余系数。原六 mean 也仍用真实 M 的四活动式及零点式，按上引全六向量普通逆回填。

保相对共同尺度 $\lambda_{\rm sc}$，所有27原系数为

$$
F_P(t)=\lambda_{\rm sc}^3P(Q(t))+R_0(t)^3,\qquad
F_H(t)=2\lambda_{\rm sc}^3N_M(Q(t))+R_0(t)^2.
\tag{25}
$$

共同真实 A 节点给
$E_A=\lambda_{\rm sc}^3P(M_A)+v_A^3$。上引完整普通替换仍为

$$
C_P=v_A^3P(Q)-P(M_A)R_0^3,\quad
C_H=2v_A^3N_M(Q)-P(M_A)R_0^2,
$$

$$
(F_P\text{全部系数},F_H\text{全部系数})
=(E_A,C_P\text{全部系数},C_H\text{全部系数})
\tag{26}
$$

于准确旧单位局部化环内；双向乘子沿原稿，不新增节点 N 的逆。

真实 gammaD、gammaw 与 gamma 的恢复/定义误差继续保留。参数 (19) 不消去共同三次尺度，也不把某个位置向量换成任意比例。

## 7. 取商前的全部普通运输

说明 (7)–(26) 的未取商来源，避免将漂亮的参数公式冒作自由环中的字面恒等。

记

$$
g_1=e_1(v)-1,\quad g_2=e_2(v)-2nz,\quad
g_3=e_3(v)-z,\quad
F_i=a_iv_i(v_i-1)p'(v_i)-\xi.
$$

有字面

$$
\prod_i(v_i-1)-2\xi=g_3-g_2+g_1.
$$

因此权的准确误差是

$$
\boxed{
2v_i(v_i-1)p'(v_i)
\left(a_i-\frac{\prod_{j\ne i}(v_j-1)}{2v_ip'(v_i)}\right)
=2F_i-(g_3-g_2+g_1).
}
\tag{27}
$$

全部分母都是旧邻值/差单位。

记原 theta 误差 $E_i^v=\mathcal Jv_i-V_i$，共同尺度误差

$$
E_i^{\rm sc}=\ell_i p'(v_i)
              -(\mathcal L^2/\mathcal J)v_i.
$$

它们在已刊一参数稿具有完整原乘子。将实际 $v_i$ 依固定 A、B、C 次序换成 (3)，每个差都用 $E_i^v/\mathcal J$ 和有限多项式差幂返回；已付分母的倒数差乘回同两个已付分母。没有除 $v_i-V_i/\mathcal J$。

真实插值在未取 $g_1=0$ 前是

$$
C_{\rm pol}=\sum_i\frac{v_if_i}{p'(v_i)},\quad
B_{\rm pol}=\sum_i\frac{v_i^2f_i}{p'(v_i)}-g_1C_{\rm pol},
\quad
A_{\rm pol}=e_3(v)\sum_i\frac{f_i}{p'(v_i)}.
\tag{28}
$$

所以 (11) 的误差准确为 $-g_1C_{\rm pol}$ 和
$g_3\sum_i f_i/p'(v_i)$，不能把它们删成未取商恒等。

定义真实匹配误差

$$
E_H(t)=\sum_i\ell_if_i(t)-(t^4+\eta t^5).
$$

它来自同一 $E_*/H_4$ 的全部向量/低系数来源，不是外部 H 点值。于是 (12) 有明确完整标签

$$
\boxed{
C_{\rm pol}-\frac{\mathcal J}{\mathcal L^2}(t^4+\eta t^5)
=\frac{\mathcal J}{\mathcal L^2}
\left(E_H-\sum_i\frac{f_iE_i^{\rm sc}}{p'(v_i)}\right).
}
\tag{29}
$$

(13)、(14) 同样由 (28)、(29) 及 $E_i^v$ 的有限乘积运输得到；每个参数分母都已在 §2–5 付款。

原 n 恢复还保 $g_2,g_3$：先
$n-e_2(v)/(2z)=-g_2/(2z)$，再按 (3) 与
$e_3(v)-z=g_3$ 返回 (18)。原 d、R 仅是 n 的定义。

最后 (19) 的差先用 D 尺度稿的完整身份

$$
\delta_{\rm sc}
+\frac{2n\Lambda_\triangle}{dR g_D}
=\frac{E_{\rm mom}-4N_w}{zdR g_D},
\tag{30}
$$

再用 (16)、(18) 和真 D 列稿
$(\mathcal L^2/\mathcal J)g_D-\eta$
的完整共同尺度误差。这里保原 $N_w$、$E_{\rm mom}$、gamma 插值差及 D 行来源；不把 $N_w$ 简写成未经付款的零。

所有后续 M、mean、P、N 和 (26) 的差都是这些已显示恢复差的有限普通差商。原节点之外没有增加非原偏导。

## 8. 一个只含真旧单位的统一分母

为后续完整输入保一个可审的统一正乘，定义

$$
\boxed{
\mathscr U_\theta=
2\ell_A\ell_B\ell_C\theta(\theta-1)
\mathcal J\mathcal L^2\eta\,\mathscr D\,\mathscr R.
}
\tag{31}
$$

每一个因子均有上述准确原单位来源；不含未知最高系数或位置范数。纯位置的 $\kappa_i$ 等逆继续在原位置基底中按原尺度付款，不隐藏在新 theta 单位里。

在该基底上，$v_i,a_i,d,\delta_{\rm sc},Q_i,Q_D$ 的每个分母都整除 $\mathscr U_\theta$ 的一个固定倍数；常数有理单位不影响。更具体地，把它们统一写成分母 $\mathscr U_\theta$ 后，逐个原乘法给安全界：

$$
\begin{array}{c|c}
\text{原量}&\text{足以清分母的幂}\\ \hline
M_{ij}&2\\
(D_M)_{ij},(\mathbf d_M)_i&3\\
F_M&4\\
P(Q)&6\\
N_M(Q)&8\\
P(M_A)&9\\
C_P&9\\
C_H&11
\end{array}
\tag{32}
$$

例如 $F_M(\tau Q)^2$ 的分母至多八次，故 N 的 D 项和其余项全部受控；没有把 N 当作只含 P 的一个值。活动 mean 至多七次，$Q_2$ 至多八次，零点 mean 至多四次。

所以字面旧单位 $\mathscr U_\theta^{11}$ 足以清掉全部所显示的尺度消去原值、$E_A$ 系数及归一化 mean 的分母。这里给的是这些原值的统一上界；逐层展开的普通原乘子仍须合并后清其实际分母，不能仅据表(32)预报其最终分母也为十一幂。例如真实尺度逆的原标签可能另含已经付款的 $\mathscr T$。任何后继输入都须保全这些实际分母及全部未付参数头/常数域。

## 9. 当前范围

本篇把同一物理图写成完整的一参数 theta 回填：纯位置与三真实根保在原基底，权、全部三 polar、D 尺度和完整 H/P 都有原普通误差。

它不宣告 theta 图为空，不宣告某个 theta 多项式为首一，不把 $\mathscr T$、$\mathscr D$、$\mathscr R$ 的任何系数变成单位。整个原二十七系数和六 mean 仍须联合施加；必要的位置有限性不代替这一步。

所有工作是新原来源的纯整理。没有执行新的 FIRST，也没有续任何旧计算尾。
