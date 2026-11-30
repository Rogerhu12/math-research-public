# R150：真 N2/EB 的二次 chi 行及非恒零二参数普通必要曲线

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明；数学程序、import、AST、pilot 执行均为 0 次。

## 1. 原范围与本篇结论

沿用一般原全单位 rankH5、3+2 的同一十五来源和原普通理想 I。当前
\[
c,\ A,\ p,\ L=v-p,\ \Gamma,\ J=c(1-x)-A
\]
均有原普通单位来源。J 的一般付款来自
[整个 J0 的完整 C57 普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-C57-all-fields-original-multiplicities-ordinary-exclusion.md)，
4059 原文 blob **770b590bc511d281eaff5c02c521a2a398baa876**，
主提交 **d64af0586e062446eb609f640d419fce2a64dc52**。

使用前篇《一般 3+2 的原首一 chi 四次、偶秩四呈示与完整十五来源》，不可变 blob
**be70c46a9b8fd33c477f21b1b55c1f5f0ddfc5a1**。
该篇逐条给出真正首一
\[
\mathcal M_4(\chi)=\chi^4+m_3\chi^3+m_2\chi^2+m_1\chi+m_0
\tag{1}
\]
以及其 PB/PB1/EB 普通来源。本文不另付首一头。

本篇新增：

1. 完整真实 N2 与 EB 的一个 ordinary 组合对 chi 至多二次；
2. 它在 (1) 的四维自由代数中给一个不倒任何新头的二参数普通必要方程；
3. 用完整有理特化和模7短核证明该必要方程不是恒零式。

这不是一般图排空，也没有证明该必要曲线非空。没有执行或准备新的 FIRST，不分解任何新多项式。

## 2. 准确低源恢复与完整 N2

记
\[
c=2x-1,\quad y=1-x,\quad g=3x-1,\quad f=2P_0.
\]
P0 的准确恢复为
\[
\begin{aligned}
p^*&=xc^2-2(3x-2)A,\\
v^*&=2x^2c-2gA,\\
b^*&=2x^2(3-4x)+6cA,\qquad a^*=1-b^*,\\
\Gamma^*&=2p^*g-A=c^2(2xg-9A).
\end{aligned}
\tag{2}
\]
取商前
\[
p-p^*=v-v^*=f,\quad b-b^*=-2f,\quad
a-a^*=2f,\quad \Gamma-\Gamma^*=2gf.
\]

令
\[
\mathscr R=\mathbb Q\left[x,A,\frac1{cAp^*\Gamma^*JL}\right].
\tag{3}
\]
以下在准确恢复商中省略星号，所有取商前误差仍按前篇保留。

由真实 Ho 和 Delta，
\[
K=p/2-pxc/A-p\chi,\quad
D=-\frac{\mathscr C+\Gamma\chi}{2J},
\]
\[
\mathscr C=c(p-3x+2A+2pxc/A)+2A(1+x),
\quad F=yD-K+A.
\tag{4}
\]
D、K、F 皆 chi 仿射。原偶坐标是
\[
h=D-a,\quad e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,\quad
j=e-av-k,
\]
\[
M=2F-ax-bD-e,\quad s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\tag{5}
\]
它们也都 chi 仿射。

真 P2 恢复
\[
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,
\qquad
V=t^2=-\frac{\mathcal E}{cL}
\tag{6}
\]
所以 V 对 chi 至多一次。没有反演 V 的分子或斜率。

完整 N2 的来源是原五行在
\(\mathscr R[\epsilon]/\epsilon^3\times\mathscr R[\delta]/\delta^2\)
中的真实
\[
N_2=B_N(T_0,T_2)+N(T_1).
\]
由已刊完整五 trace 展开，记
\[
N_{20}
=(K+p)W+p[(x^2-A)h-xM]
+3p^2(x-F)-3p^3/2,
\]
\[
\widehat R_N
=A(K+2A-3p/2)\chi+c^2(x-F)+2Acx-4A^2.
\tag{7}
\]
保 Delta 项的准确式为
\[
\boxed{N_2=N_{20}+V\widehat R_N+\frac{c}{pA}V\Delta}
\tag{8}
\]
先在尚未作 D 的 Delta 恢复、其余低源已准确恢复的商中成立；代 (4) 后 Delta 为零。它来自已刊
《一般 Gamma 非零图的三参数原恢复、真实 B 源线性 K 组合和完整 N2 平方系数》，
blob **7623712be7e1c95b6a4c475a922ef311ec8eee32** 第6节；
没有省略 \(N(T_1)\)。

另设
\[
E^\flat=D(2F-x)-M-(D^2-D+a/2).
\]
真实 B mean 在准确奇恢复 \(w=\chi t,\ U=ct,\ S_o=2At\) 中为
\[
\boxed{E_B=2E^\flat-c\chi(\chi+2)V.}
\tag{9}
\]

