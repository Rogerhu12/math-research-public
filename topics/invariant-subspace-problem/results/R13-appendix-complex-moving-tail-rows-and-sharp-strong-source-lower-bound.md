# R13 附录：任意复权远尾行的实际强来源下界与纯块真空核损失

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127。作者：stable_kernel_return；AI-assisted，GPT-6 Astra Pro。

**状态：下述定理完整证明。** 每一行只有有限个系数，但行长、系数模长和相位均可任意变化。主结论保留原 Haar 算子的全部 carry：远尾行作用于强收敛来源时，其真实范数至少承担明确的二阶归一费用。证明不用规范行的统一算子范数，也不用一个未知闭子空间上的正角或核投影连续性。

## 1. 原算子与准确量词

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$；这里上标表示尾位移，不表示整数幂。在 $H=L^2(\mathbb Z_2,\mu)$ 上记 $\Omega=1$，$a_j=\alpha_{m_0+j}$，其中
$$
-\log\alpha_\ell
=\frac{280}{3}16^\ell-90\,8^\ell+300\,2^\ell-\frac{850}{3}.
$$
令
$$
\beta_0=1,\qquad
\beta_n=\prod_{k=1}^{n}a_{v_2(k)},\qquad
N_j=\frac{C^{2^j}}{\beta_{2^j}},\qquad
\eta_j=\frac{a_{j+1}}{a_j}.
\tag{1}
$$
由 [R9 的真实 Haar 权模型](R9-radial-odometer-and-nilpotent-approximants.md) 和 [R13 §§2–3](R13-all-normalized-powers-and-binary-cluster-set.md)，
$$
\|N_j\|=1,\qquad
\|N_j-E_j\|=\eta_j,\qquad
\sum_{j\ge0}\eta_j^2<\infty.
\tag{2}
$$
$E_j$ 是第 $j$ 位的物理矩阵单位 $e_{10}$，其余位上为恒等。尾位移后的 (2) 使用相同的逐尾公式。

对每个 $n$，取一个非空有限集
$$
J_n\subseteq\{m_n,m_n+1,\ldots\},\qquad m_n\longrightarrow\infty,
$$
以及不全为零的复数 $b_{n,j}$，$j\in J_n$。定义
$$
\begin{aligned}
D_n&=\sum_{j\in J_n}b_{n,j}N_j,&
D_n^0&=\sum_{j\in J_n}b_{n,j}E_j,\\
A_n&=\sum_{j\in J_n}b_{n,j},&
S_n&=\sum_{j\in J_n}|b_{n,j}|^2,\\
t_n&=|A_n|^2,&
s_n&=t_n+S_n>0.
\end{aligned}
\tag{3}
$$
不要求 $J_n$ 两两不交，不要求 $|J_n|$ 有界，也不要求 $\sum_j|b_{n,j}|/\sqrt{s_n}$ 有界。

**定理 1。** 对任意 $x_n\to x$ 于 $H$ 范数，
$$
\boxed{\displaystyle
\liminf_{n\to\infty}\frac{\|D_nx_n\|}{\sqrt{s_n}}
\ \ge\ \frac12\|x\|.
}
\tag{4}
$$
常数 $1/2$ 在这些量词下不能提高。特别，
$$
\frac{\|D_nx_n\|}{\sqrt{s_n}}\longrightarrow0,\quad x_n\to x
\qquad\Longrightarrow\qquad x=0.
\tag{5}
$$

每个 $D_n$ 是原 $C$ 的有界多项式。这里没有把其有限行换为无穷级数；$s_n$ 是同一实际行的归一量。

## 2. 一个完整的复权四阶恒等式

先固定一个非零有限复行，省去 $n$，写
$$
D^0=\sum_{j\in J}b_jE_j,\qquad
A=\sum_jb_j,\quad S=\sum_j|b_j|^2,\quad
t=|A|^2,\quad s=t+S.
$$
再记
$$
R=\sum_jb_j^2,\qquad Q=\sum_j|b_j|^4.
$$
取 $\chi_j=(-1)^{\text{第 }j\text{ 位}}$。在正交归一的单个位 Walsh 基 $(1,\chi_j)$ 中，
$$
E_j=\frac12
\begin{pmatrix}1&1\\-1&-1\end{pmatrix}.
$$
因此
$$
D^0\Omega=\frac12\left(A\Omega-\sum_jb_j\chi_j\right),
\qquad
\|D^0\Omega\|^2=\frac{s}{4}.
\tag{6}
$$

