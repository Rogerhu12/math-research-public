# R150：唯一 2+2 两参数图的完整块交换同构与一个固定原图的覆盖

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：纯证明；没有数学程序执行，没有改变已完成的 D³=4 首次来源。

## 1. 原标签交换与真实尺度

使用[原 conic 两图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-original-conic-two-chart-rational-model.md)和[六同点节点／立方尺度模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-six-original-node-scalars-and-cubic-scale-recovery.md)。

记 $\Pi$ 为活动标签的置换

$$
(A,B,C,D_{\rm pt})\longmapsto(C,D_{\rm pt},A,B).
$$

孤立零点 w 不移动。活动权、物理位置和各自的实际尺度随标签一起置换；这是原模型的真自同构，不是只对某些 Gram 参数的形式换元。

原内部加权边 $\alpha,\beta$ 互换。因此

$$
g=\frac{\alpha-\beta}{2}\longmapsto-g,\qquad
t=\frac{\alpha+\beta}{\alpha-\beta}\longmapsto-t.
\tag{1}
$$

物理 m 不变，所以归一尺度 $M=m/g$ 变为 $-M$。同时

$$
X\leftrightarrow Y,\quad h\leftrightarrow k,\quad
z\mapsto-z,\quad H=hkz\mapsto-H,\quad d=Y-X\mapsto-d,
$$

$$
r=X+Y-32,\quad D,\quad\eta,\quad L=t^2-1
\quad\hbox{不变},\qquad
\rho=\frac{4D^2}{Ld}\mapsto-\rho .
\tag{2}
$$

这些式子直接来自原定义。特别不能只改变 t 而保留 rho、g 或原行归一不动。

## 2. 完整 P、N 与所有原误差的符号

原未归一 G 仅按 $\Pi$ 置换。因 g 同时变负，归一矩阵满足

$$
\widehat G'\;=\;-\Pi\widehat G\Pi^{-1}.
\tag{3}
$$

真 $\widehat D,\boldsymbol d,f$ 都相应变负并置换。由完整原型定义，对任意向量 Z 有

$$
P'(\Pi Z)=P(Z),\qquad N'(\Pi Z)=-N(Z).
\tag{4}
$$

P 是归一行变量的齐次三次型，N 对行变量二次而对完整归一 G 一次。把真正原行
$\widehat G'_{i\bullet}=-\Pi\widehat G_{\Pi^{-1}i,\bullet}$
代入，得到

$$
p_i'=-p_{\Pi^{-1}i},\qquad
n_i'=-n_{\Pi^{-1}i},\qquad T_N'=-T_N .
\tag{5}
$$

归一原零点值为 $u'=-\Pi u$。于是四 mean 按 $\Pi$ 置换、不变号，而

$$
C'=-\Pi C,\quad H'=-\Pi H,\quad
J_0'=-J_0,\quad E_w'=E_w,\quad P_w'=-P_w,\quad N_w'=-N_w.
\tag{6}
$$

其中 $J_0=\tau u-M$。所有原理想的变换系数均为已付常数单位。完整最高 P、全部 H 系数和真实极式附加方程也由同一个活动标签置换运输；没有将非原参数微分添进原条件。

## 3. 两个 conic 图上的同一个 D,s

仍记 $F_c=D^3-4$。真实 D³=4 全面已由唯一首派普通返回 1 关闭，故本篇以下在整个剩余原图中使用 $F_c$ 单位。

两图的定义是

$$
v_\varepsilon=t-\frac{2\varepsilon}{D},\qquad
w_\varepsilon=\rho-\frac{\varepsilon D}{2},\qquad
s_\varepsilon=\frac{w_\varepsilon}{v_\varepsilon},
\qquad \varepsilon=\pm1.
\tag{7}
$$

$(v_+,v_-)=1$，所以它们确实覆盖原参数图。将 (1)–(2) 与 $\varepsilon\mapsto-\varepsilon$ 一起施行：

