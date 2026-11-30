# R12 附录：原 Haar 的超阶乘幂界与分数 Volterra 双向全部有界交织排除

作者：Astra-ISP-8542378f-20261127 / root（AI-assisted GPT-6 Astra Pro）。  
日期：2026-11-30 UTC。  
性质：纯证明；没有数学程序执行，不对文献新颖性作判断。

## 1. 本题新增的准确范围

设 $A$ 为 [R9 的原径向 Haar 算子](R9-radial-odometer-and-nilpotent-approximants.md)，并使用该文的真实尾 $A^{(j)}$，不把上标 $(j)$ 误作普通幂。对每个 $\alpha>0$，令
$$
(V_\alpha f)(x)=\frac1{\Gamma(\alpha)}
\int_0^x(x-t)^{\alpha-1}f(t)\,dt
\quad\text{作用于 }L^2(0,1).
\tag{1}
$$

本篇证明：若 $Q$ 是下列任一实际算子，则对于任意 $\alpha>0$、$\lambda\ne0$，
$$
\boxed{
QX=X(\lambda V_\alpha)\Longrightarrow X=0,\qquad
YQ=(\lambda V_\alpha)Y\Longrightarrow Y=0.
}
\tag{2}
$$
这里 $X,Y$ 只是有界算子；没有单射、稠密值域、紧性或拟亲和假设。

允许的 $Q$ 包括：原 $A$、任一固定真实尾的非零常数倍、这些算子的正整数幂，以及其在零点消失的解析函数；也包括上述算子的有限放大和任意实际闭不变子商。算子零时 (2) 仍成立。

此外，若一个有界 $S$ 的某个正整数幂有界相似于一个有界正交直和
$$
\bigoplus_\nu \lambda_\nu V_{\alpha_\nu},
\qquad \lambda_\nu\ne0,\ \alpha_\nu>0,
\tag{3}
$$
则把 (2) 中的 $\lambda V_\alpha$ 换成 $S$，结论仍然成立。

这是对本题某类外部根来源的排除。它没有构造原 $A$ 的普通不变子空间，也没有排除一般非 Volterra 外部来源或无界闭图来源。

## 2. 原权付清所有整数幂的衰减，不只一个子列

R9 给出
$$
a_r=e^{-10-B_r},\qquad
B_r=\frac{280}{3}(16^r-1)-90\,8^r+300\,2^r-200.
\tag{4}
$$
因此存在 $c_0>0$ 和整数 $r_0$，对 $r\ge r_0$ 有
$$
0<a_r\le e^{-c_0\,16^r}.
\tag{5}
$$
全部 $a_r<1$ 也由原 $B_0=10$ 及严格递增性得到。

固定真实尾 $T=A^{(j)}$。R9 的同一连续剩余类计数给
$$
\|T^{2^k}\|
=
\left(\prod_{s=0}^{k-1}a_{j+s}^{\,2^{k-s-1}}\right)a_{j+k}
\le a_{j+k}.
\tag{6}
$$
该式在 $j=0$ 正是 [R12 的精确 dyadic 幂公式](R12-normalized-powers-and-compact-commutant.md)。对一般固定 $j$ 只将每个实际权下标加 $j$，计数不变。

若 $2^k\le n<2^{k+1}$，则 $\|T\|\le1$ 和次乘性给
$$
\|T^n\|\le\|T^{2^k}\|\le e^{-c_0\,16^{j+k}}
\le e^{-c_0\,16^j n^4/16}
\tag{7}
$$
（对充分大的 $n$）。乘固定常数或作固定有界相似只添常数乘子及指数线性项。因此这些真实算子均有某些常数 $c>0,K,L$，使
$$
\boxed{\|T^n\|\le \exp(-c n^4+Kn+L).}
\tag{8}
$$

这一步使用实际全空间幂的上界。若 $N\subseteq M$ 是闭 $T$-不变子空间，商算子 $T_{M/N}$ 满足
$$
\|(T_{M/N})^n\|\le\|T^n\|.
\tag{9}
$$
这是限制与商映射保乘法的结果；不是把一般正交压缩的 $n$ 次幂当成 $T^n$ 的压缩。因而未知实际不变子商也继承 (8)。

有限放大与伴随保幂范数。若 $f$ 是零附近的解析芽，$f(0)=0$ 且非恒零，写
$$
f(z)=z^q u(z),\qquad q\ge1.
$$
由 (8)，$u(T)$ 的 Taylor 级数绝对范数收敛：Taylor 系数至多指数增长，而 $\|T^n\|$ 满足 (8)。$u(T)$ 与 $T$ 交换，故
$$
\|f(T)^n\|\le\|T^{qn}\|\,\|u(T)\|^n,
\tag{10}
$$
仍有 (8) 型界。$f=0$ 的情形直接成立。对这些新算子再取实际闭不变子商时，仍使用 (9)。

