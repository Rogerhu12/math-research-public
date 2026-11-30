# unit211 精确二重 ruling：最高三个原系数的全恢复与完整二次相位代数

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明，没有数学程序执行。** 本篇加强刚完成的同点二重模型：

[同一原根三次与完整 P/N 首一五次模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6。

该篇已经完整返回原第二梯度、全部最高梯度及固定 $K$ 的同根位置条件。本篇只从其真实最高参数系数继续普通消元，得到 $L$ 的三个系数全部恢复；不比较或重算此前 $125$ 元环境，不触碰任何冻结计算。

准确结果是：在保留原 phase 的整个二次代数
$$
\mathscr K=\mathscr R_0[\zeta]/(\zeta^2+\zeta+1)
\tag{1}
$$
中，$L,F,H$ 与第五截面全部由真实原数据普通恢复。剩余完整最高梯度是同一 $\mathscr K$ 中的八个系数。$\mathscr K$ 未选择一个根；其它原物理条件仍须全部保留，不能据此称二重层已空或全部临界环有限二元。

## 1. 真实同点模型与全部单位

在适配 $R=\infty$ 的参数 $z=X/Y$ 图，原模型为
$$
q=(zF,F,zH,H),\qquad \mathcal U=\tau F+HL.
\tag{2}
$$
次数为 $F$ 四次、$H$ 二次、$L$ 二次，各自最高系数
$$
F_0=[z^4]F,\quad H_0=[z^2]H,\quad l_2=[z^2]L
$$
都是真原单位。此处 $\tau$ 是残余值常数，非原迹符号。令 $m=m_Z$，则 $m,\tau$ 均已付单位。

原完整 $P,N$ 系数定义
$$
P(q)=\pi F^3+F^2H P_1+FH^2P_2+H^3P_3,
$$
$$
N(q)=\beta F^2+FH A+H^2B,
$$
$$
\deg P_i\le i,\quad \deg A,\deg B\le2,\quad
\pi=-\tau^3,\quad \beta=-m\tau^2.
\tag{3}
$$
$A,B,P_i$ 是实际多项式系数，并非自由额外来源。

前篇的完整原第二梯度精确给
$$
E_F=\chi F+B+mL^2=0,\qquad
E_H=\chi H-A-2m\tau L=0,
\tag{4}
$$
并由 $m l_2^2+\chi F_0=0$ 支付 $\chi$ 为单位。原第一斜率给
$$
\zeta^2+\zeta+1=0,\qquad
H_0l_2=(\zeta-1)\tau F_0.
\tag{5}
$$
这里是此前已付的同一原 phase；没有从一个新消元式任选三次根。

记
$$
M=m\tau,\qquad
A=a_2z^2+a_1z+a_0,\quad B=b_2z^2+b_1z+b_0,
$$
$$
P_1=p_{11}z+p_{10},\qquad
P_2=p_{22}z^2+p_{21}z+p_{20},
$$
$$
L=l_2z^2+l_1z+l_0.
\tag{6}
$$
$p_{ij}$ 只是 (3) 的 normal 系数，不与旧正文的 $P$-jet 同名使用。

## 2. 原 phase 与第二梯度先付 $a_2$，并恢复 $l_2$

令
$$
Q_\zeta=\zeta^2+\zeta+1,\quad
N_F=m l_2^2+\chi F_0,\quad
N_H=a_2+2Ml_2-\chi H_0,
$$
$$
E_{\rm ph}=H_0l_2-(\zeta-1)\tau F_0.
$$
直接普通相加给
$$
\boxed{
l_2(a_2-\zeta^2Ml_2)
=l_2N_H+\chi E_{\rm ph}+(\zeta-1)\tau N_F
-Ml_2^2Q_\zeta.
}
\tag{7}
$$
所有右端均为原 (4)–(5) 的已知系数；只除旧 $l_2$，得
$$
a_2=\zeta^2Ml_2,\qquad
\boxed{\widehat l_2=\frac{\zeta a_2}{M}=l_2.}
\tag{8}
$$
特别地，$a_2$ 是本原图实际支付的单位，不是为了后续线性消元擅自倒一个头。

置
$$
d_\zeta=2\zeta+1,\qquad U=M a_2d_\zeta.
$$
普通恒等式
$$
d_\zeta^2=4Q_\zeta-3
$$
给整个 (1) 中
$$
d_\zeta^{-1}=-(2\zeta+1)/3,
\qquad U\text{ 为单位}.
\tag{9}
$$
它保两个 conjugate phase；不把 $\zeta$ 换成一个选定复数。

## 3. 同一完整五次 $T$ 的最高三个参数系数

沿用前篇的完整原五次：
$$
\begin{aligned}
T(z,\ell)={}&m^2\tau^2\ell^5
+(m^2P_1+m\tau A)\ell^4
+(A^2-2m^2\tau P_2)\ell^3\\
&+(2mBP_1-mAP_2-3\tau AB+4m^2\tau^2P_3)\ell^2\\
&+(3\tau^2B^2-2m\tau BP_2+4m\tau AP_3)\ell\\
&+B^2P_1-ABP_2+A^2P_3.
\end{aligned}
\tag{10}
$$
前篇的普通差式完整证明了：保 (4) 后，全部原最高梯度等价于
$T(z,L(z))\equiv0$。其参数次数至多十。记
$$
t_j=[z^j]T(z,L(z)).
$$
为避免隐藏高次误差，先定义
$$
Q(z)=M^2L^2+MAL+A^2,\qquad q_j=[z^j]Q(z).
$$
直接取系数得到
$$
q_4=M^2l_2^2+Ma_2l_2+a_2^2,
$$
$$
q_3=M(2Ml_2+a_2)l_1+(Ml_2+2a_2)a_1,
$$
$$
q_2=M(2Ml_2+a_2)l_0+M^2l_1^2+Ma_1l_1+a_1^2
+(Ml_2+2a_2)a_0.
\tag{11}
$$
完整三个最高系数是
$$
t_{10}=l_2^3q_4,
$$
$$
t_9=l_2^3q_3+3l_2^2l_1q_4+m^2p_{11}l_2^4,
$$
$$
\begin{aligned}
t_8={}&l_2^3q_2+3l_2^2l_1q_3
+(3l_2^2l_0+3l_2l_1^2)q_4\\
&+m^2(p_{10}l_2^4+4p_{11}l_2^3l_1)
-2m^2\tau p_{22}l_2^3\\
&-(ma_2p_{22}+3\tau a_2b_2)l_2^2.
\end{aligned}
\tag{12}
$$
最后一行保留了 (10) 中 $\ell^2$ 项的最高参数贡献；未把它误当低次而丢掉。

定义两个准确的普通组合
$$
E_9=t_9-\frac{3l_1}{l_2}t_{10},
$$
$$
E_8=t_8-\frac{3l_1}{l_2}t_9
-\left(\frac{3l_0}{l_2}-\frac{6l_1^2}{l_2^2}\right)t_{10}.
$$
它们的完整返回为
$$
\boxed{E_9=l_2^3(q_3+m^2p_{11}l_2),}
$$
$$
\boxed{
E_8=l_2^3\left[
q_2+m^2(p_{10}l_2+p_{11}l_1)
-2m^2\tau p_{22}
-\frac{ma_2p_{22}+3\tau a_2b_2}{l_2}
\right].
}
\tag{13}
$$
只出现原 $l_2$ 的 inverse；不存在新的未付头。

## 4. 第二、第三个系数都由同一单位 $U$ 线性恢复

先代 (8)。第一条 (13) 给
$$
Ul_1+a_2(\zeta+2)a_1+m^2p_{11}\widehat l_2=0.
$$
因此
$$
\boxed{
\widehat l_1
=-\frac{a_2(\zeta+2)a_1+m^2p_{11}\widehat l_2}{U}.
}
\tag{14}
$$
也可在整个 (1) 中写成
$$
\widehat l_1=\frac{\zeta a_1}{m\tau}
-\frac{\zeta p_{11}}{\tau^2(2\zeta+1)}.
$$
任一 $a_1,p_{11},l_1$ 都允许为零，不反演它们。

在同一个二次代数中，第二条 (13) 化成
$$
\begin{aligned}
0={}&Ul_0+M^2\widehat l_1^2+Ma_1\widehat l_1+a_1^2
+a_2(\zeta+2)a_0\\
&+m^2(p_{10}\widehat l_2+p_{11}\widehat l_1)
-m^2\tau(1-\zeta)p_{22}-3m\tau^2\zeta^2b_2.
\end{aligned}
$$
故
$$
\boxed{
\widehat l_0=-\frac{
M^2\widehat l_1^2+Ma_1\widehat l_1+a_1^2+a_2(\zeta+2)a_0
+m^2(p_{10}\widehat l_2+p_{11}\widehat l_1)
-m^2\tau(1-\zeta)p_{22}-3m\tau^2\zeta^2b_2
}{U}.
}
\tag{15}
$$
这里 $b_2,p_{22},p_{10},a_0$ 的全部零面也都保留。

(8)、(14)、(15) 已给 $L$ 的每个系数；并不是只给最高头或一个有限度数上界。

## 5. 三个系数误差的完整普通标签

令
$$
\delta_i=l_i-\widehat l_i,\qquad
B_{\rm rec}=ma_2p_{22}+3\tau a_2b_2.
$$
(7) 给 $\delta_2$ 的完整原来源。第一条 (13) 更准确地满足
$$
\boxed{
\frac{E_9}{l_2^3}
=U\delta_1+\delta_2(2M^2l_1+Ma_1+m^2p_{11}).
}
\tag{16}
$$
因此 $\delta_1$ 只除已经支付的 $U$。

第二条的完整差商为
$$
\begin{aligned}
\frac{E_8}{l_2^3}
={}&U\delta_0+
\delta_1[M^2(l_1+\widehat l_1)+Ma_1+m^2p_{11}]\\
&+\delta_2\left[2M^2l_0+Ma_0+m^2p_{10}
+\frac{B_{\rm rec}}{l_2\widehat l_2}\right]\\
&+Q_\zeta\left[-\frac{m^2\tau p_{22}}{\zeta}
+\frac{3m\tau^2(\zeta-1)b_2}{\zeta}\right].
\end{aligned}
\tag{17}
$$
最后一行明确保留将 $\zeta^{-1}$ 换成 $\zeta^2$ 的普通误差；不是无说明地丢掉原 phase 方程。$\widehat l_2$、$\zeta$ 都已经是 (8)–(9) 给出的单位。

(16)–(17) 与 (7) 逐项构成完整回返链。它们不依赖重新生成一个高次消元多项式，也不用试算哪个参数使线性头非零。

## 6. 整条四次曲线及原第五截面同时恢复

置
$$
\widehat L=\widehat l_2z^2+\widehat l_1z+\widehat l_0,
$$
$$
\boxed{
\widehat F=-\frac{B+m\widehat L^2}{\chi},\qquad
\widehat H=\frac{A+2M\widehat L}{\chi}.
}
\tag{18}
$$
原误差满足
$$
\chi(F-\widehat F)
=E_F-m(L-\widehat L)(L+\widehat L),
$$
$$
\chi(H-\widehat H)=E_H+2M(L-\widehat L).
\tag{19}
$$
因此同一原 $q$ 四列和第五截面都普通恢复为
$$
\widehat q=(z\widehat F,\widehat F,z\widehat H,\widehat H),
\qquad
\widehat{\mathcal U}=\tau\widehat F+\widehat H\widehat L.
\tag{20}
$$
例如原第五截面的误差准确是
$$
\mathcal U-\widehat{\mathcal U}
=\tau(F-\widehat F)+(H-\widehat H)L
+\widehat H(L-\widehat L).
$$
真实 first germ、所有原值和高 jet 由这些同一截面的普通导数运输，不能另选一组尺度。

反向也完整。由 (8) 有
$$
[z^2]\widehat H=\frac{a_2(1+2\zeta)}{\chi},
\qquad
[z^4]\widehat F=-\frac{m\widehat l_2^2}{\chi},
$$
两者都是单位；二重接触的最高阶没有新降头。原 phase
$H_0l_2=(\zeta-1)\tau F_0$ 可由这些式和 $Q_\zeta=0$ 直接乘回，未遗漏其原条件。

基点自由、原固定 $K$、位置差、权重和其余已付几何单位仍须对 (20) 的真实值施加；本篇不反演它们的未知系数 norm。

## 7. 剩余八个最高系数，保整个二次代数

定义
$$
R_j=[z^j]T(z,\widehat L(z)),\qquad 0\le j\le7.
\tag{21}
$$
因为 (8)、(14)、(15) 是同一实际 top-three 回返，$z^{10},z^9,z^8$ 系数在 (1) 中分别自动为零。故完整原最高梯度在保 (4) 与恢复式后，准确等价于全部八式 $R_j=0$。

普通逆向来源由固定差幂给出：
$$
T(z,L)-T(z,\widehat L)
=(L-\widehat L)\,\mathcal Q_T(z,L,\widehat L),
\tag{22}
$$
其中 $\mathcal Q_T$ 使用 (10) 每一幂的有限几何和，是实际多项式。再用 (16)–(19) 即回全部原最高及第二梯度。未把只有必要的 top-three 模型当成完整物理条件。

每个 $R_j$ 在整个 (1) 中唯一写成
$$
R_j=r_{j0}+\zeta r_{j1}.
$$
若要作完整理想呈示，必须同时保 $R_j$ 与 $\zeta R_j$，对应两列
$$
\binom{r_{j0}}{r_{j1}},\qquad
\binom{-r_{j1}}{r_{j0}-r_{j1}},
\quad j=0,\ldots,7.
\tag{23}
$$
它们给真实二次环境中的完整八源理想；没有以一个标量 norm 或单个 conjugate 根替代。这里没有实际生成十六列，也没有开始任何程序。

## 8. 固定基参数与精确剩余范围

基环 $\mathscr R_0$ 固定全部真实权重、原 $P,N$ 系数、参数/ruling 坐标及尺度、$m,\tau,\chi$ 和前述已付单位。相位 $\zeta$ 是整个 $\zeta^2+\zeta+1$ 代数；其两个根不拆。恢复后的 (20) 仍必须与固定原
$n=K^{-1}(a_A^2a_Ba_Ca_Z)$、同一个 $R$、原 $h(Z,R)$、活动节点和所有实际 mean 相容。

所以本篇给的是固定完整基数据后至多二元的环境，以及全部 $P/N$ 的准确替代。若继续局部化真实几何单位像，其固定域纤维不会增加长度；不应由此把未局部化的大参数环或全部临界概形称为二元有限。

跨接触层仍不作拆分。e1 的原 $\rho^2=0$ 与 Hankel 单位由另篇保留；本篇只在已有精确 e2 原图使用 $\rho=0$。新恢复没有运行旧 $125$ 元环境、K16 或任何失败尾，全部普通高次身份在本文中直接给出。
