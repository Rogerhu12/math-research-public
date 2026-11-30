# R150：总和二面的真实 K 全系数在同一二次邻值代数中的普通降次与四次—六次相容

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；数学程序、导入、AST、预试及执行次数均为 0。

## 1. 原范围与本篇新增内容

本篇仍只在 essential-four、rank H4、四个约化活动点加孤立零点、四条零点邻边与 m 非零、唯一 2+2 半权分拆，以及原命名整面
$$
\sum_{i=A,B,C,D}U_i-4m_{\rm phys}=0
$$
上工作。全部实际 K、五点位置、rank、支撑、物理尺度和原全部条件均保留。

准确来源为：

- 原五点与全部梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**。
- 总和二完整七值及原矩付款，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**，尤其 §3–4、§8–11。
- 已刊实际五 P、三 H jet，canonical **1eadcaa465b01b0b32bbebb42551baf1e2070593**。
- 完整二十四值及实际幅度匹配，blob **13d8b31fac962edfda941a5c9f310f5690c4084f**。
- 真实六条 K 边、共同尺度及完整原系数呈示，blob **784895a4d91267c9ef3c196ad0f24d7faa74f4f1**，以下称六边稿。

本篇不把旧第二矩重新报作新结论。新增的是：把六边稿中同一个真实邻值参数的全部二十七原系数、两个 primitive 高系数相容和完整相对尺度，同时降到一个首一二次环境。所有有限差商显式保留，不选其两个根，不反任何新的位置头。

两个 primitive 值在该环境中成为两条一次式，其完整四列呈示给四个普通纯位置/权约束；后者只作必要式，不替代原两条一次式。另得到相对物理尺度的一个首一六次必要式，保其降秩和全部 nil 厚度。

本篇不计算这些约束的秩、gcd、根或共同零集，不声称整个图空、位置有限或完整物理商自由，也不登记新的 FIRST。

## 2. 旧第二矩与独立邻值坐标的完整误差

记
$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\quad B=cd_{\rm wt},
\quad h=b-a,\quad k=d_{\rm wt}-c.
$$
同图旧单位 h、k、A、B 及其它原支持沿用。置
$$
q=(1,1,-1,-1),\quad e_A=(b,-a,0,0),\quad
e_B=(0,0,d_{\rm wt},-c),\quad
t_*=\frac q3-\frac{e_A}{h}+\frac{e_B}{k}.
\tag{1}
$$

为不混淆旧实际坐标与后继独立参数，暂写
$$
v=\lambda_0\,1+\mu q+\xi e_A+y e_B,\quad
\omega_o=ky,\quad r=\frac{h\xi}{\omega_o},
$$
$$
\epsilon_\lambda=\lambda_0-\frac12,\quad
\epsilon_\mu=\mu-\frac{\omega_o}{3},\quad
\epsilon_r=r+1.
$$
这些都是总和二稿已逐项付款的真实坐标和误差。为把原标签就地列全，记
$$
\mathcal T_M=\sum_i u_i-4M
=g^{-1}\!\left(\sum_iU_i-4m_{\rm phys}\right)+4J_0,\qquad
E=c_A-c_B=\frac{A-B}{4h^2k^2},
$$
$$
B_P=3(r-1)\mu+\omega_o(r^2-r+1),\qquad
\mathcal J_P=(\tau u)^2+M\tau u+M^2-\frac32\tau u^2.
$$
旧普通身份为
$$
\mathcal T_M=4J_0+2M\omega_o\epsilon_r,\qquad
3E\epsilon_\mu=\frac{P_w+J_0\mathcal J_P}{2M^3\omega_o^2}
-c_A\epsilon_rB_P.
$$
这里 $u=U/g$、$J_0=\tau u-M$、$m_{\rm phys}=g(M+J_0)$。所以命名面的未商费用明确是 $\mathcal T_M-4J_0$，而非提前删去 $J_0$。$E,M,\omega_o$ 只用同图旧单位，$P_w+J_0\mathcal J_P=g^{-3}P(U)$ 为实际原零点 P 值；$u=U/g$。本节稍后定义 $c_A,c_B$，其值与此一致。

