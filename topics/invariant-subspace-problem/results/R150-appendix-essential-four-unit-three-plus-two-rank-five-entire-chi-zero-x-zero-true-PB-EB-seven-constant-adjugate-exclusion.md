# R150：整个 chi 零面上的 x 零面由真实 PB/EB 七阶常数伴随普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯手证明；数学程序执行 0 次。

在原全单位 rankH5、长度分拆 3+2 图中，本文证明
\[
\boxed{1\in(I_{\rm original},\chi,x).}
\tag{1}
\]
因此 x 只在整个 chi 零面上成为普通单位。
本文不排空整个 chi 零面，不把 x 付款迁移到一般图，
也不改变已经交付的全 chi 零面 FIRST 源、输入或支持。

## 1. 原来源和准确适用范围

沿用：

- [一般 p 可逆的完整二阶 jet 与十来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终 blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [整个 chi 零面的无 Gamma 逆两参数原恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-two-parameter-original-recovery-without-gamma-inverse.md)，blob **d29dad3d866120dfbb033d60fbc3ea2cef4f9570**；
- [整个 J0 与 chi 同零面的真实 PB/EB 排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-chi-zero-true-PB-EB-ten-constant-adjugate-exclusion.md)，blob **a554c15f70f1025d21072ab808dda7547ffdfb48**；
- 整个 t 零面和整个 \(v=p,\Delta=0\) 面的普通排除，主提交分别为 **f536a43c491339ceac2a9937316ec3ff723776b0**、**4b37f43d82e1de6630665d757e7fd70fa6f9461f**。

这些原来源支付 p、A、c、t、v-p。
同时
\[
1\in(I_{\rm original},J_0,\chi),
\qquad J_0=c(1-x)-A,
\]
故在本篇 chi 零面中 J0 已有普通逆。

本证明不需要 Gamma 单位。
既已完成的 Gamma 零面排除不作为这里的新除数。
也不假定 x、1-x、3x-1 或其它尚未知的 x 因子为单位。

## 2. 整个 chi=x=0 商中的完整低坐标

原定义为
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b.
\]
P0 的真实恢复及误差是
\[
\begin{aligned}
p_*&=xc^2-2(3x-2)A,\\
v_*&=2x^2c-2(3x-1)A,\\
b_*&=2x^2(3-4x)+6cA,
\end{aligned}
\]
\[
p-p_*=2P_0,\quad v-v_*=2P_0,\quad b-b_*=-4P_0.
\tag{2}
\]

在整个 \((I_{\rm original},\chi,x)\) 商中，令
\[
\Lambda=A+1.
\]
于是准确有
\[
\boxed{
c=-1,\quad p=4A,\quad v=2A,\quad b=-6A,\quad a=1+6A,\quad
J_0=-\Lambda.}
\tag{3}
\]
旧 A 与本面 J0 单位支付 A、Lambda。
没有从点集取一根。

原无 Gamma 逆恢复
\[
K=p/2-pxc/A,
\]
\[
D=-\frac{Ac(p-3x)+2pxc^2+6A^2x}{2AJ_0}
\]
在(3)中给出
\[
\boxed{
K=2A,\quad D=-\frac{2A}{\Lambda},\quad F=D-A.}
\tag{4}
\]
它们取商前的准确误差仍是
\[
K-K_\chi=-p\chi,\qquad
2pAJ_0(D-D_\chi)=\Delta-pA\Gamma\chi.
\tag{5}
\]
因此本节的所有等式是普通原来源的同余，不是 radical 结论。

继续用真实 E0/N0 恢复：
\[
\boxed{
h=D-1-6A,\quad e=A(4D-1),\quad
k=20A^2-8AD+2A,}
\]
\[
\boxed{
j=12AD-5A-32A^2,\quad M=-5A,\quad
s=-6AD-10A-28A^2.}
\tag{6}
\]
例如
\[
M=2F-ax-bD-e
=2D(A+1)-A=-5A.
\]
原 E0 符号是
\[
E_0/2=2xF-xp-(b+v)D-A-e.
\]
故全部偶恢复差为
\[
e-e_0=-E_0/2,\qquad k-k_0=4N_0-cE_0,
\tag{7}
\]
与上述真实符号一致。

本面只令 w=0，仍保
\[
q=-(1+2A)t,\quad r=2At,\quad \ell=-t.
\tag{8}
\]
T1 与 T1 的平方仍是原物理输入的一部分。
如需完整平方坐标，
\[
W=10AD-3A-20A^2,\quad Z_G=-14AD-2A+20A^2,
\]
\[
\mathcal E=A(5D-15A-3/2),\quad C_V=2A,
\]
\[
t^2=V_\chi=\frac{30A+3-10D}{4}.
\tag{9}
\]
本文不需要反 Vchi，也不选择 t 的平方根。

## 3. 两个实际 B 来源及其全部比例

从完整原 P/N/mean 定义，在真实 w=0 低源商中有
\[
P_B=(D-1)^3-\frac{3D-2}{2}b,
\]
\[
E_B/2=D(2F-x)-M-\left(D^2-D+\frac a2\right).
\tag{10}
\]
这两式来自原 B 节点，不是新的自由偶模型。

