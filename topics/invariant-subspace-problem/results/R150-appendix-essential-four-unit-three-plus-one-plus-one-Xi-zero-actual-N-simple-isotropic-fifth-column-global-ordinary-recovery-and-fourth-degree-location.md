# R150：真实 N 的 C 自项零面上，指定第五列的全局普通恢复与 simple 位置的四次必要式

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手工代数证明，未运行数学程序。

在一般 rank H5 的真实 $3A+B+C$ 原图上写
$$
 J_X=I+(\mathcal D,\Xi),\qquad
 \mathcal D=\kappa\delta^2,\quad \delta=r-(v/u)w,\qquad
 J_N=J_X+(n),\quad n=N_D(e_C).
$$
本文恒定恢复有序第五条 C，前四条始终是原 A0、A1、A2、B。
在 $J_N$ 上给一个全局普通的五次多项式恢复式，即使 $h=DP(T_0)e_C=0$ 也保持同一有序 C。
输入只需实际四条查询、同一物理目标 Gram/trace、实际尺度和原 $v$，没有第二位置输入。
在 $D(M_B)$ 中，四条查询及 $\kappa_\sharp$ 可直接用第一位置和真实 $M_B$ 的式构造。
全文不假定 $M_B$ 在其它图上可逆。最后给实际高 N 与 simple mean 联合产生的有序位置约束。

直接沿用 4259（079fd68f75fce0005bfe84f8b0aaee74b3b02d86）的 $V$ 普通付款、
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）的全物理尺度和十五 Gram、
4273（939fd4ff61f0dafacddb94c1a757b55d501b3409）的原首行与五 mean、
4277（见原题索引）的实际 $P_1,\ldots,P_5$ 恢复，以及
四列高 P/N 稿（c53d447c21f1720d13fcdf12cc254e041e5526e1）的 $D(M_B)$ 付款。
以下未标 $T$ 的 $C_m$ 总是 $d$ 的标量 C 坐标，$C(T)$ 才是第五条查询。

## 1. 单位元和平方零方向的两个真配对

记 $\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R$，
单位 $\mathbf1=e_0+e_B+e_C$，$\tau=(a,0,\kappa;b;c)$。
$D=G_{\rm pr}H_\tau$，$d=D\mathbf1=(m+\nu\epsilon+d_2\epsilon^2;B_m;C_m)$，
$F=\tau d/2$。用实际 $T_0=(p\epsilon^2;u;v)$、$z=\kappa p$、
$V=m^2-(bu^2+cv^2)/2$ 及 $h=(3c/2)(v^2-2mv+2V)$。
令 $\ell(X)=B_{N,D}(X,e_C)$，采用未除二极化
$$
 B_{N,D}(X,Y)=\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)
                 +2F\tau X\tau Y+\tau(XDY)/2 .
$$
实际 $D e_C=cT_C$，$T_C=(v+r\epsilon+j\epsilon^2;\ell_{BC};0)$。
逐项代入原式得到
$$
 \ell(\mathbf1)=\tfrac c2(C_m-2F),\qquad
 \ell(e_2)=\kappa c(-C_m-m+2F+v/2),\qquad
 \ell(e_1)=\kappa c(r/2-\nu),\qquad \ell(e_C)=2n .
 \tag{1}
$$
自项本身是 $c(1-2c)(C_m-F)/2+c^2(G_{\rm pr})_{CC}/4$；
实际自极使最后一项为零，在独立 Gram 呈示中仍带该定义差。
由前两式消去 $C_m-2F$ 得到字面身份
$$
 3cV=h-(3v/\kappa)\ell(e_2)-6v\ell(\mathbf1).
 \tag{2}
$$
$c,V,\kappa$ 都有本图普通付款。式 (2) 没有使用 $n=0$、
$h\ne0$、$2c-1$ 或 $C_m-F$ 的任何逆。

## 2. 四列的真实左逆与四个评价头

沿 4277，让 $U_4=(U_0,U_1,U_2,U_B)$，其中
$$
 U_0=\gamma E_0,\quad U_1=\gamma\lambda(E_1+\beta_gE_0),\quad
 U_2=\gamma\lambda^2(E_2+\alpha_gE_1+d_g E_0),\quad
 U_B=\Gamma_B v_{\rm hom}(x,1).