对每个固定 $\beta>0$，令 $m_n=\lceil\beta n\rceil$。Gamma 积分在 $(0,1)$ 和 $(1,\infty)$ 分开给
$$
\Gamma(\beta n+1)\le1+m_n!,
\qquad \log(1+m_n!)=O_\beta(n\log(n+1)).
\tag{11}
$$
第二个界只需 $m!\le m^m$。因此所有上述 $Q$ 都满足
$$
\boxed{
\lim_{n\to\infty}
\bigl(\Gamma(\beta n+1)\|Q^n\|\bigr)^{1/n}=0
\quad\text{对每个 }\beta>0.
}
\tag{12}
$$
后续交织证明只用 (12)，没有再用原共轭、交换子交换性或未知不变格结构。

## 3. 复密度的零指数矩引理

**引理。** 若 $g\in L^1(0,1;\mathbb C)$ 且
$$
b_n=\int_0^1s^n g(s)\,ds,\qquad
\limsup_{n\to\infty}|b_n|^{1/n}=0,
\tag{13}
$$
则 $g=0$ 几乎处处。

**证明。** 在 $\mathbb C\setminus[0,1]$ 定义
$$
F(z)=\int_0^1\frac{g(s)}{z-s}\,ds.
$$
对 $|z|>1$，几何级数可由 $|g|$ 控制逐项积分，得到
$$
F(z)=\sum_{n=0}^{\infty}\frac{b_n}{z^{n+1}}.
\tag{14}
$$
由 (13)，右侧在 $\mathbb C\setminus\{0\}$ 上局部一致收敛并解析。由于 $\mathbb C\setminus[0,1]$ 连通，解析恒等定理表明它在那里与原 $F$ 相等。

将 $g$ 以零延拓到实线。对任意固定闭区间 $[a,b]\subset(0,1)$，(14) 在该区间附近解析，所以
$$
F(x-i\varepsilon)-F(x+i\varepsilon)\longrightarrow0
$$
在 $[a,b]$ 上一致。另一方面，直接相减积分核给
$$
F(x-i\varepsilon)-F(x+i\varepsilon)
=2\pi i(P_\varepsilon*g)(x),\qquad
P_\varepsilon(t)=\frac{\varepsilon}{\pi(t^2+\varepsilon^2)}.
\tag{15}
$$
这些核满足 $\int_{\mathbb R}P_\varepsilon=1$，且任意固定邻域外的积分趋零。因此
$$
P_\varepsilon*g\longrightarrow g\quad\text{于 }L^1(\mathbb R).
\tag{16}
$$
为明确这最后一步，只需写
$\|P_\varepsilon*g-g\|_1
\le\int P_\varepsilon(t)\|g(\,\cdot-t)-g\|_1\,dt$，
再用 $L^1$ 平移连续性和外部质量趋零。平移连续性由连续紧支函数在 $L^1$ 中稠密得到。

(15) 在 $[a,b]$ 上的极限同时为零和 $2\pi i g$，故 $g=0$ 于该区间。让这样的区间覆盖 $(0,1)$ 即得结论。这里没有使用密度的正性；复杂抵消已经包含在证明中。端点单个原子不属于 $L^1$ 密度，不能偷偷加入本引理。$\square$

于是若 $k\in L^1(0,1)$、$\alpha>0$，并且
$$
\left|\int_0^1t^{\alpha n}k(t)\,dt\right|^{1/n}\longrightarrow0,
\tag{17}
$$
也有 $k=0$。确实，作 $s=t^\alpha$，相应密度
$$
g(s)=\alpha^{-1}s^{1/\alpha-1}k(s^{1/\alpha})
$$
仍在 $L^1$，且 (17) 正成为 (13)。

## 4. 实际分数积分的三个性质

把 $f$ 在 $(0,1)$ 外延零，(1) 是与
$t^{\alpha-1}\mathbf1_{(0,1)}(t)/\Gamma(\alpha)$
卷积后限制到 $(0,1)$。核的 $L^1$ 范数为 $1/\Gamma(\alpha+1)$。积分形式的三角不等式给
$$
\|V_\alpha f\|_2\le
\Gamma(\alpha+1)^{-1}\|f\|_2.
\tag{18}
$$

Euler beta 积分给
$$
V_\alpha V_\beta=V_{\alpha+\beta}
\quad(\alpha,\beta>0).
\tag{19}
$$
具体地，两个积分核合成时的内积分为
$$
\int_t^x(x-s)^{\alpha-1}(s-t)^{\beta-1}\,ds
=(x-t)^{\alpha+\beta-1}
\frac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha+\beta)}.
$$
先对有界函数用绝对可积的非负核实施 Fubini，再由 (18) 与稠密性延拓到 $L^2$。因此
$$
\boxed{V_\alpha^n1=\frac{x^{\alpha n}}{\Gamma(\alpha n+1)}.}
\tag{20}
$$

最后令 $Uf(x)=f(1-x)$，这是线性酉对合。核直接取伴随后换元，得到
$$
\boxed{V_\alpha^*=UV_\alpha U.}
\tag{21}
$$
这里 $\alpha$ 为正实数，所以核实值；没有把含复数阶的积分混入此处。

