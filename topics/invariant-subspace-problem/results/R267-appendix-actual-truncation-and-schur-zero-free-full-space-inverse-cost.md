# R267 附录：原有限截断支付 Schur 零点自由因子的全空间逆费用

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 在同一个原 Haar 算子上，用最高活跃位之后的真实 nilpotent 截断和完整回绕误差，支付前一 Poisson 稿留下的解析单位的算子逆费用。对连续 $q$ 位，费用为 $4^{2^q}\exp(8\mathcal M)$，不要求块分离，也不要求 $q$ 乘某个固定 carry 趋零。此界是原全空间上的算子范数界，仍不替代低次复零点多项式作用于同一平方根列的费用。

## 1. 原算子、同一行和物理截断

固定原 Haar 尾 $C=A^{(m_0)}$，位指标从 $0$ 开始。记原权为 $a_j=a_{m_0+j}$，并沿用 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的规范
$$
N_j=\frac{C^{2^j}}{\beta_{2^j}},\qquad
N_j=E_j+\eta_jE_j^*N_{j+1},\qquad
\eta_j=\frac{a_{j+1}}{a_j}
\le \exp\!\bigl(-770\,16^{m_0+j}\bigr).
\tag{1}
$$
这里 $E_j=e_{10}^{(j)}$。$\beta_{2^j}=\|C^{2^j}\|$ 是同一原幂的实际规范，未另换尾模型。

取任意非空有限位集 $\mathcal J$，记
$$
q=|\mathcal J|\ge4,\qquad
m=\min\mathcal J,\qquad J=\max\mathcal J,\qquad
L=J+1,\qquad H=2^{L-m}.
\tag{2}
$$
定义实际行
$$
F=\frac2{q+2}\sum_{j\in\mathcal J}N_j.
\tag{3}
$$
[实际 Poisson 比较稿 §1](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md) 已给
$$
\|F\|\le\frac{q+1+2\sum_{j\in\mathcal J}\eta_j}{q+2}<1.
\tag{4}
$$

令 $C_L$ 是 [R9 §3](R9-radial-odometer-and-nilpotent-approximants.md) 的原物理截断：在原低 $L$ 位的长度 $2^L$ 列中保留全部内部原权，只把最后回绕到第一列的原尾 $A^{(m_0+L)}$ 置零。它作用在原全空间，块外仍为恒等张量。特别
$$
C_L^{2^L}=0,\qquad 0\le C_L\le C
\tag{5}
$$
中的不等式是对函数正锥的保持序，不是 Hilbert 自伴算子序。

置
$$
N_{j,L}=\frac{C_L^{2^j}}{\beta_{2^j}}\quad(j<L),\qquad
F_L=\frac2{q+2}\sum_{j\in\mathcal J}N_{j,L}.
\tag{6}
$$
最低幂为 $2^m$，因此
$$
F_L^H=0.
\tag{7}
$$
对正保持算子，$0\le A\le B$ 蕴含 $\|A\|\le\|B\|$：逐点用
$|Af|\le A|f|\le B|f|$ 后取 $L^2$ 范数即可。由 (5) 的正幂保持序，得到
$$
0\le F_L\le F,\qquad \|F_L\|\le\|F\|<1.
\tag{8}
$$
这一步不把原权对角相似当成酉相似。

## 2. 完整回绕差和实际小圆预解式

对 $j<L$，从 (1) 迭代到第 $L$ 位，$N_j$ 与 $N_{j,L}$ 的差恰为
$$
N_j-N_{j,L}
=\left(\prod_{i=j}^{L-1}\eta_i\right)
 E_j^*E_{j+1}^*\cdots E_{L-1}^*N_L.
\tag{9}
$$
最后的 $N_L$ 仍是完整原尾，未把它截去后忘记补回。各物理位因子作用在互不相同的张量位，且 $\|N_L\|=1$，所以
$$
\|N_j-N_{j,L}\|
=\prod_{i=j}^{L-1}\eta_i
=\frac{a_L}{a_j}.
\tag{10}
$$
原权递减，故
$$
\boxed{\|F-F_L\|
\le\frac{2q}{q+2}\frac{a_L}{a_J}
<2\eta_J.}
\tag{11}
$$
这个误差只由最后活跃位的下一条原权比支付。

在 $|z|=1/4$ 上，(7) 给实际有限和
$$
R_L(z)=(zI-F_L)^{-1}
=\sum_{k=0}^{H-1}z^{-k-1}F_L^k,
$$
从而由 (8)
$$
\|R_L(z)\|
\le\sum_{k=0}^{H-1}4^{k+1}
=\frac43(4^H-1)<2\cdot4^H.
\tag{12}
$$
因为 $m\ge0$，
$$
H=2^{J+1-m}\le2^{J+1}.
$$
于是 (1)、(11)–(12) 给
$$
\|(F-F_L)R_L(z)\|
<4\eta_J4^H
\le \exp\!\left(\log4+2^{J+1}\log4-770\,16^J\right)
<\frac12.
\tag{13}
$$
最后一个不等式对每个整数 $J\ge0$ 都成立：在 $J=0$ 已小于 $e^{-765}$；之后 $16^J$ 的增长比 $2^{J+1}$ 更快。保留 $m_0$ 只会使右侧更小。

