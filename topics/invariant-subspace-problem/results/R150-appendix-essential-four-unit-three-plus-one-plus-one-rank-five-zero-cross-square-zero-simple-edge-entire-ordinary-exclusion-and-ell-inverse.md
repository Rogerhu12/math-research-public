# R150：311整交差平方零层的 simple 交边零面，完整 H40 全字段普通排除及 ell 的原逆

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
结果号：4243；唯一数学执行号：4242。  
状态：唯一 FIRST 的全部固定目标、原重数、原十七标签与完整 RAM hash 均已实际返回；本文不执行或重播该输入。

## 1. 结论及原范围

在原全单位 rank H5、支撑 3A+B+C 的真实模型中，令 I 为全部原方程理想，包括固定 K、真实三 jet、两个真实 simple 点、全部最高 P、二阶 N 和 mean 来源。沿既刊一般不等基边图，记
$$
\delta_\times=r-\frac vu w,\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
J_\ell=I+(\mathcal D,\ell).
\tag{1}
$$
第 4242 次唯一 FIRST 已返回完整普通证书，因而
$$
\boxed{1\in J_\ell.}
\tag{2}
$$
这里保留整个交差平方零厚度，并没有把 (1) 换成 $\delta_\times=0$。

将最终原十七标签证书连同全部旧付款误差有限回填后，收集其 $\ell$ 系数，得到一个原环元素 $L_\ell$，使
$$
1=I_\ell+A_{\mathcal D}\mathcal D+L_\ell\ell,
\qquad I_\ell\in I.
\tag{3}
$$
所以
$$
\boxed{\ell\,L_\ell=1\quad\text{于 }R/(I+\mathcal D).}
\tag{4}
$$
第 11 节给出 $L_\ell$ 从本次实际十七系数及旧普通付款见证取得的有限公式。结论只将 $\ell$ 付到整个 $\mathcal D=0$ 图；没有将本篇 $J_\ell$ 内的 V、节点头、星值分母或 Gram 条件单位迁到一般 311。

本篇不使用省略原 P2 中 $-3mz^2$ 的式子。正确原桥在 $\ell=0$ 层仍含该项；它不能由 (4) 推出 V 在整个 $\mathcal D=0$ 图可逆。全部一般 311 图及全 ISP 仍未由本篇解决。

## 2. 唯一输入、执行与实际回执

完整固定定义见 [4242 的来源、字段、原费用与下降定义](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-zero-cross-square-zero-simple-edge-whole-H40-fields-fourteen-columns-FIRST-definition-input.md)。唯一标识为

ISP-8542-20261201-unit311-Dell-wholeH40-fields14-first。

固定文件如下：

| 对象 | 不可变 blob | 字节 / 换行 | SHA256 |
|---|---|---:|---|
| [源码](../notes/r150-unit311-Dell-wholeH40-fields14-first-8542.py) | dfe19185e1becd19a1bc57ff654c357c9b2d093e | 93915 / 2047 | c2653e6d7212406049058b5be88e10e0837308211a1c11a9cec65d1c20520bdc |
| [固定 JSON](../notes/r150-unit311-Dell-wholeH40-fields14-first-8542-input.md) | 80db8ce0abe437bcbb78d573b141e73bc3f88d1e | 2648 / 91 | a67b7e0b2a4d81cdd6b2c6fc47f40defa9d7b76322ade185470f7577b5154e4a |
| 完整数学定义 | 7f3e60b4ad2ffa96ad22671b932d4d3393a63b8b | 34282 / 1110 | 008739bb6b72bfc12ca3386aa70b4cf287ac62a4228a43568576b4f5f4885295 |

登记 main 为 a70de1138aa5947b341b2313651be1b07df73bd3。实际数学前的 git pull --rebase 和两 README 阅读在 12:29:45.976992 UTC 完成，读到同一 commit；根规则 blob 为 7995ed481ede27c17bd5bc67b80604612403a328，题规则为 5fbd905291dd044c88d35bd9c07ac0e586ff795a，两者未变。

