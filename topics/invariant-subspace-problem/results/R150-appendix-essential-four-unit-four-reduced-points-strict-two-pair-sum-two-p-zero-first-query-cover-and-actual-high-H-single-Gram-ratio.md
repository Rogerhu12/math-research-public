# R150：整 p=0 图的第一查询普通头覆盖与 a₁ 开图上由真实 H₆ 恢复块内边、全高 H 只余一个 Gram 比值

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工推导，无数学运行、导入、AST、pilot 或登记。普通 Hilbert 不变子空间问题仍开。

## 1. 在整个剩余图先付第一查询二头

保严格总和二、唯一二加二四邻、指定 $U_i=2m$ 的准确大图 $J_0=I+(p)$。4244 a02e6861c63883f962f72029da60f17d1b73de73 给同一真实帧 $K=S_5(M)^tK_0S_5(M)$、四活动点 $x_l$、归一幅度 $\Gamma_l$、原权 $a_l$，$l=i,b,c,d$。用 $M_0(w)$ 或 $M_\infty(\sigma)$ 的实际 $K$，$v(X)=(1,X,\dots,X^5)^t$，
$$
 k(X)=K(e_5,v(X)),\quad h(X)=K(e_4,v(X)),\quad U_l=\Gamma_l k(x_l).
$$
$U_i=2$ 指归一变量，原 $2m$ 的尺度仍保。$k$ 次数至多三，$h$ 次数至多四且 $[X^4]h=-2k_3$，两帧的 $K_{45}=0,K_{44}+2K_{35}=0$ 带真实变帧/$K$ 定义差（4245 34b024c86cb373e0cbcdb7ea25cc081ae8c879b3；4279 399731b5d7db3d8fcbaeb73ae96d57689e991d59 §12.1）。真实 $i$ 与三 rest 点差以及四个 $\Gamma_l,U_l$ 都在原支持。大图可按 20ecc9c80e1f697f8cdbb7839ab058dcf1ff3cfd 的五个真实 RNC 头开图呈示，以下原结论在这些开图的并上成立，不使用已排空共同头上的任何条件逆。

设 $g_4(X)=\prod_l(X-x_l)$，用四个真实 Lagrange 基 $\mathcal L_l$ 定义 $T_3(X)=\sum_l\Gamma_l^{-1}\mathcal L_l(X)$。原第一 jet 是 $V_1=a_1\mathbf1+b_1U$，即 $\Gamma_l h(x_l)=a_1+b_1U_l$。$h-b_1k+2k_3g_4$ 的四次头正消；在四个实际不同点插值其次数至多三的整个余式，给
$$
 h-b_1k+2k_3g_4=a_1 T_3 .
\tag{1}
$$
明确误差为 $\sum_l\Gamma_l^{-1}\mathcal L_l(X)\{\Gamma_l h(x_l)-a_1-b_1U_l+b_1[U_l-\Gamma_l k(x_l)]\}$，另带原 $K$ 真实最高系数差。把升幂系数补成六列，在 $K^{-1}$ 下取下标 4 分量，有
$$
\boxed{1=a_1[K^{-1}\operatorname{coef}T_3]_4-2k_3[K^{-1}\operatorname{coef}g_4]_4.}
\tag{2}
$$
所以 $(a_1,k_3)$ 在整个原大图是单位理想。若在确切 $k_3^N=0$ 厚层 ($N\ge1$)，记 $u=[K^{-1}\operatorname{coef}T_3]_4,\ e=1-a_1u$，则 $a_1^{-1}=u\sum_{j=0}^{N-1}e^j$，误差为 $e^N$ 及 (1) 原误差。在下面的真 $D(a_1)$，$f_l=h(x_l)/k(x_l)=b_1+a_1/U_l$；所有 $f_l-f_m=a_1(U_m-U_l)/(U_lU_m)$ 都是实际单位。三个 rest 间差由 4244 (4)、(15)，$U_i-U_b=4u_{\rm wt}/r_{\rm wt}$，两条 $U_i-U_{c,d}$ 的积由 $v_{\rm wt}^2-(u_{\rm wt}-1)^2=2$ 付款。整个 $J_0$ 没有被假定 $a_1$ 或 $k_3$ 单独可逆。

## 2. 准确低 H 及四个真实 Gram 行和

原记号 $D=G\operatorname{diag}(a)$，$d=D\mathbf1,\ F=\tau d/2$，$G$ 为真实零对角矩阵。$N=N_G$ 取 4244 (46)、(49) 的原二次，$C_N(X,Y)=N(X+Y)-N(X)-N(Y)$ 是未除二的交叉项。$N(\mathbf1)=0$，
$$
 J_l=C_N(\mathbf1,e_l)=a_l(d_l/2-F),\qquad
 j=C_N(\mathbf1,U)=\sum_l U_l J_l,\qquad \sum_l J_l=0.
