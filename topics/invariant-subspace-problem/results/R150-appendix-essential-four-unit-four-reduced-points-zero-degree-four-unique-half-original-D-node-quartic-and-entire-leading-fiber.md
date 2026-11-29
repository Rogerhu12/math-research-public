# R150：唯一单点半权四邻图的真实 D 节点四次条件与完整退化头

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：纯原证明；数学程序执行次数为 0。** 本文采用已更正的
$r_0$ 恢复式，从完整原 $D$ 节点及加权 $N$ trace 给出一个
两参数四次必要式。四次头的全部未知退化由一个二次因子的
平方显式保留。没有求 gcd、选根、运行六式模型或宣布原图为空。

## 1. 原来源与正确恢复

沿用[唯一半权两参数原模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-weighted-node-sextic-and-two-parameter-original-model.md)、
[外围三边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-entire-peripheral-zero-edge-exclusion-and-quadratic-coefficient-unit.md)
和[完整同三根六式模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-six-pure-parameter-original-node-and-zero-moment-model.md)，
全部恢复使用[已刊符号更正](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-rho-zero-recovery-sign-correction.md)。

仍记

$$
f_3(X)=X^3-nX^2+qX-c,\qquad
4q=k+n^2-1,\qquad 8c=nk-z,
$$

$$
j=z^2-(n+2)z+3k=0,\qquad
\epsilon=k/z-1.
\tag{1}
$$

$c,z,\varphi,\epsilon$ 及全部原三根、根差、权单位均保留。
设 $L=n-1$。正确无量纲 $D$ 行为

$$
R(X)=r_0+r_1X+\epsilon X^2,\qquad
r_1=\frac{L-n\epsilon}{2},\qquad
\boxed{\ r_0=\frac{-L^2+(k+L)\epsilon}{4}.\ }
\tag{2}
$$

它来自原 3735 的完整 $L_0,L_2$ 线性恢复；没有再使用错误的
$+n(n-1)/4$ 版本。

令 $s_G=2\varphi/c$。实际 $P_i,N_i$ 是以下无量纲值乘
$s_G^3$。记

$$
p_D=P_D/s_G^3,\qquad n_D=N_D/s_G^3,\qquad
t_N=\tau N_i/s_G^3.
\tag{3}
$$

原节点、零点二矩已付 $p_D,n_D,t_N$ 为单位。本文最后的
四次来自 $2n_D^3-t_Np_D^2$ 的同点原来源，绝不把
$p_D,n_D$ 当独立待选值。

## 2. 两个新的合法比值坐标

由 (1)，

$$
z=L-3\epsilon .
\tag{4}
$$

前篇已付 $4n-4-z=4L-z$，所以

$$
\Theta=L+\epsilon=\frac{4n-4-z}{3}
\tag{5}
$$

是原单位。再定义

$$
\chi=\epsilon/\Theta,\qquad d_\chi=1-4\chi,\qquad
H_\chi=1+\Theta\chi(1-\chi).
\tag{6}
$$

这些只是此前真实参数的单位比值，不是对 Gram 或原
$\varphi$ 作新任意缩放。双向关系为

$$
\epsilon=\Theta\chi,\quad
L=\Theta(1-\chi),\quad n=1+\Theta(1-\chi),
$$

$$
z=\Theta d_\chi,\qquad
k=\Theta d_\chi(1+\Theta\chi),\qquad
c=\frac{\Theta^2d_\chi H_\chi}{8}.
\tag{7}
$$

因此 $\Theta,\chi,d_\chi,H_\chi$ 全是原单位像。
没有倒 $L$、$k$、$1+\Theta\chi$、任何 $G_{iD}$，
也没有倒后文未知二次头。

## 3. 同三根的两个等方坐标

在真实首一三次代数中用
$\langle1\rangle=1,\langle X\rangle=\langle X^2\rangle=0$。
令

$$
Y=X^2-\frac n2X.
$$

由同一 $f_3$ 的普通短除，

$$
\langle X^2\rangle=\langle Y^2\rangle=0,\qquad
\langle XY\rangle=c,
$$