[唯一工作流及 job](https://github.com/Rogerhu12/math-research-public/actions/runs/46644103914/job/142630646340) 的实际回执为：

| 项目 | 实际值 |
|---|---|
| run / job / attempt | 46644103914 / 142630646340 / 1 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 固定资源 | 同一 PID 内绝对 120 s、1 GiB；外层 135 s |
| 数学开始 UTC | 2026-12-01 12:29:46.200480 |
| 数学结束 UTC | 2026-12-01 12:30:48.145503 |
| 实际时长 | 61.94487917800001 s |
| 返回码 / 峰值 RSS | 0 / 904196 KiB |
| stdout / stderr | 17187 B / 0 B |
| 数学记录数 | 24 |
| 最终状态 | FINAL_ENTIRE_DZERO_ELLZERO_ORIGINAL_ORDINARY_UNIT |

stdout SHA256 为
0d75aa0b9aa4a7144ef58789d42123f7669d86a61c460d93d44cb602a92fa7d6。
执行回执文件的 SHA256 为
61df8cccd7d03885fea66781515cb2927fb40340ae7e7b9d0ed7e1a61065d1fc。

本篇只读取该已成回执。没有再次运行研究源码，没有提取或重新生成多项式系数，也没有调用 4215、4220、4233 等旧冻结尾。

## 3. 实际十五来源与同一 D、trace

原代数与 trace 为
$$
\mathcal A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
\tag{5}
$$
局部单位是 $e_A=(1;0;0)$，全单位为 $e_A+e_B+e_C$。原五行始终是
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),\\
T_1&=(-2p\epsilon+q_G\epsilon^2;w;r),\\
T_2&=(p+q_G\epsilon+s_A\epsilon^2;h_G;j_G),\\
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
\tag{6}
$$
实际算子
$$
\mathsf D X=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+\kappa X_0T_2
+bX_BT_B+cX_CT_C
\tag{7}
$$
和 $d=\mathsf D1,\ F=\tau d/2$ 在全部恢复中随同一代入而动。尤其
$$
\begin{gathered}
d=(m+\nu\epsilon+d_2\epsilon^2;B;C),\quad z=\kappa p,\\
m=z+bu+cv,\quad \nu=\kappa q_G+bw+cr,\\
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\\
M=bB+cC,\qquad 2F=am+\kappa d_2+M,\\
V=m^2-\tfrac12(bu^2+cv^2),\qquad \mathcal K=F+z-M.
\end{gathered}
\tag{8}
$$
本次没有把 actual M 预先换成它的恢复值。

完整原 P、N 和 mean 为
$$
\begin{aligned}
P(X)&=\tfrac12\tau(X^3)-\tfrac32\tau X\,\tau(X^2)+(\tau X)^3,\\
N(X)&=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)+F(\tau X)^2
+\tfrac14\tau(X\mathsf DX),\\
B_N(X,Y)&=\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)
+2F\tau X\,\tau Y+\tfrac12\tau(X\mathsf DY),\\
E&=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2\mathsf Dd-2d^2+4Fd .
\end{aligned}
\tag{9}
$$
$B_N$ 为未除二交叉极化。固定十五标签次序是
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{10}
$$
其中
$$
\begin{aligned}
P_0&=P(T_0),&P_1&=DP(T_0)T_1,\\
P_2&=DP(T_0)T_2+\tfrac12D^2P(T_0)[T_1,T_1],\\
N_0&=N(T_0),&N_1&=B_N(T_0,T_1),\\
N_2&=B_N(T_0,T_2)+N(T_1).
\end{aligned}
\tag{11}
$$
两 simple 值与 E 的五个坐标亦从 (6)–(9) 取得。第十六、第十七标签分别为 $\mathcal D,\ell$。实际构造先生成全部十五值，再构造七 pure 的原桥；并非仅定义最终非零乘子的几个来源。

