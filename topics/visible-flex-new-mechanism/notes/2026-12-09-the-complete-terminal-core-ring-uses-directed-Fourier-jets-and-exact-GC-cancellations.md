# 从已冻结位置到完整末深环：有向 Fourier 喷值与稳定 GC 公式

本次只补真弧长短芯 \(3e8d96dc\) 的第 79 深度环连续包络。
[已付点证和有限表](2026-12-09-the-same-frozen-core-has-a-directed-nonzero-point-residual-and-a-new-finite-weighted-profile.md)
不重算；PDE、全部 8193 个频率槽、共享深度二阶端喷和真腰均不改变。
任务尚无实际回执时，不以源码或触发作为通过。

## 1. 先做精确恒等消去

记 \(g=J(z)^2dx^2+J(z)^{-2}dz^2\)，\(d=\lambda z\)，
\(\beta=J_z/J\)。对于任意浸入的真实单位法 \(N\)，定义
\[
 L=N\cdot X_{xx},\quad m=N\cdot X_{xz},\quad
 k=L/J^2,\quad n=(m^2-d^2)/k.
\]
令
\[
 R_1=k_z-m_x/J^2+\beta(k-n),\qquad
 R_2=m_z-n_x/J^2+2\beta m.
\]
同一位置的混导可交换，于 \(z>0\) 精确得到
\[
 R_1=(N_z\cdot X_{xx}-N_x\cdot X_{xz})/J^2-\beta(k+n).
\]
所以无需把两份相同 \(N\cdot X_{xxz}\) 分别取区间再相减。

对于 \(r=(1+m/d)/k,\ s=(1-m/d)/k\)，原 GC 方程残差恰为
\[
 \rho_r=-(1+m/d)R_1/k^2+R_2/(dk),\quad
 \rho_s=-(1-m/d)R_1/k^2-R_2/(dk).
\]
源码直接算
\[
 \kappa_\Gamma^2\rho_{r,s}
 =(\kappa_\Gamma/k)^2
   \bigl(-(1\pm m/d)R_1\pm(k/d)R_2\bigr).
\]
这些恒等式经另一代理独立逐项核对。
它们要求 \(J_x=d_x=0\)；不能迁移到变角度径规而漏掉相应项。
第一深度胞含 \(z=0\) 的消奇另外处理，本次没有对零作除法。

## 2. 稳定的几何误差输入

实际诱导 Gram 写成
\[
 E=J^2+e,\quad F=f,\quad G=J^{-2}+h,\quad \Delta=EG-F^2.
\]
令 \(T=X_x/\sqrt E,\ V=N\times T,\ N_c=N\cdot X_{zz}\)，
\(\Delta n=J^2N_c-n,\ j=JJ_z\)。沿深度的切向旋转系数及两个法向偏差为
\[
 \omega_z=\frac{h_x-F(2j+e_z)/E}{2\sqrt\Delta},
\quad c_m=m(1/\sqrt E-1/J),
\]
\[
 c_n=N_c(\sqrt E/\sqrt\Delta-J)
       -Fm/(\sqrt E\sqrt\Delta)+\Delta n/J .
\]
真实框架残差的 Frobenius 范数精确等于
\(\sqrt{2(\omega_z^2+c_m^2+c_n^2)}\)。
使用共轭分母恒等式
\[
 1/\sqrt E-1/J=-e/[J\sqrt E(J+\sqrt E)],
\]
\[
 \sqrt E/\sqrt\Delta-J
 =J^2(F^2-Eh)/[\sqrt\Delta(\sqrt E+J\sqrt\Delta)]
\]
保留微小 Gram 误差，避免独立包住两个近单位量后相减。
同样直接以 \(e,f,h\) 及其一阶导表达五个位置微分缺陷；
每条都来自真实正交框架的切/法分解，不从 \(C^0\) 近似推出二阶近似。

