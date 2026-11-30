# R150：一般 3+2 的原首一 chi 四次、偶秩四呈示与完整十五来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明；本篇数学程序、import、AST、pilot 执行均为 0 次。

## 1. 准确范围和结论

本篇在同一个原全单位 rankH5、长度分拆 3+2 图上工作。原普通理想记为 I。使用以下已经支付的原单位：
\[
c,\quad A,\quad p,\quad L:=v-p,\quad \Gamma,\quad
J:=J_0=c(1-x)-A.
\tag{1}
\]
其中 J 的付款是新近完成的
[整个 J0 的 C57 全字段、实际分母和原重数普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-C57-all-fields-original-multiplicities-ordinary-exclusion.md)，
4059 原文 blob **770b590bc511d281eaff5c02c521a2a398baa876**，主提交 **d64af0586e062446eb609f640d419fce2a64dc52**。
其真正 ordinary 结论是 \(1\in(I,J)\)，所以 J 在同一一般原商中有普通逆。

本篇的代数证明先在明确 J 可逆的图上成立；4059 才把这个范围接回整个一般原图。它没有把 J0 特化面上的 x、1−x、B、R2 或 3x−2 单位迁移到一般图。

其它原来源是：

- [一般 p 可逆的完整 P2/N2 与十个 V 来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，3993，blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [整个 t0 的 C39 全字段与原重数排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016 主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**，它由真实 Delta·t 来源支付 \(\Delta\in I\)；
- 整个 \(v=p,\Delta=0\) 原十五来源排除，4020 主提交 **4b37f43d82e1de6630665d757e7fd70fa6f9461f**，付 L；
- 整个 Gamma0 原 ordinary 排除，4039 主提交 **821ece727463710d5e505d901b23e6546c34bd92**，付 Gamma；
- [两个真实 B 行消平方坐标与共同三次头的原普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-two-actual-B-rows-square-coordinate-elimination-and-common-cubic-heads-ordinary-cover.md)，4056，blob **3c1cc304d2ba9942823c049d5e410bd7ee58a9be**，主提交 **c354c1d1450c0efdae21eb27c9365e209fc651ab**。

新增结论是：用真 PB、PB1、EB 的两个普通组合，在原 Delta 恢复之后，构造一个关于 chi 的首一四次
\[
\boxed{\mathcal M_4(\chi)=\chi^4+m_3\chi^3+m_2\chi^2+m_1\chi+m_0}
\tag{2}
\]
作为原十五来源的 ordinary 组合。它不需要分别反演任何一个四次头，也不需要使用 4056 的共同头排除来付头；下面的系数恒等式已经直接付出首一性。

在 P0 准确恢复后，\(m_i\) 只依赖 x、A 及 (1) 中的原单位。偶坐标呈示因此是一个首一自由秩四代数；保留真正 t 的呈示是自由秩八代数。全十五来源都继续保留，不是只保构造 (2) 的三个标签。

本篇没有排空一般 3+2，没有启动新的 FIRST，也没有取得该十五来源的 ordinary 1。额外原几何开部的有限性范围在第 11 节单独说明。

## 2. 同一原五行、真迹和十五标签

原规范化乘法代数为
\[
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R[\delta]/(\delta^2),
\]
\[
\tau(Z_0+Z_1\epsilon+Z_2\epsilon^2;\,Y_0+Y_1\delta)
=aZ_0+Z_2+bY_0+Y_1,\qquad a+b=1.
\tag{3}
\]
五行保持
\[
\begin{aligned}
T_0&=(p\epsilon^2;\,1+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2;\,w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\,h+j\delta),\\
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\tag{4}
\]
实际算子及原一阶量是
\[
\mathsf DZ=T_0(aZ_0+Z_2)+T_2Z_0+T_1Z_1
+T_B(bY_0+Y_1)+T_{B,1}Y_0,
\]
\[
d=\mathsf D1=(x+\ell\epsilon+M\epsilon^2;\,D+e\delta),
\qquad 2F=ax+M+bD+e.
\tag{5}
\]
完整原定义为
\[
\begin{aligned}
P(Z)&=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,\\
N(Z)&=\tfrac12\tau[(d-F)Z^2]-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),\\
E&=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd .
\end{aligned}
\tag{6}
\]
十五标签的顺序是
\[
\mathbf F=(P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},
E_0,E_1,E_2,E_B,E_{B,1}).
\tag{7}
\]
A 块沿 \(T_0+zT_1+z^2T_2\) 取前三 P/N 系数，B 块沿 \(T_B+zT_{B,1}\) 取前两系数；mean 按 (3) 的五个坐标取值。特别始终保
\[
N_2=B_N(T_0,T_2)+N(T_1),
\quad B_N(X,Y)=N(X+Y)-N(X)-N(Y).
\]
没有省略 \(N(T_1)\) 或任何原 Dop 项。

