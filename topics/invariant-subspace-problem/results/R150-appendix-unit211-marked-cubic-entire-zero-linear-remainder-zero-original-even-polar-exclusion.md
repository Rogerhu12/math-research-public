# unit211：marked 三次整零面的线性余式整零原排除与真实方向唯一恢复

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇仍在同一固定 K、一般迹、exact-e2 与 $H(B)=0$ 原临界图内。研究的是 marked 三次 $\Phi_R(T)$ 全部四系数为零之后，前篇相对二次方向模型中的**线性余式全部系数也为零**的面。本篇证明这个整面是零环，包括全部幂零厚度。

这不等于整个 $\Phi_R\equiv0$ 面排空。更强的准确后果是：在整个整三次零面上，实际方向头 $w_0$ 与实际位置子式 $M_1$ 都有普通单位证书；无需在三个旧二次图间任选一个，方向全局唯一恢复为 $z=w_1/w_0=-M_0/(2M_1)$。原二次的最高系数 $n_0$ 不被付款，二次不称首一。非整零 marked 三次的双根支、整个 HB 及其它 e2 支仍保留。

证明不调用 HBx0 的 $q,f,\Lambda$ 或任何特图单位，不使用旧 $E\notin C_4$ 三半权 ruling 排除，不给 R 或 S 加 mean，也不运行或重开任何旧计算。

## 1. 完整原来源与本篇的新增面

沿用：

