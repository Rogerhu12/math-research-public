# R150：311整交差平方零且simple交边零面的完整节点恢复、条件Gram单位及两参数相对四维原环境

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：全文纯手推；没有数学程序、import、AST、pilot或FIRST。本文不称整个本条件面为空。

## 1. 原范围、依赖及结论

沿第4224项使用原全单位、rank $H_5$、支撑 $3A+B+C$ 的完整 ordinary 理想 $I$。
固定 $K$、实际germ、三jet、两个真实simple点、全部十六最高系数、十一二阶系数及完整mean均保留。
令
$$
\delta_\times=r-\frac vu w,\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
J_\ell=I+(\mathcal D,\ell).
\tag{1}
$$
$\ell$ 是两个simple列的真实交配对。这里保留 $\delta_\times^2=0$ 的全部厚度，
不将它改成 $\delta_\times=0$。

原 $\kappa,b,c,u,v,u-v$ 已全局付款。
第4224项又在整个 $I+(\mathcal D)$ 上普通支付 $m,p$，故
$z=\kappa p$ 在本面也是单位。
除此以外，本文每个新增逆都在下面给出本面实际来源。
尤其不搬入 $m=0$ 面的 $\ell,F$、Gram或高jet条件单位。

主要依赖是：

- [原十五来源、D与trace](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob e75f291baea3e8b5fa317966a8672289845d81d4。
- [一般不等基边六低源恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-distinct-nonzero-base-edges-three-minor-cover-six-low-source-recovery-and-nine-affine-original-rows.md)，blob 1a017ad5a62b261bcbdd01492a5f1ed74cc11035。
- [整交差平方零层的原m/p付款、P2两头及高PN桥](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-zero-cross-square-original-m-p-units-two-head-P2-cover-and-even-odd-high-source-bridge.md)，第4224项，canonical blob 221bc7ba591aa206e6add3cd81f4ec57f793e388。

定向去重以以上原稿及本题题名中“zero cross square simple edge zero node separation”
和“three-plus-one-plus-one ell zero beta nodes mean”为范围。
检出的既有 $u=v=0$ 两曲率Norm输入及 $m=0,\ell=0$ 结论不作为本面已有排除，
也不把其中的单位移入本文。
这不是声称检索覆盖全库全部历史文字。

本文在完整 $J_\ell$ 上证明：

1. $V=m^2-(bu^2+cv^2)/2$、$\mathcal K=F+z-bB-cC$、
   两节点比值之差 $B/u-C/v$ 和原五行Gram行列式均为普通单位。
2. 令 $h=B/u+C/v-2$、$n=b+c$，则 $n,h,h-1,h+1,3h-1$ 均可普通支付；
   整个 $a=0$ 面随后普通闭，并支付本面 $a,B/u,C/v,B,C$。
   $n,F,bB+cC$ 有完整原误差的显式恢复。
3. 在两个纯参数 $(h,Z=z/m)$ 的已付支持上，
   先得到三个首一二次关系的初始自由秩八环境；再由两个实际mean的和唯一恢复 $Y$，
   完整降到基 $1,U,\Theta,U\Theta$ 的初始相对自由秩四。
   $\Theta^2=0$ 原样保留。这不是绝对位置计数或 $\mathbb Q$ 有限性。
4. 实际 $M=bB+cC$ 匹配行和两个真实mean还给出一条非零纯 $(h,Z)$ 必要多项式，
   带完整普通乘子；不倒该多项式或任何新头，不据此称有限或空。

## 2. 同一实际五行及全部节点费用

保留
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_G;j_G),\\
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),&
T_C&=(v+r\epsilon+j_G\epsilon^2;\ell;0),
\end{aligned}
$$
$$
\tau=(a,0,\kappa;b;c),\quad a+b+c=1,\qquad
\mathsf DX=(aX_0+\kappa X_2)T_0+
\kappa X_1T_1+\kappa X_0T_2+bX_BT_B+cX_CT_C.
\tag{2}
$$
写
$$
\begin{gathered}
\boldsymbol d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\qquad M=bB+cC,\\
m=z+bu+cv,\quad z=\kappa p,\quad
\nu=\kappa q+bw+cr,\\
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\\
2F=am+\kappa d_2+M,\qquad
\kappa^2s_A=2(F-M-az+bc\ell).
\end{gathered}
\tag{3}
$$
$a$ 允许为零。$B,C$ 是实际mean值，不是位置。

以下始终使用同一完整
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F1)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
\boldsymbol E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+
bT_B^2+cT_C^2-2\mathsf D\boldsymbol d-2\boldsymbol d^2+4F\boldsymbol d.
\tag{4}
$$

为说明所有odd费用，记第4224项的实际恢复
$$
(\kappa q,w,r)=\delta_\times(q_0,w_0,r_0)+
(R_\eta+zR_k,uR_k,vR_k),\qquad
\nu=n_0\delta_\times+R_\eta+mR_k,
\tag{5}
$$
其中 $R_\eta,R_k\in I$ 的原六低源乘子已在该稿逐字列出。
对任意这三个odd变量的二次式，逐单项使用
$$
x_ix_j=\frac{\mathcal D}{\kappa}x_{0i}x_{0j}
+\delta_\times x_{0i}e_j+\delta_\times x_{0j}e_i+e_ie_j.
\tag{6}
$$
所以以下每个odd二次费用都有原 $I,\mathcal D$ 的普通来源，
并不删除 $\delta_\times$ 的一次nil方向。
如果把 $\mathcal D$ 独立引入，则(6)另保
$\delta_\times^2-\mathcal D/\kappa$ 的字面乘子。

置
$$
\beta=B/u,\quad\gamma=C/v,\quad f=F-m,\quad n=b+c=1-a,
$$
$$
p_a(T)=T^3-3T^2+\frac32(a+1)T-a,
$$
$$
n_a(T)=fT^2+\left(-f+\frac z2-\kappa d_2\right)T+
\frac{(a+3)F-2am-2M-az}{2}.
\tag{7}
$$
由(2)–(4)直接得到下列尚未取商的实际公式：
$$
\begin{aligned}
P_B={}&u^3p_a(\beta)
+\frac{c\ell}{2}(\ell^2-3B\ell-3u^2+6uB)
+\frac{3\kappa}{2}(u-B)w^2,\\
E_B={}&u^2(-2\beta^2+2\beta-a)
+u[(4F-2m)\beta-2\kappa d_2]\\
&+c\ell(\ell-2u+2m-2C)+\kappa w^2-2\kappa\nu w,\\
N_B={}&u^2n_a(\beta)
+\kappa\left[\frac{m-F-z}{2}w^2+\nu w(u-B)+\frac{\kappa uwq}{2}\right]\\
&+\frac{c\ell}{2}\big[
bu^2+2u(F-m)+2mB-2BC+vB+uC-auv-zu\\
&\hspace{32mm}+\ell(C-F-m+z)+\kappa wr\big].
\end{aligned}
\tag{8}
$$
$P_C,E_C,N_C$ 是真实交换
$(u,b,B,w)\leftrightarrow(v,c,C,r)$ 的同式。
这次交换保持 $\kappa,a,m,F,z$ 及同一实际 $\mathsf D,\tau$。

