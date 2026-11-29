# R150：唯一 2+2 半权图的块内零边厚度归约与共同零面真节点单位

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明新的普通归约与条件单位；没有数学程序执行。** 在四约化活动点、零点邻接全部四点且原 \(m\ne0\) 的图中，加入唯一的 \(2+2\) 半权划分。本篇把全部四个活动 mean 写成可逆双块坐标中的四个准确系数。在一条块内边为零的完整商中，另一条块内边及交叉混合系数的四次幂都属于原 mean 理想，其共同理想的七次幂为零。

因此该零边分支的排空可精确归到两条块内边和交叉混合系数同时为零的原商，普通返回至多取七次即可运输。这个共同零面尚未排空；本篇另外用真实 \(P_i,N_i\) 支付其若干新的单位与同块邻值差，供继续原条件使用。不把 nilpotent 归约冒称原商已约化或为空。

## 1. 原图、唯一半权与可逆双块坐标

引用[原五点 Gram 与完整梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)及[七半权划分的普通分离](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-reducible-center-exclusion-and-seven-half-partition-separation.md)。

活动权按本篇顺序为 \(a,b,c,d\)，满足
\[
a+b=c+d=\frac12,\qquad a,b,c,d\in A^\times.
\]
原零点邻值 \(U_1,\ldots,U_4\) 及 \(m=\tau U\) 为单位，\(\tau X=aX_1+bX_2+cX_3+dX_4\)。原五列、完整最高和二阶物理多项式始终保留。

记
\[
A_0=ab,\quad B_0=cd,\quad h=b-a,\quad k=d-c,\quad
\Delta=A_0-B_0.
\tag{1}
\]
下文为简短将 \(A_0,B_0\) 写作 \(A,B\)，它们是标量，绝非 Gram 算子。七半权分离在当前 \(a+b=1/2\) 商上支付另外两个半权对的值：
\[
2(a+c)-1=2(c-b),\qquad
2(a+d)-1=2(a-c).
\]
故
\[
\Delta=(a-c)(b-c)\in A^\times.
\tag{2}
\]
这是此前普通互素理想结论的条件单位，不是从几何点值非零重新推断。
另有字面关系
\[
h^2=\frac14-4A,\qquad k^2=\frac14-4B,\qquad
Bh^2-Ak^2=-\frac{\Delta}{4}.
\tag{3}
\]
不反演 \(h\) 或 \(k\)。

在两个块中取
\[
e=(b,-a),\quad f=(d,-c),\quad
\sigma_A(X)=2aX_1+2bX_2,\quad
\sigma_B(Y)=2cY_3+2dY_4.
\]
于是
\[
\sigma_Ae=\sigma_Bf=0,\quad
e^2=A+he,\quad f^2=B+kf,\quad
\sigma_Ae^2=A,\quad\sigma_Bf^2=B.
\tag{4}
\]
同块的两个值之差都为 \(1/2\)，故全部坐标变换可逆。

写真实块内边 \(G_{12}=x,G_{34}=y\)。四条交叉边唯一写成
\[
G_{ij}=P+Qe_i+Rf_j+Se_if_j
\quad (i=1,2,\ j=3,4).
\tag{5}
\]
本篇 \(P,Q,R,S\) 是四个交叉坐标；标量 \(P\) 不代表原三次形式 \(P_{\rm orig}\)。例如
\[
P=\sigma_A\sigma_B(G),\quad
Q=\frac{\sigma_A\sigma_B(eG)}A,\quad
R=\frac{\sigma_A\sigma_B(fG)}B,\quad
S=\frac{\sigma_A\sigma_B(efG)}{AB}.
\tag{6}
\]
只用了旧权单位，没有反任何实际边。

## 2. 全部四个原 mean 的准确系数

令 \(\mathsf D=G\operatorname{diag}(a,b,c,d)\)，
\(d_i=(\mathsf D1)_i\)，\(F=\tau d/2\)。原 mean 为
\[
E_i=\sum_j a_jG_{ij}^2-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{7}
\]
在两个块上准确写成
\[
E_{1,2}=E_A^0+E_A^1e,\qquad E_{3,4}=E_B^0+E_B^1f.
\]
其系数就是
\[
E_A^0=2(aE_1+bE_2),\quad E_A^1=2(E_1-E_2),
\]
以及交换两块的对应式。因此四系数和全部四原 mean 生成同一个普通理想。

从 (4)–(7) 得
\[
\boxed{\begin{aligned}
E_A^0={}&16A^2x^2+16ABxy-6AxP-2ByP\\
 &-6AhxQ-2BkyR+\frac{AB}{2}S^2,\\
E_A^1={}&8hx(Ax+By)-4hxP+[(14A-1)x-2By]Q\\
 &+\frac B2(R-4ky)S+\frac{Bh}{2}S^2.
\end{aligned}}
\tag{8}
\]
\(E_B^0,E_B^1\) 由同时交换
\[
(A,x,h,Q,e)\longleftrightarrow(B,y,k,R,f)
\tag{9}
\]
得到；\(P,S\) 不变。