令新坐标为 $\omega$，并保
$$
\nu=\frac12\,1+\omega t_*,
\qquad \epsilon_\omega=\omega_o-\omega.
$$
则准确有
$$
\boxed{
v-\nu=\epsilon_\lambda1+\epsilon_\mu q+
\frac{\omega_o\epsilon_r}{h}e_A+\epsilon_\omega t_*.
}
\tag{2}
$$
本式保 $\omega_o$，不把误差乘子中的旧坐标提前替换。

旧 H 奇差定义
$$
E_\Delta=\Delta_N-T_N\omega_o.
$$
若 $\omega=\Delta_N/T_N$，则 $\epsilon_\omega=-E_\Delta/T_N$。若 $\omega$ 暂作独立参数，必须保
$$
D_\omega=T_N\omega-\Delta_N,\qquad
\epsilon_\omega=-\frac{E_\Delta+D_\omega}{T_N}.
\tag{3}
$$
这里 $T_N$ 仅使用同图已付原单位。

写
$$
c_A=A/h^2,\qquad c_B=B/k^2,\qquad
J_*=4+18(c_A+c_B).
$$
总和二稿给原第二矩的完整普通来源
$$
Q_0=\mu^2+\frac{\omega_o^2(c_Ar^2+c_B)}2-\frac14
=\frac{E_w}{4M^2}-\epsilon_\lambda\left(\lambda_0+\frac12\right),
$$
$$
q_*(\omega_o):=J_*\omega_o^2-9
=36Q_0-36\epsilon_\mu\left(\mu+\frac{\omega_o}{3}\right)
-18c_A\omega_o^2\epsilon_r(r-1).
\tag{4}
$$
其中 $E_w$ 尚采用独立 M 时，完整实际差为
$$
E_w=g^{-2}E_w^{\rm phys}+4MJ_0+2J_0^2,\qquad
\epsilon_\lambda=\frac{J_0}{2M}.
$$
不能在(4)中提前丢掉这两个 $J_0$ 项。

新坐标的精确运输为
$$
\boxed{
q_*(\omega)
=q_*(\omega_o)-J_*\epsilon_\omega(\omega_o+\omega).
}
\tag{5}
$$
因此不只是在节点恢复商中声称新第二矩为零。

旧付款
$$
J_*\frac{\omega_o^2}{9}=1+\frac{q_*(\omega_o)}9
$$
允许在原恢复图上使用 $J_*^{-1}$。置
$$
\chi=\frac9{J_*},\qquad Q_\omega=\omega^2-\chi=\frac{q_*(\omega)}{J_*}.
\tag{6}
$$
全部分母只含已付旧单位。这里的 $\chi$ 不是新的未知位置头。

固定位置、原权及这些已付基环单位组成环 $\mathcal B$。初始环境
$$
\mathcal A_2=\mathcal B[\omega]/(Q_\omega)
\tag{7}
$$
对整个 $\mathcal B$ 首一自由秩 2，基为 $1,\omega$。它没有预施其余原系数。因为 $\chi$ 为单位，$\omega^{-1}=\omega/\chi$ 在此初始环境内成立，且 $2\omega$ 为单位，所以该初始二次扩张是 étale。

这不删除基环或其余原理想的 nil 厚度，也不将后续原单位像局部化的商误称全基自由。两个根始终同处一个代数，不挑选一个嵌入。

## 3. 同一真实 K 的二次边与一次极式

采用六边稿实际代表及核：
$$
\kappa_i=K(\mathbf z_i,\mathbf z_w),\quad
\kappa_{ij}=K(\mathbf z_i,\mathbf z_j),\quad
\rho_i(X:Y)=\frac{K(\mathbf z_i,\mathbf v(X:Y))}{\kappa_i}.
\tag{8}
$$
$\kappa_i$ 是真实四条零点邻边所付的单位。$\kappa_{ij}$ 可以为零，本篇不反它。