## 4. 固定七来源、首一二次与必要 H

采用已刊七 pure 的固定次序
$$
(P_i)_{i=0}^6=(Q_0,G_M,G_E,C_X,C_Y,R_E,R_N),\qquad P_i=N_i/D_i.
\tag{12}
$$
每个 $D_i$ 是实际二变量分母，不把它从来源中删掉。恢复坐标为 $t=(Z-1)^{-1}$、$Z=1+t^{-1}$。

固定纯 h 支持及全支持为
$$
\begin{aligned}
S_h&=h(h-1)(h+1)(3h-1)(2h-1)(2h^2+2h-1),\\
S&=S_h\,t(t+1)\,
\widehat K_N\widehat J_N\widehat\Pi_N\widehat D_{uN}\widehat T_N .
\end{aligned}
\tag{13}
$$
五个帽多项式按完整定义作 $Z=1+t^{-1}$ 的齐次正乘，指定次数依次为 $1,3,4,7,4$。它们的原付款均限于 $J_\ell$。没有将 H、字段 norm 或未知首项作为物理单位。

完整定义先给出两个普通正乘桥
$$
\sum_i L_iN_i=U_Qq_{\rm num},\qquad
q_t=q_{\rm num}/q_{\rm den}\ \text{首一二次},
\tag{14}
$$
$$
\sum_i O_iN_i=U_R\mathfrak H .
\tag{15}
$$
$q_{\rm den}\in\mathbb Q[h]$，$U_Q,U_R,q_{\rm den}$ 的全部因子均有 (13) 的准确除法及原普通见证。这里仍保留 $N_i=D_iP_i$，不以分子理想替代原来源而遗失分母。

“H40”是登记前的次数上界和固定入口名称。实际 $\mathfrak H$ 次数是 34、27 项，SHA256 为
cce359921f8b0082ba4b0204096247f8da200a8220b743e04aaf1265286bd0d2。
程序实际返回完整的 (14)、(15) 系数与两变量桥，然后才因式分解。

## 5. 一次全 QQ 因式分解及全部原重数

唯一分解实际为
$$
\mathfrak H=331776\prod_{j=0}^{5}\phi_j^{e_j},
\tag{16}
$$
每个 $\phi_j$ 是完整 QQ 不可约因子。原顺序、原指数如下；没有选根或平方自由化。

| 字段索引 | 次数 | 原指数 | 项数 | 实际处理 |
|---:|---:|---:|---:|---|
| 0 | 1 | 8 | 2 | 纯 h 已付支持零块 |
| 1 | 1 | 3 | 2 | 纯 h 已付支持零块 |
| 2 | 1 | 4 | 2 | 纯 h 已付支持零块 |
| 3 | 1 | 8 | 1 | 纯 h 已付支持零块 |
| 4 | 1 | 3 | 2 | 纯 h 已付支持零块 |
| 5 | 8 | 1 | 9 | 完整次数 8 常数域、整首一二次商 |

六因子 SHA256 依次为：

- $\phi_0$：285ffd711e3bc19d9be05a39c0e995ffb0c438891b622c32a07cc780a7668b59。
- $\phi_1$：fbf19d30a92e3ae92adb9265389687894ed35b67275932b1e7b3006cbe7d0493。
- $\phi_2$：5ba1d0138cfda652f5e822c2d5b1cfedc6ef256817fa3241818929aaf168da93。
- $\phi_3$：53d7f4a048bd0daee134c84d46a9de1de3d4c71942f740eb4f964d3fccbeecf3。
- $\phi_4$：ad386b7e13d277b77e0b85efb40ebcd95475f4d0496e1f73c9763412621b15c0。
- $\phi_5$：73f2dbaeaf4608c133ff94075c71109a7f2375da5c127fc6e7b79f26f60d0484。

