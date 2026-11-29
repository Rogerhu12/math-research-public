# R267 附录：保全部内部 carry 的混合头尾截断与线性对数逆费用

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对同一个原 Haar 行 $F$，把最初若干位保留为完整有限头，余位取纯创建矩阵；两部分作用在不交的物理位上。由此给出真实算子范数误差和幂零次数。固定局部圆周 $|z|=1/4$ 上，全空间函数演算费用由整头的 $4^{2^q}$ 降为 $4^{q+O(q^{1/4})}$。这适用于任意同源向量，因而可改善已刊小 $\delta$ 根列定理的移动费用；没有把纯尾的结果直接当作原 $F$ 的结论。

## 1. 原行及其收缩界

固定 $C=A^{(m_0)}$，沿用 [R13 原归一幂与二进位公式](R13-all-normalized-powers-and-binary-cluster-set.md)：
$$
N_j=\frac{C^{2^j}}{\beta_{2^j}}
=E_j+\eta_jE_j^*N_{j+1},\qquad
0<\eta_j\le e^{-770\,16^{m_0+j}},\qquad \|N_j\|=1.
\tag{1}
$$
全部 $N_j$ 都是同一个 $C$ 的归一幂。$E_j$ 是第 $j$ 位的正创建矩阵。取
$$
m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
\alpha=\frac2{q+2},\qquad
F=\alpha\sum_{j=m}^J N_j.
\tag{2}
$$

这里可以直接支付所需收缩，不需另设纯块正性门。$E=\sum_{j=m}^J E_j$ 从占据层 $s$ 映入 $s+1$；该块每列至多 $q-s$ 个 $1$、每行至多 $s+1$ 个 $1$。行列和范数界给
$$
\|E|_{\text{层 }s}\|\le\sqrt{(q-s)(s+1)}
\le\frac{q+1}{2}.
$$
不同输入、输出占据层正交，故 $\|E\|\le(q+1)/2$。又由 (1)，
$\sum_{j=m}^J\|N_j-E_j\|\le\sum_{j=m}^J\eta_j<1/4$，所以
$$
\boxed{\|F\|\le\frac{q+3/2}{q+2}
=1-\frac1{2(q+2)}<1.}
\tag{3}
$$
$F$ 保持函数正锥；本节的正性并非 Hilbert 正自伴性。

## 2. 共同有限头与独立纯尾

任取整数 $1\le\ell\le q$，令
$$
k=m+\ell-1.
$$
在低于或等于 $k$ 的位上保留全部内部 carry，只在第 $k$ 位后切断。具体地，
$$
\widetilde N_k=E_k,\qquad
\widetilde N_j=E_j+\eta_jE_j^*\widetilde N_{j+1}
\quad(m\le j<k),
$$
而 $k<j\le J$ 取 $\widetilde N_j=E_j$。令
$$
\widetilde F_\ell=\alpha\sum_{j=m}^J\widetilde N_j,
\qquad
H_\ell=2^\ell+q-\ell.
\tag{4}
$$

由 [R9 原 nilpotent 截断](R9-radial-odometer-and-nilpotent-approximants.md)，前组恰为
$$
\widetilde N_j=\frac{C_{k+1}^{\,2^j}}{\beta_{2^j}}\qquad(m\le j\le k),
\tag{5}
$$
其中 $C_{k+1}$ 是只删除最后真实回绕边的原低 $k+1$ 位截断。故这些矩阵真实交换；前组的任意 $2^\ell$ 次乘积，其 $C_{k+1}$ 总幂至少为
$2^\ell2^m=2^{k+1}$，因此为 $0$。

前组仅作用在低于或等于 $k$ 的物理位；后组的 $q-\ell$ 个 $E_j$ 在其后的独立位上作用，彼此及与前组都交换。后组和的幂零次数至多为 $q-\ell+1$。二项式展开于是给
$$
\boxed{\widetilde F_\ell^{\,H_\ell}=0.}
\tag{6}
$$
这是 $2^\ell+(q-\ell)$，不是两部分次数的乘积。

