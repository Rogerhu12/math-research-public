# R150：一般 3+2 的原首一 chi 三次、三条真二次与低分母二参数相容式

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明；数学程序、import、AST、pilot 执行均为 0 次。

## 1. 范围与新结论

保持同一原全单位 rankH5、3+2 的十五来源。所有符号和已付单位沿：

- 《一般 3+2 的原首一 chi 四次、偶秩四呈示与完整十五来源》，blob **be70c46a9b8fd33c477f21b1b55c1f5f0ddfc5a1**；
- 《真 N2/EB 的二次 chi 行及非恒零二参数普通必要曲线》，blob **990238875ff86df59baa641591a4a706c03cd6bd**；
- [整个 J0 的 C57 全字段与原重数普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-C57-all-fields-original-multiplicities-ordinary-exclusion.md)，4059，主提交 **d64af0586e062446eb609f640d419fce2a64dc52**。

因此当前一般图的 \(c,A,p,L=v-p,\Gamma,J\) 都是原普通单位。J0 面专属的 x、1−x、B、R2 等条件不迁移到一般图。

本篇在前两条正确结论上进一步取得：

1. 同一个真实十五来源理想中的首一 chi 三次；
2. 真 N2、B 一阶 mean、A 二阶 mean 与 EB 组成的三条 chi 二次来源；
3. 由这三条二次的三阶伴随得到低分母、非恒零的二参数必要多项式。

四次呈示仍正确；新的三次是严格更小的同源呈示，不撤回任何已成结论。这里不证明新必要曲线与旧 norm 曲线独立，不声称共同支撑已经有限，也不反演其行列式。

## 2. 同一基环与原恢复

令
\[
c=2x-1,\quad y=1-x,\quad g=3x-1,\quad J=cy-A,
\]
\[
\begin{aligned}
p&=xc^2-2(3x-2)A,\\
v&=2x^2c-2gA,\quad
b=2x^2(3-4x)+6cA,\quad a=1-b,\\
\Gamma&=2pg-A=c^2(2xg-9A),\qquad L=xc-2A.
\end{aligned}
\tag{1}
\]
本节写准确 P0 恢复商；取商前仍有
\[
p_{\rm raw}-p=v_{\rm raw}-v=f,\quad
b_{\rm raw}-b=-2f,\quad a_{\rm raw}-a=2f,\quad
f=2P_0.
\]
基环为
\[
\mathscr R=\mathbb Q[x,A,1/S],\qquad
S=cAp\Gamma JL.
\tag{2}
\]

原 Ho 和 Delta 恢复给
\[
K=p/2-pxc/A-p\chi,\qquad
D=d_0+d_1\chi,
\]
\[
d_0=-\frac{\mathscr C}{2J},\quad
d_1=-\frac{\Gamma}{2J},\quad
\mathscr C=c(p-3x+2A+2pxc/A)+2A(1+x),
\]
\[
F=yD-K+A.
\tag{3}
\]
这不反 x、y、3x−2 或任何新头。

全部偶坐标是
\[
\begin{aligned}
h&=D-a,& e&=2xF-xp-(b+v)D-A,\\
k&=-4A(F-p)-4(xp-A)D+2ce,&
j&=e-av-k,\\
M&=2F-ax-bD-e,& s&=M-ap-bh-j.
\end{aligned}
\tag{4}
\]
记
\[
W=j-vh,\quad Z_G=s-2ph,
\quad
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,
\]
\[
V=t^2=-\mathcal E/(cL).
\tag{5}
\]
D、K、F 和 (4) 的所有坐标对 chi 仿射，V 也对 chi 至多一次。

原奇恢复仍是
\[
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad \ell=(x\chi+c)t
\tag{6}
\]
在准确低源商中。真实五行、迹、Dop 和完整 P/N/mean
始终是前稿中的原定义；特别 N2 保 \(N(T_1)\)。
第7节显示未取这些商时的新误差。

