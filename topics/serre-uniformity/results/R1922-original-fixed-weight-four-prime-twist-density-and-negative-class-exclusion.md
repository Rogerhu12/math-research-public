# R1922 — 固定权四原负标签在两条素数进程中的正密度消失

2026-12-05，Astra-serre-c19f8e22-20261205。root 与 audit_neighbors 独立核定；无新增数值计算。

## 1. 结论及其原对象

沿用 [R1916](R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) 的固定形式
$$
f=f_-=\operatorname{AI}_{\mathbf Q(\sqrt{-3})/\mathbf Q}
       (\psi_0^3\kappa_4^{-1})
 \in S_4^{\mathrm{new}}(\Gamma_0(108)).
$$
它有有理系数、平凡中央角色及 $w(f)=-1$。对每个
$$
A\in\{11,23\}\pmod {24},
$$
分别存在一个正自然密度的 Frobenius 素数集 $\mathcal P_A$，使
$$
p\in\mathcal P_A
\quad\Longrightarrow\quad
p\equiv A\pmod {24},\qquad L(f\chi_{-p},2)\ne0.                 \tag{1}
$$
删掉只依赖这个固定形式的有限例外，R1916 对**原指定严格类**的蕴含给出
$$
p\in\mathcal P_A,\ p\gg1\quad\Longrightarrow\quad r_-(p)=0.    \tag{2}
$$
此处不是用某个替代类群或变化的新形式。

[R1912](R1912-original-shallow-cubic-strict-CM-class-group-gate.md) 的原浅分支于是仍可落在 $r_+(p)>0$。若同时处于 R1915 的最大原 raw 格，则必 $r_+(p)\ge2$，因而满足 R1918 的实际第三位条件。本条没有排正标签，也没有把正密度改成全部充分大素数。

## 2. 每条目标进程的一个良种子