为明确这不是替代 mean，给出展开中的全部基本量。设
\[
l=4Ax+P/2,\quad t_0=4By+P/2,\quad
p_0=2hx+Q/2,\quad q_0=2ky+R/2.
\]
则 \(d_A=l+p_0e,d_B=t_0+q_0f,4F=l+t_0\)。第一块平方行和的常数与一次系数为
\[
\varepsilon_A^0=4Ax^2+\frac{P^2+AQ^2+BR^2+ABS^2}{2},
\]
\[
\varepsilon_A^1=2hx^2+PQ+\frac h2Q^2+BRS+\frac{Bh}{2}S^2.
\tag{10}
\]
同一实际 \(\mathsf Dd\) 的两系数为
\[
(\mathsf Dd)_A^0=4Axl+2hAxp_0+t_0P/2+Bq_0R/2,
\]
\[
(\mathsf Dd)_A^1=2hxl-4Axp_0+t_0Q/2+Bq_0S/2.
\tag{11}
\]
将 (10)(11) 代回 (7)，只用 (3)(4) 即逐项得到 (8)。两块之外没有删去任何活动项；原零点 mean \(E_w\) 仍作为独立原条件保留。

## 3. x=0 商中的显示四次幂返回

现在加入实际边 \(x=0\)，其余交叉边和 \(y\) 完全保留。定义
\[
M_0=AS^2-16By^2,\qquad M_1=y(P-4By+kR),
\]
\[
M_2=-4yQ+(R-4ky)S+hS^2.
\tag{12}
\]
(8) 的准确来源是
\[
\boxed{
M_0=\frac{3E_A^0-E_B^0}{B},\quad
M_1=\frac{E_A^0-E_B^0}{4B},\quad
M_2=\frac{2E_A^1}{B}.}
\tag{13}
\]
另外一个完整原组合为
\[
\boxed{
M_3=AQS-4ByR=2E_B^1+8kM_1-kM_0.}
\tag{14}
\]
这些都是未选根、未除 \(y,S,h,k\) 的普通身份。

置
\[
M_4=16By^2(hS-4ky).
\]
直接相乘，有
\[
\boxed{
M_4=AS M_2+4yM_3-[R+hS-4ky]M_0.}
\tag{15}
\]
再利用 (3)，得到本篇核心普通返回
\[
\boxed{
64B\Delta\, y^4
=16Bh^2y^2M_0-A(hS+4ky)M_4.}
\tag{16}
\]
事实上，右端除去第一项后的差只是
\(16By^2[h^2(AS^2-16By^2)-A(h^2S^2-16k^2y^2)]\)，
恰为 \(256By^4(Ak^2-Bh^2)=64B\Delta y^4\)。

所有 \(B,\Delta\) 都是已付单位，故 \(y^4\) 属于原 mean 理想。另有
\[
\boxed{
A^2S^4=(AS^2+16By^2)M_0+256B^2y^4,}
\tag{17}
\]
故 \(S^4\) 也属于同一原理想。式 (13)–(17) 已显示完整有限乘子；不以 \(y,S\) 的点值为零替代其四次幂。

若回到尚未加入 \(x=0\) 的环，(13)–(17) 与实际 (8) 的差均为 \(x\) 的普通倍数，可逐项取关于 \(x\) 的差商。因此
\[
y^4,S^4\in I_{\rm mean}+(x).
\tag{18}
\]
交换两块同时给 \(x^4,S^4\in I_{\rm mean}+(y)\)。
在完整原商上，两个块内边的单位开集相同；例如
\(x^4=yB_1\) 直接表明 \(x\) 为单位时 \(y\) 为单位，反向同理。这里没有宣称任何一个全局必为单位。

## 4. 全部厚度下的共同零面归约

令 \(\mathcal A_x\) 为完整原物理坐标环在 \(x=0\) 上的商，保所有其它原条件和真正旧单位。在此环中，\(J=(y,S)\) 满足
\[
\boxed{J^7=0.}
\tag{19}
\]
因为任一 \(y^iS^{7-i}\) 中总有一个指数至少四，(16)(17) 给逐项普通返回。

所以共同零面
\[
x=y=S=0
\tag{20}
\]
若最终能由完整原来源证明单位理想，则整个 \(x=0\) 分支也为空：在 \(\mathcal A_x\) 中该来源给 \(1=yB_2+SB_3\)，取七次并用 (19) 即普通返回 \(1=0\)。同理处理 \(y=0\)。

这是一个明确有幂次数界的 nilpotent 运输，并非在当前步骤直接把 \(y,S\) 置零。共同零面尚未排空，本篇不声称 (19) 自身完成了零边分支。

## 5. 共同零面上的完整原节点及新单位

现在只为继续 (20) 的真实条件，进入 \(x=y=S=0\) 商。全部四活动 mean 由 (8) 恒为零，但所有节点及物理条件仍保留。

