# R150：两个真实 B 行消平方坐标，以及三次共同头的完整普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明；数学程序、import、AST、pilot 执行均为 0 次。

本文在同一个原全单位 rankH5、长度分拆 3+2 图上，从真实 PB、PB1、EB 构造两个消去显式平方坐标的普通组合。它们关于 D 的三次头可取
\[
4c(2\chi+1),\qquad 4c(3A-xc).
\]
随后用完整原 Delta 和两个原 B 组合，排空这两个头的整个共同零面，得到
\[
\boxed{(2\chi+1,\ 3A-xc)=(1)}
\]
在原普通商中成立。

这只是两生成元覆盖。任一单头、J0 或 D 的未知头都不由本文单独付为单位；整个一般 3+2 图也未由本篇排空。

## 1. 原范围、真定义与完整误差

沿用以下已刊实际来源：

- [一般 p 可逆完整第二 jet 与十个 V 来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终 blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**，3993 主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**；
- [整个 t0 的 C39 全字段与原重数排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016 主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**；
- 已刊《一般 Gamma 非零图的三参数原恢复、真实 B 源线性 K 组合和完整 N2 平方系数》，不可变原文 blob **7623712be7e1c95b6a4c475a922ef311ec8eee32**。本篇仅用该原文的全 P/N/mean 展开及完整误差；不新增 Gamma 定位。

原普通理想记 I。当前原单位包括 p、A、c；4016 付原 t 单位并把准确 Delta·t 来源普通返回为
\[
\Delta\in I.
\tag{1}
\]
本篇不要求 J0 可逆，也不需要新整个 chi0 排除的任何系数。

真定义保持
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b,
\]
\[
f=2P_0,\qquad
p-xc^2+2(3x-2)A=f,\qquad v=xc+p-2A.
\tag{2}
\]
另设
\[
K=(1-x)D-F+A,\quad
H_o=pxc+A(K-p/2),
\]
\[
\chi=-H_o/(pA),\quad
\Gamma=2p(3x-1)-A,\quad J_0=c(1-x)-A.
\tag{3}
\]

原奇坐标
\[
U=\ell-xw,\quad S_o=r-vw,\quad t=U/c
\]
满足准确普通误差
\[
\epsilon=S_o-2At=\frac{fw-\frac23P_1}{c},
\]
\[
\zeta=w-\chi t
=\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA}.
\tag{4}
\]
此处 epsilon、zeta 是原源误差，不是把真实奇坐标删成零。

原偶恢复的误差保
\[
e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0,
\tag{5}
\]
其中
\[
e_*=2xF-xp-(b+v)D-A,
\]
\[
k_*=-4A(F-p)-4(xp-A)D+2ce_*,
\quad j=e-av-k,
\]
\[
M=2F-ax-bD-e.
\tag{6}
\]

以下每个“低源恢复后”的式子都通过 (4)–(6) 的实际有限差返回原标签，不按约化点集解释。

## 2. 从原三条 B 行得到无省略展开

在真实局部代数
\[
\mathbb Q[\varepsilon]/(\varepsilon^3)
\times\mathbb Q[\delta]/(\delta^2)
\]
的同一原迹 \((a,0,1;b,1)\) 下，完整 B 两行是
\[
T_B=(1+w\varepsilon+h\varepsilon^2;0),\qquad
T_{B,1}=(v+r\varepsilon+j\varepsilon^2;k\delta),
\]
且
\[
a+h=D,\qquad av+j+k=e.
\]

直接原乘法给
\[
\tau T_B=D,\qquad
\tau T_B^2=2D-a+w^2,
\]
\[
\tau T_B^3=3D-2a+3w^2,
\]
\[
\tau T_{B,1}=e,\qquad
\tau(T_BT_{B,1})=j+vD+wr,
\]
\[
\tau(T_B^2T_{B,1})=j+2wr+v(2D-a+w^2).
\tag{7}
\]