定义两个实际向量五次
$$
V_0=\frac12(\rho_i)_i,\qquad V_1=(t_{*,i}\rho_i)_i,
\qquad V=V_0+\omega V_1.
\tag{9}
$$
定义三张对称、对角零矩阵
$$
(G_0)_{ij}=\frac14\frac{\kappa_{ij}}{\kappa_i\kappa_j},\quad
(G_1)_{ij}=\frac{t_{*,i}+t_{*,j}}2\frac{\kappa_{ij}}{\kappa_i\kappa_j},\quad
(G_2)_{ij}=t_{*,i}t_{*,j}\frac{\kappa_{ij}}{\kappa_i\kappa_j}.
\tag{10}
$$
六边稿的同一点真实矩阵准确为
$$
\mathbb G=G_0+\omega G_1+\omega^2G_2.
\tag{11}
$$
因此有未取商身份
$$
\boxed{
\mathbb G=(G_0+\chi G_2)+\omega G_1+Q_\omega G_2.
}
\tag{12}
$$
这里只是原第二矩的有限差商，不是用一个自由矩阵替代真实六边。

所有 $\gamma_i-\lambda_{\rm sc}\nu_i/\kappa_i$、实际边定义、独立归一矩阵的 $E_{\rm norm}$ 和实际 $m_{\rm phys}$ 的差，继续采用六边稿的完整普通式。特别若 G 独立，六边稿(17)中的 $-E_{\rm norm}/g$ 和(21)中的 $\widetilde\Delta_G$ 仍保留。

## 4. P、N 与三次总迹的完整二次余式

记 $P_3$ 为 P 的对称三线性极化，规范为 $P_3(X,X,X)=P(X)$。记
$$
B_G(X,Y)=D^2N_G[X,Y]
=N_G(X+Y)-N_G(X)-N_G(Y)
$$
为完整双极化，**未除 2**；N 对 G 一次。

置
$$
\begin{aligned}
p_0&=P(V_0)+3\chi P_3(V_0,V_1,V_1),\\
p_1&=3P_3(V_0,V_0,V_1)+\chi P(V_1),\\
Q_P&=3P_3(V_0,V_1,V_1)+\omega P(V_1).
\end{aligned}
$$
直接三线性展开给
$$
\boxed{P(V)=p_0+\omega p_1+Q_\omega Q_P.}
\tag{13}
$$

对完整 N 定义五个实际系数
$$
\begin{aligned}
n_0&=N_{G_0}(V_0),\\
n_1&=B_{G_0}(V_0,V_1)+N_{G_1}(V_0),\\
n_2&=N_{G_0}(V_1)+B_{G_1}(V_0,V_1)+N_{G_2}(V_0),\\
n_3&=N_{G_1}(V_1)+B_{G_2}(V_0,V_1),\\
n_4&=N_{G_2}(V_1).
\end{aligned}
\tag{14}
$$
这些 n 下标是本节系数，非原 trace 权或其它支线的 n。置
$$
\begin{aligned}
\bar n_0&=n_0+\chi n_2+\chi^2n_4,\\
\bar n_1&=n_1+\chi n_3,\\
Q_N&=n_2+\omega n_3+(\omega^2+\chi)n_4.
\end{aligned}
$$
则
$$
\boxed{N_{\mathbb G}(V)=\bar n_0+\omega\bar n_1+Q_\omega Q_N.}
\tag{15}
$$

为保总迹的全部自项和混项，定义实际三次齐次函数
$$
\mathcal T(G)=\tau_iN_G(G_{i\bullet}),
$$
及其对称三线性极化 $\mathcal T_3$，规范为 $\mathcal T_3(G,G,G)=\mathcal T(G)$。六边稿的 $\mathfrak t=\mathcal T(\mathbb G)$。其七个系数是
$$
\begin{aligned}
t_0&=\mathcal T(G_0),\\
t_1&=3\mathcal T_3(G_0,G_0,G_1),\\
t_2&=3\mathcal T_3(G_0,G_0,G_2)+3\mathcal T_3(G_0,G_1,G_1),\\
t_3&=6\mathcal T_3(G_0,G_1,G_2)+\mathcal T(G_1),\\
t_4&=3\mathcal T_3(G_0,G_2,G_2)+3\mathcal T_3(G_1,G_1,G_2),\\
t_5&=3\mathcal T_3(G_1,G_2,G_2),\\
t_6&=\mathcal T(G_2).
\end{aligned}
\tag{16}
$$
置
$$
\bar t_0=t_0+\chi t_2+\chi^2t_4+\chi^3t_6,\qquad
\bar t_1=t_1+\chi t_3+\chi^2t_5,
$$
$$
Q_T=t_2+\omega t_3+(\omega^2+\chi)t_4
+\omega(\omega^2+\chi)t_5
+(\omega^4+\chi\omega^2+\chi^2)t_6.
$$
于是
$$
\boxed{\mathfrak t=\bar t_0+\omega\bar t_1+Q_\omega Q_T.}
\tag{17}
$$
(13)、(15)、(17) 在未取商环中逐项相等。没有将任一奇系数或偶系数单独施零。