尤其 $N_B$ 中的交边和 $D$ 项全部保留。
其关键实际迹为
$$
\begin{aligned}
\tau(T_B\mathsf DT_B)={}&2zuB+\kappa^2s_Au^2
+2\kappa^2uwq-2\kappa zw^2\\
&+2c\ell[vB+uC-auv-zu-\ell(m-z)+\kappa wr].
\end{aligned}
\tag{9}
$$
结合
$$
\tau T_B^2=2uB-au^2+c\ell(\ell-2u)+\kappa w^2,
$$
$$
\tau(\boldsymbol dT_B)=mB+\kappa d_2u+c\ell(C-m)+\kappa\nu w
$$
即可逐项返(8)。没有先把 $D$ 或 $F$ 冻结。

令 $\bar E_B,\bar E_C$ 表示从(8)中扣除明确的 $\ell$ 和odd费用后的mean，
$\bar P_B/u^3=p_a(\beta)$、$\bar N_B/u^2=n_a(\beta)$ 同样按(8)定义。
于是
$$
p_a(\beta),p_a(\gamma),n_a(\beta),n_a(\gamma),
\bar E_B,\bar E_C\in J_\ell
\tag{10}
$$
有实际原标签，不是新增无来源的节点方程。

## 3. V和真正线性因子的本面付款

设
$$
\pi=uv,\quad \sigma=u+v,\quad \Delta=u-v,\quad
S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3,\quad V=m^2-S_2/2,
$$
$$
X_B=buB+cvC,\qquad Y_B=bu^2B+cv^2C.
$$
原常数三行是
$$
P_0=m^3-\frac32mS_2+\frac12S_3,\qquad
E_0/2=-V-zm-X_B+2Fm,
$$
$$
N_0=Y_B/2+(F-z)V-mX_B+bcuv\ell/2.
\tag{11}
$$
沿第4224项的完整 $Q_{\rm odd}$，置
$$
C_P=\kappa P_2/3+aP_0-N_0,\qquad
\mathcal K=F+z-M,
$$
$$
\mathcal C_0=C_P+\frac{bc\ell}{2}
[u^2+uv+v^2-2m(u+v)]-\kappa Q_{\rm odd}.
$$
其字面原身份为
$$
\boxed{\mathcal C_0=V\mathcal K-3mz^2.}
\tag{12}
$$
(6)给 $\mathcal C_0\in J_\ell$。
由于 $m,z$ 已在整 $\mathcal D=0$ 层付款，
$$
1=\frac{V\mathcal K}{3mz^2}-\frac{\mathcal C_0}{3mz^2}
\tag{13}
$$
分别是 $V$ 和 $\mathcal K$ 的普通逆见证。
两者的付款范围仅为 $J_\ell$。

## 4. 两真实节点不能相等：常数25的完整普通证书

先设
$$
y=\beta,\qquad e_\beta=\gamma-\beta.
$$
由(8)有完整字面式
$$
\frac{\bar E_B}{u}-\frac{\bar E_C}{v}
=\Delta Q_a-e_\beta[v(2-4y-2e_\beta)+4F-2m],
\quad Q_a=-2y^2+2y-a.
\tag{14}
$$
利用(11)定义
$$
\begin{aligned}
N_{\rm rel}&=N_0-yP_0-bc\pi\ell/2
-cv^2(v/2-m)e_\beta,\\
R_{\rm rel}&=E_0/2+cv^2e_\beta-2mN_{\rm rel}/V,\\
C_{\rm rel}&=\mathcal C_0+Vcv e_\beta .
\end{aligned}
$$
在未取商的原环中精确有
$$
\begin{aligned}
N_{\rm rel}&=V(F-z-my),\\
R_{\rm rel}&=V(2y-1)+mz,\\
C_{\rm rel}&=V[F+z-(m-z)y]-3mz^2.
\end{aligned}
\tag{15}
$$
故
$$
U_\beta=\frac{C_{\rm rel}-N_{\rm rel}+3zR_{\rm rel}}{zV}
=7y-1.
$$
同时
$$
H_\beta=p_a(y)+(3y/2-1)Q_a=-\frac12y(2y-1)^2
$$
且
$$
\boxed{25=
U_\beta(-196y^2+168y-25)-686H_\beta.}
\tag{16}
$$
(14)–(16)的全部操作数都已列明，只用旧 $\Delta,u,v,z,V$ 的逆。
它给
$$
1\in J_\ell+(\beta-\gamma).
\tag{17}
$$
具体普通逆由(16)中收集 $e_\beta=-(\beta-\gamma)$ 的系数取得；
其余项逐式返回(8)、(11)、(12)和(6)。
没有取根或约化步骤。下文记
$$
\vartheta=\beta-\gamma
$$
并只在这个已经付款的意义下使用 $\vartheta^{-1}$。

## 5. 实际五行Gram也在本面付款

原五行Gram为
$$
G_5=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s_A&h_G&j_G\\
u&w&h_G&0&\ell\\
v&r&j_G&\ell&0
\end{pmatrix}.
\tag{18}
$$
按 $(A_0,A_2,B,C;A_1)$ 排序，偶块记为 $G_E$，交列为
$c_{\rm odd}=(0,q,w,r)^t$。
没有反 $G_E$ 的多项式身份是
$$
\det G_5=-2p\det G_E-
c_{\rm odd}^t\operatorname{adj}(G_E)c_{\rm odd}.
\tag{19}
$$
另有
$$
\det G_E\big|_{\ell=0}=(uj_G-vh_G)^2,\qquad
uj_G-vh_G=-\frac{uv}{\kappa}\vartheta+
\frac{\ell}{\kappa}(cv-bu).
\tag{20}
$$
$\det G_E-(uj_G-vh_G)^2$ 的实际 $\ell$ 差商是多项式；
第二项按(5)–(6)返回 $\mathcal D,R_\eta,R_k$。
因此
$$
\det G_5\equiv-2p(uj_G-vh_G)^2\pmod{J_\ell}.
\tag{21}
$$
右侧各因子已经普通付款，故 $\det G_5$ 是本面原Gram的真实单位。
(19)–(20)给其全部误差，不能把此结论迁到一般 $\mathcal D=0$ 图。
特别这里 $T_1$ 的even部分仍是 $-2p\epsilon$，没有将其置零。

