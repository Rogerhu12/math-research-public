# unit211：真实余下均值的五维伴随迹与不选 A/C 的完整位置返回

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 本篇仍在同一 fixed-K、general-trace、exact-e2、HB 及整个 marked 三次恒零原图。没有选择一个相位根，没有增加外部 R/S mean，也没有把必要位置环境当成全部物理解。

已成总均值位置式继续使用。本篇新增余下两个实际 mean 的更小来源：先以真实五次 f5 的差商构造一个多项式，再按同一首一五次取余。原 B mean 与 U(Z) 源支付两个已知值；剩余三项普通等价于一个固定五维伴随矩阵的前三个迹。第零迹返回已有总均值，后两个迹保留尚余两条真实 mean。

这三个迹的定义只含固定 K、真实三点极式、B/S/Z 和整个相位，不含待挑选的 A/C 根、迹权重、物理尺度或自由 Gram 数。反向证明则明确保留原 A²C，不能据此删除它。

## 1. 同图原来源

使用：

- 原实际四列、germ、K 与一般 HB：**a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(5)–(15)。
- 原完整 N 与四 mean 极化：**a5be88d5ad766175a70d02ef6157b602a98308e7**，§2(5)–(11)、§4(20)–(27)。
- 唯一 N 的九系数误差及 B mean 返回：**6314110f8ffded624ca087f1fced6c1fbbd9ecdd**。
- 真实零点 U(Z)、原尺度和 UB=2m：**4ea378b02b8e66b43c14c2886008b45602d3b34a**。
- 一般 HB 的真实三点极式、A²C 和旧 zeta 付款：**a645638a735b9752e35d6ba16b22b49b9d9ea0c9**，§4–6。
- 完整双三次及三个实际 mean 配对：**24a42f36f971996bd630c2b9df162308cca7eca6**，§5–8。
- 原总均值 K 收缩与纯 R/Z 行：canonical **39a8ca94354016e320001a8650935eb958d2c4d6**。其数学与原纯稿 5ca064 相同。

原理想 I 保全部 P/N、所有实际 mean、位置、尺度、列/germ 定义、HB 和整个 marked 三次零条件。下文也会用一个保留理想 J 表示完整的已有恢复误差；J 不是任意自由几何底环，其中若有来源使用旧 mean，继续保其显示原乘子。

所有多项式系数按 (1,T,…,T5) 排列，齐次化到次数 5。实际配对为
$$
\langle p,q\rangle_K=\operatorname{coef}(p)^{\mathsf T}K^{-1}
\operatorname{coef}(q).
\tag{1}
$$
K 是同一实际 R 适配帧的 K_M，不能换回未运输的 K0。适配帧中 A、B、C、Z 均有限，全部原支撑差和真实 germ 头已付；它们在原坐标的无穷远仍由旧两个 R 图覆盖。

## 2. 用真实三点式给首一五次，保完整定义差

原实际五次是
$$
f(T)=(T-A)^2(T-B)(T-C)(T-Z).
\tag{2}
$$
它是物理位置定义，不是任意自由五次。真实三点极式为
$$
\mathcal V_B(T)=
k_{BZ}k_{RB}k_S(T)-k_{SZ}k_{RB}k_B(T)
-k_{BS}k_{BZ}k_R(T).
$$
一般 HB 原来源准确给
$$
\mathcal V_B=\zeta f+\mathcal R_V.
\tag{3}
$$
zeta 在同图已经由真实隔离函数和原支撑付成单位；RV 的每个系数都是原 P/ruling、位置和列恢复误差。

定义
$$
z_g=[T^5]\mathcal V_B,\qquad
\delta_z=[T^5]\mathcal R_V=z_g-\zeta.
$$
旧 zeta 的逆给普通付款
$$
1=\zeta^{-1}z_g-\zeta^{-1}\delta_z.
\tag{4}
$$
因此只在同一原图局部化 zg 是合法的原单位操作；没有把裸位置环境中任意降头抹去。

令
$$
F(T)=\mathcal V_B(T)/z_g
=T^5+f_4T^4+f_3T^3+f_2T^2+f_1T+f_0,
$$
$$
E_F=F-f=\frac{\mathcal R_V-\delta_z f}{z_g}.
\tag{5}
$$
这是完整定义误差，次数至多 4。本文的所有矩阵和余式均用这一首一 F 定义，而不是预选 A/C 再代入。

