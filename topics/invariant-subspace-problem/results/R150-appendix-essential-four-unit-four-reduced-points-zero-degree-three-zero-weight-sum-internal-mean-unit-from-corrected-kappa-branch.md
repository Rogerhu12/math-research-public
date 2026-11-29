# R150：更正后的 kappa 零 mean 排除零内部均值，并支付整个 n=0 的 f

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。完整纯证明；数学程序执行0。

**结论。** 在原三邻、$m\ne0$、活动 $K_4$ 的整个零活动三角权和 $n=1-d=0$ 原商中，内部均值 $f$ 是单位。先用更正后的真实第二mean普通排空 $\kappa=0,f=0$；再用既有原关系 $\kappa(2f+\mu)=0$ 把结论回填整个 $n=0$ 原商。这个新付款不使用错误旧Phi，也不重复此前仅在 $\mu=0$ 条件图中的 $f=0$ 排除。

## 1. 精确原范围及已经成立的来源

依赖：

- [零D均值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-face-is-empty.md)，给 $n=0$ 上 $\mu$ 单位；
- [零D中心二次值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-quadratic-moment-face-is-empty.md)，给同图 $Q$ 单位；
- [全原Delta恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)，给原来源 $\kappa(2f+\mu)$；
- [kappa零支及c=1整面](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-full-means-and-half-D-quadratic-face-exclusion.md)；
- [完整mean漏项更正](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-kappa-zero-mean-quadratic-term-correction.md)及[更正后双参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)。

后三项对第二mean的 $+2bh^2$ 已完整更正；原第一mean、零mean组合、$M$单位以及 $c=1$ 的排除不变。本证明只用更正后的原式。

规范 $\mu=1$ 时写 $\lambda=2f$、$\kappa=\sum T_i-2$；回到未规范尺度，本文的 $\lambda$ 表示 $2f/\mu$，$\kappa$ 表示 $(\sum T_i-2\mu)/\mu$。因为 $\mu$ 已付，规范和回填都是原单位变换。

在整个 $n=0$ 原商中，准确有

$$
\kappa(\lambda+1)\in I_{\rm original}.
\tag{1}
$$

此时不能分别称两个因子为单位。

## 2. 只在 kappa=0 上的既有完整恢复

先加入 $\kappa=0$。这里 $M=\lambda+1$、$c=2Q$、$c-1$、$W,\omega$ 已由此前完整原证明付为单位。定义

$$
r=\frac{\lambda}{M},\qquad t=\frac{ch}{M},\qquad s=1-r=\frac1M,
$$

$$
R=-r^2-4t,\qquad A=(r+t)(r^2+t),
$$

$$
H=4A-Rs^2,\qquad G=3A-Rs^2.
\tag{2}
$$

$H,G$ 是此处形状多项式，不是原节点或原Gram。此前的准确原恢复给

$$
c=\frac{4G}{3H},\qquad
1-c=\frac{Rs^2}{3H},\qquad
W=\omega(1-R/3).
\tag{3}
$$

因此

$$
s,\ R,\ H,\ G,\ 3-R
\tag{4}
$$

在当前 $\kappa=0$ 原商中全为单位。尚未倒置 $r$ 或 $t$。

设

$$
J=-3r^3+2r^2-3r-6r^2t-10t-6t^2.
$$

更正后的真实第二mean满足

$$
\boxed{\Psi=3H(R-r-2)+s(RJ-18t^2)
       =6Hs\,\mathscr E_2.}
\tag{5}
$$

$\mathscr E_2$ 是完整四点 $\tau G_i^2-2\mathsf Dd-2d_i^2+4Fd_i$ 的真实 $e$ 坐标。(5)中的全部误差按既刊 $R_0$、第一mean恢复和已付单位回填；没有以错误 $\Phi_{\rm old}$ 代替原来源。

## 3. r=0 的全部厚度由一个普通多项式身份排除

仅作多项式在 $r=0$ 的形式评价。由(2)直接有

$$
s(0,t)=1,\quad R(0,t)=-4t,\quad
H(0,t)=4t(t+1),\quad G(0,t)=t(3t+4).
$$

