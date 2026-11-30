# R150：真实 P15 的系数单位与全位置—theta 核心长度至多960

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确结论与范围

本篇继续原三邻 K4、u0、零点分歧的实际五列图。已有完整位置—eta商的 QQ 长度至多16；真实三个邻点随后必须作为同一个三次式的全部有序根保留。本文从一条实际原最高系数 P15 得到新的结论：

1. 它的同 theta 多项式 $\Phi_{15}$ 次数至多10，全部 theta 系数在真实位置底环上生成单位理想；
2. 即使最高项在某分量消失，乃至高次项只有幂零系数，也可用有限普通单项除法准备成单位多项式乘首一式；
3. 全部真实位置及三个有序邻根、再加同 theta 的必要核心，是有限 Artin QQ 商，长度至多
   $$
   \boxed{16\cdot6\cdot10=960.}
   $$
   所有原头零、重数和幂零都保留。

不是把 primitive polynomial 在任意底环上误称首一，也不称整个核心是自由960维。原其余方程只会再取商；但共同 $\lambda_{\rm sc}$ 三次尺度与自由 $\gamma_w$ 尺度另行保留，本篇不把这个必要核心界冒称完整 ISP 已完成或分歧图已排空。

全文是纯证明。数学程序、导入、试跑、factor/rank/gcd与 FIRST 均0次。

## 2. 依赖及有限位置底环

依赖以下完整原来源：