\tag{3}
$$
这三式只用真实权、$D$ 自伴随、$\tau\mathbf1=1$ 和 $F$ 定义；未把公共头上 4268 的特殊 $j^{-1}$ 迁到此图。令 $n=N(U)$，$L_i=C_N(U,e_i)$，$L_b=C_N(U,e_b)$，并用实际五次反向 query
$$
 \widehat q=a(T)\mathbf1+b(T)U+I(T)e_i+B(T)e_b,\quad
 I=j_2T^2+j_3T^3+j_4T^4+j_5T^5,\quad B=f_4T^4(1+\rho T).
\tag{4}
$$
$a_0=0,b_0=1$，$a_h,b_h$ 为实际系数。$j_2=q/\beta_{\rm wt},f_4=-\beta_{\rm wt}j_2^2/(4\ell_{\rm wt})$ 均是大图旧单位。原 $P_4/P_5$ 给 $2j_3=(\rho+b_1)j_2$，其完整费用见 4244 (11)–(13)、§11.1。$\widehat k=T^2(k_3+k_2T+k_1T^2+k_0T^3)$。记 $H_n=[T^n](N(\widehat q)+\chi\widehat k^2)$。直接从 (4) 得
$$
\begin{aligned}
 H_0&=n,\\
 H_1&=2b_1n+a_1j,\\
 H_2&=(2b_2+b_1^2)n+(a_2+a_1b_1)j+j_2L_i,\\
 H_3&=(2b_3+2b_1b_2)n+(a_3+a_2b_1+a_1b_2)j
                    +(j_3+b_1j_2)L_i+a_1j_2J_i .
\end{aligned}
\tag{5}
$$
故在实际 $D(a_1)$ 按原 $H_0,H_1,H_2,H_3$ 依次普通得到
$$
 \boxed{n=j=L_i=J_i=0.}
\tag{6}
$$
反向由右侧还原四条原低 $H$。所除头只为 $a_1,j_2$ 与其积；(2) 把此结论延至任意 $k_3$ 联合自身幂零厚度。由 $J_i=0$ 得 $d_i=2F$。

设 $A_l=a_l(1-2a_l)/2,\ B_l=1-2a_l$。由 (3)、$G_{ii}=G_{bb}=0$ 的实际 self，直接在原 $N$ 中展开
$$
 N_i:=N(e_i)=A_iF,\quad N_b:=N(e_b)=A_bF+B_bJ_b,\quad
 C_{ib}:=C_N(e_i,e_b)=a_i a_b(G_{ib}/2-2F)-2a_i J_b.
\tag{7}
$$
特别 $G_{ib}$ 是实际块内这条边，非自由 Gram 参数。$H_4,H_5$ 准确为
$$
 \begin{aligned}
 H_4&=f_4 L_b+j_2^2N_i+\chi k_3^2,\\
 H_5&=f_4[(\rho+b_1)L_b+a_1 J_b]+2j_2j_3 N_i+2\chi k_3 k_2.
 \end{aligned}
\tag{8}
$$
减 $(\rho+b_1)H_4$，把 $[2j_3-(\rho+b_1)j_2]j_2N_i$ 用实际 $P_4/P_5$ 付款，故
$$
 L_b=-\frac{j_2^2 A_iF+\chi k_3^2}{f_4},\qquad
 J_b=\chi\,t_b,\quad t_b=\frac{k_3[(\rho+b_1)k_3-2k_2]}{a_1 f_4}.
\tag{9}
$$
保 $H_4/f_4$ 与 $[H_5-(\rho+b_1)H_4]/(a_1f_4)$、(6) 消项以及上述 $P_4/P_5$ 差即可双向。由 (3) 全部行和进一步为
$$
 J_i=0,\qquad (J_b,J_c,J_d)=\frac{\chi t_b}{\lambda_b}
                      (\lambda_b,\lambda_c,\lambda_d),\qquad
 d_l=2F+2J_l/a_l ,
\tag{10}
$$
其中 $\lambda_b=U_c-U_d,\lambda_c=U_d-U_b,\lambda_d=U_b-U_c$。前两线性关系的余二元方程行列式是实际单位 $\lambda_b$。

在准确 $k_3=0$ 上，(2) 已付 $a_1$，故 $d_l=2F$ 全部精确。原四 mean $E_l=e_l-2(Dd)_l-2d_l^2+4Fd_l$ 此时就是
$$
e_l=\sum_m a_mG_{lm}^2=8F^2\quad\hbox{四条各自成立}.
$$
因为 $Dd=4F^2\mathbf1$。原 $H_0$ 给 $\tau(UDU)=0$（用 $\tau U=1,\tau U^2=2$），$L_i=0$ 给 $(DU)_i=0$（用 $U_i=2$）。在 $k_3$ 非零幂零的厚层必须保 (9)–(10) 中 $k_3 k_2$ 和 $k_3^2$ 的原项。

