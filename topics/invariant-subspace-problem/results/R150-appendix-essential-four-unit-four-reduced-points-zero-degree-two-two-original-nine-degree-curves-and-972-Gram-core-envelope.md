# R150：degree2 的两条原九次式无公共曲线及归一 Gram 核心长度 972

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

本文用一条新的真 $H$ 节点差和一条完整原活动三次差，证明当前两参数剩余图已被一个长度至多 $81$ 的参数 Artin 包络控制；连同两条平方关系和真实三次尺度，归一化 Gram 核心长度至多 $972$。证明给出完整的手工模 $11$ 带余除法以及准确保头理由。没有运行任何数学程序，没有计算或分解新的结果式，也没有宣布整个剩余图为空。

## 1. 两个准确原分子

采用 [原 H 九次曲线](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-original-H-degree-nine-parameter-curve.md) 的原记号：

$$
\Omega=x+\nu+1,\quad v=\nu-2,\quad A=2x+\nu+2,
$$

$$
B=(\nu+2)[2(\nu+2)x+(\nu-2)^2],
$$

$$
V=(\nu+4)x+(\nu+2)^2,\quad D=\nu B-AxV,
$$

$$
\mathfrak M=3\nu B+4\nu Ax-2Ax\Omega(\nu+2),
$$

$$
\mathfrak X=\nu(\nu-2)+2x(\Omega+\nu),
$$

$$
\mathfrak C=\nu^2(\nu-2)+\nu(2\nu+1)x-2x\Omega.
\tag{1}
$$

所有新写出的分母仍按既刊原等式支付，特别

$$
\alpha=\frac{\nu B}{4D},\quad
M=\frac{\mathfrak M}{4D},\quad
\delta X=\frac{B\mathfrak X}{4D},\quad
\chi=\pi/n=A/B.
\tag{2}
$$

第一条完整原分子为

$$
\begin{aligned}
\mathcal H_9={}&
\mathfrak M^2-(5\nu B+4D)\mathfrak M+15\nu BD+8\nu AxD\\
&+\nu Av^2D+\nu Axv\mathfrak M+AB\mathfrak X\mathfrak C\\
={}&16D^2\,\frac{N_B(G_A)-N_B(G_B)}a .
\end{aligned}
\tag{3}
$$

第二条必须保留真正的邻点三次差。其原式是

$$
\begin{aligned}
F_A=\frac{\mathcal C_A-\mathcal C_B}{a}
={}&-3M^2+3M+\frac\alpha4-1\\
&+\frac{3\pi\nu}{2}X^2+
\frac{\pi T^2(\nu+4)}{8\alpha}.
\end{aligned}
\tag{4}
$$

原零点尺度 $\gamma^3$ 在差式中准确相消，但在另一条三次和式中仍保留。利用
$\delta T=\alpha v$、
$\pi X^2=AB\mathfrak X^2/(16D^2)$，
逐项乘回得到

$$
\boxed{
\begin{aligned}
\mathcal C_9={}&
-6\mathfrak M^2+24D\mathfrak M+2\nu BD-32D^2\\
&+3\nu AB\mathfrak X^2+\nu Av^2(\nu+4)D\\
={}&32D^2F_A.
\end{aligned}}
\tag{5}
$$

每项来源就是 (4) 的同序对应项。故两式 (3)、(5) 皆为真正原条件的已付单位倍数，既没有另造自由 Gram 偏导，也没有删除原 $\gamma^3$ 条件。

两式总次数均为九。$\mathcal H_9$ 的最高齐次部分已经精确给出。$\mathcal C_9$ 在 $\nu^9$ 处的系数为 $4$：例如置 $x=0$，普通式直接给

$$
\mathcal H_9(\nu,0)=
\nu^2(\nu+2)^2(\nu-2)^5,
$$

$$
\mathcal C_9(\nu,0)=
4\nu^2(\nu+2)^2(\nu-2)^5.
\tag{6}
$$

## 2. 固定专门化后的完整小多项式

只为纸面证明两式没有公共曲线，采用固定的 $\nu=1$ 专门化再对整数系数模 $11$。这是对显示多项式的手工证明，不是一次执行记录。

专门化前的紧凑分子全部为

$$
A=2x+3,\quad B=18x+3,
$$

$$
D=-10x^3-33x^2-9x+3,\quad
\mathfrak M=-12x^3-34x^2+30x+9,
$$

$$
\mathfrak X=2x^2+6x-1,\quad
\mathfrak C=-2x^2-x-1.
\tag{7}
$$

代入 (3)、(5)，逐项乘法在 $\mathbb F_{11}[x]$ 给

$$
\bar H=4x^6+6x^5+8x^4+6x^3+9x^2+7x+2,
$$

$$
\bar C=7x^6+9x^5+6x^4+5x^3+5x+8.
\tag{8}
$$

两式的实际 $x^6$ 头在专门化前为

$$
[x^6]\mathcal H_9=-32(\nu+2)(\nu+4),
$$

$$
[x^6]\mathcal C_9=
16(\nu-2)(3\nu^2+16\nu+28).
\tag{9}
$$

在 $\nu=1$，它们分别是 $-480,-752$，模 $11$ 恰为 $4,7$。所以两式的准确 $x$ 次数六在这次专门化及模约化中全部保持，不存在把下降首项默认为单位的步骤。

## 3. 全部手工带余除法

在 $\mathbb F_{11}[x]$ 中令

$$
h=3\bar H,\quad f=8\bar C,
$$

$$
g=h-f=x^5+9x^4+5x^2+3x+8,
$$

$$
r=x^4+10x^3+5x^2+7x,\qquad
s=x^3+5x^2+2x+6,\qquad l=2x+3.
$$

完整普通身份是

