# unit211：三条真实 N 零对角行普通恢复标记 B/S，并把剩余 mean 回到同一位置基

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；研究数学程序、数学导入、AST、pilot 和执行次数均为 0。**
始终在同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图工作。

前篇的三个原零对角行现在给一条头为旧单位的线性行。它普通恢复
$M=\frac32(S-B)$，因而同时恢复实际标记点 B 与另一根 S。
这里没有从 H 的两个根中任选一个，也没有反新的线性头。
恢复后的三条 N 行、三个活动/confluent mean、原 $H(B)$、
全部 P/N 和实际固定 K 条件继续保留。
最后将真实乘法交换行与第4157条的整首一位置比值相接：
原 $1/b$ 满足首一二次，连同标记恢复给一个有全部原费用、
有理长度至多 144 的必要常数核心。这个界不计实际 K 位置与物理尺度，
不声称整个临界图有限或为空。

## 1. 原范围、旧付款和同一真实基

使用下列同范围完整原来源：

- 实际 pencil 剪切、倒数系数和同 B 权头：
  **08eb76e9fa76eca36be2ddeeff47796ede055e06**；
- 唯一原 N、J 除子与三个真实 mean：
  **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；
- $U_B-2m$ 与实际零点一 jet：
  **4ea378b02b8e66b43c14c2886008b45602d3b34a**；
- 原 B 节点、rest 总均值及 $H_g$：
  **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**，特别是 (10)–(15)；
- 原 J、B 行 value 和相等行值排除：
  **1d8f409cd1fecb9e998728b66004c48968c4b03f**，其中使用全图
  $\Sigma=2p+l-2x$ 的既刊付款，并保实际 p 尺度；
- 两个 trace-value 差及完整加权原迹：
  **beafd81fa116074175a26b351f53c325230c3d64**；
- 实际中心 $h=0$ 的完整厚面排除，第4152条：
  **6b608b2648659aa4359c80b08b83eea47d35df91**；
- 实际 rest 乘法、regular trace 和首一三十六次位置比，第4157条：
  **3515379a56f5c0375f46f15cce7749c5cc993a49**；
- 六个真实 N 系数、三零对角行及三个 mean，以下称六 N 稿：
  **d0c6ddf6ea46ab0af6168f4e5d270da91e4fab21**，尤其 (21)–(23)、
  (33)、(40)–(42)、(45)–(46)。

保原活动代数
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d_{\rm jet};b,c).
$$
令 $e=1-e_B$，rest 是实际双点 A 加 C。记
$$
n=1-b,\quad R_b=1-2b,\quad d_\circ=nR_b,\quad
g=g_B=(p,s_g;0,l),\quad x=\tau g,
$$
$$
s=\mathcal A e,\quad \Lambda=\tau^\circ s,\quad
\mathscr D=\Lambda-R_bx,\quad
\vartheta=\mathscr D/x,\quad 2F=x+\mathscr D .
\tag{1}
$$
$d_\circ$ 仅是度量系数，不是原 $d_{\rm jet}$。
$b,c,d_{\rm jet},n,R_b,x,\mathscr D,\Sigma$ 均有同图旧普通付款。
不把 $\Sigma=0$ 证明中的条件权或 p/l 归一值迁到整图。

沿两个前篇的同一真实中心及基，
$$
H(T)=T^2+hT+k,\quad S=-h-B,\quad
H_B=k-BS,\quad M=\frac32(S-B),
$$
$$
v_0=\lambda1,\quad v_3=\gamma e_B+\beta1+E_v,\qquad
(e,Y,W)
$$
是六 N 稿定义的实际 rest 基。特别
$$
g^\circ=\frac{x}{n}(e-Y)+\epsilon_g,\qquad
\tau^\circ Y=\tau^\circ W=0,
\tag{2}
$$
$\epsilon_g$ 的三个坐标有该稿 (17) 的完整原费用。

这里 Y 是 B 行的实际仿射归一。它与第4095条
$u_Z/U_B$ 的四维零行生成元不同。第4113条已付款 $l-p$，
但本文既不需要重新登记该结论，也不把它单独当作 $s_g$ 的逆。
后面的线性组合不要求先证明 Y 或 W 生成 rest。

## 2. 固定有限表与实际误差

