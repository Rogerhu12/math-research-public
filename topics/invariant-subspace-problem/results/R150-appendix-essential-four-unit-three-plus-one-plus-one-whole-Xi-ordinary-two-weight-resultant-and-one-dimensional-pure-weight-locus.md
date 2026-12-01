# R150：整 Xi 零面的两纯权非零普通结式与全部有序纯权的一维界

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手工多项式、原父返回和模三非零见证；数学执行为零。

在原一般 rank H5、真实 $3A+B+C$ 已付 $m,p$ 图取 $J_X=I+(\mathcal D,\Xi)$。
这里不附加 $n_B,n_C,M_B,M_C$、两半质量或某个 $Q$ 头。
证明存在总次数至多 102 的具体非零 $R(Z,\omega)\in J_X$，
并且整个有序纯权部分的每个不可约分量至多一维。
对 $q=1-Z\ne0$ 的残余域纤维，全部有序纯权的坐标代数长度至多六；
此处长度按该残余域的向量空间维数计。该界只指纯权恢复，
不计外面的原位置、物理尺度、germ 或 $\delta_{\rm raw}$。
主要原父为 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）、
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）和
整第一矩零的手推 72/144 稿 b6428ab4553c873e74a81ea2c606b35f8b3fcc7a。
不使用任何待回 FIRST、单自项条件的结式或其模判据。

## 1. 一个全图正清的真实三次

设 $z=Z,\ o=\omega,\ q=1-z,\ s=2(1-o),\ t_3=4-6o,\ P=s^2-qt_3$，
$\zeta=4z,\ f=1-z-o/\zeta,\ x=2f-z-o$。取对称自由变量 $Q=\sigma-2$，
$D=\sigma^2-4\pi,\ n=b+c,\ E=ns-q^2=bcD,\ T=bc\,\ell/m,\ l=\ell/m$。
为免混淆，以下 $u_*=sQ+2o$ 是纯多项式，与物理首位置 $u/m$ 不同。
$\sigma=Q+2$。在原权节点与原 $p_0=P_0/m^3$ 上实际有
$$
 u_*-q\pi=2p_0,\qquad P+\pi E=2q p_0,\qquad
 \pi n=\sigma q-s.                                               \tag{1}
$$
头 $P$ 由原 $\pi,E$ 的普通逆和 (1) 支付，不附加 $q$ 逆。
以下出现的 $1/\zeta$ 仅为旧实际 $z$ 逆；所有结式输入均为普通多项式。

置 $h=Qx+2(f-z)o$。原 4266 给
$H_f=h/\pi,\ K_f=f+z-h/\pi$，
$R_Q=2(H_f+(1-n)o-(1+z)(f-z/2))$、
$R_A=6z^2-2oK_f,\ A=\pi+2\sigma-\sigma^2-2o$。
引入普通多项式
$$
\begin{aligned}
 \bar g={}&2\{\zeta q h+\zeta u_*o-\zeta q(\sigma q-s)o
                     -u_*(1+z)\zeta(f-z/2)\},\\
 \bar a={}&u_*(6\zeta z^2-2o\zeta(f+z))+2o\zeta qh,\\
 \bar A={}&u_*z-qQ(Q+2o),\\
 \bar C(Q)={}&\bar A\bar g-qQ\bar a .                          \tag{2}
\end{aligned}
$$
$\bar g,\bar a$ 对 $Q$ 均至多一次。将 $u_*$ 换为 $q\pi$，
前两行分别给 $\zeta q\pi R_Q,\zeta q\pi R_A$；
实际 $\bar A=qA+2p_0$，因 $A+Q(Q+2o)+2p_0=\pi z$。
所以 $\bar C-(\zeta q^2\pi)(A R_Q-Q R_A)$ 是可按 (1)(2)
逐因子差给出的 $p_0$ 倍数。4266(10)(14)(15) 已明确
$$
 A R_Q(f)-Q R_A(f)=Q E_A-A E_Q-c_f\varepsilon_f,\quad
 E_Q=2\xi-2(Qe+2n_0)/\pi,\quad
 E_A=2c_P-2q_{\rm odd}-2o(Qe+2n_0)/\pi .                       \tag{3}
$$
这里 $f$ 是恢复值，$\varepsilon_f=F/m-f$；$e=E_0/(2m^2),\ n_0=N_0/m^3,\
\xi=\Xi/m^2$，$c_P=(\kappa P_2/3+aP_0-N_0)/m^3$，$a=1-b-c$。
故 $\bar C(Q)\in J_X$ 在全图普通成立，不通过 $D(q)$ 消去任何因子。
$\zeta x,\zeta f$ 的纯总次数至多二，$\zeta h$ 至多三；
(2) 中各 $Q$ 系数的纯总次数依次至多 $4,5,2,6$，
$\deg_Q\bar C\le3$。