## 3. PB、PB1 降成三次，不反 V 的斜率

记
\[
e=e_0+e_1\chi,\quad
e_1=(p-xc)d_1+2xp,\quad T_1=2vd_1+e_1.
\]
另设
\[
E^\flat=D(2F-x)-M-(D^2-D+a/2),
\]
\[
P=(D-1)^3-(3D-2)b/2,\quad T=e-v,
\quad Q_B=(1-2D)j+T(2D^2-2D+a).
\]
原完整 B 值为
\[
P_B=P+\frac32(1-D)\chi^2V,
\]
\[
\frac23P_{B,1}
=Q_B+[2v(1-D)-T]\chi^2V+4A(1-D)\chi V,
\]
\[
E_B=2E^\flat-c\chi(\chi+2)V.
\tag{7}
\]

若 \(V=V_0+V_1\chi\)，直接从 (7) 得
\[
[P_B]_{\chi^4}=-\frac32d_1V_1,\quad
[P_{B,1}]_{\chi^4}=-\frac32T_1V_1,\quad
[E_B]_{\chi^3}=-cV_1.
\]
因此取
\[
\alpha_3=\frac{3d_1}{2c},\qquad
\beta_3=\frac{3T_1}{2c},
\]
\[
\boxed{
G_0=P_B-\alpha_3\chi E_B,\qquad
G_1=P_{B,1}-\beta_3\chi E_B}
\tag{8}
\]
就有
\[
\deg_\chi G_0,\ \deg_\chi G_1,\ \deg_\chi E_B\le3.
\tag{9}
\]
分母只有旧 c 及 (3) 已付单位。V1 可以为零；
(8) 没有把这层删掉，V=0 的整个自由二次纤维也保留。

## 4. 同一首一四次精确产生首一三次

重列前稿指定的归一，避免换用另一条任意四次：
\[
T_c=c(3x+1)-3A,\quad B_c=3A+cT_c,
\]
\[
\lambda_0=\frac{pJ+B_c(xc+A)}{6A^2pJ},\qquad
\lambda_1=-\frac{cB_c}{6A^2pJ},
\]
\[
\nu_0=-J^3/\Gamma^2,\quad \nu_1=J^2/(p\Gamma),
\]
\[
u_0=\lambda_0\nu_0-(p-A)\lambda_1\nu_1,\qquad
u_1=\lambda_1\nu_1.
\tag{10}
\]
前稿已经完整普通付出
\[
\begin{aligned}
\mathcal M_4={}&
2c(\chi+2)u_0P_B+\frac{2c}{3}(\chi+2)u_1P_{B,1}\\
&+[3\chi(1-D)u_0+C_1u_1]E_B,
\end{aligned}
\tag{11}
\]
其中
\[
C_1=\chi[2v(1-D)-T]+4A(1-D),
\]
且 M4 是首一四次。

将 (8) 代 (11)。EB 的二次 multiplier 头精确消去：
\[
-3d_1u_0-T_1u_1
+2c\alpha_3u_0+\frac{2c}{3}\beta_3u_1=0.
\tag{12}
\]
这就是全部 chi2 系数，没有额外头条件。

定义两个基环系数
\[
\begin{aligned}
d_B={}&3(1-d_0+2d_1)u_0\\
&+[v(3-2d_0)-e_0-4Ad_1+2T_1]u_1,
\end{aligned}
\]
\[
e_B^{\,0}=4A(1-d_0)u_1,\qquad
k_B=e_B^{\,0}-2d_B .
\tag{13}
\]
则 (11) 变成准确普通式
\[
\boxed{
\mathcal M_4=(\chi+2)\mathcal M_3+k_BE_B,}
\tag{14}
\]
其中
\[
\boxed{
\mathcal M_3=2cu_0G_0+\frac{2c}{3}u_1G_1+d_BE_B.}
\tag{15}
\]
由 (9)，M3 至多三次；EB 至多三次。
比较 (14) 的四次系数，得到
\[
\boxed{[\mathcal M_3]_{\chi^3}=1.}
\tag{16}
\]
这里没有除 chi+2。首一性来自完整四次头恒等式与 (14) 的多项式乘法。

