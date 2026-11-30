# R150：rank H=5 全单位 4+1 的整个 q=0 原面排除

日期：2026-11-30 UTC。作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。

**纯证明；零数学程序、零导入、零试算。** 本篇在原外均值 essential-four、rank $H=5$、准确支撑 $4A+B$、$A\ne B$、同一原 $L$ 全支撑单位的图上，排除整个真实配对 $q=K(X_0,X_3)=0$ 面。结论是 q 在完整原商中为单位。没有把本面上的 p 单位外推到一般图，也没有宣布整个 $4+1$ 或其它长度五分拆排空。

所用前稿为：

[R150：rank H=5 全单位 4+1 的原基点配对、均值及双根边界单位](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，完整 blob 7fe86788180ad10ff36db5a6dafe1a14afdb38f5。

该稿给完整原 mean/P/N、真实五列来源、$u_0$ 及原 $x,2x-1$ 单位，并以普通原证书给 $(I,q,p)=(1)$。本篇保留它所有原位置、尺度、rank 与幂零来源。没有借 rank $H=4$ 的孤立零单点图或其它权族单位。

## 1. 原图、已付单位和 q 面的普通进入

沿用同一个实际 Frobenius 代数
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^4)\times\mathscr R,\qquad
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_3+b f_B,
$$
$$
a+b=1,\qquad \kappa,b\in\mathscr R^\times .
\tag{1}
$$
$\mathscr R$ 是原特征零物理坐标及已付单位的局部化环；完整原理想记 I。前稿已原样支付
$$
u=u_0,\qquad x_0=\frac{\kappa q+bu}{u},\qquad 2x_0-1
\tag{2}
$$
为原商单位。前稿的 x 在本篇记作 $x_0$，避免和后面新归一化 w 混淆。

完整 $P_0$ 给
$$
f_0=2x_0^3-3bx_0+b=\frac{2P_0}{u^3},
$$
以及未取商的普通身份
$$
f_0=(3x_0-1)\frac{\kappa q}{u}
+x_0(2x_0-1)(x_0-1).
\tag{3}
$$
因此
$$
x_0-1=
\frac{2P_0/u^3-(3x_0-1)\kappa q/u}
{x_0(2x_0-1)},\qquad
b-1=x_0-1-\frac{\kappa q}{u}.
\tag{4}
$$
这里只反已付的原单位。于是 $a=0,b=1$ 是准确商 $J=I+(q)$ 中的普通结论，不是取某个几何根。

前稿另以真实物理两图和 $P_1$ 给 $(I,q,p)=(1)$。故 p 在 $\mathscr R/J$ 中可合法取逆。下面暂在该条件单位环中工作，最后第10节把有限 p 分母逐层清回 $J$；没有新增一般图的 p 局部化。

## 2. 同一个真实 Gram 和完整原张量

准确 q0/a0/b1 图中的五个实际行是
$$
\begin{aligned}
T_0&=(p\epsilon^2,\ u),\\
T_1&=(-2p\epsilon+r\epsilon^3,\ u_1),\\
T_2&=(p+s\epsilon^2+t\epsilon^3,\ u_2),\\
T_3&=(r\epsilon+t\epsilon^2+v\epsilon^3,\ u_3),\\
T_B&=(u+u_1\epsilon+u_2\epsilon^2+u_3\epsilon^3,\ 0).
\end{aligned}
\tag{5}
$$
它们仍是前稿固定 K 的实际配对列，不是自由选取的新 Gram。