沿第4157条定义
$$
\begin{aligned}
T_3&=F_3-2=3k(2\alpha+1)/e_F,\\
G_3&=hT_3/2,\\
H_3&=\frac{h^2T_3}{4}
-3\left\{\frac{h^2}{2}+e_F+(1+3\alpha)k\right\},\\
\Delta&=3h^2/4-3k-3e_F .
\end{aligned}
\tag{3}
$$
$J_3$ 仍按第4157条的完整三次矩定义。
整相位 $\Phi=\alpha^2+\alpha+1$ 保留。
由于
$$
(2\alpha+1)^2+3=4\Phi,
$$
$-(2\alpha+1)/3$ 是 $2\alpha+1$ 的普通逆代表，逆误差为
$4\Phi/3$。所以 $T_3$ 只用旧 $e_F,k$ 和整相位付款。
第4152条已付 h，故 $G_3=hT_3/2$ 也可用于本篇有限线性组合。
这只是已成付款的后继使用，不另登记生成元或新头结论。

主度量与两乘法矩阵为
$$
G_*=\operatorname{diag}(n,d_\circ,d_\circ\Delta),
$$
$$
M_Y^*=
\begin{pmatrix}
0&R_b&0\\
1&bF_3&bG_3\\
0&bG_3/\Delta&bH_3/\Delta
\end{pmatrix},\qquad
M_W^*=
\begin{pmatrix}
0&0&R_b\Delta\\
0&bG_3&bH_3\\
1&bH_3/\Delta&bJ_3/\Delta
\end{pmatrix}.
\tag{4}
$$
真实乘法 $M_Y,M_W$ 满足
$$
D_Y=M_Y-M_Y^*,\qquad D_W=M_W-M_W^*,
\tag{5}
$$
全部条目按第4157条 (22) 属于原 I。实际
$G_\tau-G_*$ 和全部二、三阶矩误差也按原稿保留。

记
$$
K_c=\Delta F_3H_3+G_3J_3-\Delta G_3^2-H_3^2,\qquad
A_{\rm com}=R_b\Delta^2+b^2K_c .
\tag{6}
$$
其完整原源是
$$
A_{\rm com}=
-\Delta\bigl([D_Y,M_W^*]+[M_Y^*,D_W]+[D_Y,D_W]\bigr)_{23}\in I.
\tag{7}
$$
没有将星号表在未取商环中先验当作交换代数。

为显示六 N 稿的全矩阵，在本篇临时记
$$
A_N=\frac b4\{R_b+(1+2b)\vartheta\},\quad
C_N=-\frac{bR_bT_3}{4},\quad
D_N=\frac{9bR_bk(\alpha+2)}4,\quad
B_N=\frac{b(1+2b)\vartheta M}{2}.
$$
这些是 $H_N^*/x$ 的标量，不是原算子或 polar 的新定义。准确
$$
\widehat H_N=
\begin{pmatrix}
2A_N&2A_N&B_N\\
2A_N&2(A_N+C_N)&B_N+hC_N\\
B_N&B_N+hC_N&
2(D_N-M^2A_N+MB_N+h^2C_N/4)
\end{pmatrix}.
\tag{8}
$$
实际完整 cross polar 矩阵满足
$H_N=x\widehat H_N+E_N$；
$E_N$ 是六 N 稿 (33) 的全部六系数误差，含真实 B 节点、
$U_B-2m$、$E_B,J_B$ 和原剪切误差。

令
$$
t_*=
\left(
\frac{n+(1+b)\vartheta}{2n},\
\frac{b\vartheta}{d_\circ},\
\frac{b\vartheta M}{d_\circ\Delta}
\right)^{\mathsf T},
$$
$$
\mathsf E_*=
\frac3n e+
\frac b{d_\circ}\left(F_3+\frac{H_3}{\Delta}\right)Y+
\frac b{d_\circ\Delta}\left(G_3+\frac{J_3}{\Delta}\right)W .
\tag{9}
$$
以下 $\mu_*,\mathfrak m_*$ 是 (4) 的有限主乘法表。
三个原零对角行是
$$
\boxed{
\mathbf L(\vartheta)=
\mu_*(G_*^{-1}\widehat H_NG_*^{-1})
-\mathfrak m_*(\mathsf E_*-2e,t_*).}
\tag{10}
$$
实际 rest kernel 的乘法像为零，包括 A 的双点 nil 项。
六 N 稿 (41)–(42) 给准确
$$
\boxed{
\mathbf L=
\mathfrak m(\epsilon_{\mathsf E},t_*+\epsilon_d)
+\mathfrak m(\mathsf E_*-2e,\epsilon_d)
+\delta\mathfrak m(\mathsf E_*-2e,t_*)-\epsilon_\mu.}
\tag{11}
$$
这里 $\epsilon_d,\epsilon_{\mathsf E},\epsilon_\mu$ 全沿该稿显示定义，
不以新的自由零对角条件代替原 K/Gram/germ 来源。
若把对角暂作独立变量，仍加回该稿的
$\mu(K_{\mathcal A})/(2x)$ 定义费用。
因此 (10) 的三个坐标是原 I 的普通成员。