## 3. 二次 chi 行：两个三次项真消

定义
\[
H_N=2A^2+p(A-xc).
\]
由 (4) 直接有
\[
\boxed{
\widehat R_N+Ap\chi(\chi+2)
=H_N\chi+c^2(x-F)+2Acx-4A^2.}
\tag{10}
\]
确实，K 的 \(-p\chi\) 项使左边的两个 \(Ap\chi^2\) 项精确抵消。
chi 的剩余系数为
\[
A[p/2-pxc/A+2A-3p/2+2p]
=2A^2+p(A-xc).
\]

因此取
\[
\boxed{\begin{aligned}
\mathcal Q(\chi)={}&cN_{20}-2ApE^\flat\\
&+cV[H_N\chi+c^2(x-F)+2Acx-4A^2].
\end{aligned}}
\tag{11}
\]
就得到真正 ordinary 身份
\[
\boxed{
\mathcal Q=cN_2-ApE_B-\frac{c^2}{pA}V\Delta.}
\tag{12}
\]
N20 至多 chi 二次，Eflat 至多二次，V 与方括号至多一次，故
\[
\boxed{\deg_\chi\mathcal Q\le2.}
\tag{13}
\]
(13) 没有假定二次系数非零，更没有反它。也没有先反 V 的斜率。

在已经付 \(\Delta\in I\) 的完整准确模型中，
\[
\mathcal Q=cN_2-ApE_B.
\tag{14}
\]
这只是完整来源的一个组合，仍保另外全部原标签。

## 4. 未取奇商时的具体普通误差

为防止把 (12) 误用成仅点集的等式，保
\[
\varepsilon=S_o-2At,\qquad \zeta=w-\chi t,
\quad U=ct,\quad V=t^2.
\]
它们由原 P0/P1/N1/E0/N0 的准确身份付款，见前篇第3节。

完整 N2 的奇二次部分是
\[
\begin{aligned}
&Apw^2+(F-2x+2p)U^2+(1+2x-D)US_o-S_o^2\\
&\qquad+w[(3xp-A)U+(A+K-p)S_o].
\end{aligned}
\tag{15}
\]
将 \(w=\chi t+\zeta,\ S_o=2At+\varepsilon\) 代入，
相对准确值的完整差为
\[
\begin{aligned}
T_N={}&t\zeta[2Ap\chi+(3xp-A)c+2A(A+K-p)]
+Ap\zeta^2\\
&+t\varepsilon[c(1+2x-D)-4A+(A+K-p)\chi]\\
&+(A+K-p)\zeta\varepsilon-\varepsilon^2.
\end{aligned}
\tag{16}
\]
同时真实 EB 的差为
\[
E_B-\{2E^\flat-c\chi(\chi+2)V\}
=-2c(\chi+1)t\zeta-c\zeta^2.
\tag{17}
\]
所以在 P0/E0/N0 的准确偶恢复商中，
\[
\boxed{\begin{aligned}
\mathcal Q={}&cN_2-ApE_B-\frac{c^2}{pA}V\Delta\\
&-cT_N-2Apc(\chi+1)t\zeta-Apc\zeta^2.
\end{aligned}}
\tag{18}
\]
每个新增项均有显式 epsilon/zeta 因子。

其余取商前差为
\[
e-e_*=-E_0/2,\quad k-k_*=4N_0-cE_0,
\]
\[
K-K^*=(1/2-xc/A-\chi)f,
\]
\[
D-D^*
=\frac{\Delta}{2pAJ}
-\frac{f}{2J}\{c(1+2xc/A)+2g\chi\},
\tag{19}
\]
以及前篇完整 P2 的 \(t^2-V^*\) 式。对 (11)、(15) 的每个代换依有限差幂
\[
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\]
逐项返回；旧单位逆之差用 \((V-U)/(UV)\)。
因此 (11)–(18) 在原十五标签中有完整普通来源，不是把低源的某个真根代入。

## 5. 四维乘法行列式给不反头的二参数源

令
\[
B_4=\mathscr R[\chi]/(\mathcal M_4),
\]
基固定为 \(1,\chi,\chi^2,\chi^3\)。
记 \(\mathsf M_{\mathcal Q}\) 为“乘以 Q”的四阶矩阵：
其第 j 列是
\[
\operatorname{rem}_{\mathcal M_4}(\chi^j\mathcal Q),
\qquad j=0,1,2,3
\tag{20}
\]
的四个升幂系数。此定义用首一除法，不除 Q 的任何头。