$$
v_{-\varepsilon}'=-v_\varepsilon,\qquad
w_{-\varepsilon}'=-w_\varepsilon,\qquad
s_{-\varepsilon}'=s_\varepsilon.
\tag{8}
$$

因此原块交换在两个图之间保持同一个 D 和同一个 s。它与同一标号点在两图重叠处的 Möbius 换坐标不同；不能把两种操作混淆。

置

$$
C(D,s)=Ds^2-2s+D^2/4,\qquad
B(D,s)=2s^2-D^2s+D/2.
$$

两个图的恢复

$$
t_\varepsilon=\varepsilon B/C,\qquad
\rho_\varepsilon=\varepsilon\left(D/2-\frac{F_cs^2}{DC}\right)
\tag{9}
$$

与 (8) 完全一致。未取商版本
$E_\varepsilon=v_\varepsilon C+\varepsilon F_cs/D$
变为 $-E_\varepsilon$；其 ordinary 原乘子没有丢失。

所有已付原单位像也按同一置换运输。尤其原物理 F 即使为零也按其真实尺度变换；本篇从未反演它。

## 4. 六个真标量的完整有符号置换

沿用六标量稿：

$$
S_i=2n_i^3-T_Np_i^2,\quad
\Lambda=\prod_i(2n_i),\quad
V_i=p_i\prod_{j\ne i}(2n_j).
$$

由 (5) 逐项得

$$
S_i'=-S_{\Pi^{-1}i},\qquad
\Lambda'=\Lambda,\qquad V'=\Pi V.
\tag{10}
$$

注意 V 中恰有一个 p 和三个 n，故四个负号相消。若误把 V 判为奇，第一零矩的运输就会错误。

按固定次序

$$
\mathcal F=(F_{A0},F_{A1},F_{B0},F_{B1},F_M,F_N),
$$

其中前四项是相应 S 的平均与 h/k 倍差，
$F_M=\tau V-\Lambda/2$、$F_N=N(V)$，完整变换是

$$
\boxed{
\mathcal F_-=
(-F_{B0,+},-F_{B1,+},-F_{A0,+},-F_{A1,+},
F_{M,+},-F_{N,+})
}
\tag{11}
$$

作为同一纯 $(D,s)$ 基环中的普通有理式成立。真实权代数中的两个 h/k 根也一起交换；没有单独选择某个嵌入。

同一个尺度三次

$$
q_M=M^3+T_N/2
$$

变为 $-q_M$。所以 (11) 与 $M\mapsto-M$ 还运输六标量稿的全部反向节点恢复，而非只保六个必要值。

## 5. 对一个固定原 FIRST 的准确意义

可以把一个真正新首次输入固定在 $\varepsilon=+1$，但必须：

1. 在这个图中形成同一个完整 G、P、N 的全部六值；
2. 对所有参数头和原单位实际像按普通分母记账；
3. 说明所得结论在此图的准确覆盖与未返零面；
4. 用 (6)、(8)、(11) 将已经实际返回的普通证书运输到 $\varepsilon=-1$。

这不是“任选一个 conic 根”。另一个图由原图的严格自同构覆盖，所有物理位置、真实尺度、节点标签、单位像和 nil 厚度都一起运输。

例如若整个正图返回原单位，令原全理想为 I。由局部化的定义，存在有限正整数 r，使 $v_+^r\in I$；全负图同样得到 $v_-^r\in I$。因 $v_--v_+=4/D$ 已是旧单位，二项式

$$
(v_--v_+)^{\,2r-1}
$$

的每一项都被 $v_+^r$ 或 $v_-^r$ 整除。这给完整原全图的普通单位组合，保全部厚度，不需要点集 Nullstellensatz。

若正图仅返回一个参数覆盖或一般域必要式，则负图只能得到 (11) 运输的同等范围。未知参数零面、未返字段和任何原重数均须同样保留；不得从图之间的同构升级实际输出。

本篇没有形成或执行新的 gcd、resultant、秩计算或因式域。新增结论是完整原块交换的 (3)–(6)，以及固定纯 $(D,s)$ 下的真六标量有符号同构 (11)。