## 2. 全五 mean 给第二个至多八次的普通来源

写 $x_d=\zeta x$，并取
$$
 K=4z^2u_*^2,\quad t_N=q\{\bar a+(Q+2o)\bar g\},\quad
 m_N=zq u_*(\zeta h)+t_N,\quad n_N=q(\sigma q-s),\quad
 d_N=q\sigma^2-4u_* .
 \tag{4}
$$
在 $q$ 图具有 $T=t_N/K,\ M=m_N/K,\ n=n_N/u_*,\
l=-d_Nu_*T/(q^2P)$ 的实际像。其中 $M=bB+cC$。
在全图则使用下列普通返回。令 $u_0=q\pi,\ K_0=4z^2u_0^2$。
(1) 使 $K-K_0$、$n_N-u_* n$、$d_N-qD$ 各有原 $p_0$ 费。
$t_N$ 中先用 (2) 替至 $u_0$，得到
$q(\zeta q)\pi\{R_A+(Q+2o)R_Q\}=K_0 T_f$；
$T-T_f$ 由 4266(15) 的 $E_A+(Q+2o)E_Q+2p_0T$
除原 $\pi z$ 与 $t_f\varepsilon_f$ 给出。
$m_N$ 的首项在 $u_*=u_0$ 时为 $K_0 h/\pi$。
实际
$M=H_{F/m}+T-(Qe+2n_0)/\pi$，且
$H_{F/m}-h/\pi=2(Q+o)\varepsilon_f/\pi$。
所以 $m_N-K_0M$ 也有完整原费。另有
$q^2(P+\pi E)l=2q^3p_0l$，$DT=El$ 是实际恒等；
这些原式逐项支付 $l$ 的全部正乘项，不须反 $q,P$ 或 $d_N$。

设 $B_0=3z^2-2z-4f+4f^2$，并定义
$$
\begin{aligned}
 \bar W(Q)={}&q^2P u_* K^2(\zeta^2 B_0)
    +4\zeta^2q^2P u_* K m_N
    +2\zeta^2 q u_*^2 s\,m_N^2
    -4\zeta q^2u_*^2K m_N x_d\\
   &+2q u_* n_N K^2 x_d^2
    -\zeta^2 u_*^2 d_N t_N^2
    -2\sigma\zeta^2q^2P u_* K t_N
    -2o\zeta^2q^2P K^2n_N .
 \tag{5}
\end{aligned}
$$
正乘尺度是 $\zeta^2q^2P u_*K^2$。两个实际简单节点值一阶、二阶共矩为
$X_{\rm act}=b(u/m)B+c(v/m)C$、
$M_2=bB^2+cC^2$。只用两行 $2\times2$ 原矩阵及行列式 $E$，有字面
$$
 E M_2=s M^2-2q M X_{\rm act}+n X_{\rm act}^2,\qquad
 X_{\rm act}-x=2\varepsilon_f-e .                              \tag{6}
$$
因此 (5) 的第三、四、五项合起来正是 $-2M_2$ 的原正乘像；
第六项用 $DT=El$ 对应 $T l$；首、末各项对应
$B_0+4M-2\sigma T-2no$。
全图的字面检查可按以下固定次序作：将
$u_*,P,K,n_N,d_N,t_N,m_N,x_d,f$ 依次换为
$u_0,-\pi E,K_0,u_0n,qD,K_0T,K_0M,\zeta X_{\rm act},F/m$
（在 $B_0$ 中换末项）。
每个乘积差将已换因子置左，未换因子置右；平方用
$(x-y)(x+y)$。由 (1)(3)(4)(6)，所有这些差的乘子都明定。
此后 (5) 字面为
$$
 \zeta^2 q^2(-\pi E)u_0 K_0^2\,
 \{3z^2-2z-4F/m+4(F/m)^2+4M-2M_2+T(l-2\sigma)-2no\}.          \tag{7}
$$
(7) 在 $q=0$ 的环中亦成立；其核法只用 $u_0=q\pi$、(6) 和 $El=DT$，
没有在原环取消 $q$。花括号是 4266(32)(33) 的真实 weighted，
其普通原费为
$(\tau E_{\rm mean}-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2))/(2m^2)+2e$，
其中 $-2z$ 的实际 $\epsilon$ 方向参与完整 $\operatorname{tr}D^2$。
因此 $\bar W(Q)\in J_X$ 普通成立，五个原 mean 与 $E_0$ 均带实费。