- [全 E8 位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [原 E8 两行的实际完整首一二次必要式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-E8-two-row-first-entire-monic-position-quadratic.md)，实际3988全部注册目标已返回，完整degree8块保留，不重跑；
- [整 eta 位置商及十六维界](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-entire-eta-position-quotient-and-sixteen-dimensional-bound.md)，final blob75a0af24fb0758437784573710b05e7e42dc3fce；
- [真实 D 列支付 eta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-eta-unit-from-true-D-column-and-common-scale.md)，final blob94ba02cc70165e6babed61e2ce43a70b084b1cb6；
- [完整三 polar、权及 theta 原恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-polar-theta-parameter-and-original-twenty-seven-return.md)，blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8；
- [四个无 D 尺度的真 theta 原系数](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-four-scale-free-theta-original-coefficients.md)，blob ebfddbdb441d2e12c5363a3c73184b809783af1e。

具体地，先在整个 $K_8=\mathbb Q[s]/(E_8)$ 上保两行
$$
L_0=\mathsf A+\mathsf B\eta,\qquad
L_2=\mathsf C+\mathsf D\eta
$$
及真实三次的最高系数 $h_\omega$ 单位，形成
$$
C=K_8[\omega,h_\omega^{-1},\eta]/(L_0,L_2).
\tag{1}
$$
上述十六维稿已用整个 monic 二次位置式、全头理想及有限 Fitting/幂零处理证明
$$
\dim_{\mathbb Q}C\le16.
\tag{2}
$$
它没有把某个单头在裸环上反演。本文只使用其完整已证结论和原来源。

真实 eta 已付款，故可再取 $C[\eta^{-1}]$。这是一个有限 Artin 代数的实际旧单位局部化，QQ长度不会增加；不是先反一个未知参数范数来删除图。

## 3. 三个真实邻根：完整六生成环境及非自由商范围

由原活动四次除去同一个 D 因子，真实邻位置三次在本帧写为
$$
g(T)=T^3+g_2T^2+g_1T+g_0.
$$
首一化只除已付 $h_\omega$；没有取一个复根或只挑一个不可约因子。

令
$$
B_{\rm spl}
=C[t_A,t_B]\big/
\left(
g(t_A),\
t_B^2+(g_2+t_A)t_B+g_1+g_2t_A+t_A^2
\right),
\tag{3}
$$
并定义
$$
t_C=-g_2-t_A-t_B.
$$
两个关系分别对 $t_A,t_B$ 首一，度数3、2，所以(3)在 C 上准确自由六生成，基可取
$$
1,t_A,t_A^2,t_B,t_At_B,t_A^2t_B.
$$
完整普通长除法给
$$
g(T)=(T-t_A)
 [T^2+(g_2+t_A)T+g_1+g_2t_A+t_A^2]+g(t_A),
$$
再对 $t_B$ 除第二式，得到
$$
g(T)=(T-t_A)(T-t_B)(T-t_C)
\tag{4}
$$
模(3)的准确理想身份。没有删掉重复根可能带来的厚度。

原支撑真实不同，给
$$
t_i,\quad t_i-t_j\quad(i\ne j)
\tag{5}
$$
的旧单位；各 $\kappa_i$、实际极式系数和其它纯位置单位，也沿已刊原 Lagrange/五列回返保留。特别不反 $t_i-1$，因为它对应原 affine 无穷远的合法位置。

对(3)施(5)以及真实匹配的其它纯位置条件，只是对有限 Artin QQ 代数取局部化和商。即使得到的商已不再对 C 自由，也仍有
$$
\dim_{\mathbb Q}B\le
\dim_{\mathbb Q}B_{\rm spl}\le6\cdot16=96.
\tag{6}
$$
这里 B 始终保整个有序三根模型；不以“泛型六个排列”替代(3)的真实首一证明。

在 B 中，三个
$$
\ell_i=c_i\kappa_i
$$
由同一个实际 E* 极式恢复，全部为旧单位。真实匹配给
$$
\ell_A+\ell_B+\ell_C=0,\qquad
\ell_Ak_A+\ell_Bk_B+\ell_Ck_C=\eta,
\quad k_i=[t^5]f_i.
\tag{7}
$$
若先在未施这些匹配的参数环工作，须把(7)的完整原误差保到第6节。将其作为纯位置关系取商不增加(6)。

## 4. 同一个真 P15 多项式

为缩短显示，记
$$
a=\ell_A,\quad b=\ell_B,\quad c=\ell_C,\quad a+b+c=0.
$$
这些不是原四个 trace 权。所有 a、b、c、eta 都是在准确原图已付的单位。

同 theta 的原恢复给
$$
\mathcal J=a\theta^2+2c\theta+b,\qquad
\mathcal L=a\theta+b,
$$
$$
V_A=a\theta(\theta-1),\quad
V_B=b(1-\theta),\quad V_C=c\theta,
$$
$$
R_A=(a+2b)\theta-b,\quad
R_B=a\theta-2a-b,\quad R_C=a\theta-b,
$$
$$
q_A=R_BR_C,\quad q_B=R_AR_C,\quad q_C=-R_AR_B.
\tag{8}
$$

令
$$
A_5=\sum_iq_ik_i,\quad
B_{10}=\sum_iq_iV_ik_i^2,\quad
C_{15}=\sum_iq_iV_i^2k_i^3 .
$$
真正原多项式是
$$
\boxed{
\Phi_{15}=
2\mathcal L^4C_{15}
-3\mathcal J\mathcal L^2A_5B_{10}
+\mathcal J^2A_5^3\in B[\theta].
}
\tag{9}
$$
次数至多10。它不是任取的必要多项式：已刊完整普通来源为
$$
\boxed{
\Phi_{15}
=\frac{8\mathcal J^2\mathcal L^6}{\lambda_{\rm sc}^3}
\left([\widehat F_P]_{15}-\epsilon_0^3\right).
}
\tag{10}
$$
$\epsilon_0$ 的全部三次厚度与原帧 Sym15 变换均保留。

## 5. 在形式 L=0 的评价是系数付款，不是新物理面

在多项式环中取形式常数
$$
\theta_0=-b/a.
$$
这是一个系数评价泛函。它不宣称原允许图含 $\mathcal L=0$，也不把这个被原单位排除的位置当作一个待审的物理解。

由(8)逐项得到
$$
\mathcal L(\theta_0)=0,\qquad
\mathcal J(\theta_0)=-3bc/a,
$$
$$
R_A(\theta_0)=2bc/a,\quad
R_B(\theta_0)=2c,\quad R_C(\theta_0)=-2b,
$$
$$
\boxed{
(q_A,q_B,q_C)(\theta_0)
=-\frac{4bc}{a}(a,b,c).
}
\tag{11}
$$
用(7)准确有
$$
A_5(\theta_0)=-4bc\eta/a.
$$
(9)的前两项含 $\mathcal L$，所以
$$
\boxed{
K_\theta:=\Phi_{15}(\theta_0)
=-\frac{576\,b^5c^5\eta^3}{a^5}.
}
\tag{12}
$$
这是 B 的单位，逆只用原 a、b、c、eta及非零有理常数。

若
$$
\Phi_{15}=\sum_{j=0}^{10}F_j\theta^j
$$
允许最高系数为零，则(12)直接给
$$
\boxed{
1=\sum_{j=0}^{10}
 \frac{\theta_0^j}{K_\theta}F_j.
}
\tag{13}
$$
这是真正全部系数的普通单位组合。没有从某一个最高系数非零、泛域计算或 reduced 纤维长度推出(13)。

同样，定义普通差商
$$
Q_\theta=
\frac{\Phi_{15}(\theta)-\Phi_{15}(\theta_0)}
     {\theta-\theta_0}\in B[\theta],
$$
便有
$$
\Phi_{15}=K_\theta+\frac{\mathcal L}{a}Q_\theta.
\tag{14}
$$
(14)是多项式差商，不反 $\theta-\theta_0$。

## 6. 系数付款在未取匹配商前的完整误差

为了把(13)接回原 E* 和原矩，而非仅在匹配商里声称单位，记
$$
E_\ell=a+b+c,\qquad
E_\eta=ak_A+bk_B+ck_C-\eta .
$$
真实原 E* 极式系数记为 $H_j$；它们不是原十一 H 梯度的同名系数。沿实际定义，
$$
E_\ell=H_0/H_4,\qquad
E_\eta=(H_5-\eta H_4)/H_4,
\tag{15}
$$
并保已刊位置/邻值恢复的有限差商。两误差都有原低 jet、真实 E* 与 eta定义来源。

在尚未施 $E_\ell=E_\eta=0$ 的环里，令
$$
J_0=\mathcal J(\theta_0),\quad A_0=A_5(\theta_0),\quad
J_*=-3bc/a,\quad A_*=-4bc\eta/a.
$$
逐项代入(8)得
$$
J_0-J_*=(b/a)E_\ell,
$$
$$
A_0-A_*=
E_\ell U_A-\frac{4bc}{a}E_\eta,
$$
$$
U_A=4bk_A+\frac{4b^2}{a}k_B
       +\frac{8bc-4bE_\ell}{a}k_C.
\tag{16}
$$
再用完整差幂
$$
\begin{aligned}
J_0^2A_0^3-J_*^2A_*^3
={}&(J_0-J_*)(J_0+J_*)A_0^3\\
&+J_*^2(A_0-A_*)
     (A_0^2+A_0A_*+A_*^2)
\end{aligned}
\tag{17}
$$
得到
$$
\Phi_{15}(\theta_0)=K_\theta+M_\ell E_\ell+M_\eta E_\eta,
$$
其中
$$
M_\ell=\frac ba(J_0+J_*)A_0^3
+J_*^2U_A(A_0^2+A_0A_*+A_*^2),
$$
$$
M_\eta=-\frac{4bc}{a}J_*^2
                         (A_0^2+A_0A_*+A_*^2).
\tag{18}
$$
因此完整未取商版本是
$$
\boxed{
1=\sum_{j=0}^{10}\frac{\theta_0^j}{K_\theta}F_j
-\frac{M_\ell}{K_\theta}E_\ell
-\frac{M_\eta}{K_\theta}E_\eta.
}
\tag{19}
$$
没有把 theta 的新系数当作外加原生成元：式(10)是原最高来源，式(19)用于证明这个原多项式的系数不在任一剩余域同时消失。

## 7. 有限 Artin 底环上的完整高幂零头准备

现在给使用(13)所需的准确代数论证，避免把一般 primitive polynomial 错称首一。

设 B 是第3节的有限 Artin QQ 代数。保其完整幂零，分解为全部 Artin 局部因子的乘积
$$
B=\prod_\nu B_\nu .
\tag{20}
$$
这是整个有限代数的分解；不选择一个复根或某个嵌入。每个 $B_\nu$ 的最大理想 $\mathfrak m_\nu$ 有有限幂
$\mathfrak m_\nu^{N_\nu}=0$。

由(13)，$\overline{\Phi}_{15}$ 在每个剩余域都非零。令
$$
e_\nu=\deg\overline{\Phi}_{15},\qquad 0\le e_\nu\le10.
$$
次数 $e_\nu$ 的实际系数 $a_{e_\nu}$ 在 $B_\nu$ 是单位，次数更高的所有系数都在 $\mathfrak m_\nu$。这里仅在该完整局部因子中使用此单位，不把它移到全 B 或裸位置环。

令
$$
F=\Phi_{15}/a_{e_\nu}.
$$
取 $g_1$ 为 F 的次数0至 $e_\nu$ 部分，$u_1=1$。则 $g_1$ 首一，且
$$
F-u_1g_1\in\mathfrak m_\nu[\theta].
$$

归纳设
$$
E_k=F-u_kg_k\in\mathfrak m_\nu^k[\theta],\qquad
u_k\in1+\mathfrak m_\nu[\theta],
$$
并且 $g_k$ 始终首一、次数 $e_\nu$。
只用单项首一长除法，写
$$
E_k=q_kg_k+r_k,\qquad \deg r_k<e_\nu .
$$
因为除式首一，q、r的每个系数仍在 $\mathfrak m_\nu^k$。定义
$$
u_{k+1}=u_k+q_k,\qquad g_{k+1}=g_k+r_k.
$$
准确误差为
$$
\boxed{
F-u_{k+1}g_{k+1}=-(u_k-1)r_k-q_kr_k
\in\mathfrak m_\nu^{k+1}[\theta].
}
\tag{21}
$$
没有遗漏两个修正相乘的项。有限进行到 $N_\nu$ 后得到
$$
\boxed{F=u_\nu g_\nu,\qquad \deg g_\nu=e_\nu,\quad g_\nu\text{ 首一}.}
\tag{22}
$$

$u_\nu\in1+\mathfrak m_\nu[\theta]$ 是整个多项式环的单位，其逆不是形式无穷级数，而是字面的有限和
$$
\boxed{
u_\nu^{-1}=\sum_{j=0}^{N_\nu-1}(1-u_\nu)^j.
}
\tag{23}
$$
因为 $(1-u_\nu)^{N_\nu}=0$，(23)完整乘回1。这里未反 theta，也未删掉高次 nil 系数。

若 $e_\nu=0$，同一论证给 $\Phi_{15}$ 本身为单位，该因子的商为零。若 $e_\nu>0$，(22)、(23)给准确环同构
$$
\boxed{
B_\nu[\theta]/(\Phi_{15})
\cong B_\nu[\theta]/(g_\nu),
}
\tag{24}
$$
右侧在 $B_\nu$ 上自由 $e_\nu$ 生成，基 $1,\theta,\ldots,\theta^{e_\nu-1}$。这一步是整个幂零环的精确同构，不是只数 reduced 根。

## 8. 全部厚度的960上界

由(20)–(24)，
$$
\begin{aligned}
\dim_{\mathbb Q}B[\theta]/(\Phi_{15})
&=\sum_\nu e_\nu\dim_{\mathbb Q}B_\nu\\
&\le10\dim_{\mathbb Q}B\\
&\le960.
\end{aligned}
\tag{25}
$$

实际原图还需保 theta、theta−1、$\mathcal J,\mathcal L$、真实 $v_i-1$、n、d、R、同点各原边及其它已经付款的完整单位像。这些局部化现在作用在(25)的有限 Artin 环上，准确只保留相应非零局部分量，不增加QQ长度。它们不意味着可以在先前的自由参数环中反一个未知范数。

余下全部原方程继续取商，亦不增加长度。于是位置、三个有序真实邻根及同 theta 的原必要核心具有(25)的整个厚度上界。不能由此声称它自由960维，更不能把“每个 $e_\nu$ 可能不同”删成一个全局首一十次式。

## 9. 原共同尺度继续分开

由已刊完整回填，D尺度可经原 Nw 的单位一次关系恢复；保其全部原误差后不增加此核心的生成数。其余 Gram/mean、完整27系数仍须施加，不由本篇的单一 $\Phi_{15}$ 取代。

若另保真实活动点原式
$$
\lambda_{\rm sc}^3P_A+v_A^3=0
$$
以及已付 $P_A,v_A$，则在(25)的有限核心上添 $\lambda_{\rm sc}$ 至多增加一个首一三次环境，即这一明确有限扩张的长度至多2880。三个尺度根全部保留；后续原方程还会再取商。

自由物理尺度 $\gamma_w$、实际 gamma定义和完整共同尺度匹配不被本篇悄悄删除。960是所述位置—邻值核心的界，2880只是在其上添该明确三次尺度的环境界，不是未经规范就声称全部原坐标只有有限多个点。

本篇不给新数值根、实际秩或空性。下一次若使用这一新完整有限核心，应独立登记原来源和目标；不得把它作为继续3988或3971旧目标的理由。
