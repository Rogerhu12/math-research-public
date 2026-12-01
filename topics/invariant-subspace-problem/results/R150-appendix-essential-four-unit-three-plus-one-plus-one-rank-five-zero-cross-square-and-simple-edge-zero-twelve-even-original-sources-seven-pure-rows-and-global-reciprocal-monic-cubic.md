# R150：311交差平方零且simple交边零面的十二原偶行、七纯参数来源与全局首一倒坐标三次

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：纯手推与文本保存，0数学程序、import、AST、pilot或FIRST。

## 1. 范围与本次新增结论

沿第4230项 canonical
194b40f021977bfd8df309dfd851096988284d67，
以及完整 $E_2/N_2$ 与315/1260必要核心稿
2bbf64238c22f4107368a5824735f8c4f08dfde8。
本篇范围始终是
$$
J_\ell=I+(\mathcal D,\ell),\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
\delta_\times=r-\frac vu w.
\tag{1}
$$
保留整个 $\delta_\times^2=0$，不令 $\delta_\times=0$。
实际 $T_1$ 的 $-2p\epsilon$ 项完整保留。
所有 $m,p,z,V$ 等单位只沿本条件面的已证普通来源使用，
不向一般311、不等图或其他旧面迁移。

本篇新增三项相连的原输入：

1. 在既有节点恢复与首一 $q_U$ 商中，十二个真实偶低源的理想，
   精确等于七条纯 $(h,Z)$ 行的扩张；所有未取 $q_U$ 商的费用同时列明。
2. 用真实 $E_2,N_2$ 的常数11组合，在整个 $J_\ell$ 内普通支付
   $2h-1$，不靠 $R_\ell$ 的因子或点集。
3. 因此倒坐标 $X=Z^{-1}$ 的三次在整个已付图上首一，
   无需选择某个 $h$ 块的非零最高头。原三次头为零的层仍完整保留。

这没有证明七行生成单位理想，也没有排除整个 $J_\ell$ 图。
全部原高 $P/N$、mean与真实固定 $K$ 的位置约束仍保留。
本篇没有调用、续跑或改变任何旧计算目标。

## 2. 完整同一模型的记号

沿前稿写
$$
n=n_h,\ a=1-n,\ f=f_h,\ M_*=M_h,\ v_*=v_h,\quad
H=h+2,\ l=h+1,\ R=R_\beta,
$$
$$
s_1=1-Z,\quad s_2=2-2v_*,\quad s_3=4-6v_*,
\quad \sigma=\sigma_h,\ \pi=\pi_h,
$$
$$
d_u=\sigma^2-4\pi,\qquad T=T_h,\qquad
q=U^2-\sigma U+\pi,\qquad V_u=\sigma-U,\qquad D_u=2U-\sigma.
\tag{2}
$$
上述纯参数的完整定义是
$$
n=\frac{2h^3}{3h-1},\qquad f=\frac{hZ-1}{h-1},\qquad
M_*=1+n+h-(h+1/2)Z,
$$
$$
k_h=f+Z-M_*,\quad v_*=\frac{3Z^2}{k_h},\quad
R=\frac{2h^2+2h-1}{3h-1},
$$
$$
j_h=ns_2-s_1^2,\quad
\sigma=\frac{ns_3-s_1s_2}{j_h},\quad
\pi=\frac{s_1s_3-s_2^2}{j_h},
$$
$$
T=\sigma(R-H)+\frac{4f+2h-2Z}{h+1},\qquad
d_\beta=\frac{3h^2(h+1)}{3h-1},
$$
$$
A_c=(h+1)(R-H),\quad B_c=4f-2-(h+1)\sigma,\quad
L_c=2M_*-Hs_1,\quad K_c=\sigma s_1-2n\pi.
\tag{2a}
$$
这些分母全部沿前稿的实际原付款；没有新增头或Norm的逆。

此处 $q$ 仅为本篇的二次模关系；原Gram参数 $q$ 在第7节另明确写 $q_{\rm G}$。