为显示完整 mean，记
$$
\ell=\kappa r+u_1,\qquad
m_2=\kappa t+u_2,\qquad n_3=\kappa v+u_3.
$$
则
$$
d_A=u+\ell\epsilon+m_2\epsilon^2+n_3\epsilon^3,\qquad
d_B=\kappa u_3,\qquad
F=\frac{\kappa}{2}(n_3+u_3),
$$
$$
\mathsf DZ=\kappa(z_3T_0+z_2T_1+z_1T_2+z_0T_3)+z_BT_B .
\tag{6}
$$
原全部六 mean 的准确等价元素是
$$
\mathcal E=e-2\mathsf Dd-2d^2+4Fd,\qquad
e=2\kappa T_0T_3+2\kappa T_1T_2+T_B^2 .
\tag{7}
$$
记其系数为 $E_0,E_1,E_2,E_3,E_B$。这里 $E_1$ 是实际代数系数，不是把另一种行的自极值误作 dual 系数。前稿的真实五列左逆及非退化 trace 已把这些系数普通运输回全部原 mean。

最高与二阶原型仍分别为
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{8}
$$
对于 $Z=(z_0+z_1\epsilon+z_2\epsilon^2+z_3\epsilon^3,z_B)$，置 $\xi_Z=z_B-z_0$；本面上
$$
\frac2\kappa P(Z)
=z_1^3-6\xi_Zz_1z_2-6\kappa z_1z_2z_3
+3\xi_Z^2z_3+6\kappa\xi_Zz_3^2+2\kappa^2z_3^3.
\tag{9}
$$

在真实原局部曲线上，
$$
\Gamma(\zeta)=T_0+\zeta T_1+\zeta^2T_2+\zeta^3T_3+O(\zeta^4).
$$
定义 $P_j=[\zeta^j]P(\Gamma)$、$N_j=[\zeta^j]N(\Gamma)$。本篇只用 $P_0,\ldots,P_3,N_0,N_1$；高于三阶的真实物理项不影响这些系数。特别 $N_1=DN(T_0)T_1$，绝不是 $N(T_1)$。

## 3. 需要的原 P、N 和 mean 全展开

由 (9) 的同一实际四个行直接得
$$
P_1=\frac{3\kappa u}{2}(4p^2+ur),
\tag{10}
$$
$$
P_2=\frac{3\kappa}{2}
\left(u^2t+4p^2u_1+4\kappa p^2r+2uu_1r+2\kappa ur^2\right),
\tag{11}
$$
$$
\begin{aligned}
\frac2\kappa P_3={}&-20p^3+12ups+12p^2u_2-12upr
+12\kappa p^2t+3u^2v\\
&+6uu_1t+3u_1^2r+6uu_2r
+12\kappa urt+6\kappa u_1r^2+2\kappa^2r^3 .
\end{aligned}
\tag{12}
$$
例如在 (9) 中
$$
z_1=-2p\zeta+r\zeta^3,\quad
z_2=p+s\zeta^2+t\zeta^3,\quad
z_3=r\zeta+t\zeta^2+v\zeta^3,
$$
$$
\xi_Z=u+u_1\zeta+(u_2-p)\zeta^2+u_3\zeta^3.
$$
这也显示 (12) 保了真实单点的全部低阶分量。

由完整 (8) 逐迹相乘得到
$$
N_0=\frac{\kappa^2u^2v}{4}
-\frac{\kappa upu_1}{2}
-\kappa^2upr-\frac{\kappa^2p^3}{2},
\tag{13}
$$
$$
\begin{aligned}
N_1={}&-2\kappa up^2+2\kappa Fp^2-\frac{\kappa u^2r}{2}
+\kappa up(m_2+\kappa t)\\
&-\kappa p\ell^2+\frac{\kappa p u_1^2}{2}
-\kappa u u_3\ell+Fu(2\ell-u_1).
\end{aligned}
\tag{14}
$$
为明确第(14)式的双行来源，它使用
$$
\begin{aligned}
N_1={}&\tau((d-F)T_0T_1)
-(\tau T_0)\tau(dT_1)-(\tau T_1)\tau(dT_0)\\
&+2F(\tau T_0)(\tau T_1)+\frac12\tau(T_0\mathsf DT_1),
\end{aligned}
$$
其中
$$
\tau T_0=u,\quad \tau T_1=\ell,\quad
\tau(dT_0)=\kappa p\ell+\kappa u u_3,
$$
$$
\tau(dT_1)=\kappa(ur-2pm_2+u_3u_1),
$$
$$
\tau(T_0\mathsf DT_1)=
\kappa(pu_1^2+ru^2-2puu_2).
\tag{15}
$$
故没有增加一个外部或非原均值。

