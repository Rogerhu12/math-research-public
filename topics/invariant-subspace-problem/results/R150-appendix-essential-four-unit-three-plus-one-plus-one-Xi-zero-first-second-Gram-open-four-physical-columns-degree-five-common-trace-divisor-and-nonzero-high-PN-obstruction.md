# R150：整 Xi 面第一个 second-Gram 开图的真实四列十五次／十次公因子与非恒零普通约束

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：已证明的局部必要条件，手工计算，数学程序执行次数为零。

## 1. 范围与结论

保一般311、rank H5、同一真实 $3A+B+C$ 原图
$J_X=I+(\kappa\delta_{\rm raw}^2,\Xi)$。
4290 已证 $(M_B,M_C)=(1)\bmod J_X$。本篇先在 $D(M_B)$；
交换 $B,C$ 给第二张图。全篇保持实际 $Z=\kappa p/m$。
所用原父证明为 4266 (50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f)，
4269 (09459053b7a9176420d1ded73afd159bcf72b6c9)，
4273 (939fd4ff61f0dafacddb94c1a757b55d501b3409)，
4277 (4b938783c4c3949054694832abeaa869ab822f9d)，
4280 (5a5b1e7ee147afe677fbabd9db1d5a428ec3a245)，
4290 (a33872c61a707e003fab444fb07f681ac60c644f)。

定理：在同一实际核 $K_A$ 的前四列上，以下定义的两个齐次式 $H,J$
分别有形式次数15、10，均不含第二个 simple 位置、其幅度或其查询列。
完整原 $P_{16},N_{11}$ 迫使二者有**同一个实际首一五次因子**，含全部重数。
其固定 $25\times25$ Sylvester 矩阵的全部21阶子式普通属于此开图的
原理想。该子式族在上述权／原核／四列参数呈示中确有非零元素；
§5给出有理专化及模3手算，专化矩阵秩至少23。由此还得到一个固定非恒零的
单一普通必要式。此处不推整个开图为空，也不声称新式模全部其他原方程的独立性。
这次使用两个完整原多项式的真实高系数，并消除第五条列在这组新约束中的全部系数。

## 2. 同一四列与已付曲率

用 4266/4269 的 $\sigma,\pi,\omega,Z$、有序二次 $U,W$、质量 $a,b,c$、
六个 profile 及 odd 恢复值。记 $p_s=Z/\kappa_s$，目标 $G_{\rm tar}$ 为
4277(31)，$H_\tau$ 为 trace $(a,0,\kappa_s;b;c)$ 的 Frobenius 矩阵，
$D=G_{\rm tar}H_\tau$。其 $d=D1$ 和 $F=\tau(d)/2$ 一起形成。
本文主要式均可先在原对象的实际 $D$ 写，再按下面列出的有限差送到目标值。

写 $j_x=\mathcal J_A(x),\ r_s=1/\kappa_s^{\rm act}$。
4280(8)(9)准确给
$$
 j_x=-r_s M_B/U+E_x,\qquad
 E_x=-r_s(U\varepsilon_S/(2Z)-\varepsilon_h)/U
 -\delta_s^2D_B^2/4-e_B(2\delta_sD_B+e_B)/4.
$$
其中 $D_B=\beta_o-q_o/Z$，$e_B$ 带 4269(26)(27) 的原一次误差，
$\delta_s=\delta_{\rm raw}/(m\lambda)$。这里只对平方用
$\delta_s^2=\mathcal D/(\kappa m^2\lambda^2)$。
故 $(-U/(r_sM_B))j_x=1-UE_x/(r_sM_B)$；
$D(M_B)$ 上 $j_x$ 的逆由此普通支付。由此可定义**只依第一点**的
$$
 \widehat\kappa_s=-M_B/(Uj_x),\qquad s=\widehat\kappa_s k/Z,\qquad
 \kappa_s^{\rm act}-\widehat\kappa_s=E_x/(r_s j_x).
$$
下文 $\kappa_s$ 简记这个恢复值，$k=K_A(E_0,E_2)$。它同时是原单位的像。

按 4277(28)定义
$$
 a_B=sU/d_x,\quad \beta=\beta_o\delta_s-\rho_A(x),\quad
 \alpha=(\beta+j_A/k-q_o\delta_s/Z)/2,\quad
 d_g=S_* /(2Z\kappa_s)-h_A/(2k)-\alpha j_A/k+\alpha^2 .
$$
实际四列为
$$
 V_0=E_0,\qquad V_1=E_1+\beta E_0,\qquad
 V_2=E_2+\alpha E_1+d_gE_0,\qquad V_B=a_Bv_{\rm hom}(x,1).