旧 $S_4$ 的全部支持沿前稿逐项普通支付。
特别 $d_u,T,\pi,j_h,m,\kappa$ 可逆。
在尚未取二次商的实际恢复层，仍取
$$
b=\frac{s_1-nV_u}{D_u},\qquad
c=\frac{nU-s_1}{D_u},\qquad
u=mU,\quad v=mV_u,
$$
$$
\beta=\frac H2+\frac{TD_u}{2d_u},\qquad
\gamma=H-\beta,\qquad B=u\beta,\quad C=v\gamma.
\tag{3}
$$
实际 $D_u=(u-v)/m$ 的逆有旧原来源；
在首一商中 $D_u^{-1}=D_u/d_u$，而未取商的精确费用是
$$
D_u^{-1}-D_u/d_u=-\frac{4q}{d_uD_u}.
\tag{4}
$$

始终定义
$$
M_{\rm act}^{\circ}=bU\beta+cV_u\gamma,\qquad
R_M=M_{\rm act}^{\circ}-M_*,
$$
$$
F=mf,\quad z=mZ,\quad p=z/\kappa,\quad
d_{\rm act}=\kappa d_2/m=2f-a-M_{\rm act}^{\circ}.
\tag{5}
$$
不能在形成实际 $D$ 以前把 $M_{\rm act}^{\circ}$ 换成 $M_*$。
实际 $h_G,j_G,s_A,q_{\rm G}$ 仍逐项从同一 $d=D1$ 和trace恢复：
$$
\begin{aligned}
h_G&=(B-au-c\ell)/\kappa,&
j_G&=(C-av-b\ell)/\kappa,\\
q_{\rm G}&=(\nu-bw-cr)/\kappa,&
d_2&=(2F-am-bB-cC)/\kappa,\\
s_A&=(d_2-ap-bh_G-cj_G)/\kappa.
\end{aligned}
\tag{6}
$$

横线原值表示先在(6)的同一原表达式中令
$\ell,\nu,w,r=0$，再完整重建 $D$ 的评价。
它不是另选物理曲线；此时
$$
T_0=(p\epsilon^2;u;v),\qquad T_1=(-2p\epsilon;0;0),\qquad
T_2=(p+s_A\epsilon^2;h_G;j_G).
$$
真实原值到横线值的 $\ell$ 有限差商与odd二次费用
已在两前稿逐一给出，本篇第10节再次说明其普通回填。

## 3. 四个实际节点矩与全部q厚度

定义四个纯多项式操作数
$$
K_0=2s_1-n\sigma,\qquad
K_1=\sigma s_1-2n\pi=K_c,
$$
$$
K_2=\sigma K_1-\pi K_0,\qquad
K_3=\sigma K_2-\pi K_1,
$$
$$
L_2=n\sigma+2s_1,\qquad
L_3=n\sigma^2+3\sigma s_1-4n\pi.
\tag{7}
$$
这些不是实际曲率或固定 $K$ 的替代参数；仅用于显示节点矩的有限展开。

由 $UV_u=\pi-q$、$b+c=n$、$bU+cV_u=s_1$，
四个精确差矩是
$$
\begin{aligned}
D_u(b-c)&=K_0,\\
D_u(bU-cV_u)&=K_1+2nq,\\
D_u(bU^2-cV_u^2)&=K_2+L_2q,\\
D_u(bU^3-cV_u^3)&=K_3+L_3q+2nq^2.
\end{aligned}
\tag{8}
$$
最后两式可逐次使用
$D_j=\sigma D_{j-1}-(\pi-q)D_{j-2}$ 得出；
特别最后的 $2nq^2$ 不能省略。

令
$$
X_{\rm act}=bU^2\beta+cV_u^2\gamma,\qquad
Y_{\rm act}=bU^3\beta+cV_u^3\gamma.
$$
将(3)代入给出
$$
M_{\rm act}^{\circ}
=\frac{Hs_1}{2}+\frac{T(K_1+2nq)}{2d_u},
$$
$$
X_{\rm act}
=\frac{Hs_2}{2}+\frac{TK_2}{2d_u}
+q\left(\frac{Hn}{2}+\frac{TL_2}{2d_u}\right),
$$
$$
Y_{\rm act}
=\frac{Hs_3}{2}+\frac{TK_3}{2d_u}
+q\left(\frac{H(n\sigma+s_1)}2+\frac{TL_3}{2d_u}\right)
+\frac{nT}{d_u}q^2.
\tag{9}
$$
同时
$$
s_{2,\rm act}=s_2+nq,\qquad
s_{3,\rm act}=s_3+(n\sigma+s_1)q,\qquad
v_{\rm act}=v_*-\frac n2q.
\tag{10}
$$