## 3. 新线性头的付款恰来自旧 Sigma

定义只含位置矩和原 b 的标量
$$
a_M=1+2b-b\left(F_3+\frac{H_3}{\Delta}\right).
\tag{12}
$$
不从表达式外观把它当作非零头。令 $M_{\epsilon_g}$ 为
(2) 的实际误差元的乘法矩阵。由 (2) 的真实 regular trace，
$$
2p+l=\frac xn\{3-\operatorname{tr}M_Y\}
+\operatorname{tr}M_{\epsilon_g}.
$$
再用 (4)(5)，得到未取商身份
$$
\boxed{
a_M-\frac{n\Sigma}{x}
=\operatorname{tr}D_Y-\frac nx\operatorname{tr}M_{\epsilon_g}
=:\epsilon_a,\qquad
\Sigma=2p+l-2x.}
\tag{13}
$$
所以
$$
\boxed{
1-a_M\frac{x}{n\Sigma}
=-\epsilon_a\frac{x}{n\Sigma}\in I.}
\tag{14}
$$
这里只用第4113条沿原 p 尺度保留的全图 Sigma 单位。
不迁用 $\Sigma=0$ 面的特殊权，也不反 $1+2b$。

## 4. 三条 N 行的一条完整普通线性组合

定义字面行向量
$$
\mathfrak l=
\left(-\frac{H_3}{R_b\Delta G_3},\,
\frac1{bG_3},\,0\right).
\tag{15}
$$
它只是作用在 (10) 三个坐标上的有限系数行。
所有分母由 §1–2 的旧付款支持，不需要反某个实际 W 的 value。

直接从 (4) 有
$$
\begin{aligned}
\mathfrak l(e)&=-H_3/(R_b\Delta G_3),&
\mathfrak l(Y)&=1/(bG_3),&
\mathfrak l(W)&=0,\\
\mathfrak l(Y^2)_*&=(F_3-H_3/\Delta)/G_3,&
\mathfrak l(YW)_*&=1,&
\mathfrak l(W^2)_*&=0 .
\end{aligned}
\tag{16}
$$
特别，(8) 中全部 $M^2$ 项及 $D_N$ 项都被最后一个零杀掉。
这里没有先用 $H_B=0$，没有除 M 或任何三阶矩头。

置
$$
V_\Delta=\Delta F_3-H_3+\frac{h^2T_3}{2}.
\tag{17}
$$
本篇核心是以下完整字面身份：
$$
\boxed{
\begin{aligned}
K_M:={}&b\vartheta a_MhM
-R_b(R_b+\vartheta)\Delta
-b(R_b+2b\vartheta)V_\Delta\\
={}&d_\circ^2\Delta h\,\mathfrak l\mathbf L(\vartheta)
+\frac{2\vartheta}{T_3\Delta}A_{\rm com}.
\end{aligned}}
\tag{18}
$$
它在 (3)(4)(8)–(10) 的有限定义环中成立，
不先取 $\Phi,H_B,A_{\rm com}$ 或原 N 的商。

给出可逐项核查的短展开。记
$$
U=G_3^2/\Delta,\quad B_h=H_3/\Delta,\quad
V_s=F_3-B_h+2U/T_3 .
$$
由 (3)，$\Delta V_s=V_\Delta$。使用 (16) 收项后，
$$
\begin{aligned}
d_\circ^2G_3\,\mathfrak l\mathbf L
={}&\frac{b\vartheta a_MG_3}{\Delta}M\\
&-\frac{T_3}{2}
\{R_b(R_b+bV_s)+\vartheta(R_b+2b^2V_s)\}
-\frac{\vartheta}{\Delta^2}A_{\rm com}.
\end{aligned}
\tag{19}
$$
其中唯一用交换行整理的项是字面的
$$
b^2\left[
F_3^2-\frac{H_3^2}{\Delta^2}
+\frac{G_3(G_3+J_3/\Delta)}{\Delta}
\right]
=
b^2(F_3^2-F_3B_h+2U)
+\frac{A_{\rm com}}{\Delta^2}-R_b .
$$
将 (19) 乘 $2\Delta/T_3$，再用 $2G_3/T_3=h$，便是 (18)。
所以所有常数、交换误差的正号及头都可直接核对。