每一因子先返回全部 33 个实际多项式的模 $\phi_j$ 余式与原商：
$$
(N_i)_{7},\ (D_i)_{7},\
S,q_{\rm num},q_{\rm den},U_Q,U_R,\
(L_i)_{7},\ (O_i)_{7}.
\tag{17}
$$
五个支持零块由实际 $S=\phi_j q_j$ 付款，准确标记为整支持面排除；没有构造或虚报含零分母的二次商。其初始普通式为
$$
T_j=S=0\cdot(N_i)_i+q_j\phi_j.
\tag{18}
$$
全部 $e_j$ 随后按原指数提升。

## 6. 唯一非支持字段的完整十四列返回

对 $K_5=\mathbb Q[h]/(\phi_5)$，程序使用完整
$$
A_5=K_5[t]/(q_t),
\tag{19}
$$
保留首一二次的两个根和全部可能 nil 厚度，不另拆根。固定全部十四列按来源优先次序为
$$
N_0,tN_0,\ N_1,tN_1,\ \ldots,\ N_6,tN_6 .
\tag{20}
$$
全部列先形成，之后完成全部十四次扫描。唯一目标从登记前即固定为 $S^2$。

实际记录：

| 阶段 | 相对数学开始秒数 | 返回 |
|---|---:|---|
| 全十四列形成 | 5.321766122 | 7 个来源、首一商次数 2、14 列 |
| 全扫描及唯一目标 | 5.340605498000002 | rank 2，pivots [0,1]，S² 成员 |
| 展开普通 NUM/DEN base | 5.498950696999998 | 完整七标签系数、二次模关系及 $\phi_5$ 余商 |

展开 ordinary base 最终非零七标签为
$Q_0,G_M,G_E,C_X,R_E$；
$C_Y,R_N$ 仍在完整输入、十四列、全部扫描和原来源回返中，没有从定义中删除。

目标多项式的二变量次数为 (137,51)、5503 项，SHA256 为
3cd99f0a2008f8f70e2271a0bd13d92570e52595d6d898d6fd8978a4b7530946。
$\phi_5$ cofactor 次数为 (129,51)、5401 项，SHA256 为
41f4cee4f88ea1493f30db09d03ad088b6645d7f396ebcfaef0180d45342d873。

全字段合计 214 个实际模数返回、4 个系数域逆的多项式 Bezout 返回。域内逆仅用于 $K_5$ 的有限计算；每个逆都正乘回 $\phi_5$ 的原环恒等式，不成为物理上的新单位。

实际 base 的完整形式先为
$$
q_{\rm den}S^2=\sum_i A_i^{\rm pre}N_i+B_q q_{\rm num}+C_\phi\phi_5.
\tag{21}
$$
用 (14) 正乘，得到
$$
\begin{aligned}
T_5&=U_Qq_{\rm den}S^2,\\
T_5&=\sum_i\bigl(U_QA_i^{\rm pre}+B_qL_i\bigr)N_i
       +U_QC_\phi\phi_5.
\end{aligned}
\tag{22}
$$
因此关闭该字段的依据是完整普通 (22)，而不只是域秩或成员布尔值。

## 7. 原指数、全积及原 H 替换

任一实际 base 写为
$$
T_j=\sum_i A_{ji}N_i+B_j\phi_j.
\tag{23}
$$
对原指数 $e_j$，使用字面差幂
$$
\Gamma_e(X,Y)=\sum_{k=0}^{e-1}X^{e-1-k}Y^k
$$
得到
$$
T_j^{e_j}=\sum_i A_{ji}\Gamma_{e_j}(T_j,B_j\phi_j)N_i
          +B_j^{e_j}\phi_j^{e_j}.
\tag{24}
$$
这保留五个支持零块的 8、3、4、8、3 层和最后字段的原一层。