$$
\langle X^3\rangle=c,\quad
\langle X^2Y\rangle=\frac{nc}{2},\quad
\langle XY^2\rangle=\frac{(1-k)c}{4},\quad
\langle Y^3\rangle=\frac{(n-z)c}{8}.
\tag{8}
$$

特别，对任意 $\alpha,\beta$，

$$
\langle(\alpha X+\beta Y)^2\rangle=2c\alpha\beta,
$$

$$
\langle(\alpha X+\beta Y)^3\rangle
=c\left[\alpha^3+\frac{3n}{2}\alpha^2\beta
+\frac{3(1-k)}4\alpha\beta^2+\frac{n-z}{8}\beta^3\right].
\tag{9}
$$

这给下面所有三次 trace 的完整有限来源，保留整个三根代数，
不是对一根作代入。

正确的块均值和 $D$ 行成为

$$
h=2c+h_1X+h_2Y,\qquad
h_1=-\frac{L+k}{4},\quad h_2=\frac L2,
$$

$$
R=r_0+\frac L2X+\epsilon Y,\qquad
r_0+h_1\epsilon+h_2\frac L2=0.
\tag{10}
$$

最后一式正是原 $E_D=0$ 的无量纲表示；由 (2) 逐项回返。
它在后文 trace 中不可省略。

## 4. 完整原 D 节点的低式

原 $D$ 行在四坐标代数中为 $(R,0)$。因此原三次给

$$
p_D=\frac38r_0\,
 \langle(R-r_0)^2\rangle
+\frac14\langle(R-r_0)^3\rangle .
\tag{11}
$$

由 (8)–(10)，

$$
\langle(R-r_0)^2\rangle=cL\epsilon,
$$

$$
\langle(R-r_0)^3\rangle
=\frac c8[L^3+3nL^2\epsilon+3(1-k)L\epsilon^2
                    +(n-z)\epsilon^3].
$$

代入正确 $r_0$ 后，

$$
p_D=\frac c{32}
 [L^3+3L^2\epsilon+3nL\epsilon^2+(n-z)\epsilon^3].
\tag{12}
$$

原已刊完整 $D$ 节点差身份给

$$
p_D-2n_D=\frac{c^2}{12}(4L-z)=\frac{c^2\Theta}{4}.
\tag{13}
$$

它的未取 mean 商误差及 $j$ 误差已在前篇的 (13)、(36)(37)
完整列出；在本文恢复中它由同一原 $P_D,N_D$ 得到，不能替换
为两条不相关的必要值。

定义三个仅依赖 $(\chi,\Theta)$ 的多项式

$$
P_\chi=1+3\Theta\chi^2(1-2\chi+2\chi^2),
$$

$$
B_\chi=-1+8\chi-10\chi^2+6\chi^3,\qquad
N_\chi=4+\Theta B_\chi.
\tag{14}
$$

式 (7)(12)(13) 准确化为

$$
\boxed{\ 
p_D=\frac{c\Theta^3P_\chi}{32},\qquad
n_D=\frac{c\Theta^3\chi N_\chi}{64}.
\ }
\tag{15}
$$

其中有可独立直接乘回的普通身份

$$
P_\chi-d_\chi H_\chi=\chi N_\chi.
\tag{16}
$$

所有系数都未反演 $P_\chi$ 或 $N_\chi$ 才作推导；
完成 (15) 后，真原节点单位才支付它们为单位。

## 5. 加权 N 的原 mean 误差及低式

本节先在任意原四点 Gram 上推导，不借当前参数恢复。
记 $D=G\operatorname{diag}(a_i)$、$d=D1$、$F=\tau d/2$，
$E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i$。原完整 $N$ 给

$$
\tau N_i
=\frac12\tau(de)-\frac F2\operatorname{tr}(D^2)
-\tau(dDd)+F\tau(d^2)+\frac14\operatorname{tr}(D^3).
$$

用原 $E$ 和 $\tau E=\operatorname{tr}(D^2)-4\tau d^2+8F^2$，
得到字面 ordinary 恒等式