因此 Neumann 逆是完整原 $F$ 的预解式，而不是另一个压缩逆：
$$
(zI-F)^{-1}
=R_L(z)\bigl[I-(F-F_L)R_L(z)\bigr]^{-1},
$$
并得到
$$
\boxed{\sup_{|z|=1/4}\|(zI-F)^{-1}\|\le4\cdot4^H.}
\tag{14}
$$
(13) 已按同一实际最后 carry 支付全部有限头放大，没有假设 $\|F-F_0\|\,4^H$ 小，也没有把较早位的 carry 直接乘入这个最粗费用。

## 3. 任意局部解析函数的原全空间费用

$F$ 是无常数多项式 $F(C)$，而 $C$ 拟幂零，所以 $\sigma(F)=\{0\}$。设 $h$ 在 $|z|\le1/4$ 的某个邻域全纯。原全纯演算和 (14) 给
$$
h(F)=\frac1{2\pi i}\int_{|z|=1/4}h(z)(zI-F)^{-1}\,dz,
$$
故
$$
\boxed{\|h(F)\|\le4^H\sup_{|z|=1/4}|h(z)|.}
\tag{15}
$$
若 $h$ 在该闭盘及其邻域不为零，同一个演算给真正双向单位
$$
h(F)^{-1}=(h^{-1})(F),\qquad
\|h(F)^{-1}\|\le4^H\sup_{|z|=1/4}|h(z)^{-1}|.
\tag{16}
$$
这不是对某一个真空列的估计。对任意移动来源 $x$，(16) 都给
$$
\|h(F)x\|\ge
4^{-H}\left(\sup_{|z|=1/4}|h(z)^{-1}|\right)^{-1}\|x\|.
\tag{17}
$$
每个固定有限矩阵放大也保留相同常数，因为截断、预解式和 Cauchy 公式均按恒等矩阵张量实施。

## 4. 同一 Schur 函数的零点多项式与真实单位逆

令 $g\not\equiv0$ 为单位圆盘上的 Schur 函数。按前稿 §5–6 的原定义，写
$$
g=B h_0,\qquad
\mathcal M(g)=\sum_{\alpha\in Z(g)}(1-|\alpha|)
-\log|h_0(0)|.
\tag{18}
$$
全部零点按重数计，$h_0$ 零点自由且为 Schur 函数。令 $p$ 为 $|\alpha|\le1/2$ 中全部零点组成的首一多项式；空乘积为 $1$。则
$$
g(z)=p(z)u(z),\qquad
\deg p\le2\mathcal M(g),
$$
$u$ 在 $|z|<1/2$ 全纯且不为零，而且前稿已付
$$
e^{-8\mathcal M(g)}\le|u(z)|\le e^{\mathcal M(g)}
\quad(|z|\le1/4).
\tag{19}
$$

将 (19) 代入 (15)–(16)，得到完整原算子的单位费用
$$
\boxed{
\|u(F)\|\le4^H e^{\mathcal M(g)},\qquad
\|u(F)^{-1}\|\le4^H e^{8\mathcal M(g)}.}
\tag{20}
$$
由于函数分解发生在同一个零点邻域，演算保乘法，故
$$
g(F)=p(F)u(F)=u(F)p(F).
$$
因此对每个 $x\in H$，不论它是否依赖 $g$、$F$ 或某个平方根来源，
$$
\boxed{
\|g(F)x\|\ge
4^{-H}e^{-8\mathcal M(g)}\|p(F)x\|.}
\tag{21}
$$
同样有
$$
\|g(F)x\|\le4^H e^{\mathcal M(g)}\|p(F)x\|.
\tag{22}
$$
这里未给零点 $\alpha$ 远离原点的下界；$p(0)$ 可以为零或极小。(21) 保留整个原复多项式 $p(F)x$，没有逐项取模删去交叉项。

若活跃位是连续 $q$ 位 $m,\ldots,m+q-1$，则 $H=2^q$。沿任意真实保真空来源
$$
q_n\to\infty,\qquad g_n(F_n)\Omega\to\Omega,
$$
前稿给 $\mathcal M(g_n)=o(\sqrt{q_n})$。于是
$$
\deg p_n=o(\sqrt{q_n}),\qquad
\boxed{\log\|u_n(F_n)^{-1}\|
\le(\log4)\,2^{q_n}+o(\sqrt{q_n}).}
\tag{23}
$$
这是一个明确的全空间费用，严格保留了原有限头的指数项；没有声称单位费仅为 $\exp(o(\sqrt q))$。

## 5. 新增范围和仍须支付的同源项

前一 Poisson 稿只支付 (19) 的小盘标量费用，并明确留下实际原预解式。本文的 (9)–(14) 使用原物理截断和最后完整 carry，把该缺口变为 (20) 的全空间逆界，因而 (21) 可直接用于同一个移动平方根列或其他移动来源。

对连续 $q$ 位，费用的对数为 $O(2^q)+8\mathcal M$。这允许后续与真正的原权费用作数值尺度比较，但本身不证明复零点多项式 $p(F)$ 的下界。尤其不能把
$$
\|Y\Omega\|\to\infty
$$
单独替换成 $\|p(F)Y\Omega\|\to\infty$；全部复系数抵消仍位于这个准确剩余项内。

本文没有构造原有界平方根、闭稳定平方根或非平凡不变子空间，也不复开已经排尽的标量移位根图来源。普通 ISP 仍未完成。
