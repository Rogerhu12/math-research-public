# R267 附录：先于所有 Schur 选择的统一极小常数与原平方逼近族

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**结论：在原 Haar 算子上，可以先固定同一个极小常数序列，再量化所有保持原循环列的 Schur 阻尼。每一个这样的阻尼序列都会使对应根列发散，而各阻尼根的平方仍强星收敛到原算子。** 这里的常数不依赖之后选取的 Schur 函数、其低零点数、零点位置或相位。

这是已刊原根列费用的一个新量词结论。证明保留完整原 carry、原 Taylor 列、实际 cut 和全尾；没有新执行。它只处理正文明确给出的平方逼近族，没有宣称任意闭根、任意平方逼近或普通不变子空间问题已经解决。

## 1. 在选择任何 Schur 函数之前固定参数

固定原算子
$$
C=A^{(m_0)},\qquad m_0\ge0,
$$
及其原归一权 $\beta_k$、循环单位向量 $\Omega$。取任意整数序列
$$
q_n\longrightarrow\infty,\quad q_n\ge4,\quad m_n\ge1,
$$
并在每一项取任意奇数
$$
1\le v_n<2^{m_n},\qquad r_n=(v_n-1)/2.
$$
不对 $m_n$ 相对 $q_n$ 的增长施加上界。

为简化下标，以下逐项写
$$
M=2^m,\quad W=16^{m_0+m},\quad e=M-v,\quad
J=m+q-1,\quad \alpha=\frac2{q+2}.
$$
**现在就选定**
$$
\boxed{t=MWq^4,\qquad \delta=e^{-t},\qquad b=1-\delta.} \tag{1}
$$
这一步尚未选择任何 Schur 函数。

原行、平方来源及其正则常数根定义为
$$
F=\alpha\sum_{j=m}^{J}\frac{C^{2^j}}{\beta_{2^j}},
\qquad
Z=bF+\delta\,\frac{C^v}{\beta_v},
$$
$$
\boxed{
Y=C^{r+1}
\left(\frac{\delta}{\beta_v}
       +b\,C^{-v}F\right)^{1/2}.
} \tag{2}
$$
记号 $C^{-v}F$ 是正幂多项式
$$
C^{-v}F=\alpha\sum_{j=m}^{J}
          \frac{C^{2^j-v}}{\beta_{2^j}},
$$
不是原算子的逆。所有指数均为正，括号内为非零常数加拟幂零多项式；取在该常数处的平方根全纯芽。每一项 $Y$ 因而是真实有界算子，且
$$
Y^2=CZ. \tag{3}
$$
这一步不要求整个序列的根范数有统一上界。

[原移动根来源](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)给 (2) 的实际函数演算和二进位权范围；[混合头尾原截断](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)给
$$
\|F\|<1,\qquad
\left\|C^v/\beta_v\right\|=1,\qquad \|Z\|\le1. \tag{4}
$$

## 2. 原行的强星极限与平方来源

这里即使 $m$ 任意变化，$q\to\infty$ 也给 $F\to I$ 强星收敛。可直接从既有原分解看清这一点：
$$
N_j=C^{2^j}/\beta_{2^j}=E_j+\eta_jE_j^*N_{j+1},
\qquad
\sum_{j=m}^{J}\eta_j<\frac14.
$$
因此
$$
\left\|F-\alpha\sum_{j=m}^{J}E_j\right\|
\le\frac1{2(q+2)}. \tag{5}
$$
原乘积向量上，互异位的
$E_j\Omega-\tfrac12\Omega$ 两两正交、范数为 $1/2$，故
$$
\left\|\alpha\sum_{j=m}^{J}E_j\Omega-\Omega\right\|^2
=\frac{q+4}{(q+2)^2}. \tag{6}
$$
于是 $F\Omega\to\Omega$。原 $\Omega$ 是 $C$ 的循环向量，而 $F$ 是 $C$ 的多项式；对每个固定多项式 $P$，
$$
(F-I)P(C)\Omega=P(C)(F-I)\Omega\longrightarrow0.
$$
由 (4) 及循环稠密性，$F\to I$ 强收敛。对任意收缩 $T$，
$$
\|T^*x-x\|^2
\le2\|x\|^2-2\operatorname{Re}\langle Tx,x\rangle,
$$
故同样 $F^*\to I$ 强收敛。这一推导不需要 $m\to\infty$。

由 (1)，$\delta\to0$；(4) 又给
$$
\|Z-F\|\le2\delta\longrightarrow0.
$$
因此
$$
\boxed{Z\longrightarrow I\ \text{强星},\qquad
Y^2=CZ\longrightarrow C\ \text{强星},\qquad
\|Y^2\|\le\|C\|.} \tag{7}
$$

## 3. 之后任取保持同列的 Schur 序列

现在才取任意 Schur 函数序列 $g_n$，唯一额外要求是
$$
\boxed{g_n(F_n)\Omega\longrightarrow\Omega.} \tag{8}
$$
这里允许所有复相位、重复零点、原点零点，以及其余零点任意快地贴近原点；不施加离零盘条件。