若在未施 kRZ=0 的环工作，仍保 (3) 的全部 RV 系数。特别不能先宣称 F 的 Z 值为零后漏掉原 kRZ 费用。

## 3. 真实 N 的双变量矩阵

沿 24a42 与 39a8，保
$$
\alpha^2+\alpha+1=\Phi\in I,\quad
H=T^2+hT+k,\quad B+S=-h,\quad
j=h+2Z.
$$
定义
$$
\mathsf A=(T-B)(t-B),\quad \mathsf B=(T-S)(t-S),
$$
$$
\mathsf E=T^2t^2-S(2B+S)Tt+BS^2(T+t),
$$
$$
\mathscr W_\alpha(T,t)=(T-t)^2
\{(\alpha+2)\mathsf A\mathsf B^2
+3(\alpha+1)j^2S^2\mathsf A
+2(2\alpha+1)j^2\mathsf E\}.
\tag{6}
$$
它的 6×6 对称系数矩阵记作 C。

全文使用的完整原桥是
$$
\frac{D^2N(Q(T),Q(t))}{\rho m}+2U(T)U(t)
=\tau_0^2f_{\rm top}^2\mathscr W_\alpha(T,t)+\mathcal E_W(T,t).
\tag{7}
$$
这里 ftop 是旧 F* 的最高系数，区别于 (2) 的实际五次 f；下文
$$
s_*=\tau_0^2f_{\rm top}^2
$$
为旧单位。E_W 的每个系数使用 24a42(23)–(24) 或 39a8(7)–(8) 的固定定义：完整九个 N 系数误差、实际 Q/U 剪切差、HB、Phi 和 eC 的有限差幂。本文不添加新的未知极式或遗漏这些来源。

记 C_E 为 E_W 的系数矩阵。实际定义给
$$
Q(T)=\mathsf U^{\mathsf T}Kv(T)/\omega_B,\qquad
U(T)=w_Z^{\mathsf T}Kv(T)/\omega_B,
$$
其中 $\mathsf U=(w_A,w_{A,1},w_B,w_C)$。这些都是原列，并非独立自由参数。

## 4. 固定五维矩阵及三条新行

令 J_K=K^-1，A=J_K C。此处 A 是一个 6×6 矩阵，不是活动点。定义 5×5 矩阵
$$
\boxed{
\mathsf A_F{}_{ij}=A_{ij}-A_{i5}f_j,\qquad 0\le i,j\le4,
}
\tag{8}
$$
及首一乘 T 矩阵
$$
\mathsf M_F=
\begin{pmatrix}
0&0&0&0&-f_0\\
1&0&0&0&-f_1\\
0&1&0&0&-f_2\\
0&0&1&0&-f_3\\
0&0&0&1&-f_4
\end{pmatrix}.
\tag{9}
$$
它在自由基 (1,t,t²,t³,t⁴) 上表示乘 t。F 的所有根和重数均保留，不用判别式或字段分解。

定义三个实际位置行
$$
\boxed{
\theta_0=\operatorname{tr}(\mathsf A_F),\quad
\theta_1=\operatorname{tr}(\mathsf A_F^{\mathsf T}\mathsf M_F),\quad
\theta_2=\operatorname{tr}(\mathsf A_F^{\mathsf T}\mathsf M_F^2).
}
\tag{10}
$$
第零项也可写 trace(A_F^t)。第一、二项的转置不能省去；(8) 的行是下面差商的第一变量系数。

这些式子都是明确定义的有限系数多项式，未生成或运行任何矩阵程序。

## 5. 首一差商的完整代数引理

构造
$$
D_F(T,t)=\frac{F(T)-F(t)}{T-t}
=\sum_{l=0}^4d_l(t)T^l,\qquad
d_l(t)=\sum_{r=l+1}^5 f_r t^{r-l-1},\quad f_5=1,
$$
$$
\mathcal M_F(t)=\langle D_F(T,t),\mathscr W_\alpha(T,t)\rangle_K.
\tag{11}
$$
除式是普通多项式，不倒 T−t。M_F 的次数至多 9。作唯一首一除法
$$
\mathcal M_F=Q_FF+R_F,\qquad
R_F=r_4t^4+r_3t^3+r_2t^2+r_1t+r_0.
\tag{12}
$$