$$
以同一 $K_A/s$ 配对齐次 $v_{\rm hom}(X,1)=(X^5,X^4,X^3,X^2,X,1)$，
四个坐标记 $A_0,A_1,A_2,B$，是五次齐次式在倒参数图的写法，
允许其个别首项消失。令 $C$ 暂指同一原第五列的查询。
原直参数的零点是这个倒参数图的无穷远，故五坐标的 $X^5$ 系数
依次是 $0,0,p_s,U,W$。定义
$$
 Y=B-A_0,\quad V=C-A_0,\quad L=\kappa_s A_2+bY+cV .
$$
$[X^5]L=Z+bU+cW=1$，所以这是在整个底环上的首一五次，
不需为每个参数点改选测试位置。倒参数原点 $X=0$ 仍参与计算。

## 3. 消掉完整第五条查询列

在五次齐次式系数环上定义
$$
 V_0'=-\frac{\kappa_s A_2+bY}{c},\qquad
 X_0'=(A_0,A_1,A_2; B, A_0+V_0'),\qquad
 X_{\rm act}=X_0'+(L/c)e_C .
$$
分母 $c$ 是原 simple 质量的已付单位。$A_0+V_0'$ 是为取得 $L=0$ 的评价，
不是另造或恢复一个物理 simple 列。未除掉任何高系数。令
$$
 H=bY^3+c(V_0')^3,\qquad J=2N_D(X_0').
 \tag{1}