## 6. 共同节点三次给出完整权重与四个头的付款

设
$$
x_B=\beta-1,\quad x_C=\gamma-1,\quad
h=x_B+x_C,\quad P'=x_Bx_C,\quad n=b+c.
$$
移心后
$$
p_a(1+x)=x^3-\frac32nx-\frac n2.
$$
由实际两节点源定义
$$
r_2=\frac{p_a(\beta)-p_a(\gamma)}{\vartheta}
=h^2-P'-\frac32n,\qquad
r_0=p_a(\beta)-x_Br_2=-hP'-n/2.
\tag{22}
$$
于是
$$
C_h=2hP'+n=-2r_0,\qquad
E_n=n(3h-1)-2h^3=2r_0-2hr_2,
$$
$$
E_\vartheta=\vartheta^2-6n+3h^2=4r_2.
\tag{23}
$$
这些都是 $J_\ell$ 的实际普通组合。

以下全为未取商的多项式身份：
$$
\begin{aligned}
\vartheta^4={}&
\frac n2(72n-45h^2-9h)-\frac{9h}{2}E_n\\
&+E_\vartheta(\vartheta^2+6n-3h^2),\\
h(3n-2h^2)&=n+E_n,\\
n(3h-1)&=2h^3+E_n,\\
\vartheta^2(3h-1)&=
3h^2(h+1)+6E_n+E_\vartheta(3h-1).
\end{aligned}
\tag{24}
$$
依次使用已付 $\vartheta$，再使用新付的 $n$、$h$，
这四行分别普通支付
$$
\boxed{n,\quad h,\quad 3h-1,\quad h+1.}
\tag{25}
$$
没有反 $a=1-n$，也没有把共同节点三次平方自由化。

## 7. 两真实N节点给F和M的完整线性误差

定义
$$
r_{N1}=\frac{n_a(\beta)-n_a(\gamma)}{\vartheta}
=f(h+1)+z/2-\kappa d_2,
$$
$$
r_{N0}=n_a(\beta)-\beta r_{N1}=c_N-f\beta\gamma,
\quad
c_N=\frac{(a+3)F-2am-2M-az}{2}.
\tag{26}
$$
置 $J_N=2P'+n$。直接收项得
$$
fJ_N+n(m-z)=-2(r_{N0}+r_{N1}),\qquad
hJ_N=n(h-1)+C_h.
$$
因此
$$
\boxed{\rho_F=f(h-1)+h(m-z)
=\frac{-2h(r_{N0}+r_{N1})-fC_h}{n}\in J_\ell.}
\tag{27}
$$
另有字面身份
$$
M-M_*^{(0)}=r_{N1}-\rho_F,\qquad
M_*^{(0)}=(1+n+h)m-(h+1/2)z.
\tag{28}
$$
这里没有反 $f=F-m$；当 $f=0$ 或其他尚未付款的头为零时，
(26)–(28)仍是同一个完整原来源。

## 8. 整个h=1面排除，保全部普通误差

这一节证明 $1\in J_\ell+(h-1)$，不先反 $h-1$。
记 $J_1=J_\ell+(h-1)$，以及
$$
r=m-z,\quad H=\beta+\gamma=h+2.
$$
由此前已付分母有
$$
n-1=\frac{E_n+(h-1)(2h^2+2h-1)}{3h-1},
\qquad
r=\frac{\rho_F-f(h-1)}h,
$$
$$
M-\frac32m=r_{N1}-\rho_F+m(n-1)+(h+1/2)r,
$$
$$
\vartheta^2-3=E_\vartheta+6(n-1)-3(h^2-1).
\tag{29}
$$
所以商内的 $n=1,a=0,z=m,M=3m/2,\vartheta^2=3$
每项都有(29)的完整误差。

实际两support矩恒等式是
$$
S_2=\sigma r-n\pi,\qquad
S_3=(\sigma^2-\pi)r-n\sigma\pi.
\tag{30}
$$
置
$$
e_2=S_2+\pi,\quad e_3=S_3+\sigma\pi,\qquad
\sigma_*=\frac{2m^3}{\pi}+3m .
$$
则
$$
e_2=\sigma r-\pi(n-1),\qquad
e_3=(\sigma^2-\pi)r-\sigma\pi(n-1),
$$
$$
\pi(\sigma-\sigma_*)=-2P_0-3me_2+e_3.
\tag{31}
$$
没有倒任何新support差。

为保实际节点和的费用，恒有
$$
M=\frac H2r+\frac{\vartheta}{2\Delta}(\sigma r-2n\pi).
$$
令
$$
\vartheta_*=-\frac{3m\Delta}{2\pi},\qquad
e_M=M-\frac32m,\qquad e_\vartheta=\vartheta-\vartheta_*.
$$
其完整差为
$$
e_\vartheta=\frac{\Delta}{\pi}
\left[-e_M+\frac H2r+
\frac{\vartheta}{2\Delta}(\sigma r-2(n-1)\pi)\right]\in J_1.
\tag{32}
$$
故
$$
A_\Delta=3m^2\Delta^2-4\pi^2
=\frac{4\pi^2}{3}\big[(\vartheta^2-3)
-e_\vartheta(\vartheta+\vartheta_*)\big]\in J_1.
\tag{33}
$$

令 $x=\pi/m^2$；它只用旧 $u,v,m$ 的逆，已为单位。
定义固定整数多项式
$$
\mathcal G_4(x)=4x^4+12x^3-27x^2-36x-12.
$$
精确的来源桥是
$$
\boxed{\mathcal G_4(x)=
-\frac{x^2}{m^4}A_\Delta+
\frac{3x^2}{m^2}(\sigma-\sigma_*)(\sigma+\sigma_*).}
\tag{34}
$$

