# R1 — 原双 Bernoulli 塔的非对角有理权混合刚性

2026-12-13。已证明的中间结果；G1、G2 均未完成。直接接 18c4d0b7 R2 未覆盖的跨行、跨层混合，而非另选 tame 位或改原测度。

## 1. 实际输入与命题

在同一 $E:y^2=x^3-x$ 上取原偶中心化 Robert 导数 $f_d(z)=\sum_{k\ge1}c_{d,k}z^{2k}$（$d=137,219$），令
$$w_k=B_{2k}/(2k),\quad F_{j,d}(z)=\sum_{k\ge1}w_k^j c_{d,k}z^{2k},\quad
h_{j,d}=D F_{j,d}=\sum_{k\ge1}a_{j,d,k}\frac{z^{2k-1}}{(2k-1)!},$$
其中 $D=d/dz,\ j=0,\ldots,r$，$a_{j,d,k}=(2k)!w_k^j c_{d,k}$。所有系数落在固定数域 $K$。$r$ 固定，允许只用某些层。

由 [93e06dda R33](../../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md) 的原极描述，两个 $f_d$ 的极集非空、简单，且每个极在 $E$ 上的奇阶部分的 Gaussian annihilator 恰为 $(d)$。由 [9b31e7c2 R1](../../GPT62-ShaPair-9b31e7c2-20261213/results/R1-native-euler-derivative-removes-euler-denominators.md) 的 Euler 整性，在 R32 所述好普通系数位且实际深度 $s_p\ge j$ 时，$tDF_{j,d}$ 在原 $u$ 中整并中心化。由于 $u$ 是 $t^2$ 的严格整代换，除以 $t$ 后 $h_{j,d}$ 是**同一原整参数上的奇整 germ**。无条件可用 $j\le2$；在两原 usual 主部同时无限的普通位可用 $j\le4$。不是直接假定未经 Euler 处理的 $F_{j,d}$ 整。

固定乘法独立的正有理数 $b_1,\ldots,b_m$，各分子、分母均素于 $137\cdot219$（尤其包括旧 ray 内的正整数 dilation 基）。写 $X_k=(b_1^{2k},\ldots,b_m^{2k})$。取任一固定矩阵
$$M(T,X)\in \operatorname{Mat}_{v,\,2(r+1)} K(T,X_1,\ldots,X_m).$$
对所有充分大 $k$ 定义输出奇 germ 的不变矩向量为
$$\widetilde a_k=M(k,X_k)a_k,\qquad a_k=(a_{j,d,k})_{j,d}.$$
有限多个初始矩可任意补为 $K$ 元素。

**A（真正非对角的权刚性）**。若在无穷多个不同的好普通有理素数的同一实际系数位，全部所用 $h_{j,d}$ 和全部输出 germ 同在原整参数中整，则 $M\in\operatorname{Mat}K(X)$：不能真正依赖权变量 $T$，即使容许不同层和两条原行互相补偿，也不需要 $M$ 是通用整算子。

**B（混合不能降低最高活跃层的 Gevrey 阶）**。不需任何有限位整性。对任一非零行 $M_i$，令 $J$ 为它使用的最高 $j$。则其输出的奇 Taylor 系数满足
$$\limsup_{k\to\infty}\frac{\log|[z^{2k-1}]\widetilde h_i|}{k\log k}=2J.$$
故有非零高层项 ($J\ge1$) 的固定上述有理非对角混合不能成为收敛 germ；在任一严格解析原参数中同样不能收敛。这里所有极、系数、CM 参数都是原输入。对有限初项的补值不影响结论。

## 2. 两种极支撑在所允许的有理膨胀下仍严格分离

