# R267 附录：同一正块的全部正系数收缩阻尼仍不能控制实际根列

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整证明。** 本文允许阻尼函数随当前原块与根列任意调整，系数支持也可无穷。只要它是同一个正块的非负系数收缩函数，且保留真空，其实际根列仍发散。平方仍然强收敛到原 $C$。这比只研究无阻尼列或固定公共分母多包含一个实际自适应来源类；结论不适用于复系数 Schur 函数或独立复相位块。

## 1. 同一原块、奇阶因子与阻尼

沿用 [可变最低奇次数原平方因子](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md) 的原 Haar 尾 $C=A^{(m_0)}$。记
$$
a_j=\alpha_{m_0+j},\qquad c=a_0,\qquad
\beta_k=\prod_{\ell=1}^k a_{v_2(\ell)},\qquad
N_j=C^{2^j}/\beta_{2^j}.
$$
固定 $m_0\ge0$。以下 $m=m_n\ge1$、$q=q_n\to\infty$，并置
$$
J=m+q-1,\qquad D=2^m,\qquad
F=\frac2{q+2}\sum_{j=m}^{J}N_j.
\tag{1}
$$
每个 $n$ 再取
$$
v=2r+1<D,\quad r\ge0,\qquad
0<\delta=\delta_n\longrightarrow0.
$$
定义实际多项式及其规范解析根
$$
\begin{aligned}
Z&=(1-\delta)F+\frac{\delta}{\beta_v}C^v=C^vU,\\
U&=\frac{\delta}{\beta_v}I+(1-\delta)C^{-v}F,\\
Y&=C^{r+1}U^{1/2}.
\end{aligned}
\tag{2}
$$
$C^{-v}F$ 在这里表示明确的多项式
$$
\frac2{q+2}\sum_{j=m}^{J}\frac{C^{2^j-v}}{\beta_{2^j}},
$$
没有应用一个域未付的逆。所有指数为正。$U$ 的常数项为正，$U^{1/2}$ 取此正常数上的解析平方根芽。$C$ 拟幂零保证同一解析函数演算合法，且
$$
Y^2=CZ,\qquad \|Z\|\le1,\qquad Z\longrightarrow I\text{ 强*}.
\tag{3}
$$

允许任意随 $n$ 变化的函数
$$
g_n(z)=\sum_{p=0}^{\infty}\lambda_{n,p}z^p,\qquad
\lambda_{n,p}\ge0,\qquad
\sum_{p\ge0}\lambda_{n,p}\le1,
\tag{4}
$$
并置
$$
G_n=g_n(F_n).
$$
有限多项式包含在 (4) 内；无穷情形的算子级数在范数中绝对收敛。只假设
$$
G_n\Omega\longrightarrow\Omega.
\tag{5}
$$

**定理 1。** 在上述全部量词下，
$$
\boxed{\|G_nY_n\Omega\|\longrightarrow\infty.}
\tag{6}
$$
与此同时，
$$
\boxed{
G_n\longrightarrow I\text{ 强*},\qquad
(G_nY_n)^2=C\,G_n^2Z_n\longrightarrow C\text{ 强*},\qquad
\|(G_nY_n)^2\|\le\|C\|.
}
\tag{7}
$$
所以同一个完整平方预算与 (6) 同时成立。

## 2. 保留真空迫使低阻尼次数仍有真实系数

由 [R13 §§2–3](R13-all-normalized-powers-and-binary-cluster-set.md)，
$$
\|N_j-E_j\|=\eta_j:=a_{j+1}/a_j.
$$
令 $\varepsilon_m=\sum_{j\ge m}\eta_j$。原权给
$\eta_j\le e^{-770\,16^{m_0+j}}$，特别 $\varepsilon_m<1/4$。

在 $q$ 个纯物理位上，$\sum_{j=m}^JE_j$ 从占据数 $h$ 层升到 $h+1$ 层。其层间范数至多
$\sqrt{(q-h)(h+1)}\le(q+1)/2$：对每个输出子集用 Cauchy–Schwarz，再按输入子集计数即可。因此
$$
\|F\|\le\frac{q+1+2\varepsilon_m}{q+2}
\le1-\frac1{2(q+2)}.
\tag{8}
$$
这是原 $F$ 的严格收缩界，已经包含全部 carry。

当 $q\ge4$、$p>\lfloor q/2\rfloor$ 时，
$$
\|F^p\|
\le\exp\left(-\frac{p}{2(q+2)}\right)
\le e^{-1/6}=:\rho<1.
\tag{9}
$$
由 (4)，
$$
\begin{aligned}
\|G_n\Omega\|
&\le\sum_{p\ge0}\lambda_{n,p}\|F_n^p\|\\
&\le1-(1-\rho)
\sum_{p>\lfloor q_n/2\rfloor}\lambda_{n,p}.
\end{aligned}
$$
结合 (5)，
$$
\sum_{p>\lfloor q_n/2\rfloor}\lambda_{n,p}\to0,
\qquad
\sum_{0\le p\le\lfloor q_n/2\rfloor}\lambda_{n,p}\to1.
\tag{10}
$$
第二式还用了 $\sum_p\lambda_{n,p}\ge\|G_n\Omega\|\to1$。