## 3. 原定义、Delta 行和全部低源误差

真定义为
\[
c=2x-1,\quad A=x^2-b/2-v,\quad
p=x-b-v,\quad f=2P_0,\quad L=v-p=xc-2A.
\]
由此
\[
v=xc+p-2A,\qquad
f=p-xc^2+2(3x-2)A.
\tag{8}
\]
置
\[
y=1-x,\quad g=3x-1,\quad
K=yD-F+A,\quad \Gamma=2pg-A,\quad J=cy-A,
\]
\[
H_o=pxc+A(K-p/2),\qquad
\chi=-H_o/(pA).
\tag{9}
\]
因此在取 f=0 以前就准确有
\[
\boxed{K=p/2-pxc/A-p\chi.}
\tag{10}
\]

原
\[
L_o=c(2p-3x+2F)+2A(1+x-D),\quad
\Delta=pAL_o-(2px-A)H_o
\]
给
\[
\boxed{2JD+\mathscr C+\Gamma\chi=\Delta/(pA),}
\]
\[
\mathscr C=c\left(p-3x+2A+\frac{2pxc}{A}\right)+2A(1+x).
\tag{11}
\]
由于 J 已有原付款，可以定义
\[
\overline D=d_0+d_1\chi,\qquad
d_0=-\mathscr C/(2J),\qquad d_1=-\Gamma/(2J).
\]
完整误差是
\[
\boxed{D-\overline D=\Delta/(2pAJ).}
\tag{12}
\]
d1 的逆只使用原 Gamma、J；没有从某个未知 chi 头倒出新单位。

原偶恢复保持准确符号
\[
e_*=2xF-xp-(b+v)D-A,
\]
\[
k_*=-4A(F-p)-4(xp-A)D+2ce_*,
\]
\[
\boxed{e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0.}
\tag{13}
\]
其它原坐标是
\[
h=D-a,\quad j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-ap-bh-j.
\tag{14}
\]

令
\[
U=\ell-xw,\quad S_o=r-vw,\quad t=U/c.
\]
准确奇误差为
\[
\boxed{\varepsilon=S_o-2At=
\frac{fw-\frac23P_1}{c},}
\]
\[
\boxed{\zeta=w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\varepsilon}{2pA}.}
\tag{15}
\]
它们给完整坐标差
\[
\begin{aligned}
w&=\chi t+\zeta,\\
q&=(p\chi+c-2A)t+p\zeta-\varepsilon,\\
r&=(v\chi+2A)t+v\zeta+\varepsilon,\\
\ell&=(x\chi+c)t+x\zeta.
\end{aligned}
\tag{16}
\]

E1 也保真原误差。直接由 (6) 的 A 一阶坐标，
\[
\frac{E_1-wE_0}{2}
=(2p-3x+2F)U+(1+x-D)S_o+(2px-A)w.
\]
代 (15)–(16) 后精确为
\[
\boxed{
E_1=wE_0+\frac{2\Delta t}{pA}
+2(1+x-D)\varepsilon+2(2px-A)\zeta.}
\tag{17}
\]
所以后面的 E1 为零并不是另加假设。原 t 单位与这条来源已经在 4016 支付 Delta；本篇不重新执行该闭面。

## 4. 两个真 B 组合及其普通标签

定义
\[
P=(D-1)^3-\frac{3D-2}{2}b,\quad T=e-v,
\]
\[
Q=(1-2D)j+T(2D^2-2D+a),
\]
\[
E^\flat=D(2F-x)-M-(D^2-D+a/2),
\]
\[
C_1=\chi[2v(1-D)-T]+4A(1-D),\quad
L_1=2(v-A)(1-D)-T.
\tag{18}
\]
这里 \(E^\flat\) 不是原完整 mean E，而是其真实 B 偶部分。