腰的已证精确弧长恒等式
\(|T_0|=1,\ T_{0,y}=0,\ T_0'=\kappa_\Gamma N_0\)
也先代数使用。真实法写 \(N=N_0+\delta N\)，用小量计算 \(\delta N\)；
例如 \(N_z\cdot X_{xx}=N_z\cdot(\delta X_{xx}-\kappa_\Gamma\delta N)\)。
这些恒等式没有修改真实曲面。

## 3. 整胞包络与实现边界

全部原二进制 Fourier 系数先以 192 位 Acb 包住。
每个精确模相位独立计算，随后用固定版本的有向复球逆 DFT
同时求所有角胞中心的导数。运行首先核对该 API 的归一化及相位符号；
这只是新实现接口核对，不重做旧科学结果。

每个角胞使用四阶 Taylor 展开，全频绝对导数矩给出严格余项。
深度的五次 Bernstein 控制网先精确求导，再做角度区间及深度限制；
禁止先把位置取宽区间后数值差分。整个真腰原函数及三阶喷余项
在同一材料胞中实际参与。每个基础 binary64 区间运算逐次向外扩一格；
范数只在确知为平方和时使用非负性。

本次请求 \(16384\times32\) 个完整矩形覆盖唯一末深环。
保存真实 Fourier Taylor 控制网、真腰喷值盒和每个已包住矩形的数组，
后续可直接续用，不把未初始化或未访问的数组行当证据。
如果分母或浸入性未判定，记录未决；如果预算到达，保存覆盖边界。

即使整环成功，也只付了末深环；
第一个消奇胞、其余深环、连续可达权及误差积分仍待真正完成。
整环界的大小还须检验是否足以关闭真 GC 误差桥。
本次没有宣称闭曲面、全时 reach、全域固定 \(g\) 的 1ppm
或冻结后机器级精化。

配置：
[完整末深环](../computations/20261209-enclose-the-complete-terminal-ring-of-the-actual-frozen-core.json)。

## 4. 入口消奇的确切延拓（本次环任务不执行）

原共享五次位置在入口的前三个 Bernstein 控制值 \(C_0=C_1=C_2=0\)。
若第一胞长度为 \(h\)，则不改任何系数就可精确写
\[
 \delta X=z^3 F,\qquad
 F\text{ 的二次 Bernstein 控制值}
 =(10C_3,\tfrac52C_4,C_5)/h^3 .
\]
设 \(D=3F_x+zF_{xz}\)，故 \(X_{xz}=z^2D\)。
记 \(m_2=D\cdot N,\ m_{2x}=D_x\cdot N+D\cdot N_x\)，
\(m_{2z}=D_z\cdot N+D\cdot N_z\)，以及
\[
 n_2=(z^2m_2^2-\lambda^2)/k,\quad
 n_{2x}=2z^2m_2m_{2x}/k
       -(z^2m_2^2-\lambda^2)k_x/k^2 .
\]
则 \(m=z^2m_2,\ n=z^2n_2\)，所以
\[
 R_2/d=
 [2m_2+zm_{2z}-zn_{2x}/J^2+2\beta zm_2]/\lambda
\]
在 \(z=0\) 连续，完全不必区间除以 \(z\)。同时
\[
 r,s=(1\pm zm_2/\lambda)/k,\quad
 r_x,s_x=-k_x/k^2\pm
 z(m_{2x}-m_2k_x/k)/(\lambda k).
\]
与第 1 节的 \(R_1\) 恒等式一起，这给出固定输入入口的
可执行消奇表示；本次仅将代数登记，尚无入口整胞数值证。


## 5. 真 Codazzi 给出的另一套同量区间

独立复核还给出直接由小 Gram 缺陷计算的表达式。
令 \(\Delta\Gamma=\Gamma(g_F)-\Gamma(g)\)，真实二次型
\(b=(\begin{smallmatrix}L&m\\m&N_c\end{smallmatrix})\)，则
\[
 R_1=\beta\Delta n+
 J^{-2}(\Delta\Gamma_{xz}^a b_{xa}-\Delta\Gamma_{xx}^a b_{za}),
\]
\[
 R_2=J^{-2}\partial_x\Delta n+
 \Delta\Gamma_{zz}^a b_{xa}-\Delta\Gamma_{xz}^a b_{za}.
\]
其中
\[
 2(g_F)_{ac}\Delta\Gamma^c_{ij}
 =\nabla_i^g e_{ja}+\nabla_j^g e_{ia}-\nabla_a^g e_{ij}.
\]
源码分别计算这一表达式及第 1 节的同量区间，最后取交集；
这保留两个不同的精确抵消。如果两盒不相交，程序报错，
不会选一盒掩盖不一致。该附加公式也经另一代理独立核对。