把这些定义代入(5)，有限乘法给

$$
\begin{aligned}
\Psi(0,t)
 &=12t(t+1)(-4t-2)-4t(-10t-6t^2)-18t^2\\
 &=-24t^3-50t^2-24t\\
 &=-2t(3t+4)(4t+3)\\
 &=-2G(0,t)\,[3-R(0,t)].
\end{aligned}
\tag{6}
$$

关键是最后一式，而不是挑出 $t$ 的某个根。定义整个普通多项式

$$
Q_r(r,t)=\frac{\Psi(r,t)+2G(r,t)(3-R(r,t))}{r}
\in\mathbf Q[r,t].
\tag{7}
$$

分子在 $r=0$ 的全部系数由(6)为零，所以(7)是**多项式精确整除定义**，不要求 $r$ 可逆。等价地，把分子写成 $\sum_{j\ge1}q_j(t)r^j$，就定义 $Q_r=\sum_{j\ge1}q_j(t)r^{j-1}$；没有数学程序或有理函数点集除法。

完整普通身份为

$$
\boxed{rQ_r-\Psi=2G(3-R).}
\tag{8}
$$

右端是(4)中已付的旧单位。以(5)回到同一原mean，

$$
\boxed{
1=\frac{rQ_r}{2G(3-R)}
 -\frac{3Hs}{G(3-R)}\,\mathscr E_2
}
\quad\text{于准确恢复后的原参数环。}
\tag{9}
$$

所有显示分母都先于 $r$ 的付款而成立。回到未取恢复商的环，补回 $R_0$、第一mean和原坐标定义的有限差商，即为完整原普通证书。

所以 $r=0$ 的整个 $\kappa=0$ 原闭面为空，包含其nil厚度；$r$ 在该分量为单位。由 $\lambda=r/s$，得到 $\lambda$、从而规范下的 $f$ 为单位。这个步骤没有反演 $t$、$3t+4$ 或 $4t+3$ 后漏掉它们的零面；它们只在(6)中作为完整旧单位乘积出现。

## 4. 从 kappa=0 运输到整个 n=0 原商

这里必须保持普通理想层次，不能仅按两个集合分支拼接。第3节及已付条件单位的有限普通证书给出

$$
1=A\kappa+B\lambda+\sum_j C_j I_j,
\tag{10}
$$

其中 $I_j$ 为原来源。若第3节的呈示用了只在 $\kappa=0$ 上已付的单位，把它们各自的既有普通逆证书代入，再清掉原已付分母，就得到(10)；没有将那些条件单位直接宣称在一般 $\kappa$ 上成立。

由(1)逐字有

$$
A\kappa=A\kappa(\lambda+1)-A\kappa\lambda.
$$

代入(10)给

$$
\boxed{
1=\lambda(B-A\kappa)
  +A\kappa(\lambda+1)+\sum_j C_j I_j.
}
\tag{11}
$$

后两项属于同一个完整原理想。因此 $\lambda$ 在整个 $n=0$ 原商中为单位。撤销 $\mu=1$ 规范，由原 $\mu$ 单位及 $\lambda=2f/\mu$，最终

$$
\boxed{f\in(\mathcal O/I_{\rm original})^\times
       \qquad\text{于整个 }n=0\text{ 原图。}}
\tag{12}
$$

(11)保留全部厚度，也没有把 $\kappa$ 或 $\lambda+1$ 分别反演。

## 5. 新增范围与继续的原条件

旧零内部均值结果处理的是 $n=\mu=f=0$，之后整个 $n=\mu=0$ 已排空。本篇的新输入是 $\mu$ 已付后的 $\kappa=0,f=0$ 原图与准确更正后的(5)，再用(11)扩大到整个 $n=0$。这不是重做那个旧条件面。

本篇只支付 $f$，没有排除 $\kappa=0$ 的其余点，也没有排除另一 $\lambda=-1$ 分支。原全四点 $N/P$、同一个 $m$、三个原矩和零点二次条件仍需继续；本付款不能代替原十四来源的完整返回。普通复可分无限维 Hilbert ISP 仍未完成。