把前稿的纯目标节点矩明确记成
$$
X_*=2f-v_*-Z,\qquad
Y_{\rm mom,*}=2X_*-2(f-Z)v_*,
$$
并定义本篇两个新增纯行
$$
\boxed{
\begin{aligned}
C_X&=2d_uX_*-Hd_us_2-TK_2,\\
C_Y&=2d_uY_{\rm mom,*}-Hd_us_3-TK_3.
\end{aligned}}
\tag{11}
$$
这里 $Y_{\rm mom,*}$ 不是节点坐标 $\beta$。

设
$$
e_0=\bar E_0/(2m^2),\qquad n_0=\bar N_0/m^3.
$$
同一实际 $E_0,N_0$ 给
$e_0=2f-Z-v_{\rm act}-X_{\rm act}$、
$n_0=Y_{\rm act}/2+(f-Z)v_{\rm act}-X_{\rm act}$。
于是(9)–(10)完整推出
$$
\boxed{
C_X=2d_ue_0+q\,[n(h+1)d_u+TL_2],}
\tag{12}
$$
$$
\boxed{
\begin{aligned}
C_Y={}&4d_u(e_0-n_0)\\
&+q[Hd_u(n\sigma+s_1)+TL_3-2nd_u(1+f-Z)]
+2nTq^2 .
\end{aligned}}
\tag{13}
$$
这是两个真实原常数行的完整普通来源，
不是把矩的目标值直接当定义后宣称它们自动满足。

## 4. 节点P/N与两mean的双向公式

沿前稿
$$
q_Y=\beta^2-H\beta+R=\gamma^2-H\gamma+R,
$$
$$
Q_0=T^2-d_ud_\beta,\qquad
G_M=L_cd_u-K_cT,\qquad G_E=A_cd_u+B_cT.
$$
(3)给出精确身份
$$
q_Y=\frac{Q_0}{4d_u}+\frac{T^2}{d_u^2}q,\qquad
2d_uR_M+G_M=2nTq.
\tag{14}
$$
共同 $h$ 恢复的字面恒等式为
$$
a=(1-h)R,\qquad
p_a(t)=(t+h-1)(t^2-Ht+R),
\tag{15}
$$
$$
\frac{n_a(t)}m=(f-1)(t^2-Ht+R)+R_M(t-1).
\tag{16}
$$
(16)使用实际 $d_{\rm act}=d_*-R_M$。
其常数等式可直接核为
$$
(a+3)f-2a-2M_*-aZ=2(f-1)R;
$$
两边差对 $Z$ 一次，其一次头用
$R(3h-1)=2h^2+2h-1$ 消去，$Z=1$ 时亦为零。

因此四个实际simple原行精确为
$$
\begin{aligned}
\bar P_B&=u^3(\beta+h-1)q_Y,&
\bar P_C&=v^3(\gamma+h-1)q_Y,\\
\bar N_B&=mu^2[(f-1)q_Y+R_M(\beta-1)],&
\bar N_C&=mv^2[(f-1)q_Y+R_M(\gamma-1)].
\end{aligned}
\tag{17}
$$
反向只用旧 $u,v,m,\beta-\gamma$ 单位：
$$
q_Y=\frac{\bar P_B/u^3-\bar P_C/v^3}{\beta-\gamma},\qquad
R_M=\frac{\bar N_B/u^2-\bar N_C/v^2}{m(\beta-\gamma)}.
\tag{18}
$$
没有反 $\beta+h-1$、$\gamma+h-1$ 或 $f-1$。

