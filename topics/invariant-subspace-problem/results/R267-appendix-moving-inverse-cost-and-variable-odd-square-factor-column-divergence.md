# R267 附录：移动逆幂费用与可变奇阶实际平方因子的真空列发散

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：已证明。** 本文先把原 Haar 逆幂的严格超四次下界推广到趋于同一非零向量的移动来源，再将它用于一族具有任意变化的最低奇次数的真实平方近似。对正系数因子，及满足明确次数条件的固定有限 dyadic 相位族，证明实际真空列完整发散。平方仍强*趋于原 $C$；没有从平方费用倒推奇列费用，也不排除其他复系数来源或任意闭根。

## 1. 原模型与移动逆幂下界

固定原 Haar 尾 $C=A^{(m_0)}$，在 $H=L^2(\mathbb Z_2)$ 上写成

$$
(Cf)(y)=a_{v_2(y)}f(y-1),\qquad
a_j=\alpha_{m_0+j},\qquad
-\log\alpha_\ell=\frac{280}{3}16^\ell-90\,8^\ell+300\,2^\ell-\frac{850}{3}.
\tag{1}
$$

采用 [R9 的完整原权与 carry](R9-radial-odometer-and-nilpotent-approximants.md) 及 [R13 的真实幂范数](R13-all-normalized-powers-and-binary-cluster-set.md)：

$$
\beta_r=\|C^r\|=\prod_{j=1}^r a_{v_2(j)},\qquad \beta_0=1.
\tag{2}
$$

$C$ 单射、稠密值域、拟幂零，且 $a_j$ 递减、$a_0<1$。由于
$-\log a_j\le400\,16^{m_0+j}$，按 $v_2(j)$ 计数可取固定 $K=500\,16^{m_0}$ 使

$$
0\le-\log\beta_r\le K r^4\qquad(r\ge1).
\tag{3}
$$

**引理 1（移动来源）。** 若整数 $r_n\to\infty$，$p_n\to p\ne0$ 强收敛，且每个 $p_n\in\operatorname{Ran}C^{r_n}$，则唯一实际原像满足

$$
\boxed{\displaystyle
\frac{\log\|C^{-r_n}p_n\|}{r_n^4}\longrightarrow+\infty.}
\tag{4}
$$

不要求极限 $p$ 属于任何一个 $\operatorname{Ran}C^r$。

**证明。** 取 $2^{k_n}\le r_n<2^{k_n+1}$。固定整数 $L\ge1$，令

$$
E_{k,L}=\{y:y\bmod2^{k+L}<2^k\}.
$$

这是第 $k$ 至 $k+L-1$ 位全为零的柱窗。由有限柱函数的独立性，

$$
\mathbf1_{E_{k,L}}\xrightarrow{\mathrm{WOT}}2^{-L}I.
$$

乘法投影范数不超过一，所以 $p_n\to p$ 还给

$$
\|\mathbf1_{E_{k_n,L}}p_n\|
\longrightarrow2^{-L/2}\|p\|>0.
\tag{5}
$$

写 $C^r f(y)=w_r(y)f(y-r)$，其中
$w_r(y)=\prod_{s=0}^{r-1}a_{v_2(y-s)}$。对 $y\in E_{k_n,L}$，整数
$s=y\bmod2^{k_n+L}$ 满足 $0\le s<2^{k_n}\le r_n$，且
$2^{k_n+L}\mid y-s$。故该真实乘积至少有一个因子不超过 $a_{k_n+L}$，其他因子均不超过一。原平移保 Haar 测度，因此

$$
\|C^{-r_n}p_n\|
=\|p_n/w_{r_n}\|
\ge a_{k_n+L}^{-1}\|\mathbf1_{E_{k_n,L}}p_n\|.
\tag{6}
$$

由 (1)、(5)、$r_n^4<16^{k_n+1}$，

$$
\liminf_n\frac{\log\|C^{-r_n}p_n\|}{r_n^4}
\ge\frac{280}{3}16^{m_0+L-1}.
$$

$L$ 任意，得到 (4)。证毕。

[旧严格超四次费用稿 §4](R267-appendix-quantitative-positive-common-denominator-and-strict-superquartic-inverse-cost.md) 只固定一个属于所有逆幂域的 $p$，并用其逆范数的单调性补齐非 dyadic 指数。这里 $p_n$ 随 $r_n$ 变化，不能使用那个单调性；(6) 直接处理每个原 $r_n$。

## 2. 可变最低奇次数的真实平方近似

取任意正奇整数

$$
v_n=2r_n+1,\qquad r_n\ge0,
$$

以及多项式 $F_n=F_n(C)$，满足：