由同一原 (6) 展开得到
\[
P_B=P+\frac32(1-D)w^2,
\]
\[
\frac23P_{B,1}=Q+[2v(1-D)-T]w^2
+4A(1-D)wt+2(1-D)w\varepsilon,
\]
\[
E_B=2E^\flat-cw^2-2cwt.
\tag{19}
\]
因此两个不含显式 t 或 V 的函数
\[
R_0=2c(\chi+2)P+6\chi(1-D)E^\flat,
\]
\[
R_1=c(\chi+2)Q+2C_1E^\flat
\tag{20}
\]
具有完整普通身份
\[
\boxed{
R_0=2c(\chi+2)P_B+3\chi(1-D)E_B
-6c(1-D)w\zeta,}
\]
\[
\boxed{\begin{aligned}
R_1={}&\frac{2c}{3}(\chi+2)P_{B,1}+C_1E_B\\
&-2cL_1w\zeta-2c(\chi+2)(1-D)w\varepsilon.
\end{aligned}}
\tag{21}
\]
这些正是 4056 的实际行；其出处是完整原 P/mean 和 (15)，不是自由选定的多项式。

以下把 e、k 取 (13) 的准确恢复值，K 取 (10)，D 取 (12) 的 \(\overline D\)，并按 (14) 恢复其余偶坐标。相应函数记 \(\overline R_0,\overline R_1\)。令
\[
\overline R_\diamond=\overline R_1-(p-A)\overline R_0.
\tag{22}
\]
此时暂不取 f=0；p 仍是独立系数，(8) 中的 f 保留。

## 5. 两个真实 chi 四次头

在上述恢复中，D、F、e、k、j、M、s 都对 chi 至多一次。记
\[
e_1=[e_*]_\chi=(p-xc)d_1+2xp,
\quad
E_2=[E^\flat]_{\chi^2}=d_1(-cd_1+2p).
\tag{23}
\]
这是由 \(F=y\overline D-K+A\) 和 (13) 直接给出；不使用 f=0。

另有
\[
[P]_{\chi^3}=d_1^3,\quad
[Q]_{\chi^3}=2e_1d_1^2,\quad
[C_1]_{\chi^2}=-2vd_1-e_1.
\]
所以
\[
\boxed{[\overline R_0]_{\chi^4}
=4d_1^2(2cd_1-3p).}
\tag{24}
\]
对第二行先按 (20) 计算，再减 (p−A) 倍第一行。利用准确
\(v=xc+p-2A\)，d1 的三次项消去，得到
\[
\boxed{[\overline R_\diamond]_{\chi^4}
=4pd_1[(xc+A)d_1-2xp].}
\tag{25}
\]
两行次数均至多四。这里即使某个显示的四次头为零，也不删其纤维。

设
\[
B_0=c\Gamma+3pJ,\qquad
B_1=(xc+A)\Gamma+4xpJ.
\tag{26}
\]
定义两个旧单位归一
\[
\nu_0=-\frac{J}{4d_1^2}=-\frac{J^3}{\Gamma^2},
\qquad
\nu_1=-\frac{J}{2pd_1}=\frac{J^2}{p\Gamma}.
\tag{27}
\]
则
\[
[\nu_0\overline R_0]_{\chi^4}=B_0,\qquad
[\nu_1\overline R_\diamond]_{\chi^4}=B_1.
\tag{28}
\]
(27) 只反原 Gamma、p、J。B0、B1 本身都未反演。

## 6. 系数层的完整普通首一恒等式

记
\[
H=3A-xc,\quad
T_c=c(3x+1)-3A,\quad B_c=3A+cT_c.
\tag{29}
\]
式 (8) 直接给
\[
p-A=f-cH.
\tag{30}
\]
从 (26) 逐项相减，
\[
\boxed{(xc+A)B_0-cB_1=pJH.}
\tag{31}
\]
又因 \(B_0=pT_c-cA\)，
\[
\boxed{B_0-6A^2=T_cf-B_cH.}
\tag{32}
\]
合并 (31)–(32) 得到完全准确的系数恒等式
\[
\boxed{
6A^2pJ=[pJ+B_c(xc+A)]B_0-cB_cB_1-pJT_cf.}
\tag{33}
\]
这在取 f=0 前成立；没有借助点集、根式或某个判别式。

令
\[
\lambda_0=\frac{pJ+B_c(xc+A)}{6A^2pJ},
\qquad
\lambda_1=-\frac{cB_c}{6A^2pJ}.
\]
于是
\[
\lambda_0B_0+\lambda_1B_1
=1+\frac{T_cf}{6A^2}.
\tag{34}
\]
所有分母仍是 (1) 的原单位。特别 (33) 不要求 H、2chi+1 或任何一个 B 头可逆。

