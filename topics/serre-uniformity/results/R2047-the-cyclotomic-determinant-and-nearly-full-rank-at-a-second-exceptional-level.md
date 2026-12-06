# R2047：同一圆分行列式给原有理高度的小于二次界与第二异常层的近满秩

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。本文改进 R2020 对缺失旋转的全有理高度界，并把改进消费到同一原曲线的第二异常层；没有由必要秩推出单个第一层异常素数的绝对界。

设 $E/\mathbf Q$ 非 CM，$p>37$ 是原异常素数，$J=j(E)$。记 $N=p+1$，$C$ 为实际非裂 Cartan 的射影旋转群，$H=\mathbf Q(\mathbf P E[p])$；实际 $|C|=N$，所用 Furio–Lombardo 全像输入与全球标定见 [R2030 开头及 §2](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md)。令 $e=\pm1$ 是 $p$ 模三的代表。采用同一有理椭圆曲线与原点
$$
 A:Y^2=X^3-\frac{1728J^{2e}}{(J-1728)^3},\qquad Q_L\in A(H),\quad L\in\mathbf P(E[p]).
$$
记 $W$ 为这些 $Q_L$ 在 $A(H)\otimes\mathbf Q$ 中的旋转张成。对 $h\mid N$，若 $d=N/h$ 次圆分表示不在 $W$ 中，且 $h\le\sqrt p$，则有绝对一致界
$$
 \mathrm h(J)\ll p^2\left(\frac{\log(2h)}{\log p}+\frac1{\log\log p}\right). \tag{1}
$$
实际可能缺失的槽只需取 $h\ge2$：R2030 §3 式 (4)–(5) 在 $k=1$ 时给 $\bar F_1=w_0$ 为单位，已对全部原有理 $J$ 支付 $d=N$。式 (1) 在 $h=1$ 的形式蕴含当然仍真，但不是新增覆盖。

这里 $\mathrm h(J)=\log\operatorname{den}J+\log^+|J|$，允许 $J$ 整或非整、任意真实商二次域，亦允许 $\bar J=0,1728$。

给定 $c>0$，在下列两种原情形之一，存在只依赖 $c$ 的 $\delta>0$，使所有充分大 $p$ 均有
$$
  \mathbf Q(\zeta_{N/h})\ \subset W\quad (h\mid N,\ h\le p^\delta),\qquad
  \dim_{\mathbf Q}W\ge N-O_c(p^{1-\delta/2}). \tag{2}
$$

- 原 $p^2$ 像仍在非裂 Cartan 正规化子中（此项可固定 $c=1$）。
- 同一条 $E$ 另有异常素数 $q>37,\ q\ne p,\ q\ge cp$。两个真实商域可以不同。

按 R2020，每个由 (2) 给出的复角色 $\chi$ 均有同一 $L(A/K,\chi,1)=0$，$K$ 是原 $p$ 次 Cartan 商域。证明也直接适用于任何已经有 $\mathrm h(J)\ge c p^2$ 的原族。单个孤立异常素数仅知高度线性下界时，(1) 仍容许第一层。

## 一、真实整数关系和坐标

[原六层 Tate 与无挠比较，§§1–5](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md) 给以下输入。解扭到 $A_0:s^2=t^3-1728$ 后，所有线的邻点在 $p$ 同约化，形式核无挠。故每个缺失的非平凡圆分分量所给的零次整数关系在实际点上等于零。令 $\sigma$ 是 $C$ 的生成元。取整权
$$
 c(\sigma)=\Big(\sum_{l=0}^{h-1}\sigma^{dl}\Big)\prod_{r\mid d,\ r\ {\rm prime}}(1-\sigma^{d/r}). \tag{3}
$$
前因子投到阶整除 $d$ 的全部特征上，后因子在其中恰保留精确阶 $d$。全部转动行 $c_b=\sigma^b c$ 张成 $\varphi(d)$ 维的有理空间，它们的 $\ell^1$ 范数至多 $s=h\,2^{\omega(d)}$。所有行的积分关系均可使用，选行不必与转动相容。没有在整数点群上以任意圆分数作纯量乘法。