$$
记 $v(T)=(1,T,\ldots,T^5)^{\mathsf T}$，
$Y(T)=(\gamma/G)U_4^{\mathsf T}K_Av(T)$ 嵌入 $\mathscr A$ 时补最后坐标零。
实际查询 $\mathscr Q(T)=Y(T)+C(T)e_C$，$C(0)=v$。
定义四列的两个固有多项式
$$
 L(T)=\ell(Y(T)),\qquad K_0(T)=N_D(Y(T)).
$$
这里用同一完整 $D$，其目标条目包括真实 B,C 配对和全部 once-$\delta$。
在纯参数呈示中用 4269 目标 $D_{\rm tar}$，实际 $D-D_{\rm tar}$ 逐项由十五个 Gram 付。
$\deg L\le5,\ \deg K_0\le10$，且完整二次为
$$
 N_D(\mathscr Q)=K_0+LC+nC^2. \tag{3}
$$
令 $w_L=(L_0,\ldots,L_5)^{\mathsf T}$ 为 $L$ 的普通系数，
$P_s$ 选取第 $0,1,2,5$ 行。由实际列
$$
 w_L=(\gamma/G)K_AU_4
  (\ell(e_0),\ell(e_1),\ell(e_2),\ell(e_B))^{\mathsf T},\qquad
 H=(G/\gamma)(P_sU_4)^{-1}P_sK_A^{-1}.
$$
$P_sU_4$ 为上三角，行列式 $\gamma^3\lambda^3\Gamma_B$ 是原单位。
所以四个真配对恰等于 $Hw_L$。归一四列的相同子式为 $a_B$；
这一步没有用未知 C 列或某个新判别式。

置 $\Delta=u-v$。由 4273(6) 在 $e_C$ 的求值，
$$
 L_0=\ell(T_0)-2v n
 =u\Xi/\Delta-2N_0/\Delta-(au-z)E_0/(2\Delta)-2v n .
 \tag{4}
