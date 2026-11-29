# R267 附录：两个实际标量头的完整接合与任意头长、常数速率及相位的复 Schur 阻尼排除

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 本文闭合指定原正行平方因子与复 Schur 阻尼的整个移动输入类。头起点 $m$、最低奇次数 $v<2^m$、常数项模 $\delta\in(0,1/2]$ 及任意单位复相位均可任意变化。对每个保持原真空的 Schur 函数 $g$，同一实际根列 $g(F)Y\Omega$ 都发散。证明按实际最低叶比率分两种情况；短头系数与完整根芽的相同部分由精确消失阶支付，最终仍在完整原 $C$ 上恢复列。结论不扩展到其他平方因子、其他分母或任意闭稳定根，普通 ISP 仍未完成。

## 1. 原对象与要闭合的量词

固定原 Haar 尾 $C=A^{(m_0)}$。沿用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的
$$
a_j=\alpha_{m_0+j},\qquad
\beta_n=\prod_{i=1}^n a_{v_2(i)},\qquad
N_j=C^{2^j}/\beta_{2^j},\qquad
W_0=16^{m_0}.
$$
令
$$
M=2^m,\quad m\ge1,\quad q\ge4,\quad
J=m+q-1,\quad \alpha=\frac2{q+2},
$$
$$
v=2r+1<M,\quad e=M-v,\quad
0<\delta\le1/2,\quad |\zeta|=1,\quad
t=\log(1/\delta),\quad b=1-\delta,\quad a=\delta\zeta/\beta_v.
$$
目标始终是
$$
\mathfrak F(z)=\alpha\sum_{j=m}^Jz^{2^j}/\beta_{2^j},
\quad F=\mathfrak F(C),
\quad
Y=C^{r+1}(aI+bC^{-v}F)^{1/2}.
\tag{1}
$$
$C^{-v}F$ 是正指数多项式，根取非零常数 $a$ 处的任一实际解析芽；两个选择只相差整体符号。