递推还直接给函数正锥上的
$$
0\le\widetilde N_j\le N_j,\qquad
0\le\widetilde F_\ell\le F.
$$
对于复向量 $x$，有
$|\widetilde F_\ell x|\le\widetilde F_\ell|x|\le F|x|$。
因此
$$
\|\widetilde F_\ell\|\le\|F\|<1.
\tag{7}
$$

## 3. 原完整 carry 误差

对前组的每个 $j$，(1) 的真实递推给
$$
N_j-\widetilde N_j
=
\left(\prod_{i=j}^k\eta_i\right)
E_j^*E_{j+1}^*\cdots E_k^*N_{k+1}.
\tag{8}
$$
右端未把 $N_{k+1}$ 换成纯创建矩阵。记
$$
A_\ell=770\,16^{m_0+k}.
$$
由于各 $\eta_i<1/10$，且 $\eta_k\le e^{-A_\ell}$，由 (8)
$$
\sum_{j=m}^k\|N_j-\widetilde N_j\|
<2e^{-A_\ell}.
$$
对后组，直接用完整 $N_j-E_j=\eta_jE_j^*N_{j+1}$，得到
$$
\sum_{j=k+1}^J\|N_j-E_j\|
\le\sum_{s\ge1}e^{-A_\ell16^s}
<2e^{-16A_\ell}.
$$
这里只用了已付的显式包络；没有从两个上界推断未知比率。于是
$$
\boxed{
\|F-\widetilde F_\ell\|
\le\varepsilon_\ell:=
4\alpha e^{-A_\ell}
=\frac8{q+2}e^{-770\,16^{m_0+m+\ell-1}}.}
\tag{9}
$$

## 4. 任意局部圆周的真实预解式费用

对 $0<\rho\le1/2$ 和 $|z|=\rho$，(6)–(7) 给
$$
\|(z-\widetilde F_\ell)^{-1}\|
\le\sum_{a=0}^{H_\ell-1}\rho^{-a-1}
\le2\rho^{-H_\ell}.
$$
如果
$$
\boxed{4\varepsilon_\ell\rho^{-H_\ell}<1,}
\tag{10}
$$
则完整原差 $F-\widetilde F_\ell$ 的 Neumann 预算小于 $1/2$，从而
$$
\boxed{\|(z-F)^{-1}\|\le4\rho^{-H_\ell}
\qquad(|z|=\rho).}
\tag{11}
$$
若 $\psi$ 在闭圆盘 $|z|\le\rho$ 的邻域全纯，原 $F$ 拟幂零允许用该圆周做函数演算，故
$$
\boxed{
\|\psi(F)\|
\le4\rho^{\,1-H_\ell}
\max_{|z|=\rho}|\psi(z)|.}
\tag{12}
$$
(9)–(12) 同时保留头长度 $\ell$ 和圆周 $\rho$，可以按新实际来源选择；它们不自动给全部趋零圆周统一费用。

现在固定 $\rho=1/4$，选择
$$
\ell=\left\lceil\log_{16}(q+2)\right\rceil,\qquad
k=m+\ell-1.
\tag{13}
$$
$q\ge4$ 保 $1\le\ell\le q$。并且
$$
H_\ell\le q+2(q+2)^{1/4}\le2q,
\qquad
A_\ell\ge770(q+2).
\tag{14}
$$
这里 $m\ge1$、$m_0\ge0$ 至关重要。于是
$$
2\varepsilon_\ell4^{H_\ell}
\le\frac{16}{q+2}
\exp\bigl(2q\log4-770(q+2)\bigr)<\frac12.
$$
这正是所需的完整 Neumann 界。由 (12)，
$$
\boxed{
\|\psi(F)\|
\le4^{H_\ell}\max_{|z|=1/4}|\psi(z)|,
\qquad H_\ell=q+O(q^{1/4})\le2q.}
\tag{15}
$$
与 [先前整头的实际函数演算](R267-appendix-actual-truncation-and-schur-zero-free-full-space-inverse-cost.md) 相比，(15) 的改进来自保内部 carry 的共同有限头及独立纯尾，原算子和原来源没有改变。

## 5. 同一 Schur unit 与任意来源

