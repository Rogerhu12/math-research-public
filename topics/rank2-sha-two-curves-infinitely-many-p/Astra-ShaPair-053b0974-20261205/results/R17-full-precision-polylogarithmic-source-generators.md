# R17：全部大分裂研究素数上的 polylog 源与零精度损失

**状态：已证明的中间结果；主目标未证。** 2026-12-05。这里“源”指原高斯迹递推所用的真除法核，不指重建后完整轨道和的次数。保留 R11–R14 的全部旧标记、权、étale 节点及第二数字。

## 1. 精确结论与已登记输入

设 $p\equiv1\pmod4$ 充分大，$p=\pi\bar\pi$，$n=(p-1)/4$。R14 的节点群为
$G_p=\mathbb F_p^\times/\mu_4$，原变量为 $L=P/\tau$，真源为
$Z_b=k_b/(b\tau)$（此处 $b$ 是有理正素数）。则存在至多
$\lfloor\log_2 n\rfloor$ 个素数 $b\le(\log p)^2$，使同一原 $L$ 模去一个全局常数以后，能由这些 $Z_b$ 通过整且可逆的有限轨道算子重建。任意模 $\pi^r$ 的重建均不损失精度；特别原两数字只需源模 $\pi^2$。

对每个 $p$，这些真有理源行有共同分母，其次数和对数高度为
$O((\log p)^5)$。对整个窗口 $X\le p\le2X$，可在选择 $p$ 以前固定一个共同分母，次数和对数高度为 $O((\log X)^6)$。隐含常数与 $p,X$ 无关。

直接使用已登记：
- 本会 [R14](R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md)：$k_b/w$ 的真有理式、$b$-division 多项式的高度、原完整母判据及仅允许全局共同平移的证明。
- #86 [R34](../../Astra-ShaPair-c9c9d1e4-20261205/results/R34-unit-denominator-reconstruction-of-the-original-gaussian-trace.md)，提交 a6c3d9734db52577afbb41f799c62e046e3ecd72：原方程的单位分母逆及多个生成元的全局拼接。
- 用户明确允许的指定 Lean Dirichlet GRH，核对范围见下一节；以及已刊 LLS Theorem 1.1(2)。

#86 [R35](../../Astra-ShaPair-c9c9d1e4-20261205/results/R35-a-fixed-division-source-at-infinitely-many-split-primes.md)，提交 b1c914ee3c05638b48b2c0695e2ace7eb9ab6c3f，已在一个无穷稀子族给出四个固定源、共同次数21，或单个固定源次数至多420。本结果新增的是对**每个**充分大分裂 $p$ 的覆盖，并不替换或重做该子族结论。

## 2. 正式 Dirichlet 输入的陈述与公理审查