现在定义
\[
\boxed{\widehat{\mathcal M}_4(\chi)
=\lambda_0\nu_0\overline R_0
+\lambda_1\nu_1\overline R_\diamond
-\frac{T_cf}{6A^2}\chi^4.}
\tag{35}
\]
由 (28) 与 (34)，它的四次系数精确为1，次数至多4。因此 (35) 是真正首一四次，而不是在未知头开图上的四次方程。

## 7. 首一式确属原来源：明确有限差与原乘子

先保 p 未取 P0 商。把 (20) 视为 e、k、D 的多项式，K 已由 (10) 定义，F 和其余坐标依 (14) 代入。按顺序恢复 e、k、D。

对任一多项式 \(H(X)=\sum_mh_mX^m\)，采用明确的普通差商
\[
\mathfrak d_XH(X,Y)
=\sum_{m\ge1}h_m\sum_{j=0}^{m-1}X^{m-1-j}Y^j.
\tag{36}
\]
于是 \(H(X)-H(Y)=(X-Y)\mathfrak d_XH(X,Y)\)，没有反 X−Y。

令 \(D_{ie},D_{ik},D_{iD}\) 分别是 R_i 先换 e、再换 k、最后换 D 所得的 (36)。具体顺序给
\[
R_i-\overline R_i
=(e-e_*)D_{ie}+(k-k_*)D_{ik}
+(D-\overline D)D_{iD}.
\]
所以准确为
\[
\boxed{
\overline R_i
=R_i+E_0(D_{ie}/2+cD_{ik})
-4N_0D_{ik}-\frac{\Delta}{2pAJ}D_{iD}.}
\tag{37}
\]
所有 D 系数都是由 (18)–(20) 和 (36) 指定的有限多项式；不存在未付头除法。

把 (37) 代 (35)，再用 (21) 与 (15)，就将
\(\widehat{\mathcal M}_4\) 返回
\[
P_B,\ P_{B,1},\ E_B,\ P_0,\ P_1,\ N_1,\ E_0,\ N_0,\ \Delta
\]
的普通组合。最后 Delta 按已刊 (17) 及原 t 付款返回原十五标签。式 (35) 的最后一项本身是
\(-T_c\chi^4P_0/(3A^2)\)。

这说明首一式的来源完全在原理想内。未知 chi 头没有被倒置；(33) 也不是只在某个已知复点验证的数值关系。

## 8. P0 准确恢复、两参数基环与完整 f 误差

置
\[
\begin{aligned}
p^*&=xc^2-2(3x-2)A,\\
v^*&=2x^2c-2gA,\\
b^*&=2x^2(3-4x)+6cA,\qquad a^*=1-b^*,\\
\Gamma^*&=2p^*g-A=c^2(2xg-9A).
\end{aligned}
\tag{38}
\]
原误差是
\[
p-p^*=v-v^*=f,\quad b-b^*=-2f,\quad
a-a^*=2f,\quad \Gamma-\Gamma^*=2gf.
\tag{39}
\]
J 和 L 本身只依赖 x、A，无需取商。

用 p* 在 (10)–(12) 定义 \(K^*,D^*(\chi)\)。取商前完整误差为
\[
\boxed{K-K^*=(1/2-xc/A-\chi)f,}
\]
\[
\boxed{
D-D^*
=\frac{\Delta}{2pAJ}
-\frac{f}{2J}\left[c(1+2xc/A)+2g\chi\right].}
\tag{40}
\]
第二式由 (11) 直接得到，不把 Delta 和 f 的费用合并成未说明的余项。

随后
\[
F^*=yD^*-K^*+A,\quad h^*=D^*-a^*
\]
以及 e*、k*、j*、M*、s* 均按第3节原恢复定义。在此处的星号同时表示完整 P0/Delta/偶恢复模型，而不是某个选定根。

令
\[
\boxed{
\mathscr R=
\mathbb Q\left[x,A,\frac1{cAp^*\Gamma^*JL}\right].}
\tag{41}
\]
这些分母在准确 f 商中就是 (1) 的原单位。这里没有新增 x、y、3x−2、任一四次头、chi 或 V 的逆。