令
$$
E_\pm=\frac1m\left(\frac{\bar E_B}{u}\pm\frac{\bar E_C}{v}\right).
$$
两mean保全 $q$ 费用的字面式为
$$
\boxed{
E_+=-\frac{4(h+1)T}{d_u}q+4R_M-2\sigma q_Y,\qquad
E_-=D_u\left(\frac{G_E}{d_u}-2q_Y\right).}
\tag{19}
$$
故(14)、(18)–(19)双向把六个simple原行与
$Q_0,G_M,G_E$ 相接。

## 5. 全十二偶低源与七纯行

定义纯基理想
$$
\mathfrak J_{\rm even}
=(Q_0,G_M,G_E,C_X,C_Y,\mathcal R_E,\mathcal R_N)
\tag{20}
$$
在前稿已付的 $(h,Z)$ 支持环中。
$\mathcal R_E,\mathcal R_N$ 始终取
2bbf64238c22f4107368a5824735f8c4f08dfde8 的(13)、(19)，
连同其(14)、(20)的完整 $q,R_M,e_0,n_0$ 费用。

在首一 $q=0$ 商中，写
$$
\rho=-\frac{G_M}{2d_u},\qquad
q_y=\frac{Q_0}{4d_u},\qquad
e=\frac{C_X}{2d_u},\qquad
n_{\!0}=\frac{2C_X-C_Y}{4d_u}.
\tag{21}
$$
它们分别是实际 $R_M,q_Y,e_0,n_0$，不是另加假设。
仍记 $A_N=h+n+1$、$d_{\rm act}=d_*-\rho$。
完整十二原行的实际单位比例表为：

| 原标签 | 乘的旧单位比例 | 在同一首一商中的完整值 |
|---|---:|---|
| $P_0$ | $m^{-3}$ | $0$ |
| $\bar P_2$ | $\kappa/(3m^3)$ | $n_{\!0}-v_*\rho$ |
| $\bar P_B$ | $u^{-3}$ | $(\beta+h-1)q_y$ |
| $\bar P_C$ | $v^{-3}$ | $(\gamma+h-1)q_y$ |
| $\bar N_0$ | $m^{-3}$ | $n_{\!0}$ |
| $\bar N_2$ | $\kappa/m^3$ | $\mathcal R_N+2A_Nn_{\!0}+(d_{\rm act}-A_N-Z+f)e+(Z+v_*)\rho+(s_3-s_2)q_y$ |
| $\bar N_B$ | $(mu^2)^{-1}$ | $(f-1)q_y+\rho(\beta-1)$ |
| $\bar N_C$ | $(mv^2)^{-1}$ | $(f-1)q_y+\rho(\gamma-1)$ |
| $E_0$ | $(2m^2)^{-1}$ | $e$ |
| $\bar E_2$ | $\kappa/(2m^2)$ | $\mathcal R_E+(h+n)e+(4+Z-2f)\rho-s_2q_y$ |
| $\bar E_B$ | $(mu)^{-1}$ | $[4\rho-2\sigma q_y+D_u(G_E/d_u-2q_y)]/2$ |
| $\bar E_C$ | $(mv)^{-1}$ | $[4\rho-2\sigma q_y-D_u(G_E/d_u-2q_y)]/2$ |

特别第二行来自保完整 $T_1$ 的原组合
$$
\frac{\kappa\bar P_2}{3}+aP_0-\bar N_0
=V(F+z-M)-3mz^2.
\tag{22}
$$
未取 $q$ 商前，其完整式是
$$
\frac{\kappa\bar P_2}{3m^3}
=(v_*-nq/2)(k_h-R_M)-3Z^2-aP_0/m^3+n_0,
$$
$$
\frac{P_0}{m^3}=\frac{n\sigma+s_1-3n}{2}\,q.
\tag{23}
$$
$k_hv_*=3Z^2$ 是前稿由原 $P_2/N_0$ 普通恢复得到的关系，
没有新单位或未知Norm。

由表及(12)–(19)，在既有规范模型的 $q=0$ 商中，
十二偶低行的理想恰是(20)的扩张。
反向乘子具体为：(18)先返 $q_y,\rho$；
(19)返 $G_E$；(12)–(13)返 $C_X,C_Y$；
完整 $E_2/N_2$ 的已显示两普通式再返
$\mathcal R_E,\mathcal R_N$。
$Q_0=4d_uq_y$、$G_M=-2d_u\rho$。
所有这些乘子只使用已有实际单位。
这是理想的双向说明，不是只核它们共同零的点集。

