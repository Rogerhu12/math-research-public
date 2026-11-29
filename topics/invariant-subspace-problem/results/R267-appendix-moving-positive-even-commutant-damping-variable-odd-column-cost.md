# R267 附录：任意移动正锥保持偶交换阻尼的可变奇阶根列费用

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted，GPT-6 Astra Pro。

**状态：已证明。** 既有可变奇阶稿只在其第 4 节陈述固定正分母 $P$。本文将那里的逐项原恒等式与其第 1 节已经证明的移动逆幂引理结合，一次覆盖任意移动的、保持函数正锥的偶交换阻尼 $P_n$。不要求 $P_n$ 是同一个 $F_n$ 的函数，也不要求它有非负多项式系数。所有阻尼平方仍强*趋于原 $C$，而真空根列趋于无穷。下界不适用于带符号的两行最小来源。

## 1. 完全相同的原平方来源

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$，以及原真空 $\Omega=1$。记

$$
\beta_k=\|C^k\|,\qquad
c=\alpha_{m_0},\qquad
(Uf)(y)=(-1)^{y\bmod2}f(y).
\tag{1}
$$

这里 $UCU=-C$，$C$ 单射、稠密值域且拟幂零。以下全部来源与
[可变奇阶原稿 §§1–3](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)
相同。

取任意整数 $r_n\ge0$，置 $v_n=2r_n+1$。设 $F_n=F_n(C)$ 是非负实系数的偶多项式，满足

$$
\min\{k:[z^k]F_n(z)\ne0\}>v_n,\qquad
\|F_n\|\le1,\qquad F_n\longrightarrow I\quad\text{强*}.
\tag{2}
$$

这里的最低次数条件是对原完整多项式的要求。它保证下文的 $C^{-v_n}F_n$ 和 $C^{-r_n}F_n$ 都是实际全域有界多项式。

例如原完整 dyadic 行

$$
F_{m,q}=\frac2{q+2}\sum_{j=m}^{m+q-1}
\frac{C^{2^j}}{\beta_{2^j}}
\tag{3}
$$

保留全部 carry，满足原收缩预算；选择 $2^{m_n}>v_n$，并按既刊来源令 $F_{m_n,q_n}\to I$ 强*，即可代入 (2)。本定理的证明只使用 (2)，不把纯 Boolean 行代替 (3)。

令 $0<\delta_n<1$、$\delta_n\to0$，并定义

$$
Z_n=(1-\delta_n)F_n+
 \delta_n\frac{C^{v_n}}{\beta_{v_n}}
 =C^{v_n}V_n(C),\qquad
Y_n=C^{r_n+1}V_n(C)^{1/2}.
\tag{4}
$$

$V_n(0)=\delta_n/\beta_{v_n}>0$；平方根是这个正常数处的解析芽。每个 $Y_n$ 是实际有界交换子，且

$$
Y_n^2=CZ_n,\qquad
\|Z_n\|\le1,\qquad Z_n\longrightarrow I\quad\text{强*}.
\tag{5}
$$

## 2. 移动阻尼的条件与结论

设每个 $P_n$ 都是全 $H$ 上的有界算子，并满足

$$
P_nC=CP_n,\qquad UP_nU=P_n,\qquad
P_n\{f\ge0\}\subset\{f\ge0\},
\tag{6}
$$

$$
\sup_n\|P_n\|<\infty,\qquad P_n\Omega\longrightarrow\Omega.
\tag{7}
$$

(6) 中的正性是保持函数正锥，**不是** Hilbert 空间中的正自伴性。没有要求 $P_n$ 单射、可逆，或预先具有任何平方分子。

**定理 1。** 在 (1)–(7) 下，实际阻尼根满足

$$
\boxed{\|Y_nP_n\Omega\|\longrightarrow\infty.}
\tag{8}
$$

同时

$$
P_n\longrightarrow I\quad\text{强*},\qquad
(P_nY_n)^2=CP_n^2Z_n\longrightarrow C\quad\text{强*}.
\tag{9}
$$

因此即使这些阻尼平方仍给同一个原 $C$ 的强*近似，根的真空列也没有有界子列。

### 2.1 从真空到固定首位来源

原 $\Omega$ 对 $C$ 循环，见
[R16](R16-cyclic-infinite-product-vectors.md)。
由 $P_nC=CP_n$，

$$
P_np(C)\Omega=p(C)P_n\Omega\longrightarrow p(C)\Omega
$$

对每个固定多项式 $p$ 成立。结合 (7) 的一致范数界及循环性，得到 $P_n\to I$ 强。

原 R24 及
[首位符号来源](R12-appendix-first-bit-gauge-zero-divisors-and-single-forward-column-hyperinvariants.md)
的全交换子对称性给同一个原共轭 $J$ 下 $P_n^*=JP_nJ$。所以也有 $P_n^*\to I$ 强。这里使用的是全 $C'$ 的 $J$ 对称性，不使用 Hilbert 正性。

令

$$
e_+=\sqrt2\,\mathbf1_{\{y\bmod2=0\}},\qquad
F_+=\sqrt2(I+C/c)^{-1}.
\tag{10}
$$

原首位关系给 $F_+\Omega=e_+$，而 $F_+$ 是固定有界交换单位，见可变奇阶原稿 (14)。于是

$$
p_n=P_ne_+\longrightarrow e_+,\qquad
p_n\ge0,\qquad Up_n=p_n.
\tag{11}
$$

再由 (2) 与一致有界性，

$$
s_n:=F_np_n\longrightarrow e_+\ne0.
\tag{12}
$$