第二个多项式来自完整 $E_0$ 和(12)。
实际
$$
X_B=\frac H2S_2+
\frac{\vartheta}{2\Delta}\big[(\sigma^2-2\pi)r-n\sigma\pi\big].
$$
设
$$
X_*=-\frac32\pi+\frac34m\sigma,\qquad
V_*=m^2+\pi/2,\qquad e_V=V-V_*=-e_2/2.
$$
没有省略的 $X_B$ 差为
$$
\begin{aligned}
e_X=X_B-X_*={}&
\frac{h-1}{2}S_2+\frac32e_2\\
&+\frac{e_\vartheta}{2\Delta}
 [(\sigma^2-2\pi)r-n\sigma\pi]\\
&+\frac{\vartheta_*}{2\Delta}
 [(\sigma^2-2\pi)r-(n-1)\sigma\pi].
\end{aligned}
\tag{35}
$$
定义
$$
F_E=m-\frac{\pi}{2m}+\frac{3\sigma}{8},\qquad
F_E^*=m\left(\frac{3}{4x}+\frac{17}{8}-\frac x2\right).
$$
由原(11)和(31)有
$$
2m(F-F_E)=E_0/2+e_V-mr+e_X,\qquad
F_E-F_E^*=\frac38(\sigma-\sigma_*).
\tag{36}
$$
再设
$$
C_{P,*}=V_*(F-m/2)-3m^3.
$$
它与实际(12)的差精确为
$$
C_{P,*}-\mathcal C_0
=-e_V(F-m/2)+V(e_M+r)-3mr(z+m).
\tag{37}
$$
于是固定整数三次
$$
\mathcal F_3(x)=-4x^3+5x^2-16x+12
$$
有完整原桥
$$
\boxed{\mathcal F_3(x)=
\frac{16x}{m^3}\left[C_{P,*}-V_*(F-F_E^*)\right]\in J_1.}
\tag{38}
$$
本节没有反 $V_*=m^2(1+x/2)$ 或 $x+2$。

只对(34)、(38)这两个固定整数多项式模5。
记其像为
$$
f_5=x^3+4x+2,\quad
g_5=4x^4+2x^3+3x^2+4x+3,\quad
r_5=x^2+4x+2.
$$
完整短除为
$$
g_5=(4x+2)f_5+2r_5,\qquad
f_5=(x+1)r_5+3x,\qquad
r_5-(x+4)x=2.
\tag{39}
$$
两原次数3、4在模5下保持。固定七列
$$
\mathcal F_3,x\mathcal F_3,x^2\mathcal F_3,x^3\mathcal F_3,
\mathcal G_4,x\mathcal G_4,x^2\mathcal G_4
$$
在系数升幂 $1,x,\ldots,x^6$ 的整数矩阵记为 $\mathsf S_7$。
(39)证明其模5行列式非零，故 $\det\mathsf S_7\in\mathbb Z\setminus\{0\}$。
字面 $\mathsf S_7\operatorname{adj}(\mathsf S_7)e_0
=(\det\mathsf S_7)e_0$ 给固定普通乘子。
把(34)、(38)代入并除这个非零有理常数，得到
$$
\boxed{1\in J_\ell+(h-1).}
\tag{40}
$$
这不是把含 $1/25$ 的整个原系数环映到 $\mathbb F_5$：
只有两个固定整数多项式及其七列整数矩阵在(39)中取模。
(29)–(38)已经给全实际误差，因此(40)保留所有nil厚度。


### 8.1. 整a=0也普通闭，随后支付两个节点值

这一步在(40)之后进行，不与此前的 $h=1$ 排除循环。
(22)给精确身份
$$
(1-h)\beta\gamma-a=r_0-r_2.
\tag{40a}
$$
故 $\beta\gamma\in J_\ell+(a)$，这里 $1-h$ 已经付款。

两份端点证书可直接写出，毋须约化或选一个节点。
记
$$
e_B=\bar E_B/u,\quad
D_B=u(2-2\beta)+4F-2m,\quad
T_B^\flat=D_B+2f\beta+2b_N,
\quad b_N=-f+z/2-\kappa d_2.
$$
由(8)和(7)精确有
$$
2\kappa d_2=\beta D_B-au-e_B,\qquad
nF=\beta T_B^\flat-a(u+z)-e_B-2n_a(\beta).
$$
再用 $M=2F-am-\kappa d_2$ 和
$cv\vartheta=(m-z)\beta-M$，得到
$$
\begin{aligned}
ncv\vartheta={}&
\beta\left[n(m-z)-2T_B^\flat+\frac n2D_B\right]\\
&+a\left[2(u+z)+nm-\frac n2u\right]
+\left(2-\frac n2\right)e_B+4n_a(\beta).
\end{aligned}
\tag{40b}
$$
左侧全由已付因子组成，所以这是
$1\in J_\ell+(a,\beta)$ 的完整普通身份。
交换 $B/C$ 得
$1\in J_\ell+(a,\gamma)$，左侧为 $nbu(\gamma-\beta)$。

具体若这两式写成
$1=L_\beta+\beta U_\beta$、
$1=L_\gamma+\gamma U_\gamma$，其中 $L_\beta,L_\gamma\in J_\ell+(a)$，
则相乘后唯一需处理的项是
$\beta\gamma U_\beta U_\gamma$；
用(40a)除旧 $1-h$ 逐字返回，即得
$$
\boxed{1\in J_\ell+(a).}
\tag{40c}
$$
这个乘积保留全部交厚度，未把 $\beta\gamma=0$ 换成两个约化点。

所以 $a$ 仅在本 $J_\ell$ 面上成为普通单位；
(40a)又支付 $\beta\gamma$，从而分别支付
$\beta,\gamma,B=u\beta,C=v\gamma$。
下节恢复 $n=n_h$ 后，
$(1-h)R_\beta=1-n_h$ 及 $n-n_h$ 的原误差
还支付纯因子 $2h^2+2h-1$。
这些付款均不迁到一般 $\mathcal D=0$ 图。

## 9. n、F、M的最终恢复与实际差

现在 $h-1$ 已在整个 $J_\ell$ 上付款。
置
$$
n_h=\frac{2h^3}{3h-1},\qquad
F_*=\frac{hz-m}{h-1},\qquad
M_*=(1+n_h+h)m-(h+1/2)z.
$$
其三个真实差为
$$
\boxed{
n-n_h=\frac{E_n}{3h-1},\quad
F-F_*=\frac{\rho_F}{h-1},\quad
M-M_*=r_{N1}-\rho_F+m(n-n_h).}
\tag{41}
$$
所有 $d_2,h_G,j_G,s_A$ 和同一 $\mathsf D$ 均由(3)随这些实际差移动。
不先把 $M$ 改成 $M_*$ 而遗失真实 $D1/2$ 的trace费用。

## 10. 两纯参数与每个分母的实际付款