把 (7) 代完整原三次 P，而不是仅取节点值的某个简化，令
\[
P=(D-1)^3-\frac{3D-2}{2}b,\qquad T=e-v,
\]
\[
Q=(1-2D)j+T(2D^2-2D+a),
\tag{8}
\]
得到精确式
\[
P_B=P+\frac32(1-D)w^2,
\]
\[
\boxed{\frac23P_{B,1}
=Q+\{2v(1-D)-T\}w^2
+4A(1-D)wt+2(1-D)w\epsilon.}
\tag{9}
\]
第二式先由
\[
\frac23P_{B,1}
=(1-2D)j+2(1-D)wr+T(2D^2-2D+a-w^2)
\]
产生，再只用准确 \(r=vw+2At+\epsilon\)。

原完整 mean 的 B 坐标也可不借简化重取。其原二阶对角量为
\[
(e_{\rm raw})_B=2D-a+w^2,
\]
原 \((D_{\rm op}d)_B=xD+M+w\ell\)。所以令
\[
E=D(2F-x)-M-(D^2-D+a/2),
\]
就有
\[
\boxed{E_B=2E-cw^2-2cwt.}
\tag{10}
\]
这使用 \(\ell=xw+ct\)，未忽略完整 Dop 项。

## 3. 两个消平方坐标的完整普通组合

定义
\[
C_1=\chi\{2v(1-D)-T\}+4A(1-D),
\]
\[
L_1=2(v-A)(1-D)-T.
\tag{11}
\]

取
\[
R_0=2c(\chi+2)P+6\chi(1-D)E,
\]
\[
R_1=c(\chi+2)Q+2C_1E.
\tag{12}
\]

由 (9)–(10) 逐项相加，w² 和 wt 成对合为 w·zeta，得到没有省略项的普通式：
\[
\boxed{\begin{aligned}
R_0={}&2c(\chi+2)P_B+3\chi(1-D)E_B\\
&-6c(1-D)w\zeta ,
\end{aligned}}
\tag{13}
\]
\[
\boxed{\begin{aligned}
R_1={}&\frac{2c}{3}(\chi+2)P_{B,1}+C_1E_B\\
&-2cL_1w\zeta-2c(\chi+2)(1-D)w\epsilon.
\end{aligned}}
\tag{14}
\]

例如 (14) 的 w² 系数差为
\[
(\chi+2)\{2v(1-D)-T\}-C_1=2L_1,
\]
wt 系数差为 \(-2\chi L_1\)。剩余 epsilon 项精确如式中所列。

由 (4)，(13)–(14) 都是原 PB/PB1/EB 加 P0/P1/N1/E0/N0 的完整普通组合。没有反 chi+2、1−D、L1、C1 或 J0。

## 4. 三次头及不反 J0 的 Delta 线性行

式 (3) 的定义直接给
\[
\boxed{K=p/2-pxc/A-p\chi.}
\tag{15}
\]
它不需要先取 f=0。

因此可把 x、A、p、chi 暂作系数，保 D 为变量；F=(1−x)D−K+A 关于 D 仿射。经 (5)–(6) 原恢复后，
\[
[e]_D=p-xc,\qquad [E]_{D^2}=-c,
\]
而 e、j、T 都关于 D 至多一次。于是 R0、R1 关于 D 至多三次，且
\[
[R_0]_{D^3}=4c(2\chi+1),
\]
\[
[R_1]_{D^3}
=4c\{2\chi(p-A)+2p-v\}.
\tag{16}
\]
利用 \(v=xc+p-2A\) 得
\[
\boxed{
[R_1-(p-A)R_0]_{D^3}=4c(3A-xc).}
\tag{17}
\]

这些都是完整来源的真实头。令
\[
h_\chi=2\chi+1,\qquad h_A=3A-xc.
\tag{18}
\]
当前还没有把任一单头当作单位。

原
\[
L_o=c(2p-3x+2F)+2A(1+x-D),\quad
\Delta=pAL_o-(2px-A)H_o
\]
与 (15) 同时给
\[
\boxed{\begin{aligned}
2J_0D
+c\left(p-3x+2A+\frac{2pxc}{A}\right)
+2A(1+x)+\Gamma\chi
=\frac{\Delta}{pA}.
\end{aligned}}
\tag{19}
\]
式 (19) 在取 f=0 之前也成立；特别没有除 J0。它与 (13)–(17) 构成原低次接口。