将 (35) 取 f=0 得到
\[
\mathcal M_4(\chi)\in\mathscr R[\chi],
\qquad [\mathcal M_4]_{\chi^4}=1.
\tag{42}
\]
这是 (2) 的完整定义：其系数由 (18)、(20)、(22)、(26)–(29)、(34)–(35)、(38)–(41) 逐次给出，不需要展开成大系数表。

(39)–(40) 与 (36) 支付每一项取商差。若遇到原有单位的逆，只使用
\[
U^{-1}-V^{-1}=(V-U)/(UV).
\tag{43}
\]
p*、Gamma* 的逆是在 f 商中原 p、Gamma 逆的像；没有声称它们在未取 f 商的更大环内另有独立付款。由此得到的理想对应是普通商与已付定位的对应，保非约化厚度。

## 9. 真 V 恢复和首一式的三个实际 B 标签

令
\[
W^*=j^*-v^*h^*,\quad Z_G^*=s^*-2p^*h^*,
\]
\[
\mathcal E^*
=A Z_G^*+(A-c/2)W^*+p^*AD^*-3x(p^*)^2,
\]
\[
\boxed{V^*(\chi)=-\mathcal E^*/(cL).}
\tag{44}
\]
所有偶坐标对 chi 仿射，所以 V* 也对 chi 至多一次。只除原 cL，不反它的 chi 头，也不反 V* 的实际分子。

为明确真实 P2 误差，未取商时令
\(\mathcal E=A(s-2ph)+(A-c/2)(j-vh)+pAD-3xp^2\)。完整原式是
\[
\frac{P_2}{3}
=\mathcal E+cLt^2-ct\varepsilon
+\frac23wP_1+\frac f2(h-w^2).
\]
故
\[
\boxed{\begin{aligned}
cL(t^2-V^*)={}&\frac{P_2}{3}+ct\varepsilon
-\frac23wP_1-\frac f2(h-w^2)\\
&-(\mathcal E-\mathcal E^*).
\end{aligned}}
\tag{45}
\]
最后一个差已经由 (13)、(39)–(40)、(36)–(43) 全部返回原低标签。

在准确恢复模型中，记
\[
u_0=\lambda_0\nu_0-(p-A)\lambda_1\nu_1,
\qquad u_1=\lambda_1\nu_1,
\]
此式所有量现在按 (38) 取星号值。则 (35) 的 f 项消失，(21) 的 epsilon/zeta 也为零，得到具体三标签身份
\[
\boxed{\begin{aligned}
\mathcal M_4={}&
2c(\chi+2)u_0\,P_B
+\frac{2c}{3}(\chi+2)u_1\,P_{B,1}\\
&+\bigl[3\chi(1-D^*)u_0+C_1u_1\bigr]E_B .
\end{aligned}}
\tag{46}
\]
这里的 PB/PB1/EB 仍从 (4)–(6) 的实际行形成，并在
\(t^2=V^*(\chi)\) 中读取；不是先自由指定的三项。

只有构造首一式时可用这三个非零标签；其余十二个标签仍必须保留为原图的条件。式 (46) 不表示剩余 N/mean 自动为零。

## 10. 首一偶秩四与保全 t 的秩八呈示

先定义
\[
B_4=\mathscr R[\chi]/(\mathcal M_4(\chi)).
\tag{47}
\]
因为 M4 首一四次，任意基环上均有唯一余式，所以
\[
\boxed{B_4\text{ 在 }\mathscr R\text{ 上自由，基为 }
1,\chi,\chi^2,\chi^3.}
\tag{48}
\]
不要求四次可分、不可约或判别式非零。

再定义
\[
B_8=B_4[t]/(t^2-V^*(\chi)).
\tag{49}
\]
这是另一个首一扩张，故
\[
\boxed{B_8\text{ 在 }\mathscr R\text{ 上自由秩 }8}
\]
并有基
\[
1,\chi,\chi^2,\chi^3,\ t,\chi t,\chi^2t,\chi^3t.
\tag{50}
\]
整个 V*=0、四次重根及其相交的幂零厚度都保留。形成 (49) 时没有倒 t、V* 或某个四次根。

把 (38)–(45) 的准确恢复值放回原五行及 (6)，七个恢复标签
\[
P_0,P_1,P_2,N_0,N_1,E_0,E_1
\]
为零；E1 使用 (17) 的 Delta 付款。剩余八个真实标签固定为
\[
(P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}).
\tag{51}
\]