## 6. 未取q商的全费返回

上表不代替原环中的费用。
本篇已经逐项给出：

- $M_{\rm act},q_Y$ 的(14)；
- $C_X,C_Y$ 的(12)–(13)，包括 $q^2$ 项；
- 两mean的(19)；
- $P_0,P_2$ 的(23)；
- 四个simple $P/N$ 的(17)，其 $q_Y,R_M$ 保实际值；
- $E_2,N_2$ 的前稿(14)、(20)，特别 $N_2$ 中
  $B_v$ 保 $M_{\rm act}^{\circ}$，不删 $qR_M$。

所以任意由(20)形成的实际多项式组合，
在 $q$ 关系外产生的每项均具有上述明确乘子。
再将此前 $q_U$ 本身的完整普通来源代回，
即返到同一实际 $P/N/E$ 与低恢复误差中。
若用(4)简化 $D_u$ 的逆，所加费用也精确是 $q$ 倍，
不能仅把逆元代表在首一商中相等当作原身份。

## 7. 三奇低源及Theta的精确交理想

为避免与 $q_U$ 混名，本节原Gram参数记为 $q_{\rm G}$。
令 $X_B=buB+cvC$、$V=m^2-(bu^2+cv^2)/2$。
从同一原 $D$、完整 $P/N/E$ 逐项得到
$$
P_1=3[V\nu+bu(u/2-m)w+cv(v/2-m)r],
$$
$$
\frac{E_1}{2}
=b(u-B)w+c(v-C)r-\kappa m q_{\rm G}+2(F-m+z)\nu,
$$
$$
\begin{aligned}
N_1={}&-\kappa Vq_{\rm G}
+\nu[m(z+2F)-X_B]\\
&+b[(u-m)B-u(F+z/2)]w
+c[(v-m)C-v(F+z/2)]r\\
&+\frac{bc\ell}{2}(vw+ur).
\end{aligned}
\tag{24}
$$
例如其中实际 $D$ 交项为
$$
\frac{\tau(T_0DT_1)}2
=\frac{\kappa q_{\rm G}}2(bu^2+cv^2)
-\frac z2(buw+cvr)+\frac{bc\ell}{2}(vw+ur).
\tag{25}
$$
这保留一般原 $p$，不把 $T_1$ 设为零。

把旧六低恢复的系数另记
$Q_\times,W_\times,R_\times,N_\times$，避免与 $n_0=\bar N_0/m^3$ 混名：
$$
\begin{aligned}
\kappa q_{\rm G}&=Q_\times\delta_\times+\varepsilon_q,&
\varepsilon_q&=R_\eta+zR_k,\\
w&=W_\times\delta_\times+\varepsilon_w,&
\varepsilon_w&=uR_k,\\
r&=R_\times\delta_\times+\varepsilon_r,&
\varepsilon_r&=vR_k,\\
\nu&=N_\times\delta_\times+\varepsilon_\nu,&
\varepsilon_\nu&=R_\eta+mR_k .
\end{aligned}
\tag{26}
$$
其中 $N_\times=Q_\times+bW_\times+cR_\times$；
所有 $\varepsilon$ 均有既有实际原标签。
(24)对这四个odd坐标线性，所以完整差
就是(24)所列四个系数分别乘对应 $\varepsilon$，
再保原 $\ell$ 项，没有隐藏的高阶费用。

在规范模型 $\delta_\times=m\Theta,\Theta^2=0$ 中，
三行分别为 $\Theta O_P,\Theta O_N,\Theta O_E$，
其中 $O_i$ 就是把(26)的系数代入(24)并乘实际 $m$ 的完整表达式。
它们未被删除，也没有反 $\Theta$。

对任意此处的基环 $\mathcal A$ 和纯基理想 $J$，
唯一 $1,\Theta$ 坐标直接证明
$$
(J,\Theta O_P,\Theta O_N,\Theta O_E)
\cap\mathcal A=J
\quad\text{于 }\mathcal A[\Theta]/(\Theta^2).
\tag{27}
$$
一边取常数系数，另一边直接包含。
因此就这十五低源而言，奇行不会凭空给出纯基单位；
完整nil仍留在扩张内。

