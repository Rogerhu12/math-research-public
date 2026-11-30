# unit211：marked 三次整恒零面的真实双头单位、全二次方向与普通线性剩余式

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇只研究已刊一般 $H(B)=0$ 原图中新 marked 三次 $\Phi_R(T)$ 的全部四个系数同时为零的面。没有假设该面有限或为空。实际双活动因子 $a_A^2$、固定 K、原 $h(Z,R)$、全部支持差、全部原 $P/N$ 与 mean 均保留。

新增结论有两层。首先，两个明确的真实方向头 $w_0,w_1$ 在整个原 HB 图共同生成单位理想，但不付款其中任何单头。其次，整 $\Phi_R\equiv0$ 面在这些实际位置之上可用一个完整 étale 二次方向代数和一条普通线性式呈示。线性式的所有头零面保留；该二次代数只是相对实际位置基的环境，不是全部临界图已有限的声明。

## 1. 同一原来源及不能丢掉的实际 A²

使用：

- [同根三次与完整 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6，固定 $T(n),C_n$ 与原 cofactor 单位。
- [一般 HB 两原一 jet 与原 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob a0acaaaa3fda4492a64e5d282d83830ed9047f46，真实 ruling、全误差及原 B mean 两向。
- [marked Hankel 三次双根与两条二次位置式](R150-appendix-unit211-single-B-residual-mean-marked-Hankel-cubic-double-root-and-two-quadratic-position-rows.md)，最终正文 blob 20324c8480a88c383803ba5fea8152a2abcbf0b0，§3 的 $\Delta$ 普通付款、§4–5 的全部 adjugate 与 marked 导数误差。

仍在真实 $R=[1:0]$ 帧中计算；K、全部列、原尺度和 germ 同时运输。采用同一个
$$
f_5=a_A^2a_Ba_Ca_Z,\qquad
n=K^{-1}\operatorname{coef}(f_5),
$$
$$
V=K^{-1}\operatorname{coef}(Ya_A^2a_Ca_Z).
\tag{1}
$$
它们不是任意 Hankel 向量。形式支持的真实直线为
$$
n(B+\varepsilon)=n-\varepsilon V.
\tag{2}
$$
这里 $\varepsilon$ 只为形式位置增量，区别于原活动代数的平方零元。

沿前篇记
$$
H=X^2+h_1XY+h_0Y^2,\qquad
R_i=n_{i+2}+h_1n_{i+1}+h_0n_i\quad(i=0,1,2),
$$
$$
\Delta=n_0n_2-n_1^2.
\tag{3}
$$
$R_i$ 保原来源；前篇(8)–(9)用旧 $c_2$ 给 $\Delta$ 的完整普通 inverse。以下不反新的位置 minor。

另记实际方向读数
$$
w_0=V_2+h_1V_1+h_0V_0,\qquad
w_1=V_3+h_1V_2+h_0V_1,
$$
$$
w_2=V_4+h_1V_3+h_0V_2,\qquad
q=h_0w_0+h_1w_1+w_2.
\tag{4}
$$
所以
$$
w_i=\ell_V(X^iY^{3-i}H)\ (i=0,1,2),\qquad
q=\ell_V(YH^2).
\tag{5}
$$
前篇保留的 $H-(X-BY)(X-SY)=H(B)Y^2$ 平方差，将 q 完整返回一般 HB 的原 B mean、原 $P/N$ 和几何误差。下面没有把 q 另当一个无来源的新条件。

## 2. 原四列实际支付 (w0,w1)，不是自由方向假设

沿原同点尺度
$$
w_A^{\rm phys}=\kappa v(A)/k_{RA},\quad
w_{A,1}^{\rm phys}=\kappa\theta_A(v/k_R)'_A,\quad
w_B^{\rm phys}=\kappa v(B)/k_{RB},\quad
w_C^{\rm phys}=\kappa v(C)/k_{RC},
$$
$$
Q_i=K(w_i^{\rm phys},v)/\omega_B,\qquad
U=\gamma_Zk_Z/\omega_B.
\tag{6}
$$
由于 (1) 中的实际 $a_A^2$ 同时杀 A value 和 A germ，并且同时杀 C、Z，逐列字面得到
$$
\boxed{\ell_V(Q)=\zeta\,e_B,\qquad \ell_V(U)=0,}
$$
$$
\zeta=\frac{\kappa(B-A)^2(B-C)(B-Z)}{\omega_Bk_{RB}}.
\tag{7}
$$
$\zeta$ 只含已付原尺度与位置差，所以为旧单位。若把 $a_A^2$ 换成一个没有真实二重支撑来源的自由四次，这一付款不能成立。

仍用原普通换基
$$
Q_{\rm can}=TFv_0+Fv_1+THv_2+Hv_3,\qquad
U_{\rm can}=\tau_0F+HL_2,
$$
$$
L_2=\ell_2T^2+\ell_1T+\ell_0,\qquad
E_Q=Q-Q_{\rm can},\quad E_U=U-U_{\rm can},
\tag{8}
$$
其中 $v_0$ 是全单位 $\mathbf1$ 的旧单位倍，$\tau_0$ 是旧单位；全部误差已有前篇实际原来源。

令
$$
F_V=\ell_V(YF),\quad G_V=\ell_V(XF),
\quad
\psi=\operatorname{coord}_B-\operatorname{coord}_{A,0},
\quad d_i=\psi(v_i).
$$
$\psi(v_0)=0,\psi(e_B)=1$。分别对 (8) 使用 (7)，得到未取商身份
$$
0=\tau_0F_V+\ell_2w_2+\ell_1w_1+\ell_0w_0+\ell_V(E_U),
$$
$$
\zeta=d_1F_V+d_2w_1+d_3w_0+\psi(\ell_V(E_Q)).
\tag{9}
$$
利用 $w_2=q-h_1w_1-h_0w_0$，精确消去 $F_V$：
$$
\boxed{
\begin{aligned}
\zeta={}&-\frac{d_1\ell_2}{\tau_0}q
+\left[d_3-\frac{d_1(\ell_0-\ell_2h_0)}{\tau_0}\right]w_0\\
&+\left[d_2-\frac{d_1(\ell_1-\ell_2h_1)}{\tau_0}\right]w_1\\
&+\psi(\ell_V(E_Q))-\frac{d_1}{\tau_0}\ell_V(E_U).
\end{aligned}}
\tag{10}
$$
这是全部普通乘子。由 $\zeta$ 旧单位、q 的原 B mean 来源及 $E_Q,E_U$ 的原换基来源，
$$
\boxed{(w_0,w_1)=(1)}
\tag{11}
$$
在整个原 HB 临界商中成立。本篇不由 (11) 付款 $w_0$ 或 $w_1$ 中某一个；两开图及其重叠厚度都保留。

## 3. 全部四个三次系数的真实二乘二分解

定义实际矩阵
$$
A=\begin{pmatrix}n_0&n_1\\n_1&n_2\end{pmatrix},\qquad
U_2=\begin{pmatrix}V_0&V_1\\V_1&V_2\end{pmatrix},
\qquad
\mathbf w=(w_0,w_1)^{\mathsf T},
$$
$$
\mathbf r=(R_0,R_1)^{\mathsf T},\qquad
r_2=h_0R_0+h_1R_1+R_2.
\tag{12}
$$
这里 A 是矩阵名，不能与实际双活动点 A 混作参数。

用行列式1的普通基矩阵
$$
T_H=
\begin{pmatrix}
1&0&h_0\\0&1&h_1\\0&0&1
\end{pmatrix},
$$
对旧三乘三 Hankel 矩阵及其真实方向作同一合同，得到
$$
T_H^{\mathsf T}\mathsf H(n)T_H=
\begin{pmatrix}A&\mathbf r\\\mathbf r^{\mathsf T}&r_2\end{pmatrix},
$$
$$
T_H^{\mathsf T}\mathsf H(V)T_H=
\begin{pmatrix}U_2&\mathbf w\\\mathbf w^{\mathsf T}&q\end{pmatrix}.
\tag{13}
$$
所以 (2) 没有被换成自由 matrix pencil。

令
$$
C_2=\mathbf w^{\mathsf T}\operatorname{adj}(A)\mathbf w
=n_2w_0^2-2n_1w_0w_1+n_0w_1^2,
$$
$$
C_3=\mathbf w^{\mathsf T}\operatorname{adj}(U_2)\mathbf w
=V_2w_0^2-2V_1w_0w_1+V_0w_1^2.
\tag{14}
$$
二乘二伴随是线性的：
$\operatorname{adj}(A-\varepsilon U_2)
=\operatorname{adj}(A)-\varepsilon\operatorname{adj}(U_2)$。
普通三乘三块行列式展开于是给
$$
\boxed{
\Phi_R(B+\varepsilon)=\varepsilon^2C_2-\varepsilon^3C_3-\mathcal E_\Phi(\varepsilon),
}
\tag{15}
$$
其中全部原误差为
$$
\boxed{
\begin{aligned}
\mathcal E_\Phi(\varepsilon)={}&
(r_2-\varepsilon q)\det(A-\varepsilon U_2)\\
&-\mathbf r^{\mathsf T}\operatorname{adj}(A-\varepsilon U_2)\mathbf r\\
&+2\varepsilon\,\mathbf r^{\mathsf T}
\operatorname{adj}(A-\varepsilon U_2)\mathbf w.
\end{aligned}}
\tag{16}
$$
符号仍使用前篇固定规范 $\Phi_R=-\det\mathsf H$。式 (16) 的每个系数都普通属于 $(R_0,R_1,R_2,q)$，而这些均已明确回原。

形式代换 $T=B+\varepsilon$ 在三次系数空间为首一三角可逆变换。因此保前述全部原来源后，
$$
\boxed{
(\text{四个 }\Phi_R\text{ 系数})
=(C_2,C_3)
}
\tag{17}
$$
是在该原商中的整理想等式。它不是只检查首项，也不是从某次必要 resultant 的支集推回恒零性。

## 4. 完整 étale 二次方向，不挑根、不预付单头

$\det A=\Delta$ 已由旧 cofactor 支付，故
$$
\mathscr Q(W_0,W_1)=n_2W_0^2-2n_1W_0W_1+n_0W_1^2
\tag{18}
$$
的判别式为 $-4\Delta$，是原单位。由 (11)，实际 $[w_0:w_1]$ 是一个真正 projective 方向。整 $\Phi_R\equiv0$ 面上 $C_2=0$ 因而给这同一个二次的全部方向。

为给出不删降头的确定覆盖，置
$$
a=n_0,\quad b_0=n_1,\quad c=n_2,\quad q_1=a-2b_0+c.
$$
有显示普通覆盖
$$
\boxed{
4\Delta=a(-a+2c)-c^2+q_1(2a+2c-q_1).
}
\tag{19}
$$
因此三个基图 $a$、$c$、$q_1$ 为单位共同覆盖；没有假设其中某个在全图为单位。

在 $a$ 单位图，(18) 和 (11) 支付 $w_0$。精确地，若
$1=r w_0+s w_1$ 是 (10) 返回的单位式在原商中的像，则
$$
1=w_0\left(r^2w_0+2rsw_1
+s^2(2b_0w_1-cw_0)/a\right)
$$
由 $a w_1^2=2b_0w_0w_1-cw_0^2$ 得出，误差为 $s^2C_2/a$。所以可以使用整个首一二次
$$
z=w_1/w_0,\qquad z^2-\frac{2b_0}{a}z+\frac ca=0.
\tag{20}
$$
该二次的判别式为 $-4\Delta/a^2$，保两根，不选择某个复嵌入。

在 $c$ 单位图，同理使用
$$
z=w_0/w_1,\qquad z^2-\frac{2b_0}{c}z+\frac ac=0,
\tag{21}
$$
其判别式为 $-4\Delta/c^2$。

在 $q_1$ 单位图，二次在 $[1:1]$ 的值为旧图单位，所以
$w_0-w_1$ 由相同平方单位式支付。取
$$
z=\frac{w_1}{w_0-w_1},\qquad
z^2+\frac{2(c-b_0)}{q_1}z+\frac c{q_1}=0,
\tag{22}
$$
判别式为 $-4\Delta/q_1^2$。

这些三图给同一个有限局部自由秩2、étale 的相对方向环境；局部均保基 $(1,z)$。这不是新增一个可任意选根的自由参数，实际方向仍由 (1)、(4) 的固定 K 数据恢复。额外物理开部若继续局部化，只可按其真实单位像处理，不能无条件说最终全临界商仍为自由秩2。

## 5. 剩下 C3 在全二次中恰是一条普通线性式

仍保实际 $U_2$，不能用未知 norm 或新头将其反演。

在 $a$ 单位图，$C_3/w_0^2=V_0z^2-2V_1z+V_2$。完整短除为
$$
\boxed{
a(C_3/w_0^2)-V_0(az^2-2b_0z+c)
=2(b_0V_0-aV_1)z+(aV_2-cV_0).
}
\tag{23}
$$
所以在完整 (20) 的二次代数中，剩余原条件准确是一条线性式。其两个系数都可能为零；没有反其中任一项。

在 $c$ 单位图，相应显示返回为
$$
\boxed{
c(C_3/w_1^2)-V_2(cz^2-2b_0z+a)
=2(b_0V_2-cV_1)z+(cV_0-aV_2).
}
\tag{24}
$$

在 $q_1$ 图，令 $s=w_0-w_1$、$V_* =V_0-2V_1+V_2$，于是
$$
C_3/s^2=V_*z^2+2(V_2-V_1)z+V_2.
$$
精确短除给
$$
\boxed{
\begin{aligned}
q_1(C_3/s^2)-V_*(q_1z^2+2(c-b_0)z+c)
={}&2[q_1(V_2-V_1)-V_*(c-b_0)]z\\
&+q_1V_2-cV_*.
\end{aligned}}
\tag{25}
$$
(23)–(25) 的反向只除各已付基图系数及已实际支付的方向尺度平方。因此 (17) 与每图的“全二次加线性”是准确普通双向替换，不是只给一个 norm 必要式。

## 6. 完整原输入及零头、厚度、无穷远

此恒零面的输入必须同时保：

1. 固定实际 $n,V$ 的定义 (1)，尤其 $a_A^2$ 和实际 $a_Ca_Z$；不能换成自由 Hankel 条目。
2. 同一个 $R$ 及原 $h(Z,R)=0$、原 $h_R'(Z,R)$ 单位、实际 $H(R)$ 和三条 recurrence。
3. 原 $g=a_A^2a_Ba_C$、真实支持差、无基点 quartic pencil、值/germ 与尺度恢复。
4. 全部原 $P/N$、全部活动/confluent/零点 mean；q 的回返保前两篇的全部原误差。
5. 两头普通单位式 (10)，以及完整 (20)、(21) 或 (22) 和相应线性式，而不是任选一根或只留下 norm。

所有三个方向图均按 (19) 普通覆盖。各图的二次判别式为已付 $\Delta$ 的单位倍，故没有新增可分性假设；重数只来自还保留的原位置基和线性剩余式，不能删去这些厚度。

回到原参数图时使用与前两篇相同的两个 R 适配矩阵，同时运输 K、五次系数、真实列与 germ。原无穷远 A、B、C、Z 仍在这些实际图内，不能由常数 Möbius 改坐标推广一个固定数值 K 的特殊位置结论。

新增付款只有实际 $(w_0,w_1)$ 的普通单位理想。没有付款某个方向头、线性余式头、整三次某个系数或未知 norm。整个 $\Phi_R\equiv0$ 面是否最终为空仍待其余真实固定 K 与原物理条件；本篇没有启动任何 FIRST 或重开任何冻结数学尾。
