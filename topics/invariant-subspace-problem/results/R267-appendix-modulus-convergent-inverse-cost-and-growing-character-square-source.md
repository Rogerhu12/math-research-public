# R267 附录：模长收敛的移动逆费与增长阶字符的真实平方来源

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：已证明。** 本文给出模长而非向量本身强收敛的实际逆幂费用，并在增长阶原字符上支付它。最后写出准确的共轭平方近似：相位与最低 dyadic 项的符号同时变化，全部 carry 保留。这不是该复平方根列的上界或发散结论。

## 1. 模长强收敛足以支付同一个逆费

沿用 [移动逆费与可变奇阶稿](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md) 的原尾 $C=A^{(m_0)}$、权 $a_j$ 和实际幂范数 $\beta_r=\|C^r\|$。

**引理。** 设整数 $r_n\to\infty$，$p_n\in\operatorname{Ran}C^{r_n}$。若存在固定 $0\ne g\in H$、$g\ge0$，使

$$
\bigl\||p_n|-g\bigr\|_2\longrightarrow0,
\tag{1}
$$

则

$$
\boxed{\displaystyle
\frac{\log\|C^{-r_n}p_n\|}{r_n^4}\longrightarrow+\infty.}
\tag{2}
$$

尤其不要求 $p_n$ 有非零的弱或强极限。

**证明。** 取 $2^{k_n}\le r_n<2^{k_n+1}$，并固定 $L\ge1$。原高位窗

$$
E_{k,L}=\{y:y\bmod2^{k+L}<2^k\}
$$

的乘法投影满足 $\mathbf1_{E_{k,L}}\to2^{-L}I$ 弱算子收敛。由 (1) 和投影收缩性，

$$
\left|\|\mathbf1_{E_{k_n,L}}p_n\|
-\|\mathbf1_{E_{k_n,L}}g\|\right|
\le\bigl\||p_n|-g\bigr\|_2,
$$

从而

$$
\|\mathbf1_{E_{k_n,L}}p_n\|\longrightarrow2^{-L/2}\|g\|>0.
\tag{3}
$$

真实 $r_n$ 步权乘积在这个窗口包含一个不超过 $a_{k_n+L}$ 的因子。因原平移保测度，实际唯一逆满足

$$
\|C^{-r_n}p_n\|
\ge a_{k_n+L}^{-1}\|\mathbf1_{E_{k_n,L}}p_n\|.
\tag{4}
$$

结合原权主项 $-\log a_j=(280/3)16^{m_0+j}+O_{m_0}(8^j)$ 及
$r_n^4<16^{k_n+1}$，得到

$$
\liminf_n\frac{\log\|C^{-r_n}p_n\|}{r_n^4}
\ge\frac{280}{3}16^{m_0+L-1}.
$$

固定 $L$ 后取极限，最后让 $L$ 任意，得 (2)。证毕。

这严格涵盖弱趋于零的非零模长来源；没有使用不同 $p_n$ 的逆范数单调性。

## 2. 原增长阶字符与一个精确翻号

令 $m_n\ge1$、$D_n=2^{m_n}$、$q_n\ge1$，定义

$$
N_j=C^{2^j}/\beta_{2^j},\qquad
F_n=\frac2{q_n+2}\sum_{j=m_n}^{m_n+q_n-1}N_j,
$$

$$
\zeta_n=e^{\pi i/D_n},\qquad
\chi_n(y)=\zeta_n^{-(y\bmod2D_n)}.
\tag{5}
$$

$\chi_n$ 是真实 $2D_n$ 阶 Haar 字符且 $|\chi_n|=1$。对于每个整数 $d\ge0$，

$$
C^d\chi_n=\zeta_n^d\chi_n\,C^d\Omega.
\tag{6}
$$

这里取模回绕不产生误差，因为 $\zeta_n^{2D_n}=1$。在 (5) 的全部 dyadic 次数中，只有 $2^{m_n}=D_n$ 的相位为 $-1$；其余相位全为 $1$。因此

$$
\boxed{\displaystyle
F_n\chi_n=
\chi_n\left(F_n\Omega-\frac4{q_n+2}N_{m_n}\Omega\right).}
\tag{7}
$$

采用[实际正锥因子](R267-appendix-positivity-preserving-common-powers-and-no-compact-domination.md)的原局部列及完整 carry 预算，

$$
\|(F_n-I)\Omega\|
\le\frac{\sqrt{q_n+4}+4e^{-770\,16^{m_n}}}{q_n+2},
\qquad \|N_{m_n}\|\le1.
$$