在七行纯基商上再加首一 $q_U$ 是忠实自由二次扩张。
旧 $U$ 依赖支持的实际产品满足
$$
UV_u=\pi,\quad bc=j_h/d_u,\quad
\beta\gamma=R,\quad
(\beta-\gamma)^2=d_\beta
$$
（最后两式使用保留的 $Q_0$ 原关系）。
它们都是已有纯参数支持单位，所以不需要另选 $U$ 的某个根。
故十二偶行加三奇行在这个规范模型中含1，
当且仅当七个纯行(20)已经含1。
这一交理想结论仅针对已显示低源模型，
不把尚未加入的真实高 $P/N$ 或位置条件等同于它。

## 8. H0=2h−1整面由真实E2/N2普通排除

本节不使用 $R_\ell$ 的系数、因子或有限域结果。
仅把两个已全返的纯行
$\mathcal R_E,\mathcal R_N$ 在 $h=1/2$ 作有限代入。

此时全部定义字面给
$$
n=a=\frac12,\quad H=\frac52,\quad l=\frac32,\quad R=1,
$$
$$
f=M_*=2-Z,\quad k_h=Z,\quad v_*=3Z,\quad
d_*=\frac32-Z,\quad A_N=2.
\tag{28}
$$
其中 $3h-1=1/2$、$h-1=-1/2$、
$K_N=-Z/2$；新出现的逆仍只有旧 $Z$ 和非零有理常数。

直接将(28)代入真实两行得到
$$
\boxed{
\mathcal R_E\big|_{h=1/2}=3Z(2Z-1),\qquad
\mathcal R_N\big|_{h=1/2}
=\frac Z2(3Z^2+29Z-18).}
\tag{29}
$$
后一式完整保 $N(T_1)$，其值不是只对节点 $N_B/N_C$ 作评价。

令 $e=2Z-1$、$n_Z=3Z^2+29Z-18$。
字面
$$
(6Z+61)e-4n_Z=11
$$
给出
$$
11=\frac{6Z+61}{3Z}\,
\mathcal R_E\big|_{h=1/2}
-\frac8Z\,\mathcal R_N\big|_{h=1/2}.
\tag{30}
$$
没有反任何未知 $Z$ 头或选择一根。

记 $H_0=2h-1$，定义明确有限差商
$$
D_E=\frac{\mathcal R_E(h,Z)-\mathcal R_E(1/2,Z)}{H_0},
\qquad
D_N=\frac{\mathcal R_N(h,Z)-\mathcal R_N(1/2,Z)}{H_0}.
\tag{31}
$$
这些是固定有理表达式的有限差商，而非 $H_0$ 的逆。
实际分母只由 $3h-1,h-1,K_N$ 及其(28)的单位值构成。
每次逆元差均使用
$$
A(h)^{-1}-A(1/2)^{-1}
=-\frac{A(h)-A(1/2)}{A(h)A(1/2)},
$$
所以(31)的分子确有 $H_0$ 因子，且所有操作数的逆都有既有来源。

设
$$
W=\frac{6Z+61}{3Z}D_E-\frac8Z D_N.
$$
(30)完整提升为
$$
\boxed{
1=\frac1{11}
\left[\frac{6Z+61}{3Z}\mathcal R_E(h,Z)
-\frac8Z\mathcal R_N(h,Z)\right]
-\frac{H_0W}{11}.}
\tag{32}
$$
前一括号逐前稿完整普通桥属于 $J_\ell$。
因此(32)在原未约化环中支付整个 $H_0$：
$$
1\in J_\ell+(2h-1).
\tag{33}
$$
原h恢复、odd二次、$\ell$、$q_U/q_Y$ 等费用均由(12)–(26)及前稿回填；
没有先取约化商再把这个单位迁回。

## 9. 倒坐标的全局首一3与全部零头层