展开 (15)，它的实际三个标签为
\[
\boxed{\begin{aligned}
\mathcal M_3={}&2cu_0P_B+\frac{2c}{3}u_1P_{B,1}\\
&+\left[d_B-\chi\left(2cu_0\alpha_3+
\frac{2c}{3}u_1\beta_3\right)\right]E_B .
\end{aligned}}
\tag{17}
\]
所有 multiplier 仅用 (2) 的原单位。
M3 是原来源，不是用某个未付因子除 M4 的结果。

## 5. 真 B 一阶 mean 的全部来源及二次组合

本节先不令 epsilon、zeta 为零。原完整 mean 是
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd.
\tag{18}
\]
由同一原五行的 B 一阶坐标，
\[
(\mathsf Dd)_{B,1}=x(e-k)+vM+r\ell+kD,
\]
而原前五项的 B 一阶坐标为
\(2(av+j+vh+wr)\)。所以准确有
\[
\boxed{\frac{E_{B,1}}2
=E_{10}+r(w-\ell),}
\]
\[
E_{10}=e(1-x-2D+2F)+k(x-D-1)+v(h-M).
\tag{19}
\]
特别这个 E10 含全部原 Dop 项，不是额外定义的自由偶坐标。

写 \(U=\ell-xw\)，故 \(w-\ell=yw-U\)。
与真实 \(E_B=2E^\flat-cw^2-2wU\) 组合，得到
\[
\begin{aligned}
cE_{B,1}+2vyE_B
={}&2cE_{10}+4vyE^\flat\\
&+2cyS_ow-2vwU-2cS_oU .
\end{aligned}
\tag{20}
\]
这里仅使用 \(r=vw+S_o\) 及 \(c+2y=1\)。

在准确 (6) 商中，(20) 给第二条二次来源
\[
\boxed{
Q_B^{(2)}=
2cE_{10}+4vyE^\flat
+2cV[(2Ay-v)\chi-2Ac]
=cE_{B,1}+2vyE_B.}
\tag{21}
\]
E10、Eflat 至多 chi 二次，V 与方括号至多一次，
故 \(Q_B^{(2)}\) 次数至多2。没有反其任何系数。

## 6. 真 A 二阶 mean：完整 E20 和第三条二次

直接取 (18) 的 A 二阶坐标。前五项给
\[
6p^2+bw^2+2(b+v)h+2j+2wr.
\]
原
\[
(\mathsf Dd)_2=p(ax+M)+sx+q\ell+h(bD+e)+jD,
\quad (d^2)_2=\ell^2+2xM.
\]
因此
\[
\boxed{E_2=E_{20}
+bw^2+2wr-2q\ell-2\ell^2,}
\]
\[
\boxed{\begin{aligned}
E_{20}={}&6p^2+2(b+v)h+2j
-2p(ax+M)-2sx\\
&-2h(bD+e)-2jD-4xM+4FM.
\end{aligned}}
\tag{22}
\]
这显示了全部原偶部分，特别两个 Dop 乘积和 T1² 的常数 4p² 都保留。