抽象地以 $\mathbf F_{p^2}$ 的一个线性标架识别真 Cartan，非裂 torus 的特征标号可取 $t\in\mu_N$；通过一次旋转令所选无穷线对应 $t=1$。射影线 $\mathbf P^1(\mathbf F_p)$ 上的仿射坐标限制于余下 $p$ 个点，是
$$
  s_0(t)=A+B/(t-1),\qquad B\ne0,
$$
其中 $A,B\in\mathbf F_{p^2}$，所有这些取值都在 $\mathbf F_p$，各一次。确实乘法 torus 的分裂坐标是两共轭线性形式之比，仿射坐标是其分式线性函数。每个原 Tate 处可先用同一实际旋转把真正的乘法线移至 $t=1$，不影响全体整数关系。此后本地的射影标架与固定标架差一个仿射变换 $s_0\mapsto a_0s_0+b_0,\ a_0\ne0$，分别由选择 $\zeta_p$ 的嵌入和统一改变泰特参数 $T_0$ 实现。若改变 torus 两本征线的先后，$t\mapsto t^{-1}$ 在保持 $1$ 的这一场合仍对应仿射坐标变化；也可自始固定两本征线之一。每个地方允许有自己的旋转和嵌入。具体地，若真实标号为 $s_q=a_0s_0+b_0$，则把 $T_0$ 换为 $T_0\zeta_p^{b_0}$，把所选原根换为 $\zeta_p^{a_0}$。之后公式使用同一抽象 $s_0$ 和同一组整权行；局部旋转只从已经全部成立的关系中另选相应平移。

## 二、所有互异频率列线性独立，直到圆分维数

对 $\zeta=\zeta_p$ 及原转动行定义
$$
 V_j(b)=\sum_{t\ne1}c_b(t)\zeta^{j s_0(t)},\qquad j\in\mathbf F_p.
$$
任意 $m\le\varphi(d)$ 个不同 $j$ 给线性独立的列（以全体 $b$ 为行）。只须在 $\mathbf Q(\zeta_N,\zeta_p)$ 上换到各个精确阶 $d$ 的特征行；取其中任意 $m$ 行即可证明列秩。取一个 $p$ 上的地方使特征值约化为 $t^k$，各行 $1\le k\le p$ 不同，亦即 $k$ 在 $\mathbf F_p$ 中互异。记 $\lambda=\zeta-1$。在第 $j$ 列展开 $(1+\lambda)^{j\tilde s}$，其中 $j,\tilde s$ 取非负整数代表。在各列上使用阶 $v=0,\ldots,m-1$ 的 Newton 差商，分母是不同 $j$ 的差积，在 $p$ 处皆单位。由于 $\binom{j\tilde s}{i}$ 关于 $j$ 在特征零的次数至多 $i$，第 $v$ 差商的前 $v$ 项**精确**相消；该列除以 $\lambda^v$ 后的约化是
$$
 \frac1{v!}\sum_{t\ne1} t^k s_0(t)^v .
$$
这个逐列约化避免在行列式总赋值超过 $p-1$ 时误截断。置 $G_b(k)=\sum_{t\ne1}t^k/(t-1)^b$。有 $G_0(k)=-1$（$1\le k\le p$），以及 $G_b(k+1)-G_b(k)=G_{b-1}(k)$（$1\le k<p$）。积分常数用 $k=1$ 定；$b<p$ 时离散原函数存在，首项为 $-k^b/b!$。因 $B\ne0$，第 $v$ 列是 $k$ 的精确 $v$ 次多项式，首项 $-B^v/(v!)^2$。各 $k$ 的 Vandermonde 非零。因此回到原整行，必能选出 $m$ 条使这 $m$ 列的行列式不为零；所得数实际在 $\mathbf Z[\zeta_p]$ 中。

## 三、许多嵌入可共用一个小频率集合

取 $M=\lfloor\log p\rfloor$，$L=\lfloor\log(p/2)/\log M\rfloor$。令 $U_j$ 为 $\le M^j$、所有素因子 $\le M$ 的正整数，$U_0=\{1\}$。取 $\theta=1/\log M$，有
$$
 |U_L|\le p^\theta\prod_{r\le M,\ r\ {\rm prime}}(1-r^{-\theta})^{-1},\qquad
 \log|U_L|\ll \log p/\log M+M/\log M\ll L .