$Q$ 次数方面，$u_*,n_N$ 至多一次，$K,t_N,m_N,d_N$ 至多二次；
(5) 的 $u_*^2d_Nt_N^2$ 用到上界八。纯总次数方面
$K,t_N,m_N,n_N,d_N$ 的各系数至多 $4,6,6,2,1$，
$\zeta^2 B_0$ 至多四。逐项得 (5) 的各 $Q$ 系数纯总次数至多十八。

## 3. 一个真实非零的十一阶普通结式

按 $Q^0,\ldots,Q^{10}$ 取十一行，前八列依序是
$Q^j\bar C$（$0\le j<8$），后三列是 $Q^j\bar W$（$0\le j<3$）。
设此固定方阵为 $\mathcal S$，$R(z,o)=\det\mathcal S$。
$\operatorname{adj}(\mathcal S)e_0$ 的前八个、后三个坐标分别给两个乘子：
$$
 R(z,o)=C_1(Q)\bar C(Q)+C_2(Q)\bar W(Q),\quad
 \deg_Q C_1\le7,\quad\deg_Q C_2\le2 .                           \tag{8}
$$
每个行列式项用八个 $\bar C$ 系数、三个 $\bar W$ 系数，
故 $\deg_{z,o}R\le8\cdot6+3\cdot18=102$。在原 $Q=\sigma-2$ 评价
(8) 即给 $R\in J_X$ 完整原标。无需某个方程的首项在原点可逆。

为证 $R$ 非零，手算取 $z=-1,o=1$：
$q=2,\ s=0,\ t_3=-2,\ P=4,\ u_*=2,\pi=1,\
f=9/4,\ x=9/2,\ n=2Q+4,\ a=-2Q-3$。此处取有理数等式后模三。
$g=\pi R_Q=5Q+7,\ \alpha_1=\pi R_A=9Q+33/2,\
A=-(Q+1)^2$；所以
$$
 2(A g-Q\alpha_1)=-(10Q^3+52Q^2+71Q+14).
 \tag{9}
$$
$\bar C$ 的额外倍数是 $\zeta q^2$，模三非零，(9) 给
$-(Q+1)(Q^2+2)$，三次头保留，全部根只有 $1,-1$。

计算 (5) 时该特化的 $\zeta,q,P,u_*,K$ 都为模三非零常数，
故可核其正乘之前的 weighted。模三有
$f=x=0,\ h=2,\ \pi=1,\ E=-4,\ n=1-Q,\
T=(Q-1)^2,\ M=2+T,\ M_2=0,\ \sigma=Q+2$。
$M_2=0$ 用 (6) 的已付 $E$，在两个形式评价处都不需 $D$ 非零。
两个实际多项式评价如下：
$$
\begin{array}{c|rrrrrr|r}
 Q&\sigma&n&D&T&M&l=DT/E& B_0+4M-2M_2+T(l-2\sigma)-2no\\ \hline
 1&0&0&2&0&2&0&1\\
 -1&1&2&0&1&0&0&2
\end{array}\qquad(\bmod 3).
$$
所以形式 $\bar C,\bar W$ 无共同有限根；$\bar C$ 保三次最高项，
即使 $\bar W$ 在这次评价低于八次槽，也没有公共无穷远根。
更直接，若有乘子 $a\bar C+b\bar W=0,\ \deg b<3$，
互素和 $\deg\bar C=3$ 强制 $b=a=0$，
故十一列在该特化线性无关。同一固定的有理多项式 $R$ 确实非零。
这两个模三评价只用于证明有理多项式非零，不作物理点或普通单位见证。

## 4. 全 $D(q)$ 上，三次系数共同单位及四个纯图

在此节才取 $q$ 单位，故 $\pi^\circ=u_*/q$ 有实际
$\pi^\circ-\pi=2p_0/q$。用 $\pi^\circ$ 和对应
$A^\circ=\pi^\circ z-Q(Q+2o)$，
$g=\bar g/(\zeta q)$，$\alpha_1=\bar a/(\zeta q)$。
把 $A^\circ=A_0+A_1Q-Q^2,\ g=g_0+g_1Q,\
\alpha_1=a_0+a_1Q$，其中 $A_0=2oz/q$ 为本图旧单位。
写
$$
 C=A^\circ g-Q\alpha_1=\bar C/(\zeta q^2)=\sum_{i=0}^3 c_i Q^i .
$$
普通系数回代为
$$
 g_1=-c_3,\quad g_0=c_0/A_0,\quad
 a_0=A_0g_1+A_1g_0-c_1,\quad a_1=A_1g_1-g_0-c_2 .             \tag{10}
$$
因此 $g(Q),\alpha_1(Q)$ 都由四个纯系数普通生成。
在原 $Q$ 评价，由 §1、(3) 和 4266(15) 有
$$
 \pi^2 zT-\{\alpha_1(Q)+(Q+2o)g(Q)\}\in J_X.                   \tag{11}