(7) 的所需完整系数为
$$
E_0=-u^2-2\kappa p\ell+2\kappa un_3,
\tag{16}
$$
$$
E_1=-4\kappa p^2-4\kappa ur-2u\ell
+4\kappa p m_2+2\kappa n_3\ell+2\kappa^2u_3r,
\tag{17}
$$
$$
\begin{aligned}
E_2={}&-\ell^2-2\kappa r\ell+\kappa^2r^2
-4\kappa ut-2\kappa pn_3-2\kappa\ell s\\
&+2(\kappa n_3-u)m_2+2\kappa^2u_3t,
\end{aligned}
\tag{18}
$$
$$
E_B=2\kappa\left[n_3(\kappa u_3-u)-\ell m_2+\kappa^2rt\right].
\tag{19}
$$
直接展开所用 e 系数是
$$
e_0=u^2,\quad e_1=-4\kappa p^2+2uu_1,\quad
e_2=u_1^2+2uu_2,\quad
e_3=4\kappa p(r-s)+2uu_3+2u_1u_2.
$$
它们和 (6) 给 (16)–(19)，特别 (18) 的 $-4\kappa ut$ 没有被省掉。

## 4. 只有旧单位作头的六步准确恢复

定义无量纲量
$$
z=\frac{\kappa^2p^3}{u^3},\qquad
w=\frac{\kappa p u_1}{u^2}.
\tag{20}
$$
z 在当前 q 面是已付单位；w 未付，可以为零。没有选择 z 的立方根或对物理尺度另作根规范。

依次用
$$
P_1,\quad N_0,\quad E_0,\quad P_2,\quad E_1,\quad P_3
\tag{21}
$$
恢复下表。每一行在此前行已代入后是所示的**完整线性误差**，并非只保最高项。

| 被恢复量 | 实际同点值 | 对应原式的准确剩余 |
|---|---|---|
| $r$ | $r_*=-4p^2/u$ | $P_1=(3\kappa u^2/2)(r-r_*)$ |
| $v$ | $v_*=(u/\kappa^2)(2w-14z)$ | $N_0=(\kappa^2u^2/4)(v-v_*)$ |
| $u_3$ | $u_{3*}=(u/\kappa)(1/2-w+10z)$ | $E_0=2\kappa u(u_3-u_{3*})$ |
| $t$ | $t_*=(p/\kappa)(4w-16z)$ | $P_2=(3\kappa u^2/2)(t-t_*)$ |
| $u_2$ | $u_{2*}=p(\mathcal D-4w+16z)$ | $E_1=4\kappa p(u_2-u_{2*})$ |
| $s$ | $s_*=(p^2/u)\mathcal S$ | $P_3=6\kappa up(s-s_*)$ |

这里
$$
\mathcal D=\frac{w-2w^2}{4z}+2w+12z-3,
\tag{22}
$$
$$
\mathcal S=-\frac{11}{6}+10w-\frac{28}{3}z
-\frac{3w^2}{2z}-\frac{w}{4z}.
\tag{23}
$$
所有对角头只含非零 QQ 常数和 $\kappa,p,u$。

这几行还准确给
$$
\frac Fu=\frac12+3z,\qquad
\frac{\kappa p\ell}{u^2}=w-4z,\quad
\frac{\kappa n_3}{u}=\frac12+w-4z,\quad
\frac{m_2}{p}=\mathcal D .
\tag{24}
$$
这里没有给 $w-4z$ 或其它新线性头取逆。

