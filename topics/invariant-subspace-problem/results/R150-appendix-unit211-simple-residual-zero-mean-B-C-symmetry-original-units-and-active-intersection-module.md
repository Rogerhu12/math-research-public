# unit211：单简单活动余根的 B/C 普通置换、两面均值单位与完整活动交模

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序执行 0 次。** 本文在同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、原单位点在曲线上、准确 $e=2$ 的完整原环中工作。它把刚完成的整个 HBx0 原排除运输到 C，并给出两个单活动面的准确单位范围，以及整个活动交模中真实迹截面的普通逆。

这里的结论不关闭 $H(B)=0,\ \tau(g_B)\ne0$ 或其 C 对称图，也不关闭没有活动余根的图。$H$ 在外部可以重根，跨图幂零厚度始终保留。

## 1. 原来源与当前登记

本篇使用：

1. [整个 HBx0 的原五次极式与六个 Hermite 条件](R150-appendix-unit211-entire-single-B-zero-mean-original-quintic-polar-six-Hermite-exclusion.md)，最终排版修订 blob **2edd1204d15de7f27c117bcd345cdb37890433cd**。该证明给同一个原临界理想中的普通等式 $(I,H_B,x_B)=(1)$，包含全部原单位付款和 R 标准图回升。
2. [整个单 A 余根的原 jet、二次核心与节点迹排除](R150-appendix-unit211-entire-single-A-residual-original-jet-quadratic-core-and-full-node-trace-unit-exclusion.md)，blob **0d2b7a18a8df149fcda46248199bfeadc5c898d6**，4004，给 $(I,H_A)=(1)$。
3. [活动余根 A–B、A–C 原碰撞排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob **8b0328b6863636c22d7c389dbd661994699b132d**；特别是原 §2(15) 的 $(H_i,H_i')=(1)$、§3(17) 的完整 N 一次系数来源，以及真实双点 mean。
4. [B–C 活动余根原排除与交模](R150-appendix-unit211-exact-double-ruling-B-C-residual-original-exclusion-and-cyclic-active-intersection-module.md)，blob **3e6458d55ce1116f9086c3909d5c8ed3f5a179a2**，3980，§7–8 给 $(I,H_B,H_C)=(1)$ 和原交模 $\mathscr R/(H_A^2H_BH_C)$。
5. [准确 e2 的原接触分类](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob **4f4261aa4a1ffd99e6313e23381f521b56f47685**，及 [有序 R/Z 的固定 K 运输](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，blob **394ab47f22ba38224dde9e81e7227b3410bb6d2e**，用于范围、所有无穷远和实际值尺度。

查重使用了当前已刊 open，blob **939e7f2444849007c59f41ef535d13f00d9f69d2**，以及其 4062 前完整快照 **f93941ee687a0a367d46f62cfe846f7e900806b4**。本篇只沿上述同图 ordinary 结果合成；旧 W、旧零迹坐标和别的 unit211 分支的同名单位没有移入。

令 $\mathscr R_0$ 为同一原几何定义环及其已付单位局部化，$I$ 为完整原梯度理想，$\mathscr R=\mathscr R_0/I$。原迹为
$$
\tau(v)=av_0+dv_1+bv_B+cv_C,\qquad a+b+c=1,
\tag{1}
$$
其中 $d,b,c$ 是原单位。本文先使用未做 $p=d=1$ 的原坐标，以便准确说明置换和原归一化来源。

记
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},
\qquad
W_\tau=
\begin{pmatrix}
a&d&0&0\\
d&0&0&0\\
0&0&b&0\\
0&0&0&c
\end{pmatrix},
\quad D=GW_\tau .
\tag{2}
$$
四行记为 $g_A,g_1,g_B,g_C$，$g_1$ 始终为真实 double germ。设
$$
x_B=\tau(g_B),\qquad x_C=\tau(g_C),\qquad H_i=H(i).
\tag{3}
$$

## 2. B/C 是同一原系统的显示普通自同构

令 $\Pi$ 为交换第 B、C 坐标而固定双点两个坐标的置换矩阵。完整变量置换为
$$
B\leftrightarrow C,\quad b\leftrightarrow c,\quad
p\leftrightarrow q,\quad s\leftrightarrow t,
\tag{4}
$$
并交换两简单点的实际 value 尺度与零行值。$A,R,Z,a,d,r,l$ 不变，原 K 本身不变。准确有
$$
G^\iota=\Pi G\Pi^{\mathsf T},\quad
W_\tau^\iota=\Pi W_\tau\Pi^{\mathsf T},\quad
D^\iota=\Pi D\Pi^{\mathsf T}.
\tag{5}
$$
若 $v^\iota=\Pi v$、$\tau^\iota=\tau\circ\Pi^{\mathsf T}$，则
$$
\tau^\iota((v^\iota)^j)=\tau(v^j),\qquad
\mathbf d^\iota=\Pi\mathbf d,\qquad f^\iota=f .
\tag{6}
$$
故原完整多项式逐项满足
$$
P^\iota(\Pi v)=P(v),\qquad N^\iota(\Pi v)=N(v),\qquad
E^\iota(\Pi v)=E(v).
\tag{7}
$$
这里 N 的最后一项也准确运输：
$$
\tau^\iota\bigl((\Pi v)D^\iota(\Pi v)\bigr)=\tau(vDv).
$$
同一真实曲线四列变为 $\mathbf q^\iota=\Pi\mathbf q$，零截面与完整最高/第二梯度不变。两个简单点 mean 互换，双点 value 与 confluent mean 不变。全部原原子、非零条件、尺度和 germ 定义按照 (4)–(7) 运输。

实际 $g(T)=(T-A)^2(T-B)(T-C)$ 与同一 R ruling 的 H 在这个交换下不变；其值满足
$$
H_B^\iota=H_C,\qquad x_B^\iota=x_C.
\tag{8}
$$
如果 H 的某个旧代表仅规定到单位倍，则同步运输那个原单位；首一化后 (8) 字面成立。

这说明 $I^\iota=I$，而非仅两个自由 Gram 必要模型相似。原 HBx0 证明中的 $p=d=1$、共同曲线尺度和旧单位付款，全部是该证明的一部分。置换时运输这些付款来源，再在对应面使用其单位；没有提前在一般 HC 图反演旧 $q$、$f$、$\Lambda$ 或其它只在 HBx0 上成立的量。

## 3. 两个整个零均值面的普通排除与准确单位

把完整 HBx0 证书写为
$$
1=J_B^{(0)}+\alpha_BH_B+\beta_Bx_B,
\qquad J_B^{(0)}\in I .
\tag{9}
$$
(9) 的乘子由上述六 Hermite 原式及最后显示常数返回得到；所有旧单位已经按该稿末节普通回升。它不只是几何点上的排除。

对整个 (9) 施加 (4)–(8)，得到
$$
\boxed{
1=J_C^{(0)}+\alpha_CH_C+\beta_Cx_C,\qquad
J_C^{(0)}\in I,
}
\tag{10}
$$
其中每个 C 乘子就是对应 B 乘子的实际置换。于是
$$
\boxed{
(I,H_B,x_B)=(I,H_C,x_C)=(1).
}
\tag{11}
$$
这给准确的两个面内单位：
$$
\boxed{
x_B^{-1}=\beta_B\ \text{于 }\mathscr R/(H_B),\qquad
x_C^{-1}=\beta_C\ \text{于 }\mathscr R/(H_C).
}
\tag{12}
$$
在完整 $\mathscr R$ 内保留的是
$$
\beta_Bx_B=1-\alpha_BH_B,\qquad
\beta_Cx_C=1-\alpha_CH_C .
\tag{13}
$$
因此 (11) 不把 $x_B$ 或 $x_C$ 付成整个 e2 图的全局单位；更没有支付 $H_B$ 或 $H_C$。

若下一步在 $H_B=0$ 的完整原面上使用 $x_B^{-1}$，(13) 就是所需的原普通来源。同样，每一次除以 $x_C$ 都须限定于 HC 面或保留 (13) 的误差。

## 4. 保原 HA 平方厚度的活动交模

旧完整 Hermite CRT 给
$$
\mathcal C:=\mathscr R[T]/\bigl((T-A)^2(T-B)(T-C),H(T)\bigr)
\simeq \mathscr R/(H_A^2H_BH_C).
\tag{14}
$$
原 resultant 标签仍准确为
$$
\operatorname{Res}_T(g,H)=H_A^2H_BH_C .
\tag{15}
$$
这里的 $H_A^2$ 是真实双活动造成的厚度，不能在只知道 $H_A=0$ 的分量上任意改成一次。

在当前已刊整个 HA 原排除之后，$H_A$ 才在 $\mathscr R$ 中成为单位。于是 (14) 进一步普通同构为
$$
\mathcal C\simeq\mathscr R/(H_BH_C).
\tag{16}
$$
这一步仅去掉已经付款的单位因子 $H_A^2$；原 provenance (15) 保留。它并不使 resultant 本身成为单位。

旧整 BC 排除提供实际乘子
$$
\lambda_BH_B+\lambda_CH_C=1\quad\text{于 }\mathscr R.
\tag{17}
$$
所以在 $\mathcal C$ 中可取
$$
e_B^{\mathcal C}=\lambda_CH_C,\qquad
e_C^{\mathcal C}=\lambda_BH_B.
\tag{18}
$$
它们满足
$$
e_B^{\mathcal C}+e_C^{\mathcal C}=1,\qquad
e_B^{\mathcal C}e_C^{\mathcal C}=0,\qquad
(e_i^{\mathcal C})^2=e_i^{\mathcal C}.
$$
因此准确有
$$
\boxed{\mathcal C\simeq
\mathscr R/(H_B)\oplus\mathscr R/(H_C).}
\tag{19}
$$
这是整环 CRT，不是在含幂零的跨层厚化上随意选一个活动根。

结合 (13)、(18)，元素
$$
x_{\rm act}=e_B^{\mathcal C}x_B+e_C^{\mathcal C}x_C
$$
在整个活动交模上有显示 inverse
$$
\boxed{
x_{\rm act}^{-1}
=e_B^{\mathcal C}\beta_B+e_C^{\mathcal C}\beta_C.
}
\tag{20}
$$
乘开后，交叉项为零；剩余误差分别含
$e_B^{\mathcal C}H_B=\lambda_CH_BH_C$ 和
$e_C^{\mathcal C}H_C=\lambda_BH_BH_C$，故均为零。这里并未支付 $\mathscr R$ 中的整个乘积 $x_Bx_C$。

## 5. 同一实际迹截面在交模上的普通 inverse

保原曲线列及两个实际值尺度：
$$
g_B=\gamma_B\mathbf q(B),\qquad
g_C=\gamma_C\mathbf q(C),\qquad
\gamma_B,\gamma_C\in\mathscr R^\times.
\tag{21}
$$
定义真实迹截面
$$
\mu(T)=\tau(\mathbf q(T)).
$$
它是原截面的一个线性组合，未向任何新参数点增加 mean。由 (21)，
$$
\mu(B)=x_B/\gamma_B,\qquad
\mu(C)=x_C/\gamma_C.
\tag{22}
$$

原位置差为单位。在 $\mathscr R[T]/(g)$ 中，取真实 confluent 插值幂等元
$$
E_B(T)=\frac{(T-A)^2(T-C)}{(B-A)^2(B-C)},\qquad
E_C(T)=\frac{(T-A)^2(T-B)}{(C-A)^2(C-B)}.
\tag{23}
$$
它们在 A 的 value 和一 jet 均为零，在 B/C 的 value 分别为 $(1,0)$ 与 $(0,1)$。所有 Hermite 除法均以首一 g 进行。

在 A 的局部双点块，$H(A+\epsilon)=H_A+H_A'\epsilon$ 的 inverse 准确为
$$
H_A^{-1}-H_A'H_A^{-2}\epsilon\pmod{\epsilon^2}.
\tag{24}
$$
所以该块在再施 H 后为零，完全符合 (14)–(16)；并没有以约化点集删除它。

于是整个 $\mathcal C$ 中，实际 $\mu(T)$ 的 inverse 是
$$
\boxed{
\mu(T)^{-1}
=\gamma_B\beta_BE_B(T)+\gamma_C\beta_CE_C(T).
}
\tag{25}
$$
B 块的乘积为 $\beta_Bx_B=1$，C 块的乘积为 $\beta_Cx_C=1$；A 块由 (24) 普通消去。所有其它差按首一 g 的 Hermite 除法和 (13) 返回原源。

等价地，在相同几何局部化的原多项式环中，
$$
\boxed{
\bigl(I,\ g(T),\ H(T),\ \tau(\mathbf q(T))\bigr)=(1).
}
\tag{26}
$$
(26) 只针对同时落在原活动除子和原 H 上的参数。它不表示 $\tau(\mathbf q(T))$ 在整个 H 的两根上都可逆；外部 H 根及其重数没有被 (26) 删除。

## 6. 下一准确开放面

上述 ordinary 结果把准确 e2 的活动交问题缩为：

- 单 HB 面中 $x_B$ 为原单位，保留全部原 P/N、四个活动/confluent mean、固定 K、真实尺度及所有未付 Gram 头；
- 单 HC 面是其精确 B/C 置换，$x_C$ 为原单位；
- $H_AH_BH_C$ 全非零的无活动余根图仍保留，H 的外部双根也仍保留。

由于 HA 已付，HB 与 HC 不能同时取零，但 (17) 本身不排除两个值都为单位的图。没有普通证书把无活动图删去，也没有把 (14) 的交模非零性当成原临界环非零性或有限长度结论。

更外层的 $e=1$ 整 étale 余三次、$Q(E)\ne0$ 以及未另完成的跨接触 nil/cross 图继续按原登记保留。已闭 e3/e4 或两个原 R 端点的结论不能替代这些范围。

本篇没有数学程序、预运行、理想基或有限域运算。B/C 交换、CRT、有限 Hermite 除法以及全部原单位回升都是显示的普通代数运输。
