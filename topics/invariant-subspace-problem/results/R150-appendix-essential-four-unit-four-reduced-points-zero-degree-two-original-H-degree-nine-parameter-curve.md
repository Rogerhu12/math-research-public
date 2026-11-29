# R150：degree2 两参数剩余图的一条真正原 H 九次曲线

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

本文从两个实际活动节点的原 $H$ 值之差得到一个非零、准确总次数为九的纯参数必要式。它与该原差式只差已付单位倍数。没有执行点检、结果式、gcd 或其它数学程序；没有声称九次曲线实际有解或已被排空。

## 1. 已成原参数环

保留 [完整两参数四 mean 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-three-mean-factors-and-two-parameter-four-original-cubics.md) 的原范围与全部单位像。令

$$
\Omega=x+\nu+1,\quad v=\nu-2,\quad
A=2x+\nu+2,
$$

$$
B_0=2(\nu+2)x+(\nu-2)^2,\qquad
B=(\nu+2)B_0,
$$

$$
V=(\nu+4)x+(\nu+2)^2,\qquad
D=\nu B-AxV.
\tag{1}
$$

本节的 $B,D$ 是纯参数多项式，不是节点或物理差极式。原恢复包括

$$
\chi=\frac AB,\quad
n=\frac B{B+4A},\quad
\pi=\frac A{B+4A},\quad
\alpha=\frac{\nu B}{4D},
$$

$$
r=\frac{2Ax\Omega}{\nu B},\quad
Z=\frac{\nu(B+4A)x}{2D},\quad
\pi Z=\frac{\nu Ax}{2D}.
\tag{2}
$$

这些分母均已经由原等式支付。例如

$$
B=\frac A\chi,\qquad B+4A=\frac Bn,\qquad
D=\frac{\nu B}{4\alpha}.
\tag{3}
$$

本文只使用这些准确来源；不从一般位置假定分母非零。

## 2. 三个紧凑分子及完整恢复

定义

$$
\mathfrak M=3\nu B+4\nu Ax-2Ax\Omega(\nu+2),
$$

$$
\mathfrak X=\nu(\nu-2)+2x(\Omega+\nu),
$$

$$
\mathfrak C=\nu^2(\nu-2)+\nu(2\nu+1)x-2x\Omega.
\tag{4}
$$

已刊原 $M,X,\mathscr L,T$ 恢复立即给出

$$
M=\frac{\mathfrak M}{4D},\qquad
\bar T:=\delta T=\frac{\nu Bv}{4D},
$$

$$
\bar L:=\delta\mathscr L=\frac{Bx\Omega}{2D},\qquad
\bar X:=\delta X=\frac{B\mathfrak X}{4D},\qquad
nZ=\frac{\nu Bx}{2D}.
\tag{5}
$$

特别

$$
-\bar L+2\bar T+\frac52 nZ+
\frac{\bar T^2}{\alpha}+\frac{nZ\bar T}{\alpha}
=\frac{B\mathfrak C}{4D}.
\tag{6}
$$

这是直接普通乘法恒等式：右端的 $\mathfrak C$ 也等于

$$
-2x\Omega+\nu[v^2+2v+5x+2xv].
$$

因而 (6) 没有省略任何 $T^2$ 或 $ZT$ 项。

## 3. 真正的原 H 差式

在 [四个真 H 节点值与全部十五节点偏导](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-four-true-H-node-values-and-all-fifteen-node-derivatives.md) 中，

$$
H_{AB}^{-}=\frac{N_B(G_A)-N_B(G_B)}a
$$

是完整原二次式在两个真实 Gram 行的差。它的普通形式为

$$
\begin{aligned}
H_{AB}^{-}={}&M^2-(5\alpha+1)M+15\alpha/4+\pi Z
+\frac{\chi\bar T^2}{4\alpha}
+\frac{\pi Z\bar T M}{2\alpha}\\
&+\chi\bar X\left[
-\bar L+2\bar T+\frac52nZ+
\frac{\bar T^2}{\alpha}+\frac{nZ\bar T}{\alpha}
\right].
\end{aligned}
\tag{7}
$$

式 (7) 先由完整 $\mathcal N$ 二次极化得到，然后才代入原 mean 图；未把一个任意参数偏导作为原梯度。

由 (2)、(5)、(6) 可逐项乘回

$$
\boxed{
\begin{aligned}
\mathcal H_9={}&
\mathfrak M^2-(5\nu B+4D)\mathfrak M+15\nu BD+8\nu AxD\\
&+\nu Av^2D+\nu Axv\mathfrak M
+AB\,\mathfrak X\,\mathfrak C\\
={}&16D^2H_{AB}^{-}.
\end{aligned}}
\tag{8}
$$

各项的来源依次是 (7) 中的
$M^2$、$-(5\alpha+1)M$、$15\alpha/4$、$\pi Z$、
$\chi\bar T^2/(4\alpha)$、
$\pi Z\bar TM/(2\alpha)$ 和最后完整括号。
例如 $\chi\bar X=A\mathfrak X/(4D)$，与 (6) 相乘正好给 (8) 的末项。

因此，在相同的原 mean 参数图上有普通理想等式

$$
(\mathcal H_9)=(H_{AB}^{-}),
\tag{9}
$$

因为 $16D^2$ 已是原单位。这里没有只保零点集而丢掉重数。

每个 $N_B(G_i)$ 又有准确的物理原来源

$$
N_B(G_i)=\frac{\gamma_i^2}{s^3}\,
\mathcal H_{\rm phys}(z_i),
\qquad u_i=\gamma_i v_{\rm hom}(z_i),
$$