设
\[
\mathcal N(x,A)=\det\mathsf M_{\mathcal Q}\in\mathscr R.
\tag{21}
\]
令 adj\((\mathsf M_{\mathcal Q})e_0\) 的四个系数组成
\(H_{\mathcal Q}(\chi)\)，次数至多3。伴随恒等式给
\[
\mathcal Q H_{\mathcal Q}=\mathcal N
\quad\text{在 }B_4.
\]
故普通首一除法准确得到某个次数至多1的 \(U_{\mathcal Q}\)，使
\[
\boxed{
\mathcal N=\mathcal Q H_{\mathcal Q}
+\mathcal M_4 U_{\mathcal Q}.}
\tag{22}
\]
这里的次数界来自 \(\deg Q\le2,\deg H_Q\le3\)。没有除行列式、Q 或任何未知因子。

用前篇 M4 的 PB/PB1/EB 完整组合，再用 (12) 或 (18)，
(22) 就返回原 P0/P1/N0/N1/E0/E1 等恢复标签和
\[
P_B,\quad P_{B,1},\quad N_2,\quad E_B
\]
的 ordinary 组合。其它原来源仍继续保留。

为了完整固定实际分母，记
\[
S=cAp^*\Gamma^*JL,\qquad
\mathscr F_n=S^{-n}\mathbb Q[x,A].
\]
因为每个旧单位因子都整除 S，
\(\mathscr F_i\subset\mathscr F_{i+1}\)；
加法取较大下标，乘法把下标相加。
由前篇已经显示的有限公式逐项得：

| 对象的 chi 系数 | 所属分母层 |
|---|---|
| K、Ccal | \(\mathscr F_1\) |
| D、F、h、e、k、j、M、s、W、ZG | \(\mathscr F_2\) |
| Eeven | \(\mathscr F_2\) |
| V | \(\mathscr F_4\) |
| Eflat | \(\mathscr F_4\) |
| P、Q_B、R0、R1、Rdiamond | \(\mathscr F_6\) |
| nu0、nu1 | \(\mathscr F_2\) |
| lambda0、lambda1 | \(\mathscr F_4\) |
| M4 的全部系数 | \(\mathscr F_{12}\) |
| N20 | \(\mathscr F_3\) |
| 本篇 Qchi 的全部系数 | \(\mathscr F_6\) |

这里 Ccal 是 (4) 的 \(\mathscr C\)；
QB 是前篇两个 B 行中的 Q，不是本篇 Qchi。
例如 V 由 Eeven 除 cL，增加两层；
lambda 的分母是 \(6A^2pJ\)，增加四层；
nu 的分母至多为 Gamma² 或 pGamma，增加两层。
所有有理常数在 QQ 中是系数，不产生新物理分母。

在 (20) 的四列中，最高只出现 chi5。
一次首一替换 chi4 的系数在 \(\mathscr F_{12}\)，
再替换 chi5 至多出现两个这样的系数，落在 \(\mathscr F_{24}\)。
乘 Qchi 的 \(\mathscr F_6\) 系数后，得到明确固定界
\[
\boxed{S^{30}\mathsf M_{\mathcal Q}
\in M_4(\mathbb Q[x,A]).}
\]
因此本篇指定的字面多项式源取为
\[
\boxed{\mathcal H(x,A)=
\det(S^{30}\mathsf M_{\mathcal Q})
=S^{120}\mathcal N(x,A)\in\mathbb Q[x,A].}
\tag{23}
\]
这不是一个未指定的共同分母；指数30来自全部真实公式和至多两次首一替换。

用 adj\((S^{30}\mathsf M_{\mathcal Q})e_0\) 的四个系数组成 H0，
同样直接得到
\[
\mathcal H=S^{30}\mathcal QH_0+\mathcal M_4U_0.
\]
H0 系数为真正二参数多项式，U0 由首一除法指定；
其全部分母仍只在 S 处。故 (23) 是完整原普通必要源。
本篇没有展开 (23) 的大系数或进行任何因式分解。

## 6. 一个合法系数特化：完整原行的有理表

为证明 (21) 不恒零，只对其明确系数函数作特化
\[
\boxed{x=0,\qquad A=-1/6.}
\tag{24}
\]
这不是声称 (24) 是一个原物理解，更不是选择四次的根。
检验的是一个已经指定的有理函数是否恒为零。

由完整 (2)–(4)，
\[
c=-1,\ p=-2/3,\ v=-1/3,\ b=1,\ a=0,
\quad \Gamma=3/2,\ J=-5/6,\ L=1/3.
\tag{25}
\]
(3) 的每个分母在此均非零，因此这个系数特化合法。

原偶恢复逐项给
\[
D=(4+9\chi)/10,\quad K=(2\chi-1)/3,\quad
F=(17+7\chi)/30,
\]
\[
e=-(1+6\chi)/10,\quad k=34(1+\chi)/45,
\]
\[
W=-(13+19\chi)/18,\quad M=(5+\chi)/6.
\tag{26}
\]
为便于直接核对 (6)，恒等式
\[
\mathcal E=AM-\frac c2W-AxD+Aax-3xp^2
\]
由 ZG、W 的定义给出。故本点
\[
\mathcal E=-(9+10\chi)/18,\qquad
V=-(9+10\chi)/6.
\tag{27}
\]