所以最终可为每个 $n$ 选择一个实际次数 $p=p_n$，满足
$$
0\le p\le\lfloor q/2\rfloor,\qquad
\lambda_{n,p}\ge\frac1{q+2}.
\tag{11}
$$
确切地，(10) 使低部总系数至少 $1/2$，而其项数为
$\lfloor q/2\rfloor+1$。后文始终使用 (11) 选出的同一原系数，不把 $G_n$ 改成一个单项式。

## 3. 原根级数与首位同号投影

设
$$
e_+=\sqrt2\,\mathbf1_{\{\text{首位为 }0\}}.
$$
令 $\Pi_\epsilon$ 为首位等于 $\epsilon\in\{0,1\}$ 的乘法投影。由于 $F$ 只含偶次 $C$，$F$ 和 $G$ 都保持首位奇偶。

将 (2) 的解析根写成范数绝对收敛的级数：
$$
Y=\sqrt{\frac{\delta}{\beta_v}}\,
C^{r+1}
\sum_{k=0}^{\infty}
\binom{1/2}{k}
\left(\frac{(1-\delta)\beta_v}{\delta}C^{-v}F\right)^k.
\tag{12}
$$
收敛来自括号中多项式的谱半径为零，不要求其算子范数小于一。

第 $k$ 项作用于 $e_+$ 后的首位奇偶为 $r+1-k$。所以 $\Pi_{r\bmod2}$ 恰保留奇数 $k$。对每个奇数 $k\ge1$，
$\binom{1/2}{k}>0$；其实际幂
$C^{r+1-vk}F^k$ 仍是非负系数、非负整数幂的原 $C$ 多项式。于是
$$
\Pi_{r\bmod2}GYe_+
$$
是非负函数的范数收敛和。可以保留其中任何一项及任何一条原 dyadic 叶路径作点态下界。这个论证使用 (4) 的非负系数；复系数阻尼不能沿用。

原首位公式还给有界交换单位
$$
F_+=\sqrt2\,(I+C/c)^{-1},\qquad F_+\Omega=e_+.
\tag{13}
$$
例如在首位分解中，$(I+C/c)e_+=\sqrt2\,\Omega$；逆由 $C$ 拟幂零给出。记 $C_+=\|F_+\|$。因为 $F_+$ 与同一 $G,Y$ 交换，
$$
\|GY\Omega\|\ge C_+^{-1}\|GYe_+\|.
\tag{14}
$$

## 4. $r\ge1$：完整阻尼后的实际最后一叶费用

令 $p$ 为 (11) 的次数，取 (12) 中 $k=1$。其原算子为
$$
\frac{(1-\delta)\sqrt{\beta_v}}{2\sqrt\delta}\,C^{-r}F.
$$
再取 $G$ 中原系数 $\lambda_{n,p}$，得到同号项
$$
\lambda_{n,p}
\frac{(1-\delta)\sqrt{\beta_v}}{2\sqrt\delta}\,
C^{-r}F^{p+1}e_+.
\tag{15}
$$

在 $F^{p+1}$ 的完整展开中，选择最上面的 $p+1$ 个互异位
$J-p,\ldots,J$，并置
$$
b=\sum_{j=J-p}^{J}2^j.
$$
这组位有 $(p+1)!$ 个有序排列。原无进位乘法
$\beta_b=\prod_{j=J-p}^J\beta_{2^j}$ 给出其准确正项
$$
(p+1)!\left(\frac2{q+2}\right)^{p+1}
\frac{C^{b-r}}{\beta_b}e_+.
\tag{16}
$$

取真实柱
$$
\mathcal C=\{y:y\equiv b-r\pmod{2^{J+1}}\}.
$$
因为 $r<2^{m-1}$ 且 $J-p\ge m$，有
$0\le b-r<2^{J+1}$。在该柱上，原移位的输入首位为零，
所有 $b-r$ 步权准确为 $\beta_{b-r}$，故
$$
\frac{C^{b-r}}{\beta_b}e_+
=\sqrt2\,\frac{\beta_{b-r}}{\beta_b}
\quad\text{于 }\mathcal C.
$$
末 $r$ 个权中包含 $a_{J-p}$，其余权均不超过一，于是
$$
\frac{\beta_{b-r}}{\beta_b}\ge a_{J-p}^{-1}.
$$
$\mu(\mathcal C)=2^{-(J+1)}$，所以 (14)–(16) 给完整下界
$$
\boxed{
\|GY\Omega\|
\ge
\frac{\lambda_{n,p}}{C_+}
\frac{(1-\delta)\sqrt{\beta_v}}{2\sqrt\delta}
(p+1)!\left(\frac2{q+2}\right)^{p+1}
a_{J-p}^{-1}\,2^{-J/2}.
}
\tag{17}
$$
原列系数、排列数和柱测度均保留。