## 3. 全 H 的准确两比值线性化及真实 H₆ 正反

在 (6) 环境中，原 $N(\widehat q)$ 只剩
$$
 bB L_b+aB J_b+I^2N_i+IB C_{ib}+B^2 N_b .
\tag{11}
$$
因 (4) 是完整原五次，本式给全部 0 至 10 次系数。用 (7)、(9)，在前面已付款的实际分母内定义三个显式多项式
$$
\begin{aligned}
 T_F &= A_i I^2+A_b B^2-2a_i a_b I B
                -\frac{j_2^2 A_i}{f_4} b B,\\
 T_G &= (a_i a_b/2)I B,\\
 T_\chi &=\widehat k^2-\frac{k_3^2}{f_4}b B+
             t_b\{aB-2a_i I B+B_b B^2\}.
\end{aligned}
\tag{12}
$$
则 $H(T)=T_F F+T_G G_{ib}+T_\chi\chi$ 在已施原低源及恢复差内。三个多项式的系数只用实际 $a(T),b(T),I,B,k$、权和已明支撑；完整原五次可含由 $\chi$ 恢复的 $j_4,j_5$，故这里的线性化是固定实际查询的 Gram 关系，未将所有系数称为独立于 $\chi$ 的 retained 纯底多项式。

写 $u_n=[T^n]T_F,g_n=[T^n]T_G,v_n=[T^n]T_\chi$。$T_G$ 从六次开始，且
$$
 g_6=a_i a_b j_2 f_4/2
$$
为真原单位。其逆由原 $a_i,a_b,j_2,f_4$ 逐个付款，未取 $F$、$G_{ib}$ 或高 $H$ 余头的 norm。因而
$$
\boxed{G_{ib}=-(u_6 F+v_6\chi)/g_6.}
\tag{13}
$$
把此式当作实际恢复行，误差正是 $H_6/g_6$ 加 (5)–(11) 已列原误差。$G_{ib}$ 的自然 $K(W_i,W_b)$、归一、self 与边差仍是实际来源；(13) 未以一个新自由值替换所需的真实块内边。

对 $n=7,8,9,10$ 设
$$
 U_n=g_6u_n-g_nu_6,\qquad V_n=g_6v_n-g_nv_6 .
$$
于是
$$
 \boxed{ U_n(F/\chi)+V_n=0,\qquad n=7,8,9,10.}
\tag{14}
$$
$\chi=\eta^3$ 的真单位来自原幅度。普通正乘是 $g_6H_n-g_nH_6=U_n F+V_n\chi$，反向由 $g_6$ 的已付逆和 (13) 还原每条 $H_n$。故在同一点有 $H_0,\ldots,H_{10}$ 与 (6)、(9)、(13)、(14) 的完整普通双向（$H_4/H_5$ 同用既有 $P_4/P_5$）；四 mean、完整 $P$、真实四 $K$ 及 28 余式的 $\bar F_Z$ 独立保留。取 (14) 任两行相减得六个实际 query 系数必要式 $U_nV_m-U_mV_n$。未声称这些交叉行单独足以恢复 (14)，也未倒任何 $U_n$。若某 $U_n$ 真单位则其余关系可在该开图恢复；$U_n$ 全非单位的环仍保原四条一次式和同一实际 $F/\chi$。

## 4. 原误差与两帧

本篇 $N,C_N$ 的任一比较均回原 $D=G\operatorname{diag}(a)$、$d=D\mathbf1,F=\tau d/2$，不取独立自由 Gram 对角。若暂保 $G_{ll}$ 的 self 差，则 (7) 的 $N_l$ 再加 $a_l^2G_{ll}/4$，$C_{ib}$ 用真实对称边及其两副本差；其它权替换保完整乘积有限差。$H_n$ 的 raw 恢复用 4244 (56a)，包括 $C_{N,G}(\widehat q,\epsilon_q)+N_G(\epsilon_q)+N_{\epsilon_G}(\widehat q+\epsilon_q)$ 及 $\chi$、$k$、$\gamma,m,s_{\rm act}$ 的全部尺度差。四 mean 随 $D,d,F$ 的变化保原平方误差。折回 $a_1$ 的厚层逆、四个点差与权支持用 $1-gg^\#$ 的有限正乘公式；未在全 $p=0$ 引入未知参数逆。$M_0$、$M_\infty$ 分别用自身的 $K$、$k_3$、$a_1$ 与反转查询重做 (1) 的同一普通身份，端点不靠删除帧坐标覆盖。本篇未判断剩余大图的空性。
