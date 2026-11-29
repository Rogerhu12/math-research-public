# R150：唯一 2+2 半权图在内部和与混合项共同零面上的原 trace 二次及交叉参数单位

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在唯一 2+2 半权原图中，两条块内边已由原节点支付为单位。本篇只进入其内部加权边和与交叉混合系数同时为零的完整闭面。全部四个原 mean 在这里有一个不反演块内权差的准确恢复。真实加权节点差随后给
\[
3ABZ^2-16\alpha^2=0.
\]
因此交叉参数 \(Z\) 是这个完整条件商的普通单位。保所有代数厚度，不排空本条件商，不把条件单位传给整个唯一 2+2 图。没有数学程序执行。

## 1. 原范围与两个真实零面

引用[唯一 2+2 的全部四 mean 与可逆块坐标](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-internal-zero-edge-nilpotent-reduction.md)及[共同零面排除与两块内边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-common-zero-exclusion-and-internal-edge-units.md)。

保同一原活动权
\[
a+b=c+d=\frac12,\qquad
A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,\quad \Delta=A-B.
\]
已有 \(A,B,\Delta\) 为普通单位，而且
\[
h^2=\frac14-4A,\qquad k^2=\frac14-4B,\qquad
h^2-k^2=-4\Delta,\qquad Bh^2-Ak^2=-\frac{\Delta}{4}.
\tag{1}
\]
\(h,k,A+B\) 均不作分母。

两个块的单位迹为 \(\sigma_A=2(a,b)\)、\(\sigma_B=2(c,d)\)，
取 \(e=(b,-a)\)、\(f=(d,-c)\)。于是
\[
e^2=A+he,\quad f^2=B+kf,\quad
\sigma_Ae=\sigma_Bf=0,\quad
\sigma_Ae^2=A,\quad \sigma_Bf^2=B.
\tag{2}
\]
原全迹是 \(\tau=(\sigma_A+\sigma_B)/2\)。

真实块内边 \(x=G_{12}\)、\(y=G_{34}\) 现在全局已付。交叉边仍准确写成
\[
G_{ij}=P+Qe_i+Rf_j+Se_if_j\quad(i\in A,\ j\in B).
\]
这里 \(P\) 是交叉常数坐标，原三次形式在下文写 \(P_{\rm orig}\)。

本篇额外加入的两个方程恰为
\[
\boxed{\ \alpha+\beta=0,\qquad S=0,\qquad
\alpha=Ax,\quad\beta=By.\ }
\tag{3}
\]
所以 \(\beta=-\alpha\)、\(y=-\alpha/B\)，且 \(\alpha\) 是已付单位。
这不是块内边零面，也没有重做先前 \(x=y=0\) 的结论。

## 2. 四个原 mean 的完整条件恢复

沿用前篇真系数 \(E_A^0,E_A^1,E_B^0,E_B^1\)。在 (3) 的整个普通商内，其常数两式给
\[
E_A^0+E_B^0=-8\alpha(hQ-kR),
\]
\[
E_A^0-E_B^0=-4\alpha(2P+hQ+kR).
\tag{4}
\]
令
\[
\delta=hQ-kR=-\frac{E_A^0+E_B^0}{8\alpha},\qquad
M=2P+hQ+kR=-\frac{E_A^0-E_B^0}{4\alpha}.
\tag{5}
\]
这里全部分母都是旧单位。

不除 \(h\) 或 \(k\)，而定义
\[
Z=\frac{hR-kQ}{h^2-k^2}.
\tag{6}
\]
准确未取 mean 商的差为
\[
Q-kZ=\frac{h\delta}{h^2-k^2},\qquad
R-hZ=\frac{k\delta}{h^2-k^2},
\]
\[
P+hkZ=\frac M2+
\left(\frac12-\frac{h^2}{h^2-k^2}\right)\delta.
\tag{7}
\]
因此所有四 mean 的原商内
\[
\boxed{Q=kZ,\qquad R=hZ,\qquad P=-hkZ.}
\tag{8}
\]
反向亦完整：在 (3) 上，
\[
E_A^1=-4hx(P+hQ),\qquad E_B^1=-4ky(P+kR),
\]
而 (8) 同时使 (4) 的两式和这两式严格为零。因此没有以两个投影 mean 替代其余两个。

