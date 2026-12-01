# R150：整个 p=0 图的真实第三查询、单 marked 八次、三条新的 rest 系数原行与全有序规范 96 界

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工数学证明，仅引用既有成功 run 中自由环恒等式和原日志中的 gcd 次数；无新运行、导入、AST、pilot 或试算。一般 Hilbert 不变子空间问题仍开。

## 1. 准确新范围

在严格总和二、唯一二加二四邻、$U_i=2m$ 的实际 $J_0=I+(p)$ 全图。全 $P/H$/四 mean、真实四 $K$、全部 RNC/self/query、原 $\bar F_Z$ 及尺度同点。用全图 $k_3$ 普通逆 9ac1ec61c1b81717d69adbaf0f5c5fcea0865e92 (15)，全图 $j=C_N(\mathbf1,U)$ 普通逆和准确 $a_1=0$ 的 9f61705456ad82546418179a8383e220b6dea5bb §§2–5。使用 4244 a02e6861c63883f962f72029da60f17d1b73de73 的六个实际 rest 矩与全部原查询。以下把真实 $H_3/P_5$ 在全图重新评价，未假定十 RNC 一次头同为零；不使用原小图的四个方向 Hankel 子式、其 $Q_{\rm dir}$、$\Delta\eta_k$、$C_1$ 或三 CRT 分支。尤其 4303 小图七父的成员结果不直接迁到 $J_0$。

## 2. 从全图第一 jet 与 H₃/P₅ 得到同一原四次整除

固定有限帧 $K=S_5(M_0(w))^tK_0 S_5(M_0(w))$，$h_m(X)=K(e_m,v(X)),h=h_4,\ k=h_5$，$v(X)=(1,X,\dots,X^5)^t$。记四实际点为 $x_i,x_b,x_c,x_d$。真实第一 jet $\Gamma_l h(x_l)=a_1+b_1 U_l$ 和 $\Gamma_l k(x_l)=U_l$ 得 $h(x_l)=f k(x_l)$，$f=b_1$。所有四个 $k(x_l)$ 与两两点差真可逆。$h$ 的四次首项 $-2k_3$、$k$ 次数至多三，故四个真实点插值（每个商、系数差按原 Vandermonde）给
$$
g(X)=\frac{f k(X)-h(X)}{2k_3}=\prod_{l=i,b,c,d}(X-x_l).
\tag{1}
$$
完整误差也可直接采用全图第一查询式 45113692fc7ca137c9c7f78bb2a308bba785ef94 (1)，其中 $a_1T_3$ 现在有较大原图的普通来源。

记 $c=a_2/j_2,\ L=(\rho+f)/2,\ \Theta_l=h_3(x_l)/k(x_l),\ \Psi_l=h_2(x_l)/k(x_l)$。$j_2$ 为 4244 (10) 的原单位。真实第二三次 query 为
$$
 U_l(\Theta_l-b_2)=a_2+\mathbf1_{l=i}j_2,\qquad
 U_l(\Psi_l-b_3)=a_3+\mathbf1_{l=i}j_3.
$$
误差为真实 $[T^r]\hat q_l-a_r-b_rU_l-\mathbf1_{l=i}j_r$、$U_l-\Gamma_l k(x_l)$ 的乘积与 $K,\Gamma,$ 反转查询差；第三次 $e_b$ 的零系数由原 $P_3$ 付款。$P_4/P_5$ 给 $j_3-Lj_2=0$。$a_1=0$ 时真实 $H_2,H_3$ 的直接极化给
$$
 j_2 e_L=H_2-(2b_2+b_1^2)H_0,\quad
 j(a_3-cj_3)=H_3-(2b_3+2b_1b_2)H_0-(j_3+b_1j_2)e_L ,
\tag{2}
$$
其中 $e_L=C_N(U,e_i+c\mathbf1)$。保 $a_1$ 的全图普通误差。因 $j$ 已在 $J_0$ 付款，故 $a_3-La_2=0$。于是四点均有
$$
 (h_2-Lh_3-H_* k)(x_l)=0,\qquad H_*=b_3-Lb_2 .
$$
此步骤与 4270 a56fa8f4bc463491185bfe721d441c932c3670dd (43)–(44) 使用相同实际 $H_3/P_5$ 母式；其所需的 $j^{-1}$ 在本篇用新全图见证。将这个至多五次多项式按 (1) 首一短除，次数至多三的余式在四个真实点都有原误差，逐个 Lagrange 系数回填；未由单根的一个余式拆系数。

令 $J_s$ 表升幂系数的乘 $X$ 移位，$P=K^{-1}J_s K e_4,\ Q=K^{-1}J_s K e_5,\ D=P-fQ$。首一除法之商最高系数是 $k_2-Lk_3$。代 (1)，用实际 $K^{-1}$，便得两个标量 $a=(L-k_2/k_3)/2$ 和 $B$，满足
$$
 e_2-Le_3-H_*e_5=aD+B(e_4-fe_5).