把 \(q=pw+U-S_o,\ell=xw+U,r=vw+S_o\) 代入，
(22) 的奇部分准确为
\[
\begin{aligned}
-2(A+xp)w^2-2(3x+p)Uw
+2(1+x)S_ow-4U^2+2US_o .
\end{aligned}
\tag{23}
\]
在 (6) 商中，其 V 系数是
\[
-2(A+xp)\chi^2+
[-2c(3x+p)+4A(1+x)]\chi+4c(A-c).
\]
令
\[
D_E=p-3xc+2A(x+2).
\]
与 EB 相加后得到第三条真实二次：
\[
\boxed{\begin{aligned}
Q_E^{(2)}
={}&cE_{20}-4(A+xp)E^\flat\\
&+2cV[D_E\chi+2c(A-c)]\\
={}&cE_2-2(A+xp)E_B .
\end{aligned}}
\tag{24}
\]
原 chi3 项相消，因为
\[
-2c(3x+p)+4A(1+x)+4(A+xp)=2D_E.
\]
所以 \(\deg_\chi Q_E^{(2)}\le2\)，不需要它的二次头非零。

第一条二次仍用前稿真正的完整偶部分
\[
N_{20}=(K+p)W+p[(x^2-A)h-xM]
+3p^2(x-F)-3p^3/2,
\]
以及
\[
\boxed{\begin{aligned}
Q_N^{(2)}={}&cN_{20}-2ApE^\flat\\
&+cV\{[2A^2+p(A-xc)]\chi+c^2(x-F)+2Acx-4A^2\}\\
={}&cN_2-ApE_B-\frac{c^2}{pA}V\Delta .
\end{aligned}}
\tag{25}
\]
N20 保完整 \(B_N(T_0,T_2)+N(T_1)\) 来源。
现在一般 Delta 已付；三条 (21)、(24)、(25) 都是同一个原十五源中的二次。

## 7. 两条新 mean 的完整 epsilon/zeta 差

本节为区别两个恢复阶段，未加星号暂表示原坐标，星号表示第2节的完整准确恢复；在 (27)、(28) 中，左边先按同一未恢复偶坐标及 \(V=t^2\) 评价 (21)、(24) 的显式函数。随后用下列低偶差运输到第2节的系数函数。这样没有把两种星号层级混写成一个等式。

原误差记
\[
\varepsilon=S_o-2At=\frac{fw-\frac23P_1}{c},
\]
\[
\zeta=w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\varepsilon}{2pA}.
\tag{26}
\]
式 (20) 未取商的余项可完整合为
\[
\boxed{\begin{aligned}
Q_B^{(2)}={}&cE_{B,1}+2vyE_B\\
&-2c(2Ay-v)t\zeta-2c(yw-ct)\varepsilon.
\end{aligned}}
\tag{27}
\]
没有省略 zeta2；该项在两个原 mean 之间字面抵消。

由 (23)，相对 \(w=\chi t,S_o=2At\) 的完整差为
\[
\begin{aligned}
T_E={}&t\zeta[-4(A+xp)\chi-2c(3x+p)+4A(1+x)]\\
&-2(A+xp)\zeta^2
+2t\varepsilon[(1+x)\chi+c]+2(1+x)\zeta\varepsilon .
\end{aligned}
\]
同时原 EB 的差为
\(-2c(\chi+1)t\zeta-c\zeta^2\)。
因此 (24) 的准确普通误差是
\[
\boxed{\begin{aligned}
Q_E^{(2)}={}&cE_2-2(A+xp)E_B\\
&-2cD_Et\zeta-2c[(1+x)w+ct]\varepsilon .
\end{aligned}}
\tag{28}
\]
这里 zeta2 同样全部相消；没有删去任何幂零项。