设 $R_d>0$ 为 $\xi=z^2$ 中原行最近极模，$\mathcal P_d$ 为其全部最近极。偶性保证平方后是单值亚纯函数且极仍简单。逐一减掉最近极主部再在下一极之前取 Cauchy 圆，有
$$c_{d,k}=\sum_{\lambda\in\mathcal P_d}A_{d,\lambda}\lambda^{-k}+O((R'_d)^{-k}),\qquad R'_d>R_d,$$
每个 $A_{d,\lambda}\ne0$。同时 $|c_{d,k}|\le C_dR_d^{-k}$。参见 [7700f21d R1](../../GPT62-ShaPair-7700f21d-20261212/results/R1-bernoulli-towers-linear-independence.md) §1；这里还要证明膨胀后的跨行分离。

对任意 $\alpha\in\mathbf Z^m$ 设 $s_\alpha=\prod_i b_i^{\alpha_i}>0$，$\ell_\alpha=s_\alpha^2$。若有跨行的相同缩放极 $\lambda/\ell_\alpha=\mu/\ell_\beta$，取其平方根 $z_1,z_2$（原极的实际复 lift），得 $z_1/s_\alpha=\pm z_2/s_\beta$。把有理比例写为 $A/B$，$A,B$ 为正互素整数且素于 $137\cdot219$。于是投影到 $E(\mathbf C)$ 后有 $[A]P=\pm[B]Q$（或交换 $A,B$）。左、右的奇阶 Gaussian annihilator 分别仍为 $(137),(219)$：因乘上的整数在该点奇阶部分上可逆，二次扭的另一个源无关。二者不同，矛盾。故两个实际行的极在全部允许的缩放下不交；不是假定不同半径或不同辐角。

## 3. 指数–多项式关系的精确排除

先证明对任意非零 Laurent 多项式族
$$P_{j,d}(T,X)=\sum_\alpha P_{j,d,\alpha}(T)X^\alpha\in K[T,X_1^{\pm1},\ldots,X_m^{\pm1}],$$
令
$$S_k=\sum_{j,d,\alpha}P_{j,d,\alpha}(k)\ell_\alpha^k w_k^j c_{d,k}.$$
则 $S_k$ 不会在所有充分大 $k$ 为零，并且它的 $\limsup \log|S_k|/(k\log k)$ 恰为最高非零层 $J$ 的 $2J$。

证：固定一复嵌入。不同 $\alpha$ 的 $\ell_\alpha$ 互异，由乘法独立性。先在最高层 $J$ 的非零项中选最大 $A=\ell_\alpha/R_d$；对同一行 d 至多一个 $\alpha$ 能取这个最大值。再于达到最大值的项中取最高多项式次数 $e$。Euler 偶 zeta 恒等式给
$$w_k=(-1)^{k+1}\frac{2(2k-1)!\zeta(2k)}{(2\pi)^{2k}}\ne0,\qquad
\log|w_k|=2k\log k+O(k).$$
因此除去 $w_k^J A^k k^e$ 后，低层由阶乘优势消失，同层低指数由指数优势消失，同指数低次数由多项式优势消失。剩余的主项为
$$\frac{S_k}{w_k^J A^k k^e}=
\sum_{\substack{(d,\alpha)\ {\rm maximal}\\\deg P_{J,d,\alpha}=e}}\ \sum_{\lambda\in\mathcal P_d}
p_{d,\alpha}A_{d,\lambda}
\left(\frac{\ell_\alpha}{A\lambda}\right)^k+o(1),$$
$p_{d,\alpha}$ 是非零首系数。各频率绝对值为1且互异：同一 d 只有一个 $\alpha$，另一 d 的重复由 §2 排除。非空有限指数和的 Cesaro 平方平均趋于各振幅模平方和，严格为正（展开平方并求有限几何级数）。故沿无穷子列归一化量模长有固定正下界。上述全部有限项及 Cauchy 上界又给 $\log|S_k|\le2J k\log k+O(k+\log k)$。上下界得到所称 limsup。

对 $P$ 不含 $j,d$、只为单个非零 Laurent 多项式 $Q(T,X)$ 时，$\sum_\alpha Q_\alpha(k)\ell_\alpha^k$ 的最大正指数项严格占优。因此 $Q(k,X_k)$ 在所有充分大 $k$ 非零，且 $\log|Q(k,X_k)|=O(k+\log k)$（带符号），同样适用于 $Q(k-1/2,X_k)$。故可以清公共分母，把上段的排除及增长结论扩充到 $K(T,X)$ 的任意固定有理函数族。具体地，若
$$\sum_{j,d}L_{j,d}(k,X_k)a_{j,d,k}=0\quad\text{对所有充分大 } k,$$
则除以 $(2k)!$ 后清分母，必须每个 $L_{j,d}=0$。不从某个稀疏零子列得出这个结论。对非零有理行，输出普通 Taylor 系数等于 $2kS_k/Q(k,X_k)$，证明 B。$J\ge1$ 时 limsup 正，因而没有收敛半径；若在另一个严格解析局部参数中收敛，则逆参数代换使其在 z 中收敛，矛盾。

## 4. 原普通矩同余迫使全部矩阵元素没有权依赖

设 $p$ 为 A 假设中的一个好普通素数。必要时在整扩张中采用原 ordinary CM 形式同构 $t=\iota(X)$，$z=c_p\log(1+X)$，其中 $c_p$ 是单位。这是 [R32](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md) 的原形式群，不改变原系数位赋值。对任何一个实际奇整 germ $h$，令 $L=(1+X)\partial_X$。其第 $n$ 不变矩乘 $c_p^n$ 为 $L^nh(\iota(X))(0)$，故整；且 $L^p=L\bmod p$，因为对 $(1+X)^a$ ($a$ 非负整数) 由 $a^p=a\bmod p$ 得证，这些多项式张成多项式环，算子对形式级数连续。于是全部正次矩在归一化后周期 $p-1$。同时对输入及输出施行此恒等式。

固定任何充分大的 $k$，设 $k'=k+(p-1)/2$。去掉依赖于这个固定 $k$ 的有限个有理素数，使 $M(k,X_k)$、$M(k-1/2,X_k)$ 的分母在所选位均为单位；§3 保证两分母是固定非零数。也去掉 $b_i$ 分子分母的素数。对余下的无穷 $p$，
$$M(k',X_{k'})\equiv M(k-1/2,X_k)\pmod{\mathfrak p}$$
由费马恒等式及 $k'=k-1/2\bmod p$ 得出。这里没有预先假定移动分母是单位，而是用固定非零分母的同余得到。输入周期性使 $c_p^{2k'-1}a_{k'}\equiv c_p^{2k-1}a_k$；输出有同样周期性，且与输入用同一 $c_p$。将输出定义代入，得到
$$\big(M(k-1/2,X_k)-M(k,X_k)\big)a_k\equiv0\pmod{\mathfrak p}.$$
其中单位因子 $c_p^{2k-1}$ 已消去，没有假定 $c_p\bmod p$ 属于 $\mathbf F_p$，也没有除以某个可能为零的实际矩。

左侧向量属于固定数域 K，且固定 k 后独立于 p。在无穷不同有理素数的所选位上为零剩余，故严格等于零（非零代数数的主分式理想只有有限素支撑）。上述对**每个充分大固定 k** 均成立，允许其有限例外集随 k 变。故 §3 的有理关系排除逐行给
$$M(T-1/2,X)=M(T,X).$$
在 $K(X)$ 的代数闭包上，T 的有理函数若有有限极点，非零平移周期产生无穷多个极点，矛盾；故为 T 的多项式。正次数多项式在非零平移后最高非零差项不消，仍矛盾。于是全部元素与 T 无关，A 得证。

## 5. 原课题用途、严格限制

18c4d0b7 R2 只处理单一原行的标量有理权或阶乘比乘子；本篇允许整个两原行、全部有限 Bernoulli 层之间的固定有理非对角混合，且使用的是已经证明整的 $D F_{j,d}$，不是假想整 $F$。B 说明即使跨层用矩阵相消也无法免费获得复收敛性，A 则从实际输入整性强制权依赖消失。这一类混合不能解决当前复阶乘成本。纯 dilation 的有理函数仍允许；含有非超几何、移位、非线性或随截断变化的算子未被排除。尤其没有把原中央 Mellin 矩非零当作任何已选单位矩，也没有证明额外正赋值下界。

G1 否定只在原普通 R32 确实适用的位提供深度四；本篇并未扩大到不适用的位或惰性素数。没有新成功的通常主部素数；G1/G2 仍开放。未调用未审外部定理或 Lean，未穷尽最新同行先权。下一步应将矩阵构造移出这个固定有理权–dilation 类，而非重复单层或双行的相消检验。