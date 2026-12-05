# 固定 Gaussian CM 标记处原留数的外部文献增量

2026-12-05 UTC。接 [第一轮文献核查](literature-status-20261205.md)。以下“正文”指已取得作者或出版社原文，并核读所列定理及相关论证。“摘要”指仅核作者的项目说明，不据此调用定理。

本题固定 $E_d:y^2=x^3-d^2x$，$d=137,219$，需要某个固定 $d$ 在无穷多个不同研究素数 $p$ 上有通常 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。本会惰素数方向已有同一 CM 标记的原行列式 $W_p$，无穷多惰 $p$ 满足 $v_p(W_p)\le3$ 即够。另一充分入口是无穷多个普通 $p$ 上，至少一条原曲线的指定广义 Kato 类非零。下面区分真正变化的研究素数、辅助指标和取值点。

## 已取得正文的固定 CM 点与超奇结果

1. **Cormac O’Sullivan、Morten S. Risager**，*Non-vanishing of Taylor coefficients and Poincaré series*，arXiv:1008.5092v3，Theorem 1.3、Proposition 5.1。对九个指定 CM 判别式，满模群权十二的 $\Delta$ 在 CM 点的每个不受椭圆稳定子强迫为零的 Taylor 系数均在特征零非零。特别在 $i$，归一化偶数项 $p_{2m}(0)$ 模固定素数 $5$ 随 $m$ 的奇偶为 $1,3$。这确实是一个指定 Gaussian 点的全次数非消失结论。它检测一个固定形式、一个分裂的约化素数；没有把次数 $p+1,2(p+1)$ 与约化素数同步，也没有评价原两行的行列式。[正文](https://arxiv.org/pdf/1008.5092v3)

2. **Jit Wu Yap**，*A new proof of Merel’s uniform boundedness theorem*，arXiv:2611.39721v1，§3，Theorem 3.3、Proposition 3.4。输入是在 $X(1)$ 上的有理函数 $F$，零极均落在模 $p$ 超奇的 CM 点，取论文的尖点正规化。对 $F(j)$ 作 $p$ 幂 Tate 范数的对数微分，得到 $X_0(p)$ 上的全纯 $U_p$ 不变微分 $\omega_F$，并证明 $\int_0^Q\omega_F=0$ 对每个 $Q\in J_0(p)(\mathbf Q)$ 成立。这里受控制的是 Jacobian 有理点上的积分。定理没有指定原 level $800$ 标记上的两个 divided Ramanujan/Cartier 读数，也不给这些读数的剩余非零。[正文](https://arxiv.org/html/2611.39721v1)

3. **Kathrin Bringmann、Pavel Guerzhoy、Ben Kane、Michael Mertens、Larry Rolen**，*On $U_p$-congruences for meromorphic modular forms with supersingularity*，arXiv:2606.14020v1，Theorem 1.1、Corollary 1.2。满模群的亚纯尖形式 $F$ 有整 Fourier 系数，唯一内极点对应于一条定义在 $\mathbf Q$ 上、在 $p\ge5$ 好超奇的曲线。定理给 $f\in S_k(\mathrm{SL}_2(\mathbf Z),\mathbf Q_p)$ 与 $\varepsilon\ge0$，使 $(F-f)|U_p^m$ 的尖点 Fourier 系数满足依 $m$ 线性增长的整除下界。某些权 $S_k=0$ 时可取 $f=0$。即使在 Gaussian 超奇情形，所估的是尖点系数的整除，作者未给某个指定 CM 点处原留数的低赋值。[正文](https://arxiv.org/abs/2606.14020v1)

4. **Manvir Jaswal**，*The rational points of the non-split Cartan modular curve of level 121*，arXiv:2611.25183v1，另有 DOI 10.5281/zenodo.24061906。Theorem 1.1、引言的局部比较及 §11 对 $X_{\rm ns}^+(121)$ 的指定 CM 留数圆盘确实比较了微分展开、Mordell–Weil 对数及高度。所用研究素数为 $17,43$，在相应 Hecke 块中对数被 $p^2$ 整除而高度赋值为一，结合该曲线的整体输入得到有理点恰为七个 CM 点。这是原标记局部首位有具体值的实例，曲线、Hecke 块及两个计算素数均已固定。结论不含我们的原 $W_p$，也不含无穷多个研究素数。[正文](https://arxiv.org/abs/2611.25183v1) · [作者版本](https://manvirjaswal.github.io/papers/xns-121/jaswal-xns-121.pdf)

## 已取得正文的 Kolyvagin 系统与通常主部

5. **Ashay Burungale、Francesc Castella、Giada Grossi、Christopher Skinner**，*Non-vanishing of Kolyvagin systems and Iwasawa theory*，Cambridge J. Math. 14 (2026), 285–348，DOI 10.4310/CJM.260514224852。Theorem A 取好普通奇 $p$ 和满足 (Heeg)、(disc)、(tor) 的辅助虚二次域 $K$，要求 $p$ 在 $K$ 分裂并假设有理反圆分主猜想。结论是某个导数指标 $n$ 的 Heegner 类非零。Corollary A 精确给最小 $\nu(n)=\max(r^+,r^-)-1$，其中 $r^\pm$ 是 $K$ 上通常 Selmer 的两个本征余秩。较高的余秩与某个导数非零完全相容。Theorem C 的圆分 Kato 系统要求 $E$ 无 CM、好普通 $p$、$E(\mathbf Q_p)[p]=0$ 及有理圆分主猜想；同样只给某个导数指标非零，Corollary C 的最小指标等于严格局部条件定义的 fine Selmer 余秩。两条原曲线都有 CM，且本题需要指定给出通常余秩上界的层。对同一个固定 $p$ 变动 $n$ 不能供应它。[作者正文](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf) · [出版记录](https://doi.org/10.4310/CJM.260514224852)

6. **Ashay A. Burungale、Shinichi Kobayashi、Kazuto Ota**，*$p$-adic $L$-functions and rational points on CM elliptic curves at inert primes*，J. Inst. Math. Jussieu 23 (2024), 1417–1460，DOI 10.1017/S147474802300021X。该文确实取 CM 域惰的 $p\ge5$。Proposition 3.5 的整个通常 $\Sha(A_\chi/\mathbf Q)$ 有限以前件 $\operatorname{ord}_{s=1} L(\varphi\chi^{-1},s)\in\{0,1\}$ 得到。Theorem 1.5 从原 CM 曲线通常 Selmer 余秩为一且该 $p$ 主部已有限，推出解析秩一。本题有理秩二，选择低秩扭曲所得结论只作用在对应扭曲。[出版正文](https://doi.org/10.1017/S147474802300021X)

7. **Peter Graham**，*The $p$-primary Tate–Shafarevich groups of elliptic curves in cyclic extensions and their invariant parts*，Hexagon 2612.00109 v3，作者标签对应提交 aafb12ea034017cc2c86081cea1cca1ad43e9793，DOI 10.5281/zenodo.24729689。已核此版本完整 TeX 与 README。Theorem 1、Corollary 3、Theorem 9、Corollary 10 分别处理固定子群、CM 倍形、所构造域上整个主部及其可能重数。起点是 $L(E,1)\ne0$；合格的 $p\ge7$ 好普通，且不整除 $\#E(\mathbf F_p),\#E(\mathbf Q),\#\Sha(E/\mathbf Q)$、Tamagawa 因子及指定的非零模符号整数。比较类中的域是 $p$ 幂次循环扩张 $L/\mathbf Q$，坏点不分歧，$E(L)$ 有限，且 $p$ 处局部范数满。新版真正算到所构造扩域的整个主部，但原基域有限性已由秩零输入给定。README 说明两条主定理没有形式化，Lean 核验部分从所列算术前件出发的计算。[版本固定的正文源](https://github.com/6/clank-lab/blob/aafb12ea034017cc2c86081cea1cca1ad43e9793/results/cyclic-fixed-sha/paper/paper.tex) · [Zenodo](https://doi.org/10.5281/zenodo.24729689)

## 仅据作者摘要核对的 Cartier 候选

8. **Alex Shvets**，*Frobenius-Orbit Completion of Maximal Two-Cusp Supercongruence Ladders and the Genus-Zero Ramified Cartier Trichotomy*，作者目录列 August 2026 版本，DOI 10.5281/zenodo.20940394。只核到了作者摘要及目录，未取得该 DOI 的正文，因而没有可核引的定理号。作者把 Gaussian 情形中超几何卷积 A397472 的 $p^{5r}$ 同余列入此稿。摘要确定它研究一个显式序列在 Frobenius 轨道下的整除；精确同余差下界并不识别原两曲线的固定标记或给 $v_p(W_p)$ 上界。此处不使用作者的 sharpness 或形式化主张。[作者目录](https://shvets.io/number-theory) · [版本记录](https://doi.org/10.5281/zenodo.20940394)

## 旧核条目的版本复查

Castella 的 arXiv:2204.09608v3 Theorem B 和 Burungale–Sangiovanni Vincentelli 的 arXiv:2612.04472v1 Theorem C (= 3.3.1) 已在前轮核过。这次特核前者在固定 $p$ 得到无穷多合格的辅助角色三元组，推论 $\kappa_p\ne0\Rightarrow\dim \mathrm{Sel}(\mathbf Q,V_pE)=2$ 仍以前件的指定类非零为条件。后者在权二对 CM 的扩展仍要求同一扭曲中心值非零。两者没有提供这些原类跨 $p$ 的非消失。Banwait 作者仓库的发布后提交 47284e6574066914aa41756db635a977b0f6d50a 仅补论文链接。OpenAI 的数学项目目录在已核提交 92b516ef8e2abf66c3db7aa31438d3010bc7956f 的 002 处理已有限制的低 Selmer 余秩，006 变化扭曲。后二项属于仓库版本核对，没有新定理可另引。[Castella 正文](https://arxiv.org/pdf/2204.09608v3) · [Burungale–Sangiovanni Vincentelli 正文](https://arxiv.org/pdf/2612.04472v1) · [Banwait 提交](https://github.com/BarinderBanwait/rank2sha/commit/47284e6574066914aa41756db635a977b0f6d50a) · [OpenAI 目录](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/CONTENTS.md)

这些结果分别给出固定分裂模数的全次数非消失、超奇尖点上的整除、低秩扭曲的通常主部以及上层导数类的存在。经核的定理中，仍缺把同一研究 $p$ 的原两行在其指定标记上的低赋值，或原 CM 曲线的指定广义 Kato 类非零，供应给无穷多个不同的 $p$。