式 (7) 还明确运输任何后续多项式的原误差。若 \(\Psi\) 是关于 \(P,Q,R\) 的普通多项式，置
\(\Psi_*=\Psi(-hkZ,kZ,hZ)\)。依次沿 \(P,Q,R\) 作有限多项式差商，得到字面身份
\[
\Psi-\Psi_*=(P+hkZ)D_P\Psi+(Q-kZ)D_Q\Psi+(R-hZ)D_R\Psi.
\tag{9}
\]
例如第一个差商就是
\([\Psi(P,Q,R)-\Psi(-hkZ,Q,R)]/(P+hkZ)\)，其分子字面可除；后两个依次替换前面坐标。它们是普通多项式，绝非把差本身取逆。结合 (5)(7)，全部恢复误差均回到四个原 mean 的有限普通组合。

## 3. 完整原二次与三次形式

为使后续 trace 可检查，先给同一双块坐标的完整公式，未使用 (3)(8)。对
\[
X_A=x_0+x_1e,\qquad X_B=y_0+y_1f,
\]
原三次恒为
\[
8P_{\rm orig}(X)
=3(x_0-y_0)(Ax_1^2-By_1^2)
 +2(Ahx_1^3+Bky_1^3).
\tag{10}
\]

实际 \(D=G\operatorname{diag}(a,b,c,d)\) 在基
\((1_A,e,1_B,f)\) 中为
\[
D=\begin{pmatrix}
4\alpha&2h\alpha&P/2&BR/2\\
2hx&-4\alpha&Q/2&BS/2\\
P/2&AQ/2&4\beta&2k\beta\\
R/2&AS/2&2ky&-4\beta
\end{pmatrix},
\quad
H_{\rm tr}=\operatorname{diag}(1/2,A/2,1/2,B/2).
\tag{11}
\]
故 \(H_{\rm tr}D\) 对称。令 \(\mathbf d=D1\)、\(F=\tau\mathbf d/2\)，原二次形式为
\[
N(X)=\frac12\tau((\mathbf d-F)X^2)-(\tau X)\tau(\mathbf dX)
 +F(\tau X)^2+\frac14\tau(XDX).
\]
直接用 (2)(11) 有完整普通展开
\[
\begin{aligned}
16N(X)={}&8(x_0-y_0)(\alpha x_0-\beta y_0)\\
&+(16h\alpha+2AQ)x_0x_1-8h\alpha\,y_0x_1\\
&+(16k\beta+2BR)y_0y_1-8k\beta\,x_0y_1\\
&+A[P+2hQ+(2-28A)x-4By]x_1^2\\
&+B[P+2kR+(2-28B)y-4Ax]y_1^2
 +2ABSx_1y_1.
\end{aligned}
\tag{12}
\]
例如 \(x_0^2,y_0^2,x_0y_0\) 的系数依次为
\(8\alpha,8\beta,-8(\alpha+\beta)\)；交叉 \(x_1y_1\) 项来自完整 \(H_{\rm tr}D\)。这些检查说明 (12) 保全部真实块内项和四条交叉边，不使用先前共同零边商的短式冒充本面。

## 4. 真实行的加权三次 trace

现在按 (3)(8) 进入同一条件模型。第一块第 \(i\) 行在两个块上的坐标为
\[
x_0=8\alpha+4hx e_i,\quad x_1=4x(h-2e_i),\qquad
y_0=-hkZ+kZe_i,\quad y_1=hZ.
\tag{13}
\]
由 \((h-2e_i)^2=1/4\)，有 \(x_1^2=4x^2\)。
将完整 (13) 送入 (10)，第一块的真实加权值为
\[
\begin{aligned}
\sigma_A P_i={}&Ax^3(1-4A)
+\frac32Ahk x^2Z-3\alpha Bh^2Z^2-\frac18Bh^3kZ^3.
\end{aligned}
\tag{14}
\]
交换两块给另一式，不要求 \(h\) 或 \(k\) 非零。

置 \(\Sigma=A+B\)、\(K=Ak^2+Bh^2\)。使用 \(y=-\alpha/B\)，完整四点的结果是
\[
\boxed{
\tau P_i=
\frac{\alpha^3\Delta}{AB}\left(2-\frac{\Sigma}{2AB}\right)
+\frac{3hk\alpha^2\Sigma}{4AB}Z
+\frac{3\alpha\Delta}{8}Z^2-\frac{hkK}{16}Z^3.}
\tag{15}
\]
没有只保一块或选择某个根。

## 5. 真实加权 N 及其原 mean 误差

对任意原四点 Gram，完整普通身份是
\[
\tau N_i=\tau(\mathbf d^3)-3F\tau(\mathbf d^2)+4F^3
+\frac14\operatorname{tr}(D^3)+\frac12\tau((\mathbf d-F)E).
\tag{16}
\]
这也是[唯一单点半权原 D-node 四次稿](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-D-node-quartic-and-entire-leading-fiber.md)式 (17) 的一般四点身份；此处使用其原完整误差，并非重复一项新的计算。