$$
事实上 $r>\sqrt M$ 时每个欧拉项的对数有绝对上界，由 Chebyshev 的素数上界求和即可。更小的素数每项至多 $O(\log\log M)$，总计 $O(\sqrt M\log\log M)$。由乘积 $|U_L|=\prod_{j=1}^L|U_j|/|U_{j-1}|$，有某 $j$ 的相邻比被绝对常数所界。对于充分大 $p$，首步比值 $M$ 太大，故 $j\ge2$。固定
$$
 U=U_j,\qquad B_0=U_{j-1},\qquad |U|\ll |B_0|,\qquad
   a[1,M]\subset U\quad (a\in B_0).
$$
全体 $u\in U$ 均小于 $p$，两不同整数不发生模 $p$ 合并，并有 $\log |U|\ll\log p/\log\log p$。在 $h\le\sqrt p$ 时 $\varphi(d)>|U|$ 对所有大 $p$ 成立，例如 $\varphi(d)\ge\sqrt{d/2}$ 及 $|U|=p^{o(1)}$ 已足够。用上节为这组 $U$ 选择 $m=|U|$ 条整行，固定代数整数
$$
 0\ne \Delta=\det\big(V_u(b)\big)_{b,u}\in\mathbf Z[\zeta].
$$
每一复嵌入下的平凡 Hadamard 界为 $(s\sqrt m)^m$。

## 四、同一行列式的有限位和无穷位

设 $q\mid\operatorname{den}J$，$v=v_q(\operatorname{den}J)/(6p)\ge1/6$，且 $q\equiv\pm1\bmod p$，故 $q\ge p-1$。令 $T_0$ 为原六宽尖在非乘法邻点处的统一参数，$v_q(T_0)=v$。上述同一真运输使这 $p$ 个参数正是 $T_0\zeta^{s_0(t)}$（在适当嵌入下）；余下乘法邻点参数赋值 $p^2 v$。取归一化的固定尖积分
$$
 \ell(T)=T+\sum_{n\ge2}b_nT^n,\qquad
 b_n\in n^{-1}\mathbf Z_q,\quad b_n=0\ \ (n\not\equiv1\bmod6).
$$
这由固定 $A_0$ 的整尖微分给出。R2020 的整数点群关系逐行取积分为零。这里 $A_0$ 的唯一尖 $O$ 就是群原点，$\ell$ 从 $O$ 积分而无常数。原源六标记解扭后，各非乘法邻点都在此同一盘，乘法邻点的单位归一即使不同，也只用其 $p^2v$ 的深度。任何共同平移的常数亦被各行总系数零消去。记真实嵌入为 $\zeta\mapsto\zeta^{(q)}$。对每个 $a\in B_0$，改取 $\zeta\mapsto(\zeta^{(q)})^{a^{-1}\bmod p}$，这就在 $p-1$ 个绝对嵌入中取了 $|B_0|$ 个不同嵌入，未要求它们在 $\mathbf Q_q$ 上给不同的素理想。这只是用真实 Tate 恒等式估计代数整数 $\Delta$ 的不同共轭，没有对 $T_0$ 或任何无限级数施加另一个、不连续的域自同构。该嵌入下第 $a$ 列仍是**真实首项**；第 $an$ 列正是其中的真实第 $n$ 个频率，$2\le n\le M$。从第 $a$ 列减去（按关系的符号，等价于加上）$\sum_{n=2}^M b_nT_0^{n-1} V_{an}$ 的相应组合，该操作不改变行列式。所得每个坐标赋值至少 $Mv$。确实 $n>M$ 需要 $(n-1-M)v\ge v_q(n)$，若 $q\nmid n$ 立即；若 $q^b\mid n$，则 $q^b-1-M\ge6b$ 对大 $p$ 成立。原乘法邻点的额外项也被此界涵盖。其余列全整。所以固定的同一 $\Delta$ 满足
$$
 v_q\big(\operatorname N_{\mathbf Q(\zeta)/\mathbf Q}\Delta\big)
       \ge |B_0|\,M v.
$$
在这里取的是所有 $p-1$ 个嵌入的乘积，含相同 $q$ 素位的正确局部次数。