为便于逐项审核，令 $A=w-4z$，则
$$
\mathcal D=\frac{A-2A^2}{4z}-2A+12z-2,
$$
$$
\mathcal S=-\frac{17}{6}-2A+\frac{20}{3}z
-\frac{6A^2+A}{4z}.
\tag{25}
$$
在 E1 恢复前，
$$
\frac{E_1}{\kappa p^2}
=4\frac{m_2}{p}+\frac{2w^2-w}{z}-8w-48z+12.
$$
在 P3 恢复前，
$$
\frac{2P_3}{\kappa p^3}
=12\frac{us}{p^2}-12\frac{m_2}{p}
-14-96w+256z+\frac{12w^2+6w}{z}.
\tag{26}
$$
这两式直接显示 (22)、(23) 的系数和尺度。

## 5. 真实 N1 的一次条件与 H 单元

将六步恢复代入完整 (14)，得到
$$
\frac{\kappa p}{u^4}N_1
=3wz+2z^2-4z+\frac w4.
$$
定义
$$
H=12z+1,\qquad W=8z(2-z),\qquad
L=Hw-W .
$$
于是
$$
\boxed{N_1=\frac{u^4}{4\kappa p}L}
\tag{27}
$$
模先前六条原式的准确有限差商。特别 L 是原条件，不是自由参数拟合。

完整普通恒等式
$$
18L=H(18w+12z-25)+25
$$
给
$$
\boxed{
H\,\frac{25-18w-12z}{25}=1-\frac{18}{25}L.
}
\tag{28}
$$
因此 H 在当前原商为单位。它不是先于原 N1 添加的局部化。下节实际上把 $w=W/H$ 的所有分母通过正乘清掉，故整个 H0 面的厚度也保留在同一个普通反证中。

## 6. 两个未删原 mean 的全部剩余

由 (19) 得
$$
\boxed{
e_B:=\frac{E_B}{u^2}
=\frac{w^3-w^2/2}{z}-10w^2-12wz+144z^2
+6w-10z-\frac12.
}
\tag{29}
$$
由 (18)、(22)、(23) 得
$$
\boxed{
\begin{aligned}
e_2:=\frac{E_2}{up}
={}&\frac{8w^3+2w^2-w}{4z}
-32w^2+\frac{656}{3}wz-\frac{1472}{3}z^2\\
&-\frac{19}{3}w+\frac{64}{3}z+2 .
\end{aligned}}
\tag{30}
$$
它不是较短代理式；(18) 的全部项均保留。一个独立的中间形式是
$$
e_2=
\frac{8A^3+2A^2-A}{4z}
-8A^2+\frac{176}{3}Az-\frac73A+4z+1,
\qquad A=w-4z.
\tag{31}
$$
展开 (31) 恰为 (30)。

故其三次项可以用普通原组合相消：
$$
\begin{aligned}
e_2-2e_B={}&
\left(\frac{3}{2z}-12\right)w^2
+\left(-\frac1{4z}+\frac{728}{3}z-\frac{55}{3}\right)w\\
&-\frac{2336}{3}z^2+\frac{124}{3}z+3.
\end{aligned}
\tag{32}
$$
没有反演这个二次头或任意判别式。

## 7. 两个一元式及未取商的普通 L 差商

定义
$$
\begin{aligned}
P_5(z)={}&508928z^5+90880z^4-49280z^3
+3520z^2-120z-1,\\
Q_4(z)={}&-408576z^4+110528z^3-6832z^2+474z-3.
\end{aligned}
\tag{33}
$$
其准确尺度为
$$
P_5=2H^3e_B\big|_{w=W/H},\qquad
Q_4=3H^2(e_2-2e_B)\big|_{w=W/H}.
\tag{34}
$$