取商前 w 误差准确为
\[
P_B=P_{B,0}+\frac32(1-D)w^2,
\]
\[
E_B/2=E_{B,0}-\frac c2w^2-wU,
\tag{11}
\]
而原奇恢复
\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA},
\qquad
\epsilon=\frac{2P_0w-\frac23P_1}{c}
\]
把(11)完整返回原标签。
这里不除 w 或 U。

代入(3)(4)(6)，先得
\[
D-1=-\frac{3A+1}{\Lambda},
\qquad
3D-2=-\frac{2(4A+1)}{\Lambda}.
\]
所以
\[
\begin{aligned}
-\Lambda^3P_B
&=(3A+1)^3+6A(4A+1)\Lambda^2\\
&=24A^4+81A^3+63A^2+15A+1.
\end{aligned}
\]
记
\[
\boxed{F_4=24A^4+81A^3+63A^2+15A+1
=-\Lambda^3P_B.}
\tag{12}
\]

另一原式给
\[
E_B=2D^2+2(1-2A)D+4A-1.
\]
故
\[
\boxed{E_3=12A^3+19A^2-2A-1=\Lambda^2E_B.}
\tag{13}
\]
(12)(13)的每个分母只由 Lambda 的旧原单位支付。

## 4. 两次短除与固定七阶常数伴随

设
\[
G_2=13A^2-290A-55.
\]
直接整系数展开有
\[
\boxed{12F_4-(24A+43)E_3=-G_2.}
\tag{14}
\]

现在仅对固定整数多项式做纸面 mod 5 核。
F4、E3 的次数分别保持为4、3，
它们的首项系数分别为4、2。
记横线为模5：
\[
\overline G_2=3A^2,
\]
\[
\boxed{\overline E_3-(4A+3)\overline G_2=3A+4,}
\]
\[
\boxed{\overline G_2-(A+2)(3A+4)=2.}
\tag{15}
\]
由(14)(15)，F4 与 E3 在 \(\mathbb F_5[A]\) 中互素。

固定整数矩阵 M7 的列为
\[
[E_3,AE_3,A^2E_3,A^3E_3,F_4,AF_4,A^2F_4],
\]
行按 \(1,A,\ldots,A^6\) 升幂排列，即
\[
M_7=
\begin{pmatrix}
-1&0&0&0&1&0&0\\
-2&-1&0&0&15&1&0\\
19&-2&-1&0&63&15&1\\
12&19&-2&-1&81&63&15\\
0&12&19&-2&24&81&63\\
0&0&12&19&0&24&81\\
0&0&0&12&0&0&24
\end{pmatrix}.
\tag{16}
\]
因 mod5 次数没有下降且两式互素，
此7维 Sylvester 映射在 \(\mathbb F_5\) 上可逆。
所以
\[
\delta_7=\det M_7\in\mathbb Z\setminus\{0\}.
\]
这里没有数值执行行列式。

令
\[
v_7=\operatorname{adj}(M_7)e_0.
\]
按前四、后三个坐标组合成整数多项式
\[
U_E(A),\qquad U_F(A),
\]
则真正普通恒等式是
\[
\boxed{U_EE_3+U_FF_4=\delta_7.}
\tag{17}
\]
其次数界分别为3、2。
这是一条固定整数伴随来源，不涉及选择某个 A 根、
域分解、参数搜索或只证明不存在点。

## 5. 回到原标签、完整厚度与条件单位

由(12)(13)(17)，在原 \((I_{\rm original},\chi,x)\) 商中，
\[
\boxed{
\delta_7=\Lambda^2U_EE_B-\Lambda^3U_FP_B.}
\tag{18}
\]
PB、EB 是原完整十五标签中的两个，
不是另造的规范化自由方程。

取商前的恢复误差由(2)(5)(7)(11)和原 P1/N1 差逐层返回；
设一个原有理表达式为 R，则
\[
R(x)-R(0)
\]
清掉已付实际分母后是 x 的普通多项式倍数。
乘法差、逆元差和有限差幂给出有限普通乘子。
所以(18)提升为原定位环中的
\[
\delta_7=\sum_i B_i F_i+B_\chi\chi+B_xx,
\]
Fi 为原来源，所有分母仅用已经列明的原单位。
非零有理常数 delta7 可除，得到(1)。

该提升不先把 x、chi 或其它参数看成约化量，
因此完整保留整个 x=chi=0 面的 nilpotent 厚度。
原 rho 自由二次扩张与本篇 t 二次扩张均保完整两系数；
普通常数按1基系数下降，沿原已付 u/kappa/eta 尺度返回。

结论仅为：
\[
\boxed{x\text{ 在整个原 chi 零面为普通单位。}}
\]
本证明没有把一般图的 x 付款，没有排空整个 chi 零面。
已交付全 chi 零面 FIRST 仍保原固定支持，
不因本篇另加 x 或修改任何源码字节、目标及预算。
