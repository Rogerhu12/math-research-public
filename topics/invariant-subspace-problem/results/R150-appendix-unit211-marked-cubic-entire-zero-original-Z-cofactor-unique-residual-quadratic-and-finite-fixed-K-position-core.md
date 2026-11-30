# unit211：整 marked 三次零面的真实零行余因子、唯一残余二次与有限固定 K 位置核心

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 本篇限于同一固定 K、general-trace、exact-e2、HB 及整个 marked 三次恒零图。它不使用已经排空的 HB 零 mean 图的特殊单位。

本篇的新完整接口是：真实零行决定整个 H，B 与 S 留在同一个首一二次代数；再由一般 HB 的真实 ruling 重建带原误差的三点极式及 A²C 三次。这个未首一三次的判别式，在整个二次环境中的范数不恒零。因原 ordered R/Z 曲线几何整，所得**实际位置环境为有限 QQ-代数**，包括所有 nil 厚度和全部位置共轭。

这不宣布该位置环境为空，不宣布任意物理尺度下的整个临界商为有限 QQ-向量空间，也不以有限位置环境代替完整 P/N、三个活动/confluent mean 或实际尺度相容。没有生成或执行范数、消元、乘法矩阵或新的 FIRST。

## 1. 同一原图、准确来源与独立于 xB=0 的范围

准确使用同一原图的：