在当前准确 mean 恢复中
\[
F=-\frac{hkZ}{4},\quad
\mathbf d_A=2F+4\alpha+r_Ae,\quad
\mathbf d_B=2F-4\alpha+r_Bf,
\]
\[
r_A=2hx+kZ/2,\qquad r_B=2ky+hZ/2.
\]
于是对 \(\delta_d=\mathbf d-2F1\)，
\[
V=\tau\delta_d^2
=16\alpha^2+\frac{Ar_A^2+Br_B^2}{2}
=\frac{\alpha^2\Sigma}{2AB}+\frac K8 Z^2,
\]
\[
M_3=\tau\delta_d^3
=6\alpha(Ar_A^2-Br_B^2)+\frac{Ah r_A^3+Bk r_B^3}{2}.
\tag{17}
\]
三角循环项也全部保留：
\[
\operatorname{tr}(D^3)=-\frac32\alpha\Delta Z^2.
\tag{18}
\]
例如含第一条块内边的两三角之和使用
\(\sigma_B(G_{1j}G_{2j})=Z^2(Bh^2-Ak^2)=-\Delta Z^2/4\)；
另一块交换后给相反的平均值，再乘真实 \(\beta=-\alpha\)。
因此 (18) 的两块贡献相加，不漏任何循环项。

(16) 在完整 mean 商内恰为 \(3FV+M_3+\operatorname{tr}(D^3)/4\)。
用 (17)(18) 展开得到
\[
\boxed{
\tau N_i=
\frac{\alpha^3\Delta}{AB}\left(2-\frac{\Sigma}{4AB}\right)
+\frac{3hk\alpha^2\Sigma}{8AB}Z-\frac{hkK}{32}Z^3.}
\tag{19}
\]
本式不含二次 \(Z^2\) 项，原因是 \(M_3\) 中的
\(3\alpha\Delta Z^2/8\) 与完整循环项 (18) 除四后准确抵消。
该抵消若删去实际交叉三角就不成立。

在未取 mean 商时，(16) 最后一项已显示四个原乘子；
参数恢复误差再由 (9) 给出。所以 (19) 是有完整普通来源的恢复，不是只看复点的等式。

## 6. 同一个原 m 的节点给二次与真单位

从 (15)(19) 逐项相减，线性项与三次项均消去，准确得到
\[
\boxed{
\tau(P_i-2N_i)=
\frac{\alpha\Delta}{8AB}(3ABZ^2-16\alpha^2)
\quad\bmod I_{\rm mean}.}
\tag{20}
\]
全部系数 \(A,B,\alpha,\Delta\) 为此前已付单位。

原节点仍是 \(C_i=P_i+U_i^3\)、\(H_i=N_i+mU_i^2\)，
且 \(m=\tau U\)。原零点的两个完整矩条件是
\[
E_w=\tau U^2-2m^2,\qquad
P_w=\frac12\tau U^3-\frac32m\tau U^2+m^3.
\]
所以对同一批实际 \(U_i\) 有未取商普通身份
\[
\boxed{\tau(P_i-2N_i)=\tau C_i-2\tau H_i-2P_w-mE_w.}
\tag{21}
\]
没有给各节点另选根，也没有把 \(m\) 当独立自由参数。

结合 (5)(7)(9)(16)(20)(21)，
\[
\boxed{3ABZ^2-16\alpha^2
 \in I_{\rm original}+(\alpha+\beta,S).}
\tag{22}
\]
这条属于普通原理想的声明保所有厚度：恢复误差由有限多项式差商给出，所有分母都有已付原来源，不需取根理想或 Nullstellensatz 点值判断。

尤其在这个完整条件原商中，\(Z\) 的显示普通逆为
\[
\boxed{Z^{-1}=\frac{3ABZ}{16\alpha^2}.}
\tag{23}
\]
右式所含分母没有 \(Z\)、\(h\)、\(k\)、\(A+B\) 或未知节点头。

## 7. 已付范围与保留条件

新增的是整个 (3) 条件商的真实二次关系和 \(Z\) 单位，
以及供继续同点节点使用的完整 (11)(12)。
\(h=0\)、\(k=0\)、\(A+B=0\) 仍保留。
没有排除这个二次条件商，也没有把 \(S\)、\(\alpha+\beta\)
或任何一般交叉边支付为单位。

全部四点原节点、零点 \(N(w)\)、其它物理多项式和原 rank 条件继续保留。
整个唯一 2+2 图、四邻余图和普通 ISP 均未完成。
本篇没有数学程序、数值试根、旧成功来源复验或冻结目标重跑。