$$
这是四列上的两条完全确定的形式。若写
$d=(m_s,\nu,d_2;\mathsf B,\mathsf C)$（正规原图 $m_s=1$），
$D$ 的目标首三／simple 配对记 $p_s,w_s,r'_s,l$，
则 $J$ 的逐项式为
$$
\begin{aligned}
J={}&\kappa_s(m_s-F-\kappa_sp_s) A_1^2
+\kappa_s A_1(bw_sY+cr'_sV_0')
+\kappa_s A_2(bU Y+cW V_0')\\
&+b(\mathsf B-F)Y^2+c(\mathsf C-F)(V_0')^2+bc\,l\,YV_0'\\
&+A_0\{\kappa_s(m_s A_2+\nu A_1)+b\mathsf B Y+c\mathsf C V_0'\}.
\end{aligned}
\tag{2}
$$
证明：减去 $A_0 1$ 后迹为零，平方的 $A$ 分量仅 $A_1^2\epsilon^2$。
$N(1)=0$ 且 $B_N(X,1)=\tau(dX)/2-F\tau X$。用
$H_\tau(X_0'-A_01)=(\kappa_sA_2,\kappa_sA_1,0,bY,cV_0')$ 在目标 Gram
上相乘即给(2)。$w_s,r'_s,\nu$ 一次项全保。
$H=2P(X_0')$ 则由 $P(X+t1)=P(X)$ 及上述零迹直接得到。

设 $t=L/c$。在整多项式环中，完整三次和二次差分别给
$$
\begin{aligned}
H&=2P(X_{\rm act})-L B_H,\qquad
 B_H=\bigl(2DP(X_0')e_C+tD^2P(X_0')[e_C,e_C]+2t^2P(e_C)\bigr)/c,\\
J&=2N_D(X_{\rm act})-L B_J,\qquad
 B_J=\bigl(2B_{N,D}(X_0',e_C)+2tN_D(e_C)\bigr)/c .
\end{aligned}
\tag{3}
$$
不需要 $DP(T_0)e_C$ 的逆，也不需要 $N_D(e_C)$ 为单位。
(3)中的 $P,N$ 系数取反向顺序即是同一 primitive $P_{16},N_{11}$；
两个真高端都在此身份中。若使用 4273 的 $g,\psi$ 坐标，须先用(17)的
有限三角逆返回 primitive 全系数。4273 的 $P_4/N_6,P_5/N_7$、
4277 的 $P_6/N_8$ 含全部一次 odd 费用；本篇没有用它们替代(3)的全系数。

## 4. 在原图上的普通子式，含平方厚度

令 $\mathcal S$ 是映射
$$
 \mathbb Q[X]_{<10}\oplus\mathbb Q[X]_{<15}\longrightarrow
 \mathbb Q[X]_{<25},\qquad (a,b')\longmapsto aH+b'J
$$
在原参数系数环上的单项式矩阵，列依次为 $X^jH$、$X^iJ$。
若某个最高系数为零，仍用这25列、25行。
对每个输出 $F$ 作首一短除 $F=LQ+R$，得到20个商系数和5个余系数。
这个行换基有多项式逆 $(Q,R)\mapsto LQ+R$；只使用 $[X^5]L=1$。
(3)给十列和十五列各自的**完整余项**为
$$
 {\rm rem}_L(2X^jP(X_{\rm act})),\qquad
 {\rm rem}_L(2X^iN_D(X_{\rm act})).
$$
它们全部是原 $P,N$ 系数的多项式线性组合，系数由首一除法明确定义；
每个目标原高系数也按§6复合回实际 $D$、实际五列和全 profile。
新基中的任一21行必含至少一行余项。沿该行展开行列式，
逐项得到原理想普通表达。再用逆换基的 Cauchy–Binet 展开，即得原矩阵的
每个21阶子式的明确有限原表达。没有对参数 pivot 或 $L$ 的判别式作除法。
因此全21阶子式理想包含于本图的原理想。这是整环呈示的理想包含，
对全部重根、幂零、共同零头都有效。商里的因子 $L$ 是原第五列给出的
一个指定多项式；反向仅有这些子式不足以重构该列。

为给出一个确定的单一必要式，置
$$
 \mathscr F=[z^{21}]\det(I_{25}+z\mathcal S\mathcal S^{\mathsf T}).
 \tag{4}
$$
主子式展开及 Cauchy–Binet 将(4)写成全部21阶子式的平方和，
故其普通原父见证已给。只用于得一个非恒零的式子，原系统中仍保全部子式和原方程。

## 5. 用同一原核证明非恒零

只为证明(4)在四列参数上是非零函数，取**有理**参数
$$
 A=x=1,\quad U=1,\quad W=-1,\quad b=1,\quad c=-1,\quad \delta_s=0 .
$$
这不作为原方程解。以下按模3手算有理函数的良约化；
实际参数项中的 $2,4$ 以及出现的 $U,W,U-W,\omega,\pi,E,Z,T_*,k,d_x,j_x,M_B$
均可逆。计算(1)(2)无含3分母，不需用4277的偏导逆。
由 4269(3)–(5) 得
$$
 (a,Z,\omega,\pi,E)=(1,-1,1,-1,-1),\quad
 (f_*,X_*,H_f,K_f,R_Q,R_A,T_*)=(0,0,1,1,1,1,1),
$$
$$
 (H_{\rm prof},R_{\rm prof},l_*,\mathsf B,\mathsf C,M_*,h_*,j_*,S_*)
 =(1,0,-1,1,-1,-1,-1,1,0).
$$
这里 $\mathsf B,\mathsf C$ 是实际目标 $D1$ 的两个 simple 值。
目标 $d$ 的首坐标为1，其 $\epsilon,\epsilon^2$ 坐标均为0，
故由实际 $\tau(D1)/2$ 重算 $F=0$。
$M_B=1$。原 $K$ 的平移系数按4280(10)–(12a)给
$k=-1,j_A=1,h_A=0,d_x=e_A(x)=1,f_A(x)=0$，故
$j_x=-1,\ \kappa_s=s=a_B=1,\ \beta=\alpha=-1,\ d_g=0$。
没有用一个可调自由 Gram 代这一步。

以下所有多项式在 $\mathbb F_3[X]$。将4280(12a)的实际 $d_A,e_A,f_A$
用于四列，得
$$
\begin{aligned}
 A_0&=-X^3-X^2-X+1,\\
 A_1=e_A-d_A&=-X^4-X^3-X^2-X+1,\\
 A_2=f_A-e_A&=-X^5-X^4-X^3+X+1 .
\end{aligned}
$$
原双线性核
$k(z,t)=-(z-t)^2q(z,t)$ 在第一位置 $z=2$ 处有
$q(2,t)=(t-2)(3t^2-17t+6)$（原核 blob 303ee02c675847995792a0c174d2312b88bd181c，
§3）。倒参数图 $t=1+1/X$ 的齐次配对给出
$$
 B=X^5+X^4-X^2-X,\quad
 F_5=-A_2=X^5+X^4+X^3-X-1,\quad Y=F_5+X,\quad V_0'=A_2+Y=X.
$$
上述配对也在 $X=0$ 由多项式持续成立，计算未删去无穷远点。

(1)在此给 $H=-A_2^3=F_5^3$。用实际零 odd 和原 $l_*=-1$ 代(2)得
$$
 B_{10}:=J/2=A_1^2+(A_2+A_0)(A_2+Y)=A_1^2+X(A_2+A_0).
$$
核其公因子只须以下短算：
$$
 B_{10}\bmod F_5=X^4-X^3-X=X(X+1)(X^2+X-1).
$$
$F_5(0)=-1,\ F_5(-1)=-1$。
模 $K_2=X^2+X-1$，有
$X^2=1-X,\ X^3=-X-1,\ X^4=-1$，故 $F_5=0$。
$K_2$ 无重根，且在此二次商上
$$
 A_1=X-1,\quad A_1'=-X,\quad A_0=X+1,\quad
 A_2=0,\quad A_2'=X+1,\quad A_0'=X-1.
$$
所以
$$
 B_{10}'=2A_1 A_1'+(A_2+A_0)+X(A_2'+A_0')=1\bmod K_2 .
$$
从而 $\gcd(F_5^3,B_{10})=K_2$，次数恰2。
$H$ 的十五次头非零，故齐次两式没有额外共同无穷远因子。
固定次数15/10的矩阵之核正是
$(a,b')=t(J/K_2,-H/K_2),\ \deg t<2$：
由互素性必须如此，且 $\deg H=15$ 强制此次数界；
即使特化 $J$ 的最高两项消失也仍成立。秩于是恰为23。
因此至少一个21阶子式的模3值非零。其有理取值亦非零，
所以有理专化的平方和(4)严格为正，证毕。
这是用实有理数证明一个形式函数非恒零；对复参数的必要条件仍是原来的普通包含。
专化未施加全部原低源，不由这个秩反推一个已解的真实物理支面。

## 6. 原费用与准确开放边界

可先保持全实际 $C$，用原 $P,N$ 推(3)，再运输到§2–3的同一点四列。
也可暂将原第五坐标保于(3)，只更新前四坐标和目标 $D$；
此时新四列坐标的差按 4269(37)(40)(41)及§2的
$\kappa_s^{\rm act}-\widehat\kappa_s$ 返回，原第五坐标的最高项仍为 $W$。
任意 $X\mapsto X+\Delta X$ 用完整三次 Taylor 与
$$
 N_{D+\Delta D}(X+\Delta X)-N_D(X)
 =B_{N,D}(X,\Delta X)+N_D(\Delta X)+N_{\Delta D}(X+\Delta X).
$$
若 trace 改变，则在完整原 $\tau$ 表达上逐乘积取差，
$\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau$，
$\Delta d=\Delta D\,1,\ 
\Delta F=\{\tau(\Delta d)+\Delta\tau(d)+\Delta\tau(\Delta d)\}/2$。
simple Gram 改变时保 $D1$ 和 $F$ 全部随动。
式(3)及首一短除只用有限加减乘；将以上逐阶原父差代入就是子式的普通回返。
原 $m,\gamma,\kappa$ 与 $\lambda^2=\kappa_s/\kappa$ 的忠实二次层全保；
$P,N$ 各自的 $m^{-3}$、mean 的 $J_\lambda^{-1}/m^2$ 原尺度按 4269(35)–(39)。

本输入同时保留原 $BC$ 尺度关系
$s=l_*d_xd_y/(\pi k_{BC})$，以及 $\delta_s=W(\rho_A(y)-\rho_A(x))$ 的一次式、
$\delta_s^2$ 与 $\Psi_o\delta_s$。第二个 second-Gram 仍是
$-M_C/W-\kappa_s\mathcal J_A(y)$ 及 4269(17)的完整前向费用。
在4277的 $h_C$ 单位图，仍按其(7)–(17)从 $P_1,\ldots,P_5$ 唯一恢复
$C$、$y$ 与幅度，带 $H_0,\ldots,H_3$ 四条 Veronese 行及全十五 Gram，
再保全余 $P,N$ 与五 mean。即使只取本篇的必要式，也没有把假列 $A_0+V_0'$
作为实际第五列。另一个 $h_B$ 图仍按4277交换两点，(1)–(4)的原 $M_B$ 图
本身无需选择 $h_B,h_C$。最后若改 $Z^\sharp$，取
$Z-Z^\sharp=2P_0/(\pi m^3)$，按4269(44a)–(44c)先付评价端点所有旧逆，
再用乘积及逆的有限差返回。原平方、一次 odd、simple 无穷远和左右标签均完整保留。

所得普通必要式涉及三纯权、有序 $U$、第一位置 $A,x$、以及实际一次 $\delta_s$。
已去掉 $\kappa_s$ 作为独立参数和第二点／第二列在这些式子中的全部条目。
$\mathscr F$ 在裸四列参数上非零；尚未证明它在每个其他约束的分量上都非零，
也未从21阶子式反取一个无条件的20阶头。一般普通 Hilbert ISP 仍开。