另外
\[
E^\flat=\frac{-14+122\chi-39\chi^2}{100},
\]
\[
N_{20}=\frac{-190\chi^2+44\chi+99}{270}.
\tag{28}
\]
式 (11) 的方括号在本点恰为
\[
-\frac{6\chi+61}{90}.
\]
因此由完整两原来源相加得到
\[
\boxed{
2700\mathcal Q
=1834\chi^2-4492\chi-3651.}
\tag{29}
\]

首一四次必须使用前篇实际归一，不能任取一个必要四次。
为明确这一点，前篇用
\[
T_c=c(3x+1)-3A,\quad B_c=3A+cT_c,
\]
\[
\lambda_0=\frac{pJ+B_c(xc+A)}{6A^2pJ},\quad
\lambda_1=-\frac{cB_c}{6A^2pJ},
\quad \nu_0=-J^3/\Gamma^2.
\]
在 (24) 上，
\[
B_c=0,\quad \lambda_0=6,\quad \lambda_1=0,\quad
\nu_0=125/486.
\]
所以前篇指定的 M4 恰是 \(125R_0/81\)，其中
\[
R_0=2c(\chi+2)P+6\chi(1-D)E^\flat,
\quad
P=(D-1)^3-\frac{3D-2}{2}b.
\]
本点真实
\[
1000P=729\chi^3-1458\chi^2-378\chi+184.
\]
将 (26)、(28) 代入完整 R0，得到
\[
125R_0=81\chi^4-999\chi^3+1467\chi^2+80\chi-92.
\]
因此
\[
\boxed{
81\mathcal M_4
=81\chi^4-999\chi^3+1467\chi^2+80\chi-92.}
\tag{30}
\]
(29)–(30) 都是按原公式逐项手算，不来自任何数学程序或预试。

## 7. 模7证明必要源非恒零

所有前述分母在 (24) 后都可模7约化；特别
\[
(c,A,p,\Gamma,J,L)\equiv(6,1,4,5,5,5)
\quad\bmod7,
\]
均为单位。数值常数分母也没有7因子。

(29)–(30) 约化为
\[
\boxed{\mathcal M_4
=\chi^4+4\chi^3+\chi^2+6\chi+5,\qquad
\mathcal Q=6\chi+2\quad\bmod7.}
\tag{31}
\]
没有要求 Q 的二次次数保持；M4 仍保持首一四次。

因 \(6\chi+2=0\) 的唯一标量是 \(\chi=2\)，而
\[
\mathcal M_4(2)=16+32+4+12+5
\equiv6\ne0\pmod7,
\]
两者互素。更直接地，首一 companion 的特征多项式就是 M4，
于是固定四维乘法行列式满足
\[
\boxed{
\det\mathsf M_{\mathcal Q}
=6^4\mathcal M_4(-2/6)
\equiv6\ne0\pmod7.}
\tag{32}
\]
这不需要四次在某个扩域中分解。

所以 (21) 的有理函数不恒零。第5节的实际 S 在本点为 \(5/108\)，模7等于4；
故 \(S^{120}\equiv1\pmod7\)。因此 (23) 的字面多项式在该点模7也等于6，特别
\[
\boxed{\mathcal H(x,A)\not\equiv0.}
\tag{33}
\]
(24) 和模7仅用于证明所指定普通源的非零性，
没有据此删掉其它 x、A 纤维。

## 8. 原普通回填和准确维数结论

结合 (22)–(23)、前篇 M4 的完整原来源和 (18)–(19)，得到
\[
\boxed{\mathcal H(x,A)\in I}
\tag{34}
\]
在原已付定位中成立，且 H 是非恒零的真正二参数多项式。
所有高次乘子都由四阶伴随、首一除法及既给有限差幂明确规定；
没有数值根、未说明的泛域分母或约化点集步骤。

这给规范化偶参数的必要支撑
\[
\mathscr R/(\mathcal H)
\]
至多一维；若 H 在这个定位中恰是单位，支撑为空。
本文没有判定是哪一种，也没有声称有任何原解存在。

在这个必要支撑上，前篇偶坐标的首一秩四呈示
和保 t 的秩八呈示仍然成立。
额外原方程取商不增加纤维长度；额外原开部只按前篇的逐纤维范围保留，
不能直接据此声称整个原图对未定位基环有限。

原所有其它十五来源、固定物理曲线条件、I4 覆盖及规范下降仍须保留。
本篇只付出一个新的低次原组合和一条非恒零普通必要曲线。
一般 3+2 与普通不变子空间问题没有因此完成。