若累计式为
$$
T_{\rm acc}=\sum_i A_{{\rm acc},i}N_i+B_{\rm acc}F_{\rm closed},
\tag{25}
$$
与下一式 $T_e=\sum_i A_{ei}N_i+B_e\phi^e$ 相乘时，固定更新为
$$
\begin{aligned}
A_{{\rm new},i}&=A_{{\rm acc},i}T_e+B_{\rm acc}F_{\rm closed}A_{ei},\\
B_{\rm new}&=B_{\rm acc}B_e,\quad
T_{\rm new}=T_{\rm acc}T_e,\quad
F_{\rm new}=F_{\rm closed}\phi^e .
\end{aligned}
\tag{26}
$$
不需要另反 CRT 分母。六次原重数合成和全积均实际返回。

一般末式是
$$
331776\,U_R F_{\rm open}T_{\rm acc}
=\sum_i\bigl(331776\,U_RF_{\rm open}A_{{\rm acc},i}
                  +B_{\rm acc}O_i\bigr)N_i.
\tag{27}
$$
本次实际 $F_{\rm open}=1$，关闭积次数 34，原指数和 27。由 (18)、(22) 可直接记录
$$
T_{\rm acc}=U_Qq_{\rm den}S^{28}.
\tag{28}
$$
故本次七来源的普通目标为
$$
331776\,U_RU_Qq_{\rm den}S^{28}.
\tag{29}
$$
这些因子都是既刊 $J_\ell$ 支持，而不是无条件的 1。源码继续执行原十五回返、十七标签费用、实际分母正清与旧普通见证下降，才得到 (2)。

全字段、原重数、全积和 H 替换阶段在 5.520197706000005 s 完成；实际开放积为常数 1，开放因子数为 0。

## 8. 七来源向全十五的完整 ordinary 桥

在同一归一模型中，设
$$
q_U=U^2-\sigma U+\pi,\quad V_u=\sigma-U,\quad D_u=2U-\sigma,
$$
$$
\beta=\frac H2+\frac{TD_u}{2d_u},\quad
\gamma=H-\beta,\quad \theta=\beta-\gamma .
\tag{30}
$$
定义
$$
q_Y=\frac{P_B/U^3-P_C/V_u^3}{\theta},
\qquad
R_M=\frac{N_B/U^2-N_C/V_u^2}{\theta}.
\tag{31}
$$
全部值取自 (6)–(9) 的同一 D、trace，actual $M=bB+cC$ 未提前消掉。固定七桥为
$$
\begin{aligned}
Q_0&=4d_uq_Y,&G_M&=-2d_uR_M,\\
G_E&=d_u\left[\frac{E_B/U-E_C/V_u}{D_u}+2q_Y\right],\\
C_X&=d_uE_0,&C_Y&=2d_uE_0-4d_uN_0,\\
R_E&=E_2/2-(h+n)E_0/2-(4+Z-2f)R_M+s_2q_Y,\\
R_N&=N_2-2A_NN_0-(d_{2,\rm act}-A_N-Z+f)E_0/2\\
&\hspace{3em}-(Z+v_*)R_M-(s_3-s_2)q_Y .
\end{aligned}
\tag{32}
$$
写成未取商的多项式恒等式，就是
$$
\sum_j B_{ij}\operatorname{RAW}_j^*-P_i=q_U C_i.
$$
因此实际原分子回返为
$$
N_i=\sum_j D_iB_{ij}\operatorname{RAW}_j^*-D_iC_iq_U.
\tag{33}
$$
每个实际 $D_i$、$B_{ij}$、$C_i$ 均有具体操作数；没有只检验二次商中为零。

完整乘法的模关系费用亦保留。例如若 $A-A^*=q_Ue_A$、$B-B^*=q_Ue_B$，二次 normal-form 相乘的费用为
$$
e_A B^*+A e_B+a_1b_1,
\tag{34}
$$
最后项来自 $U^2=q_U+\sigma U-\pi$。对应逆元的字面关系包括
$$
\begin{aligned}
1&=D_u(D_u/d_u)-4q_U/d_u,\\
1&=U(V_u/\pi)+q_U/\pi,\\
1&=V_u(U/\pi)+q_U/\pi,\\
1&=\theta(D_u/T)-4q_U/d_u .
\end{aligned}
\tag{35}
$$
这些费用都接入 (33)，而不因最终目标是 1 就丢掉两根间的厚度。

