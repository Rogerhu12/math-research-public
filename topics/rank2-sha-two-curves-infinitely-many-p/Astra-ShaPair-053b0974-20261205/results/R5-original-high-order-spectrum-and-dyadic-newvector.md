# R5 — 原完整循环的高阶谱、整分离与二进新向量

**状态：已证明，中间结果。**

固定两条原曲线 $E_d:y^2=x^3-d^2x$（$d=137,219$），令 $q\nmid2\cdot137\cdot219$ 为充分大的辅助素数且 $q\equiv3\pmod4$，$H=\mathbf F_q^\times/\{\pm1\}=\langle g\rangle$，$n=|H|=(q-1)/2$ 为奇数。下面给出特征零中的实际非消失，以及继续到二次增广系数时的精确整环限制。通常 $\Sha(E_d/\mathbf Q)[p^\infty]$ 的无穷性目标仍待证明。

## 每个大辅助素数的原两行

固定 $0<\varepsilon<7/52$。对每个充分大的 $q$，每个 $m\mid n$ 满足 $m>q^{45/52+\varepsilon}$，每个精确阶 $m$ 的 $H$ 的复特征，两条原曲线的模 $q$ Dirichlet 扭中央值都非零。在 R39 的共同导子 $137\cdot219\cdot q$ 上取两个原符号行，该特征在两个行上的值也都非零。特别可取 $m=n$。两个原行各自作为 $\mathbf Q[H]$ 上的卷积算子，都有余秩 $O_{E_{137},E_{219},\varepsilon}(q^{45/52+\varepsilon})$。