由 (7)(11)，$K_M\in I$。其 M 头
$$
b\vartheta a_Mh
\tag{20}
$$
是旧单位之积：b 原活动权，$\vartheta=\mathscr D/x$ 由第4113条，
$a_M$ 由 (14)，h 由第4152条。这里获得标记方向的真正线性恢复，
不是把三头覆盖选成某个泛型开部。

## 5. 旧 B 节点在本基中的准确 scalar 恢复

本节仅把已刊的 B 节点恢复运输到当前基，
用于把 (18) 的 scalar $\vartheta$ 也消掉；不重新登记其旧付款。

定义
$$
Q_{\rm sh}=h^2/2+e_F+(1+3\alpha)k,\qquad
J_{\rm sh}=h^2-e_F+(3\alpha-1)k .
\tag{21}
$$
有字面 $2\Delta+3Q_{\rm sh}=3J_{\rm sh}$。
令
$$
c_H=\frac{3b^2x^2T_3}{n^2\Delta},\qquad
H_g^*=c_HJ_{\rm sh},\qquad
P_B^*=-\frac{bR_bx^3T_3}{2n^2}.
\tag{22}
$$

这里的星值与实际 B 行有明确原误差。实际 rest 乘 g 的矩阵记为 $M_g$，
置
$$
G_g^*=\frac xn(I-M_Y^*),\qquad
E_g=M_{\epsilon_g}-\frac xnD_Y,\qquad
M_g=G_g^*+E_g .
$$
记
$$
\begin{aligned}
\epsilon_{\sigma_1}&=\operatorname{tr}E_g,\\
\epsilon_{\sigma_2}
&=\operatorname{tr}G_g^*\operatorname{tr}E_g
-\operatorname{tr}(G_g^*E_g)
+\frac{(\operatorname{tr}E_g)^2-\operatorname{tr}(E_g^2)}2,\\
\epsilon_H&=2x\epsilon_{\sigma_1}-\epsilon_{\sigma_2}.
\end{aligned}
\tag{23}
$$
在实际 dual rest 中，
$\sigma_1=2p+l,\sigma_2=p^2+2pl$ 是乘 g 的真正特征系数。
从 (4) 直接取特征系数给
$$
\boxed{
H_g=2(2p+l)x-(p^2+2pl)-4x^2
=H_g^*+\epsilon_H.}
\tag{24}
$$
核主项只需
$$
\operatorname{tr}M_Y^*=b(F_3+H_3/\Delta),\qquad
\sigma_2(M_Y^*)=b^2(F_3H_3-G_3^2)/\Delta-R_b
$$
与 (3)。不要求 M_Y 可分，不选择 A/C 的一个值根。

再令 $g_*=(x/n)(e-Y)$，
$\epsilon_2=\tau^\circ Y^2-d_\circ$、
$\epsilon_3=\tau^\circ Y^3-bd_\circ F_3$。
它们的全原源在第4157条 (17)(18)。准确
$$
\boxed{
\begin{aligned}
\epsilon_P:={}&P(g)-P(g_*)+
\frac{x^3}{2n^3}(3b\epsilon_2-\epsilon_3),\\
P(g)-P(g_*)&=
DP(g_*)[\epsilon_g]
+\frac12D^2P(g_*)[\epsilon_g,\epsilon_g]
+P(\epsilon_g),\\
P_B&=P_B^*+\epsilon_P.
\end{aligned}}
\tag{25}
$$
这里 P 仍取原四活动代数，g 与 gstar 的 B 坐标均为零。
因此没有把 rest 质量 n 改成全质量 1。

旧原 B 节点源完整为
$$
R_\Lambda:=\Lambda H_g-2R_bP_B\in I.
\tag{26}
$$
其具体 $N_B,P_B,J_B,Q_g$ 及 $U_B-2m$ 费用沿
8bfd426 (10)(11) 原字面式保留，不在这里重新约化。
由 (24)，$J_{\rm sh}$ 的逆误差是
$$
\boxed{1-J_{\rm sh}\frac{c_H}{H_g}=\frac{\epsilon_H}{H_g}\in I.}
\tag{27}
$$
这只是旧 $H_g$ 的同基像，不假设一个新的位置多项式非零。