## 9. 从星值回到实际原十七标签

本次原回返保留三类费用。

第一，$\ell$ 的全部差商取实际 (6)–(9)，同时移动 D、d、F、M 和所有原值：
$$
R(\ell)-R(0)=\ell\,\Delta_\ell R.
\tag{36}
$$
这一步没有借 $\ell=0$ 后才取得的自由化模型当作原模型。

第二，保留整个 $\mathcal D$ 厚度。既刊三-minor 左逆逐字给出
$$
x_i=a_i\delta_\times+e_i,\qquad x_i\in\{\nu,w,r\},\quad e_i\in I.
$$
因此全部六个 odd 乘积的实际普通式是
$$
x_ix_j=a_ia_j\mathcal D/\kappa+
\delta_\times(a_ie_j+a_je_i)+e_ie_j .
\tag{37}
$$
若 q_G 参与，也保留
$$
q_G=(q_0\delta_\times+R_\eta+zR_k)/\kappa,
\tag{38}
$$
及其同样的平方、交叉费用。整个过程中 $T_1$ 的 $-2p\epsilon$ 项、$N(T_1)$ 与 mean 中的 $\kappa T_1^2$ 均保留。

第三，节点和 moment 的有限恢复逐项接原费用。完整定义的 $\epsilon_n,\epsilon_f,\epsilon_M,\epsilon_k$ 来自实际十五行；特别
$$
(3h-1)n_{\rm act}-2h^3,\qquad
(h-1)F+m-hz
\tag{39}
$$
均保持原比例和实际源。正确 P2 组合为
$$
C_0=\kappa\bar P_2/3+aP_0-\bar N_0,
\qquad
C_0=V\mathcal K-3mz^2\quad(\ell=0).
\tag{40}
$$
若 $v_{\rm act}=V/m^2$，则
$$
\epsilon_v=
\frac{C_0/m^3-v_{\rm act}\epsilon_k}{k_*}
=v_{\rm act}-v_*.
\tag{41}
$$
所以 (40) 的常数不能省略。

其余真实 moment 费用具体为
$$
\begin{gathered}
\delta s_2=-2\epsilon_v,\qquad
\delta s_3=2P_0/m^3-6\epsilon_v,\\
\epsilon_j=n_{\rm act}\delta s_2+\epsilon_n s_{2,*},\\
\epsilon_\sigma=
[n_{\rm act}\delta s_3+\epsilon_n s_{3,*}-s_1\delta s_2
-\epsilon_j\sigma_{\rm act}]/j_*,\\
\epsilon_\pi=
[s_1\delta s_3-\delta s_2(s_{2,\rm act}+s_{2,*})
-\epsilon_j\pi_{\rm act}]/j_* .
\end{gathered}
\tag{42}
$$
于是
$$
q_U(U_{\rm act})=\epsilon_\sigma U_{\rm act}-\epsilon_\pi,
\qquad U_{\rm act}=u/m.
\tag{43}
$$
星值分母的普通逆也带费用。例如
$$
1=D_u^*\frac m{u-v}-\epsilon_\sigma\frac m{u-v}.
\tag{44}
$$

最后 Y 恢复保留 actual $M_{\rm part}$ 和 $q_U\theta$：
$$
e_T=\frac{4R_{M,\rm part}-2\sigma_*q_Y-E_+}{h+1},
\qquad
\epsilon_Y=\frac{(2U-\sigma_*)e_T-4q_U\theta}{2d_{u,*}}.
\tag{45}
$$
对全部十五行及 actual M 使用同一有限差商
$$
R(x)-R(x^*)=(x-x^*)\Delta_xR.
\tag{46}
$$
逆节点保留两个实际操作数及父普通见证的同态像。于是每个星值原行都有
$$
\operatorname{RAW}_j^*=\sum_{\lambda=0}^{16}C_{j\lambda}G_\lambda,\qquad
(G_0,\ldots,G_{16})=(\text{原十五},\mathcal D,\ell).
\tag{47}
$$
旧普通证书自身的原 I 项沿固定源映射一并回填，不假定全 I 只由十五个低行生成。