令
$$
Z=z/m,\qquad
f_h=\frac{hZ-1}{h-1},\qquad
M_h=1+n_h+h-(h+1/2)Z,
$$
$$
k_h=f_h+Z-M_h,\qquad
v_h=\frac{3Z^2}{k_h},\qquad
s_1=1-Z,\quad s_2=2-2v_h,\quad s_3=4-6v_h,
$$
$$
j_h=n_hs_2-s_1^2,\qquad
\sigma_h=\frac{n_hs_3-s_1s_2}{j_h},\qquad
\pi_h=\frac{s_1s_3-s_2^2}{j_h},\qquad
d_u=\sigma_h^2-4\pi_h.
\tag{42}
$$
这些不是通过任选根所得的参数化。下面逐项给它们在原环的父操作数。

首先由(41)，
$$
\frac Fm-f_h=\frac{\rho_F}{m(h-1)},\qquad
\frac Mm-M_h=\frac{r_{N1}-\rho_F}{m}+n-n_h.
$$
所以 $\mathcal K/m-k_h$ 有实际源。
$\mathcal K/m$ 已由(13)付款，因此 $k_h$ 在 $J_\ell$ 上普通可逆。
若
$$
\varepsilon_k=\mathcal K/m-k_h,\qquad v_{\rm act}=V/m^2,
$$
则
$$
v_{\rm act}-v_h=
\frac{\mathcal C_0/m^3-v_{\rm act}\varepsilon_k}{k_h}.
\tag{43}
$$
从而
$$
s_{2,\rm act}=S_2/m^2,\quad s_{3,\rm act}=S_3/m^3
$$
的真实误差为
$$
s_{2,\rm act}-s_2=-2(v_{\rm act}-v_h),\qquad
s_{3,\rm act}-s_3=2P_0/m^3-6(v_{\rm act}-v_h).
\tag{44}
$$

实际恒等式
$$
j_{\rm act}=n s_{2,\rm act}-s_1^2=\frac{bc\Delta^2}{m^2}
\tag{45}
$$
把 $j_h$ 普通付款：其差
$j_{\rm act}-j_h=n(s_{2,\rm act}-s_2)+(n-n_h)s_2$
完全由(41)、(44)返回。
实际两个support矩还给
$$
j_{\rm act}\frac{\sigma}{m}=n s_{3,\rm act}-s_1s_{2,\rm act},
\qquad
j_{\rm act}\frac{\pi}{m^2}=s_1s_{3,\rm act}-s_{2,\rm act}^2.
$$
因此，记 $\varepsilon_j=j_{\rm act}-j_h$，
$$
\begin{aligned}
j_h\left(\frac{\sigma}{m}-\sigma_h\right)
={}&n s_{3,\rm act}-n_hs_3-s_1(s_{2,\rm act}-s_2)
-\varepsilon_j\sigma/m,\\
j_h\left(\frac{\pi}{m^2}-\pi_h\right)
={}&s_1(s_{3,\rm act}-s_3)
-(s_{2,\rm act}-s_2)(s_{2,\rm act}+s_2)
-\varepsilon_j\pi/m^2.
\end{aligned}
\tag{46}
$$
这两行分别把 $\pi_h$ 和 $d_u$ 付款到旧实际单位
$uv/m^2$、$\Delta^2/m^2$，后者的误差使用平方差：
$$
\frac{\Delta^2}{m^2}-d_u
=\left(\frac{\sigma}{m}-\sigma_h\right)
 \left(\frac{\sigma}{m}+\sigma_h\right)
-4\left(\frac{\pi}{m^2}-\pi_h\right).
\tag{47}
$$
没有把分母的Norm当物理单位。

为固定一个完全明确的纯支持，定义以下实际多项式，而不依赖任何因式猜测：
$$
D_h=3h-1,\quad N_h=2h^3,\quad
M_N=2D_h(1+h)+2N_h-D_h(2h+1)Z,
$$
$$
\begin{aligned}
K_N&=2D_h(hZ-1)+2D_h(h-1)Z-(h-1)M_N,\\
V_N&=6D_h(h-1)Z^2,\\
S_{2N}&=2K_N-2V_N,\qquad S_{3N}=4K_N-6V_N,\\
J_N&=N_hS_{2N}-D_hK_N(1-Z)^2,\\
\Sigma_N&=N_hS_{3N}-D_h(1-Z)S_{2N},\\
\Pi_N&=D_h[(1-Z)S_{3N}K_N-S_{2N}^2],\\
D_{uN}&=K_N\Sigma_N^2-4\Pi_NJ_N.
\end{aligned}
\tag{48}
$$
此处 $J_N$ 是(48)的纯多项式，区别于第7节只在该节使用的节点收项记号。
各分数精确为
$$
k_h=\frac{K_N}{2D_h(h-1)},\quad
v_h=\frac{V_N}{K_N},\quad
j_h=\frac{J_N}{D_hK_N},\quad
\sigma_h=\frac{\Sigma_N}{J_N},\quad
\pi_h=\frac{\Pi_N}{K_NJ_N},\quad
d_u=\frac{D_{uN}}{K_NJ_N^2}.
\tag{49}
$$
故可以固定
$$
\boxed{S=h(h-1)(h+1)(3h-1)\,Z\,(2h^2+2h-1)K_NJ_N\Pi_ND_{uN}.}
\tag{50}
$$
(24)、(40)、第8.1节及(43)–(49)逐因子支付 $S$。
原图没有删掉任何未知参数零纤维；(50)每个因子为零的整面
都是上述原普通见证已经排除的面。
其他尚未付款的纯 $(h,Z)$ 多项式不能从 $S$ 外自行剥除。

## 11. 初始自由八维模型与全部实际D/trace

令
$$
R_\beta=h^2+h+1-\frac32n_h
=\frac{2h^2+2h-1}{3h-1},\qquad
d_\beta=\frac{3h^2(h+1)}{3h-1}.
\tag{51}
$$
在纯基
$$
\mathscr B=\mathbb Q[h,Z,S^{-1}]
$$
上，先取
$$
\boxed{
\mathscr A_8=
\mathscr B[m^{\pm1},\kappa^{\pm1}][U,Y,\Theta]\big/
\left(
U^2-\sigma_hU+\pi_h,\ 
Y^2-(h+2)Y+R_\beta,\ 
\Theta^2
\right).}
\tag{52}
$$
三个关系均首一，故初始基
$$
1,U,Y,UY,\Theta,U\Theta,Y\Theta,UY\Theta
$$
给相对自由秩八。
这条结论在加入原余源之前成立。
它不声称加入余源后仍自由，也不声称 $(h,Z)$ 基有限、
物理位置有限或全原图为空。

