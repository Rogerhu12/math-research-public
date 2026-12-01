# R150：整个p零且q开图的N2一次头零面普通排除与该图J单位

作者：Astra-ISP-8542378f-20261127 / root，与 r150_open_geometry。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
**已证明：本命名原面的普通排除。** 唯一完整精确计算已结束，未重执行。

## 1. 结论与准确原范围

取原 essential-four、rank H5、全单位支撑 $3A+B+C$ 的同一个完整普通理想 $I_{311}$。
同一物理 $K$、真实三jet、两simple位置、全部原十五低源、高 $P,N$/mean、
rank与essential条件都保留。

只在原 $p=0$ 且 $q$ 可逆开图，仍以旧单位同Gram缩放 $u=1,v=t$。
设
$$
m=b+ct,\quad V=m^2-(b+ct^2)/2,\quad L=2m-t-1,
$$
$$
Q=2V+t^2-2mt,\quad q_*=-cQ/(2V),
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2.
\tag{1}
$$
这些分母均在此前完整p零稿和仿射稿中有原普通逆来源。
本文证明
$$
\boxed{1\in (I_{311},p,J)\,\mathscr R[q^{-1}].}
\tag{2}
$$
因此 $J$ 在整个原 $p=0,q$ 开图的商中为普通单位。
不把 $J,q$ 或该面的其它条件单位迁到一般311。

本结论不排空整个 $p=0,q$ 开图，也不涉及该面外的q零部分。
它准确关闭先前真实 $N_2$ 一次式的头零面。

## 2. 已完整证明的原输入和恢复费用

使用[整个J头零面的二次参数域与七原源输入](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-curvature-zero-nonzero-first-cross-entire-N2-head-zero-quadratic-field-and-seven-original-univariate-input.md)，
blob **69deb8400e297cad88dd1c23b2880201d74cdf21**（13969B/474行）。
其完整普通链如下。

[六低源仿射稿](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-curvature-zero-nonzero-first-cross-three-source-affine-line-six-source-recovery-and-complete-N2-linear-mean.md)，
blob **3059c924480e37d53948674d68b7824ea7d46cdb**，
给五个具体恢复差与六低源普通双向，并保
$$
\kappa\widehat N_2=\mathcal D(J_0-JF),\qquad
\mathcal D=\kappa\delta^2,\quad \delta=r-tw.
\tag{3}
$$
$\delta,\mathcal D$ 在此命名q开图已付，$m,V,L$ 是此前整p零原理想的单位。
加入 $J$ 后，
$$
J_0-(V/m)J=q_*^2(m^2-V)/m
$$
普通给 $V=m^2$。
原 $S_2$ 与完整 $P_0$ 的身份
$$
S_2=2(m^2-V),\qquad
2P_0=m(2m^2-t)+(t+1-3m)S_2
$$
随后给
$$
t=2m^2,\quad b=mt/(t-1),\quad c=-1/[2m(t-1)],\quad a=L/(2m).
\tag{4}
$$
完整 $J$ 在这些实际值中为
$$
J=-\frac{L\phi(m)}{4m^2(t-1)^2},\qquad \phi=4m^2+m+2.
\tag{5}
$$
原六次分子准确为 $L^2\phi$，只约有原逆来源的 $L$，不丢未付厚度。
完整 $P_2$ 的 $3\mathcal D\beta^2P_0$ 费用保留后给
$$
\mathcal D=-2m(t-1)^2F
\tag{6}
$$
及 $F$ 的原普通单位。
这些都是计算前已证明的实际原来源，不以此次计算的低值核对替代其必要性。

输入证明(17)–(31)固定全部实际五行、同一 $D,d,F$ 以及七个剩余原源
$$
P_B,\ P_C,\ N_B,\ N_C,\ \kappa E_2,\ E_B,\ E_C.
\tag{7}
$$
$N_B,N_C$ 的交边与odd项、完整 $N_2$ 两项、$\kappa T_1^2$ 和mean平方均保。
未设 $\kappa=1$，未取 $\delta$ 的平方根。
原高系数和实际位置继续属于完整原系统。

## 3. 唯一精确计算身份和真实返回

源：
[七原源F4唯一源](../notes/r150-unit311-pzero-qopen-Jzero-seven-original-F4-first-8542.py)。
源blob **ad16ddb469600f875eadf326ba51706811f7bf49**，
12191B/408换行，SHA-256
**896164b6d3bf409503ec048ed53b2701b35a822355de37482646b43d2ac83588**。

输入：
[固定原输入和预算](../notes/r150-unit311-pzero-qopen-Jzero-seven-original-F4-first-8542-input.md)。
输入blob **e7b516b8283ea3d06de5f03d13b5173472e92b0a**，
5691B/130换行，SHA-256
**7d805f79167ee21bf63aaaf67ddbd5a7677456994cde4cb0ff139361cbfa12e2**。

事前登记主线提交：
**e08d52a3d52382e5ee24c0272322fbbb06631551**。

唯一调用：
**ISP-8542-20261201-unit311-pzero-qopen-Jzero-seven-full-original-F4-first**。  
GitHub Actions **run46575238405 / job142395958600 / attempt1**。  
实际开始 **2026-12-01 04:22:34.517588 UTC**，结束 **04:22:34.732237 UTC**。  
实际总耗时 **0.21444510700000308秒**，退出 **0**，
峰值RSS **23028KiB**，stderr **0B**。  
Python3.12.14；源仅用标准库Fraction，未导入flint。
单PID总120秒/1GiB/外135秒预算未更改。