设 $g\not\equiv0$ 为 Schur 函数，令 $p$ 是其全部 $|\alpha|\le1/2$ 零点构成的首一多项式，写 $g=pu$。由 [实际 Poisson 比较及零点费用](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，若
$$
\mathcal M(g)=\sum_\alpha(1-|\alpha|)-\log|h(0)|,
$$
其中 $h$ 为其零点去除后的零自由 Schur 因子，则
$$
e^{-8\mathcal M(g)}\le|u(z)|\le e^{\mathcal M(g)}
\qquad(|z|\le1/4).
$$
因此 (15) 对同一原 $F$ 给
$$
\boxed{
\|u(F)^{-1}\|\le4^{H_\ell}e^{8\mathcal M(g)},\qquad
\|u(F)\|\le4^{H_\ell}e^{\mathcal M(g)}.}
\tag{16}
$$
特别，对任意同源 $x\in H$，
$$
\boxed{
\|g(F)x\|\ge
4^{-H_\ell}e^{-8\mathcal M(g)}\|p(F)x\|.}
\tag{17}
$$
这是全空间预算，适用于随所有参数变化的根来源；未由真空 Poisson 二次型偷换为逆算子界。

## 6. 已刊小常数根列的移动费用改进

采用 [低头奇零点与极小常数原列定理](R267-appendix-quantitative-odd-head-obstruction-and-ultrasmall-constant-root-column-divergence.md) 的同一参数与常数：
$$
e=2^m-v,\quad t=\log(1/\delta),\quad
N=1+2^m(2d+1),\quad d=\deg p,
$$
以及其明确 $\delta_*$、$A_0$、真正原 cut $D$。该定理已经支付
$$
\|p(F)Y\Omega\|\ge e^{\mathcal B}-\delta^{1/(2e)},
\quad
\mathcal B=
\frac{t}{4e}+\log\beta_N+
\frac12\log\frac{A_0}{8(N+1)}-\frac32\log D.
$$
本附录不重做该证明；用新的同来源 (17) 得
$$
\boxed{
\|g(F)Y\Omega\|
\ge4^{-H_\ell}e^{-8\mathcal M(g)}
\bigl(e^{\mathcal B}-\delta^{1/(2e)}\bigr).}
\tag{18}
$$
因此所需的 unit 费用从 $(\log4)2^q$ 真正降为
$(\log4)H_\ell\le2(\log4)q$。

沿原移动族假设 $q\to\infty$、$g(F)\Omega\to\Omega$。原 Poisson 定理给
$d=o(\sqrt q)$、$\mathcal M(g)=o(\sqrt q)$。定义
$$
\mathcal A_{\rm mix}
=q+16^{m_0}(d+1)N^4
+(d+1)\log(q+d+2)
+m_0+m+\log(t+2).
$$
若
$$
\boxed{\frac{t}{e\,\mathcal A_{\rm mix}}\longrightarrow+\infty,}
\tag{19}
$$
则前述小常数定理中 $\delta\le\delta_*$ 的所有阈值最终自动满足，且
$\mathcal B-(\log4)H_\ell-8\mathcal M(g)\to+\infty$。所以
$$
\|g(F)Y\Omega\|\longrightarrow\infty.
\tag{20}
$$
理由是该定理对 $\log(1/\delta_*)/e$、$-\log\beta_N$、$-\log A_0$ 和 $\log D$ 的已付界完全保持；这里只把全空间 unit 的 $2^q$ 费用改成了 (16) 的 $O(q)$。实际 cut 的 $q$ 费用已经包含在 $\mathcal A_{\rm mix}$ 中。

由于 $N\le2^{m+1}(d+1)$，一个更直观、略强的充分条件是
$$
\boxed{
\frac{\log(1/\delta)}
{(2^m-v)\left[
q+16^{m_0+m}(d+1)^5
+(d+1)\log(q+d+2)
+m_0+m+\log(2+\log(1/\delta))
\right]}
\longrightarrow+\infty.}
\tag{21}
$$
两种分母只差绝对常数，所以 (21) 足以支付 (19)。它允许所有低复零点任意贴 $0$ 或互相碰撞；没有使用离零盘假设。

对于慢 $\delta$ 且含超快贴 $0$ 根的一般来源，(19)–(21) 仍未覆盖。新的混合截断只是已经支付的原逆与来源费用，不能把它当作该剩余根列或普通 ISP 的完成结论。