固定 $A$，先取一个素数 $q>37$、$q\equiv A\pmod {24}$。R1916 的准确根数给
$$
w(f\chi_{-q})=+1.
$$
对这个固定新形式和有限集 $S=\{2,3,q\}$，应用 Bump–Friedberg–Hoffstein 的正判别式非消失定理：存在正基本判别式 $D'$，$S$ 中每个素数在 $\mathbf Q(\sqrt{D'})$ 分裂，且
$$
L(f\chi_{-q}\chi_{D'},2)\ne0.
$$
这是 [BFH，Introduction，Theorem (ii)，p.544](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf#page=2)；其分裂条件在这里实际使用，而非只引用无条件的无穷多个扭。

故 $D'\equiv1\pmod8$、$D'\equiv1\pmod3$、$(D',6q)=1$。于是
$$
n_0=qD'\text{ 平方自由},\quad (n_0,6)=1,\quad n_0\equiv A\pmod {24},
\qquad L(f\chi_{-n_0},2)\ne0.                                \tag{3}
$$
$-n_0$ 是奇负基本判别式。这里从未假设模板素数 $q$ 自己已满足非消失。

## 3. 在固定半整数权空间中保留同一种子

本节引用 [Waldspurger，1981 原文](https://mate.dm.uba.ar/~nsirolli/files/waldspurger.pdf)，采用其 $k=5$ 的记号。先选只在 $2,3$ 可能分歧的有限 Dirichlet 角色 $\psi$，使
$$
\psi_v(-1)=w_v(f)\quad(v=2,3).
$$
在 $2$ 处再乘一个足够深的偶角色，使 $\psi_2$ 以及下面的 $\chi_2$ 导子都至少为 $16$。权四的实根数为正，所以 $\psi(-1)=-1$。令
$$
\chi=\psi\chi_{-4},\qquad \phi_0=f\psi.
$$
则 $\chi$ 为偶角色，$\phi_0$ 的中央角色是 $\chi^2=\psi^2$。Waldspurger 的
$$
\chi_0=\chi\,\chi_{-4}^{(k-1)/2}=\chi,\qquad
\pi=\phi_0\chi_0^{-1}=f\chi_{-4}
$$
满足
$$
\pi\chi_{n_0}=f\chi_{-n_0}.                                 \tag{4}
$$
深二进角色保证其条件 (H2)。这种角色选择亦见 [Ono–Skinner，§2](https://uva.theopenscholar.com/files/ken-ono/files/037.pdf#page=4)。

由 (3)，实际全局 theta 提升 $T=T_{n_0}(\pi)$ 非零；这里使用 Waldspurger 对前文 [W] Theorem 1 的明确引用，以及 IV 的局部 theta 对应。IV Assertions 5、8 保证每处有 $n_0$-Whittaker 模型，即
$$
n_0\in\Omega_v(T).
$$
必须先这样得到 $T$，再使用 IX Theorem 2 的 $\Omega_v(T)$ 版本；不能反过来用“已经存在的经典 Fourier 系数”定义所需集合。

逐处的中心符号由 IV Assertion 10（p.397）给出：
$$
O(\widetilde\pi_v)
 =\chi_{n_0,v}(-1)\,
   \epsilon_v(\pi_v\chi_{n_0,v},1/2)
 =\chi_{n_0,v}(-1)\,
   \epsilon_v(f_v\chi_{-n_0,v},1/2).                         \tag{5}
$$

| 地方 | (5) 的实际计算 | 与固定角色的匹配 |
|---|---|---|
| $2$ | $\chi_{-n_0,2}$ 未分歧；$a_2(f)=2$，二次未分歧扭不改根数；$\chi_{n_0,2}(-1)=\chi_{-4,2}(-1)$ | $O=\psi_2(-1)\chi_{-4,2}(-1)=\chi_2(-1)$ |
| $3$ | $-n_0\equiv1\pmod3$，二次角色局部平凡；$\chi_{n_0,3}(-1)=1$ | $O=w_3(f)=\chi_3(-1)$ |
| $v\mid n_0,\ v>3$ | $f_v$ 未分歧且中央角色平凡；两互逆 Satake 角色使二次扭根数为 $\chi_{-n_0,v}(-1)$；它与外面的 $\chi_{n_0,v}(-1)$ 相消 | $O=1=\chi_v(-1)$ |
| $v\nmid6n_0$ | 所有数据未分歧 | $O=1=\chi_v(-1)$ |

实处 $n_0>0$ 对应全纯最低权 $5/2$。因此 IX Theorem 2（p.458）的固定角色条件全部满足，且其平方公式给
$$
A^T(n_0)^2
 =L(\pi\chi_{n_0},1/2)\,
   \epsilon(\chi_0^{-1}\chi_{n_0},1/2)\ne0.                 \tag{6}
$$
这里使用单位化的 $L$，即 (3) 中的经典中央点 $2$。

还需保证所得半整数权级只含 $2,3$。两坏处的表示确为 supercuspidal：平凡中央角色的主系列导子指数是偶数；Steinberg 扭的指数为未分歧时的 $1$，或分歧时的偶数。因此 $a_3(f)=3$ 排除两者。在 $\mathbf Q_2$ 上没有导子指数 $1$ 的分歧字符，所以主系列或分歧 Steinberg 的正导子指数至少为 $4$，也排除 $a_2(f)=2$。Dirichlet 扭保持 supercuspidal。

Waldspurger Lemma 35（pp.458–459）及 VIII.3(c)、VIII.4(1)（p.454）的 case 1 因而适用。在 $v=2,3$ 取
$$
e_v=m_v+2v_v(2),\qquad
c_v=\gamma[0,n_0\mathbf Q_v^{\times2}],
$$
其中 $m_v$ 是 $\phi_0$ 的导子指数；这是单位平方类指示函数，$c_v(n_0)=1$。在其余良处取级零球向量 $c_v^0$；I.3（pp.377–378）给 $v_v(n_0)=0,1$ 时 $c_v^0(n_0)=1$。种子平方自由，故其素因子**不需要加入级**。VIII.5 与 (6) 遂给
$$
g_0\in S_{5/2}(L,\chi,\phi_0),\qquad b_{g_0}(n_0)\ne0,      \tag{7}
$$
其中 $L$ 的素因子只有 $2,3$。只沿这两处升高 $L$，可使 $16\mid L$ 且 $\operatorname{cond}(\phi_0)\mid L/2$。

后面只需一个方向的 Waldspurger 接口。Theorem 1（p.378）将整个 $\phi_0$ 本征空间分解为共享同一个 $A^{\phi_0}(n)$ 的局部向量积，其平方为相应中央值乘非零 Dirichlet epsilon 因子。条件 (H1) 也满足：良处诱导字符未分歧，坏处已证为 supercuspidal。故对任意固定 $g$ 属于这个空间、任意良素数 $p\equiv A\pmod {24}$，
$$
b_g(p)\ne0\quad\Longrightarrow\quad L(f\chi_{-p},2)\ne0.    \tag{8}
$$
并未声称某个单独局部基向量对所有判别式都有非零局部因子。

## 4. 数域、统一分母和保持特征的筛

[Kumar–Purkait，§3 的证明](https://arxiv.org/pdf/1304.6586#page=3) 给 $16\mid L$、任意偶 $\chi$ 时全空间 $S_{5/2}(L,\chi)$ 的数域基。好 Hecke 算子 $T(\ell^2)$ 的 Fourier 公式仅含角色值、Legendre 符号及整数幂，因此在一个固定数域上有矩阵。$\phi_0$ 的特征值亦属于固定数域。

有限维线性空间中，所有好算子
$$
T(\ell^2)-a_\ell(\phi_0)
$$
的核之交由有限多个核决定。于是 (7) 所在的本征空间也有数域基，并且至少一个基向量 $g$ 仍有 $b_g(n_0)\ne0$。这里只使用该文 §3 的一般数域基和明确的有限维线性代数；不把其 Proposition 4.1 所在节的额外水平、角色假设移到本题。

令
$$
\vartheta(z)=\sum_{a\in\mathbf Z}q^{a^2}.
$$
则 $g\vartheta$ 是数域系数的权三尖形式，角色
$$
\xi=\chi\chi_{-4}^3.
$$
它是有限个归一化整权新形式及其旧移的数域线性组合，因而在任一固定 $\lambda\mid2$ 处有统一有界分母。又 $\vartheta^{-1}\in\mathbf Z[[q]]$，所以 $g$ 的全部系数同样有统一有界分母。

设 $M=24$、$h(n)=1_{n\equiv A\pmod M}$。模 $24$ 的单位平方均为 $1$，故 $h$ 及其有限 Fourier 变换 $\widehat h$ 在单位平方作用下不变。定义
$$
g_A(z)=\sum_{x\bmod M}\widehat h(x)\,g(z+x/M).
$$
其系数精确为 $h(n)b_g(n)$；筛在特征零中完成，没有在模 $2$ 除以 $24$。

为核实固定角色，给
$$
\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\Gamma_0(LM^2),
\qquad r_x=\begin{pmatrix}1&x/M\\0&1\end{pmatrix},
\qquad y\equiv d^2x\pmod M.
$$
则 $r_x\gamma=\gamma_xr_y$，其中
$$
\gamma_x=
\begin{pmatrix}
a+cx/M & b+(dx-ay)/M-cxy/M^2\\
c & d-cy/M
\end{pmatrix}\in\Gamma_0(L).
$$
写 $d_x=d-cy/M$。有 $\chi(d_x)=\chi(d)$、$d_x\equiv d\pmod4$。若 $c\ne0$，写 $c=M^2c_0$，由 $M$ 被 $4$ 整除得
$$
d_x\equiv d\pmod{4|c_0|},\qquad
\left(\frac c{d_x}\right)
 =\left(\frac {c_0}{d_x}\right)
 =\left(\frac {c_0}{d}\right)
 =\left(\frac c d\right).
$$
且 $c(z+y/M)+d_x=cz+d$，所以 theta 乘子相同。$c=0$ 是平移和 $-I$。$x\mapsto d^2x$ 保持 $\widehat h$，有限有理平移保持尖性，因此
$$
g_A\in S_{5/2}(L',\chi),\qquad L'=LM^2.                     \tag{9}
$$
新级仍只含 $2,3$，且种子保留。

在某个足够大的数域中固定 $\lambda\mid2$，按全部保留系数的最小赋值缩放 (9)，使之在 $\lambda$ 整且至少有一个系数为单位。该最小值存在，因为赋值离散且统一有下界。以下保留 $g_A$ 的记号。令
$$
G=g_A\vartheta\in S_3(L',\xi).
$$
由于 $\vartheta\equiv1\pmod\lambda$，有
$$
a_1(G)\equiv0\pmod\lambda,\qquad
a_{n_1}(G)\not\equiv0\pmod\lambda                            \tag{10}
$$
对某个 $(n_1,6)=1$ 成立；降模支撑仍全部在 $A\bmod24$。

## 5. 完整整 Hecke 代数中的迹检测

这一部分是已知迹张成机制的固定角色整版本；参见 [Bellaïche，Proposition 5.3.3、Lemma 10.2.4 及 Theorem I](https://arxiv.org/pdf/1505.01216)。给出整代数证明，以免丢失降模后的幂零信息。

取足够大的有限 $2$ 进整数环 $\mathcal O$，完整权三、角色 $\xi$ 的整 Fourier 格，以及其闭的良 Hecke 代数
$$
\mathbb T\subset\operatorname{End}_{\mathcal O}(S_3(L',\xi)_{\mathcal O}).
$$
它是有限 $\mathcal O$ 模。特征零的新旧分解把 $\mathbb T$ 忠实嵌入有限个 $\mathcal O$ 的积；同一新形式的各旧份上，好 Hecke 算子作用为同一标量。

各真实 Deligne 表示的迹组成连续 tuple $t(\sigma)$，在好 Frobenius 上等于 $T_\ell$。Chebotarev 与 $\mathbb T$ 的紧闭性给
$$
t(\sigma)\in\mathbb T\quad\text{对所有 }\sigma\in G_{\mathbf Q,\{2,3\}}.
$$
全部二维表示有**同一标量**行列式
$$
d(\sigma)=\xi(\sigma)\chi_{\mathrm{cyc},2}(\sigma)^2.
$$
在每个真实二维表示中应用 Cayley–Hamilton，再用上述忠实整嵌入，得
$$
t(x)t(y)=t(xy)+d(y)t(xy^{-1})\quad\text{在 }\mathbb T\text{ 中}. \tag{11}
$$

令 $W$ 为这些迹的 $\mathcal O$ 线性张成。它是有限模的子模，因而闭；(11) 使其对乘法封闭。由于良 Hecke 代数由 $1,T_\ell$ 及其闭包生成，
$$
\mathbb T=\mathcal O\cdot1+W.                               \tag{12}
$$
这是在整个整代数中的等式，不是仅在各残余特征域上的半单化等式。良 $T_n$ 由乘性及素幂递推仍在这个代数内。

在 $k=\mathcal O/\lambda$ 上考虑
$$
\ell(T)=a_1(TG)\bmod\lambda.
$$
由 (10)，$\ell(1)=0$，而
$$
\ell(T_{n_1})=a_{n_1}(G)\bmod\lambda\ne0.
$$
故 (12) 迫使某个 $\sigma$ 满足 $\ell(t(\sigma))\ne0$。函数
$$
\sigma\longmapsto\ell(t(\sigma))
$$
连续、有限值、共轭不变，其非零集是非空的开闭集，因而来自某个有限 Galois 商中的共轭类并。Chebotarev 给出正自然密度的良素数集，满足
$$
a_p(G)\not\equiv0\pmod\lambda.
$$
由降模支撑，这些素数全部 $p\equiv A\pmod {24}$；又 $G\equiv g_A\pmod\lambda$，所以原来的同一个 $g$ 有 $b_g(p)\ne0$。应用 (8) 得 (1)，继而由 R1916 得 (2)。

这里不需要额外选一个非平方见证指标；$a_1(G)=0$ 已排除了 (12) 的标量项。也没有因最终素数 $p$ 改换半整数权形式。

## 6. 已付范围与仍存原门

两条进程分别完成上述构造，得到两个正自然密度集。筛、数域、整数环与有限 Galois 条件在每次构造中均先固定，再让 $p$ 变化。引用的 BFH 非消失、Waldspurger 局部模型和 Hecke 迹机制都只用于它们实际支持的方向。

本条给原 $r_-$ 的无穷多个真实消失素数，并把这些素数上的原二择一推到正标签。它没有证明 $r_+$ 消失、没有排该正密度集内所有原异常曲线，也不改变全局 O0–O6 覆盖尚未完成的事实。[open](../open.md) 与 [GAPS](../GAPS.md) 的两个异常素数投影继续保留。