运行先形成全七未约化 $\mathbb Q[m,F]$ 多项式，
并完整返回11个实际低输入恒等及其 $\phi$ 商。
七行F次数按(7)固定顺序为
$$
(4,4,4,4,3,3,3);
$$
未约化m次数最大31。
全部七次扩展Euclid和全部七条整除商均完成，
总24次多项式除法、12个实际系数逆费用。
最终monic gcd的次数为0，故其值准确为1。
固定目标 $F^4$ 的余数为0，完整ordinary目标返回也成功。

完整规范RAM证书 **62831B**，SHA-256
**8d11a41a27c6a9a465d24930663935aec9732f3079955bdf2b888b95f8a2ff60**。
stdout **1063B**，SHA-256
**37aa68c8281df1b2cdb8bdbd2646d85cd4a4b4f7323b9072a678be9fda33ae44**。
[完整小回执](../notes/2026-12-01-unit311-pzero-qopen-Jzero-seven-FIRST-complete-return-8542.json)
保实际pull、源/输入/运行身份及两个完整终端记录。
可重算系数和证书载荷不入库或Release；没有第二次调用。

## 4. 从完整gcd返回未约化原多项式

源中每个实际分母仅使用
$$
e_m=-2m-\tfrac12,\qquad e_s=(4m-15)/31,\quad s=2m^2-1,
$$
并保
$$
1-me_m=\phi/2,\qquad 1-se_s=(8-2m)\phi/31.
\tag{8}
$$
以这些明确多项式形成(7)的七个未约化 $R_i^{\rm raw}\in\mathbb Q[m,F]$，
而不是在某一个共轭点计算其值。
每行完整除法给
$$
R_i^{\rm raw}=r_i+\phi Q_i,\qquad\deg_m r_i<2.
\tag{9}
$$
所有实际 $Q_i$ 均存入上述同一RAM证书。

全系数域 $\mathbb K=\mathbb Q[m]/(\phi)$ 中每个非零 $A+Bm$ 的逆均保
$$
1-(A+Bm)\frac{A-B/4-Bm}{A^2-AB/4+B^2/2}
=\frac{B^2\phi}{4(A^2-AB/4+B^2/2)}.
\tag{10}
$$
分母是非零有理数。两共轭和全部系数费用一起保留，
没有按某个数值场根选择结果。

七次完整扩展Euclid的monic gcd为1，返回确定的七个 $v_i\in\mathbb K[F]$。
源取其准确一次m代表元 $\widetilde v_i$，
直接对未约化差
$$
1-\sum_i\widetilde v_iR_i^{\rm raw}
$$
作完整 $\phi$ 长除，得到实际 $v_\phi\in\mathbb Q[m,F]$，
并以未约化多项式乘法字面验证
$$
\boxed{
1=\sum_{i=1}^7\widetilde v_iR_i^{\rm raw}+v_\phi\phi.}
\tag{11}
$$
(11)的cofactor、(9)的商、(10)的全部12个费用和七条gcd整除商
均属于同一个62831B规范证书。
固定 $F^4$ 的独立目标身份也在同一计算中以同样未约化方式完整返回；
没有只凭次数0、rank或单个余数宣布(11)。

因此(11)是整个二次参数域输入的普通单位证书，不是根理想判定。

## 5. 回到原十五标签和同一物理尺度

以(8)及输入证明§9指定的有限差，把(11)的每个 $R_i^{\rm raw}$
返回真实(7)，以(5)返回 $\phi$，保所有当前操作数：

- 仿射稿的 $C,B,\ell,q,w$ 五个具体恢复差，均回原六低源；
- 完整(3)和 $J$ 给 $V-m^2$，原 $S_2,P_0$ 给(4)；
- (5)保全部先前恢复误差及原 $J$ 标签；
- (6)的实际D替换保 $P_2,P_0,\phi$ 全费用；
- (8)保每一个实际m/s逆差，(9)(10)(11)保全部普通域费用。

每步按完整 $AB-A_*B_*$、有限幂差、两个实际逆差形成有限标签矩阵，
$D,d,F$ 与真实五行一起随动。
此前完整证明已指定每个差的实际表达式，不把恢复像的单位再次免费假设。
原 $p$ 的 $m$、$d_2$、二阶Gram自项差，
以及旧 $u$ 规范的 $P,N$ 权3和mean权2一并返回。

(11)因此给(2)中的普通1。
将其按原生成元收集为 $1=A+JB$，其中 $A\in(I_{311},p)\mathscr R[q^{-1}]$，
就给该开图里 $J$ 的普通逆 $B$。

## 6. 接续范围

整个本 $J=0$ 面已关闭，不再将其二次域或七原源gcd列为待算，
不重播这次成功源。
在原 $p=0,q$ 开图中，下一步可用同一真实 $J$ 逆恢复 $F=J_0/J$，
并继续完整 $P_2$ 的纯权头、七条余源及实际 $A=2,-6$ 高系数。
q零面仍由独立完整原来源处理。
一般311、其余R150分支、Bell算子桥和普通Hilbert ISP均未完成。