令 $g\not\equiv0$ 为 Schur 函数。按 [实际 Poisson 比较](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，将其全部模不超过 $1/2$ 的零点组成首一多项式 $p$，记
$$
d=\deg p,\qquad g=pu,\qquad \mathcal M=\mathcal M(g).
$$
于是原标量函数为
$$
f(z)=p(\mathfrak F(z))\,z^{r+1}
\bigl(a+bz^{-v}\mathfrak F(z)\bigr)^{1/2},
\qquad f(C)=p(F)Y.
\tag{2}
$$
沿任意 $q\to\infty$ 且 $g(F)\Omega\to\Omega$ 的序列，已付结论是
$$
d=o(\sqrt q),\qquad \mathcal M=o(\sqrt q).
\tag{3}
$$
[混合头尾的全空间逆费用](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md) 同时给
$$
\|g(F)Y\Omega\|\ge4^{-H}e^{-8\mathcal M}\|p(F)Y\Omega\|,
\qquad H\le2q.
\tag{4}
$$

定义同一个最低叶比率
$$
c=\alpha/\beta_M,\qquad
\lambda=\frac{bc}{|a|}>0,\qquad
\omega=\frac{\log\lambda-\log16}{e}.
\tag{5}
$$
$\omega$ 可以为负；下面的小比率情况保留这一可能。

## 2. 一个原权比较，同时控制常数项和最低叶

记
$$
w_j=-\log\beta_{2^j},\qquad w_v^{\rm full}=-\log\beta_v.
$$
[真实高叶运输稿 §2](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 已从原确切权支付
$$
w_j\le100W_0\,16^j,\qquad
-\log a_j\ge80W_0\,16^j\quad(m_0+j\ge3).
\tag{6}
$$
另需一个适用于所有 $m\ge1$ 的粗界：
$$
-\log a_m\ge50W_0\,16^m.
\tag{7}
$$
这是原公式
$$
-\log\alpha_n=\frac{280}{3}16^n-90\,8^n
+300\,2^n-\frac{850}{3}
$$
的直接推论：$n=1$ 给 $1090>50\cdot16$；$n\ge2$ 时，除以 $16^n$ 后即使去掉正项 $300/8^n$，也严格大于 $50$。

因为 $v=M-e<M$，原最后 $e$ 个权的反转给
$$
\frac{\beta_M}{\beta_v}=a_m\beta_{e-1}.
$$
所以
$$
w_m-w_v^{\rm full}\ge-\log a_m,\qquad
\boxed{w_m\le2(w_m-w_v^{\rm full}).}
\tag{8}
$$
由 (5) 又准确有
$$
\boxed{
\frac te+\frac{w_m-w_v^{\rm full}}e
=\omega+\frac{\log[16/(b\alpha)]}{e}.
}
\tag{9}
$$
左端两项都非负，且 $b\alpha\ge1/(q+2)$。因此一个上界同时控制 $t/e$ 和实际最低叶每单位次数的价格；不需要把 $m$ 与 $q$ 先作比较。

## 3. 固定一个依赖 $d,q$ 的短标量头

置
$$
\ell=\left\lceil\log_{16}((q+2)^2)\right\rceil,\qquad
k=m+d+3+\ell,\qquad V_k=W_0\,16^k.
\tag{10}
$$
由 (3)，对充分大 $q$，
$$
k\le J-1,\qquad k-m+1=d+4+\ell\ge d+4.
\tag{11}
$$
同时
$$
V_k\ge W_0\,16^{m+d+3}(q+2)^2.
\tag{12}
$$
该短头保留原系数 $\alpha=2/(q+2)$，绝不按它自己的位数重新归一化。

令
$$
\mathfrak F_0(z)=\alpha\sum_{j=m}^{k}z^{2^j}/\beta_{2^j},
$$
$$
f_0(z)=p(\mathfrak F_0(z))\,z^{r+1}
\bigl(a+bz^{-v}\mathfrak F_0(z)\bigr)^{1/2}.
\tag{13}
$$
这是另一个实际解析芽，但只用来恢复 (2) 的一段完全相同的系数。事实上
$$
\operatorname{ord}_0(\mathfrak F-\mathfrak F_0)=2^{k+1}.
$$
平方根差商恒等式
$$
\sqrt{a+bz^{-v}\mathfrak F}
-\sqrt{a+bz^{-v}\mathfrak F_0}
=
\frac{bz^{-v}(\mathfrak F-\mathfrak F_0)}
{\sqrt{a+bz^{-v}\mathfrak F}
+\sqrt{a+bz^{-v}\mathfrak F_0}}
$$
的两根取相同常数支，分母常数项为 $2\sqrt a\ne0$。多项式差 $p(\mathfrak F)-p(\mathfrak F_0)$ 也含因子 $\mathfrak F-\mathfrak F_0$。故
$$
\boxed{\operatorname{ord}_0(f-f_0)\ge2^{k+1}-r.}
\tag{14}
$$
特别取
$$
T=2^{k+1}-M-1,
\tag{15}
$$
则 $T<2^{k+1}-r$，所以
$$
\boxed{f_j=(f_0)_j\quad(0\le j\le T).}
\tag{16}
$$
(14)–(16) 是完整原标量恒等式，没有在原算子上删 carry 后声称范数相近。

## 4. 大比率情况：短头双圆给原系数

先假设
$$
\boxed{\omega\ge1600W_0\,8^k.}
\tag{17}
$$
在 (13) 中写
$$
\mathfrak F_0(z)=cz^M(1+\mathcal H_0(z)),\qquad
R=e^{-\omega/2}.
$$
与 [最低叶双圆稿 §§2–4](R267-appendix-lowest-leaf-two-circle-long-truncation-and-near-odd-root-column-cost.md) 相同的逐叶估计给
$$
\max_{|z|\le R}|\mathcal H_0(z)|
\le\frac1{16(d+1)},\qquad
\max_{|z|=R}|\mathfrak F_0(z)|<1/4.
\tag{18}
$$
具体地，第 $j>m$ 项的对数不超过
$$
100W_0\,16^j-\frac\omega2(2^j-M)
\le-300W_0\,2^{3k+j}.
$$
和只涉及 $j\le k$；(10)–(12) 足以支付其对 $d$ 的界。$\alpha$ 在这些相对误差中完全约掉，故仍是原 $\alpha$。

取 $\rho_0=e^{-\omega}$。以同一个 $p$ 的零点模选择
$$
\rho_0\le\rho\le2^{1/M}\rho_0
$$
使 $c\rho^M$ 离所有零点模至少
$c\rho_0^M/[4(d+1)]$。则
$$
\tau_0=\log(1/\rho)\ge3\omega/4.
$$
整个多项式
$$
Q_0(z)=z\,p(\mathfrak F_0(z))^2
[b\mathfrak F_0(z)+az^v]
$$
在 $\rho$ 圆内有奇数个零。这里任意相位完全保留：
$$
\frac{|a|\rho^v}{bc\rho^M}
=\frac1{\lambda\rho^e}\le\frac1{16},
$$
所以 Rouché 比较只使用模，不使用 $a$ 为正。外圆的相同估计也只含 $|a|$。与前稿完全相同，令
$$
N=1+M(2d+1),\qquad
A_0=\frac{c^{2d+1}}
{2^{2d+2}[8(d+1)]^{2d}},
$$
便有
$$
|Q_0(z)|\ge A_0\rho^N\quad(|z|=\rho),\qquad
\max_{|z|=R}|Q_0(z)|\le3cR^{M+1}.
\tag{19}
$$
这里的奇零数圆不是根芽的解析圆。证明只比较多项式平方与整个 $Q_0$。

现在使用 (15) 的较长 $T$，而非前稿的 $2^k-1$。由
$k-m+1\ge d+4$，
$$
T\ge4N,\qquad
T\ge\frac{29}{16}2^k,\qquad
\omega T\ge2900V_k.
\tag{20}
$$
因为 $c\ge\alpha$，前稿外圆尾中需要的两个费用分别至多为
$10(q+2)^2$ 与 $10(q+2)^2+k+4$；由 (12)，它们都小于 $V_k$。于是外圆 Cauchy 尾及内圆 Rouché 论证原样给
$$
\max_{0\le j\le T}|(f_0)_j|
\ge
\exp(\omega T/4)\sqrt{\frac{A_0}{8(T+1)}}.
\tag{21}
$$
原系数 $\alpha$ 所带的 $\log q$ 已由 (12) 支付，不是以短头的新归一化代替。

新的物理位置 (15) 还给精确反转：
$$
\boxed{
\beta_T=\frac{\beta_{2^{k+1}-1}}{\beta_M}.
}
\tag{22}
$$
从 $2^{k+1}-M$ 到 $2^{k+1}-1$ 的 $M$ 个真实权，与 $\beta_M$ 的各因子恰好反序一致。由 (6)，
$$
\log\beta_T
=-w_{k+1}-\log a_{k+1}+w_m
\ge-320V_k.
\tag{23}
$$
结合 (20)–(23)，以及 (16)，某个 $j_*\le T$ 满足
$$
\begin{aligned}
\log(|f_{j_*}|\beta_{j_*})
&\ge\omega T/4-321V_k\\
&\ge\omega T/8+40V_k.
\end{aligned}
$$
即
$$
\boxed{|f_{j_*}|\beta_{j_*}\ge
\exp(\omega T/8+40V_k).}
\tag{24}
$$
这已经是完整原函数 $f$ 的系数；后面不再以 $f_0(C)$ 替换目标。

## 5. 大比率情况下，原全行的最后尾费用

对完整 (2) 定义合法根芽圆周
$$
\tau=
\max_{m\le j\le J}
\frac{t+\log8+\log(\beta_v/\beta_{2^j})}{2^j-v},
\qquad \sigma=e^{-\tau}.
\tag{25}
$$
由 (9)，$t/e\le\omega+\log[16(q+2)]$。对 $j>m$，
$$
\frac{w_j}{2^j-v}\le200W_0\,8^j.
$$
第 $m$ 项则可由 (5) 直接计算。因此
$$
\boxed{\tau\le\omega+220W_0\,8^J.}
\tag{26}
$$
(26) 包含所有被短头省略的高叶；不以 (18) 控制它们。

这个原圆周满足 $\sigma^{-v}\mathfrak F(\sigma)\le |a|/4$，根芽因相对扰动模小于 $1/4$ 而在整盘全纯，并给
$$
M_\sigma\le2e^{(d+1)w_v^{\rm full}},\qquad
\sum_{j\ge0}\beta_j\sigma^{-j}
\le6e^{2W_0^{-1/3}\tau^{4/3}}.
$$
选最小整数 $L\ge J+1$，使
$$
W_0\,16^L\ge
\log72+(d+1)w_v^{\rm full}
+\tau+4W_0^{-1/3}\tau^{4/3}+1.
\tag{27}
$$
[原物理列恢复与完整截断](R267-appendix-actual-dyadic-residue-tail-column-recovery-and-analytic-cutoff-cost.md) 给
$$
\|f(C)-f(C_L)\|\le e^{-1},
$$
并由 (24) 得
$$
\boxed{
\|p(F)Y\Omega\|
\ge
\exp\left(\omega T/8+40V_k-\frac32L\log2\right)-e^{-1}.
}
\tag{28}
$$

原全行的较大起点只以对数恢复费出现。由 (26)、
$w_v^{\rm full}\le100W_0\,16^m$，可取
$$
\boxed{
L\le2J+7+\log_{16}(d+2)
+\frac43\log_{16}(\omega+2).
}
\tag{29}
$$
确切地，(27) 右端除以 $W_0$ 后不超过
$16^5(d+2)16^J(\omega+2)^{4/3}$；取上整并与 $J+1$ 合并即得。

由 (12)，$V_k/(m+q)\to\infty$ 对任意移动 $m\ge1$ 一致成立：可用
$16^m\ge m+1$ 与
$m+q\le(m+1)(q+1)$。又 (29) 的 $\omega$ 费用仅为
$\frac12\log(\omega+2)$，由 (20) 的 $\omega T/8$ 直接压住。
因此 (28) 在付掉 (4) 后仍趋于无穷。这个结论不限制 $m$ 的增长，也不限制 $\delta$ 的速度。

## 6. 小比率情况：完整高叶的所有有限门自动支付

现在假设
$$
\omega<1600W_0\,8^k.
\tag{30}
$$
由 (9)、$b\alpha\ge1/(q+2)$、$e\ge1$，以及
$\log[16(q+2)]\le W_0\,8^k$，
$$
\boxed{
t/e\le1601W_0\,8^k,\qquad
w_m/e\le3202W_0\,8^k.
}
\tag{31}
$$
第二式使用 (8)。所以 (31) 即使 $\omega<0$ 也成立。

现在应用 [完整高叶标量运输稿 §§3–7](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 的有限条件，而不使用其原来的 $m/q$ 渐近限制。

先明确该有限门对复 $a$ 的延伸，避免暗用其正系数假设。其低头乘子为
$A(z)=a+bz^{-v}F_{\rm lo}(z)$。令 $B$ 仍按原有限门定义，则
$$
\sum_{j=0}^{s_0}|[z^j](A/b)|\le B,
\qquad
\sum_{j=0}^{s_0}|[z^j](A/b)^h|\le B^h
\quad(h\ge1),
$$
因为 $|a|/b\le\beta_v^{-1}$，其余系数的绝对和与原稿相同。Catalan 恢复式是交换代数恒等式，不依赖相位；其最低项的模为 $\sqrt{|a|}$。因此其选定低系数下界成立。全部非canonical 单词原本就用绝对值求和，所需
$|(b/a)^j|\le\delta^{-j}$ 也不变。最后的原解析圆周使用
$|a|/4$，物理 $\beta$ 则未改变。故原有限结论逐项保留，只将中间的 $\sqrt a$ 范数改为 $\sqrt{|a|}$；不需要任何有限相位或 gauge 假设。

为避免与短头 $k$ 混淆，记该有限门为
$$
h=2d+2,\quad j_{\rm hi}=m+q-h,\quad
W_{\rm hi}=W_0\,16^{j_{\rm hi}},\quad
Q=\left\lfloor2^{J+1}/e\right\rfloor.
$$
其条件 $m_0+j_{\rm hi}\ge3$、
$2^{j_{\rm hi}}>hv$ 最终由 $d=o(\sqrt q)$ 支付。

其最低叶条件的比率由 (31) 控制为
$$
\frac{w_m/e}{25W_0\,8^{j_{\rm hi}}}
\le\frac{3202}{25}\,
8^{\,3d+5+\ell-q}\longrightarrow0.
\tag{32}
$$
这里 $k-j_{\rm hi}=3d+5+\ell-q$；$m$ 已完全消去。

同一有限门的全部根级数常数项费用满足
$$
\boxed{
\frac{Qt}{W_{\rm hi}}
\le1601\,
2^{-3q+11d+17+3\ell}
\longrightarrow0.
}
\tag{33}
$$
这是直接代入 $Q\le2^{J+1}/e$ 和 (31)；不减少根级数的阶数，也不丢弃重复叶。

其余费用也一致趋于零。该稿的低系数预算 $B$ 满足
$$
\log B\le100\,16^{m_0+m}(d+2)^4+\log3,
$$
故
$$
\frac{(d+2)\log B}{W_{\rm hi}}
\le100(d+2)^5\,16^{-q+h}+o(1)\to0.
\tag{34}
$$
$Q/W_{\rm hi}\to0$；$\log(Q+1)\le(J+2)\log2$，其除以
$W_{\rm hi}$ 也对全部 $m\ge1$ 趋零。Catalan 逆费
$\log K_d=O(d^2+d\log(d+1))$ 和 $h\log(1/\alpha)$ 的费用同样被
$16^{q-h}$ 压住。

因此该稿的完整有限量
$$
\begin{aligned}
\mathcal E={}&Q(t+\log2)+\log(Q+1)+d\log(3/2)\\
&+\log(2K_d)+(d+2)\log B+h\log(1/\alpha)
\end{aligned}
$$
满足 $\mathcal E/W_{\rm hi}\to0$，最终严格小于 $30$。所有有限门均已支付，得到同一个原列的
$$
\|p(F)Y\Omega\|
\ge
2^{-3(J+4)/2}e^{50W_{\rm hi}}
-e^{-50000W_0\,16^J}.
\tag{35}
$$
(35) 的真实全尾恢复已经在引用定理内完成。再付掉 (4)，右端仍趋于无穷，且没有任何 $m/q$ 条件。

## 7. 完整量词结论

**定理。** 固定原 Haar 尾 $C=A^{(m_0)}$。取任意序列
$$
q_n\to\infty,\qquad m_n\ge1,\qquad
v_n=2r_n+1<2^{m_n},\qquad
0<\delta_n\le1/2,\qquad |\zeta_n|=1.
$$
用 (1) 定义原 $F_n,Y_n$。允许 Schur 函数 $g_n$ 依赖全部这些参数，并在它们之后任意选择。若
$$
g_n(F_n)\Omega\longrightarrow\Omega,
$$
则
$$
\boxed{\|g_n(F_n)Y_n\Omega\|\longrightarrow\infty.}
\tag{36}
$$
不要求 $\delta_n$ 单调，不要求相位属于 dyadic 群或收敛，不要求 $m_n/q_n$ 有界，不要求低复零点离开 $0$，也不限制它们的碰撞。

证明由 (3) 先固定同一 $d_n,\mathcal M_n$。每个充分大的指标必属于 (17) 或 (30)；两种情况分别由 §5、§6 给同一原列趋于无穷。整个二分不改变 $g_n$、$p_n$、$F_n$ 或 $Y_n$，所以给全序列而非逐源另选的子序列结论。

在原平方近似应用中若再保 $\delta_n\to0$、$F_n\to I$ 强*，仍有
$$
Y_n^2=C\bigl[(1-\delta_n)F_n+
\delta_n\zeta_n C^{v_n}/\beta_{v_n}\bigr]\to C
\quad\text{强*}.
$$
(36) 与这条平方收敛同时成立。它关闭的是借同一个 $F_n$ 的 Schur 阻尼获得有界或强紧根列的这整个方案。

## 8. 后继原输入的边界

本稿补的是此前的真实标量运输缺口，并同时移除了相位限制；不是只重新证明正系数阻尼、固定相位或某个预选 $\delta$ 的特例。大比率情况只截取完全相同的标量系数，最后恢复原全行；小比率情况对全部根阶和所有低位拆分求和。原平方恒等式、正常数根芽、全部 carry、同一多项式及全空间 unit 费用始终保留。

被关闭的正行平方因子仍是 (1)。改变原正行或加入多个独立复项的平方因子、其他结构的无限相位来源、不是同一 $F_n$ 函数的原分母、非 Schur 的无界来源以及任意稳定闭根均不由本文排除。普通 Hilbert ISP 尚未完成，后继应转向这些仍未付的真实输入。
