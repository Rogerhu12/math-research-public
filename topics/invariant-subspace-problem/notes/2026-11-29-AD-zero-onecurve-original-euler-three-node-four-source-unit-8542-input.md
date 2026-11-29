# 新整 AD0 单曲线：原 Euler 与三节点的四来源普通单位返回（首次输入）

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-29（Asia/Taipei）。

**状态：输入已冻结，数学执行次数为零。** 这是新证明的整个 AD 零面单参数来源上的首次原有限目标，不续算任何旧三变量、特殊权或冻结消元。内层资源界为 120 秒 / 1 GiB，外层由 root 固定为 135 秒。只按下列固定四源顺序作一次返回；实现失败、资源边界或非单位余式都须如实保留，不提高预算或改顺序重放。

源码：2026-11-29-AD-zero-onecurve-original-euler-three-node-four-source-unit-8542.py。

不运行 preflight、pilot、随机筛查或旧证明重验。源码依赖已存在的 Python-FLINT；无网络、安装、外部数据或动态源码加载。只打印小 JSON 回执，完整输出上限 64,000 字节；不生成矩阵缓存或编码参数片。

## 1. 真正的新原输入

来源为[整 AD 零面的漂移单位与单参数恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-drift-unit-and-single-parameter-source.md)。

原图是 essential-four、四约化单位活动点、一个零点，零点恰邻 $A,B,C$，$m\ne0$、$U_D=0$、$G_{AD}=0$。所有此前物理、支撑和原梯度条件仍同时保留。

该新纯证明已经从原 $P_D$、全四 mean、$H_A,\mathcal C_A$ 及完整 $v_A=1$ 面排除，普通恢复整个原商为

$$
\eta=u^2=\frac{z(z^2-2)}{z+2}.
$$

记

$$
A=z^2-2,\quad L=z^2+z-4,\quad
U=z(z-1)(z+1)(z-2)(z+2)AL.
\tag{1}
$$

$U$ 的每个因子都已由该纯证明在整个原商支付为单位；不是本次计算新增的饱和条件。$u$ 也已付为单位，且
$u^{-1}=u/\eta$ 是同一二次环境内的准确式。

原权为

$$
a=-\frac{z(z-1)^2(z+2)}{2AL},\qquad
d=\frac{(z-2)(z+1)}{2A},
$$

$$
b=\frac{(z-1)(z+2)}{2L}
+\frac{(z^2-3)(z+2)}{2AL}u,\qquad
c=\frac{(z-1)(z+2)}{2L}
-\frac{(z^2-3)(z+2)}{2AL}u.
\tag{2}
$$

## 2. 完整原 Gram，只除旧尺度 e

为使 $u\mapsto-u$ 恰为交换 $B,C$，将原 $G,U_i,m$ 同时除以旧单位 $e=G_{BC}$。这是真实齐次尺度变换，不是相似或有限头压缩。

以下 $\bar G=G/e$ 的全部十六项保留：

$$
\bar G=
\begin{pmatrix}
0&X&Y&0\\
X&0&1&D_+\\
Y&1&0&D_-\\
0&D_+&D_-&0
\end{pmatrix},
\tag{3}
$$

$$
X=X_0-X_1u,\qquad Y=X_0+X_1u,
$$

$$
X_0=\frac{z^4-z^3-3z^2+z+4}{2z(z-1)A},\qquad
X_1=\frac{z^2-3}{2(z-1)A},
$$

$$
D_\pm=\frac1{2A}\pm\frac{u}{2\eta}.
\tag{4}
$$

这正是原单参数恢复的 $x/e,y/e,1/e,t/e$。所有有理分母只含 (1) 的已付因子。源码没有通用二次环境求逆：仅作
$\mathbb Q(z)\oplus u\mathbb Q(z)$ 的加法、乘法及 $u^2=\eta$ 替换，禁止反演任何一般 $f(z)+ug(z)$。

## 3. 四条原来源与固定顺序

用原矩 $\beta(r)=r(r-\tfrac12)$、$\gamma(r)=r(r-\tfrac12)(r-1)$。

第一源是同一原 Euler：

$$
\begin{aligned}
\Phi={}&\gamma(a)
[\gamma(b)X^3+3\beta(b)cX^2Y+3b\beta(c)XY^2+\gamma(c)Y^3]\\
&+3\beta(a)
[\gamma(b)cX^2+2\beta(b)\beta(c)XY+b\gamma(c)Y^2]\\
&+3a[\gamma(b)\beta(c)X+\beta(b)\gamma(c)Y]
+\gamma(b)\gamma(c).
\end{aligned}
\tag{5}
$$