它们均落在偶子环 B4。具体地，内部变换
\(\epsilon\mapsto-\epsilon,\ \delta\mapsto\delta\)
保原迹；t 反号时，T0、T2、TB、TB1 与这个内部变换相容，
T1 另带负号。原 Dop 和全部 (6) 同时相容。
因此第一 A jet 为奇，(51) 全为偶。这个理由使用真实原五行，而不是把系数自由化。

在取四次余式以前，P/N 余源对 chi 次数至多4，mean 至多3：
偶条目对 chi 至多一次，奇条目对 chi 至多一次乘 t，
而两个奇条目配成 t² 后只增加一次 V*。
完整 N2 还可由已刊 Delta 身份降为至多三次；
这一更低界不是形成 B4 的前提。

设十五源在 B4 中的像为 \(\overline F_i\)。
若
\[
\mathfrak J=(\overline F_0,\ldots,\overline F_{14})\subset B_4,
\]
则在自由基 1,t 下
\[
\boxed{(\mathfrak J B_8)\cap B_4=\mathfrak J.}
\tag{52}
\]
证明只需把任意乘子唯一写成 \(a+tb\)，比较两个基系数。
这对非约化基环同样成立。没有从 WOT/SOT、点集或某个根恢复理想。

## 11. 全十五来源的有限普通系数呈示及准确有限性范围

由 (48)，\(\mathfrak J\) 作为 \(\mathscr R\)-模块恰由
\[
\boxed{
\chi^j\overline F_i,\qquad
0\le i<15,\quad 0\le j<4}
\tag{53}
\]
生成。每个项按唯一首一余式写成四个系数。
这给一个纯理论的四行、六十列完整普通呈示；
七个零标签的二十八列仍可保留为零列。
它不是新的计算源、运行或数值检验。

任何模型内的 ordinary 1，等价于向量
\((1,0,0,0)^\mathsf T\)
属于 (53) 在真实基环 \(\mathscr R\) 上的列模。
这里是 \(\mathscr R\)，不是先过到 \(\mathbb Q(x,A)\) 而删除未知基纤维。

反向回原也完全普通。对每个真实来源做首一除法，
\[
F_i(\chi)=Q_i(\chi)\mathcal M_4(\chi)+R_i(\chi),
\qquad \deg R_i<4.
\]
若 (53) 形成单位，把每个 R_i 替回 F_i；
所有多出的 M4 倍数再用 (46) 回到三个实际 B 标签，
最后用 (13)、(15)–(17)、(37)、(39)–(45) 回原十五来源。
全程没有反任意新头、norm、结果式或矩阵子式。

未施加其它开部时，偶模型商 \(B_4/\mathfrak J\)
是 \(\mathscr R\)-有限模块，至多由四个元素生成；
完整模型商 \(B_8/\mathfrak J B_8\) 至多由八个元素生成。
因此在任意 \(\mathscr R\) 的剩余域上，相应有限代数的长度
分别至多4、8。任何额外原方程取商后仍不增加这个上界。

实际原几何可能还要求额外开部，或另有固定曲线的实现条件。
这些条件仍须全部运输，不能把 (47)–(51) 自行当成完整物理充分条件。
进一步定位不一定保持对整个基环的有限模块性；
本文不作这种断言。但对每个已经固定的剩余域纤维，
有限维代数的任意定位是其某些 Artin 因子的商，
所以长度上界4、8仍保留。

这里的“4”专指规范化偶坐标的呈示；“8”保真正 t 的两基。
它们不把原 u/kappa/eta 自由尺度或额外物理参数默认为有限个。
原 \(\rho^2=\kappa\) 自由扩张仍保两系数，
ordinary 身份按已刊规范取常数系数下降。

## 12. 本篇付出的新输入

本篇完成：

1. 从原 Delta 和正确 E0/N0 误差得到 chi 仿射的 D、K 及全部偶坐标；
2. 真 PB/PB1/EB 的两个组合在该恢复下的完整四次头；
3. 系数层普通身份 (33)，由旧单位而非单头逆得到首一四次 (35)；
4. 完整 f、Delta、P1/N1、E0/N0 和 P2 误差回原；
5. 全十五来源的偶秩四、保 t 秩八呈示及有限普通系数接口。

没有形成或执行新的 FIRST，没有宣称 (53) 已含单位，
没有把首一性或有限纤维推成一般图排空。
原一般 3+2、其它尚开物理图和普通不变子空间问题继续保留。