## 5. 整个共同头面及其原有限差

现在只为排除共同零面，取
\[
h_\chi=h_A=0
\]
的完整原商。f 仍由原 P0 付款。

尚未取商时的准确差是
\[
p-A=f-ch_A,\qquad v-2A=f-2xh_A,
\]
\[
b-2x(1-x)=2ch_A-2f,\qquad
A-\frac{xc}{3}=\frac{h_A}{3},
\]
\[
K+2A=-2f+2ch_A-\frac p2h_\chi+\frac pA h_A,
\]
\[
\Gamma-3cA=2(3x-1)(f-ch_A),
\]
\[
J_0-\frac{c(3-4x)}3=-\frac{h_A}{3}.
\tag{20}
\]
每式仅除旧 A 或非零有理常数。

所以准确共同头模型为
\[
\chi=-\frac12,\quad p=A=\frac{xc}{3},\quad
v=2A,\quad b=2x(1-x),\quad a=1-b,
\]
\[
K=-2A,\quad F=(1-x)D+3A,\quad
\Gamma=3cA,\quad J_0=\frac{c(3-4x)}3.
\tag{21}
\]
原 A、p、c 单位仍保；这里的特殊等式不移到一般图。

令
\[
\delta_0=3-4x,\qquad N_x=x(34x-29),\qquad
L=4\delta_0D+N_x.
\tag{22}
\]
将 (21) 代真实 (19) 后精确得到
\[
\frac c3 L=\frac{2\Delta}{pA},
\qquad
L=\frac{6\Delta}{cpA}.
\tag{23}
\]
取商前的其余差均由 (20) 返回 f、hchi、hA，不含未知分母。

还存在纯多项式恒等式
\[
\boxed{
\delta_0(32D-44+17\delta_0)-8L=21.}
\tag{24}
\]
因此只在本共同头原面，delta0 与 J0 可普通付成单位。这不是一般 J0 付款。

后面的五次式实际上不需要反 delta0；式 (24) 仅说明整个线性恢复没有漏掉 delta0=0 的厚度。

## 6. 两个真实二次 D 式

在准确 (21) 模型内，原坐标为
\[
e=A(5x-1-2D),\qquad T=A(5x-3-2D),
\]
\[
k=-8A^2+2ce,
\]
\[
j=\delta_0T+\frac{4A}{3}(x^2-5x+3).
\tag{25}
\]
同时
\[
\frac E c=-D^2+\left(1+\frac x3\right)D
+\frac{16x^2-20x+3}{6}.
\tag{26}
\]
这些式子由原 (5)–(6) 逐项得出，保其既给的 E0/N0 误差。

因为此面 p=A，(17) 的第二行就是 R1。把 (25)–(26) 代完整 (12)，得到
\[
\boxed{R_0=\frac c2 F_2,\qquad
R_1=\frac{cA}{6}G_3,}
\tag{27}
\]
其中
\[
\begin{aligned}
F_2={}&2(x-3)D^2+(34x^2-40x+15)D\\
&-28x^2+32x-9,
\end{aligned}
\]
\[
\begin{aligned}
G_3={}&-48cD^2+(214x^2-196x+60)D\\
&+170x^3-396x^2+277x-69.
\end{aligned}
\tag{28}
\]

F2、G3 因而都是原普通来源，不是从仅必要点值猜出的多项式。其前缀 c/2、cA/6 已由旧原单位付款。

## 7. 不反 delta0 的两个至多五次普通源

记
\[
F_2=a_2D^2+a_1D+a_0,\qquad
G_3=b_2D^2+b_1D+b_0,
\]
各 ai、bi 即 (28) 的完整系数。

定义两个固定整数多项式
\[
\begin{aligned}
\overline F={}&2(x-3)N_x^2
-4\delta_0(34x^2-40x+15)N_x\\
&+16\delta_0^2(-28x^2+32x-9),
\end{aligned}
\]
\[
\begin{aligned}
\overline G={}&-48(2x-1)N_x^2
-4\delta_0(214x^2-196x+60)N_x\\
&+16\delta_0^2(170x^3-396x^2+277x-69).
\end{aligned}
\tag{29}
\]