为使 (34) 不依赖一个省略误差的分式代入，给出全部差商。置
$$
\begin{aligned}
R_B={}&\frac2z(H^2w^2+HwW+W^2)
-\frac{H^2w+HW}{z}\\
&-20(H^2w+HW)+(12-24z)H^2,
\end{aligned}
$$
$$
R_Q=
\left(\frac9{2z}-36\right)(Hw+W)
+H\left(-\frac3{4z}+728z-55\right).
\tag{35}
$$
则未取 L 商时已经有
$$
\boxed{
P_5=2H^3e_B-R_BL,\qquad
Q_4=3H^2(e_2-2e_B)-R_QL.
}
\tag{36}
$$
(35) 只含旧 z 的逆，没有 H 逆。它们分别使用
$w^3-w_*^3=(w-w_*)(w^2+ww_*+w_*^2)$
和 $w^2-w_*^2=(w-w_*)(w+w_*)$ 的完整正乘形式。

还可不展开大系数而直接核对 (33)。令 $K=2-z$，则
$$
\begin{aligned}
P_5={}&1024z^2K^3-64z(1+20z)HK^2\\
&+96zK(1-2z)H^2+(288z^2-20z-1)H^3,
\end{aligned}
$$
$$
\begin{aligned}
4Q_4={}&1152z(1-8z)K^2
+8(-3-220z+2912z^2)HK\\
&+(-9344z^2+496z+36)H^2.
\end{aligned}
\tag{37}
$$
逐乘得到 P 的最高项 508928、常数 $-1$，Q 的最高项 $-408576$、常数 $-3$，以及 (33) 的全部中间项。此处的 K 只是显示用的 $2-z$，未取其逆，也与原双线性型 K 不混用。

## 8. 完整模 3 短除与固定九阶普通常数

(33) 都是整数多项式。其模 3 为
$$
\bar P=2z^5+z^4+z^3+z^2+2,\qquad
\bar Q=2z^3+2z^2.
$$
记 $q_0=\bar Q/2=z^3+z^2$、$r_0=z^2+1$。以下都是 $\mathbf F_3[z]$ 中的完整乘回：
$$
\begin{aligned}
\bar P&=(2z^2+2z+2)q_0+2r_0,\\
q_0&=(z+1)r_0+2(z+1),\\
r_0&=(z-1)(z+1)+2.
\end{aligned}
\tag{38}
$$
末项 2 非零，故 $\bar P,\bar Q$ 互素。

这里必须明确：Q 的四次头模 3 **确实降掉**，不能谎称两式都保最高次。所需固定普通矩阵仍然可逆。令 $\mathsf S_9$ 的九列为
$$
P_5,\ zP_5,\ z^2P_5,\ z^3P_5,\quad
Q_4,\ zQ_4,\ z^2Q_4,\ z^3Q_4,\ z^4Q_4
$$
在基 $1,z,\ldots,z^8$ 中的系数列。若其模 3 核向量给
$$
A\bar P+B\bar Q=0,\qquad \deg A<4,\quad\deg B<5,
$$
由 (38) 互素知 $\bar P\mid B$。而 $\deg\bar P=5$ 保持，所以 B=0，继而 A=0。九维方阵因而可逆，完全不要求 $\deg\bar Q=4$。

故整数
$$
\delta=\det\mathsf S_9
$$
满足 $\delta\not\equiv0\pmod3$，特别 $\delta\ne0$。取 $\operatorname{adj}(\mathsf S_9)e_0$ 的前四坐标组成 A(z)、后五坐标组成 B(z)，得到由普遍伴随矩阵乘法定义的**完整普通身份**
$$
\boxed{
A(z)P_5(z)+B(z)Q_4(z)=\delta,\qquad
\deg A<4,\quad \deg B<5.
}
\tag{39}
$$
该矩阵、其所有整数条目和指定首伴随列由 (33) 完全确定，不需要为“核验”再执行一次程序。反 $\delta\in\mathbf Q^\times$ 即给普通 QQ 常数 1。

模 3 在此只证明这个明确整数矩阵的非零行列式。最终是 QQ 上的 (39)，没有把特征 3 的一个图空性直接提升为原特征零结论。

## 9. 接回 N1、EB、E2 与六个三角原源