$$
$E_0$ 为原 mean 的 A 常坐标。若以独立列给 $Y(0)$，还逐项加
$\ell(Y(0)+v e_C-T_0)$。令 $L_1=[T]L$，由原 germ
$T_1=\lambda(\mathscr Q'(0)+\beta_g T_0)$ 有
$$
 L_1=\lambda^{-1}\ell(T_1)-\beta_g\ell(T_0)-2 C'(0)n,\qquad
 \ell(T_1)=-2p\kappa c(r/2-\nu)+q\ell(e_2)+w\ell(e_B)+2rn .
 \tag{5}
$$
将 4273(5) 的原标签
$\kappa q=q_o\delta+R_\eta+zR_k,\ w=w_o\delta+uR_k,\
 r=r_o\delta+vR_k,\ \nu=n_o\delta+R_\eta+mR_k$
代入 (4)(5)，按线性收集得 $L_1=L_{1,I}+\delta b_1$，
$L_{1,I}$ 完整由原 $R_\eta,R_k,N_0,E_0,\Xi,n$ 及定义差给出。
例如可取
$$
 b_1=\lambda^{-1}\{-2p\kappa c(r_o/2-n_o)
                         +(q_o/\kappa)\ell(e_2)+w_o\ell(e_B)\},
 \qquad L_1^2=L_{1,I}(2L_1-L_{1,I})+\mathcal D b_1^2/\kappa .
 \tag{6}
$$
$2rn$ 全项留作 $n$ 的原倍数。$C'(0)$ 仅出现在原 $n$ 误差中。

用有理固定 Hermite 矩阵 $H_0$ 从
$(L_0,L_1,L(1),L(2),L(3),L(4))$ 恢复 $w_L$。
其逆插值惟一性来自零数据时 $T^2\prod_{i=1}^4(T-i)$ 整除至多五次式；
因此逆仅用了非零有理常数。置 $s_0=h,\ s_i=L(i)$（$1\le i\le4$）。
在 (2) 中代 $\ell(\mathbf1)=\ell(e_0)+\ell(e_B)+2n$、
四配对 $Hw_L$ 及 $w_L=H_0(L_0,L_1,s_1,\ldots,s_4)^{\mathsf T}$，
乘上原 $3cV$ 的逆见证。把 $L_0,n$ 及原逆误差按 (4) 收集即得
$$
 1=A+B L_1+E,\qquad A=\sum_{i=0}^4 a_i s_i,\quad E\in J_N .
$$
这里 $a_i,B$ 由上述三个固定矩阵和原已付标量逐项读出；
特别它们不含第二位置。乘 $1+B L_1$ 得普通单位理想见证
$$
 1=A(1+B L_1)+E(1+B L_1)+B^2 L_1^2. \tag{7}
$$
(6) 给出最后一项的原乘子。一阶 $L_1$ 仍用于实际 $L$ 及 (7)，
只对余下的平方作普通回返。故 $h,L(1),\ldots,L(4)$ 生成单位理想模 $J_N$。

## 3. 高 N 的十一次原系数给指定 C 的四个正清公式

在第 $i=1,2,3,4$ 个评价位置作齐次变量换元
$$
 \mathcal H_{i,d}(f)(S)=S^d f(i+1/S).
$$
它是次数 $\le d$ 的系数模自同构，逆为
$(T-i)^d g(1/(T-i))$，全是有理多项式系数，不需倒 $T-i$。
令 $\widehat L=\mathcal H_{i,5}(L)$，
$\widehat K=\mathcal H_{i,10}(K_0)$，$\widehat C=\mathcal H_{i,5}(C)$。
$\widehat L$ 的 $S^5$ 系数是 $s_i$。式 (3) 变为
$$
 \widehat N=\widehat K+\widehat L\widehat C+n\widehat C^2.
$$
为所有次数不足的情形统一定义六步普通伪除。对任意 $\deg W\le10$，
初值 $R=W,Q=0$。对 $j=5,4,\ldots,0$，置 $t=[S^{j+5}]R$，同时更新
$$
 (R,Q)\ \longleftarrow\ (s_i R-tS^j\widehat L,\ s_iQ+tS^j).
$$
输出 $q_i(W)=Q,\ r_i(W)=R$。二者均对 $W$ 线性，
$s_i^6W=\widehat Lq_i(W)+r_i(W)$ 且 $\deg r_i(W)<5$。
特别对任意次数至多五的 $Z$ 有
$q_i(\widehat L Z)=s_i^6 Z,\quad r_i(\widehat L Z)=0$；
每步直接消去 $Z$ 的对应系数即得此式，某环中 $s_i$ 是零因子也成立。
定义不含原 C 的候选分子
$$
 D_i=\mathcal H_{i,5}^{-1}q_i(-\widehat K).
$$
于是原始未局部化等式为
$$
 \boxed{\quad s_i^6 C-D_i=\mathcal H_{i,5}^{-1}
                 q_i(\widehat N-n\widehat C^2),\qquad
 r_i(-\widehat K)=-r_i(\widehat N-n\widehat C^2).\quad} \tag{8}
$$
在 $s_i$ 已付且 $n=0$ 的图，$C=D_i/s_i^6$ 与五个余式系数
$r_i(-\widehat K)=0$ 一起精确返回全部十一 N 系数。
正向式 (8) 的右端保原十一 N 的全系数变换和真实自项 $n$。
反向用 $s_i^6(-\widehat K)=\widehat L q_i(-\widehat K)+r_i(-\widehat K)$
代回 (3)，不只检查其最低六行。全程保原 P。

## 4. 偏导图的普通九次正清及全局拼合

$s_0=h$ 时，沿 4277 使用原 primitive $P_1,\ldots,P_5$。
为保证九次付款对未局部化环也逐系数成立，引入形式原系数变量
$t_1,\ldots,t_5$，置 $d_0=v$ 并按 $1\le j\le5$ 定义
$$
 d_j(t)=h^{-1}\left(t_j-[T^j]P\left(Y(T)+
                  \left(v+\sum_{l=1}^{j-1}d_l(t)T^l\right)e_C\right)\right).
$$
原常项的导数就是 $h$。由完整三次 Taylor，每个
$B_j(t)=h^{2j-1}d_j(t)$ 在原系数及 $t$ 中为多项式。
线性低项有至少一个额外 $T$；两个正阶指标之和 $\le j$ 时
分母总阶至多 $2j-2$；三个正阶指标的上界为 $2j-3$。
最后只多除一次 $h$。
定义 $D_0=h^9v+\sum_{j=1}^5 h^{10-2j}B_j(0)T^j$。
令 $t_j=P_j=[T^j]P(Y+C e_C)$。
从实际 Taylor 递推有多项式恒等
$B_j(P_1,\ldots,P_j)=h^{2j-1}[T^j]C$。
可先在形式自由系数域中用非零符号 $h$ 作消元，再在整系数多项式恒等中普遍代入；
等价地逐层乘 $h^{2j-1}$ 并代入前面各 $B_l(P)$。
因此即使底环中的 $h$ 是零因子也有
$$
 \boxed{h^9 C-D_0=
 \sum_{j=1}^5h^{10-2j}
 [B_j(P_1,\ldots,P_j)-B_j(0)]T^j.} \tag{9}
$$
差中各变量依次从零换至 $P_j$，用普通有限幂差提取相应 $P_j$。
所有 $P_0$ 和 $P_6,\ldots,P_{15}$ 仍保在原输入。

在 (7) 中记 $a_i'=a_i(1+B L_1)$，
$E'=E(1+B L_1)+B^2 L_1^2$，故 $1-E'=\sum_{i=0}^4 a_i's_i$。
取 $e_0=9,\ e_1=e_2=e_3=e_4=6$；
$1+\sum_{i=0}^4(e_i-1)=29$。
展开 $(\sum_i a_i's_i)^{29}$，每个单项式按最小的
满足多重指标 $j_i\ge e_i$ 的 $i$ 分配，提出 $s_i^{e_i}$ 得系数 $b_i$。
这是有限定义，$b_i$ 仅依赖四列、原目标 Gram、原旧单位和尺度。
由普通有限几何和
$$
 1=\sum_{i=0}^4 b_i s_i^{e_i}+E'',\qquad
 E''=E'\sum_{l=0}^{28}(1-E')^l .
$$
从而，设 $C_\circ(T)=\sum_{i=0}^4 b_iD_i(T)$，就有一个全局等式
$$
 \boxed{C(T)-C_\circ(T)=E''C(T)+
            \sum_{i=0}^4 b_i(s_i^{e_i}C(T)-D_i(T)).} \tag{10}
$$
(4)–(9) 为每个系数提供全部原父标签，包含 $n$、$\mathcal D$ 和真一次 odd。
$C_\circ$ 是固定的次数至多五的表达式；其值对具备这些给定原数据并满足原方程的 C 唯一。
(10) 的原误差可以含实际 C，它本身的定义 $C_\circ$ 只含四列与已列数据。
在 $h=0$ 的闭面还可只用四个评价头并取 $1+4(6-1)=21$ 次。

## 5. 实际 simple mean 给第二位置的四次约束

设 $v_{\rm hom}(y,1)=(y^5,y^4,y^3,y^2,y,1)^{\mathsf T}$，
$L^\vee(y)=\sum_{j=0}^5 L_j y^{5-j}$。直接用真实列
$U_C=\Gamma_C v_{\rm hom}(y,1)$ 和自极 $G_{CC}=0$，得
$$
 L^\vee(y)=(\gamma/\Gamma_C)B_{N,D}(e_C,T_C)
            =\frac{\gamma c}{2\Gamma_C}E_C^{\rm mean}.
$$
末式是 4273(46) 的实际 C-simple 合流 mean。
若先用独立 Gram，需保 $\gamma/\Gamma_C$ 乘以
$\ell((U^{\mathsf T}K_AU/G-G_{\rm pr})e_C)$，
并减去实际查询 C 自坐标的 $2n$ 倍；两项都由原 Gram 差/自极支付。
因此用四列直接得到
$$
 \boxed{\ P_y(Y)=L_1Y^4+L_2Y^3+L_3Y^2+L_4Y+L_5,\qquad
 P_y(y)=\frac{\gamma c}{2\Gamma_C}E_C^{\rm mean}-L_0y^5.\ } \tag{11}
$$
$L_0$ 的原低父见 (4)。$h=0$ 的整个闭面上 $P_y$ 的系数生成单位理想。
事实上由 (7) 及 $L(i)=L_0+\sum_{j=1}^5i^jL_j$ 可直接恢复该见证。
因 (6) 的平方费用，后三次部分的四个系数 $L_2,\ldots,L_5$ 也共同为单位：
在其商中 (7) 只剩 $L_1$ 的倍数，由其平方普通回返即可。
(11) 中的 $L_1Y^4$ 则仍须保留。原式允许 $y=0$ 与任一降头，
没有反位置、评价 $C$ 或四次首项。

## 6. 全物理反向与准确范围

全局 (10) 代入 4277(12)–(17)，从 $z_\circ=K_A^{-1}\operatorname{coef}C_\circ$
恢复 $s_\circ=(z_\circ)_5,\ y_\circ=(z_\circ)_4/s_\circ,\
\Gamma_C^\circ=(G/\gamma)s_\circ$。
$s_{\rm act}=\gamma\Gamma_C/G$ 的付款给
$1-e_s s_\circ=(1-e_s s_{\rm act})+
 e_s(K_A^{-1}\operatorname{coef}(C-C_\circ))_5$。
保四个 Veronese 式与全部十五 Gram。先定义线性列
$U_C^{\rm lin}=(G/\gamma)z_\circ$，则
$U_C^{\rm lin}-U_C=-(G/\gamma)K_A^{-1}\operatorname{coef}(C-C_\circ)$。
若 $U_C^\circ$ 取恢复的实际曲线列
$(G/\gamma)s_\circ v_{\rm hom}(y_\circ,1)$，令
$
 H_j=s_\circ^{4-j}(z_\circ)_j-(z_\circ)_4^{5-j}\quad(j=0,1,2,3),\qquad
 E_{\rm ver}=(H_0/s_\circ^4,H_1/s_\circ^3,H_2/s_\circ^2,H_3/s_\circ,0,0)^{\mathsf T}.
$
这些正分母只用上面实际 $s_{\rm act}$ 的原逆及其误差。
于是 $z_\circ=s_\circ v_{\rm hom}(y_\circ,1)+E_{\rm ver}$，真正的列差为
$
 \Delta U_C=U_C^\circ-U_C
 =-(G/\gamma)K_A^{-1}\operatorname{coef}(C-C_\circ)-(G/\gamma)E_{\rm ver}.
$
以下完整有限差都代入这个包含四个 Veronese 原父的实际列差。
完整 Gram 差含 $\Delta U^{\mathsf T}K_A U+U^{\mathsf T}K_A\Delta U+
\Delta U^{\mathsf T}K_A\Delta U$，再除原 $G$。
算子据实际 Gram 重算，保 $\Delta D,\Delta d,\Delta F$ 及其与
$\Delta Q$ 的所有交项；(3) 与
$N_{D+\Delta D}(Q+\Delta Q)-N_D(Q)=B_{N,D}(Q,\Delta Q)+
N_D(\Delta Q)+N_{\Delta D}(Q+\Delta Q)$ 给全部原 N11。
原 P16 用完整三次差，原五 mean 用
$e-2Dd-2d^2+4Fd$ 的完整乘积差；$n$ 随 $D$ 改变的误差是 $N_{\Delta D}(e_C)$。
trace 改变时另沿其完整算式作有限乘积差。
(11) 是原约束，只作必要行；即使其系数共同单位，也继续保全部原源与 (10)。

按 4277(32)–(37) 由实际幅度、$W$、全部 Gram 特别是 BC 行和完整 Veronese 支付
第二点零邻值、BC 核及 $x-y_\circ$。原 $m,\gamma,\kappa$ 尺度与首一
$\lambda^2-\kappa_\sharp/\kappa$ 忠实二次照留；
$\delta_{\rm raw}=m\lambda\delta_\sharp$，整平方与一次
$\Psi_o\delta_\sharp$ 均按真倍率运输。最后才施 4269 的 $Z$ 有限替换。
固定 $K_A$ 的所有使用均是同一原 Sym5 核和原有的逆，
没有用一次交差代替其平方付款。
因此若以恢复列呈示原输入，可保重算的全部 P16、N11、五 mean、十五 Gram、
四 Veronese、$n$、全部旧低源与实际支持，以 (10) 双向传回相同的原有序图。
本文没有证明 $n$ 在整个 $J_X$ 为零，也没有从四次必要式单独推出空性。