其中 $\mathcal H_{\rm phys}$ 是原十一条 $H$ 的 binary decic。全部 $\gamma_i,s$ 为同一原图的实际单位，含无穷点时使用 homogeneous 评价。因此 $\mathcal H_9$ 具有完整原 $H$ 系数乘子，并可经既刊 mean 误差标签运输回参数化前的原图。

## 4. 不经点检的准确次数与非零性

总次数方面，

$$
\deg A=1,\quad \deg B=3,\quad \deg D\le4,\quad
\deg\mathfrak M\le4,\quad
\deg\mathfrak X=2,\quad\deg\mathfrak C=3.
$$

(8) 除最后一项外，总次数均不超过八。末项的最高齐次部分分别为

$$
A_1=\nu+2x,\quad B_3=\nu^2(\nu+2x),
$$

$$
\mathfrak X_2=\nu^2+4\nu x+2x^2,\quad
\mathfrak C_3=\nu^2(\nu+2x).
$$

于是

$$
\boxed{
[\mathcal H_9]_9=
\nu^4(\nu+2x)^3(\nu^2+4\nu x+2x^2)\ne0.
}
\tag{10}
$$

故 $\mathcal H_9$ 确实是一个非零的九次普通多项式。这个结论直接来自显示式的最高齐次部分，不是数学程序的实际记录，也不需要另作数值见证。

## 5. 准确范围

当前完整原 degree2 分支的 $(\nu,x)$ 必落在

$$
\mathcal H_9(\nu,x)=0
\tag{11}
$$

及已付单位开图中。这给出一个确定的、次数为九的必要平面曲线。其某些不可约因子可能只属于禁分母，或被其余原条件排除；本文没有对它因式分解或作此类删除，也没有断言该曲线非空。

在保留 $\delta^2=n$、$a^2=\alpha$、$\gamma^3=G$ 的归一化 Gram 坐标核心中，所有其它坐标都由同一原有理恢复给出，因而该核心的维数至多一。这里只是有限环境及其局部化、取商的维数上界；不将它算作全部物理位置、原边尺度 $s$ 或矩阵轨道的维数。

三个其它真 $H$ 节点组合、全部四原三次、完整十一 $H$ 和十六最高系数、原五列 rank 及物理二次除子例外继续保留。特别不能从 (11) 任择参数点后补造物理五点。

本文未执行任何数学计算，也未重启此前冻结目标。新的九次输入来自实际 $H$ 节点条件，原四 mean 仅用于既有双向参数运输。

## 6. 两个真实首一头及固定参数核心长度

(10) 已给出更精确的第一个头：

$$
\deg_\nu\mathcal H_9=9,\qquad [\nu^9]\mathcal H_9=1.
\tag{12}
$$

因此 $\mathcal H_9$ 本身在 $\mathbb Q[x][\nu]$ 中首一。第二个方向的次数需要直接看 (8)，不能从总次数猜测。令 $k=\nu+2$；下列是各式准确的最高 $x$ 系数：

$$
[x^3]\mathfrak M=-4k,\quad
[x^3]D=-2(k+2),\quad
[x]A=2,\quad [x]B=2k^2,
$$

$$
[x^2]\mathfrak X=2,\qquad [x^2]\mathfrak C=-2.
$$

在 (8) 中，只有 $\mathfrak M^2$、$-4D\mathfrak M$ 和
$AB\mathfrak X\mathfrak C$ 能贡献 $x^6$；其它项的 $x$ 次数至多五。所以

$$
[x^6]\mathcal H_9
=16k^2-32k(k+2)-16k^2
=-32(\nu+2)(\nu+4).
\tag{13}
$$

$\nu+2$ 的原单位来源是
$\mathscr K=-\alpha r(\nu+2)$。另一个因子由已刊的
[外围三次和头单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-peripheral-cubic-sum-head-unit.md)
支付：

$$
\mathscr S_6=\delta T+6\alpha=\alpha(\nu+4).
$$

故

$$
\boxed{
q_x=-\frac{\mathcal H_9}{32(\nu+2)(\nu+4)}
}
\tag{14}
$$

是同一原图的真实首一 $x$ 六次式，其完整原倍数为

$$
q_x=-\frac{D^2}{2(\nu+2)(\nu+4)}
\,\frac{N_B(G_A)-N_B(G_B)}a.
\tag{15}
$$

没有支付任何新的未知头或支持 norm。

在系数环
$\mathbb Q[\nu,((\nu+2)(\nu+4))^{-1}]$
上，先构造的 $q_x$ 商确为自由六元环境，基为
$1,x,\ldots,x^5$。原图还必须局部化其它已付单位的实际像，并施加其余原条件。这里不声称这个局部化后的整个参数族仍在裸 $\nu$ 基环上自由或有限；特别不能把 $D$ 或其它 $x$ 依赖的像之 norm 当成新的 $\nu$ 单位。

但是，固定任一合法的复数 $\nu_0$ 后，环境成为维数六的 Artin 代数。它的任意局部化及取商不会增加长度；在其中再保留

$$
\delta^2=n,\qquad a^2=\alpha,\qquad \gamma^3=G
$$

及其全部旧单位像，长度至多乘以 $2\cdot2\cdot3$。由完整有理重建，所有其它归一化 Gram 坐标都属于这个环境。因此有准确的纤维上界

$$
\boxed{
\operatorname{length}(\text{固定 }\nu_0\text{ 的归一化 Gram 核心})
\le 72.
}
\tag{16}
$$

该界保留重数；不要求六次式可分，也不声称实际核心达到此长度。物理支持位置、原尺度 $s$ 和矩阵轨道仍不在此计数中。

同样地，固定 $x$ 时 (12) 给九维首一环境，在同样保留三条尺度关系后得到宽界 $108$。这些只是新的原 $H$ 所强制的有限环境与纤维界，不是任一旧执行尾的继续计算。