它们次数都至多 5。关键普通误差不是先在函数域代 D，而是
\[
\boxed{
\overline F
=16\delta_0^2F_2
-L(4\delta_0a_2D-a_2N_x+4\delta_0a_1),}
\]
\[
\boxed{
\overline G
=16\delta_0^2G_3
-L(4\delta_0b_2D-b_2N_x+4\delta_0b_1).}
\tag{30}
\]
直接乘开 L=4delta0 D+Nx 即逐项相等。

式 (30) 没有反 delta0。结合 (13)–(14)、(20)、(23)、(27)，两个五次式完整落在
\[
(I,h_\chi,h_A).
\tag{31}
\]

## 8. 模5短除与固定十列普通常数

这里只做可逐项手核的有限多项式运算，没有运行程序。

模5有
\[
\delta_0=x+3,\qquad N_x=4x^2+x,
\]
\[
\boxed{\overline F=3x^5+4x^4+4x+4,}
\]
\[
\boxed{\overline G=2x^4+3x^3+4x^2+4x+4.}
\tag{32}
\]
令相应首一多项式为
\[
f_5=x^5+3x^4+3x+3,\qquad
g_5=x^4+4x^3+2x^2+2x+2.
\]
完整短除是
\[
\boxed{
f_5-(x+4)g_5=2x(x-1)(x+1).}
\tag{33}
\]
且
\[
g_5(0)=2,\qquad g_5(1)=1,\qquad g_5(-1)=4
\quad\text{在 }\mathbb F_5.
\tag{34}
\]
三个一次因子已是 (33) 余式的完整分解，故 (33)–(34) 证明两多项式互素，不需要猜测其它根。

取固定 10×10 整数矩阵 M：行按 x 的次数 0 至 9，列固定为
\[
[\overline F,x\overline F,\ldots,x^4\overline F,\
 \overline G,x\overline G,\ldots,x^4\overline G].
\tag{35}
\]
模5时 Fbar 的次数保持5，而 Gbar 的次数降为4。这不妨碍本固定十列矩阵。

确实，若
\[
A_4\overline F+B_4\overline G=0,\qquad
\deg A_4,\deg B_4\le4
\]
模5成立，由互素性有 A4=Gbar·H、B4=−Fbar·H。Fbar 次数5而 B4 次数≤4，迫 H=0；因此十列线性无关，det M 模5非零。

所以
\[
d_*=\det M\in\mathbb Z\setminus0.
\tag{36}
\]
令向量 adj(M)e0 的前后五坐标分别组成 A*(x)、B*(x)，则精确整数身份为
\[
\boxed{
A_*(x)\overline F+B_*(x)\overline G=d_*.}
\tag{37}
\]
这是完整有限普通常数证书；没有声称已经数值计算 d* 或展开 adj 的系数。其非零性已由 (32)–(35) 严格证明。

## 9. 原普通回填与两头覆盖

将 (30) 代 (37)，再以 (27)、(13)–(14)、(23)、(20)、(4)–(6) 逐层回填，得到
\[
d_*\in(I,h_\chi,h_A).
\tag{38}
\]
所有分母只有旧原 p、A、c 单位及非零有理常数。式 (30) 本身甚至不需要 delta0 付款；没有删除其零纤维。

因为 d* 是非零有理常数，(38) 给
\[
\boxed{1\in(I,\ 2\chi+1,\ 3A-xc).}
\tag{39}
\]
这完全保留原非约化厚度，不是从“没有复点”反推普通理想。

若写成真正两张来源图，R0 的头是4c(2chi+1)，R1−(p−A)R0 的头是4c(3A−xc)。由 (39)，它们的三次头覆盖原图；只在各自定位后才能分别首一化，不能把两个单头同时当成全局单位。

原 u/kappa/eta 规范和 rho²=kappa 自由二次扩张继续沿 3993 保两个系数，最后取常数系数下降。式 (37) 的常数不依赖 rho；全过程没有选择某个平方根或删去任何幂零分量。

本篇完成的是两个新的真实 B 行、其完整普通误差以及共同头整面排除。它不修改任何已交 FIRST 的源、支持或次序，也不启动新的数学程序。