最低次数条件准确给出 $s_n\in\operatorname{Ran}C^{r_n}$，因为

$$
s_n=C^{r_n}\bigl((C^{-r_n}F_n)p_n\bigr).
\tag{13}
$$

这里没有要求 $p_n$ 自身处于这个逆幂域。

### 2.2 原正项下界可以逐个使用移动的 $p_n$

可变奇阶原稿 (11)–(12) 的证明是对每个 $n$ 的实际范数收敛级数逐项取首位投影。它只要求所代入的向量非负且是首位本征向量，并不在这一步要求向量独立于 $n$。因此 (11) 可直接代入同一个原身份，得到

$$
\|Y_np_n\|
\ge
\frac{1-\delta_n}{2\sqrt{\delta_n}}\,
\sqrt{\beta_{2r_n+1}}\,
\|C^{-r_n}s_n\|.
\tag{14}
$$

本文不重新证明那项展开：奇数项的二项式系数及所有原算子均保正，故它是完整级数内的下界，没有截去 carry 或其他可能抵消的复项。

若某子列 $r_n\to\infty$，(12)–(13) 满足原稿第 1 节移动来源引理的全部假设，所以

$$
\frac{\log\|C^{-r_n}s_n\|}{r_n^4}\longrightarrow+\infty.
\tag{15}
$$

原稿 (3) 又给固定 $K=500\,16^{m_0}$ 下

$$
-\log\beta_k\le Kk^4.
$$

故 (15) 严格压过 $\frac12K(2r_n+1)^4$，从而 (14) 的右端趋于无穷。

若某子列的 $r_n$ 有界，则

$$
\|C^{-r_n}s_n\|\ge \|s_n\|/\beta_{r_n}.
\tag{16}
$$

这个子列涉及的有限组 $\beta_{r_n}$ 和 $\beta_{2r_n+1}$ 均严格正；(12) 与 $\delta_n\to0$ 仍使 (14) 趋于无穷。任意假想的有界输出子列必包含以上两种子列之一，故全序列 $\|Y_np_n\|\to\infty$。

最后 $P_n$ 和 $Y_n$ 都与固定 $F_+$ 交换，因此

$$
Y_np_n=F_+Y_nP_n\Omega,\qquad
\|Y_nP_n\Omega\|
\ge\frac{\|Y_np_n\|}{\|F_+\|}.
\tag{17}
$$

得到 (8)。

每个 $P_n$ 与 $Y_n$ 交换，因为 $Y_n$ 属于 $C$ 的范数闭解析演算；(9) 的精确平方式因此合法。$P_n^2Z_n\to I$ 强* 由已经支付的各强*收敛及一致有界性得到。定理证毕。

## 3. 固定有限相位群也允许移动阻尼

固定 $D=2^L$，$L\ge1$，并设 (2) 中每个 $F_n$ 的次数最终全为 $D$ 的倍数。将 (4) 的第二项改成

$$
\delta_n\zeta_n C^{v_n}/\beta_{v_n},
\qquad \zeta_n^D=1,
\tag{18}
$$

其中 $\zeta_n$ 可任意变化。现在将 (6) 的偶性加强为 $P_nU_\omega=U_\omega P_n$，其中
$U_\omega f(y)=\omega^{y\bmod D}f(y)$、$\omega=e^{2\pi i/D}$；其余保持 (6)–(7)。

取原固定柱 $e_0^{(L)}=\sqrt D\,\mathbf1_{\{y\bmod D=0\}}$。
已有固定交换单位 $K_L$ 满足 $K_L\Omega=e_0^{(L)}$。
因此 $P_ne_0^{(L)}\to e_0^{(L)}$，且每项非负、支撑在同一个柱中。原稿第 5 节的余类抽取逐项适用：留下 $k\equiv1\pmod D$，全部二项式系数为正，全部相位相同。于是仍得到 (14)，只是把 $e_+$ 换成 $e_0^{(L)}$。

原移动逆幂引理与有界 $r_n$ 子列论证完全相同，最后使用固定 $K_L$ 运输到 $\Omega$。所以 (8)–(9) 仍成立。这里 $D$ 固定，不声称 $K_L$ 的费用在 $L\to\infty$ 时一致。

## 4. 新增范围与实际未付输入

旧稿已经覆盖其所述的固定正分母。本篇新增的是所有满足 (6)–(7) 的移动正锥保持偶交换子，不限其表达式、次数或是否在同一个 $F_n$ 的单变量演算中。由同一个 $F_n$ 构造的非负系数收缩阻尼，只有在同时满足 (7) 时才是本定理的特例。若本篇的 $P_n$ 固定为一个 $P$，则 (7) 要求 $P\Omega=\Omega$，由循环性即为 $P=I$；这里没有把旧任意固定分母的范围误并入该趋恒等条件。

例如，一个实际强连续的正锥保持半群若逐项与 $C,U$ 交换，并且在 $t_n\downarrow0$ 时一致有界，则 $P_n=S(t_n)$ 满足本定理。只有已经支付这些具体条件的半群才能如此代入；不将任意正半群、非偶来源或未知普通不变空间的限制自动列入。

原两行端点最小化允许一般复来源，其正负部分可以发生完整抵消。(14) 使用的正项比较不控制那种来源，也不排除一般非正的共同阻尼、全交换子中的其他平方分子或任意稳定闭平方根。慢 $\delta$ 与移动最低次数同阶的真实联合来源仍须另付；普通 Hilbert ISP 没有由本推论完成。