令 \(\zeta_i=P+Qe_i\) 为第一块第 \(i\) 行在第二块的常数项。其真实原值直接为
\[
P_i=\frac{BR^2}{8}(3\zeta_i+2kR),\qquad
N_i=\frac{BR^2}{16}(2\zeta_i+P+2kR).
\tag{21}
\]
第二块公式同时交换两块及 \(Q,R\)。这是原
\[
P_{\rm orig}(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3,
\]
\[
N(X)=\tfrac12\tau((d-F)X^2)-(\tau X)\tau(dX)
 +F(\tau X)^2+\tfrac14\tau(X\mathsf DX)
\tag{22}
\]
的完整取值。此面上 \(d_A=P/2+Qe/2,d_B=P/2+Rf/2,F=P/4\)，
行支持在另一个块，实际块内边为零；这些事实给 (21)，没有丢任何非零 Gram 项。

原 \(C_i=P_i+U_i^3,H_i=N_i+mU_i^2\) 给 \(P_i,N_i\) 都为单位。因此 (21) 及其另一块版本先支付 \(R,Q\) 为单位。

记
\[
c_A=3P+2kR,\quad \ell_i=c_A+2Qe_i\ (i=1,2),\quad V_A=BR^2.
\]
则
\[
N_i=V_A\ell_i/16,\qquad P_i=V_A(3\ell_i-c_A)/16.
\tag{23}
\]
每个 \(\ell_i\) 是真原单位，且 \(\ell_1-\ell_2=Q\) 为单位。设
\(D_A=\ell_1\ell_2,\ S_A=\ell_1+\ell_2\)。

为支付 \(c_A\)，完整原节点有普通身份
\[
F_i:=N_i^3+m^3P_i^2
=(N_i^2-mU_i^2N_i+m^2U_i^4)H_i
 +m^3(P_i-U_i^3)C_i.
\tag{24}
\]
从 (23) 得
\[
4096F_i/V_A^2=V_A\ell_i^3+16m^3(3\ell_i-c_A)^2.
\]
用第一式乘第二个平方减去反向乘积，再除旧单位
\(V_A(\ell_1-\ell_2)\)，准确得到原组合
\[
J_A=9D_A^2-6c_AD_AS_A+c_A^2(S_A^2-D_A).
\tag{25}
\]
于是
\[
\boxed{
9D_A^2=J_A+c_A[6D_AS_A-c_A(S_A^2-D_A)].}
\tag{26}
\]
左侧为真旧单位，故 \(c_A\) 是这个共同零面原商中的普通单位。整个过程保留 \(c_A=0\) 的全部厚度，没有只排它的几个点。交换两块给
\[
c_B=3P+2hQ\in A^\times.
\tag{27}
\]

原 \(H_i,C_i\) 还准确给 \(U_i/m=P_i/N_i\)，故
\[
\frac{U_1-U_2}{m}
=\frac{c_A(\ell_1-\ell_2)}{D_A}
=\frac{c_AQ}{D_A}\in A^\times.
\tag{28}
\]
另一个同块差 \(U_3-U_4\) 同样为单位；没有支付任何跨块差。

最后，由 (21)
\[
P_i-2N_i=\frac{BR^2Qe_i}{8}
=C_i-2H_i+U_i^2(2m-U_i)
\tag{29}
\]
在第一块为单位，因为 \(e_i=b,-a\) 是旧权单位。另一块同理。故共同零面上新增
\[
\boxed{
Q,R,c_A,c_B,\quad U_1-U_2,U_3-U_4,\quad
2m-U_i\ (1\le i\le4)\in A^\times.}
\tag{30}
\]
这些条件单位仅用于 (20)，不能外推整个唯一 \(2+2\) 图。

## 6. 下一同点条件仍完整保留

为继续计算共同零面，可对任意真实四坐标写
\(X_A=x_0+x_1e,\ X_B=y_0+y_1f\)。原完整形式 (22) 在此恰为
\[
\boxed{\begin{aligned}
16N(X)={}&Ax_1[2Qx_0+(P+2hQ)x_1]\\
 &+By_1[2Ry_0+(P+2kR)y_1],\\
8P_{\rm orig}(X)={}&3(x_0-y_0)(Ax_1^2-By_1^2)
 +2(Ahx_1^3+Bky_1^3).
\end{aligned}}
\tag{31}
\]
两式由 (4) 与 (22) 直接展开，没有把 \(U\) 的四个值当成互相独立的谱根。

共同零面仍须满足全部四组 \(C_i,H_i\)，同一个 \(m=\tau U\)，
\(E_w,P(U),N(U)\)，完整十一二阶和十六最高系数，以及五个真实物理列和 rank 条件。式 (21)–(31) 是供这些条件继续使用的真原低式和单位，尚未给整个共同零面单位理想。

本篇完成的是 (8) 的准确全 mean 坐标、(16)–(19) 的普通四次幂与七次厚度归约、以及 (30) 的共同零面真节点支持。全部结论为纯有限恒等式，无 CAS、试算、模程序或旧冻结源续算。