- [一般 HB 两原一 jet 与原 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob a0acaaaa3fda4492a64e5d282d83830ed9047f46；
- [marked Hankel 三次双根与两条二次位置式](R150-appendix-unit211-single-B-residual-mean-marked-Hankel-cubic-double-root-and-two-quadratic-position-rows.md)，blob 20324c8480a88c383803ba5fea8152a2abcbf0b0；
- [整 marked 三次零面的真实双头单位与完整方向模型](R150-appendix-unit211-single-B-marked-cubic-entire-zero-true-direction-unit-pair-and-complete-quadratic-linear-position-model.md)，blob 0ec8703b29c155b7a86d68b488764e4a88595905；
- [原 normal 极式消失与三阶接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，blob b70bc071de2edb69b94e408d423223bdc54e8c37，§2–5 的完整 $E_P,E_F,p_{11}$ 来源；
- [第二真实中心及实际 quartic pencil 恢复](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85，§1–3、§7–8 的真实四列、可逆基与无基点付款。

在真实 $R=[1:0]$ 帧中计算。固定 K、全部原列、germ 和尺度同时运输。令
$$
f_5=a_A^2a_Ba_Ca_Z,\qquad
n=K^{-1}\operatorname{coef}(f_5),\qquad
V=K^{-1}\operatorname{coef}(Ya_A^2a_Ca_Z).
\tag{1}
$$
实际 $A^2$ 不能换成自由四次。写
$$
H(T)=T^2+hT+k,\quad
R_j=n_{j+2}+h n_{j+1}+k n_j\quad(0\le j\le2),
$$
$$
w_j=V_{j+2}+h V_{j+1}+k V_j,\quad
q=kw_0+hw_1+w_2.
\tag{2}
$$
这里 $R_j$ 是原核余式，q 是前篇已完整返回原 B mean、P/N 与几何误差的实际配对。字母 k 仅指 H 的常数项，不是任何旧 W 图参数。

令 $\mathcal I$ 为包含全部原最高与第二梯度、全部活动/confluent mean、真实换基和位置定义的原理想，并加 $H(B)=0$ 与整 $\Phi_R\equiv0$ 的四个系数。前篇给出
$$
\Delta=n_0n_2-n_1^2\ \text{为原单位},\qquad
C_2=n_2w_0^2-2n_1w_0w_1+n_0w_1^2\in\mathcal I,
$$
$$
(w_0,w_1)=(1)\quad\bmod\mathcal I.
\tag{3}
$$
所有这些付款均有原普通乘子。

本篇再加三个实际位置式
$$
M_0=n_0V_2-n_2V_0,\quad
M_1=n_1V_0-n_0V_1,\quad
M_2=n_1V_2-n_2V_1,
$$
$$
\mathcal J=\mathcal I+(M_0,M_1,M_2).
\tag{4}
$$
它们准确表达前篇线性余式的整零面，而不是另选一个方向根。在每一个二次首项为单位的图上，余式整零当且仅当两个二次型 $C_2,C_3$ 成比例；二乘二 adjugate 是线性可逆映射，故等价于
$$
\begin{pmatrix}V_0&V_1\\V_1&V_2\end{pmatrix}
=\theta\begin{pmatrix}n_0&n_1\\n_1&n_2\end{pmatrix}.
$$
这也在含 nil 的环中成立。三个旧图 $n_0,n_2,n_0-2n_1+n_2$ 的单位理想覆盖及各图普通短除，给 (4) 的全覆盖；没有依点选择根。

## 2. 三个零面式、两个实际单位及全部普通余项

定义
$$
\theta=\frac{n_2V_0+n_0V_2-2n_1V_1}{2\Delta},
\qquad t_i=V_i-\theta n_i\quad(i=0,1,2).
$$
逐项恒等为
$$
2\Delta t_0=-n_0M_0-2n_1M_1,\qquad
2\Delta t_1=-n_2M_1-n_0M_2,
$$
$$
2\Delta t_2=n_2M_0-2n_1M_2.
\tag{5}
$$
所以
$$
w_0=\theta R_0+t_2+ht_1+kt_0\in\mathcal J.
\tag{6}
$$
前篇的真实单位 identity 因而支付 $w_1$；接着
$$
n_0w_1^2=C_2-n_2w_0^2+2n_1w_0w_1
\tag{7}
$$
支付 $n_0\in\mathcal J$，保其完整厚度。具体地，若 $i_w$ 是 (21) 的实际逆、$\epsilon_w=1-i_ww_1$，则
$$
n_0=i_w^2(C_2-n_2w_0^2+2n_1w_0w_1)
+(2\epsilon_w-\epsilon_w^2)n_0.
$$
由 $\Delta=n_0n_2-n_1^2$，
$$
i_n=-n_1/\Delta,\qquad
1-i_n n_1=n_0n_2/\Delta\in\mathcal J
\tag{8}
$$
给 n1 的普通逆。这里没有把 $n_0=0$ 当成只在支集成立。

需要的末递推也保留原误差：
$$
T_n=n_4+2hn_3-h^3n_1
=R_2+hR_1-(h^2+k)R_0+k(h^2+k)n_0.
\tag{9}
$$
因此 $T_n\in\mathcal J$。若需要 V 的同一式，则
$$
V_4+2hV_3-h^3V_1
=q-(h^2+2k)w_0+k(h^2+k)V_0.
\tag{10}
$$
所有符号尤其 (9) 中的 $-h^3n_1$ 都来自真实 recurrence。

## 3. 哪些是旧 e2 源，哪个偶式约束是新增

保真实可逆 ruling 基
$$
Q_{\rm can}=TFv_0+Fv_1+THv_2+Hv_3,\qquad v_0=\lambda\mathbf1,
$$
$$
U_{\rm can}=\tau_0F+HL_2,\qquad
L_2=\ell_2T^2+\ell_1T+\ell_0,
$$
$$
E_Q=Q-Q_{\rm can},\qquad E_U=U-U_{\rm can}.
\tag{11}
$$
$\lambda,\tau_0,\ell_2$、$F_4=[T^4]F$、真实四基行列式和 $\operatorname{Res}(F,H)$ 全为旧原单位。原零点尺度记为 $\rho$；完整最高式是
$$
F_P(T)=P(Q(T))+\rho U(T)^3.
\tag{12}
$$

先明确去重：以下两式属于已刊**整个 exact-e2**，不是本面新增。保原未缩放 P/N，旧 normal 源可写
$$
E_P=P_1+3\rho\tau_0^2L_2-d_P H,\quad
p_{11}=[T]P_1,\quad
E_F=\chi F+B_N+\rho mL_2^2,
\tag{13}
$$
其中 $\deg P_1\le1,\deg B_N\le2$，$E_P,E_F,p_{11}$ 的系数全是已刊原来源，$\chi$ 是旧单位。若旧正文采用 $\rho=1$ 规范，只是将原 P/N 同除旧单位 $\rho$ 后的同式，不选择任何立方根。

写 $F=\sum_{i=0}^4f_iT^i$。准确普通差为
$$
e_\ell=\ell_1-h\ell_2
=\frac{[T]E_P-h[T^2]E_P-p_{11}}{3\rho\tau_0^2},
$$
$$
e_3=f_3-2hf_4
=\frac{[T^3]E_F-2h[T^4]E_F-2\rho m\ell_2e_\ell}{\chi}.
\tag{14}
$$
二者已经在 $\mathcal I$。本篇不将它们重记为新位置方程。

真正新增的是
$$
O_F=f_1-hf_2+h^3f_4\in\mathcal J.
\tag{15}
$$
其完整普通返回如下。令 $\mathbb V=[v_0,v_1,v_2,v_3]$；实际 $n(Q)=0$，故字面向量身份
$$
\begin{pmatrix}n(XF)\\n(YF)\\n(XY^2H)\\n(Y^3H)\end{pmatrix}
=-\mathbb V^{-1}n(E_Q)
$$
给 $n(YF)$ 的完整原返回，逆只用旧 $\det\mathbb V$。逐项有
$$
\boxed{
n_1O_F=n(YF)-n_0(f_0-kf_2)-R_0f_2-n_3e_3-T_nf_4.
}
\tag{16}
$$
用 (8) 乘回，并保
$$
O_F=i_n(n_1O_F)+(1-i_nn_1)O_F,
$$
便给 (15) 的原乘子，未反任何新多项式头。

现在作常数可逆平移
$$
x=T+h/2,\qquad \bar H(x)=H(x-h/2)=x^2+k-h^2/4.
$$
对实际 $F(x-h/2)$ 取偶部 $\bar F$，差恰为
$$
\delta F=e_3x^3+\left(O_F+\frac{3h^2}{4}e_3\right)x.
\tag{17}
$$
对实际 $L_2(x-h/2)$ 取偶部 $\bar L$，差恰为 $e_\ell x$。所以 $\bar F,\bar H,\bar L$ 是字面偶多项式，并且
$$
U_*=\tau_0\bar F+\bar H\bar L,\qquad
\delta U=U-U_*=E_U+\tau_0\delta F+\bar H e_\ell x
\tag{18}
$$
保全部原误差。没有把一个仅在 reduced 点偶的式子替换成字面偶式。

## 4. 原 A² 隔离给单位幂等方向，保完整向量误差

真实物理 K 列给前篇的字面身份
$$
\ell_V(Q)=\zeta e_B,\qquad \ell_V(U)=0,
$$
$$
\zeta=\frac{\kappa(B-A)^2(B-C)(B-Z)}{\omega_Bk_{RB}}
\quad\text{为旧单位}.
\tag{19}
$$
齐次版本用真实括号与同一尺度；其中 A germ 的 value 加项仍由实际 $a_A^2$ 一起杀掉。

令 $F_V=\ell_V(YF)$，$\psi=\operatorname{coord}_B-\operatorname{coord}_{A,0}$，
$d_i=\psi(v_i)$。由 (11) 得
$$
\tau_0F_V
=-\ell_2q-e_\ell w_1-(\ell_0-k\ell_2)w_0-\ell_V(E_U).
\tag{20}
$$
此外前篇完整单位式可写
$$
\zeta=d_2w_1+E_\zeta,
$$
$$
E_\zeta=-\frac{d_1\ell_2}{\tau_0}q
+\left[d_3-\frac{d_1(\ell_0-k\ell_2)}{\tau_0}\right]w_0
-\frac{d_1e_\ell}{\tau_0}w_1
+\psi(\ell_V(E_Q))-\frac{d_1}{\tau_0}\ell_V(E_U).
\tag{21}
$$
故可在 (7) 使用的实际普通逆是
$$
i_w=d_2/\zeta,\quad 1-i_ww_1=E_\zeta/\zeta\in\mathcal J.
$$

定义字面的原系数与误差
$$
\gamma=d_2,\quad \beta=(v_2)_{A,0},\quad
E_v=v_2-\gamma e_B-\beta\mathbf1.
\tag{22}
$$
由 (21)，$\gamma$ 的实际普通逆是
$$
i_\gamma=w_1/\zeta,\qquad
1-i_\gamma\gamma=E_\zeta/\zeta.
\tag{23}
$$
特别没有凭一个自由 Gram 方向付款 $\gamma$。

令
$$
\Pi(v)=v-v_{A,0}\mathbf1-\psi(v)e_B.
$$
它字面杀 $\mathbf1,e_B$。对 $\ell_V(Q)=\zeta e_B$ 用它，得到
$$
w_1E_v=-F_V\Pi(v_1)-w_0\Pi(v_3)-\Pi(\ell_V(E_Q)).
\tag{24}
$$
再以 $E_v=i_w(w_1E_v)+(1-i_ww_1)E_v$ 回返，故 E_v 的全部实际四坐标都在 $\mathcal J$。这保留真实 dual 坐标，未把它只投影到三个 value。

## 5. 全原 P 的奇部：保立方项，并用原 F/H 逆两次普通返回

置真实常向量
$$
u=v_1-\frac h2v_0,\qquad w=v_3-\frac h2v_2.
$$
原四基 $[v_0,u,v_2,w]$ 仍可逆且行列式不变。定义
$$
Q_*=\bar F u+\bar H w+\gamma x\bar H e_B.
\tag{25}
$$
由于 P 沿全单位方向平移不变，从 (11)、(17)、(22) 精确得到
$$
Q=Q_*+s(x)\mathbf1+\delta Q,\qquad
\delta Q=E_Q+\delta F\,u+x\bar H E_v,
$$
$$
s(x)=\lambda xF(x-h/2)+\beta x\bar H.
\tag{26}
$$
没有删除 $\delta Q$ 的任一实际坐标。

完整普通 Taylor 返回是
$$
\begin{aligned}
\mathscr P_*:=P(Q_*)+\rho U_*^3
={}&F_P-DP(Q_*)[\delta Q]
-\frac12D^2P(Q_*)[\delta Q,\delta Q]-P(\delta Q)\\
&-\rho\delta U(3U_*^2+3U_*\delta U+\delta U^2).
\end{aligned}
\tag{27}
$$
因此它的全部系数属于 $\mathcal J$，而非只保某个投影的必要值。

写
$$
A_P=DP(u)[e_B],\quad
B_P=D^2P(u)[w,e_B],\quad
C_P=DP(w)[e_B],\quad D_P=P(e_B).
$$
对 $\operatorname{Odd}(G)=(G(x)-G(-x))/2$，字面得到
$$
\boxed{
\operatorname{Odd}(\mathscr P_*)
=\gamma x\bar H
\left[\bar F^2A_P+\bar F\bar H B_P
+\bar H^2(C_P+\gamma^2x^2D_P)\right].
}
\tag{28}
$$
特别保留了 $\gamma^3x^3\bar H^3P(e_B)$，没有把它误作偶项或漏掉。

记方括号为 $\mathcal T$。$x\bar H$ 首一，故按它普通多项式除法，从奇部系数返回 $\gamma\mathcal T$ 的全部系数；再由 (23)
$$
\mathcal T=i_\gamma(\gamma\mathcal T)+(1-i_\gamma\gamma)\mathcal T
$$
给 $\mathcal T$ 的全部系数。这里只取消首一多项式乘法，没有反演参数 x 的值。

原无基点 pencil 已有 ordinary Bézout
$$
I_FF+I_HH=1
\tag{29}
$$
（实际 Sylvester adjugate 除已付 resultant）。平移后仍同式。令 $\epsilon=I_F\delta F$，则
$$
I_F\bar F+I_H\bar H=1-\epsilon.
$$
以下 $\operatorname{ct\,rem}_{\bar H}$ 指按首一二次短除后取常数项；这是固定线性 ordinary 运算。因为 $\bar H$ 首一，常数 A_P 在此余环仍是该常数，有准确恒等式
$$
\boxed{
A_P=\operatorname{ct\,rem}_{\bar H}(I_F^2\mathcal T)
+A_P\operatorname{ct\,rem}_{\bar H}(2\epsilon-\epsilon^2).
}
\tag{30}
$$
右端全部回 $\mathcal J$。然后字面除以 $\bar H$：
$$
\mathcal T_1=(\mathcal T-\bar F^2A_P)/\bar H
=\bar F B_P+\bar H(C_P+\gamma^2x^2D_P).
$$
再次使用同一旧逆，准确有
$$
B_P=\operatorname{ct\,rem}_{\bar H}(I_F\mathcal T_1)
+B_P\operatorname{ct\,rem}_{\bar H}(\epsilon).
\tag{31}
$$
最后
$$
\mathcal T_2=(\mathcal T_1-\bar F B_P)/\bar H
=C_P+\gamma^2x^2D_P.
\tag{32}
$$
于是 $C_P=[x^0]\mathcal T_2$、$\gamma^2D_P=[x^2]\mathcal T_2$ 都有完整普通返回；D_P 再用 (23) 支付，具体为
$$
D_P=i_\gamma^2(\gamma^2D_P)
+\bigl[2(1-i_\gamma\gamma)-(1-i_\gamma\gamma)^2\bigr]D_P.
$$
四项无一遗漏，特别得到
$$
\boxed{A_P,\ B_P,\ C_P,\ D_P\in\mathcal J.}
\tag{33}
$$

## 6. 实际 Frobenius 二次极式给普通 1，不反半权因子

原代数与迹始终是
$$
\mathscr A=\mathscr R[\varepsilon]/(\varepsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad
\tau=(a,d;b,c),\quad a+b+c=1,
$$
其中 $d,b,c$ 为旧原单位。原 cubic
$$
P(v)=\frac12\tau(v^3)-\frac32\tau(v)\tau(v^2)+\tau(v)^3.
$$
定义
$$
Q_B(v)=v_B^2-2\tau(v)v_B-\tau(v^2)+2\tau(v)^2.
$$
直接微分给
$$
DP(v)[e_B]=\frac{3b}{2}Q_B(v).
\tag{34}
$$
令 $\mathcal B_B$ 为 $Q_B$ 的对称双线性形式，即完整 polar 的一半。则
$$
\mathcal B_B(e_B,v)=(1-2b)(v_B-\tau(v)).
\tag{35}
$$
这个因子 2 的约定与 (28) 一致：
$$
Q_B(u)=2A_P/(3b),\quad
\mathcal B_B(u,w)=B_P/(3b),\quad
Q_B(w)=2C_P/(3b).
\tag{36}
$$

为使全基来源完全明确，对任一 v 模全单位取
$$
v^0=v-v_{A,0}\mathbf1,\qquad
z=\tau(v)-v_{A,0},\quad y=v_B-v_{A,0},\quad r=v_C-v_{A,0}.
$$
此时 $v^0_{A,0}=0$，故 $\tau((v^0)^2)=by^2+cr^2$，而
$$
Q_B(v)=2z^2-2zy+(1-b)y^2-cr^2.
$$
真实三坐标矩阵为
$$
M=\begin{pmatrix}
2&-1&0\\-1&1-b&0\\0&0&-c
\end{pmatrix},\qquad
\det M=-c(1-2b).
\tag{37}
$$
从 $(v_{A,1},y,r)$ 到 $(z,y,r)$ 的行列式是旧 d；没有反 a 或任一新 trace 头。

令 T 的三列是 u、w、v2 在这个实际商三基中的坐标。写
$$
\delta_4=\det[v_0,v_1,v_2,v_3],\qquad
\delta=\det T=-d\delta_4/\lambda.
\tag{38}
$$
这是字面的行列式：$[1,u,w,v_2]$ 由原四基交换最后两列再除 $\lambda$ 得到，而上述真实商坐标变换的行列式为 d。故 $\delta$ 是旧单位，且不依赖把 $E_v$ 先置零。

令 $S=T^{\mathsf T}MT$。由 (36)，$S_{11},S_{12},S_{22}$ 已全部属于 $\mathcal J$。精确展开
$$
\det S=S_{11}S_{22}S_{33}+2S_{12}S_{13}S_{23}
-S_{11}S_{23}^2-S_{22}S_{13}^2-S_{33}S_{12}^2.
$$
故
$$
\boxed{1-2b=-\frac{\det S}{c\delta^2}\in\mathcal J.}
\tag{39}
$$
这里不是反演 $1-2b$；它被原系数普通返回为零。

再用实际 $v_2=\gamma e_B+\beta\mathbf1+E_v$ 与 (35)，所有剩余矩阵项准确为
$$
S_{13}=\gamma(1-2b)(u_B-\tau u)+\mathcal B_B(u,E_v),
$$
$$
S_{23}=\gamma(1-2b)(w_B-\tau w)+\mathcal B_B(w,E_v),
$$
$$
S_{33}=\gamma^2(1-2b)(1-b)
+2\gamma(1-2b)((E_v)_B-\tau E_v)+Q_B(E_v).
\tag{40}
$$
它们全返回 $\mathcal J$，包括所有 E_v 的二次项。

最后令 $\mathbf e_3=(0,0,1)^{\mathsf T}$，$r_*=\operatorname{adj}(T)\mathbf e_3$。字面有
$$
r_*^{\mathsf T}Sr_*=-c\delta^2.
$$
因此得到完整普通终端
$$
\boxed{1=-\frac{r_*^{\mathsf T}Sr_*}{c\delta^2}\in\mathcal J.}
\tag{41}
$$
全部分母仅为原已付单位：$\Delta,\zeta,\rho,\tau_0,\chi,\lambda,d,b,c,\delta_4$、原 pencil resultant 和非零有理常数。中间 $w_1,n_1,\gamma$ 的每次付款已用 (7)–(8)、(21)–(24) 的实际逆误差替换，不需将任何未付头加进基环。

## 7. 整 Phi 零面上的全球 w0、M1 单位与唯一方向

以下回到原 $\mathcal I$，不再加入三个 $M_i$。先说明从 (41) 提取的普通证书结构。所有返回步骤只做有限次加、乘、首一短除及旧单位逆；故按三个 $M_i$ 标签保留这一有限 DAG，可以写成字面
$$
1=U_0M_0+U_1M_1+U_2M_2+E,\qquad E\in\mathcal I.
\tag{42}
$$
这里的 $U_i$ 是 (5)–(41) 的实际普通乘子，不是假定一个 radical 或逐点覆盖证书。

### 7.1 先完整支付 w0，不把 n0 当作单位

C3 的真实来源与 C2 同时保留：
$$
C_3=V_2w_0^2-2V_1w_0w_1+V_0w_1^2\in\mathcal I.
$$
在 (21) 置
$$
A_w=d_3-\frac{d_1(\ell_0-k\ell_2)}{\tau_0},\qquad
a_w=A_w/\zeta,\quad
e_w=(E_\zeta-A_ww_0)/\zeta.
$$
式 (21) 表明 $e_w\in\mathcal I$，并且准确有
$$
1-i_ww_1=a_ww_0+e_w,\qquad i_w=d_2/\zeta.
\tag{43}
$$
令
$$
J_w=2-2a_ww_0-e_w,
$$
$$
\mathfrak t_n=i_w^2(2n_1w_1-n_2w_0)+a_w(2-a_ww_0)n_0,
$$
$$
\mathfrak t_V=i_w^2(2V_1w_1-V_2w_0)+a_w(2-a_ww_0)V_0,
$$
$$
E_n=i_w^2C_2+e_wJ_wn_0,\qquad
E_V=i_w^2C_3+e_wJ_wV_0.
$$
直接用两次差幂，得到未取商的准确身份
$$
\boxed{n_0=w_0\mathfrak t_n+E_n,\qquad V_0=w_0\mathfrak t_V+E_V.}
\tag{44}
$$
这里 $E_n,E_V\in\mathcal I$。因而不是仅在 $w_0=0$ 的几何点上宣布 $n_0,V_0$ 消失。

记
$$
m_0=\mathfrak t_nV_2-n_2\mathfrak t_V,\quad
m_1=n_1\mathfrak t_V-\mathfrak t_nV_1,\quad
m_2=n_1-km_1,
$$
$$
e_0=E_nV_2-n_2E_V,\quad
e_1=n_1E_V-E_nV_1,\quad
e_2=-V_1R_0-ke_1.
$$
则
$$
M_i=w_0m_i+e_i\quad(i=0,1,2),\qquad e_i\in\mathcal I.
\tag{45}
$$
第三条特别来自字面原 recurrence
$$
\boxed{M_2=n_1w_0-V_1R_0-kM_1,}
\tag{46}
$$
没有反 n0、V0 或任一新的参数头。

将 (45) 代入 (42)，定义
$$
i_0=U_0m_0+U_1m_1+U_2m_2,\qquad
\epsilon_0=E+U_0e_0+U_1e_1+U_2e_2.
$$
便得到整个整三次零面上的实际普通逆
$$
\boxed{1-i_0w_0=\epsilon_0\in\mathcal I.}
\tag{47}
$$

### 7.2 不倒 w0 的普通定义，并完整支付 M1

为使未取商误差也保留，先在原环字面定义
$$
z=i_0w_1,\qquad
\bar C_2=n_2-2n_1z+n_0z^2,\quad
\bar C_3=V_2-2V_1z+V_0z^2.
$$
在原临界商它就是 $z=w_1/w_0$ 及 $\bar C_j=C_j/w_0^2$。完整差为
$$
\bar C_2=i_0^2C_2
+\epsilon_0[(2-\epsilon_0)n_2-2n_1z],
$$
$$
\bar C_3=i_0^2C_3
+\epsilon_0[(2-\epsilon_0)V_2-2V_1z].
\tag{48}
$$
故二者全回 $\mathcal I$，没有先从整除假设丢掉 nil 误差。

两个实际位置恒等式为
$$
\boxed{
M_0+2M_1z=n_0\bar C_3-V_0\bar C_2,\qquad
M_2+M_1z^2=n_1\bar C_3-V_1\bar C_2.
}
\tag{49}
$$
将它们代回 (42)，置
$$
i_1=U_1-2zU_0-z^2U_2,
$$
$$
\epsilon_1=E+(U_0n_0+U_2n_1)\bar C_3
-(U_0V_0+U_2V_1)\bar C_2.
$$
于是
$$
\boxed{1-i_1M_1=\epsilon_1\in\mathcal I.}
\tag{50}
$$
M1 因而是**整个**整 $\Phi_R=0$ 原图的单位，而不仅是某个二次图上的首项。

最后方向恢复也有未取商形式：
$$
\boxed{
2z+i_1M_0
=i_1(n_0\bar C_3-V_0\bar C_2)+2\epsilon_1z.
}
\tag{51}
$$
在实际原临界商中即
$$
\boxed{w_0,\ M_1\text{ 均为单位},\qquad
z=\frac{w_1}{w_0}=-\frac{M_0}{2M_1}.}
\tag{52}
$$
真实全二次仍是 $n_0z^2-2n_1z+n_2=0$。没有付款 n0，不能将这个全球二次写成首一二次；也没有任取一个复根或删掉原位置厚度。前篇三个二次图的方向首项付款是 (52) 的局部后果。

本篇没有证明整个 $\Phi_R=0$ 位置基有限或为空。完整 $h(Z,R)$、$A^2CZ$、原所有 P/N、mean 和尺度仍与 (48)–(52) 一起保留。

## 8. 全图、无穷远和普通来源范围

R 的两个旧图同时运输 K、全部六系数、真实物理列与 germ；本篇的平移 $T\mapsto x-h/2$ 只是该同一帧内行列式一的基变换。A、C 或 Z 为无穷远时，(1)、(19) 用其齐次括号版本；$\zeta$ 仍由真实 A value/germ 隔离支付，未删 value 加项。B/S 在 R 适配的有限图内由旧分离单位覆盖。

所有短除使用首一 H、首一 $xH$ 或旧 resultant 的明确逆；没有在一般含 nil 底环使用 UFD 约去未知函数，没有用支集空替代 ordinary 1。式 (5)–(51) 给连续的原乘子 DAG，若在任何临时表示中使用一个已付条件单位的逆，可用其已显示的逆误差逐次差幂回填。

独立局部纸核范围：stable 对 (34)–(41) 的 Frobenius 矩阵、双线性因子、det/adj 末端做了纯手核；不将该局部核扩大为本篇位置恢复或全源审核。本稿全文没有数学程序执行。旧所有冻结尾不变。

本篇完成的是整 $\Phi_R=0$ 下**线性余式整零面**的完整原排除，以及整个整三次零面上的 $w_0,M_1$ 普通付款和真实方向唯一恢复。未将 n0、另一个权重头或原位置分母偷偷取逆。一般 HB 的非整零 marked 双根支和整个不变子空间主问题仍未完成。