- 所有非零系数为非负实数，所有次数为偶数，最低次数严格大于 $v_n$；
- $\|F_n\|\le1$ 且 $F_n\to I$ 强*。

这些条件有实际原来源。例如 [正锥共同分母稿](R267-appendix-positivity-preserving-common-powers-and-no-compact-domination.md) 的

$$
F_{m,q}=\frac2{q+2}\sum_{j=m}^{m+q-1}\frac{C^{2^j}}{\beta_{2^j}}
\tag{7}
$$

保留全部 carry，是收缩；令 $m$ 后移、$q$ 增大可在全部固定柱及其伴随上趋于 $I$，并可令 $2^m>v_n$。本节也适用于满足上述两条的其他正系数偶多项式。

取 $0<\delta_n<1$ 且 $\delta_n\to0$，定义

$$
Z_n=(1-\delta_n)F_n+\delta_n C^{v_n}/\beta_{v_n}
=C^{v_n}U_n(C).
\tag{8}
$$

这里除去 $C^{v_n}$ 是准确的多项式除法，
$U_n(0)=\delta_n/\beta_{v_n}>0$。在零点选取正的解析平方根芽，定义实际全域有界算子

$$
Y_n=C^{r_n+1}U_n(C)^{1/2}.
\tag{9}
$$

拟幂零保证该芽演算合法且属于 $\overline{\mathbb C[I,C]}^{\|\cdot\|}$。由 (8)，

$$
\|Z_n\|\le1,\qquad Z_n\to I\ \text{强*},\qquad
\boxed{Y_n^2=CZ_n\longrightarrow C\ \text{强*}.}
\tag{10}
$$

每个 $Y_n$ 单独有界；(10) 不给一致根费用。

## 3. 完整同源正项下界

令 $U$ 为首位字符乘法，$Uf(y)=(-1)^{y\bmod2}f(y)$；则
$UCU=-C$。固定一个非零函数 $p\ge0$，并假设 $Up=p$ 或 $Up=-p$。

置

$$
u_{0,n}=\delta_n/\beta_{v_n},\qquad
V_n=(1-\delta_n)C^{-v_n}F_n.
$$

$V_n$ 是没有常数项的正系数奇多项式，保持函数正锥并且拟幂零。对每个固定 $n$，有算子范数绝对收敛的原级数

$$
Y_n=C^{r_n+1}\sqrt{u_{0,n}}
\sum_{k\ge0}\binom{1/2}{k}u_{0,n}^{-k}V_n^k.
\tag{11}
$$

将 $Y_np$ 投影到与 $C^{r_n+1}p$ 相反的首位奇偶空间，准确留下所有奇 $k$。每个奇 $k\ge1$ 都有
$\binom{1/2}{k}>0$，其余算子保持正锥。因此这个投影的范数不小于它的 $k=1$ 正项范数。计算该项给

$$
\boxed{\displaystyle
\|Y_np\|
\ge\frac{1-\delta_n}{2\sqrt{\delta_n}}\,
\sqrt{\beta_{2r_n+1}}\,
\|C^{-r_n}F_np\|.}
\tag{12}
$$

这里 $C^{-r_n}F_n$ 是实际有界多项式：最低次数条件已付它的存在。没有用形式逆，也没有漏掉 $C^{r_n+1-v_n}=C^{-r_n}$。

若 $r_n\to\infty$，取 $p_n=F_np\to p$，引理 1 与 (3) 表明

$$
\sqrt{\beta_{2r_n+1}}\,
\|C^{-r_n}F_np\|\longrightarrow\infty.
$$

若 $r_n$ 在某子列上有界，则

$$
\|C^{-r_n}F_np\|\ge\|F_np\|/\beta_{r_n},
$$

而这个子列上的有限组 $\beta_{r_n}$、$\beta_{2r_n+1}$ 都严格正；$\delta_n\to0$ 使 (12) 仍趋于无穷。任何假想的有界输出子列，要么含有有界 $r_n$ 子列，要么含有 $r_n\to\infty$ 子列。因此

$$
\boxed{\|Y_np\|\longrightarrow\infty.}
\tag{13}
$$

## 4. 真空及指定实际正分母的列

令 $e_+=\sqrt2\,\mathbf1_{\{y\bmod2=0\}}$。真实首位身份为
$Ce_+=c e_-$，$c=a_0$，且 $\Omega=(e_++e_-)/\sqrt2$。故有固定有界交换单位

$$
F_+=\sqrt2(I+C/c)^{-1},\qquad F_+\Omega=e_+.
\tag{14}
$$

由交换性，$\|Y_n\Omega\|\ge\|Y_ne_+\|/\|F_+\|$。于是

$$
\boxed{\|Y_n\Omega\|\longrightarrow\infty.}
\tag{15}
$$