将同位项与不同位项分别相乘，得到完整展开
$$
\begin{aligned}
(D^0)^*D^0\Omega
={}&\frac{s}{4}\Omega\\
&+\sum_j\left[
\frac{|b_j|^2}{2}
+\frac{A\overline{b_j}-\overline A b_j}{4}
\right]\chi_j\\
&-\frac12\sum_{i<j}
\operatorname{Re}(\overline{b_i}b_j)\chi_i\chi_j.
\end{aligned}
\tag{7}
$$
例如，同位项为
$E_j^*E_j\Omega=(\Omega+\chi_j)/2$；不同位项为
$$
E_i^*E_j\Omega
=\frac14(\Omega+\chi_i-\chi_j-\chi_i\chi_j),\qquad i\ne j.
$$
所以 (7) 保留全部复交叉项。

一次与二次 Walsh 层正交，且
$A\overline{b_j}-\overline A b_j=2i\operatorname{Im}(A\overline{b_j})$。再用
$$
4\sum_{i<j}\operatorname{Re}(\overline{b_i}b_j)^2
=S^2+|R|^2-2Q,
$$
准确得到
$$
\boxed{
16\|(D^0)^*D^0\Omega\|^2
=s^2+S^2+|R|^2+2Q
+4\sum_j\operatorname{Im}(A\overline{b_j})^2.
}
\tag{8}
$$
这是同一复行的等式；不把复相位先改成正权。

由 $|R|\le S$、$Q\le S^2$ 以及
$\sum_j\operatorname{Im}(A\overline{b_j})^2\le tS$，
$$
\boxed{
16\|(D^0)^*D^0\Omega\|^2
\le s^2+4S^2+4tS
=s(t+5S)
\le5s^2.
}
\tag{9}
$$

## 3. 纯有限块的真空核界

令 $P_0$ 为 $\ker D^0$ 的正交投影，作用于该有限物理块，$\Omega$ 为其归一真空。因为
$(D^0)^*D^0\Omega\in(\ker D^0)^\perp$，由 Cauchy–Schwarz，
$$
\begin{aligned}
\frac{s^2}{16}
&=|\langle\Omega,(D^0)^*D^0\Omega\rangle|^2\\
&\le\|(I-P_0)\Omega\|^2\,
\|(D^0)^*D^0\Omega\|^2.
\end{aligned}
$$
结合 (9)，
$$
\boxed{
1-\|P_0\Omega\|^2
\ge\frac{s}{t+5S}
=\frac{t+S}{t+5S}\ge\frac15,
\qquad
\|P_0\Omega\|^2\le\frac45.
}
\tag{10}
$$
这里只声称这个统一上界，不声称 $4/5$ 是纯核投影问题的最优常数。

同式在块外张量恒等后，对任何不依赖该块的 $h$ 给
$\|P_0h\|^2\le(4/5)\|h\|^2$。
例如，若无穷多个两两不交的有限块上各给一个非零复线性行，则它们的共同纯块核为零。证明取对应的相互交换核投影 $P_k$；对固定有限柱 $h$，除有限多个块外，
$$
\left\|\prod_{k=K}^{K+q-1}P_k h\right\|^2
\le(4/5)^q\|h\|^2.
$$
先令 $q\to\infty$，再用柱函数稠密性和投影收缩性。这个纯张量结论本身不把实际 $N_j$ 的核投影替换为纯位核投影。

## 4. 固定低柱测试与远位正交层

回到 (3)，先取固定柱函数 $h$，只依赖低于某个固定 $d$ 的位。最终 $m_n\ge d$。原 $D_n^0$ 只作用于这些位以外，故 (6)、(9) 张量化为
$$
\|D_n^0h\|=\frac{\sqrt{s_n}}2\|h\|,
\qquad
\left\|\frac{(D_n^0)^*D_n^0h}{s_n}\right\|
\le\frac{\sqrt5}{4}\|h\|.
\tag{11}
$$
(7) 还给
$$
\frac{(D_n^0)^*D_n^0h}{s_n}
=\frac14h+w_n(h),
\tag{12}
$$
其中 $w_n(h)$ 是 $h\chi_j$、$h\chi_i\chi_j$ 的有限线性组合，所有出现的位均至少为 $m_n$。