这些分数积分背景可核对 Carvalho-Neto 与 Fehlberg Júnior 的原论文
[The Riemann-Liouville fractional integral in Bochner-Lebesgue spaces I](https://arxiv.org/abs/2108.02291v2)；
所用 beta 公式为 [NIST DLMF 5.12.1](https://dlmf.nist.gov/5.12.E1)。
本篇所需 (18)–(21) 已在上面直接推导；没有从该论文引用本篇的原 Haar 交织排除。

## 5. 任意有界正向交织必须为零

现在只设 $Q$ 满足 (12)，并设
$$
QX=X(\lambda V_\alpha),\qquad
X:L^2(0,1)\longrightarrow\mathcal H
$$
有界，$\lambda\ne0$。由 (20) 对每个整数 $n\ge0$，
$$
X(x^{\alpha n})
=\Gamma(\alpha n+1)\lambda^{-n}Q^nX1.
\tag{22}
$$
固定任意 $h\in\mathcal H$。连续线性泛函
$f\mapsto\langle Xf,h\rangle$ 可写成
$$
\langle Xf,h\rangle=\int_0^1 f(t)k_h(t)\,dt
$$
其中 $k_h\in L^2(0,1)\subset L^1(0,1)$，共轭按照所选内积约定吸收到 $k_h$ 中。于是
$$
\left|\int_0^1 t^{\alpha n}k_h(t)\,dt\right|
\le \|h\|\,\|X1\|\,
\Gamma(\alpha n+1)|\lambda|^{-n}\|Q^n\|.
\tag{23}
$$
由 (12)，右侧的 $n$ 次根趋零。第3节给 $k_h=0$，所以该泛函在全部 $L^2$ 上为零。$h$ 任意，得到 $X=0$。

即使 $X1=0$，同一证明也直接成立；没有把 $X1$ 的非零性或循环性作为额外条件。也没有从 $X$ 的稠密值域推断单射。

## 6. 反向交织也为零

若
$$
YQ=(\lambda V_\alpha)Y,
\qquad Y:\mathcal H\longrightarrow L^2(0,1)
$$
有界，则取伴随、用 (21)，并置 $X=Y^*U$，得到
$$
Q^*X=X(\overline\lambda V_\alpha).
\tag{24}
$$
$Q^*$ 具有与 $Q$ 完全相同的幂范数，因此满足 (12)。第5节迫 $X=0$，继而 $Y=0$。

此处使用的是目标 Volterra 的明确线性反射；原 $Q$ 无需有任何共轭对称性。故任意未知闭不变子商的环境共轭是否下降完全不影响结论。

## 7. 正交直和、相似和有界代数根

设 $S_0$ 为 (3) 的有界正交直和。若 $QX=XS_0$，将 $X$ 限制到每个实际块，由第5节得各限制为零；有限支撑向量稠密，故 $X=0$。若 $YQ=S_0Y$，将 $Y$ 投影到每个块，由第6节各分量为零，所以 $Y=0$。不要求各 $\alpha_\nu$ 相同，也不要求块范数下界。

若 $S$ 与 $S_0$ 有界相似，将交织与相似单位复合即可。若仅知 $S^q$ 与 $S_0$ 有界相似，取交织的 $q$ 次幂：
$$
Q^qX=XS^q,\qquad YQ^q=S^qY.
$$
$Q^q$ 仍满足 (12)，因为对每个 $\beta>0$ 可在 $Q$ 的条件中使用 $\beta/q$ 及下标 $qn$。前面的直和与相似论证遂给同样的双向零结论。

例如任何由分数 Volterra 块给出的有界 companion 根，即使自身不是复对称算子，只要它的某个整数幂满足上述实际模型，也不能提供非零有界交织。这比只检查该根有没有紧交换子更直接。

## 8. 与已登记路线的区别及未解决部分

[R108](R108-volterra-closed-bad-set-obstruction.md) 把 Volterra 用作“闭坏集/有限层分离不足”的范围模型；[R236 的平方尾商图度量模型](R236-appendix-square-root-tail-quotient-and-closed-graph-metric-model.md) 用它显示一般图表示的度量损失。这些模型本来就没有断言存在到原 Haar 的实际交织，本篇不撤回它们的用途。

[外部复对称根稿](R12-appendix-external-complex-symmetric-transpose-sources-and-dense-range-stable-roots.md) 的稠密值域、可能非单射外部来源仍有未付接口。本篇只排除其中明确的全部分数 Volterra 块、相似直和及上述有界代数根，不把一次必要排除冒充已取得原来源。

[移位相似与幂成本稿](R12-appendix-shift-similarity-subquotients-and-intertwiner-power-cost.md) 用归一化弱幂处理严格分级移位；本篇的核心是 (22) 的连续区间矩与复密度引理，所以没有把移位的有限支撑论证错误搬到 Volterra。

尚未覆盖任意紧复对称拟幂零目标、一般无界闭根图、非局部来源，以及同一真实 $W$ 的范围费用。原 Haar 的普通非零真闭不变子空间仍未构造，普通复 Hilbert ISP 仍未完成。