由[原 Poisson 比较及零点质量预算](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，若 $p_n$ 为 $g_n$ 在 $|z|\le1/2$ 中全部零点的首一多项式，$d_n=\deg p_n$，则
$$
\mathcal M(g_n)=o(\sqrt{q_n}),\qquad
d_n\le2\mathcal M(g_n)=o(\sqrt{q_n}). \tag{9}
$$
零函数不可能在 (8) 中出现无穷多项；有限前缀不影响结论。

已刊[低头奇零点与极小常数原列定理](R267-appendix-quantitative-odd-head-obstruction-and-ultrasmall-constant-root-column-divergence.md)
支付了低 Taylor 系数、原 $\beta_N$、实际原 cut 的 $D^{3/2}$ 费用和全尾。
之后[混合原头尾截断](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)第 6 节将同一个原 $F$ 的全空间 Schur unit 费用降为 $O(q)$，给出以下明确充分条件：
$$
N=1+2^m(2d+1),
$$
$$
\mathcal A_{\rm mix}
=q+16^{m_0}(d+1)N^4
 +(d+1)\log(q+d+2)+m_0+m+\log(t+2),
$$
$$
\frac{t}{e\,\mathcal A_{\rm mix}}\longrightarrow\infty
\quad\Longrightarrow\quad
\|g(F)Y\Omega\|\longrightarrow\infty. \tag{10}
$$
(10) 中所有小常数阈值均已包含；不另留一个依赖未知低根位置的阈值。

## 4. 同一个预选 δ 自动支付每个后选 g

由 $M\ge2$，
$$
N=1+M(2d+1)\le2M(d+1),
$$
从而
$$
16^{m_0}(d+1)N^4
\le16\,W(d+1)^5. \tag{11}
$$
又 $1\le e<M$，而 (1) 的 $t=MWq^4$，所以
$$
\begin{aligned}
\frac{e\mathcal A_{\rm mix}}t
\le{}&
\frac1{Wq^3}
+\frac{16(d+1)^5}{q^4}\\
&+\frac{(d+1)\log(q+d+2)}{Wq^4}
+\frac{m_0+m+\log(t+2)}{Wq^4}.
\end{aligned} \tag{12}
$$
前两类旧权费用在这里按实际 $m$ 保留，未将移动权当成固定常数。

令 $a=m_0+m\ge1$。因为 $m\le a$，$t\ge1$，
$$
\log(t+2)\le\log3+5a\log2+4\log q. \tag{13}
$$
而 $a/16^a$ 在 $a\ge1$ 上有统一上界。因此 (12) 的最后一项随 $q\to\infty$ 趋零，即使 $m$ 比 $q$ 增长得任意快。

由 (9)，
$$
\frac{(d+1)^5}{q^4}=o(q^{-3/2})\longrightarrow0,
$$
另两个项也直接趋零。故
$$
\frac{e\mathcal A_{\rm mix}}t\longrightarrow0. \tag{14}
$$
应用 (10)，得到本篇的主结论：
$$
\boxed{
\text{对每个满足 (8) 的 Schur 序列，}\quad
\|g_n(F_n)Y_n\Omega\|\longrightarrow\infty.
} \tag{15}
$$

量词顺序是：先任取 $q_n,m_n,v_n$ 并按 (1) 固定整个 $\delta_n$；之后对所有满足 (8) 的 $g_n$，结论 (15) 均成立。没有看见某个 $g_n$ 的零点后再缩小 $\delta_n$，也没有仅为各 $g_n$ 分别选一个子序列。

这里并不声称所有满足 (8) 的序列有共同的收敛起始指标；(8) 本身没有给统一收敛速率。已证明的独立性是 $\delta_n$ 的选择完全先于这些序列。

## 5. 所有这些阻尼根仍有同一个强星平方极限

令
$$
S_n=g_n(F_n),\qquad R_n=S_nY_n.
$$
由原收缩及 Schur 函数演算，$\|S_n\|\le1$。$S_n$ 与 $C$ 交换，因此 (8) 和循环稠密性再次给
$$
S_n\longrightarrow I\ \text{强收敛}.
$$
用第 2 节的收缩不等式，有 $S_n\to I$ 强星收敛。

$S_n$ 与 $Y_n$ 也交换，因为二者均为同一个 $C$ 的全纯函数。于是
$$
R_n^2=S_n^2Y_n^2=C\,S_n^2 Z_n.
$$
所有右端因子统一有界，故
$$
\boxed{
R_n^2\longrightarrow C\ \text{强星},\qquad
\|R_n^2\|\le\|C\|,\qquad
\|R_n\Omega\|\longrightarrow\infty.
} \tag{16}
$$
特别，每个这种阻尼根序列都没有在 $\Omega$ 上有界的子序列，因而没有强算子收敛子序列。

例如，可以在一开始就固定
$$
q_n=m_n=n\ge4,\qquad v_n=1,\qquad
\delta_n=\exp\{-2^n16^{m_0+n}n^4\}.
$$
这一条明确的来源族同时满足上述所有后选 Schur 阻尼的结论；根列和平方来源始终是 (2) 的原算子表达式。

本篇闭合的是这个预先固定的完整来源族及其全部同列 Schur 阻尼。对其他常数速度、一般闭根或其他平方来源，仍须分别完成原列论证。