定义不显含 B、S 或 vartheta 的主 scalar
$$
\vartheta_*=
-\frac{R_b(\Delta+3bQ_{\rm sh})}{3bJ_{\rm sh}} .
\tag{28}
$$
将 (22)(24)(25) 代入 (26)，得到准确
$$
\boxed{
\epsilon_\vartheta:=\vartheta-\vartheta_*
=
\frac{R_\Lambda-\Lambda\epsilon_H+2R_b\epsilon_P}
{x\,c_HJ_{\rm sh}}.}
\tag{29}
$$
其完整源只有前述旧普通标签。
$\vartheta_*$ 的付款明确为
$$
1-\vartheta_*\vartheta^{-1}
=\epsilon_\vartheta\vartheta^{-1}\in I.
\tag{30}
$$
没有按 $\Delta+3bQ_{\rm sh}$ 的根删面；它由 (29)(30) 支付。

## 6. 两个实际标记根的唯一普通恢复

置
$$
\mathcal A_M=b\vartheta_*a_Mh,\qquad
\mathcal B_M=
R_b(R_b+\vartheta_*)\Delta+
b(R_b+2b\vartheta_*)V_\Delta,
$$
$$
\boxed{
M_*=\mathcal B_M/\mathcal A_M,\qquad
B_*=-h/2-M_*/3,\qquad
S_*=-h/2+M_*/3.}
\tag{31}
$$
$\mathcal A_M$ 的每个因子都已在 (14)(20)(30) 支付。
这些式子没有自由挑选 H 的根；它们是同一实际标记方向的恢复。

完整差不是只写取商等号。由 (18)(29)：
$$
\boxed{
\begin{aligned}
\epsilon_M:=M-M_*=
\frac1{\mathcal A_M}\bigg\{&
d_\circ^2\Delta h\,\mathfrak l\mathbf L(\vartheta)
+\frac{2\vartheta}{T_3\Delta}A_{\rm com}\\
&-\epsilon_\vartheta
[b a_MhM-R_b\Delta-2b^2V_\Delta]\bigg\}.
\end{aligned}}
\tag{32}
$$
因此
$$
\boxed{B-B_*=-\epsilon_M/3,\qquad S-S_*=\epsilon_M/3.}
\tag{33}
$$
恢复保全部 HB、原 N、A germ、原 scale 与含 nil 的底环。

由 $S=-h-B$ 和 $H_B=k-BS$，字面
$$
M^2-\frac94(h^2-4k)=9H_B .
$$
于是新的纯主值相容行
$$
\boxed{
Q_M:=M_*^2-\frac94(h^2-4k)
=9H_B-(M+M_*)\epsilon_M\in I.}
\tag{34}
$$
不是把这个平方式代替 (32)：未平方的方向恢复同时保留。
也没有因为 H 的两根被写成 (31) 就声称它们有任何额外活动 mean。

## 7. 三条 N 与三个 mean 的全部反向返回

令上横线表示固定顺序
$$
\vartheta\mapsto\vartheta_*,\quad
M\mapsto M_*,\quad
B\mapsto B_*,\quad S\mapsto S_*
\tag{35}
$$
的有限代入。h、k、eF、alpha、b 仍是原参数及实际恢复值，
不是任意自由位置。

对六 N 稿的三个 L 和三个 rest mean Q，
全部差都准确为
$$
F(\vartheta,M)-F(\vartheta_*,M_*)
=\epsilon_\vartheta F_{[\vartheta]}
+\epsilon_M F_{[M]} .
\tag{36}
$$
两个差商按先 vartheta 后 M 的差幂定义；
因为原 L 对 vartheta 一次、原 mean 对 vartheta 至多二次，
且所有 M 次数有限，这给有限普通乘子。
如 F 的表达式还含 B/S，继续接 (33) 的两个差商。
不在未经回填的星表上删掉某条真实 N 或 mean。

因此原三个零对角行、三个 mean、HB 与
$$
\epsilon_\vartheta,\ \epsilon_M,\quad
\overline{\mathbf L},\quad
\overline{\mathbf Q},\quad Q_M
\tag{37}
$$
在加入上述旧原来源后给同一 ordinary 相容：
正向是 (29)(32)(34)(36)，
反向由 (36) 恢复各原 L/Q，且
$$
9H_B=Q_M+(M+M_*)\epsilon_M .
$$
这里保留完整三条 L；(18) 显示其中一个组合冗余，
但本文不需要选择并删除某个坐标行。