## 5. 全部二十七原系数的同点一次余式

沿六边稿，令 $S_w(X:Y)=K(\mathbf z_w,\mathbf v(X:Y))$，完整纯系数为
$$
\mathscr P=P(V)-4\mathfrak t\,S_w^3,\qquad
\mathscr H=N_{\mathbb G}(V)-2\mathfrak t\,S_w^2.
$$
由上节定义
$$
\begin{aligned}
\mathscr P_0&=p_0-4\bar t_0S_w^3,&
\mathscr P_1&=p_1-4\bar t_1S_w^3,\\
\mathscr H_0&=\bar n_0-2\bar t_0S_w^2,&
\mathscr H_1&=\bar n_1-2\bar t_1S_w^2.
\end{aligned}
$$
则两个齐次多项式的完整普通身份为
$$
\boxed{
\begin{aligned}
\mathscr P&=\mathscr P_0+\omega\mathscr P_1+
Q_\omega(Q_P-4Q_TS_w^3),\\
\mathscr H&=\mathscr H_0+\omega\mathscr H_1+
Q_\omega(Q_N-2Q_TS_w^2).
\end{aligned}}
\tag{18}
$$
分别取全部 16 个和 11 个齐次系数，得到 27 条同一点的一次式
$$
L_j=a_j+b_j\omega,\qquad 1\le j\le27.
$$
这里不能把每个 $a_j,b_j$ 分别置零。原来源只要求同一个 $\omega$ 满足全部 $L_j$。

六边稿的全原桥为
$$
\mathscr P=\lambda_{\rm sc}^{-3}P^{\rm phys}
-\Delta_P-q_\eta S_w^3,
$$
$$
\mathscr H=\lambda_{\rm sc}^{-4}H^{\rm phys}
-\Delta_N-\tfrac12q_\eta S_w^2-\epsilon_m\eta_{\rm sc}^2S_w^2,
$$
其中
$$
q_\eta=\eta_{\rm sc}^3+4\mathfrak t,\qquad
\epsilon_m=\tau e/\lambda_{\rm sc}^2,
\quad e_i=U_i-2gM\nu_i.
$$
$\Delta_P,\Delta_N$ 是六边稿给出的实际多项式/真实六边有限差，含所有 $\gamma$、$E_U$、$E_G$、$E_{\rm norm}$ 及(2)(3)的恢复费用。因此 (18) 的每个余式同时具有原 27 标签和 (4)(5)第二矩标签；不只是矩商中的必要式。

反向从全部 $L_j$、$Q_\omega$ 及这些同一恢复差，用(18)返回完整 $\mathscr P,\mathscr H$，再用上述两桥返回全部原系数。齐次形式没有丢任何无穷远系数。

若只看初始二次环境，把 $\mathcal A_2$ 以基 $1,\omega$ 识别为 $\mathcal B^2$。全部 27 条一次式生成的理想是下列映射的像，其商是该映射的 cokernel：
$$
\mathcal B^{54}\longrightarrow\mathcal B^2,\qquad
C_{27}=
\left(
\begin{array}{cc|cc|c}
a_1&\chi b_1&a_2&\chi b_2&\cdots\\
b_1&a_1&b_2&a_2&\cdots
\end{array}
\right).
\tag{19}
$$
每对列依次为 $L_j,\omega L_j$。准确说，
$$
(L_1,\ldots,L_{27})\mathcal A_2=\operatorname{im}C_{27},\qquad
\mathcal A_2/(L_1,\ldots,L_{27})\cong\operatorname{coker}C_{27}.
$$
因为任意乘子只有 $u+v\omega$ 两个坐标，这恰是整个理想模，不是只取若干必要乘法列。