\tag{3}
$$
每个分量的误差是 $K^{-1}\operatorname{coef}(\operatorname{rem})$ 及原 $K,S_5$ 定义差。读下标 0、1、2 的三个分量，先得 $aD_2=1$，再用 $D_2$ 作为 $a$ 的普通逆得
$$
\boxed{D_0=D_1=0,\qquad aD_2=1.}
\tag{4}
$$
因此 $\mathcal H=P_0Q_1-P_1Q_0=D_0Q_1-D_1Q_0\in J_0$。固定帧的自由系数计算 ca38b408780b88d1c2150f8601476ae7113c3b58 (9)–(17) 给 $\mathcal H=w^2H_8(w)$，$\deg H_8=8$，首系数 $-21/2560$，常数 $-21$。这是不施物理方程的固定多项式身份。$w$ 真逆来自大图 $k_3=w^2(w-2)(w+6)$ 的付款，故 $H_8=(w^\#)^2\mathcal H+H_8(1-ww^\#)(1+ww^\#)$ 普通返原。得
$$
 \boxed{H_8(w)\in J_0.}
\tag{5}
$$

## 3. 从自由 gcd 的实际次数在全图恢复 f、rho、nu

4303 源 33dbe684d79d57186353616c8a275507b216afd8 在 $\mathbb Q[w]$ 对同一固定 $Q_0,Q_1$ 作扩展欧氏，检验首一 $d=AQ_0+B'Q_1$ 的完整回乘和两个整商。唯一旧 run 46755388306，job 143029401638 的已存 ALL_ACTUAL_SUPPORT 原输出按登记支持表给
$$
 [1,3,4,0,15,19,4,72,36,4,194,139,167,102,76,14].
$$
第 4 项明确是 $d$，故其自由多项式次数为 0；首一使 $d=1$。这是本篇所用的**自由环**恒等式，与任何必要商或支撑上 $d$ 为单位有别。该原程序的同一确定欧氏电路与回乘已完成，本文不复跑。无需在较大原图付款方向 $\Delta\eta_k$。

取 $n=AP_0+B'P_1,\ R_2=P_2-nQ_2$。由 (4) 有 $n-f=AD_0+B'D_1$，$R_2-D_2=(f-n)Q_2$。故 $R_2$ 真逆由实际 $a$ 与该差、$aD_2-1$ 付款，得纯 $w$ 的准确普通恢复
$$
 \boxed{
 f=n,\qquad L=k_2/k_3+2/R_2,\qquad
 \rho=2k_2/k_3+4/R_2-n,\qquad
 \nu=2k_2/k_3-n-2/R_2 .
 }
\tag{6}
$$
这里 $\nu=d_0/d_1=3k_2/k_3-(\rho+3f)/2$ 是完全相同的实际 primitive；未给其向量增加任何 Hankel 条件。定义纯系数
$$
 V_D=k_3R_2,\quad V_\rho=2k_2 R_2+4k_3-k_3nR_2,\quad
 G_D=2k_3,\quad G_m=nk_m-[X^m]h,\ 0\le m\le4 .
\tag{7}
$$
$V_D,G_D$ 均真单位，$V_\rho/V_D=\rho,\ \sum G_m X^m/G_D=g(X),G_4=G_D$。正乘展开回 (1)、(4)、(6)；所有误差的逆叶使用 $g^\#$ 的有限几何和。到此已给完整原 $(w,\rho,\nu,f)$ 的坐标像绝对 $\mathbb Q$ 长度至多 8，保 $H_8$ 的每个原重数。

## 4. 真 rest 三次产生三个新的纯 w 原行

令 $N=V_D K^{-1}e_1+V_\rho K^{-1}e_0$，$H=(N_{a+b})_{0\le a,b<3}$，$T=\det H$，$V=(N_3,N_4,N_5)^t$，$\mathbf r=(r_0,r_1,r_2)^t=-\operatorname{adj}(H)V$。这些均是 $\mathbb Q[w]$ 中的纯多项式。真实 4244 (14)、(16)–(20) 给
$$
 N_s=V_D\!\sum_{j=b,c,d}c_j x_j^s\quad(0\le s\le5),\qquad
 T=V_D^3 c_b c_c c_d\prod_{j<l,\ {\rm rest}}(x_l-x_j)^2 .
\tag{8}
$$
$c_j$ 是三个真实 rest 矩幅度，旧单位。右边差完整沿六个真实矩、$\rho$ 正乘、Hankel 三列有限差与原 $K/\Gamma$；故 $T$ 真可逆。按伴随回乘 $H\mathbf r=-T V$，得
$$
 g_R(X)=X^3+(r_2X^2+r_1X+r_0)/T=\prod_{j=b,c,d}(X-x_j).
$$
此处用 $s=3,4,5$ 的六矩尾行，是实际 rest 三次，不是此前共同头中的方向两根递推。

令 $N_\xi=G_Dr_2-G_3T,\ D_\xi=T G_D$。从 (1) 及 $g=(X-x_i)g_R$ 的三次系数得到
$$
 x_i=N_\xi/D_\xi .
\tag{9}
$$
不倒活动点 $x_i$，$N_\xi=0$ 保原无穷图像。其余三项逐项正乘得真正新的纯位置原行
$$
 \boxed{
 E_m=T^2G_m-G_DT r_{m-1}+N_\xi r_m\ \in J_0,\quad
 m=0,1,2,\quad r_{-1}=0 .}
\tag{10}
$$
正乘常数为 $G_DT^2$，实际普通费分三步：$G/G_D$ 对实际四根乘积的完整系数差；伴随三次对实际三根乘积的系数差；$D_\xi x_i-N_\xi$ 的 (9) 差乘 $r_m$。三行无需任何未付归一或抽取单根。由此新的必要自由父可取 $(H_8^{\rm mon},E_0,E_1,E_2)$，支撑只取已在较大图付出的因子；未判断此四父中 $1$ 或某支撑幂的成员，不复用 4303 的七父终端。

## 5. 原有序坐标与 96/288 界

固定实际 $K_0$ 与帧。以完整 $\mathbb Q[w]/H_8^{\rm mon}$ 开始，保 (6)–(9) 的已付支持，取全部物理源。因 $w$ 的坐标像为有限 Artin 代数，纯支持的局部化是其直积因子的商。全有序 rest 根的 $g_R$ 初始首一三次、再首一二次，最后根由和恢复，至多乘 6。真实 $c_j$ 由全部原 rest 矩的三点 Vandermonde 恢复，按 4244 (21)–(28) 正乘恢复权关系
$$
 \omega_j=c_j k(x_j),\quad \theta=(\omega_c-\omega_d)/(3\omega_b),\quad
 v_{\rm wt}^2=2/(1-\theta^2),\quad
 u=1+\theta v_{\rm wt},\quad r=2u-1 .
$$
保完整首一权二次，至多乘 2。随后 $U_l,a_l,\Gamma_l$、三个 rest 查询向量及 $a(T),b(T)$ 的原还原已完整，$i$ 列也由 $\Gamma_i=2/k(x_i)$、$W_i=\Gamma_i v(x_i)$ 恢复。$k(x_i)$ 以真正 $\Gamma_i k(x_i)-2$ 和 (9) 的有限差付款。因实际 $i$ 列已知，$j_2=K(e_3,W_i)-a_2-2b_2$ 由第二 jet 定义回填，旧 $j_2^2$ 来源仍施，无需再添独立查询二次。$P_0,\ldots,P_7$ 及原 $H$、四 mean、四 $K$ 全部同点评价。最后规范坐标 $z$ 有 4245 (13)、(15) 的纯恢复 $z=\sum L_m[(W_i)_m-(A_{\rm col})_m]$，其中 $A_{\rm col},L_m$ 由此前 rest 与查询得到，保 $\sum L_mB_m-1$ 的原差。$\chi=z/c_{\rm fr}$ 用全图 $c_{\rm fr}=w k_3^2$ 真单位，并保 $\bar F_Z$、$\chi$ 内容式与全部原幅度定义。因此固定 $\tau_0$ 前的明列规范模型与定尺度物理模型满足
$$
 \boxed{\dim_{\mathbb Q}A_{\rm norm,listed}\le8\cdot6\cdot2=96,\qquad
 \dim_{\mathbb Q}A_{\rm phys,listed,\,fixed\ \tau_0}\le288 .}
\tag{11}
$$
对任意额外固定尺度 Artin 底 $T_0$ 相应乘 $\operatorname{length}T_0$。物理尺度 $\eta^3=\chi$ 保整首一三次，未列矩阵轨道及自由 $\tau_0$ 不计。原余式或真实支持只取商或有限 Artin 直积因子，故无须假定这些数是自由基秩或实际点数。

另一帧在全 $J_0$ 已由其自身 $k_3=\sigma^2(1-2\sigma)(1+6\sigma)$ 的原单位先付 $\sigma$，再按 $w=1/\sigma$ 和 4244 (58) 的 $\rho_\infty=w^2\rho_0+w$、真实 Sym5/$K$、归一 $\Gamma$、查询与 raw 尺度运输。多项式 $H_{8,\infty}=\sigma^8H_8(1/\sigma)$ 及 (10) 的清分母运输保各正幂及 $\sigma^\#$ 逆误差，没有删除任何合法活动坐标。整个 $p=0$ 的空性仍待新的实际四父或其余原相容判定。