$$
\boxed{\ 
\tau N_i=\tau(d^3)-3F\tau(d^2)+4F^3
+\frac14\operatorname{tr}(D^3)
+\frac12\tau((d-F)E).
\ }
\tag{17}
$$

所以使用 mean 商时，所删项有准确的四原乘子，绝非隐去一个
新的必要约束。

现在全体除以 $s_G$。记 $\bar F=c/2+r_0/4$；
两个块的 $d$ 常数项为 $2\bar F+c$、$2\bar F-c$，
中心部分为

$$
Z_d=-\frac k4X+\frac{L+\epsilon}{2}Y
=-\frac k4X+\frac{\Theta}{2}Y .
\tag{18}
$$

记 $V_d=\langle Z_d^2\rangle,M_d=\langle Z_d^3\rangle$。
式 (8)(9) 给

$$
V_d=-\frac{ck\Theta}{4},
$$

$$
M_d=\frac c{64}
 [-k^3+3nk^2\Theta-3(1-k)k\Theta^2+(n-z)\Theta^3].
\tag{19}
$$

完整块 trace 也很短。用真实自伴算子
$\mathcal B=-cI+3c\Pi+1\otimes\langle(h-2c)\,\cdot\rangle
 +(h-2c)\otimes\langle\cdot\rangle
 +X\otimes\langle X\,\cdot\rangle$，
式 (10) 给

$$
\langle R\mathcal BR\rangle=c^2\epsilon(\epsilon-L).
$$

结合既刊 $\operatorname{tr}(\mathcal B^3)
=6c^3-3c^2Lk/4$，完整四点块矩阵满足

$$
\operatorname{tr}(\bar D^3)
=6c^3+\frac{3c^2}{4}[\epsilon^2-L\epsilon-Lk].
\tag{20}
$$

这里的附加系数 $3/4$ 来自原两块的全部三种循环乘积，
没有漏去任何 $G_{iD}$。

将 (18)–(20) 送入原 (17)，得到

$$
t_N=3\bar Fc^2+\frac32(\bar F+c)V_d+\frac{M_d}{2}
+\frac14\operatorname{tr}(\bar D^3).
\tag{21}
$$

这与六式模型按四个真实 $N_i$ 加权的定义完全相同。

定义

$$
T_\chi=
64\chi+6(3-12\chi+32\chi^2)\Theta
+6\chi d_\chi^2\Theta^2-\chi d_\chi^3\Theta^3.
\tag{22}
$$

则式 (7)(19)–(21) 直接给

$$
\boxed{\ t_N=\frac{c\Theta^3\chi^2 T_\chi}{128}.\ }
\tag{23}
$$

为明确这一步的展开，可置
$K_\chi=d_\chi(1+\Theta\chi)$、$J_\chi=d_\chi H_\chi$。
代入后产生的中间括号为

$$
\begin{aligned}
&(2-\chi)K_\chi^2-(3-\chi)J_\chi K_\chi+J_\chi^2\\
&\quad+\chi(\Theta d_\chi-6\chi)(J_\chi-K_\chi)
+J_\chi(2\chi^2-\chi)+\chi\\
&=2\chi^2[3-4\chi-d_\chi^2\Theta\chi],
\end{aligned}
\tag{24}
$$

因为 $K_\chi-J_\chi=d_\chi\Theta\chi^2$。
剩余三次项是
$-(K_\chi-1)^3=-\chi^3(\Theta d_\chi-4)^3$，
与 (24) 合并恰为 (22)。这给低式的逐项普通来源，
不是数值验证或程序产物。

由原 $\tau H-mE_w=s_G^3t_N+2m^3$，
$t_N$ 单位。故 (23) 又支付 $T_\chi$ 为原单位，
而不是从其一般点非零就作局部化。

## 6. 新四次的字面定义及原 D 节点乘子

定义

$$
\boxed{\ 
F_4(\chi,\Theta)=
\frac{\chi N_\chi^3-T_\chi P_\chi^2}{\Theta}.
\ }
\tag{25}
$$