为把全部低偶误差列清，记 \(\delta Z=Z-Z^*\)。
先在未作 P0/Delta 代换的原参数处定义
\[
\bar e=2xF-xp-(b+v)D-A,\qquad
\bar k=-4A(F-p)-4(xp-A)D+2c\bar e .
\]
真正原来源是 \(e-\bar e=-E_0/2\)、
\(k-\bar k=4N_0-cE_0\)，而不是把这些横线误当完整星号。
因此全部逐层差精确为
\[
\begin{aligned}
\delta p&=\delta v=f,\qquad
\delta b=-2f,\quad\delta a=2f,\\
\delta K&=(1/2-xc/A-\chi)f,\\
\delta D&=\frac{\Delta}{2pAJ}
-\frac{f}{2J}\{c(1+2xc/A)+2g\chi\},\\
\delta F&=y\,\delta D-\delta K,\qquad
\delta h=\delta D-2f,\\
\delta e&=-E_0/2+2x\delta F-xf-(b+v)\delta D+D^*f,\\
\delta k&=4N_0-4A(\delta F-f)-4(xp-A)\delta D
-4xD^*f+2c\delta e,\\
\delta j&=\delta e-\delta k-f(a+2v^*),\\
\delta M&=2\delta F-2xf-b\delta D+2D^*f-\delta e,\\
\delta s&=\delta M-f(a+2p^*)-b\delta h+2h^*f-\delta j,\\
\delta W&=\delta j-v\delta h-h^*f,\\
\delta Z_G&=\delta s-2p\delta h-2h^*f .
\end{aligned}
\tag{29}
\]
这里 Delta 项分母的 p 是原 p；它和恢复后的 p* 都是已付原单位的准确运输，不反任何新头。

完整 P2 偶差为
\[
\delta\mathcal E
=A\delta Z_G+(A-c/2)\delta W
+Ap\,\delta D+AD^*f-3xf(p+p^*).
\]
真 P2 保
\[
\begin{aligned}
cL(t^2-V^*)={}&P_2/3+ct\varepsilon-2wP_1/3\\
&-f(h-w^2)/2-\delta\mathcal E .
\end{aligned}
\tag{30}
\]
这给 V 的全部低源返回。

也重列 QN 的完整奇差，避免只援引二次式的点值。
记
\[
\begin{aligned}
T_N={}&t\zeta[2Ap\chi+(3xp-A)c+2A(A+K-p)]
+Ap\zeta^2\\
&+t\varepsilon[c(1+2x-D)-4A+(A+K-p)\chi]\\
&+(A+K-p)\zeta\varepsilon-\varepsilon^2.
\end{aligned}
\]
在准确低偶恢复、尚未取奇商及 Delta 商时，
\[
\begin{aligned}
Q_N^{(2)}={}&cN_2-ApE_B-\frac{c^2}{pA}t^2\Delta\\
&-cT_N-2Apc(\chi+1)t\zeta-Apc\zeta^2 .
\end{aligned}
\tag{30a}
\]
再用 (29)、(30) 运输每个偶坐标和 \(t^2\)。
所有乘积差用
\(XY-X^*Y^*=X(Y-Y^*)+Y^*(X-X^*)\)，
幂差用有限等比和，旧单位逆差用
\(X^{-1}-(X^*)^{-1}=(X^*-X)/(XX^*)\)；
故这些是逐项指定的 ordinary multipliers，不依赖约化或选根。

因 (17)、(27)、(28) 和 (25) 都由实际来源组成，
把整个恢复模型的结果回原时使用这些具体误差，
并不把“只在正确根上成立”替代普通理想成员关系。

## 8. 一个不含显式 V 的原 mean 相容式

两条新二次的 V 系数还具有完整 f 身份
\[
2Ay-v=-2xL-f,\qquad
D_E=-2(2-x)L+f.
\tag{31}
\]
在准确 f=0 商中，令
\[
Z=v y(2-x)+x(A+xp).
\]
把 (21)、(24) 作组合，Vchi 项精确相消：
\[
\boxed{\begin{aligned}
(2-x)Q_B^{(2)}-xQ_E^{(2)}
={}&2c(2-x)E_{10}-cxE_{20}\\
&+4ZE^\flat+4c^2LV .
\end{aligned}}
\tag{32}
\]
再用真正 P2 的 (5)，得到不含显式 V 的二次来源
\[
\boxed{
R_{\rm mean}
=c[2(2-x)E_{10}-xE_{20}-4\mathcal E]+4ZE^\flat .}
\tag{33}
\]
在准确低源模型中，(33) 等于 (32) 左边。