- [一般 HB 两原一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob **a0acaaaa3fda4492a64e5d282d83830ed9047f46**；§2(5)–(15) 的实际 K、四列、germ、R 适配帧、无基点及两根来源。本文不加 xB=0。
- [整 marked 零面的真实 pencil 剪切、倒数系数与权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；特别 §2–5 的实际平移、真实 U 和全部误差。
- [真实 Z 自极、第二矩与 UB 二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**；§1 的 A∞ 单位及 §3(8)–(13) 的 rZ、eC 和完整因式误差。
- [唯一原 N、J 除子与三个剩余 mean](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；§7 的 H(A)、H(C)、A−S、C−S 普通付款，范围是当前一般 HB。
- [原有序 R/Z 曲线的完整图](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，blob **394ab47f22ba38224dde9e81e7227b3410bb6d2e**。这里只使用其 §1–5 关于固定 K 的纯几何多项式身份和有序非对角曲线的同构；这些身份不含迹权或 xB。该稿后半零 mean 临界模型不迁入。
- [未首一三次的双活动恢复](R150-appendix-unit211-single-B-zero-mean-true-cubic-double-activity-recovery-and-four-position-original-model.md)，blob **ff2d4fc57858419e68e2ccc890ff1ad204869e8a**。该旧稿的临界范围是 HBx0，不能直接引用其 ζ、Δ 或位置原源付款。本文 §4–6 在一般 HB 重新给这些实际来源；仅复用其对任意首一三次都成立的普通判别式恒等式。

原理想记 I，含全部真实 P/N 系数、原 mean、位置、尺度、列和 germ 定义、HB 与整个 marked 三次零条件。活动代数仍为 dual A 块加 B、C 两个简单块，迹为 τ=(a,d;b,c)，不反 a。

在任一真实 R 适配帧，R=∞，其它 A、B、C、Z、S 均有限；所有旧原差与 primitive 代表沿同一个 Möbius 变换运输。固定
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad k_P(T)=v(P)^{\mathsf T}K v(T).
$$
原核为
$$
K_0=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
实际变换 M 后始终使用
$$
K_M=(\operatorname{Sym}^5M)^{\mathsf T}K_0\operatorname{Sym}^5M.
\tag{2}
$$
下文任何有限位置特化均使用该同一 K；未把任意 R 搬成固定 K0 的已闭端点。

## 2. 由真实零行唯一恢复整个 H：普通误差

先在 08eb 的实际平移帧写
$$
H=T^2+hT+k,\quad a_Z=T-Z,\quad
r_Z=Z^2-k,\quad j_Z=h+2Z,
$$
$$
U=A_\infty H^2+\tau_0CT^2+\delta_U,\qquad
e_C=\tau_0C+A_\infty j_Z^2.
$$
A∞、τ0、C 均为旧单位；rZ、eC、δU 的每个系数由 4ea378 §3 的原身份返回。其完整因式式立即重写为
$$
\boxed{
U=A_\infty a_Z^2(2H-a_Z^2)+\mathcal E,
\qquad
\mathcal E=\delta_U+e_CT^2-2A_\infty r_Zj_ZT+A_\infty r_Z^2 .
}
\tag{3}
$$
这个式子保 rZ 与其平方，没有先在支集上令 k=Z²。

(3) 在任意另一个 R 适配仿射帧仍成立：将 T、Z、H、U 和误差同时作同一实际平移或非零斜率仿射变换，除去相应已付首项，使 H 首一。特别若旧实际中心平移为 t，则只把右侧误差替换为原多项式在 T−t 的值，不删除 t=0 或任何位置厚度。以下统一在任一这样的帧记 T、Z、H。

由真实自极，普通多项式
$$
\mathcal W(T)=\frac{k_Z(T)}{(T-Z)^2}
=w_3T^3+A T^2+P T+Q
\tag{4}
$$
有字面零余数。除法是首一多项式短除，不反 T−Z。其最高系数
$$
w_3=k_{RZ}
\tag{5}
$$
正是原 U(R) 的位置源。令 sZ=γZ/ωB 为原零列尺度，则 U=sZ kZ，且 U5=sZ w3。定义
$$
\overline U=U-U_5(T-Z)^2T^3
=s_Z(T-Z)^2(AT^2+PT+Q).
\tag{6}
$$
设 a∞=sZ A，并令
$$
\mathcal E_0=\mathcal E-U_5(T-Z)^2T^3,\qquad
\delta_a=[T^4]\mathcal E_0.
$$
将 (3) 减去 (6) 中的五次修正后，两边次数至多四，准确有
$$
a_\infty-A_\infty=\delta_a\in I.
\tag{7}
$$
这里 a∞ 是真实四次首项尺度，区别于线性多项式 aZ=T−Z。式 (7) 普通支付 a∞ 和 A：只使用旧 A∞ 与 sZ 的逆，误差正是 δa。

定义唯一的首一二次
$$
\boxed{
H_{\rm pos}(T)
=\frac12\left(T^2+\frac PA T+\frac QA+(T-Z)^2\right).
}
\tag{8}
$$
它只依赖 ordered (R,Z)、真实 K 和原 A 逆，不含 B、S、迹权或物理整体尺度。

完整恢复误差由下式给出：
$$
\boxed{
2a_\infty(T-Z)^2(H_{\rm pos}-H)
=\mathcal E_0-\delta_a(T-Z)^2(2H-(T-Z)^2).
}
\tag{9}
$$
右端字面可被首一 (T−Z)² 整除；取其普通商，再除旧单位 2a∞，得到 Hpos−H 的全部系数。没有在 T=Z 评价后取消未知函数。两二次都首一，故差至多一次：
$$
H_{\rm pos}-H=\epsilon_hT+\epsilon_k,\qquad \epsilon_h,\epsilon_k\in I.
\tag{10}
$$

为方便写出后续实际坐标，令 p=P/A、q=Q/A，则
$$
\boxed{
H_{\rm pos}=T^2+\left(\frac p2-Z\right)T+\frac{q+Z^2}{2}.
}
\tag{11}
$$
若确需恢复 08eb 的原平移 t，则先明确记原中心帧为 $T_c$、$Z_c$、$H_c=T_c^2+h_cT_c+k_c$；当前帧满足 $T=T_c+t$、$Z=Z_c+t$、$H(T)=H_c(T-t)$。下式中的 $r_Z$ 始终是原中心帧的 $Z_c^2-k_c$，不是当前帧的 $Z^2-k$：
$$
\boxed{
(p+2Z)t-(Z^2-q)=2\epsilon_k+2t\epsilon_h-2r_Z.
}
\tag{12}
$$
p+2Z 等于旧 2jZ 加 2εh，因而有同图普通逆；没有取一个新的中心根。本文的位置核心本身不需要倒 p+2Z。

在 HB 面保整式
$$
H_{\rm pos}(B)=H(B)+\epsilon_hB+\epsilon_k\in I,\qquad
S_{\rm pos}=-\left(\frac p2-Z\right)-B.
\tag{13}
$$
Spos−S=−εh。所有旧 S 差、F(S)、kSZ、kSB 的运输都以这个普通差作有限差商，保两个 B 根。Hpos 的判别式
$$
\frac{p^2-4pZ-4Z^2-8q}{4}
\tag{14}
$$
在实际图上的单位来自旧 (B−S)² 与 (10)–(13)，不先对自由位置环境取逆。

## 3. 一般 HB 的真实 S 行，不能迁零 mean 单位

本节先使用原实际 H、S。由一般 a0ac 的同一真实 ruling，
$$
Q_{\rm can}(T)=TF(T)v_0+F(T)v_1+TH(T)v_2+H(T)v_3,\quad v_0=\lambda\mathbf1,
$$
$$
U_{\rm can}(T)=\tau_0F(T)+H(T)L(T),
\qquad E_Q=Q-Q_{\rm can},\quad E_U=U-U_{\rm can}.
$$
令 HB=H(B)、r=F(S)/F(B)。旧无基点、HB、H(S)=HB 及 hB=S−B 已支付 r、F(B)、F(S)、hB；不使用 xB=0。

准确原误差为
$$
\begin{aligned}
E_S={}&Q(S)-rQ(B)-\lambda F(S)(S-B)\mathbf1\\
={}&H_B[(S-rB)v_2+(1-r)v_3]+E_Q(S)-rE_Q(B),\\
E_{US}={}&U(S)-rU_B\\
={}&H_B[L(S)-rL(B)]+E_U(S)-rE_U(B).
\end{aligned}
\tag{15}
$$
真实 B 坐标给 Q_B(B)=0、Q_B(S)=kSB/ωB²。故
$$
\frac{k_{SB}}{\omega_B^2}
=\lambda F(S)(S-B)+(E_S)_B
\tag{16}
$$
普通支付 kSB。另一方面 U(S)=γZ kSZ/ωB 及 (15) 普通支付 kSZ。这两个付款本节已在一般 HB 给出，并非沿旧 HBx0 引用。

置
$$
\widetilde r=\frac{k_{SZ}}{k_{BZ}},\quad
\epsilon_r=E_{US}/U_B=\widetilde r-r,
$$
$$
E_{\rm phys}=E_S-(E_S)_B\mathbf1-\epsilon_rQ(B).
$$
则字面
$$
\boxed{
Q(S)-\frac{k_{SZ}}{k_{BZ}}Q(B)
-\frac{k_{SB}}{\omega_B^2}\mathbf1=E_{\rm phys}\in I^4.
}
\tag{17}
$$
原 Q(R)=κ/ωB·1；在保独立列定义的大呈示中，另记其误差 ER。

## 4. 三点极式的全部 A²BCZ 来源与 ζ 单位

定义实际向量和五次
$$
\begin{aligned}
\mathfrak v={}&k_{BZ}k_{RB}v(S)-k_{SZ}k_{RB}v(B)
-k_{SB}k_{BZ}v(R),\\
\mathcal V(T)={}&K(\mathfrak v,v(T)).
\end{aligned}
\tag{18}
$$
令
$$
E_{\rm comb}=k_{BZ}k_{RB}E_{\rm phys}-k_{SB}k_{BZ}E_R.
$$
由 (17) 和 kRB=κωB，对每个真实活动列 wi 有
$$
K(w_i,\mathfrak v)=\omega_BE_{{\rm comb},i}.
\tag{19}
$$
所以实际四列及原 A germ
$$
w_A=\kappa v(A)/k_{RA},\quad
w_{A1}=\kappa\theta_A(v/k_R)'_A,\quad
w_B=v(B)/\omega_B,\quad w_C=\kappa v(C)/k_{RC}
$$
准确给
$$
\begin{aligned}
\mathcal V(A)&=\frac{k_{RA}\omega_B}{\kappa}E_{{\rm comb},A},\\
\mathcal V'(A)&=\frac{k_{RA}\omega_B}{\kappa\theta_A}
E_{{\rm comb},A1}+\frac{k'_R(A)}{k_{RA}}\mathcal V(A),\\
\mathcal V(C)&=\frac{k_{RC}\omega_B}{\kappa}E_{{\rm comb},C},\\
\mathcal V(B)&=0,\qquad
\mathcal V(Z)=-k_{SB}k_{BZ}k_{RZ}.
\end{aligned}
\tag{20}
$$
第二行保留真实 germ 的 value 项，未以裸导数替换物理列。

设 f5=(T−A)²(T−B)(T−C)(T−Z)，ζ=[T⁵]V。固定五行 Hermite 矩阵，在次数≤4基上分别为 A 值、A 导数、B/C/Z 值；其行列式由原互异差构成，是旧单位。用其伴随把 (20) 五值回为唯一次数≤4多项式 RV，便有完整普通身份
$$
\boxed{\mathcal V=\zeta f_5+\mathcal R_V,\qquad
\operatorname{coef}\mathcal R_V\subset I.}
\tag{21}
$$
这是固定有限线性回返的定义，没有执行矩阵运算。

令 n=K^{-1}coef(f5)，取齐次五次线性泛函
$$
\ell_S=\frac{(X-BY)Y^4}{S-B}.
$$
它在 v(S) 取 1，在 v(B)、v(R) 取 0。因此
$$
\boxed{
\zeta\,\ell_S(n)=k_{BZ}k_{RB}
-\ell_S(K^{-1}\operatorname{coef}\mathcal R_V).
}
\tag{22}
$$
kBZ、kRB 都是旧单位，故 ζ 有普通 inverse，仍无 xB 假设。

把 S 换成 (13) 的 Spos 时，对 (18) 的每个多项式 p(S) 逐项使用
$$
p(S_{\rm pos})-p(S)
=(S_{\rm pos}-S)\sum_{j\ge1}p_j
\sum_{i=0}^{j-1}S_{\rm pos}^{j-1-i}S^i.
\tag{23}
$$
分母只用此前旧单位，逆差用 u⁻¹−v⁻¹=(v−u)/(uv)。这样 (20)–(22) 的全部新误差仍普通回 (10)，而最终 V 只含 R,Z,B 和同一 K。以下均用这个位置版本。

## 5. 不预倒 ζ 的三次定义及原双根返回

在任何位置底环先作两个首一除法，定义
$$
\mathcal V=(T-B)Q_4,\qquad
Q_4=(T-Z)C_3+e_0,\qquad
C_3=c_3T^3+c_2T^2+c_1T+c_0.
\tag{24}
$$
第一式零余数字面成立；第二式始终是定义。由 (20) 有
$$
(Z-B)e_0=-k_{SB}k_{BZ}k_{RZ}.
\tag{25}
$$
在真实位置图 Z−B 已付单位，所以 e0 有明确原返回。定义 (24) 本身不倒 Z−B，也不倒 ζ；最高系数 c3=ζ。

由 (21)、(24) 的同一首一除法，
$$
C_3-\zeta(T-A)^2(T-C)=\mathcal R_C,\qquad
\deg\mathcal R_C\le2,\quad\operatorname{coef}\mathcal R_C\subset I.
\tag{26}
$$
其原来源包含 RV、e0 和 (23)，保全部厚度。

只在原实际支持上使用 (22) 的 ζ 逆，记
$$
C_3/\zeta=T^3+p_3T^2+q_3T+r_3,\quad
\Delta=p_3^2-3q_3.
$$
令 p0=−(2A+C)、q0=A²+2AC、r0=−A²C，ep=p3−p0、eq=q3−q0、er=r3−r0。准确
$$
\Delta-(A-C)^2=(p_3+p_0)e_p-3e_q.
\tag{27}
$$
因此 Δ 在本原图普通已付。唯一恢复
$$
A_*=\frac{9r_3-p_3q_3}{2\Delta},\qquad C_*=-p_3-2A_*,
\tag{28}
$$
且完整差为
$$
\begin{aligned}
2\Delta(A_*-A)&=9e_r+(6A-p_3)e_q
-\{q_0+2A(p_3+p_0)\}e_p,\\
C_*-C&=-e_p-2(A_*-A).
\end{aligned}
\tag{29}
$$
所有实际活动差和 kRA、kRC 等支持只按这些差运输，不增加未知 norm 逆。

令 D 为首一三次判别式。它的普通原来源可固定为
$$
\begin{aligned}
D={}&e_p[(p_3+p_0)q_3^2
-4(p_3^2+p_3p_0+p_0^2)r_3+18q_3r_3]\\
&+e_q[p_0^2(q_3+q_0)-4(q_3^2+q_3q_0+q_0^2)+18p_0r_3]\\
&+e_r[-4p_0^3-27(r_3+r_0)+18p_0q_0].
\end{aligned}
\tag{30}
$$
反向设 K3=2p3³−9p3q3+27r3，普遍普通身份为
$$
K_3^2-4\Delta^3=-27D,
$$
$$
C_3/\zeta=(T-A_*)^2(T-C_*)
-\frac{9D}{4\Delta^2}(T-A_*)
-\frac{K_3D}{8\Delta^3}.
\tag{31}
$$
这些是任意交换 QQ 底环中的多项式身份，不靠选根。

后面的必要环境使用**未首一**判别式
$$
\boxed{
\mathscr D=c_2^2c_1^2-4c_3c_1^3-4c_2^3c_0
-27c_3^2c_0^2+18c_3c_2c_1c_0.
}
\tag{32}
$$
在原支持上它等于 ζ⁴D，由 (30) 普通落 I。定义 (32) 不需要任何 ζ 逆，保所有 ζ 零特化用于环境的非零性判断。

## 6. 完整二次位置环境和范数的普通标签

在固定原 R 的第一齐次坐标非零图，用
$$
R=[1:r],\quad
M_r=\begin{pmatrix}1&0\\r&1\end{pmatrix},\quad
Z_{\rm original}=M_r[z:1]=[z:rz+1].
\tag{33}
$$
其行列式和原括号 [R,Z] 都为 1。故 (r,z) 完整覆盖该有序非对角图，含 r=0 的原 R=∞；并非只留原有限 Z。

令
$$
F(r,z)=k_{RZ}=[T^3]\mathcal W,\qquad
\mathcal B=\mathbb Q[r,z,A^{-1}]/(F),
$$
其中 W、A、P、Q 全由 (2)、(4) 定义；这里 $A^{-1}$ 只指余因子 (4) 的二次系数 A 的逆，与同名活动点 A 无关。再令
$$
\boxed{
\mathcal E=\mathcal B[B]/(H_{\rm pos}(B)),\qquad
S=-[T]H_{\rm pos}-B.
}
\tag{34}
$$
这是整个自由秩二环境，基 1,B。暂不加 ζ、Δ 或其它活动差逆，不挑 B 的某一个根。C3 与未首一 Dscript 由 (18)、(24)、(32) 在这里实际定义。这些多项式均可先在未施 F=0 的 r,z,A⁻¹ 环中定义；只按首一 Hpos 作 B 短除，故 (36) 不隐藏任何未列的 F 余项。

首一短除写
$$
\mathscr D=Q_HH_{\rm pos}+d_0+d_1B,\qquad
H_{\rm pos}=B^2+hB+k.
$$
其二次范数为
$$
\mathfrak N=d_0^2-hd_0d_1+kd_1^2.
\tag{35}
$$
全部原标签由一个显示普通恒等给出：
$$
\boxed{
\mathfrak N=(d_0-hd_1-d_1B)\mathscr D
+\{d_1^2-(d_0-hd_1-d_1B)Q_H\}H_{\rm pos}.
}
\tag{36}
$$
这正是完整二次乘法矩阵的伴随返回，定义它不要求执行任何范数或消元计算。其分母只可能是 2 与原 A 的正幂；清这些分母后仍是原 Dscript 与 Hpos(B) 的 ordinary 组合。没有将某个特化的范数视为原单位。

## 7. 原 ordered R/Z 曲线几何整

这里只使用固定 K 的纯几何身份，不使用旧 HBx0 的原理想。对有序非对角点，置
$$
\mathfrak a=\frac{R_0Z_0}{[R,Z]},\quad
u=\frac{R_0Z_1+Z_0R_1}{[R,Z]},\quad
v=\frac{R_1Z_1}{[R,Z]}.
$$
旧 394ab §2–5 的显示双向图给
$$
u^2-4\mathfrak a v-1=0,\quad
(u^2-5)\mathfrak a+2u(u^2-3)+4(8-3u^2)v=0.
\tag{37}
$$
它同构于
$$
Y^2=u^6-8u^4+18u^2-10
\tag{38}
$$
删去其已明列的四个无提升几何点；所有同构均保原 ordinary 误差和两种有序角色。那四点本来没有原有序点对，未从本原图删除合法边界。

(38) 在任意代数闭特征零域上整。证明只需：右侧不是有理函数平方。若为平方，UFD 的各有限素因子赋值迫它是一个多项式平方。首一三次平方的 u5 项迫其二次系数为 0，u4 项迫一次系数为 −4，u3 项迫常数为 0；其 u² 项将是 16，与 18 矛盾。因此 Y²−P6 不可约。

故 (37) 及其 (33) 非空开图都是几何整曲线，B 的二次环境 (34) 仍完整保留，未假设该二次不可约或可分。

## 8. 未首一判别式范数确实不恒零：完整 mod 7 手表

这是一个定义环境的非零性特化，不是一个临界点，也不用于宣称某个未知头是原单位。取固定原 R=∞、Z=−1；(33) 此时 r=0，M=I，所以准确使用 K0，而非移动点仍配未移动核。

直接由 (1) 的六行得
$$
k_Z(T)=(T+1)^2(5T^2+26T+6).
$$
于是 A=5、P=26、Q=6，且
$$
H_{\rm pos}(T)=T^2+\frac{18}{5}T+\frac{11}{10}.
\tag{39}
$$
所有此处用于定义 Dscript 和 Nfrak 的分母在 7 处可约化。模 7，
$$
H_{\rm pos}=(T-5)(T-4),\quad Z=6,
$$
$$
\begin{aligned}
k_5(T)&=4T+6T^2+T^4+T^5,\\
k_4(T)&=4+5T^2+3T^3+2T^5,\\
k_R(T)&=6+6T.
\end{aligned}
\tag{40}
$$
并且
$$
k_Z(5)=2,\quad k_Z(4)=4,\quad k(4,5)=6,\quad
k_R(5)=1,\quad k_R(4)=2.
$$
保两个完整二次因子，(18)、(24)、(32) 分别为

| B | S | V(T) | C3(T) | Dscript |
|---|---|---|---|---|
| 5 | 4 | 3T⁴+6T³+3T+6 | 3T²+4T+3 | 2 |
| 4 | 5 | T⁴+2T³+1 | T²+5T+5 | 5 |

两次除式分别是 (T−5)(T−6) 与 (T−4)(T−6)，均可直接乘回表中 V。齐次三次的最高项在这两处恰为零，但未首一判别式仍按 (32) 定义，降二次时等于 c2²(c1²−4c2c0)。所以两值准确为 2 和 5。

整个二次代数在此是 F7×F7，故
$$
\boxed{\mathfrak N\equiv2\cdot5=3\pmod7.}
\tag{41}
$$
为明确这个特化的 QQ 提升，所有定义可在 $\mathbb Z_{(7)}[r,z,A^{-1}]/(F)$ 中进行；F(0,z)=−(z+1)，所以 7 不整除 F。在 UFD $\mathbb Z_{(7)}[r,z]$ 中，Gauss 消去说明 (F) 是 7-饱和的，局部化 A 后仍然如此。若 Nfrak 在 QQ 曲线环为零，其某个 7 正幂倍就在该整环呈示中为零；7-饱和将迫其模 7 的上述值为零，与 (41) 矛盾。因此 Nfrak 在几何整 R/Z 曲线的函数域中非零。此证明从未倒 ζ；其模 7 零值不构成遗漏，反而说明必须使用未首一 (32)。也没有把原已闭 R=∞ 面迁到其它 R。

## 9. 有限性与全部厚度、无穷远的准确范围

由 (36)，E/(Dscript) 是 B/(Nfrak) 的至多二生成元模块。B 是有限型 QQ 整曲线代数，Nfrak 非零，所以 B/(Nfrak) 是零维有限型 QQ 代数，从而是有限维 QQ 向量空间。一个自足解释是：零维 Noetherian 环为 Artin；其有限多个剩余域由 Zariski 引理都是有限 QQ 扩张，nil 根基有限生成且幂零，故全部有限厚层也有有限 QQ 维数。

因而
$$
\boxed{\mathcal E/(\mathscr D)\ \text{是有限 QQ-代数。}}
\tag{42}
$$
该结论没有计算其长度，没有把 reduced 支集个数冒称长度。添其它原方程、或在原已付量上局部化，仍是有限 QQ-代数；Artin 环的局部化只保其相应局部分量，不会产生新参数或丢失被保分量的 nil 厚度。

另一 R 图可用
$$
R=[s:1],\qquad M_s=\begin{pmatrix}s&1\\1&0\end{pmatrix}.
\tag{43}
$$
在重叠 s=1/r 上，两 R 适配坐标相差斜率非零的仿射变换，因为
$$
M_r^{-1}M_s=\begin{pmatrix}s&1\\0&-r\end{pmatrix}.
$$
为明确此处不只在支集上换图，若两仿射变量满足 T=aT′+b，核另有共同单位尺度 θ，则由 primitive R=∞ 的 a⁵ 因子直接得到
$$
H_{\rm pos}'(T')=a^{-2}H_{\rm pos}(aT'+b),\quad
\mathcal V'(T')=\theta^3a^5\mathcal V(aT'+b),
$$
$$
C_3'(T')=\theta^3a^7C_3(aT'+b),\quad
\mathscr D'=\theta^{12}a^{34}\mathscr D.
\tag{44}
$$
首一除法的全部余式也按同一式运输；在未施 F=0 的呈示中保相应 F 倍数即可。判别式的 a⁶ 是三次的普通变量缩放权，θ¹²a²⁸ 是系数共同倍的四次权。这里 a、θ 只由两真实帧的可逆矩阵给出，不是新的位置头。

所以二次范数在公共函数域中也仅相差该单位平方及同一基坐标替换。它因 (41) 非零而在另一图不恒零。对 (43) 整图重复 (34)–(42) 的同一个代数论证即可，不需另一个试值或程序。

因此两个 R 图覆盖全部原位置，包括原 R=0、∞ 及其它活动点在原坐标中的无穷远。适配帧中 A/B/C/Z/S 有限来自原不同点差及 H(R) 单位；本篇没有额外删除它们的原无穷位置。

由 (27)–(31)，原 A、C 在实际 ζΔ 支持上唯一恢复；S 由 (13) 唯一恢复，实际中心 t 如需则由 (12) 恢复。故**当前整 marked 三次零图的全部实际位置，是上述有限位置环境的原支持上的商/局部化**。这是概形有限性：所有位置共轭、A² 的完整双点结构和基环 nil 厚度都由显示普通差商保留。

完整临界条件仍须在同一恢复位置上保全部真实 P/N、活动和 confluent mean、实际尺度和权重。本文不将它们自由化，不把任何 S 或 R 当成新增 mean 点，也不从 (42) 推出临界图为空。物理整体尺度若尚可变，应留其原可逆标量基环；本文不声称任意该尺度的全模型具有一个已计算的 QQ 长度。

## 10. 本篇结论

在同一 general-trace、exact-e2、HB、整 marked 三次零原图，真实零行的二次余因子按 (8) 唯一恢复 H；一般 ruling 给 (20)–(22) 的 A²BCZ 原返回；完整二次位置环境与未首一三次判别式按 (36) 普通连通。手表 (39)–(41) 证明相应范数在原 ordered R/Z 整曲线上非零，故实际位置核心有限。

没有数学执行，没有新 FIRST，没有对旧失败尾续算；没有付款未知 ζ 的整个环境逆、任意参数头、某个复根或全部尺度。后续仍处理这个有限实际位置核心上的完整原 N/mean/trace 与固定 K 相容。