任取另一个固定柱函数 $g$。最终 $h$、$g$ 都不依赖这些远位，于是每个非空远位 Walsh 单项式均有零积分，因而
$\langle w_n(h),g\rangle=0$。由 (11)，$w_n(h)$ 一致有界；再对一般 $g\in H$ 作固定柱逼近，得到
$$
\boxed{
\frac{(D_n^0)^*D_n^0h}{s_n}
\rightharpoonup\frac14h.
}
\tag{13}
$$
这里没有把任意两个仅逐点强收敛的变化因子相乘。弱极限来自准确的零、一、二次 Walsh 分解和统一四阶预算。

## 5. 全部实际 carry 的同源支付

置
$$
K_n=D_n-D_n^0,\qquad
\epsilon_m=\left(\sum_{j\ge m}\eta_j^2\right)^{1/2}\longrightarrow0.
$$
由 (2) 和有限和 Cauchy–Schwarz，
$$
\boxed{
\|K_n\|
\le\sum_{j\in J_n}|b_{n,j}|\eta_j
\le\sqrt{S_n}\,\epsilon_{m_n}.
}
\tag{14}
$$
行长没有进入右端。

测试向量选为同一纯行的 $D_n^0h$。因此实际伴随式只有
$$
\frac{D_n^*D_n^0h}{s_n}
=
\frac{(D_n^0)^*D_n^0h}{s_n}
+\frac{K_n^*D_n^0h}{s_n}.
\tag{15}
$$
后项由 (11)、(14) 满足
$$
\left\|\frac{K_n^*D_n^0h}{s_n}\right\|
\le\frac{\epsilon_{m_n}}2
\sqrt{\frac{S_n}{s_n}}\|h\|
\le\frac{\epsilon_{m_n}}2\|h\|
\longrightarrow0.
\tag{16}
$$
所以
$$
v_n(h):=\frac{D_n^*D_n^0h}{s_n}
\rightharpoonup\frac14h,\qquad
\|v_n(h)\|\le
\left(\frac{\sqrt5}{4}+\frac{\epsilon_{m_n}}2\right)\|h\|.
\tag{17}
$$
没有展开 $D_n^*D_nh$ 并额外引入未经控制的
$(D_n^0)^*K_nh$。式 (15) 是原算子对明确测试向量的准确恒等式，carry 没有被删除。

## 6. 强变化来源的运输与尖锐常数

固定非零柱函数 $h$，设 $x_n\to x$ 强。由 (17) 的一致有界性，
$$
|\langle x_n-x,v_n(h)\rangle|
\le\|x_n-x\|\|v_n(h)\|\longrightarrow0.
$$
再用同一 $v_n(h)$ 的弱极限，
$$
\frac{\langle D_nx_n,D_n^0h\rangle}{s_n}
=\langle x_n,v_n(h)\rangle
\longrightarrow\frac14\langle x,h\rangle.
\tag{18}
$$
内积取第一变量线性。Cauchy–Schwarz 与 (11) 给
$$
\frac{\|D_nx_n\|}{\sqrt{s_n}}
\ge
\frac{2}{\|h\|}
\left|\frac{\langle D_nx_n,D_n^0h\rangle}{s_n}\right|.
$$
故
$$
\liminf_n\frac{\|D_nx_n\|}{\sqrt{s_n}}
\ge\frac{|\langle x,h\rangle|}{2\|h\|}.
\tag{19}
$$
在全部非零柱函数上取上确界，柱函数稠密性使右端上确界恰为 $\|x\|/2$。这证明 (4)。

对于任意固定非零柱 $h$，(11)、(14) 又给
$$
\left|
\frac{\|D_nh\|}{\sqrt{s_n}}-\frac12\|h\|
\right|
\le\epsilon_{m_n}\sqrt{\frac{S_n}{s_n}}\|h\|
\longrightarrow0.
\tag{20}
$$
因此 $1/2$ 确为 (4) 的最优统一常数。例如固定 $h=\Omega$ 已足。

## 7. 准确适用边界

(4) 允许任意复相位以及任意增长行长，足以处理真实远尾线性行的移动强来源。若一个构造要求 $x_n\to x\ne0$，同时要求同一原行残量为 $o(\sqrt{s_n})$，则两项要求不相容。

这没有证明无穷闭一阶行的整个核为零。一个固定无穷行的方程通常只约束完整头尾之和，不能据此假设每个远尾子行都满足 (5)。同样，本文没有给非线性平方根级数的全部复交叉项上界，也不把有限线性行的估计当作原平方根列已经发散。

纯块 (10) 与实际 (4) 是两个分别付清的结论。前者只使用纯物理块核；后者使用原 $N_j$、全部 carry 和明确的强来源量词。普通 ISP、一般场外平方分子及实际根列的正向紧性来源仍未完成。