取商前，将本节全部显式函数在同一原偶坐标和 \(V=t^2\) 评价，完整差为
\[
\begin{aligned}
R_{\rm mean}={}&(2-x)Q_B^{(2)}-xQ_E^{(2)}
-\frac{4c}{3}P_2+4cf\chi V\\
&-4c^2t\varepsilon+\frac{8c}{3}wP_1
+2cf(h-w^2).
\end{aligned}
\tag{34}
\]
加上 (27)–(30) 即全部返回原标签。
式 (33) 没有除 x、2−x 或任何新的单头；
本篇也不把它未经证明地称为一次式。

## 9. 三次呈示和全十五来源的理论列模

由 (16)，
\[
B_3=\mathscr R[\chi]/(\mathcal M_3)
\]
对任意剩余基环都是自由秩3，基为 \(1,\chi,\chi^2\)。
再取
\[
B_6=B_3[t]/(t^2-V(\chi)),
\]
得到自由秩6，仍保 V=0、三次重根及它们的全部交叉厚度。

原十五值中七个准确恢复零标签为
\[
P_0,P_1,P_2,N_0,N_1,E_0,E_1.
\]
剩余八标签全部 t 偶，保留为 B3 的真实元素。
M3 的 (17) 已在这个十五来源理想内，故加入首一关系不删掉任何原解；
反向仍由同一普通乘子回原。

因此在三次余商里，原十五来源的偶理想作为
\(\mathscr R\)-模块恰由
\[
\chi^j\overline F_i,\qquad 0\le i<15,\quad 0\le j<3
\tag{35}
\]
生成。它是三行四十五列的理论 ordinary 呈示，零标签仍可全部保留。
这里没有生成矩阵、求秩、解线性方程或运行新程序。

如未来在真实基环中取得这些列的单位回乘，
每个首一除法余商的 M3 项用 (17) 返回，
再按 (26)–(30) 回原。未知 x/A 分母不能擅当单位。
额外原几何条件仍保留；这个十五源呈示不是固定 K 实现性的充分条件。

原四次呈示与新三次的关系是准确 (14)，并且 M3 本身也已是原源。
因此这只是同一来源商更小的有限呈示，不是靠选择一个三次因子取代原四次。
每个固定基域的偶纤维长度上界改为3，保 t 则为6；
若再局部化原几何开部，只保相应逐纤维界，不另断言全基有限模块。

## 10. 三条二次给固定三阶普通行列式

按同一个升幂基 \(1,\chi,\chi^2\)，写
\[
\begin{pmatrix}Q_N^{(2)}\\Q_B^{(2)}\\Q_E^{(2)}\end{pmatrix}
=\mathsf T(x,A)
\begin{pmatrix}1\\\chi\\\chi^2\end{pmatrix}.
\tag{36}
\]
取伴随矩阵的第一行，字面得
\[
\boxed{\det\mathsf T
=\sum_{i=1}^3[\operatorname{adj}\mathsf T]_{1i}Q_i^{(2)}.}
\tag{37}
\]
这连 M3 都不需要使用；三个 multiplier 只在基环，不含 chi。
没有反演 detT 或某个二阶子式。

实际分母可以固定清算。沿
\(\mathscr F_n=S^{-n}\mathbb Q[x,A]\)
的同一分母层：

- 原 e、k、h、j、M、s、D、F 都在 \(\mathscr F_2[\chi]\)；
- E10、E20、Eflat 在 \(\mathscr F_4[\chi]\)；
- V 在 \(\mathscr F_4[\chi]\)；
- QB、QE 的方括号只有基环多项式系数，所以其系数在 \(\mathscr F_4\)；
- QN 的系数在前稿已付 \(\mathscr F_6\)。