把 (36) 代入 (39)，得到明确
$$
\begin{aligned}
\delta={}&
(2H^3A-6H^2B)e_B+3H^2B\,e_2\\
&-(AR_B+BR_Q)L .
\end{aligned}
\tag{40}
$$
再用 (27)、(29)、(30) 的原尺度，
$$
\begin{aligned}
1={}&
\frac{2H^3A-6H^2B}{\delta u^2}\,\widehat E_B
+\frac{3H^2B}{\delta up}\,\widehat E_2\\
&-\frac{4\kappa p(AR_B+BR_Q)}{\delta u^4}\,\widehat N_1 .
\end{aligned}
\tag{41}
$$
帽号表示第4节六步完整三角代入后的值；下一段把所有帽号普通恢复，绝非把它们当新增原条件。

固定消元顺序
$$
Y=(r,v,u_3,t,u_2,s),\qquad
G=(P_1,N_0,E_0,P_2,E_1,P_3).
$$
第 j 行的原表达式在此前代入后为
$c_j(Y_j-Y_{j*})$，其中所有 $c_j$ 已在表中显示为旧单位。逐序定义 $D_j=Y_j-Y_{j*}$ 的原乘子：从当前 $G_j/c_j$ 扣掉它对此前每个 $D_i$ 的完整差商。这是三角递推，不求新的根。

对任意所用原多项式 R，逐变量的准确差为
$$
R-\widehat R=\sum_{j=1}^6 D_j\,\Delta_jR,
\tag{42}
$$
其中 $\Delta_jR$ 按固定次序的有限幂差
$$
Y^n-Y_*^n=(Y-Y_*)\sum_{\ell=0}^{n-1}Y^{n-1-\ell}Y_*^\ell
$$
明确给出。所有表中恢复值的分母只含非零 QQ 常数及 $\kappa,p,u$。因此 (42) 是完整有限普通乘子递推，不除 $D_j$、w、$2-z$、某个 mean 头或判别式。

将 R 依次取 $E_B,E_2,N_1$，(41)–(42) 给
$$
1\in
(P_1,N_0,E_0,P_2,E_1,P_3,\ E_B,E_2,N_1)
$$
在准确 q0/a0/b1 和已付条件 p 的环中。本篇 (4) 的误差再把 a0/b1 代入全部回 $P_0,q$。所用每个 P/N 都是同一实际局部曲线的原系数，每个 E 都由完整原 mean 普通返回；没有附加一个非原参数偏导。

## 10. 清条件 p 分母、全 q0 厚度和准确结论

前稿给 $1=A_0+pB_0$，其中 $A_0\in J=I+(q)$。上述有限 DAG 的全部 p 分母可取一个共同有限幂 $p^N$ 清除；$\kappa,u,x_0,2x_0-1$ 是原已付单位，$\delta$ 是非零 QQ 常数。因而第9节给
$$
p^N\in J .
$$
N 可按显示有限乘子 DAG 的分母指数递推确定：和取最大值、乘积取和；不需要展开大系数或执行数学。使用完整有限身份
$$
\boxed{
1=A_0\sum_{\ell=0}^{N-1}(pB_0)^\ell+p^N B_0^N
}
\tag{43}
$$
即有 $1\in J$。若 N=0，上一行已直接返回 1，无需该和。

故整个原 q0 面在普通理想意义下为空，包含全部非约化结构。等价地，存在原普通乘子
$$
1=I_0+qV_0,\qquad I_0\in I,
$$
所以
$$
\boxed{q=K(X_0,X_3)\in(\mathscr R/I)^\times.}
\tag{44}
$$

本篇没有把 q0 中的 p 单位移到一般图。一般 $p=0$ 时的其它真实曲率位置仍须结合全部原条件单独处理；原 $4+1$ 分拆尚未因此整排。rank $H=5$ 的其它长度五支撑分拆同样未被此结论改动。

(4)、六步三角表、(35)–(36)、固定伴随 (39)、差商递推 (42) 和有限提升 (43) 给完整普通回代链。全文没有程序执行、泛型消元、旧目标复跑或额外核验门。