$$
具体先将两线性式按 (2) 回到 $\pi R_A(f),\pi R_Q(f)$，
残差是 (1) 的 $2p_0/q$ 倍实际系数；
剩余 $\pi^2 z(T-T_f)$ 的 (15) 费用与 §2 完全相同。
$\pi^2 zT$ 为原真实单位，故
$(c_0,c_1,c_2,c_3)=(1)$ 模 $J_X$ 在整个 $D(q)$；
未付任何一个 $c_i$。有理 Vandermonde 逆也给四个纯头
$d_i=C(i),\ i=0,1,2,3$ 的共同普通单位。

在 $D(d_i)$，原 $C(Q)$ 的费用与 $d_i$ 的逆还支付 $Q-i$，
因为 $C(Q)-C(i)=(Q-i)B_i(Q)$ 为三次以下的标准差商；
模原等式有 $(Q-i)(-B_i/d_i)=1$。
置 $y_i=(Q-i)^{-1}$，由 $C$ 的普通平移得首一三次
$$
 \phi_i(Y)=Y^3+\frac{C'(i)}{d_i}Y^2+
               \frac{C''(i)}{2d_i}Y+\frac{c_3}{d_i}.
 \tag{12}
$$
实际 $\phi_i(y_i)=y_i^3 C(Q)/d_i$，普通来源和评价逆全已列。
不把 $c_3/d_i$ 当单位。$(Q-i)y_i=1$ 以及 (12) 留下完整厚度；
局部有序节点继续取 $U^2-\sigma U+\pi$，不选择二次根。
这四个纯开图及其原单元见证只依赖 $(z,o)$ 的系数，
可以对固定三次首一模型继续加入所有原有理源。
在 $\mathbb Q[z,o]$ 的任一残余域点若有物理纤维，
(10)(11) 保证 $C$ 的该残余多项式非零、次数至多三；
其 $\mathbb k[Q]/(C)$ 的整厚维数至多三。
若该残余多项式为非零常数则纤维为空。
$\pi=u_*/q,n=(\sigma q-s)/\pi,T,M,M_2,l$ 和实际两节点
均由这些原量及已付分母得到；由 4266(17)–(19) 还原 $B,C,h,j,d,S$。
在域上的有限代数中，按原支持局部化或再取商不会增加向量空间维数。
首一有序二次原环境使已付纯权纤维的长度至多六，即使有重根或幂零厚度。

## 5. 整面的一维结论与保留的物理输入

任一实际纯权不可约分量若不在 $q=0$，其 $(z,o)$ 泛点由 (8)(9)
至多有一个超越参数。四系数 (10)(11) 在该点共同单位，
故 $Q$ 代数于其 $(z,o)$ 残余域，随后两有序节点及全部纯权恢复亦代数。
若分量在 $q=0$，已有整第一矩零证明的有效普通 72/144 有限纯环境：
$z=1,\ s$ 和 $2+3o$ 的原逆给 $\sigma=t_3/s$，纯 $o$ 的
非零次数至多 36 结式与首一 $\pi$ 二次使整个有序纯权部分有限。
此处采用该手证，无需八源运算返回。于是整个 $J_X$ 的纯权
每个不可约分量维数至多一。全图普通的 $R\in J_X$ 与四纯头在 $D(q)$
的共同单位是比泛点计数更强的含厚度恒等。

所有 original 回返仍带原
$q_{\rm odd}=\kappa\{b(u-m)w^2/2+c(v-m)r_{\rm raw}^2/2
-\nu(buw+cvr_{\rm raw})+m\nu^2\}/m^3$，
$\varepsilon_f=-e_\lambda/(2pm^2z)-\xi L_2/(2p(u-v)z)$。
使用原 $w,r_{\rm raw},q_{\rm raw},\nu$ 的 once-$\delta_{\rm raw}$
左逆，保平方展开的全部交项与误差平方，只以
$\delta_{\rm raw}^2=\mathcal D/\kappa$ 归还平方父。
原 $\Psi_o\delta_\sharp$、P16/N11、五 mean、十五 Gram、BC/self、
两 second-Gram、固定 $K_A$ 与真实 $m,\gamma,\kappa$ 尺度、
忠实首一 $\lambda^2-\kappa_\sharp/\kappa$ 均留在原理想。
实际 $D=G_{\rm pr}H_\tau,\ d=D\mathbf1,\ F=\tau d/2$
随每个原 Gram/列变化重算，差保
$N_{\Delta D}(Y+\Delta Y),\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$。
(2)(5) 没有把原 N、P 或 once-odd 换成约化模型。
本稿未由一维权基断言全部物理纤维有限、整个 $J_X$ 排空或 Hilbert ISP 已解决。