原 N 的九个系数费用、完整物理 quadratic、全部 P 系数、
零点 mean、真实 K 和 A²BC 支撑仍须同时满足。
(37) 没有把原理想缩成一个自由 Gram 模型的充分条件。

## 8. 所有旧支持、相位和两 R 图

新式只使用明确的旧单位
$$
b,n,R_b,x,\mathscr D,\Sigma,h,k,e_F,\Delta
$$
和它们按 (14)(27)(30) 恢复的像。
$2\alpha+1$、T3、G3 的逆误差在 §2 已显示。
不反 $1+2b$、$F_3,H_3,J_3,M$、任何 mean 二次头，
或未知常数域范数。

任何附加旧实际单位 $u(B,S,\vartheta)$ 代到 (31)(35) 后，
以完整差 (29)(33) 及
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
U^{-1}-U_*^{-1}=-(U-U_*)/(UU_*)
$$
给其恢复值的普通付款；不存在静默删除新的零面。
若暂在条件局部化写式，按
$$
1-(ui)^N=(1-ui)\sum_{j=0}^{N-1}(ui)^j
$$
和所有显示有限分母的共同正幂回原未局部化理想。
所有错误项仍是实际原标签，非仅 radical 包含。

第4157条的整 $\Phi$、$Z^2-k$、$e_F+\alpha(h+2Z)^2$、
$q_{36}(h/Z)$、真实 commutator 和 regular trace 仍全部保留。
本文没有再次执行或重构 q36，也没有选择其一个根。

在实际中心重叠 $T=\lambda_MT'$ 下，
$$
h',M',G_3'=\lambda_M^{-1}(h,M,G_3),\qquad
k',e_F',\Delta',H_3'=\lambda_M^{-2}(k,e_F,\Delta,H_3),
$$
$F_3,T_3,b,R_b,n,\alpha,\vartheta,a_M$ 权为零，
$J_3$ 权为 $-3$。
因此 $V_\Delta,J_{\rm sh},Q_{\rm sh}$ 权为 $-2$，
$\mathfrak l$ 的两个非零系数权为 $+1$，
(18) 两侧权均为 $-2$；(28) 权为零，$M_*,B_*,S_*$ 权为 $-1$。
所有 K、Sym5、primitive 和实际 first-germ/value 项按旧图同时运输。
这保两个 R 图、所有实际无穷点和完整位置厚度，
不把某个常数 Möbius 图搬成全部位置。

## 9. 同一原交换行给权的首一二次与完整必要常数核心

### 9.1 不反 Kc 的权倒数方程

令
$$
\beta_b=b^{-1}.
$$
这是原活动权的已付倒数，不是新自由权。
从 (6) 直接有未取商身份
$$
\boxed{
\beta_b^2-2\beta_b+\frac{K_c}{\Delta^2}
=\frac{A_{\rm com}}{b^2\Delta^2}\in I.}
\tag{38}
$$
右端由 (7) 完整返回原乘法、原 P/真实 rest 费用。
首项字面为 1，不反 $K_c$，不选择这条二次的根，
也不把它的判别式当单位。

### 9.2 只依赖 t、alpha 的系数及全部归一化误差

原零点定义与付款保留为
$$
t=h/Z,\qquad r_Z=Z^2-k,\qquad
\epsilon_e=e_F+\alpha(h+2Z)^2 .
\tag{39}
$$
这里 Z 与 $h+2Z$ 的旧普通来源是 4ea378 (8)–(12)；
$r_Z,\epsilon_e$ 的准确标签也在第4157条 (30)–(32)。
Z 没有被选成 $\sqrt{k}$ 的一个根。

定义纯位置基上的标量
$$
\begin{aligned}
\bar e&=-\alpha(t+2)^2,&
\bar T&=\frac{3(2\alpha+1)}{\bar e},&
\bar F&=2+\bar T,\\
\bar G&=t\bar T/2,&
\bar Q&=t^2/2+\bar e+(1+3\alpha),&
\bar\Delta&=3t^2/4-3-3\bar e,\\
\bar H&=t^2\bar T/4-3\bar Q,&
\bar J&=t^3\bar T/8+\frac{27t}{2}(\bar e-1-\alpha),\\
\bar K&=\bar\Delta\bar F\bar H+\bar G\bar J
-\bar\Delta\bar G^2-\bar H^2 .
\end{aligned}
\tag{40}
$$
其中 $\bar J$ 只是第4157条 (16) 的 $J_3/Z^3$ 逐项合并，
没有加入新矩条件。主表 $F_3,G_3,H_3,J_3,\Delta$ 的齐次权
依次为 $0,1,2,3,2$；因此在 (39) 的原商里，
$K_c/\Delta^2=\bar K/\bar\Delta^2$。