所以 (7) 给明确同列界

$$
\boxed{\displaystyle
\|F_n\chi_n-\chi_n\|
\le\frac{\sqrt{q_n+4}+4+4e^{-770\,16^{m_n}}}{q_n+2}.}
\tag{8}
$$

若 $q_n\to\infty$，右边趋零，且

$$
\bigl\||F_n\chi_n|-1\bigr\|_2\longrightarrow0.
\tag{9}
$$

若再有 $m_n\to\infty$，则 $\chi_n\rightharpoonup0$：它与任意固定有限柱函数最终正交，因为第 $m_n$ 位提供一个独立的符号。由 (8)，$F_n\chi_n\rightharpoonup0$ 也成立。弱零没有降低 (9) 的真实窗口质量。

因为 $F_n$ 的最低次数为 $D_n$，当 $r_n\le D_n$ 时
$F_n\chi_n\in\operatorname{Ran}C^{r_n}$。若同时 $r_n\to\infty$，引理于是给

$$
\boxed{\displaystyle
\frac{\log\|C^{-r_n}F_n\chi_n\|}{r_n^4}\longrightarrow+\infty.}
\tag{10}
$$

尤其适用于 $v_n=2r_n+1<D_n$ 的可变奇阶来源。

## 3. 真实相位共轭及新平方近似

假设 $m_n\to\infty$、$q_n\to\infty$，使 $F_n\to I$ 强*。原收缩界始终保留。定义准确的带符号因子

$$
\widetilde F_n
=F_n(\zeta_n C)
=F_n-\frac4{q_n+2}N_{m_n}.
\tag{11}
$$

令 $M_{\chi_n}$ 为乘以 $\chi_n$ 的酉算子。式 (6) 给

$$
f(\zeta_n C)=M_{\chi_n}^*f(C)M_{\chi_n}
\tag{12}
$$

对每个多项式及每个零点附近的解析芽成立；后者由原拟幂零幂级数的范数收敛得到。因此

$$
\|\widetilde F_n\|=\|F_n\|\le1,\qquad
\|\widetilde F_n-F_n\|\le4/(q_n+2),\qquad
\widetilde F_n\to I\ \text{强*}.
\tag{13}
$$

它恰有最低 dyadic 项的系数翻号，不再保持函数正锥。

取任意 $v_n=2r_n+1<D_n$、$0<\delta_n<1$、$\delta_n\to0$。记正族

$$
Z_n=(1-\delta_n)F_n+\delta_n C^{v_n}/\beta_{v_n},
\qquad Y_n^2=CZ_n
$$

中 $Y_n$ 为前稿准确解析单位根。现在设

$$
\widetilde Z_n=Z_n(\zeta_n C)
=(1-\delta_n)\widetilde F_n+
\delta_n\zeta_n^{v_n}C^{v_n}/\beta_{v_n},
$$

$$
\widetilde Y_n=\zeta_n^{-1/2}Y_n(\zeta_n C),
\tag{14}
$$

并对标量平方根选任一一致符号。这里 $\zeta_n^{v_n}$ 仍是 primitive $2D_n$ 次根。全部关系都是同一原 $C$ 上的有界算子等式：

$$
\boxed{
\|\widetilde Z_n\|\le1,\quad
\widetilde Z_n\to I\ \text{强*},\quad
\widetilde Y_n^2=C\widetilde Z_n\to C\ \text{强*},\quad
\|\widetilde Y_n\Omega\|=\|Y_n\chi_n\|.
}
\tag{15}
$$

所以这是一个实际的新带符号、增长阶相位来源，不仅是形式替换。也须注意：它同时改变 $F_n$ 的一个系数与混合项相位；不能把 (15) 偷换成“$F_n$ 完全不变而只旋转最低奇项”的另一族。

## 4. 目前真正未付的是根级数的交叉项

(10) 说明，对这个弱零字符列，原逆幂费用仍严格超四次。但前稿的平方根下界先把奇 $k$ 项投影后变成同相位正函数之和；当前 $\chi_n$ 或 (11) 使这一步不再成立。不能据 (10) 宣称 $\|Y_n\chi_n\|$ 或 $\|\widetilde Y_n\Omega\|$ 发散，也不能据弱零宣称它们有界。

当前具体目标是 (15) 的真实列上界或强子列，必须处理完整平方根级数的复交叉项。固定有限相位稿的 $K_L$ 费用不能随 $D_n\to\infty$ 免费使用；本稿没有这样使用它。普通 ISP 与一般原闭根来源仍开放。
