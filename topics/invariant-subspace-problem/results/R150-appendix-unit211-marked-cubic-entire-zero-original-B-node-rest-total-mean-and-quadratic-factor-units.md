# unit211：整 marked 三次零面的原 B 节点支付 rest 总均值与二次因子

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。新的普通后果是
$$
\Lambda_\circ=2(f_{\rm tr}-bx),\qquad
H_g=2(2p+l)x-(p^2+2pl)-4x^2
$$
同时为单位。其中 $x=\tau(g_B)$，$p,l$ 为同一实际 B 行在 A、C 的 value；$\Lambda_\circ$ 是删去 B 后的真实内部加权总均值，不是自由 scalar。

证明使用真实 rest 双点 kernel、原 $P_B,N_B,E_B,J_B$ 与已经支付的 $U_B=2m$。它不需要 $g_B$ 生成 rest，不反 $p-l$、A 处的 g 导数、$p$ 或 $l$。相应原恒等式保留全部未取商费用，并给前篇内部 Gram 仿射恢复的一个非零位置头。

本篇没有重新登记旧基点配对零面排除，也没有宣布整个当前临界图为空。

## 1. 原来源及真实分块

沿用：

- [真实零点与 B 值二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，特别是原 $U_B-2m$ 的完整返回。
- [实际 Y 混合矩单位与三个内部 Gram 的仿射恢复](R150-appendix-unit211-marked-cubic-entire-zero-actual-Y-mixed-moment-units-and-internal-Gram-affine-recovery.md)，修正 canonical **edc24d85f3771ccf9ff97a903f4db20d8c9e141b**；其中原 rest kernel、全部三矩及 N 费用、实际 $J(Y)$ 和三 mean。
- [真实 pencil 剪切及权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**，同一图的 $1-b,1-2b$ 单位。
- [完整原 N、六 Gram 与全部 mean](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。

原活动代数、迹及 Gram 为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\quad \tau=(a,d;b,c),\quad a+b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix},\qquad D=GH_\tau,\qquad
H_\tau=\begin{pmatrix}a&d&0&0\\d&0&0&0\\0&0&b&0\\0&0&0&c\end{pmatrix}.
\tag{1}
$$
$d,b,c$ 和同一图的 $x=\tau g_B$ 为原单位。置
$$
g=g_B=(p,s;0,l),\qquad e=\mathbf1-e_B,\qquad
n=1-b,\quad u=\tfrac12-b.
$$
$n,u$ 已支付；本篇不新付任何单边。

实际 rest 代数为 $\mathscr A_\circ=e\mathscr A$，即双点 A 加 C。写
$$
D_\circ=
\begin{pmatrix}
0&0&cq\\
dr&0&ct\\
aq+dt&dq&0
\end{pmatrix},\qquad s_\circ=D_\circ e,
$$
$$
\Lambda_\circ=\tau_\circ s_\circ,\qquad
D=\begin{pmatrix}D_\circ&bg\\\tau_\circ(g\,\cdot)&0\end{pmatrix}.
$$
因此字面
$$
\boxed{
\mathbf d|_\circ=s_\circ+bg,\quad
\mathbf d_B=x,\quad
f_{\rm tr}=\Lambda_\circ/2+bx.
}
\tag{2}
$$
$\Lambda_\circ=2acq+2cdt+d^2r$ 是实际内部配对的加权和。

## 2. g 的特征三次，不要求 g 为生成元

在 rest 中，g 的实际 value/germ 为 $(p+s\epsilon,l)$。定义
$$
\sigma_1=2p+l,\quad \sigma_2=p^2+2pl,\quad \sigma_3=p^2l,
$$
$$
p_g(T)=(T-p)^2(T-l)=T^3-\sigma_1T^2+\sigma_2T-\sigma_3.
\tag{3}
$$
$p_g(g)=0$ 字面成立，即使 $p=l$、$s=0$ 或某个 value 为零。

真实 rest kernel
$$
\mathcal G=
r n_A\otimes n_A+
q(e_A\otimes e_C+e_C\otimes e_A)
+t(n_A\otimes e_C+e_C\otimes n_A)
$$
满足更强的字面恒等式
$$
\boxed{\mathcal G\,D_g(g\otimes e,e\otimes g)=0,}
$$
其中
$$
D_g(T,U)=T^2+TU+U^2-\sigma_1(T+U)+\sigma_2.
\tag{4}
$$
这里没有借 $g$ 的生成性将 $\ker\mu$ 写成 g 的差。直接逐块证明即可：

- 在 A/C 交叉块，
  $D_g(T,l)=(T-p)^2$，代 $T=p+s\epsilon$ 得零，包括一次项；
- 在 $n_A\otimes n_A$ 块，乘上两个 nil 元后仅留下
  $D_g(p,p)=0$；
- 其它原 kernel 块字面为零。

因此 (4) 对任意含幂零的系数环成立，不反 $p-l$ 或 s。

对 (4) 应用 $\tau_\circ\otimes\tau_\circ$ 得
$$
\boxed{
K_{gg}+2T_{sg^2}
=2\sigma_1T_{sg}-\sigma_2\Lambda_\circ,
}
\tag{5}
$$
其中
$$
K_{gg}=\tau_\circ(gD_\circ g),\quad
T_{sg}=\tau_\circ(s_\circ g),\quad
T_{sg^2}=\tau_\circ(s_\circ g^2).
$$

在把实际 Gram 零项暂作为变量的更大呈示中，把 kernel 与上述实际 kernel 的差记为 $E_{\mathcal G}$；其系数是原 K/对角/first-germ 定义误差。完整 (5) 的右边须加
$$
R_g=(\tau_\circ\otimes\tau_\circ)
\{E_{\mathcal G}D_g(g\otimes e,e\otimes g)\}.
\tag{6}
$$
这是显示的 ordinary 原误差；在 (1) 的实际定义环中为零。以下仍保 $R_g$。

## 3. 从完整原 N 得到未取商身份

记
$$
M_2=\tau(g^2),\quad M_3=\tau(g^3),\quad
P_B=\tfrac12M_3-\tfrac32xM_2+x^3,\quad N_B=N(g).
$$
原
$$
J_B=\frac{\tau(\mathbf dg)-2f_{\rm tr}x}{2},\qquad
Q_g=M_2-2x^2=E_B+4J_B
\tag{7}
$$
包含完整 B mean，而不是只在该 mean 商中定义。

由 (2)：
$$
T_{sg}=\Lambda_\circ x+2J_B-bQ_g.
\tag{8}
$$
再将完整 N 定义在 g 上逐项展开：
$$
\begin{aligned}
N_B={}&\frac12(T_{sg^2}+bM_3)
-\frac{f_{\rm tr}}2M_2-x(T_{sg}+bM_2)
+f_{\rm tr}x^2+\frac14K_{gg}.
\end{aligned}
$$
用 (5)–(8)，整理为完整恒等式
$$
\boxed{
4N_B-4bP_B
=\Lambda_\circ H_g+4(\sigma_1-2x)J_B
-\{\Lambda_\circ+2b(\sigma_1-2x)\}Q_g+R_g,
}
\tag{9}
$$
$$
H_g=2\sigma_1x-\sigma_2-4x^2.
$$
所有项均来自同一个实际 D 和迹，未以自由 Gram 代替原几何。

因为 $4u=2-4b$，(9) 也等价于
$$
\boxed{
\Lambda_\circ H_g-4uP_B=R_\Lambda,
}
$$
$$
\boxed{
R_\Lambda=
2(2N_B-P_B)-4(\sigma_1-2x)J_B
+\{\Lambda_\circ+2b(\sigma_1-2x)\}Q_g-R_g .
}
\tag{10}
$$
这不是删除误差后的因式关系；(10) 在原定义环字面成立。

## 4. 两个实际单位的完整原付款

保真正 B 节点源
$$
F_{PB}=P_B+\rho U_B^3,\qquad
F_{NB}=N_B+\rho mU_B^2,\qquad
\delta_m=U_B-2m.
$$
它们都是原 P/N 全系数的评价或已刊真实零点返回。准确
$$
\boxed{2N_B-P_B=2F_{NB}-F_{PB}+\rho U_B^2\delta_m.}
\tag{11}
$$
因此 (7)、(10)–(11) 给 $R_\Lambda\in\mathcal I$。$P_B$ 的原单位来自
$P_B=-\rho U_B^3+F_{PB}$，不借任何新配对非零假设。

把此式代 (10)，立即得到显式 ordinary 1：
$$
\boxed{
1=-\frac{\Lambda_\circ H_g}{4u\rho U_B^3}
+\frac{R_\Lambda+4uF_{PB}}{4u\rho U_B^3}.
}
\tag{12}
$$
这里只反原 $u,\rho,U_B$。第二项属于完整原理想。所以
$$
\boxed{\Lambda_\circ=2(f_{\rm tr}-bx)\quad\text{和}\quad H_g}
\tag{13}
$$
均为完整原商中的单位；两逆分别为
$-H_g/(4u\rho U_B^3)$、
$-\Lambda_\circ/(4u\rho U_B^3)$，
误差共同由 (12) 给出。

这不支付 $\Lambda_\circ-2ux$，更不以它支付 $l$。

## 5. 一个保全 p、l 零面的原伴随关系

对真实 (3) 取 rest 迹：
$$
M_3=\sigma_1M_2-\sigma_2x+n\sigma_3.
$$
所以另有完整普通恒等式
$$
\boxed{
2P_B=xH_g+n p^2l+(\sigma_1-3x)Q_g.
}
\tag{14}
$$
结合 (10)，得到
$$
\boxed{
(\Lambda_\circ-2ux)H_g-2un p^2l
=R_\Lambda+2u(\sigma_1-3x)Q_g.
}
\tag{15}
$$
$\Lambda_\circ-2ux$ 与 $p^2l$ 的零面在这里都被完整保留；本篇没有把乘积关系改成单因子单位，也没有选择 p/l 的分支。

(14) 的 $n\sigma_3$ 是 rest 质量，不能误写成全质量 1。双点一次坐标仍在 $M_2,M_3,x$ 中，不曾抹去。

## 6. 回到真实 Y 仿射恢复的非零位置头

前篇以
$$
z_3=y^2v,\quad \kappa=2y+v-1,\quad
\mathcal T=\tau(Yg),\quad
g=A_g e+B_gX+C_gX^2
$$
给了实际 $\mathcal J_*=J_{\rm geom}(Y)$ 以及全部原误差
$$
\Lambda_\circ-\Lambda_\circ^*
=\frac{u}{nz_3}\{R_N-4N(Y)+4\kappa e_J\},
$$
$$
\Lambda_\circ^*=
\frac{u}{nz_3}\mathscr L,\qquad
\mathscr L=4\kappa\mathcal J_*+2b(1-\kappa)\mathcal T-bz_3C_g.
$$
故准确
$$
\boxed{
\mathscr L-\frac{nz_3}{u}\Lambda_\circ
=4N(Y)-R_N-4\kappa e_J.
}
\tag{16}
$$
右端的三矩、原 $N(Y)$、原 J 及实际对角费用在前篇 (21)、(26)–(31) 已全部列明。由 (12) 和已付 $n,z_3,u$，(16) 普通支付这个 **实际位置线性表达式** $\mathscr L$。

这里没有另设一个任意的 J 或 mean 参数；$\mathcal J_*$ 由前篇 (28) 的真实 K/ruling/尺度固定。其它完整 P/N 和三个实际 mean 二次式仍须同时保留。

## 7. 同一原三 mean 的内部加权二次组合

本节只给下一步可用的原组合，不以它替代三个 mean。

因为 D 关于原 Frobenius 配对自伴，
$$
\tau E=\operatorname{tr}(D^2)-4\tau(\mathbf d^2)+8f_{\rm tr}^2,
\quad
\tau E=aE_0+dE_1+bE_B+cE_C.
$$
用 (2)、(7)、(8) 的精确分块展开，得到
$$
\boxed{
\mathcal M_\circ:=
\operatorname{tr}(D_\circ^2)-4\tau_\circ(s_\circ^2)+2\Lambda_\circ^2
=\tau E-2b(1+2b)Q_g+16bJ_B.
}
\tag{17}
$$
等价地
$$
\boxed{
\mathcal M_\circ=
aE_0+dE_1+cE_C-b(1+4b)E_B+8b(1-2b)J_B .
}
\tag{18}
$$
这是完整原 mean 的普通线性组合，不在 rest 上新增一组临界方程。

实际小矩阵逐项给
$$
\operatorname{tr}(D_\circ^2)=2acq^2+4cdqt,
$$
$$
\tau_\circ(s_\circ^2)
=a(cq)^2+2d(cq)(dr+ct)+c(aq+dt)^2,
$$
$$
\Lambda_\circ=2acq+2cdt+d^2r.
\tag{19}
$$
因此 (17)–(19) 是三个内部实际配对的显示二次式。使用刚付的 $\Lambda_\circ$，可以把它按 $\Lambda_\circ^2$ 归一，但仍须同时保原三条 mean 及完整 P/N。归一不改变物理列，也不把某个自由二次解声称为实际解。

## 8. 准确范围与去重

本篇所有量均由前篇实际 K 列与真实 A first germ 产生；例如
$p=K(w_A,w_B)$、$s=K(w_{A1},w_B)$、$l=K(w_C,w_B)$，
$D_\circ$ 就是删去该实际 B 行/列的原内部 operator。整个证明不用位置根的选取，也没有任何无穷远遗漏：同时运输 $K_M$、primitive 列和真实 germ 后，(1)–(19) 保持同一普通身份。

旧
[一条基点配对为零](R150-appendix-essential-four-unit-two-plus-one-plus-one-one-zero-base-pairing-exclusion.md)，
blob **96ae0df9fd58e36032dccce406cc1320083b3057**，
以及
[两条基点配对为零](R150-appendix-essential-four-unit-two-plus-one-plus-one-zero-base-pairings-exclusion.md)，
blob **9b234cfdf523b78db8287444618d1fe66634f1bf**，
已在同一 general-trace 物理范围给出原几何排除。本篇不重新执行、重做或登记这些面；(10)–(13) 是当前真实 B 节点与 $U_B=2m$ 相容的普通总均值/二次头单位。

尚余三 mean、完整 N、真实 A² 和固定 K 位置条件仍开放；非整零 $\Phi_R$、e1 与其它支撑类型不在新增结论中。没有运行任何数学程序。