为在未取商环里保全这个等号，下面给固定的普通差商定义。
令 $\varkappa=k/Z^2,\ \varepsilon=e_F/Z^2$，
把 (3) 及原 $J_3$ 中的 h、k、eF 形式替成
$t,\varkappa,\varepsilon$，并定义两个字面多项式
$$
\mathcal N(t,\varkappa,\varepsilon,\alpha)
=\varepsilon^2 K_c(t,\varkappa,\varepsilon,\alpha),\qquad
\mathcal D(t,\varkappa,\varepsilon,\alpha)
=\varepsilon^2\Delta(t,\varkappa,\varepsilon)^2 .
\tag{41}
$$
Kc 的 eF 分母至多二次，所以 (41) 确实是多项式，
不含任何未知头的逆。
置
$$
\bar{\mathcal N}=\mathcal N(t,1,\bar e,\alpha)=\bar e^2\bar K,\qquad
\bar{\mathcal D}=\mathcal D(t,1,\bar e,\alpha)
=\bar e^2\bar\Delta^2 .
$$
对 $\mathcal F=\mathcal N,\mathcal D$，固定
$$
\begin{aligned}
\mathcal F_\varkappa^{[1]}
&=\frac{\mathcal F(t,\varkappa,\varepsilon,\alpha)
-\mathcal F(t,1,\varepsilon,\alpha)}{\varkappa-1},\\
\mathcal F_\varepsilon^{[1]}
&=\frac{\mathcal F(t,1,\varepsilon,\alpha)
-\mathcal F(t,1,\bar e,\alpha)}{\varepsilon-\bar e}.
\end{aligned}
$$
这两个斜杠仅表示差幂多项式，不反 $\varkappa-1$ 或
$\varepsilon-\bar e$。定义
$$
\mathcal C_j=
\frac{\bar{\mathcal D}\mathcal N_j^{[1]}
-\bar{\mathcal N}\mathcal D_j^{[1]}}
{\mathcal D\,\bar{\mathcal D}}
\qquad(j=\varkappa,\varepsilon).
$$
于是准确有
$$
\boxed{
\epsilon_K:=
\frac{K_c}{\Delta^2}-\frac{\bar K}{\bar\Delta^2}
=-\frac{r_Z}{Z^2}\mathcal C_\varkappa
+\frac{\epsilon_e}{Z^2}\mathcal C_\varepsilon.}
\tag{42}
$$
此写法只倒最终与初始两套已付分母，不倒任何中间代入的头。

具体地，$\alpha(-\alpha-1)=1-\Phi$；
$t+2=(h+2Z)/Z$ 是旧单位，故 $\bar e$ 由原相位和零点付款。
另外
$$
\frac{\Delta}{Z^2}-\bar\Delta=\frac{3(r_Z-\epsilon_e)}{Z^2},
\qquad
\boxed{
1-\bar\Delta\frac{Z^2}{\Delta}
=\frac{3(r_Z-\epsilon_e)}{\Delta}\in I.}
\tag{43}
$$
所以 (42) 的 $\mathcal D,\bar{\mathcal D}$ 全有精确原逆误差。
结合 (38)：
$$
\boxed{
q_b:=\beta_b^2-2\beta_b+\frac{\bar K}{\bar\Delta^2}
=\frac{A_{\rm com}}{b^2\Delta^2}-\epsilon_K\in I.}
\tag{44}
$$
这才是仅依赖 t、整相位和原倒数权的首一二次来源。

### 9.3 144 只计这些必要常数，不计全部物理位置