更一般地，若固定 $P\in C'$ 保持函数正锥，$UPU=P$，且
$Pe_+\ne0$，那么 $p=Pe_+=F_+P\Omega$ 是非零正的首位本征向量。(13) 因而给

$$
\boxed{\|Y_nP\Omega\|\longrightarrow\infty.}
\tag{16}
$$

例如旧[定量正共同分母稿 §§1–2](R267-appendix-quantitative-positive-common-denominator-and-strict-superquartic-inverse-cost.md) 的同一个实际 $P$ 满足全部条件：它单射、保持正锥，有限因子的每个 $C$ 次数都是偶数，强极限也与 $U$ 交换。其正整数幂同样适用。这里没有将 (16) 扩大到不保持正锥或不与 $U$ 交换的其他平坦分母。

## 5. 固定有限 dyadic 相位族

固定 $L\ge1$、$D=2^L$、$\omega=e^{2\pi i/D}$，再假设每个 $F_n$ 的所有次数为 $D$ 的倍数。允许任意变化的
$\zeta_n\in\mu_D$，把 (8) 改为

$$
Z_n=(1-\delta_n)F_n+
\delta_n\zeta_n C^{v_n}/\beta_{v_n}.
\tag{17}
$$

保留同一个 $v_n=2r_n+1$ 及其他假设。仍有真实收缩和 (10)；$U_n(C)^{1/2}$ 可选任一解析支。设 $p\ge0$ 非零且支撑在一个固定低 $L$ 位柱中。

原字符乘法 $U_\omega f(y)=\omega^{y\bmod D}f(y)$ 满足准确关系

$$
U_\omega C U_\omega^*=\omega C.
$$

它在回绕处也成立，因为 $\omega^D=1$。级数第 $k$ 项的输出柱余类是输入余类加
$r_n+1-v_nk$。选取与 $k=1$ 对应的输出余类。由于 $v_n$ 奇、$D$ 为二幂，准确留下

$$
v_n(k-1)\equiv0\pmod D
\quad\Longleftrightarrow\quad k\equiv1\pmod D.
$$

所有留下的 $k$ 都是奇数，故二项式系数为正；相位为
$\zeta_n^{\,1/2-k}$，由 $\zeta_n^D=1$ 可知这些项全同相位。去掉这个单位模标量后，仍是正锥内的和。因此 (12)–(13) 对这个 $p$ 原样成立。

要把它传回真空，令 $e_i^{(L)}=\sqrt D\,\mathbf1_{\{y\bmod D=i\}}$。原 carry 之前的有限列给

$$
C^ie_0^{(L)}=\beta_i e_i^{(L)}
\quad(0\le i<D).
$$

于是

$$
J_L(C)=\sum_{i=0}^{D-1}C^i/\beta_i,\qquad
J_L(C)e_0^{(L)}=\sqrt D\,\Omega.
$$

$J_L(0)=1$，故 $J_L(C)$ 实际可逆；固定算子
$K_L=\sqrt D\,J_L(C)^{-1}$ 满足 $K_L\Omega=e_0^{(L)}$。所以

$$
\boxed{\|Y_n\Omega\|\ge
\|Y_ne_0^{(L)}\|/\|K_L\|\longrightarrow\infty.}
\tag{18}
$$

若固定正锥保持的 $P\in C'$ 与 $U_\omega$ 交换，且
$Pe_0^{(L)}\ne0$，相同论证还给 $\|Y_nP\Omega\|\to\infty$。

仅需上述次数条件最终成立；删去有限个 $n$ 不影响结论。对 (7) 的 dyadic 和，如果最低次数趋于无穷，则每个固定 $D$ 的条件最终成立。特别可覆盖任意一个固定有限 dyadic 相位群中的全序列，不要求相位收敛。

## 6. 准确关闭的来源及未付范围

这给出原 $C$ 上实际有界平方近似族的完整同列费用：即使最低奇阶任意变化，正系数版本及上述固定有限相位版本都不能提供有界真空列，更不能提供真空列的强收敛子列。结论不依赖有限头替换、删 carry、局部模型相似范数或假设未知不变空间有正锥。

仍未覆盖：相位群阶数趋于无穷、一般非 dyadic 相位、不满足精确次数条件的复相位混合、多项式的符号改变，以及不满足 (16)/(18) 假设的其他共同分母。固定 $K_L$ 的费用不能在 $L\to\infty$ 时免费使用。本文也不把这个单因子族的结论搬到既有相容平坦根的全部重叠尾或奇切口。

后继须改变实际平方来源或支付另一同源列；普通 Hilbert ISP 与原任意稳定闭平方根的存在性仍未完成。