在任意交换基环中，令 res(G) 为 G 模 F 的 t4 系数。则
$$
\operatorname{res}(d_l(t)t^j)=\delta_{lj}
\qquad(0\le l,j\le4).
\tag{13}
$$
证明完全有限：j<l 时次数≤3；j=l 时四次头为1；j>l 时
$$
t^jd_l=t^{j-l-1}F-\sum_{r=0}^lf_r t^{r+j-l-1},
$$
右侧取商后次数至多 j−1≤3。没有用根、UFD 或约化底环。

由 (8) 正是将 A 的第5列按 t5=−Σfj tj 约回，得到
$$
\operatorname{res}(t^k\mathcal M_F)
=\sum_{l,j=0}^4(\mathsf A_F)_{lj}(\mathsf M_F^k)_{lj}
=\operatorname{tr}(\mathsf A_F^{\mathsf T}\mathsf M_F^k).
\tag{14}
$$
因此三个余式系数准确为
$$
\boxed{
r_4=\theta_0,\qquad
r_3=\theta_1+f_4\theta_0,\qquad
r_2=\theta_2+f_4\theta_1+f_3\theta_0.
}
\tag{15}
$$
这三个身份在任何含 nil 的基环成立，不是仅在可分五次代数上的特征值论证。


### 5.1 对真实三点五次系数仅一次的三条直接行

同一(15)还有不需求伴随矩阵乘积的有限显示式。令
$$
\mathsf B=C K^{-1},\qquad
\mathsf S e_j=e_{j+1}\ (0\le j<5),\qquad \mathsf S e_5=0,
$$
$$
v_g=\operatorname{coef}\mathcal V_B=(v_0,\ldots,v_5)^{\mathsf T},
\qquad z_g=v_5,\qquad Fvec=v_g/z_g.
$$
这里的截断上移矩阵S与实际残余支撑S不同。固定
$$
\boxed{
\begin{aligned}
\mathcal R_4={}&
z_g\operatorname{tr}\mathsf B-e_5^{\mathsf T}\mathsf Bv_g,\\
\mathcal R_3={}&
z_g\operatorname{tr}(\mathsf B\mathsf S)
+v_4\operatorname{tr}\mathsf B\\
&-e_5^{\mathsf T}\mathsf B\mathsf Sv_g
-e_4^{\mathsf T}\mathsf Bv_g,\\
\mathcal R_2={}&
z_g\operatorname{tr}(\mathsf B\mathsf S^2)
+v_4\operatorname{tr}(\mathsf B\mathsf S)
+v_3\operatorname{tr}\mathsf B\\
&-e_5^{\mathsf T}\mathsf B\mathsf S^2v_g
-e_4^{\mathsf T}\mathsf B\mathsf Sv_g
-e_3^{\mathsf T}\mathsf Bv_g .
\end{aligned}}
\tag{15a}
$$

完整字面身份是
$$
\boxed{\mathcal R_4=z_gr_4,\qquad
\mathcal R_3=z_gr_3,\qquad \mathcal R_2=z_gr_2.}
\tag{15b}
$$
它尚未取Cn、EF或任何mean商，且对真实VB的六个系数只出现一次。

为给出有限证明，令
$$
E=I-Fvec\,e_5^{\mathsf T},\qquad
T=E\mathsf S=\mathsf S-Fvec\,e_4^{\mathsf T}.
$$
因f5=1，E与T的最后一行均为零。由K和C对称，EB的左上5块就是A_F的转置，T的左上5块就是M_F。因此
$$
\theta_k=\operatorname{tr}(E\mathsf B T^k)\qquad(k=0,1,2).
$$
直接乘开
$$
T^2=\mathsf S^2-\mathsf SFvec\,e_4^{\mathsf T}
-Fvec\,e_3^{\mathsf T}
+f_4Fvec\,e_4^{\mathsf T}.
\tag{15c}
$$
把(15c)与E代入三个trace，再用(15)中的
r4=theta0、r3=theta1+f4theta0、r2=theta2+f4theta1+f3theta0，
所有两个f系数相乘项准确抵消，余下逐项正是(15a)/zg。
这用普通矩阵有限乘法作纸面证明，未运行矩阵程序。