指定仓库 [TomasOrtega/RH](https://github.com/TomasOrtega/RH/tree/a6ac91a412dcbaab31801355ec5707024a71bf65) 的实际路径是
[extracted/lean/src/Main.lean](https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Main.lean)
和 [Statements.lean](https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Statements.lean)，不是根目录 Main.lean。两文件 blob 分别为
dbd5db70bc11b35f18fa5751216ab335321e7bfc、
1cd1bce93344065936b2b392b23306254e0785ef。

已逐条核对需要的复陈述：任意正模数及任意复 Dirichlet 角色，其 $L$ 函数在 $0<\Re s<1$ 的零点均满足 $\Re s=1/2$；配套半平面非零定理排除 $\Re s>1/2$ 的零点（主角色 $s=1$ 单独处理）。Main 的 LFunction_eq_zero_re、LFunction_eq_zero_re_of_isPrimitive 和 LFunction_ne_zero_of_half_lt_re 因而覆盖 LLS 使用的普通 Dirichlet GRH，包括非本原角色归约所需陈述。这里不使用数域上任意 Artin $L$ 函数的 GRH，也不使用椭圆曲线 GRH。

公开独立核验记录：
[mrubinst/grh-lean-verification 的 axioms.out](https://github.com/mrubinst/grh-lean-verification/blob/3f4ae74ead6ece45cc34693d6e8158d3d9bafc9b/axioms.out)
（blob 6681b0dbcb083a4c9e55470d0798c94058e93e23）对五项主定理逐项输出仅 propext、Classical.choice、Quot.sound，展开陈述并成功退出。另核对
[homeowmorphism/riemann-hypothesis-original 的 as-published 固定树](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/40e56bab026552e089d7afcfeff08d2defb9c005)
与 Tomas 指定提交的 extracted/lean：src 树及三个构建输入逐个完全相同：

| 对象 | Git 对象号 |
|---|---|
| src | b41b516b1f7baee4d83ced235ecc71fd43c97695 |
| lake-manifest.json | b4d1ec31575a26b2159ec3a262b482bc051f3f6f |
| lakefile.toml | 07e85dc8afcf28b4885a8f092154c8b74c8cf800 |
| lean-toolchain | a8afa7d1b02d96f0671eba854a8dc4b416beb473 |

[该源树的核验记录](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/verification/RESULTS.md)
明确针对冻结的 as-published 树，记录构建、主定理陈述、公理和独立 kernel/export 检查。本会亲读文件并比对上述对象号，**没有声称在当前终端重新完成该大规模编译**。因此按用户对 Lean 的明确许可，调用的就是与所需陈述一致且无额外公理的普通 Dirichlet GRH 输入。

## 3. 每个 $p$ 的短素数生成元

引用 Y. Lamzouri, X. Li, K. Soundararajan,
*Conditional bounds for the least quadratic non-residue and related problems*,
Math. Comp. 84 (2015), 2391–2412，
[DOI](https://doi.org/10.1090/S0025-5718-2015-02925-1)；
使用 [arXiv:1309.3595v3](https://arxiv.org/abs/1309.3595v3) 的修正稿 p.2 Theorem 1.1(2)，并核
[corrigendum](https://doi.org/10.1090/mcom/3261)。不用旧版本其他定理的过时常数。

该定理说：在 Dirichlet GRH 下，$q\ge3000$ 若没有小于 $(\log q)^2$ 的素因子，则对任意真子群
$H\subsetneq(\mathbb Z/q\mathbb Z)^\times$，存在素数
$\ell\le(\log q)^2$ 的剩余类不在 $H$。取 $q=p$ 为充分大素数，因 $p>(\log p)^2$，关于素因子的前件自动成立。

所以所有素数 $b\le(\log p)^2$ 的剩余类生成 $\mathbb F_p^\times$：否则所生成的真子群违反上一定理。投到 $G_p$ 后仍生成。依次选取一个不在当前已生成子群中的素数；每次子群阶至少加倍，故至多 $\lfloor\log_2 n\rfloor$ 步终止。全部所选 $b<p$，特别原 $b$-division 源在研究特征为 tame。

## 4. 用原递推在每个深度整重建

记 $\sigma_b$ 为原节点的 $b$ 乘法置换，$o_b$ 为其在 $G_p$ 中的阶，
$a_b=\omega(b)/b\equiv1\pmod\pi$。R14 的原方程是
$$
 (1-a_b\sigma_b)L=Z_b+(1-a_b)\kappa/\pi ,
$$
其中 $\kappa$ 是**所有节点共同的**常数。定义
$$
 e_b={1\over o_b}\sum_{j=0}^{o_b-1}\sigma_b^j,\qquad
 S_o(a)=\sum_{j=0}^{o-1}a^j,\qquad
 Q_o(a,\sigma)=\sum_{j=1}^{o-1}(1+\cdots+a^{j-1})\sigma^j .
$$
因为 $o_b\mid n$，$o_b$ 是 $\pi$ 单位；又
$S_{o_b}(a_b)\equiv o_b\pmod\pi$，亦为单位。R34 的整恒等式给
$$
 I_b=-Q_{o_b}(a_b,\sigma_b)/S_{o_b}(a_b),\qquad
 (1-e_b)L=I_b(1-e_b)Z_b.                         \tag{1}
$$
这对 $a_b=1$ 也成立：多项式证明先消去因子 $a-1$，不在取值后除它。式(1)不除 $1-a_b^{o_b}$，故不需要非 Wieferich 条件，也不损失一位精度。

取上一节得到的生成元 $b_1,\dots,b_t$。有限阿贝尔群中的平均投影可交换，其乘积为共同不变子空间的投影，亦即
$\prod_j e_{b_j}=e_{G_p}=n^{-1}\sum_{g\in G_p}g$。望远镜展开得
$$
 L-e_{G_p}L=
 \sum_{j=1}^{t}
 \left(\prod_{i<j}e_{b_i}\right)
 I_{b_j}(1-e_{b_j})Z_{b_j}.                       \tag{2}
$$
所有系数均 $\pi$ 整；等式可直接模任意 $\pi^r$。这只减去一个全局均值，并未分别把不同轨道的常数设成零。R11–R14 的原母判据允许这一共同平移，计算时保留同一组原 $J_r$，并在替换 $L$ 后重新计算整个二次、三次混合多项式，不能分别改动各项。因此(2)重建的仍是两条原曲线的完整读数，而非修改局部条件的对象。

## 5. 真有理源的次数和高度预算

沿用 R14，置 $t=x^2$、$w=y/x$。奇素数 $b$ 的
$$
 G_b(t)=\prod_{T\in E[b]\setminus\{O\}/\mu_4}(t-x(T)^2),
 \quad \deg G_b=(b^2-1)/4,\qquad
 {k_b\over w}={4tG_b'\over bG_b}.
$$
$G_b$ 是 $\mathbb Q[t]$ 中首一多项式，R14 已证明其对数高度 $O(b^2)$；
$b=2$ 的源为 $(3t-1)/(2(t-1))$。包含 $Z_b$ 的另一因子是原共同框架 $w/\tau$ 和标量 $1/b$，不能据此删去框架；标量分母以 $2\prod b^2$ 整化即足，增加的对数高度只有 $O(\sum\log b)$。

逐 $p$ 取
$$
 D_p(t)=(t-1)\prod_{\substack{b\ {\rm selected}\\ b>2}}G_b(t).
$$
选出的个数 $O(\log p)$ 且每个 $b^2=O((\log p)^4)$，故
$\deg D_p,h(D_p)=O((\log p)^5)$。乘上 $D_p$ 后每个源行分子的高度也满足同一界；乘积高度的二项式成本以总次数吸收，导数成本 $O(\log b)$ 亦被吸收。

对窗口，令 $B=(\log(2X))^2$，先于 $p$ 固定
$$
 D_X(t)=(t-1)\prod_{\substack{b\le B\\b\ {\rm odd\ prime}}}G_b(t).
$$
不用任何素数分布估计，$\sum_{b\le B}b^2\le\sum_{j\le B}j^2=O(B^3)$ 已给
$\deg D_X,h(D_X)=O((\log X)^6)$，以及全部已整化分子的同一高度界。
在原非零 $\bar\pi$-torsion 节点这些分母是单位：$b<p$，tame $b$-torsion 与非零 $\bar\pi$-torsion 不相交；$t=1$ 为旧二挠坐标，也不相交。原 Hensel 框架的导数为单位，故在模 $\pi^r$ 的读取中不另损精度。

## 6. 仍未支付的数学项

(2) 的算子含长度可达 $n$ 的真实轨道。小的是输入源的次数和高度；重建后的完整有理函数、移动 étale 节点、$\tau$ 框架与四个原 $J_r$ 并没有因此固定或获得同样的小次数。LLS 只提供生成元，不提供原迹非零。

需要继续证明：无穷多个研究 $p$，至少一条原曲线的完整两数字读数不在 $\pi^2$ 中；或者找到同一实际非零矩阵的足够额外估值，并完成相应跨 $p$ 比较。上述源界和零精度损失尚不足以给出此结论。主目标及后续整个 $\Sha$ 有限性均未解决。