恢复
$$
u=mU,\quad v=m(\sigma_h-U),\quad
\beta=Y,\quad\gamma=h+2-Y,
$$
$$
b=\frac{1-Z-n_h(\sigma_h-U)}{2U-\sigma_h},\qquad
c=\frac{n_hU-(1-Z)}{2U-\sigma_h},\qquad a=1-n_h.
\tag{53}
$$
这些分母不引入根选择。模首一关系，
$$
U(\sigma_h-U)=\pi_h,\qquad
(2U-\sigma_h)^2=d_u,\qquad
(2Y-h-2)^2=d_\beta.
\tag{54}
$$
所以 $u,v,u-v,\beta-\gamma$ 的逆均可由(54)写成初始八维代数中的多项式。
另外
$$
b+c=n_h,\qquad bu+cv=m(1-Z),\qquad
bc=\frac{j_h}{d_u}.
\tag{55}
$$
最后一式由
$\sigma_hs_1-n_h\pi_h=s_2$
及(42)直接得到。
故 $b,c$ 各有普通逆，旧
$bcuv(u-v)^2=m^4j_h\pi_h$
也保真实付款。

必须使用
$$
B_{\rm act}=uY,\qquad C_{\rm act}=v(h+2-Y),\qquad
M_{\rm act}=bB_{\rm act}+cC_{\rm act},
$$
$$
F=mf_h,\quad z=mZ,\quad p=z/\kappa,\quad\ell=0,
$$
$$
d_2=\frac{2F-am-M_{\rm act}}{\kappa},\quad
h_G=\frac{B_{\rm act}-au}{\kappa},\quad
j_G=\frac{C_{\rm act}-av}{\kappa},\quad
s_A=\frac{d_2-ap-bh_G-cj_G}{\kappa}.
\tag{56}
$$
特别保留实际匹配行
$$
R_M=M_{\rm act}/m-M_h.
\tag{57}
$$
不能在(56)形成真实 $D$ 前就把 $M_{\rm act}$ 改成 $mM_h$。
按(56)，$F=\tau(\mathsf D1)/2$ 是字面身份，全部原trace随动。

令 $\delta_\times=m\Theta$，按第4224项和一般六低源稿的同一实际
$\alpha,\beta_{\rm odd}$ 定义 $q_0,w_0,r_0,n_0$，再取
$$
w=w_0\delta_\times,\quad r=r_0\delta_\times,\quad
\nu=n_0\delta_\times,\quad q=q_0\delta_\times/\kappa.
\tag{58}
$$
这是(5)的实际普通恢复；全部系数按(53)–(56)求值。
它不把尚存的第三odd兼容条件删去。
完整十五行
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C)
\tag{59}
$$
仍由(2)–(4)的同一 $D,\tau$ 形成并保留，
并加入(57)及实际germ/固定 $K$ 条件。
特别 $N_2=B_N(T_0,T_2)+N(T_1)$，
$T_1=-2p\epsilon+$ nil项，不能删除 $N(T_1)$。

回到原环时，(52)两个非nil首一关系也有具体原费用。
用实际 $U=u/m,Y=\beta$，记
$\varepsilon_\sigma=\sigma/m-\sigma_h$、
$\varepsilon_\pi=\pi/m^2-\pi_h$，则
$$
q_U=U^2-\sigma_hU+\pi_h
=\varepsilon_\sigma U-\varepsilon_\pi,
$$
$$
q_Y=Y^2-(h+2)Y+R_\beta
=r_2+\frac32(n-n_h),\qquad
\Theta^2=\frac{\mathcal D}{\kappa m^2}.
\tag{60}
$$
其系数均在前文给出普通来源。
这同时保留两个有序support根、两个有序节点比值的根和整个odd平方零厚度。

## 12. 一条真实非零纯基必要曲线，不反新头

以下四个纯系数都允许为零：
$$
\begin{aligned}
L_c&=2M_h-(h+2)(1-Z),\\
K_c&=\sigma_h(1-Z)-2n_h\pi_h,\\
A_c&=(h+1)(R_\beta-h-2),\\
B_c&=4f_h-2-(h+1)\sigma_h .
\end{aligned}
\tag{61}
$$
令
$$
D_u=2U-\sigma_h,\qquad D_\beta=2Y-h-2,\qquad
P_M=L_cD_u-K_cD_\beta.
$$
在(52)模型中，实际 $M$ 的定义(53)–(57)给
$$
P_M=-2D_uR_M.
\tag{62}
$$
真实mean差则给
$$
\mathcal E_-=\frac1m\left(\frac{\bar E_B}{u}-\frac{\bar E_C}{v}\right)
=A_cD_u+B_cD_\beta .
\tag{63}
$$
这里同一 $d_2$ 项在差中精确取消，不要求先令 $R_M=0$。

为把两个首一关系的费用也显示出来，在尚未取它们商时，
按(53)暂保实际 $D_u^{-1}$，有精确式
$$
P_M=-2D_uR_M+2n_hq_UD_\beta,\qquad
\mathcal E_-=A_cD_u+B_cD_\beta-2D_uq_Y.
\tag{64}
$$
第二式使用
$(1-h)R_\beta=1-n_h$，
所以没有额外节点常数费用。
第一式仅使用 $U(\sigma_h-U)=\pi_h-q_U$。

因此纯基有理式
$$
C(h,Z)=A_cK_c+B_cL_c
$$
有完整 ordinary 身份
$$
\boxed{
C(h,Z)=\frac{K_c}{D_u}\mathcal E_-
-2B_cR_M+\frac{2n_hB_cD_\beta}{D_u}q_U+2K_cq_Y.}
\tag{65}
$$
$D_u$ 的逆对应原 $(u-v)/m$，只用旧付款；
$K_c,L_c,A_c,B_c$ 任一头都没有被倒置。
结合(8)、(41)、(46)、(60)，(65)返回原 $J_\ell$，
其系数只依赖实际操作数和已付分母。

一个明确的纯多项式为
$$
\boxed{\mathfrak C(h,Z)=
(3h-1)^2(h-1)K_NJ_N\,C(h,Z)\in\mathbb Q[h,Z].}
\tag{66}
$$
(48)–(49)显示这个乘数确实清除全部分母，且仅由(50)的已付因子构成。