## 5. $r=0$：完整阻尼后的实际三叶费用

这时 $v=1$、$\beta_v=c$。在 (12) 中选择 $k=3$，
$\binom{1/2}{3}=1/16$，对应原正项为
$$
\frac{(1-\delta)^3c^{5/2}}{16\delta^{5/2}}\,C^{-2}F^3.
$$
选择 (11) 的 $p$，再在 $F^{p+3}$ 中选最上面 $p+3$ 个不同位，令
$$
b=\sum_{j=J-p-2}^{J}2^j.
$$
当 $q\ge8$ 时，$p+3\le q$，全部位仍在原块中，且 $J-p-2\ge1$。末两个权准确为 $c$ 与 $a_{J-p-2}$，因此
$$
\frac{\beta_{b-2}}{\beta_b}=\frac1{c\,a_{J-p-2}}.
$$
在实际柱 $y\equiv b-2\pmod{2^{J+1}}$ 上重用上一节的路径与测度，得到
$$
\boxed{
\|GY\Omega\|
\ge
\frac{\lambda_{n,p}}{C_+}
\frac{(1-\delta)^3c^{3/2}}{16\delta^{5/2}}
(p+3)!\left(\frac2{q+2}\right)^{p+3}
a_{J-p-2}^{-1}\,2^{-J/2}.
}
\tag{18}
$$
没有把 (17) 在 $r=0$ 的不充分逆费直接外推。

## 6. 同一个下界覆盖全部变化次数

原权显式式给，对所有 $\ell\ge0$，
$$
10\,16^\ell\le-\log\alpha_\ell\le400\,16^\ell.
$$
后一个界结合
$\sum_{j\le\log_2 k}\lfloor k/2^j\rfloor16^j\le(8/7)k^4$，
得到
$$
-\log\beta_k\le500\,16^{m_0}k^4.
\tag{19}
$$
因此 $v<2^m$ 时，
$\log\sqrt{\beta_v}\ge-250\,16^{m_0+m}$。

在 (17)、(18) 中使用 (11)，最终 $\delta\le1/2$，
以及 $(p+1)!,(p+3)!\ge1$。由于
$$
J-p-2\ge m+\lceil q/2\rceil-3,
$$
两种情况共同给出
$$
\begin{aligned}
\log\|GY\Omega\|\ge{}&
10\,16^{m_0+m+\lceil q/2\rceil-3}
-250\,16^{m_0+m}\\
&-(\lfloor q/2\rfloor+4)\log(q+2)
-\frac J2\log2-K_{m_0},
\end{aligned}
\tag{20}
$$
其中可取
$$
K_{m_0}=\log(32C_+)+\frac32|\log c|.
$$
(20) 只是将完整的 (17)、(18) 作较弱统一估计；未删去原证明中的阶乘或柱测度。

因为 $q\to\infty$，第一项相对第二项的比值趋于无穷；它也一致支配其余 $q\log q$ 与 $m+q$ 项。故右端趋于 $+\infty$，即得 (6)。允许 $m$、$r$、$\delta$、整个 $g_n$ 及选出的 $p_n$ 同时变化。

## 7. 平方仍收敛，准确边界仍保留

由纯位真空计算，
$$
\left\|
\frac2{q+2}\sum_{j=m}^JE_j\Omega-\Omega
\right\|=\frac{\sqrt{q+4}}{q+2}.
$$
(2) 的 carry 再给 $2\varepsilon_m/(q+2)$。所以 $F_n\Omega\to\Omega$。原 $\Omega$ 对 $C$ 循环，且 $F_n$ 与 $C$ 交换、$\|F_n\|\le1$，由多项式循环核稠密性得到 $F_n\to I$ 强。收缩算子强趋恒等自动使伴随强趋恒等，故为强*收敛。

完全同样，(4)、(5) 给 $G_n\to I$ 强*。再由 $\delta_n\to0$ 得 (3)，于是实际交换关系给 (7)。

所以这个自适应阻尼类保留了原平方强*近似，却无法提供所需根列强子列。结论只覆盖同一个正块 $F_n$ 的非负系数收缩函数。它没有排除复系数有界解析阻尼、不同块之间的耦合阻尼、独立复相位因子，或一般场外的实际平方分子。普通 ISP 仍未完成。