取已刊的固定首一 $q_{36}$，先定义
$$
\mathscr B_0=\mathbb Q[t,\alpha]/(q_{36}(t),\Phi(\alpha)).
\tag{45}
$$
因为两个多项式分别首一，这个未经额外原条件的环境是自由
72 维有理代数，保留 q36 的所有重数和整相位。
在其中仅局部化已付的纯位置支持
$t(t+2)\bar\Delta$，记所得为 $\mathscr B$。
$t=h/Z$ 的付款使用第4152条；
如果不在这一步局部化 t，后面恢复 (31) 时再局部化，结论相同。
Artin 有理代数的任意有限局部化是其一个幂等直因子，
所以 $\dim_{\mathbb Q}\mathscr B\le72$，
包括全部保留分量上的幂零厚度。

在此纯基上添 (44)：
$$
\mathscr C_0=\mathscr B[\beta_b]/(q_b).
\tag{46}
$$
$q_b$ 首一二次，故 $\mathscr C_0$ 对 $\mathscr B$ 自由秩 2，
从而有理长度至多 144。然后按原支持局部化
$$
\beta_b,\qquad\beta_b-1=\frac nb,\qquad
\beta_b-2=\frac{R_b}{b}.
\tag{47}
$$
三者确是原 b/n/Rb 单位的像；该有限局部化不增有理长度。
它没有删去未知判别式的零面，也没有按二次的一个根拆分。

最后在同一有限代数里，使用 §3、§5 的明确付款，
局部化恢复用的 $a_M,J_{\rm sh}/Z^2,\vartheta_*$ 等像。
所有这些量都是 $t,\alpha,\beta_b$ 的有理式：
$$
\begin{aligned}
\bar a_M&=1+2b-b(\bar F+\bar H/\bar\Delta),\\
\bar J_{\rm sh}&=t^2-\bar e+(3\alpha-1),\\
\bar\vartheta_*&=-\frac{R_b(\bar\Delta+3b\bar Q)}
 {3b\bar J_{\rm sh}},\\
\bar V_\Delta&=\bar\Delta\bar F-\bar H+t^2\bar T/2,\\
\bar M_*&=
\frac{R_b(R_b+\bar\vartheta_*)\bar\Delta
+b(R_b+2b\bar\vartheta_*)\bar V_\Delta}
 {b\bar\vartheta_*\bar a_M t},\\
\bar B_*&=-t/2-\bar M_*/3,\qquad
\bar S_*=-t/2+\bar M_*/3,
\end{aligned}
\tag{48}
$$
其中 $b=\beta_b^{-1},\,R_b=1-2b$。
(48) 的每个代入差按 (41)(42) 的先 k 后 eF 固定差商、
再用 (29)(32)(33) 返回 $r_Z,\epsilon_e$ 和原来源。
例如准确保
$$
\begin{aligned}
\vartheta-\bar\vartheta_*
&=\epsilon_\vartheta+(\vartheta_*-\bar\vartheta_*),\\
M/Z-\bar M_*&=\epsilon_M/Z+(M_*/Z-\bar M_*),\\
B/Z-\bar B_*&=-\frac13(M/Z-\bar M_*),\\
S/Z-\bar S_*&=\frac13(M/Z-\bar M_*).
\end{aligned}
\tag{49}
$$
括号内的差均是 (39) 两原误差的有限普通组合；
用分子交叉相乘可避免中间未付分母。
其单位像依 (14)(27)(30)(43) 的同样乘积差付款，
不把 residue lift 冒充字面单位。

若再施 (34)(37)、旧未平方相位位置行以及其它只涉及这些常数的
原条件，取商也不增 144 的长度界。因此新增结论是：
同一原图的
$$
(t,\alpha,b,\vartheta,M/Z,B/Z,S/Z)
\tag{50}
$$
通过一个有理长度至多 144 的完整必要常数代数，
且标记方向由 (31)(49) 唯一普通恢复。
不宣称此常数代数的长度恰 144，更不把局部化后的实际商称为自由 144 维。

两 R 图中 t、alpha、b、vartheta、M/Z、B/Z、S/Z 都是同一
实际中心缩放的不变量。这里没有选 Z 的平方根、相位根、
$q_{36}$ 的根或 (44) 的根。实际 K 的绝对位置、A²BC、全原系数、
剩余 mean 和物理尺度仍在全图中；144 不是它们的总长度，
也不是整临界图空性或有限性的声明。

新增结论严格是原 N 三零对角行给出的标记方向线性恢复、
两个实际根的完整普通差、剩余 N/mean 的反向返回，
以及由真实交换行补出的倒数权首一二次和联合必要常数核心。
整个当前临界图仍须满足 (34)(37) 和全部真实 K/高原条件。
本篇没有注册或执行新的数学运行。