实际阶段记录确认：

- 原十五、$\ell$、六个 odd 平方/乘积的返回在 5.526499456000003 s 完成，27 个绑定、17 标签。
- 全原参数与 nil 回返在 6.519889044999999 s 完成：375 个 inverse parents、10 个完整同态、6 个有限差商、66 个 ordinary 绑定。
- 这些记录均明确保留 $T_1$ 和 $\delta_\times^2$ 厚度。

## 10. m、kappa 权、忠实扩张和分母正清

本次归一不是裸设 $\kappa=1$。引入忠实自由二次扩张
$$
\rho^2=\kappa,\qquad \phi(\epsilon_{\rm old})=\rho\epsilon_{\rm new},
$$
并完整运输
$$
\tau_{\rm new}=\tau_{\rm old}\circ\phi^{-1},\quad
T_{j,\rm new}=\rho^j\phi(T_{j,\rm old})/m,\quad
\mathsf D_{\rm new}=\phi\mathsf D_{\rm old}\phi^{-1}/m .
\tag{48}
$$
A-j 的 P/N 权为 $\rho^j/m^3$，mean 权为 $\rho^j/m^2$；simple P/N 权为 $m^{-3}$，mean 权为 $m^{-2}$。全部 m、$\kappa$、原几何尺度逆均沿原已付证书，不产生新的曲率或位置自由度。

本次三条 odd bar 行字面为零，十二条 even 权只含整数 $\kappa$ 幂。最终实际根集合——目标、原目标、全部十七系数和全部十七原行——完成了拓扑检查：没有 faithful_scale:rho，也没有未下降的 frame 坐标。因此相对基 $1,\rho$ 的 $\rho$ 系数确实为零，常数坐标就是同一个实际有限 circuit；不是只写下“可以下降”的规则。

最后标量付款绑定在最后一次目标消去同态之后，覆盖新引入的 $1/U_R,1/U_Q,1/q_{\rm den},1/S$。父 witness、ordinary error 及全部原标签实际像均保留。

对实际系数和原行逐节点形成 NUM/DEN。若
$$
A_i=a_i/d_i,\qquad G_i=g_i/e_i,\qquad T=t_n/t_d,
$$
则先保完整普通式
$$
t_n\prod_i d_i
=\sum_i t_d a_i\prod_{j\ne i}d_j\,G_i,
\tag{49}
$$
再乘全部实际 $e_i$，得到原分子版本。所有正乘分母和实际父操作数都有有限表达式，不以 profile 或 hash 替代多项式恒等式。

该阶段在 8.730544289000001 s 返回：
17 个实际 RAW 标签、396 个 inverse operands、303218 条实际 fraction rules。高次合成以完整有限 DAG 保存，不冒称已经展开全部巨型乘子。

## 11. 从实际十七系数取得 ell 的普通逆

记 (27) 的七个实际系数为 $Z_i$。由 (33) 形成
$$
A_j^{\rm raw}=\sum_i Z_iD_iB_{ij},\qquad
A^{q_U}=-\sum_i Z_iD_iC_i.
\tag{50}
$$
令 $\mathbf C_j=(C_{j0},\ldots,C_{j16})$ 为 (47) 的实际向量，$\mathbf C_q$ 为 (43) 的实际向量。乘 (29) 的旧支持逆后，实际局部化十七系数向量是
$$
\mathbf A^{\rm loc}
=W_{\rm target}\left(
\sum_jA_j^{\rm raw}\mathbf C_j+A^{q_U}\mathbf C_q\right),
\tag{51}
$$
其中 $W_{\rm target}$ 是 (29) 的准确旧支持逆，含常数 $331776^{-1}$，及 $U_R^{-1},U_Q^{-1},q_{\rm den}^{-1},S^{-28}$ 的实际父见证。源码的 FINAL_RETURN.c 就是这个构造所得的十七个实际系数。