四个实际活动 mean 的每个 $\mathcal E_i(\mathbb G)$ 对 $\omega$ 次数至多 4。以同一 $Q_\omega$ 首一短除并保实际二次 Gram 差，逐个再加两列，可得四 mean 与全 27 的完整 2×62 呈示。原六 mean 梯度仍使用六边稿/875 的真实五列左逆，不能将这四个标量脱离恢复误差单独称为全部梯度。

本篇不计算(19)或该扩充矩阵的任何秩、minor 或 cokernel 长度。

## 6. 两个 primitive 原值的全四列与四个纯约束

仅在幅度稿已经覆盖的 $a_2$ 单位图使用原 primitive 行 $\ell_P,\ell_H$；两实际 R/零点图的补面及所有 nil 厚度仍按原覆盖返回，不反曲率或最高三次头。

六边稿定义
$$
F_4=\alpha_*-8\beta_{\mathbb G},\qquad
F_6=\beta_{\mathbb G}+2\mathfrak t,
$$
$$
\alpha_*=-4\ell_P(\operatorname{quo}_{T^6}P(V)),\qquad
\beta_{\mathbb G}=-\ell_H(\operatorname{quo}_{T^4}N_{\mathbb G}(V)).
$$
令
$$
\begin{aligned}
a&=-4\ell_P(\operatorname{quo}_{T^6}p_0)
+8\ell_H(\operatorname{quo}_{T^4}\bar n_0),\\
b&=-4\ell_P(\operatorname{quo}_{T^6}p_1)
+8\ell_H(\operatorname{quo}_{T^4}\bar n_1),\\
c&=-\ell_H(\operatorname{quo}_{T^4}\bar n_0)+2\bar t_0,\\
d&=-\ell_H(\operatorname{quo}_{T^4}\bar n_1)+2\bar t_1 .
\end{aligned}
\tag{20}
$$
本节 $a,b,c,d$ 仅为四个余式系数，**不是原权**。为避免后续实现混用，它们亦可记为 $a_4,b_4,a_6,b_6$。

完整差商为
$$
Q_4=-4\ell_P(\operatorname{quo}_{T^6}Q_P)
+8\ell_H(\operatorname{quo}_{T^4}Q_N),\qquad
Q_6=-\ell_H(\operatorname{quo}_{T^4}Q_N)+2Q_T.
$$
故
$$
\boxed{
L_4:=a+b\omega=F_4-Q_\omega Q_4,\qquad
L_6:=c+d\omega=F_6-Q_\omega Q_6.
}
\tag{21}
$$
每项都是全原高系数与旧第二矩的显示普通组合。

整个 $(L_4,L_6)$ 理想模精确由四列
$$
C_{4,6}=
\begin{pmatrix}
a&\chi b&c&\chi d\\
b&a&d&c
\end{pmatrix}
\tag{22}
$$
呈示。所有六个 2×2 minor 生成的理想为
$$
(N_4,N_6,D_{46},S_{46}),
$$
$$
N_4=a^2-\chi b^2,\quad N_6=c^2-\chi d^2,\quad
D_{46}=ad-bc,\quad S_{46}=ac-\chi bd.
\tag{23}
$$
其全原普通来源可以不计算任何伴随而直接写成
$$
\boxed{
\begin{aligned}
N_4&=(a-b\omega)L_4+b^2Q_\omega,\\
N_6&=(c-d\omega)L_6+d^2Q_\omega,\\
D_{46}&=dL_4-bL_6,\\
S_{46}&=cL_4-b\omega L_6+bdQ_\omega.
\end{aligned}}
\tag{24}
$$
再代(21)、(5)及六边稿的两个 primitive 原标签，就全部返回原理想。

四个纯约束有字面关系
$$
N_4N_6=S_{46}^2-\chi D_{46}^2.
\tag{25}
$$
但本篇不由此删去任一约束或取根理想。尤其 $b=d=0$ 时，原两条一次式是 $a,c$，而(23)只给 $(a,c)^2$；所以纯 minor 约束一般弱于完整四列。整个零斜率面和其厚度必须以(21)(22)保留。

