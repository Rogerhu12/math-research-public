# R150：整个曲率零9240规范核心的P-series迹坐标κ因子更正

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。

## 1. 撤回原转写等式，采用实际迹坐标

4276原文§10在形成P0至P5的第二整列反演输入时写成
$$
Z_2=G(k_2+\alpha_gk_1+\delta_gk_0).
$$
**此等式错误，现撤回。** 原文blob为
85646832fda5067042870ad07c5893c91c467660；
刊载main为f77e65a6a0ec25d47e190c5c0c7bb2c7f3f4bb12。
它把epsilon²查询系数与其实际迹贡献混同，漏了κ。
这会改变反演输入，不能把错误等式视为无影响的记号选择。

本次直接修订原4276同路径正文，并保本独立更正。
[修订后的完整4276](./R150-appendix-essential-four-unit-three-plus-one-plus-one-entire-curvature-zero-full-actual-position-germ-recovery-and-normalized-finite-core-9240.md)
以本条为正式订正依据。

## 2. 原迹及正确的两种坐标

在原3A+B+C代数的A块，实际迹满足
$$
\tau_A(1)=a,\qquad \tau_A(\epsilon)=0,\qquad
\tau_A(\epsilon^2)=\kappa.
$$
沿原实际查询
$$
Q_A=Gk_0+G(k_1+\beta_gk_0)\epsilon
       +G(k_2+\alpha_gk_1+\delta_gk_0)\epsilon^2
$$
应分别定义
$$
\boxed{
Q_{A,2}=G(k_2+\alpha_gk_1+\delta_gk_0),\qquad
Z_2=\kappa Q_{A,2}.}
\tag{1}
$$
因此A块的迹是aGk0+Z2。原P-series的输入必须是
$$
\boxed{
\mathcal H=(Z_2+aGk_0)/Y_B^*
=\{\,\kappa G(k_2+\alpha_gk_1+\delta_gk_0)+aGk_0\,\}/Y_B^*
\pmod{T^6}.}
\tag{2}
$$
YB*(0)=1，故此逆仍是长度6有限几何和。

最早一次项已能区分错误：由原低源恢复
$$
[T]Z_2=\kappa Gq_0=q_*\delta.
\tag{3}
$$
若漏κ，则错误输入的一次项是q*delta/κ；
用同一个q*进行五步反演，会给出错误的第二列一次坐标。
本次修复的是实际数学输入，不是仅改一个标签。

## 3. 正确父来源与全部有限反演费用

4218正文
06575e17be0113f4c6110acb7c24ba60b2fb9829
的§3式(7)原本就是
mathfrak k=κG、Z2=mathfrak k e2g；
§4的M=aGk0+Z2+S1及§5式(15)至(18)均沿正确迹。
4225正文
2f1d33613d8310ab8d0e2b2ec33a6a767f69a763
的§6式(18)与(22)也分别保正确Z2和实际QA,2。
本次不改这两份正确父稿，也不重新执行其已登记计算。

采用修正后的(2)，4276原来已经完整写出的有限反演为
$$
z^{(0)}=0,\qquad
z^{(r+1)}=
q_*^{-1}\left(\mathcal H-\sum_{j=2}^{5}\rho_j(z^{(r)})^j\right)
\pmod{T^6},\quad r=0,\ldots,4.
\tag{4}
$$
q*和各rho分母均为原whole p0旧单位；不增加新支撑条件。
对实际z=Delta/Y，保完整原P0至P5误差
$$
E_{\rm ser}=q_*z+\sum_{j=2}^{5}\rho_jz^j-\mathcal H,
$$
$$
D_r=\sum_{j=2}^{5}\rho_j
\sum_{i=0}^{j-1}z^{j-1-i}(z^{(r)})^i\in(T),
$$
则
$$
z-z^{(r+1)}
=q_*^{-1}E_{\rm ser}-q_*^{-1}D_r(z-z^{(r)}).
\tag{5}
$$
五次递推的未付初始差乘至少T5，因z本身在(T)中而消于T6；
其余各项按原P-series误差普通返回。
第二列仍准确为
$$
Y_C^*=[\,tY_B^*+Y_B^*z^{(5)}\,]_{\le5}.
\tag{6}
$$

在所有坐标恢复差中，正确乘积的完整差必须保留：
若delta表示新值减旧值，则
$$
\Delta Z_2
=\kappa\,\Delta Q_{A,2}
+Q_{A,2}\,\Delta\kappa
+\Delta\kappa\,\Delta Q_{A,2}.
\tag{7}
$$
不可删最后的交项，也不可把κ的定义误差当作零。
这正是原有限乘积差规则，依原低源、N3恢复κ及germ恢复返回。

## 4. 有限性计数与执行影响

修正后κ与QA,2都已在4276构造的同一个规范有限环内。
(2)只作该环内的加法、乘法及原YB常数1的有限逆；
(4)只用旧q*逆，仍唯一恢复整列。
所以规范位置与查询/germ坐标像的长度上界仍是
$$
385\cdot2\cdot2\cdot6=9240.
$$
这里的理由是**采用正确迹之后**重新核实有限反演的闭合性；
不是声称漏κ的错误公式也能推出正确第二列。

两整列八个RNC式、两self、实际BC、r2C、全25余源、
高端倍率、D/F同步及最后Z替换仍原样保留。
u=1、lambda_g=1只是原文规范像；
原u/lambda与sigma/gamma拆分的自由尺度照旧外保。

原4276是纯手证明，没有数学程序执行。
后续整个p0全高源设计尚未执行数学程序，
发现此误式后已明确分开实际QA,2与迹Z2并据(1)更新其静态设计。
故没有一个已执行数学结果或成功/冻结目标使用了此误式；
不据本更正重播任何旧入口。
普通Hilbert ISP及整个p0物理排空均未完成。
