# R35、R36 与原 R27 的相对周期接口审计

本稿只核定对象及已有定理前提。已全文读 #14 R27、R30、R35、R36 及 `notes/weight-one-eichler-shimura-and-relative-cm-primitive.md`，后者所读 blob 为 `f83d7d14a86fe1f69f384ae52565495f5a10809a`。其已登记的权一边界可直接复用；以下没有新增局部推导。

## 三个标量仍须分别识别

R35 的 S 是固定 D0 的 Ferrara minus-symbol 在单位域上的指定 tame 投影 Cauchy 和。其非零来自与非零 Stark 矩 M 的估值比较。这个 scalar 保留全 Tate 基；R35 自己证明固定测度而旋转 Gaussian 基时值改变，故不直接下降到原 level-zero 模问题。

R36 从同一个 ordinary refinement 得真正球面符号 S，构成常数 K。然而 K 是 Σ S(Da) 的完整 Hecke primitive，涉及多个 cuspidal divisors、另一张 V 图和 exceptional 项 η(p)/p。式(4)虽可折回单一 D0，测试函数已改变。式(5)给 ν(1)≠0，只识别另一图上的常数矩；没有断言整函数测试 K 非零。R35 的单位域非零与 R36 的球面 K 非零之间仍缺一个具体标量比较。

R27 的 Iθ 则是原 toric theta section 的 Gauss–Manin / Gross–Hopkins differential 沿中心到实际 p-商的 primitive 平均，且起点值强制为零。它不是任意原函数。R30 把原有限向量投影至 primitive newvector 是一组具体有限 translates 的线性组合；这个投影非零并不保证在某个给定 CM 相对泛函上保留非零。R30 的 determinant-support 等式还说明 inert p-isogeny 跨分量，必须同步运输 Frobenius、tame 标记及系数向量。

因此可能完成目标的等式必须同时交代：同一有限向量、同一 ordinary refinement/sign、两个 Hodge frames 的 pullback、HT→GH 的系数线图、同一 CM 起点以及各商端点。仅比较两套点值周期或说二者都满足 Hecke 方程，不能确定这项相对积分常数。

## 原文核实的奇异权前提

Howe，*Forum Math. Sigma* 9 (2021), e17，Lemma 4.2.1(2)：经典权一形式与所述 Verma 主部的 cup map 恒零。已读原证明：乘积延拓到去掉旗点的整个开集，故 Čech 类消失。这只针对该绝对 cup map，不证明 Iθ=0。

Pan，*Forum Math. Pi* 10 (2022), e7，Theorem 5.3.18：奇异权下到 M1† 的短正合列保留核 N1；即使限制经典 M1、选纯权，仍是一条以 N1 为核的正合列。原证明确实用 −(f/e1)log(x/x_n) 的 Čech 代表，连接类为 −2f mod M1。经典性杀掉连接类，不选取唯一提升。故要用此定理比较原 CM primitive，须给出具体相对 normalization，或证明所用相对线性泛函杀掉 N1；现已读材料未给出。

Rodríguez Camargo，*Compos. Math.* 159 (2023)，Theorem 4.2.2(iv),(v)：有限自由短正合列要求 h<k1−k2+1，Galois splitting 还须倒置 b=d(χ1−χ2+1)。本题分布权差 −1、ordinary slope 0 正在奇异边界：不能以一般权上存在 ES morphism 推出这里的可逆比较或非零常数。原文同时保留 good-normalized Up 对应，不能省去本题两类 Hodge pullback 因子。

所读原文：

- https://arxiv.org/pdf/2008.08029 ，§4.2，特别 Lemma 4.2.1。
- https://arxiv.org/pdf/2008.07099 ，§5.3.17、Theorem 5.3.18 与其证明。
- https://arxiv.org/pdf/2102.13099 ，Theorem 4.2.2，pp.32–33。

## 一个相关新检索入口的边界

Gyujin Oh 作者稿 `Derived Hecke algebra for modular forms of weight one via classicality` 确实从 Pan 的结构构造 derived diamond / Λ-adic Sen action。该稿 §4 的 Stark-unit logarithm 正规化是明确的 Conjecture 4.1；没有给原 CM 端点积分与 Stark 单位的等式。它不是把 N1 歧义自动消掉的既有非消失定理。

https://www.math.columbia.edu/~gyujinoh/Weight1DHA-1.pdf

Robin Zhang 的 arXiv:2506.09139 `Towards the p-adic derived Hecke algebra for weight one forms` 亦把全 p-adic regulator 对应作为 Conjecture 2；已证明的 mod-p Harris–Venkatesh 结果不能默认为这个 p-adic 相对积分陈述。这里没有以搜索未命中断言不存在任何其他定理。

当前缺口仍是一个原相对比较或原指定 scalar 的跨 p 非零；并无由以上一般 ES 构造直接得到的 contradiction。

## R37 发表后的准确更新

已全文读 `results/R37-original-central-annular-residues-and-theta-logarithmic-pairing.md`，提交 `50ffecb6f4c4de764de2480733f6f8d500af29e5`，blob `3cd46440a1129209bc20088ecf7fb980782330a4`。它给原 B/U 的全部 Newton polygon、全部真实奇偶 CM 商节点、原 primitive 在去掉偶层极点的全开盘上同一 log 分支延拓，以及在每个移动纤维上同一个邻居 trace 常数。因此原 I 的深层延拓与真 HT 乘子这一部分不应继续记作未付。

它的式(12)保留完整边界：

Res_{D_H} I dlog B = M(Σ_{j=0}^H p^{2j}) I* − Σ_{even v, |v|≤2H} r(t_v) log λ_v。

所有 r(t_v)、λ_v 都属于同一实际标记的代数 CM 节点；后一项亦恰等于按这些 signed residues 加权的 HT-line logarithms。并未证明左侧在深度极限消失或收敛为已知非零数，也未证明加权和不能抵消。若后续把 λ_v 接到 Gaussian Δ-unit，仍须保留这些代数权和外边界。

此外其式(7)证明原边界质量在每个非空开球都无界（theta 的估值为 1−n+l_n+4/e_n），而 R36 的普通符号是 bounded measure。这排除直接乘一个有界解析测试函数就认同两分布；没有排除升分布阶数的真正 secondary map。可用接口应是原相对/二级上同调到所指定 double index 的比较，而非裸 Cauchy kernel 的形式相似。