在无穷位记 $Q=\exp(2\pi i\tau)$，$t_0=|Q|^{1/(6p)}$，$\tau$ 位于标准基本域。在固定尖附近有 $\log^+|J|=-\log|Q|+O(1)$，远离尖时此项有绝对上界。若 $t_0\ge c/p^2$，则 $\log^+|J|\ll p\log p$，本段可仅在所有嵌入用平凡 Hadamard 界。否则每个整行的群和为零，尖积分给某个固定复周期格中的数；绝对值 $\ll s t_0$。因 $s\le hd=N$（去掉平凡 $r=2$ 因子也无妨），可取绝对 $c$ 使该周期真为零。故这些是复数的零和。固定尖积分解析，有绝对 $C>1$ 使 $|b_n|\le C^n$。各 $a\in B_0$ 的实际嵌入同样作上述列运算，误差逐行至多 $s(2C)^{M+2}t_0^M$，包括乘法邻点。Hadamard 表明在这 $|B_0|$ 个嵌入上，每次皆可将平凡界再乘 $(2C)^{M+2}t_0^M$。这一步只在确定整行无周期后才作复线性组合。

绝对范数是非零整数。将所有有限下界与无穷上界合并，非紧尖情形得到
$$
 \frac{|B_0|M}{6p}\mathrm h(J)
 \le (p-1)m\log(s\sqrt m)+O(|B_0|M);
$$
在另一情形给右端除以左端系数后再加 $O(p\log p)$ 即可。用 $m\ll |B_0|$，$\log s\le\log h+O(\log p/\log\log p)$ 及第三节的界得 (1)。所用 $\omega(d)\ll\log d/\log\log d$ 已由不同素因子乘积至少 $\omega(d)!$ 得出。只须调整绝对常数便含剩余有限小素数；对它们 R2020 的高度界已足。

## 五、同一原曲线的实际秩

[R1838 §1 的周期格定理](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 给 $\prod_{\ell\in T}\ell^{b_\ell}\ll d_T(\mathrm h(J)+1+\log d_T)$，$d_T$ 是所选真实商二次域合成的次数。取 $T=\{p\},b_p=2$ 得 $d_T=2$；取 $T=\{p,q\}$ 及深度均一时 $d_T\le4$。这分别给 $\mathrm h(J)+1\gg p^2$ 及 $\mathrm h(J)+1\gg cp^2$。取 $\delta=\delta(c)>0$ 小到 (1) 右边当 $\log(2h)/\log p\le2\delta$ 时不及该下界的一半，再取 $p$ 足够大，得每个 $h\le p^\delta$ 的 (2)。正则旋转表示中其余特征总数不超过
$$
 \sum_{h\mid N,\ h>p^\delta}\varphi(N/h)
 \ \le\ N\tau(N)p^{-\delta}
 \ \ll_c p^{1-\delta/2}.
$$
特别，每条原曲线的任何非最大异常素数都可在第二种情形取 $c=1$；至多最大的异常素数不受这条消费者约束。所有被计入的真分量都来自同一组原邻点。这里没有将多条曲线或独立取样的素数平均。


## 证明来源和精确范围

推导及独立复核记录见 [同名来源稿](../notes/2026-12-07-the-cyclotomic-determinant-at-smooth-frequencies-and-the-second-exceptional-level.md)，初稿 f771d0d244136cedbc913a241755b81b75c9284a，局部嵌入和唯一尖说明 b488a62c432bad5051abd19d132b47e4ffde929b。根已逐项核查完整证明、R2020 的实际点群关系和 R1838 的整周期构造。

R1838 所用 [Le Fourn, Proposition 4.1 及式 (7)](https://arxiv.org/pdf/1212.4713#page=19) 是一般非 CM 椭圆曲线及同域阿贝尔曲面的独立周期判据；它要求每个复嵌入的指定整周期基条件。R1838 通过同一原深度的图子群、满范数和整 $\mathrm{SL}_2$ 提升逐嵌入支付此条件，故在第五节可用于不同真实商域的两个素数，合成次数至多四。这里没有使用该论文另带 strict $\mathbf Q$-curve 假设的主定理。

固定 $h$ 时 (1) 是 $\mathrm h(J)=o(p^2)$；若只有单个深度一异常素数，周期下界仍只是 $\gg p$，不能与 (1) 矛盾。若两个异常素数的比趋零，也不能直接套用固定 $c$ 的 (2)。全部产生的秩与中央零都属于同一个原邻点轨，未用数值原素数探针。