(23)是新的真实 K/原权必要条件，不含待选的邻值根。没有证明其任一项非零、为单位或足以排空原图。

## 7. 相对物理尺度的首一六次必要式

由(17)定义
$$
Q_\eta=\eta_{\rm sc}^3+4\bar t_0+4\omega\bar t_1.
$$
则
$$
\boxed{Q_\eta=q_\eta-4Q_\omega Q_T.}
\tag{26}
$$
本式仍保实际 $\gamma_w/\lambda_{\rm sc}$；不任意归一该尺度。

由两个首一式构成的初始塔
$$
\mathcal B[\omega,\eta_{\rm sc}]/(Q_\omega,Q_\eta)
\tag{27}
$$
首一自由秩 6，基为 $\omega^i\eta_{\rm sc}^j$，$0\le i<2,0\le j<3$。这只是未施其余原条件、未作后续实际单位像局部化的初始环境。共同尺度 $\lambda_{\rm sc}^{\pm1}$ 另保。

实际尺度非零、$\nu_i$、$\mathfrak q$、$\mathfrak t$ 等支持只能使用六边稿同一点的普通付款。不能用未知位置 norm 代它们，也不能据初始秩 6 宣称完整物理商全基自由或有限。

不除 $\bar t_1$，有完整普通恒等式
$$
\boxed{
\begin{aligned}
\Psi_6(\eta_{\rm sc})
&:=(\eta_{\rm sc}^3+4\bar t_0)^2-16\chi\bar t_1^2\\
&=(\eta_{\rm sc}^3+4\bar t_0-4\omega\bar t_1)Q_\eta
+16\bar t_1^2Q_\omega .
\end{aligned}}
\tag{28}
$$
故 $\Psi_6$ 是首一六次的真实必要尺度式。它的来源只用原 $q_M$、真实边/尺度定义、全原节点与第二矩的既有普通标签。

若 $\bar t_1=0$，(28)变成一个三次式的平方；仍必须保原(26)，不能只保其平方或删掉该面。这正是未选两个邻值根的完整厚度范围。

此外两个 primitive 原值给尺度三次兼容
$$
\boxed{
\begin{aligned}
bQ_\eta-4\bar t_1L_4
&=b\eta_{\rm sc}^3+4b\bar t_0-4a\bar t_1,\\
dQ_\eta-4\bar t_1L_6
&=d\eta_{\rm sc}^3+4d\bar t_0-4c\bar t_1 .
\end{aligned}}
\tag{29}
$$
两式没有倒 $b,d,\bar t_1$，它们的整个共同零面保留。

## 8. 原费用、两图与准确结论

所有新相等式在同一个实际点成立。回原顺序固定为：

1. (13)(15)(17)(18)(21)(26)先用本篇字面的 $Q_\omega$ 差商；
2. $Q_\omega$ 用(4)(5)返原 Ew、Pw、命名面、J0 和同点 H 奇差/独立 $D_\omega$；
3. 六边稿将 $P,N,\mathfrak t,\mathbb G,V$ 返真实六条 K 边、全部 $\gamma_i,\gamma_w$、归一 G 和实际 $m_{\rm phys}$，包括 $E_{\rm norm}$ 的负号及所有有限平方/立方差；
4. primitive 行只按幅度稿已经完整保留的 $a_2$ 覆盖运输，其余全 27 用齐次形式，无需该图；
5. 其它 rank、位置、同图单位、全部原 mean 和实际支持继续保留，绝不改成任意自由矩阵条件。

每个步骤都只有限加法、乘法、原已付逆及显示差商；因而对任意 nil 底环仍给普通来源。没有只在几何点上选根、没有把共轭当成两个可以分别任择的物理解。

本篇实际新增：

- 全部 27 真实系数及四 mean 在同一二次邻值环境中至多一次，精确理想模可保 54 或 62 列；
- 新 primitive 四次—六次对的完整四列及四个普通纯位置/权约束，连零斜率厚度；
- 真实相对尺度的首一六次必要式及两条不反未知头的三次兼容，同时保精确首一二次—三次塔。

这些都是后继原输入。没有数学执行、没有任何空性或有限位置的新增断言，也没有续接旧 PID、S960 或其它被冻结的数学尾。