所以(15a)可作为同一个完整三行接口；其与三个theta通过(15)及旧zg单位作双向三角转换。后文所有EF/EW、B/Z、A value/germ和实际位置费用照原式保留。这不是另一个自由五次或新增外部mean，也没有在定义中挑选A/C根。

## 6. 真五次替换差与实际五个值

为保原来源，暂以真实 (2) 定义
$$
\mathcal M_f(t)=\langle D_f(T,t),\mathscr W_\alpha(T,t)\rangle_K,\qquad
\delta\mathcal M=\mathcal M_F-\mathcal M_f
=\langle D_{E_F}(T,t),\mathscr W_\alpha(T,t)\rangle_K.
\tag{16}
$$
故 deltaM 的每个系数是 EF 的原普通组合。

在 X=A,B,C,Z 处，令
$$
\epsilon_X=\delta\mathcal M(X)-Q_F(X)E_F(X).
$$
由于 f(X)=0，
$$
R_F(X)=\mathcal M_f(X)+\epsilon_X.
\tag{17}
$$
在真实双点 A，另保 f′(A)=0，并定义
$$
\epsilon_{A1}=
\delta\mathcal M'(A)-Q_F'(A)E_F(A)-Q_F(A)E_F'(A).
$$
于是
$$
R_F'(A)=\mathcal M_f'(A)+\epsilon_{A1}.
\tag{18}
$$
这里导数只对形式 t，所有原位置及 K 系数固定。由 EF 的有限系数差，以上全为普通原误差；没有对底环参数求导或丢掉 double activity。

## 7. 原 B、Z 两值与真实 A 一阶 germ

令
$$
p_A^{(1)}(T)=f(T)/(T-A),\quad
p_B(T)=f(T)/(T-B),\quad
p_C(T)=f(T)/(T-C),\quad
p_Z(T)=f(T)/(T-Z).
$$
这些都是实际乘积多项式，不倒形式变量。对每个 p 取 $\nu_p=K^{-1}\operatorname{coef}p$。

24a42 已完整给出 A/C 的实际列配对。准确重记其单位系数
$$
\eta_A=\frac{\zeta_n r_A d}{2\rho m},\quad
\eta_C=\frac{\zeta_C r_C c}{2\rho m},\quad
\eta_1=\frac{\zeta_A r_A}{2\rho m},
$$
其中 rA=kRA/kRB、rC=kRC/kRB，zeta_n=thetaA zeta_A；d,b,c、germ 和活动差均为旧单位。写相应旧 EW 误差 RA、RC、R1，则
$$
s_*\mathcal M_f(A)=\eta_AE_0-R_A,\qquad
s_*\mathcal M_f(C)=\eta_CE_C-R_C.
\tag{19}
$$

在 B，pB 杀实际 A value/germ、C、Z，只保 B。由真实列 (9)，
$$
\nu_{p_B}(Q)=\zeta_Be_B,\quad
\nu_{p_B}(U)=0,\quad
\zeta_B=\frac{\kappa\,p_B(B)}{\omega_Bk_{RB}}.
$$
pB(B)=(B−A)²(B−C)(B−Z) 是原支撑单位。因此
$$
\boxed{
s_*\mathcal M_f(B)=\frac{\zeta_B b}{2\rho m}E_B-R_B,
\quad R_B=\nu_{p_B}(\mathcal E_W(T,B)).
}
\tag{20}
$$

在 Z，pZ 杀所有实际四列，却保零点列：
$$
\nu_{p_Z}(Q)=0,\qquad
\nu_{p_Z}(U)=\zeta_Z=\gamma_Zp_Z(Z)/\omega_B.
$$
故
$$
\boxed{
s_*\mathcal M_f(Z)=2\zeta_ZU(Z)-R_Z,
\quad R_Z=\nu_{p_Z}(\mathcal E_W(T,Z)).
}
\tag{21}
$$
此处使用的是原 U(Z)，不是新增 Z 活动 mean。真实原 EZ 仍单独保留。证明 (21) 不需要反 zeta_Z。

