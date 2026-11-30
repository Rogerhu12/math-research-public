# R150：一般曲率可逆 3+2 的完整原 Schur 三头覆盖与二阶最高源的全部误差

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序执行零次。** 本篇在同一个全单位 3+2 原图上，给完整四阶子式理想的三个显式生成头，保全部奇坐标及原 P0/P1 的平方误差。它不是只在 t=0 上的覆盖，不支付任意单个新头，也不排空一般 3+2。

## 1. 已有原来源和准确范围

使用已刊：

- [整个曲率零面原普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，正文 blob 978ae17addf57872faba01f964a00651e176065d。它仅在同一原 3+2 图支付 p。
- [完整二阶 P/N 与十行平方坐标来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 blob 55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8。其完整 P2 包含真实 T1 的贡献。
- [整个零奇 jet 面的双参数恢复与真实子式覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-two-parameter-original-recovery-and-full-rank-cover.md)，发表正文 blob 9563ee01e55ee977bab4765a1f10f302c5be20b5。该篇只把子式覆盖写在 t=0；本文保一般 t。
- [整个 Delta 边界的两原头普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，正文 blob 12ddb641d54b4d47450bb3ddd991435f0f6f1534。本文没有使用其任一个单头为单位。

真实规范 Gram 的顺序始终是 A0,A1,A2,B0,B1：
$$
G=
\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix},
\qquad \tau=(a,0,1;b,1),\quad a+b=1 .
\tag{1}
$$

原 u,A,c,p,κ,η 已付，但 x、各新头、t 或 V 都不被反演。保定义
$$
x=p+b+v,\qquad A=x^2-b/2-v,\qquad c=2x-1,\qquad D=a+h,
$$
$$
\ell=q+bw+r,\qquad U=\ell-xw,\qquad S=r-vw.
\tag{2}
$$
于是未取任何方程商就有
$$
q-pw=U-S.
\tag{3}
$$

## 2. 真实 I4(G) 的普通单位来源

六个原实际 Hermite 列 A0,A1,A2,B0,B1,B2 的矩阵记为 E6old。不同原支撑以及已付的真实 germ/列尺度，给有普通逆的完整合流评价矩阵；其在无穷远的换图也只是已付三角变换。保已刊规范 G=u^{-1}J^{\mathsf T}G_{\rm old}J，并把列变换延长为 J6=diag(J,1)。定义
$
\mathcal G_6
=u^{-1}J_6^{\mathsf T}E_{6,\rm old}^{\mathsf T}
 K E_{6,\rm old}J_6
=\begin{pmatrix}G&b_6\\b_6^{\mathsf T}&d_6\end{pmatrix}.
\tag{4}
$
其行列式准确为
$u^{-6}(\det J_6)^2(\det E_{6,\rm old})^2\det K$，是原单位。这里保公共 Gram 尺度，不选择 u 的平方根；J 中已刊 ρ 的完整自由扩张仍按原稿保留。这是已有实际六列来源，没有把 B2 当作另一原 mean 来源。

字面 bordered determinant 身份
$$
\det\mathcal G_6=d_6\det G-b_6^{\mathsf T}\operatorname{adj}(G)b_6
\tag{5}
$$
不需要 G 可逆。每个 adj(G) 条目都是四阶子式，det G 也由 Laplace 展开属于 I4(G)。因此 (5) 给
$$
I_4(G)=(1)
\tag{6}
$$
的普通组合，包括原 Gram 秩恰为4的情形。这里不以某个点集的秩断言代替 (5)。

## 3. 两次可逆合同给未取商的三个头

先重排为 A0,B0,A1,A2,B1。将后面三个基向量改为
$$
A_1'=A_1-wA_0,\qquad
A_2'=A_2-hA_0-pB_0,\qquad
B_1'=B_1-vB_0 .
\tag{7}
$$
除重排的符号外，变换为行列式1。逐内积给精确块分解
$$
G\ \sim\
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\oplus
\begin{pmatrix}
-2p&U-S&S\\
U-S&Z_G&W\\
S&W&k
\end{pmatrix},
\tag{8}
$$
其中
$$
Z_G=s-2ph,\qquad W=j-vh.
\tag{9}
$$

由于 p 已由原来源付款，再作
$$
A_2''=A_2'+\frac{U-S}{2p}A_1',\qquad
B_1''=B_1'+\frac{S}{2p}A_1'.
\tag{10}
$$
于是
$$
G\ \sim\
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\oplus(-2p)\oplus
\begin{pmatrix}Z^\#&W^\#\\W^\#&K^\#\end{pmatrix},
\tag{11}
$$
$$
\boxed{
Z^\#=Z_G+\frac{(U-S)^2}{2p},\quad
W^\#=W+\frac{(U-S)S}{2p},\quad
K^\#=k+\frac{S^2}{2p}.}
\tag{12}
$$
这些式子尚未使用 P0/P1/N1/E1 或 Delta，也没有把 w 置零。

前三维块的行列式为 2p。取含前三行、前三列的四阶子式，分别得到 2p 倍的 Z#、W#、K#；其它四阶子式逐项展开都属于三个头的理想。两次合同及其逆用有限 Cauchy–Binet 公式双向运输全部子式。因此，在只已付 p 的定义环上，
$$
\boxed{I_4(G)=(Z^\#,W^\#,K^\#).}
\tag{13}
$$
例如对变换矩阵 B，
$$
\det(B^{\mathsf T}GB)_{I,J}
=\sum_{|L|=|M|=4}\det B_{L,I}\det G_{L,M}\det B_{M,J}.
\tag{14}
$$
B 和 B 的逆都只有旧 p 的幂作分母，故 (13) 为普通理想等式，非根理想或支集等式。

也有字面行列式身份
$$
\det G=2p(Z^\#K^\#-(W^\#)^2).
\tag{15}
$$
没有由此反演右侧的二次式；实际 Gram 可以只有秩4。

## 4. 保 P0/P1 的全部平方误差后进入 V=t²

记 f=2P0。已刊完整一次最高源为
$$
\frac23P_1=2AU-cS+fw .
\tag{16}
$$
定义
$$
t=U/c,\qquad V=t^2,\qquad
\epsilon=S-2At=\frac{fw-\frac23P_1}{c},\qquad
\alpha=c-2A .
\tag{17}
$$
c 已付，ε具有显示的原 P0/P1 普通来源。准确有
$$
U-S=\alpha t-\epsilon,\qquad S=2At+\epsilon .
\tag{18}
$$

定义三个关于 V 一次的新头
$$
\boxed{
\mathcal Z=Z_G+\frac{\alpha^2}{2p}V,\qquad
\mathcal W=W+\frac{A\alpha}{p}V,\qquad
\mathcal K=k+\frac{2A^2}{p}V.}
\tag{19}
$$
式 (12) 与 (18) 给全部未取商误差：
$$
\boxed{
\begin{aligned}
Z^\#-\mathcal Z&=-\frac{\alpha t}{p}\epsilon
                         +\frac{\epsilon^2}{2p},\\
W^\#-\mathcal W&=\frac{(c-4A)t\epsilon-\epsilon^2}{2p},\\
K^\#-\mathcal K&=\frac{2At}{p}\epsilon
                         +\frac{\epsilon^2}{2p}.
\end{aligned}}
\tag{20}
$$
特别保了 ε²，没有把底环约化。

因此精确普通理想等式是
$$
\boxed{
(P_0,P_1,I_4(G))
=(P_0,P_1,\mathcal Z,\mathcal W,\mathcal K).}
\tag{21}
$$
连同原真实 (5)，在同一完整原来源商中给
$$
\boxed{(\mathcal Z,\mathcal W,\mathcal K)=(1).}
\tag{22}
$$
这里只支付整个三个头的覆盖。没有支付任一单头，也没有排除 V=0。

## 5. 同三个头中的完整 P2 及其普通误差

为明确真实奇 jet 没有被 Schur 变换删除，使用已刊完整二阶最高身份：
$$
\begin{aligned}
P_2-2wP_1-\frac{3f}{2}(h-w^2)
={}&3As+3(A-c/2)W+3pA(a-h)-9xp^2\\
&+3xU^2-3US .
\end{aligned}
\tag{23}
$$
它包含原 T1 的所有贡献，非仅用偶子代数取二阶系数。

先注意两个字面关系
$$
xc-2A=v-p,\qquad A-c/2=-\alpha/2.
\tag{24}
$$
故
$$
xU^2-US=c(v-p)V-ct\epsilon,
$$
$$
A Z^\#+(A-c/2)W^\#
=A Z_G+(A-c/2)W-\frac{c(U-S)}{4p}\epsilon.
\tag{25}
$$
把 (25) 代入 (23)，得到完整未取商身份
$$
\boxed{
\begin{aligned}
\frac{P_2}{3}
={}&A Z^\#+(A-c/2)W^\#+pAD-3xp^2+c(v-p)V\\
&+\frac{2w}{3}P_1+\frac f2(h-w^2)
+c\epsilon\left(\frac{U-S}{4p}-t\right).
\end{aligned}}
\tag{26}
$$
每个误差都已经由 (17) 返回原 P0/P1；不除 ε、U−S 或 t。

在准确 P0/P1 商内，(20)、(26)成为
$$
\boxed{
\frac{P_2}{3}
=A\mathcal Z+(A-c/2)\mathcal W+pAD-3xp^2+c(v-p)V.}
\tag{27}
$$
其中来自 Schur 三头的两个 V 修正项准确抵消，因为 A−c/2=−α/2；剩余 c(v−p)V 是真实 P2 本来具有的项，不能删除或把 v−p 付成单位。

## 6. 和现有 t0、Delta 及十来源模型的关系

当 t=0 时，(19)回到已刊 (ZG,W,k) 覆盖；这里只是核对同一原来源，没有重新宣称 t0 已被排除。一般 t 中，必须使用 (19)而非直接照搬 t0 三头。

在已刊 N1 恢复 w=−Ht/(pA) 之后，完整九个原偶源仍为 Ai+BiV。式 (19)同样全部在平方坐标基环中，因此 (22)可与那个十来源交理想及 Delta 两图一起使用；并不需要把 t 或 Delta 当作单位。

若把 p,b,v,e,k 等继续换为此前的原恢复式，则 (17)、(20)、(26)再按普通有限差幂运输。原 P0/E0/N0/P1/N1 的恢复误差已在所引正文逐项给出，分母只使用原已付 u,A,c,p,κ,η 及旧支撑尺度。原平方扩张 ρ²=κ 的完整自由基1,ρ保留；任何未来普通1都须沿该基取常数系数下降。

本篇完成的是：一般 p 可逆图的完整原四阶子式覆盖、全部 P0/P1 平方误差和真 P2 的准确三头表达。它不删除任一新头的零面、不声称整个3+2或普通不变子空间问题已完成，也没有执行任何数学程序或冻结尾重放。