因此
\[
\widetilde{\mathsf T}
=\operatorname{diag}(S^6,S^4,S^4)\mathsf T
\in M_3(\mathbb Q[x,A]).
\]
定义完整字面多项式
\[
\boxed{H_{\rm mean}(x,A)=\det\widetilde{\mathsf T}
=S^{14}\det\mathsf T.}
\tag{38}
\]
用 adj\((\widetilde{\mathsf T})\) 的首行即给
\[
H_{\rm mean}
=\sum_i[\operatorname{adj}\widetilde{\mathsf T}]_{1i}
S^{e_i}Q_i^{(2)},\qquad(e_1,e_2,e_3)=(6,4,4).
\tag{39}
\]
所以 (38) 是全部真实分母保留的原普通二参数必要源。
本篇不展开或分解它，不把新 det 付成单位。

## 11. 完整原坐标的模7非零核对

非恒零性可在前稿的同一个合法系数特化
\(x=0,A=-1/6\)
证明。这里检验的是 (38) 的系数函数，
不是声称该特化是原物理解。

(2) 的单位模7为
\[
(c,A,p,\Gamma,J,L)=(6,1,4,5,5,5),\qquad S=4.
\]
真恢复的所有所需条目为
\[
\begin{array}{c|c@{\qquad}c|c}
D&6+3\chi&K&2+3\chi\\
F&5&e&2+5\chi\\
k&2+2\chi&h&6+3\chi\\
j&3\chi&M&2+6\chi\\
s&3&W&2+4\chi\\
V&2+3\chi&E^\flat&5\chi+5\chi^2
\end{array}
\tag{40}
\]
且 \(a=0,b=1,v=2\)。所有这些均由完整 (1)、(3)–(5) 直接模7乘开。

用 (19)、(22) 和原 N20 得
\[
E_{10}=6+6\chi+6\chi^2,\quad
E_{20}=4+4\chi^2,\quad
N_{20}=2+4\chi+5\chi^2.
\]
把它们放入三个完整二次式：
\[
\boxed{
Q_N^{(2)}=2+6\chi,\quad
Q_B^{(2)}=1+2\chi,\quad
Q_E^{(2)}=5+5\chi^2\quad\bmod7.}
\tag{41}
\]
这保留了二次头降为零的情况，没有假定三个次数都保持2。

因此实际升幂系数矩阵为
\[
\mathsf T=
\begin{pmatrix}
2&6&0\\
1&2&0\\
5&0&5
\end{pmatrix},
\qquad
\det\mathsf T=5(4-6)\equiv4\pmod7 .
\]
因为 \(S^{14}=4^{14}\equiv2\pmod7\)，
\[
\boxed{H_{\rm mean}(0,-1/6)\equiv1\pmod7.}
\tag{42}
\]
所以 Hmean 是非恒零的真正必要多项式。
这个证明使用的都是已经指定的原行与固定三阶伴随，
没有执行任何有限域计算程序。

## 12. 两参数相容性的准确剩余范围

现在已有两个完整普通二参数来源：

- 前稿的 \(H_{\rm norm}=S^{120}\operatorname{Norm}_{B_4/\mathscr R}(Q_N^{(2)})\)；
- 本篇的 \(H_{\rm mean}=S^{14}\det\mathsf T\)。

两者各自非恒零已经纯证，但这不证明它们互素、没有公共曲线或给出零维支撑。
两个非零特化也不支付这种独立性。
目前准确结论只是原参数同时满足
\[
H_{\rm norm}=H_{\rm mean}=0.
\tag{43}
\]
是否有共同不可约因子、其整厚度如何与全部十五来源相容，
均未由本篇判定。没有反 detT，也没有在其零面上删去任何纤维。

三次呈示 (35) 和三条二次 (36) 提供更小的同源接口，
可以承接后续原相容研究；它们不自动给 ordinary 1。
原固定 K、I4 覆盖、所有十五真实条件和 u/kappa/eta/rho 的原规范下降
继续完整保留。一般 3+2 与普通不变子空间问题仍未完成。