它是原 $\Lambda(E_{ABC}^3)/e^3$。其普通来源是此前原 D 三条节点与原六次 Euler 的完整返回，不另取自由矩或删交叉项。

另外三源全部使用同一个完整 (3)。令

$$
\mathsf D=\bar G\operatorname{diag}(a,b,c,d),\quad
d_{\rm vec}=\mathsf D1,\quad F=\tau d_{\rm vec}/2,
$$

$$
P(W)=\frac12[\tau W^3-3(\tau W)(\tau W^2)+2(\tau W)^3],
$$

$$
N(W)=\frac12\tau((d_{\rm vec}-F1)W^2)
-(\tau W)\tau(d_{\rm vec}W)+F(\tau W)^2
+\frac14\tau(W\mathsf DW).
\tag{6}
$$

对每个真实列 $\bar G_i$，置 $P_i=P(\bar G_i)$、$N_i=N(\bar G_i)$。源码直接按 (6) 计算全部四列；不以任意转置、压缩逆或简化后的猜测替代。

同尺度下，原节点仍为
$H_i=N_i+mU_i^2$、
$\mathcal C_i=P_i+U_i^3$。记

$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i,
$$

$$
\mathcal F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i
=N_i^3+m^3P_i^2.
\tag{7}
$$

原零点矩普通给

$$
\tau P+4m^3=\tau\mathcal C-2\mathcal C_w-3mE_w.
\tag{8}
$$

因此下式是明确的原多标签普通组合：

$$
\boxed{
\Psi_i=4N_i^3-(\tau P)P_i^2
=4\mathcal F_i
-P_i^2(\tau\mathcal C-2\mathcal C_w-3mE_w).
}
\tag{9}
$$

本次固定使用以下顺序，绝不换目标：

$$
\boxed{\Phi,\quad \Psi_A,\quad
\Psi_B+\Psi_C,\quad (\Psi_B-\Psi_C)/u.}
\tag{10}
$$

$u\mapsto-u$ 交换 $B,C$ 并保持整个原 (3)，所以 (10) 四个源都属于 $\mathbb Q(z)$。源码在完整二次环境中先形成原表达式，再检查其相应奇/偶系数确为零；不先删除奇项。最后一源的 $u^{-1}$ 已在 §1 由原 $u$、$\eta$ 单位支付。

## 4. 普通回乘和所有分母

每个 $f_i$ 写成实际约简的 $n_i(z)/d_i(z)$。源码只用精确多项式 gcd/整除剥离 $d_i$ 中的 $U$ 因子，并乘回验证每次整除；若还剩非单位因子，立即返回 INCONCLUSIVE_UNPAID_DENOMINATOR，不得把该面丢掉。

对固定四个 $n_i$，一次完整有理 Euclidean 过程返回

$$
g=\sum_{i=0}^3 h_i n_i.
\tag{11}
$$

源码对全部四项精确乘回 (11)，不只检查 gcd 的次数。然后只尝试由已付 $U$ 支付 $g$：

- $g=0$：四源本身全零，准确未闭。
- $g$ 有不整除 $U$ 的因子：返回该完整余因子，准确未闭；不取新开图。
- $g$ 仅含 $U$ 的因子：取 $N=\deg g$，计算并验证 $U^N/g$ 是真正多项式。

第三种情形的最终字面返回为

$$
\boxed{
U^N
=\sum_{i=0}^3
\left(\frac{U^N}{g}\,h_i d_i\right)f_i.
}
\tag{12}
$$

源码再次在同一个有理函数环境中，把右边四个**原** $f_i$ 全部乘回为 $U^N$。把 (7)–(10) 代回，就是完整原节点、多矩与 Euler 的普通标签返回；再除以已付单位 $U^N$ 得 $1$。

源码不反演 $g$、$\Phi$、任一 $P_i,N_i$ 或新首项。它不检查旧三变量关系作为另一个验收门，而是把已成单曲线来源作为本次真正新输入，直接形成 (5)–(10)。

## 5. 执行边界与可能结论

唯一数学执行由 root 登记后启动。此输入自身不声明 ORDINARY_PAID_UNIT_RETURN，也不预期 gcd 必为常数。

若 (12) 实际成功，它与整单曲线纯恢复一起排空整个原 AD 零面，包括所有参数厚度和所有未假定非零的余因子。若失败或返回非单位多项式，只登记真正返回的完整源与余式，后续须换新的原来源；不拆原 gcd 或省略前源重跑。

任何结论仅适用于上述 R150 原分支，不能据此外推整个 R150 或普通不变子空间问题完成。