最后设
$$
\sigma_A=\frac1{A-B}+\frac1{A-C}+\frac1{A-Z}.
$$
真实双点给
$$
\partial_tD_f(T,t)|_{A}=f(T)/(T-A)^2.
$$
24a42 的 pA 与 p_n，以及 $(\partial_t-\kappa_A)$ 配对中的 kR 导数 value 项，恰相消为
$$
\boxed{
s_*[\mathcal M_f'(A)-\sigma_A\mathcal M_f(A)]
=\eta_1(aE_0+dE_1)-R_1.
}
\tag{22}
$$
具体地，pA=f/(T−A)²+(kappaA−sigmaA)p_A^(1)，而旧配对另含−kappaA M_f(A)，所以不能漏掉−sigmaA 项。

将 (17)(18) 代 (19)–(22)，得到 RF 在 A value/一阶、B、C、Z 的全部原返回。每个替换误差均已显式列出。

## 8. 两已知值之后的完整二次余式

对 RF 再作首一除法
$$
R_F=(t-B)(t-Z)Q_2(t)+L_1(t),\qquad
\deg Q_2\le2,\quad \deg L_1\le1.
$$
旧 B−Z 单位给准确
$$
L_1(t)=\frac{t-Z}{B-Z}R_F(B)+\frac{B-t}{B-Z}R_F(Z).
\tag{23}
$$
(17)(20)(21) 把 L1 每个系数普通回到原 EB、U(Z)、EW 与 EF。B mean 已按 631 的完整 N 恢复返回；若仍把 EB 单列，就保 (20) 的原标签。

令
$$
Q_2=q_2t^2+q_1t+q_0.
$$
直接首一乘法和 (15) 给
$$
\boxed{
\begin{aligned}
q_2&=\theta_0,\\
q_1&=\theta_1+(f_4+B+Z)\theta_0,\\
q_0&=\theta_2+(f_4+B+Z)\theta_1\\
&\quad+[f_3+(B+Z)f_4+B^2+BZ+Z^2]\theta_0.
\end{aligned}}
\tag{24}
$$
这是一张对角全为1的三角变换，故
$$
(q_0,q_1,q_2)=(\theta_0,\theta_1,\theta_2)
\tag{25}
$$
在整个原恢复环中成立，不反任意系数头。

为明确从原均值到这三个新行的完整普通方向，置 D(t)=(t−B)(t−Z)。实际 D(A)、D(C)、A−C 均旧单位。由 (17)–(23) 可写
$$
Q_2(A)=\frac{R_F(A)-L_1(A)}{D(A)},\qquad
Q_2(C)=\frac{R_F(C)-L_1(C)}{D(C)},
$$
$$
Q_2'(A)=\frac{R_F'(A)-L_1'(A)-D'(A)Q_2(A)}{D(A)}.
$$
于是精确有
$$
\boxed{
\begin{aligned}
q_2&=\frac{Q_2(C)-Q_2(A)-(C-A)Q_2'(A)}{(C-A)^2},\\
q_1&=Q_2'(A)-2Aq_2,\qquad
q_0=Q_2(A)-Aq_1-A^2q_2.
\end{aligned}}
\tag{26}
$$
这显示全部三项回到原 E0、E1、EC、EB 及已列恢复误差，不借逐点根数或 Chinese remainder 的 reduced 版本。

反向把 theta0、theta1、theta2 返为 q0、q1、q2，再用 (23) 回 RF 的值与 A 一阶；由 (19)(22) 的旧 etaA、etaC、eta1、d 逆，依次恢复 E0、EC、E1。所有 fees 完全对称保留。

因此若 J 保全部上述已有恢复误差、真实 P/N、EB 返回与 U(Z) 来源，则
$$
\boxed{
(J,E_0,E_1,E_C)=(J,\theta_0,\theta_1,\theta_2).
}
\tag{27}
$$
原 EZ 继续保留。结合 a5be §4 的真实五列左逆，仍与原全部六个 mean 梯度双向等价。若某个 J 来源使用旧 mean，其原普通乘子仍保，不将 J 冒作删去全部 mean 后的自由底环。

## 9. 第零迹精确接已有总均值，不重复付款

令 fvec、Fvec 为 (2)、(5) 的六个系数，实际
$$
n=K^{-1}fvec,\quad n_F=K^{-1}Fvec
=n+K^{-1}\operatorname{coef}E_F.
$$
由实际 f 在 A²BCZ 的值/germ，$\mathsf U^{\mathsf T}Kn=0$、$w_Z^{\mathsf T}Kn=0$。因此 (7) 系数矩阵准确给
$$
s_*Cn=-C_En.
\tag{28}
$$
若保独立物理列定义，把相应 value/germ 差正乘回此式即可；没有将 n 换成任意中心。

从 (8) 直接得
$$
\theta_0=\operatorname{tr}(K^{-1}C)-e_5^{\mathsf T}Cn_F.
$$
再用 39a8 的真实总 mean 和 (28)：
$$
\boxed{
\begin{aligned}
s_*\theta_0={}&\frac{\tau(E)}{2\rho m\omega_B^2}
-\operatorname{tr}(K^{-1}C_E)+e_5^{\mathsf T}C_En\\
&-s_*e_5^{\mathsf T}CK^{-1}\operatorname{coef}E_F .
\end{aligned}}
\tag{29}
$$
这里 e5 是系数空间的第5指标标准向量，不是活动代数幂等元。

所以 theta0 正是已成总均值位置行加完整原中心/五次费用。本篇新增的尚余实际内容是 theta1、theta2；不把 (29) 重报成一个新单位或已闭面。它们可与已有纯 R/Z norm 行共同保留。

## 10. 纯位置输入、全部共轭和换图

(8)–(10) 的定义只使用：

1. 真实固定 K 及其旧常数/帧逆；
2. 原三点极式 VB 与实际已付 zg；
3. 实际 B/S/Z、H、整个 alpha 二次相位；
4. (6) 的完整双变量矩阵。

没有出现活动点 A/C 或它们的某个选定根。实际 A²C、原三次判别式与所有其它 P/N 源仍按 (3)(5) 及旧原来源保留。由 24a42 的全局 B/S 恢复后，三个 theta 都可直接代入同一个有序 R/Z 加整个相位的实际环境；其每步误差用固定逐变量有限差商返回 EF、HB、Phi、原相位和实际 K/中心定义。

在同一两个真实中心帧上 T=lambda T′，核共同单位为 vartheta，准确有
$$
F'(T')=\lambda^{-5}F(\lambda T'),\quad
\mathscr W_\alpha'(T',t')=\lambda^{-8}\mathscr W_\alpha(\lambda T',\lambda t'),
$$
$$
K'=\vartheta\,S_\lambda^{\mathsf T}KS_\lambda .
$$
原 a645 的真实三点式给 $\mathcal V_B'=\vartheta^3\lambda^5\mathcal V_B\circ$，故其五次头乘 $\vartheta^3\lambda^{10}$，首一 F 的上述尺度完整成立。因此
$$
D_{F'}=\lambda^{-4}D_F\circ(\lambda,\lambda),\qquad
\mathcal M_{F'}(t')=\vartheta^{-1}\lambda^{-12}\mathcal M_F(\lambda t').
$$
首一余式运输和 (15) 继而给
$$
\boxed{
\theta_0'=\vartheta^{-1}\lambda^{-8}\theta_0,\quad
\theta_1'=\vartheta^{-1}\lambda^{-9}\theta_1,\quad
\theta_2'=\vartheta^{-1}\lambda^{-10}\theta_2 .
}
\tag{30}
$$
lambda、vartheta 均只来自已付的真实帧变换。未先施中心差的版本按旧有限平移差商返回。旧两 R 图因此覆盖全部无穷远；没有把某个 R 端点结论搬到一般 R。

本篇不计算这三个位置行的共同理想、秩、长度或根，不触发新的FIRST。可供后继使用的是完整三条小矩阵行及其全原双向标签，连同全部真实几何和其它原条件；尚未宣布整个图空。

## 11. 准确新增结论

真实剩余三个活动/confluent mean 在完整原恢复环中，按 (27) 普通等价于固定五维矩阵的前三个迹。第零迹由 (29) 接既有总均值；另两迹给不选 A/C 的新必要位置行。

所有定义和反向保真双点、整个相位二次代数、全部实际位置与尺度、B/Z 两值的各自原来源，以及 EF/EW/列的普通误差。没有迁移 HBx0、HA 或其它支撑图的单位，也没有新增外部 mean。