右边实际上是普通多项式：分子在 $\Theta=0$ 为
$\chi4^3-(64\chi)1^2=0$。这里除去 $\Theta$ 不删零面，
因为 $\Theta$ 已由原条件支付为单位。

由 (15)(23)，

$$
2n_D^3-t_Np_D^2
=\frac{c^3\Theta^{10}\chi^2}{2^{17}}\,F_4.
\tag{26}
$$

右侧前因子全是旧原单位。左边有完整 ordinary 原来源。
记 $u_D=U_D/s_G$、$\lambda_G=m/s_G$、
$c_D=C_D/s_G^3$、$h_D=H_D/s_G^3$，
$e_\lambda=t_N+2\lambda_G^3$。则

$$
\begin{aligned}
2n_D^3-t_Np_D^2
={}&2h_D(n_D^2-\lambda_Gu_D^2n_D+\lambda_G^2u_D^4)\\
&+2\lambda_G^3c_D(p_D-u_D^3)-e_\lambda p_D^2,
\end{aligned}
\tag{27}
$$

$$
s_G^3e_\lambda=\tau H-mE_w,\qquad m=\tau U .
$$

所以 (26)(27)、(17) 和既刊 mean/$j$ 差商给 $F_4$
回到原 $C_D,H_D$、加权 $H$、$E_w$ 及真四 mean 的普通返回。
没有以一个自由 $m$ 代理原 $\tau U$；若临时独立 $m$，
还须保此前明确的 $m-\tau U$ 定义误差。

## 7. 四次全部系数与未知头的整保留

令

$$
A_\chi=1-2\chi+2\chi^2,\quad b=B_\chi,\quad
u=3\chi^2A_\chi,
$$

$$
t_1=6(3-12\chi+32\chi^2),\quad
t_2=6\chi d_\chi^2,\quad t_3=-\chi d_\chi^3.
$$

则 $F_4=a_0+a_1\Theta+a_2\Theta^2+a_3\Theta^3+a_4\Theta^4$，
全部系数为

$$
\begin{aligned}
a_0&=48\chi b-128\chi u-t_1,\\
a_1&=12\chi b^2-64\chi u^2-2ut_1-t_2,\\
a_2&=\chi b^3-u^2t_1-2ut_2-t_3,\\
a_3&=-u^2t_2-2ut_3,\qquad
a_4=-u^2t_3=9\chi^5d_\chi^3A_\chi^2 .
\end{aligned}
\tag{28}
$$

这是 (25) 的字面乘回，不包含选择首项的步骤。

只有在 $A_\chi$ 开图上，才可除 $a_4$ 得一个真正首一四次
环境；不能把这个条件称作全原图单位。
完整 $A_\chi=0$ 商上，$u=0$，四次降为二次，而

$$
a_2=\frac{\chi(21\chi+16)}2
\quad\bmod A_\chi .
\tag{29}
$$

这个二次头在该准确条件商中为单位，因为有 ordinary 常数身份

$$
2(21\chi+16)(37-21\chi)+441A_\chi=1625.
\tag{30}
$$

本文因此保留并明示这条头零曲线；没有删掉它，也没有只看
某个根。原全式 (28) 保持 $A_\chi^2$ 的真实头重数。
若将来作原输入，须继续保其全部厚度和其它首项退化，不能把
开图与简单闭面两个几何描述冒作全局有限或自由声明。

## 8. 范围

新增结果是全唯一单点半权图的真实原四次必要式 (25)，以及
(15)(23) 的完整节点和加权 trace 低式。
新坐标反向为 (7)，全部已付支持为
$\Theta,\chi,d_\chi,H_\chi,P_\chi,N_\chi,T_\chi$
及前篇原单位像；它们各有指定原来源。

$n-1=0$、$k=0$、$G_{iD}=0$ 和 $A_\chi=0$ 均未被删除。
其余六式中的同点节点、一矩与 $N(w)$ 仍必须保留，全部物理
列、完整多项式和 rank 条件也未被替代。没有声称 (25) 已经
足以排空、给全局有限商或完成 R150；没有数学程序执行、
已冻目标复跑或追加验证门。