为证明(66)不是零多项式，只在定义环境作有理点手算。
在 $(h,Z)=(1/2,1)$ 有
$$
(n_h,f_h,M_h,k_h,v_h,j_h,\sigma_h,\pi_h,d_u)
=(1/2,1,1,1,3,-2,7/2,8,-79/4),
$$
$$
(K_c,L_c,A_c,B_c)=(-8,2,-9/4,-13/4),
\quad C(1/2,1)=23/2.
$$
同时
$$
K_N=-1/2,\quad J_N=1/2,\quad
\Pi_N=-2,\quad D_{uN}=79/32,
$$
所以所有(50)支持都非零，并且
$$
\mathfrak C(1/2,1)=23/64\ne0.
\tag{67}
$$
这个点不是声称原物理解；它只证明定义多项式的非恒零性。
(66)是本面新的必要纯基关系，不由此断言共同支撑零维或空。

## 13. 原十五行、高PN、所有尺度和nil的普通回填范围

为精确界定(52)–(66)的原来源，原坐标先作以下可逆有理改写：
$h=\beta+\gamma-2$、$Z=z/m$、$U=u/m$、$Y=\beta$、
$\Theta=\delta_\times/m$ 保持为实际坐标；
$b,c$ 由原
$b+c=n$、$bu+cv=m-z$
按旧 $\Delta$ 恢复。
随后只替换(41)和(46)已经给出费用的
$n,F,\sigma/m,\pi/m^2$。
其中 $v=m(\sigma/m-U)$，$B=uY$、$C=v(h+2-Y)$，
故它们的差、进而 $M=bB+cC$ 的差均有字面操作数。
$M_{\rm act}/m-M_h$ 按(57)保留为原源，不作为虚构定义。

对每个实际多项式 $H$ 和固定次序的这些替换，用有限望远镜
$$
H(\mathbf x)-H(\mathbf x^*)=
\sum_i\big[H(\mathbf x^{(i-1)})-H(\mathbf x^{(i)})\big].
\tag{68}
$$
每一项是该已显示参数差的实际多项式差商。
对逆元只用两端均已付款的字面式
$$
d^{-1}-(d^*)^{-1}=-(d-d^*)/(dd^*).
\tag{69}
$$
这里操作数是(2)–(4)、(8)、(42)、(53)–(58)实际给定的有理表达式，
不是仅列一个抽象规则名。
例如 $v-v^*=m\varepsilon_\sigma$，
$C-C^*=(v-v^*)(h+2-Y)$；
$h_G,j_G,d_2,s_A$ 的差逐个由(3)、(56)的两端实际值相减。
odd恢复另保
$$
\begin{aligned}
w-w^*&=(w_0-w_0^*)\delta_\times+uR_k,\\
r-r^*&=(r_0-r_0^*)\delta_\times+vR_k,\\
\kappa(q-q^*)&=(q_0-q_0^*)\delta_\times+R_\eta+zR_k,
\end{aligned}
\tag{70}
$$
$\nu$ 的同式也由(5)给出。
星号的旧三minor左逆系数按(53)–(56)求值；
其分母仅旧已付单位，并由(54)–(55)及(68)–(69)支付实际像。
没有新增单minor逆。

(60)、(68)–(70)把(59)十五个真实来源和(57)匹配行完整返回。
相反，原满足 $J_\ell$ 的点或非约化代数在已付支持上给出(52)的实际坐标，
并满足所有这些原余源。
因此这是有完整费用的必要原恢复模型；没有把仅点集的参数化冒充整环等价。

尺度方面，本文保留实际 $m,\kappa$ 为Laurent参数。
将原五行共同除以 $m$ 只是同一实际Gram/D的单位运输：
$$
\mathsf D\longmapsto\mathsf D/m,\quad
\boldsymbol d\longmapsto\boldsymbol d/m,\quad F\longmapsto F/m,
$$
$$
P(Q/m)=m^{-3}P(Q),\qquad
N_{\mathsf D/m}(Q/m)=m^{-3}N_{\mathsf D}(Q),\qquad
\boldsymbol E\longmapsto m^{-2}\boldsymbol E.
\tag{71}
$$
$\kappa$ 和原trace未被随意置1，也没有选择平方根。
固定 $K$、各germ尺度和原位置方程继续随实际参数保留，
不将(71)解释为可自由选择另一条物理曲线。

最后，所有更高原来源仍在。
第4224项的同一实际 $Q=Y_{\rm even}+\omega\epsilon$ 给完整十六/十一系数及odd费用；
其 $H_iH_j$ 平方关系仍保
$$
\kappa H_iH_j-\mathcal D O_iO_j\in I.
\tag{72}
$$
在本文的 $\Theta^2=0$ 环中不能据此删去单个 $H_i$ 或 $\Theta$。
也不能用只到二阶的Gram恢复代替真实 $T_3,T_4,T_5$、固定 $K$ 或全部高PN。

以上完整八维桥及全部费用继续保留。
下一节由两个实际mean再作一次有完整普通误差的唯一恢复，
将本篇统一结论收紧为相对四维；没有重算或撤回此前正确身份。

## 14. 两真实mean的和唯一恢复Y，完整降到相对自由四维

这一节只接前文同一 $J_\ell$ 和同一实际 $D/F$；
不另开条件分支，也不反一个未知头。
沿(61)记 $H=h+2$、$l=h+1$，定义纯函数
$$
T_h=\sigma_h(R_\beta-H)+\frac{4f_h+2h-2Z}{l}.
\tag{73}
$$
$l$ 已由(24)在整个本面付款。

### 14.1. 未取两个首一商的原mean误差

令
$$
\mathcal E_+=\frac1m\left(\frac{\bar E_B}{u}+\frac{\bar E_C}{v}\right).
$$
仍使用(56)的 $M_{\rm act}$，而不是预先改成 $mM_h$。
从(26)、(28)、(41)可直接验证，在这些已恢复的偶参数中
$$
r_{N1}/m=R_M
$$
是字面身份。
又因
$$
-2Y^2+2Y-a=(h+1)(R_\beta-2Y)-2q_Y
$$
及对 $H-Y$ 的同式，完整mean和精确给
$$
\boxed{\mathcal E_+=l(T_h-D_uD_\beta)+4R_M-2\sigma_hq_Y.}
\tag{74}
$$
这里没有漏去 $d_2$ 的 $R_M$ 费用；系数4正由同一trace得到。