$$
h=(x+9)g+9r,
$$

$$
g=(x+10)r+5s,
$$

$$
r=(x+5)s+l,
$$

$$
s=(6x^2+10x+8)l+4.
\tag{10}
$$

逐式回代得到 $4\in(h,f)$，乘以 $3=4^{-1}$ 即为普通的双原 Bézout 返回。因此

$$
\gcd(\bar H,\bar C)=1.
\tag{11}
$$

(10) 保留全部商和余数，而不是只报告一个 gcd 值。

## 4. 从保头专门化到完整二元互素

假如 $\mathcal H_9,\mathcal C_9$ 在 $\mathbb Q(\nu)[x]$ 有正 $x$ 次数的公共因子，则由 Gauss 引理可取其在 $\mathbb Z[\nu,x]$ 中的 primitive 因子。由于 $\mathcal H_9$ 的 $x$ 头在 $\nu=1$ 后是 $11$ 单位，其任一因子的 $x$ 头在同一专门化、模约化中也不能消失。这个正次数因子便会给 (8) 的非恒定公共因子，与 (10) 矛盾。

所以两式没有正 $x$ 次数的二元公共因子。还须排除纯 $\nu$ 因子，不能只据 generic 结论略掉整条垂线。

若 $\mathcal H_9$ 有纯 $\nu$ 因子，它必须整除 (9) 的首项，故只可能含 $\nu+2$ 或 $\nu+4$。而从原完整 (3) 直接得到

$$
\mathcal H_9(-2,x)=128x^4(2-x)\ne0,
$$

$$
\mathcal H_9(-4,0)=64(-6)^5\ne0.
\tag{12}
$$

两种垂线均不是它的因子。于是

$$
\boxed{\gcd_{\mathbb Q[\nu,x]}(\mathcal H_9,\mathcal C_9)=1.}
\tag{13}
$$

这是准确的特征零二元互素结论；没有把某个模剩余点空性直接提升成整个原图排空。它也不声称二元理想本身等于单位理想。

## 5. 全重数参数 Artin 包络

将两式按总次数九在 $\mathbb P^2$ 中齐次化。它们没有共同 projective 曲线：否则其 dehomogenization 会给 (13) 的公共曲线；唯一可能完全处于无穷远的曲线是无穷远直线，但两个真实九次最高部分非零，因此该直线不是任一齐次多项式的因子。

所以这两个齐次九次式形成一个零维完全交集。其 Hilbert series 为

$$
\frac{(1-t^9)^2}{(1-t)^3},
$$

其完整方案长度为 $9\cdot9=81$。取仿射图、再局部化所有原已付参数单位、最后施加其它真原条件，长度均不会增加。因此

$$
\boxed{
\operatorname{length}(\text{原纯 }(\nu,x)\text{ 参数包络})\le81.
}
\tag{14}
$$

这里保留全部交点重数。没有根据几何点数冒称方案长度，也没有要求两个九次曲线不可约或光滑。

在这个已有限的参数 Artin 环里，原有理恢复的分母继续以其准确像局部化。再加入

$$
\delta^2=n,\qquad a^2=\alpha,\qquad \gamma^3=G
$$

构成至多 $2\cdot2\cdot3=12$ 倍的有限环境；其任意局部化、原商或原 rank 开图都不增加长度。故完整归一化 Gram 核心满足

$$
\boxed{\operatorname{length}\le81\cdot12=972.}
\tag{15}
$$

(15) 包含原 $\gamma$ 尺度和两个符号，但不包括物理支持位置、未归一的边尺度 $s$ 或矩阵轨道。不能把它当成整个原临界分支的点数或 ISP 完成结论。

## 6. 一个确定、尚未展开的新原投影接口

上述证明也明确付出一个非零的纯 $\nu$ 必要多项式，而无需现在展开其系数。

固定 $12\times12$ 矩阵 $S(\nu)$：列依次为

$$
\mathcal H_9,x\mathcal H_9,\ldots,x^5\mathcal H_9,\quad
\mathcal C_9,x\mathcal C_9,\ldots,x^5\mathcal C_9,
$$

各列取 $x^0,\ldots,x^{11}$ 的完整系数。令

$$
R(\nu)=\det S(\nu).
$$

(8)–(11) 证明 $R(1)$ 模 $11$ 非零，故 $R$ 在 $\mathbb Q[\nu]$ 中确实非零。普遍伴随身份

$$
S\,\operatorname{adj}(S)e_0=R e_0
$$

给出

$$
R=A_H(\nu,x)\mathcal H_9+A_C(\nu,x)\mathcal C_9,
\qquad \deg_x A_H,\deg_x A_C\le5.
\tag{16}
$$

这只是一个固定的普遍原来源定义，没有执行该行列式、计算其实际次数或分解其因子。

总次数九给第 $j$ 个平移列第 $i$ 行的 $\nu$ 次数上界 $9+j-i$。每个 determinant 项因此至多

$$
12\cdot9+2(0+1+\cdots+5)-(0+1+\cdots+11)=72.
$$

所以

$$
\deg_\nu R\le72.
\tag{17}
$$

这里是严格上界，不称实际次数为 $72$。

任何后续首次计算若采用 (16)，都必须保留真实参数、全部 $\nu$ 因子重数、每一完整常数域里的首一 $x^6$ 全根、实际旧单位像和原 ordinary 标签。未知的 $x$ 支持 norm 不能直接当新 $\nu$ 单位。本文没有启动该计算，也没有恢复任何既冻执行目标。

三个其它真 $H$ 值、另外两个纯三次、$\gamma^3=G$、完整十一 $H$ 与十六最高系数及全部物理约束仍然施加。当前结论是严格有限包络，尚不是排空。