沿前稿固定整多项式
$$
\mathcal G(h,Z)=g_3Z^3+g_2Z^2+g_1Z+g_0,\qquad
\mathcal G=2(3h-1)(h-1)^2K_N\mathcal R_E,
$$
$$
g_0=-16h^5(h+1)^2(2h-1)^2.
\tag{34}
$$
在本节，$g_0$ 的每个因子均已有原普通付款，尤其(32)。
不需要 $g_3$ 或另外任一单系数的逆。

取实际旧单位倒坐标 $X=Z^{-1}$，定义
$$
\boxed{
q_X=X^3+\frac{g_1}{g_0}X^2+\frac{g_2}{g_0}X+\frac{g_3}{g_0}.}
\tag{35}
$$
这是全图同一个首一三次，不按根或参数首项选图。
若把 $X,Z$ 独立保留，令 $q_{\rm inv}=XZ-1$，则两个方向的完整字面桥是
$$
\begin{aligned}
g_0q_X={}&X^3\mathcal G-q_{\rm inv}
\bigl[g_3((XZ)^2+XZ+1)+g_2X(XZ+1)+g_1X^2\bigr],\\
\mathcal G={}&Z^3g_0q_X-q_{\rm inv}
\bigl[g_0((XZ)^2+XZ+1)+g_1Z(XZ+1)+g_2Z^2\bigr].
\end{aligned}
\tag{36}
$$
所以 $(\mathcal G,q_{\rm inv})=(q_X,q_{\rm inv})$
只用已付 $g_0$、旧 $Z$ 的普通正乘与逆元来源。

原 $g_3=0$ 的层没有被反掉。
它在 $q_X$ 中只使常数项为零，全部其余根和厚度保留。
初始三维代数先形成所有根，包括 $X=0$；
随后只按旧倒坐标 $X=Z^{-1}$ 的实际支持局部化。
此处绝不反 $\operatorname{Norm}(X)$，也不把 $g_3=0$ 当作整图排除。

令
$$
A_h=\mathbb Q[h,(s_h(2h-1))^{-1}]/(R_\ell(h)).
$$
前稿的完整九列普通源给 $R_\ell$，原重数全部保留。
则
$$
A_h[X]/(q_X)
$$
在局部化 $X$ 及其他纯参数支持以前始终自由三维。
其有限纯参数长度仍至多315。
完整七行（包括形成 $q_X$ 的 $\mathcal R_E$，仍保其原标签）以同一实际分母正乘后取 $q_X$ 余式，
必须保全部原源与该首一除法的实际余商。
这是一份明确的新有限输入结构，不是一次程序执行。

之后的 $U,\Theta$ 两个首一扩张仍为初始相对自由四维；
故归一必要核心仍满足1260界。
因七偶行只来自纯基，是否含1可在这个首一三次纯参数代数中判断，
不用先把 $U,\Theta$ 两个忠实自由扩张拆根。
原 $m,\kappa$ 和真实物理位置仍在长度界之外。

## 10. 原环返回、范围与尚未完成的工作

任何由七纯行形成的普通组合依次：

1. 用(12)–(23)和前稿完整 $\mathcal R_E/\mathcal R_N$ 公式返十二偶低标签；
2. 保(24)–(27)的三奇标签和 $\Theta^2=0$；
3. 回填节点、$n,F,M,\sigma,\pi,Y$ 的全部有限差，
   特别不漏实际 $M_{\rm act}-M_*$ 对 $D,F$ 的随动；
4. 用原 $\ell$ 差商、六低恢复的 $R_\eta,R_k$ 和
   $x_ix_j=\mathcal D x_{0i}x_{0j}/\kappa+
   \delta_\times x_{0i}e_j+\delta_\times x_{0j}e_i+e_ie_j$
   返整个 $\mathcal D=0$ 厚层；
5. 保实际 $m,\kappa,u,v$ 的单位尺度、固定 $K$ 与原germ。

因而(33)、(35)的来源属于完整原 $J_\ell$，
不是自由Gram数据或一组仅点集相容的方程。
本篇没有把高 $P/N$ 条件删除，也没有把七偶行含1作为已知结果。

后续可继续使用这个全根首一三次与全部七纯行，
或者接真实高系数/位置条件；
但没有任何新的FIRST、数值特化、因式分解、字段构造或数学执行。