因此
$$
e_T=D_uD_\beta-T_h=
\frac{4R_M-2\sigma_hq_Y-\mathcal E_+}{l}\in J_\ell.
\tag{75}
$$
全部实际 $n,F,\sigma,\pi$ 尚未恢复时的差
已由(41)、(43)–(47)、(60)、(68)–(70)给出；
(74)是该明确恢复层的字面式，不冒充未加这些费用的原式。

由
$D_u^2=d_u+4q_U$，设
$$
Y_*=\frac12\left(H+\frac{T_hD_u}{d_u}\right).
$$
则有完全有限的普通恢复
$$
\boxed{Y-Y_*=
\frac{D_ue_T-4q_UD_\beta}{2d_u}.}
\tag{76}
$$
只反旧 $d_u$。这保留两种 $U$ 共轭根，没有单选一个 $Y$ 根；
$Y$ 由实际mean和与 $U$ 的同一配对唯一确定。

### 14.2. 新支持有实际父值，三个纯基条件全部普通返回

$D_u,D_\beta$ 已分别对应旧实际 $\Delta/m$ 和已付节点差，
所以
$$
1=T_h(D_uD_\beta)^{-1}+e_T(D_uD_\beta)^{-1}
\tag{77}
$$
是 $T_h$ 的普通付款。
独立原坐标的 $D_u,D_\beta$ 与此恢复层的像之间，
仍按(60)、(68)–(69)保两端实际费用。

一个明确的多项式分子为
$$
\begin{aligned}
T_N={}&(h-1)(h+1)\Sigma_N
 [\,2h^2+2h-1-(h+2)(3h-1)\,]\\
&+(3h-1)J_N
 [\,4(hZ-1)+(2h-2Z)(h-1)\,],
\end{aligned}
$$
$$
T_h=\frac{T_N}{(3h-1)(h-1)(h+1)J_N}.
\tag{78}
$$
因此只增加已经由(77)支付的支持
$$
S_4=ST_N.
\tag{79}
$$
没有通过未知Norm或新的单头来反 $T_h$。
在(67)同一纯定义点，$T_h=-13/4$、$T_N=39/64$；
故此前非零必要曲线见证也落在这份新支持上。

三个纯 $(h,Z)$ 必要式定义为
$$
Q_0=T_h^2-d_ud_\beta,\qquad
G_M=L_cd_u-K_cT_h,\qquad
G_E=A_cd_u+B_cT_h.
\tag{80}
$$
它们有如下实际普通身份：
$$
\begin{aligned}
Q_0={}&-e_T(T_h+D_uD_\beta)
+4q_Ud_\beta+4d_uq_Y+16q_Uq_Y,\\
G_M={}&D_uP_M-4L_cq_U+K_ce_T,\\
G_E={}&D_u(\mathcal E_-+2D_uq_Y)-4A_cq_U-B_ce_T .
\end{aligned}
\tag{81}
$$
其中 $P_M,\mathcal E_-$ 仍是(64)的完整原对象。
因而(80)的所有分母只沿(50)、(78)清除，其分子普通属于原 $J_\ell$。
不把这些必要分子倒置，也不凭三式数量断言零维。

此前的非零必要曲线保留为同一来源：
$$
d_u C(h,Z)=K_cG_E+B_cG_M.
\tag{82}
$$
所以(66)并未被撤回或重算，也不被误记成额外独立条件。

### 14.3. 精确的相对自由四维范围与双向误差

在
$$
\mathscr B_4=\mathbb Q[h,Z,S_4^{-1}]
$$
上，改用初始代数
$$
\boxed{
\mathscr A_4=
\mathscr B_4[m^{\pm1},\kappa^{\pm1}][U,\Theta]/
(U^2-\sigma_hU+\pi_h,\ \Theta^2).}
\tag{83}
$$
它的初始自由基为
$$
1,U,\Theta,U\Theta.
$$
在(53)、(56)、(58)的同一实际恢复中只把
$Y$ 改成(76)的 $Y_*$，
依旧先形成 $B_{\rm act},C_{\rm act},M_{\rm act},d_2,s_A,\mathsf D,F$，
再保留全十五原值和匹配行。
加入的纯行(80)都是(81)所返的原来源。

反向也没有丢旧 $Y$ 首一关系。
把 $Y_*$ 代入，其字面余式是
$$
q_Y(Y_*)=
\frac{Q_0}{4d_u}+\frac{T_h^2}{d_u^2}q_U.
\tag{84}
$$
而
$$
q_Y(Y)-q_Y(Y_*)=(Y-Y_*)(Y+Y_*-H).
$$
所以(76)、(84)是旧八维模型和新四维模型的实际普通双向桥。
(52)中两种节点比值的根通过同一实际 $U$ 的两个根保留，
没有约化、平方自由化或选择一个几何根。

实际 $M$ 匹配和两个mean的返回也可在新模型直接核对：
$$
2d_uR_M+G_M=2n_hT_hq_U,
$$
$$
\mathcal E_-=
D_u\left(\frac{G_E}{d_u}-2q_Y(Y_*)\right),
$$
$$
\mathcal E_+=-\frac{4lT_h}{d_u}q_U+
4R_M-2\sigma_hq_Y(Y_*).
\tag{85}
$$
这些式子再次显示，$M_{\rm act}$ 从未被静默改成 $mM_h$。

在尚未加(80)前，(83)是初始自由四维代数；
加入实际余源后只称其商，不强称仍自由。
例如 $\beta\gamma$ 在新初始代数中的值是
$R_\beta-q_Y(Y_*)$；
它在加入(84)的原来源后才按前文付款。
形成全十五值和真实 $D$ 不需要预先反此量，
不能为保持“初始自由四维”的字面声称另加未知根分量局部化。

$Y-Y_*$ 对每个原式的影响按(68)增加一项有限差商，
逆元仍用(69)的两个实际操作数。
原 $\Theta^2=\mathcal D/(\kappa m^2)$、所有odd恢复费、
$T_1=-2p\epsilon+$ nil项、全部高PN及 $H_iH_j$ 厚度始终保留。
相对四维只计此规范代数，不计原物理位置、germ额外坐标、
$m,\kappa$ 自由尺度或未证明有限的纯 $(h,Z)$ 基。
任意另加的物理位置局部化也不能被无条件算进这一“自由四维”陈述。

本文到这里完成一个统一原恢复结论：
整个 $\mathcal D=\ell=0$ 面的新条件单位、
两个纯参数和完整原费用下的初始相对四维模型，
以及非零纯基必要曲线和(80)三个真实相容式。
本篇没有任何新的数学调用或FIRST；
整个 $\mathcal D=\ell=0$ 面及一般311均仍未被本文宣布排空。