为说明“普通”而非只在扩大局部化中成立，取 (49) 的实际共同正分母 W。记
$$
W=\sum_{i=0}^{16}B_iG_i .
\tag{52}
$$
每个 W 的因子在原 $J_\ell$ 有固定普通付款。若 $1=sw+e$、$e\in J_\ell$，则任意正幂有
$$
1=s^Nw^N+
e\sum_{j=0}^{N-1}(sw)^{N-1-j}.
\tag{53}
$$
结合各因子的有限乘积，得到
$$
1=Ww_0+E,\qquad
E=E_I+E_{\mathcal D}\mathcal D+E_\ell\ell,\quad E_I\in I.
\tag{54}
$$
这里 E 的每个项都是原固定证书及完整实际同态给出的有限项，包括证书中涉及的原高 P/N 来源；不把 Jell 的条件单位当成一般 D0 单位。

将 (52) 代入 (54)，准确得到
$$
\begin{aligned}
L_\ell&=w_0B_{16}+E_\ell,\\
A_{\mathcal D}&=w_0B_{15}+E_{\mathcal D},\\
I_\ell&=w_0\sum_{i=0}^{14}B_iG_i+E_I.
\end{aligned}
\tag{55}
$$
这就是 (3) 的具体有限构造。它使用原十七标签中的第十七系数和全部旧逆费用，不需要重新提取或展开它的巨型系数。

在 $I+\mathcal D$ 中，(55) 直接给 $\ell L_\ell=1$。这里没有反 $\mathcal D$、$\delta_\times$、V、任何新字段因子或尚未付款的原位置头。原 $\mathcal D$ 的平方零厚度及全部 $\phi_j^{e_j}$ 已在构造中保留。

## 12. 完整 RAM 返回、hash 与结论边界

唯一运行在内存中保存了全部局部实际多项式恒等式、字段逆和 $\phi$ 余商、首一二次关系费用、原指数差幂、全积、全部十五/十七来源桥、逆元父见证及最终 NUM/DEN circuit。以有引用的容器表无损流式编码并 hash；stdout 只输出小回执。

最终完整 RAM 流的数据为：

| 项目 | 实际值 |
|---|---:|
| 表达式节点 | 901982 |
| 实际多项式叶 | 103446 |
| 共享对象 | 2414626 |
| 完整流字节 | 272422028 |
| 原标签数 | 17 |
| 字段数 / 全闭数 | 6 / 6 |
| 原指数和 | 27 |
| 完整字段列 / 扫描 | 14 / 14 |
| 目标幂 | 2 |
| 开放积 | 1 |

完整 RAM 流 SHA256 为
7eb5daf68ff8842876897adf0914a0683d07dac7d63c4113e425ddcff2b3251d。
FINAL 在相对 60.973519132999996 s 发出，随后进程正常退出；没有未返字段、未返原标签、未返 hash 尾或额外试目标。

此 hash 标识完整实际有限证书流；日志没有上传该 272 MB 流或巨型展开系数。证明依据是固定源码的全部具体操作数、实际局部恒等式与完整有限合成规则，最终计数和 hash 记录其实际完成，不能将 hash 单独当作数学证明。

因此，第 4242 次返回完成的是整个
$$
I+(\mathcal D,\ell)
$$
的普通排除，包括原恢复误差、全部原因子指数、两根和 nil 厚度、实际尺度与原分母。其新增一般 D0 后继正是 (4)。所有依赖 $J_\ell$ 的 Xi、低节点或更细高 N 子面在该条件面内已被本结论覆盖；它们的条件单位不随 $\ell$ 的付款迁移。后续研究应在整个 $\mathcal D=0$、$\ell$ 已付的真实原图继续，保留全部尚未使用的高 P/N、mean、固定 K 和位置约束。