证明。令 $f_d$ 为 $E_d$ 对应的权二正规化新形式。有理系数、平凡 nebentypus 来自其椭圆曲线模性。一个非平凡 $H$ 特征给一个模素数 $q$ 的偶本原角色 $\chi$；$q$ 不除两曲线导子。Dasgupta–Khan，*Upper bounds for analytic ranks of elliptic curves over cyclotomic fields*，IMRN 2025, no.11, rnaf137，arXiv:2502.19566v1，Theorem 1.2（作者稿 p.2），对所有阶超过上述阈值的本原角色给 $L(f_d\otimes\chi,1/2)\ne0$（单位化中心，椭圆曲线记号为 $s=1$）。取两形式相应阈值的最大者。$n$ 随 $q$ 线性增长，故 $m=n$ 成立。[刊本](https://doi.org/10.1093/imrn/rnaf137)；[作者原文](https://arxiv.org/pdf/2502.19566)。

在共同导子核查真实归一化。记 $A=137\cdot219$，$D_1=137,D_2=-219$，$t_i=|D_i|$，$\eta_i=(D_i/\cdot)$。先将原路径按 $a\bmod q$ 的 $H$ 坐标存入群环，对其旧坐标分别赋权 $\eta_i(a)$。每个坐标系数都是绝对圈，因其旧坐标上的非平凡角色和为零。两行分别在属一 $X_0(32)$ 的正、负号绝对同调直线上。用固定有理符号基或原周期配对，非消失相同。于非平凡 $\chi$ 评价，第 $i$ 行由 [R31 补篇，式 (3)](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) 给为：原 $\Theta_{d_i,q}(\chi)$，乘以非零周期、非零 Gauss 和、非零单位根，再乘以

$$
\prod_{r\mid A/t_i}\{a_r(E_1)-\eta_i(r)(\chi(r)+\chi(r)^{-1})\}.
$$

R31 在 $p$ 商写该式，其证明逐角色进行，在整个 $H$ 上逐字适用：$\eta_i\chi$ 在互素导子的乘积 $t_iq$ 上本原，Gauss 和积公式与 Birch–Stevens 给首项，逐次在新素数用 Hecke 范数给所示乘积。原 $\Theta_{d_i,q}(\chi)$ 等于非零 Gauss 和乘 $L(E_{d_i}\otimes\overline\chi,1)/\Omega_{d_i}^+$。若 $r=73,137$，则 $|a_r(E_1)|=6,22$（依次），而 $|\chi(r)+\chi(r)^{-1}|\le2$。若 $r=3$，则 $a_3(E_1)=0$，因 $n$ 奇而 $\chi(3)$ 不可能有阶四。所有旧因子均非零。特征零中群环是可对角化的，余秩至多是剩余角色数。以 $\varepsilon/2$ 使用上述定理，阶至多 $q^{45/52+\varepsilon/2}$ 的角色数至多 $\tau(n)q^{45/52+\varepsilon/2}$。用标准除数界 $\tau(n)\ll_\varepsilon n^{\varepsilon/2}$ 即得所称余秩。

在相应非平凡扭本身，可精确读出已有秩零定理的范围。对上述任一 $\chi$，$f_d\otimes\chi$ 对应的新形式仍有 $\mathbf Q(i)$ 复乘。它的系数域为 $\mathbf Q(\zeta_m)$：所有好处的系数在该域内，扭新形式的全部系数在该域内由自同构与扭曲相容、强重数一得到；反向取 $\ell\nmid qN_d$ 使 $\chi(\ell)$ 生成 $\mu_m$，Hecke 关系 $a_\ell^2-a_{\ell^2}=\ell\chi(\ell)^2$ 将生成元平方恢复为系数域元素，因为 $m$ 奇仍为生成元。所有其共轭均由相同阶的扭给出。Eichler–Shimura 对应的 $A_{f_d\otimes\chi}$ 的 $L$ 函数是这些共轭之积，于 $1$ 非零。Burungale–Flach，*The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Cambridge J. Math. 12 (2024), 357–415，Corollary 8（作者稿 p.7）给该模阿贝尔簇秩零 BSD，并给其通常全 $\Sha$ 有限。这里有限的是精确阶 $m$ 的扭所附阿贝尔簇。原曲线对应 $m=1$。[刊本](https://doi.org/10.4310/CJM.2024.V12.N2.A2)；[作者稿](https://arxiv.org/pdf/2206.09874)。

## 高阶分量与原二次系数的整分离

固定 $p^j\Vert n$，避开 R39 已列的固定例外，写 $H=P\times H'$，其中 $|P|=p^j$、$p\nmid |H'|$。在 $O=\mathbf Z_{(p)}$ 有整幂等元 $e=|H'|^{-1}\sum_{h\in H'}h$，且 $O[H]=eO[H]\oplus(1-e)O[H]$，$eO[H]\simeq O[P]$。最后同构由群商映射限制得到。R39 的 $p$ 二次系数只见 $e$ 分量；$e(\chi)=1$ 当且仅当 $\chi$ 的阶是 $p$ 幂（含平凡角色）。若 $n$ 有两种不同素因子，则真实满阶特征值对每个 $p\mid n$ 均位于另一整直和项。

令 $\mathcal D=\{m\mid n:m>q^{45/52+\varepsilon}\}$，$r_p=\#\{1\le k\le j:p^k\in\mathcal D\}$。若比非消失更强，精确给出全部这些阶的原特征值及相位，则在零增广、原反演方程的群环模型内，二次系数恰得模 $p^{r_p}$ 的精度。纯 $p$ 分量直接引用 [#84 R1](../../Astra-ShaPair-93e06dda-20261205/results/R1-phased-prime-power-reconstruction-of-the-original-quadratic-class.md) 的式 (2)–(4) 及最优性证明，提交 `9cecb708c4f5578c3c80519480b6c697367254cf`。混合阶不会提高精度：把该文的对称扰动由 $O[P]$ 搬入 $eO[H]$，它在所有非平凡 $H'$ 特征上严格为零；扰动前后照原文用 $[N_d]^{1/2}$ 居中、再平移回去。若 $r_p=0$，在 $O[P]$ 给居中扰动 $c(\bar g+\bar g^{-1}-2)$ 就使二次系数改变任意 $c\bmod p^j$。因为 $45/52>1/2$，不可能有两个不同素数的纯幂均属 $\mathcal D$：其乘积会大于 $q>n$，同时又应整除 $n$。故除最多一个 $p$ 以外，即使掌握所有高阶精确值，这些约束仍不能决定第一个 $p$ 进数字。这个精度陈述只比较群环，未假定所有扰动均来自模形式。

## 一个真实旧形式上的对照及其在 2 处的区别

只在本节比较另一个明确的模形式。它用于辨认好处的 Hecke 系统和高阶非零能够推出哪些结论；题目始终要求原曲线在原水平的新向量。

令 $f=f_d$，$N=N_d$，$F_r(z)=2^r f(2^r z)$，且取

$$ f^*(z)=\sum_{r=0}^4(-1)^r\binom4r F_r(z)\in S_2(\Gamma_0(16N)). $$

每个 $F_r$ 是标准的退化映射像，来自同一个 $f$。这些形式在 $\ell\nmid 2N$ 处都是与 $f$ 具有相同 $T_\ell$ 本征值的形式；$f^*$ 首 Fourier 系数是 1。原来已有 $2\mid N$，故提升水平未增加坏素数的集合。下面的模符号都用原 $f$ 的周期归一化。

对任何奇模数 $M$，将代表符号的积分中变量换成 $w=2^r z$，得到 $\int_{i\infty}^{a/M}F_r(z)\,dz=\int_{i\infty}^{2^ra/M}f(w)\,dw$。正负符号投影也满足同式。对 $a\in(\mathbf Z/M)^\times$ 求和，置 $b=2^r a\bmod M$；上端相差整数不影响积分（尖点原函数的 Fourier 展开是 1 周期的）。群环基元于是是 $[a]=[2]^{-r}[b]$，从而有不依赖任何特征分解的精确恒等式

$$ \Theta_{f^*,M}=(1-[2]^{-1})^4\Theta_{f,M}. $$

在不同奇模数之间投影时 $[2]$ 同步投影，故这些实际模符号保留远离水平的 Hecke 范数递推。对每个 $q$，$[2]^2(1-[2]^{-1})^4=([2]+[2]^{-1}-2)^2$；模 $q$ 的真实旧形式二次类在每个 $p$ 商都为零，甚至乘子本身已在 $I^4$ 中。对 $d=137,219$ 可同时作此比较。

在每条固定的完整避让进程，以及每个 [#52 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) 筛族中，除一个可量化的小子集外，**该旧形式在上一节所有高阶特征处亦非零**。令 $\delta=7/52-\varepsilon>0$。若阶 $m>q^{45/52+\varepsilon}$ 的特征 $\chi$ 使此乘子为零，则 $\chi(2)=1$，故 $\operatorname{ord}_{\mathbf F_q^\times}(2)\mid(q-1)/m<q^\delta$。不超过 $X$ 的全部此类例外素数都整除 $\prod_{1\le h\le X^\delta}(2^h-1)$，取对数给它们的个数为 $O(X^{2\delta})$。对 [#86 R1](../../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md) 的任一固定避让进程，算术级数素数定理给 $\asymp_S X/\log X$，故此例外集在该进程内相对密度为零。对固定 $S,B$，R39 的下界 $\gg_{S,B}X/(\log X)^{3/2}$ 远大于此数。即使采用真实模符号、保持所有好 Hecke 本征值及其跨导子范数，高阶非消失在同一筛族的相对密度一子集仍可与二次类恒零共存。

两形式的具体区别可由 $U_2$ 看出。原曲线在 2 处是加性约化：其整模型在 2 处坏，且 $j=1728$ 排除乘法约化（例如判别式 $64d^6$ 在此有赋值 6，已小于 12，故模型极小）。于是 $U_2f=0$。在 $\langle F_0,\ldots,F_4\rangle$ 上由 Fourier 展开 $U_2F_r=2F_{r-1}$（$r\ge1$）。这些 $F_r$ 以互异首指标 $2^r$ 线性独立，因此这个空间的 $U_2$ 核正是 $\langle f\rangle$，而 $U_2 f^*$ 的首 Fourier 系数为 $-8$。对照不能代替原新向量；从 $U_2 f=0$ 到原二次系数的额外算术限制仍须建立。

