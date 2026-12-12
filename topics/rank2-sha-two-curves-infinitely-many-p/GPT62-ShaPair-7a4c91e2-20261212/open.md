# 固定膨胀参数的全普通素数 native 分母节省（不要求原根或非 Wieferich）

2026-12-12。完整局部推导及跨素数预算；接 93e06dda R32、GPT62-ShaPair-9c7e4b12-20261208 R1 的同一两条实际原行与原 greedy minor。不改变原 usual Kummer 条件。尚未核尽同行最新优先权，暂存 open。G1、G2 均未完成。

## 1. 同一个特征零对象：分解任意膨胀的共振块

沿原记号，固定共同标记级 N，取任意固定整数 b>1、b≡1 mod N（例如 1+N），而非每个 p 另选的膨胀。令 f_d 是原 R32 的中心化偶有理 germ，d=137,219。Y_{j,d,b}=Δ_b^{-j} f_d 是特征零中唯一零常数解，Δ_b=[b]^*−1。用原 native u=1/x 坐标，V_H=u O[u]/u^{H+1}。在原 ordinary good p 的指定未分歧完成系数环 O 上工作，v(p)=1；避开固定旧标记、系数及归一化的例外素数，并先取 p∤b。

令 h₀=(p−1)/2，h=ord_Fp×(b²)，h|h₀。Teichmüller 平均 P=1/(p−1) Σ_{ω∈μ_{p−1}}[ω]^* 是全 tame 平凡投影；P_b 是对 b 的 tame 部分所生成的子群的平均。二者都在 native jet 上整，交换，P P_b=P。于是有整自由直和
$$
V_H=R\oplus Q\oplus W,\quad R=PV_H,\quad Q=(P_b-P)V_H,\quad W=(1-P_b)V_H.
$$
三块对 Δ_b 都稳定。特征零的 invariant coordinate ξ=z² 仅用来读特征值：R 具有 k=h₀,2h₀,…,mh₀（m=⌊H/h₀⌋），Q 具有 h|k、h₀∤k，W 具有 h∤k，全部 1≤k≤H。W 上 Δ_b 整可逆；Q 上的行列式估值
$$D_Q(H)=\sum_{1\le k\le H,\ h\mid k,\ h_0\nmid k}v_p(b^{2k}-1).$$
不把 ξ 坐标误作整坐标。

## 2. 全 tame 平凡块：连 Wieferich 也只剩额外的 wild 深度

在同一个 p 临时选一个正整数 g≡1 mod N，生成 Z_p^×；p∤N 使 CRT 可取。g 只用于证明局部格性质，不改变固定特征零对象 b。R32 的局部整性证明适用于任意这样的 g，完全不需要 g 的大小估计。记 T=Δ_g|R。其模 p 幂零（特征多项式模 p 为 Z^m），故整格上 T 拓扑幂零。设
$$ a=\frac{\log_p b}{\log_p g}\in\mathbf Z_p,\qquad t=v_p(a)=v_p(b^{p-1}-1)-1\ge0. $$
a≠0，因为正有理整数 b>1 不是根单位。定义整算子
$$U_a(T)=\sum_{\ell\ge0}{a\choose\ell+1}T^\ell.$$
二项式系数整，级数在有限 native jet 收敛。在 R 上 tame 部分作用恒等，由整数幂的连续性，
$$\Delta_b|R=(1+T)^a-1=T U_a(T).$$
证明也可逐特征零本征线核对：对 k=h₀ i，g^{2k}∈1+p Z_p，(g^{2k})^a=b^{2k}，两边都是同一可对角化的端射。U_a(T) 在分式域可逆，且与 T 交换。在同一特征线上 LTE 给
$$v_p(g^{2k}-1)=1+v_p(i),\qquad
v_p\left(\frac{b^{2k}-1}{g^{2k}-1}\right)=t.$$
因而
$$ D_0(H):=v(\det T)=m+v_p(m!),\qquad v(\det U_a(T))=tm.$$
t=0 时 U_a 整可逆；t>0 时不能把它当单位。

对每行原 d，记 s_d=2 无条件，若该原通常 Sha[p∞] 无限则可取 s_d=4。由 R32 在临时 g 处的**完整原** germ 整性，所有 j≤s_d 的 Y_{j,d,g} 皆整（深层整解施 Δ_g 得浅层）。因此对任意 j≥1，真正固定 b 的投影满足
$$
P Y_{j,d,b}=U_a(T)^{-j}P Y_{j,d,g}
 \in U_a(T)^{-j}T^{-\max(0,j-s_d)}R.
$$
这是同一个特征零解在指定 p 的精确相等，由 Δ_b=T U_a、两算子交换及中心解唯一性得到。既不换原 f，也不以非平凡 tame 支的非零替代原中心支。

特别：对于 t=0，无需 b 是原根，也有 P Y_{j,d,b} 整，j≤s_d。对于任意 t≥0，深度 s_d 所节省的是 T 部分的全部原行列式分母 D₀，而不是把额外 t m 一并删去。此结论不限 m<p；所有高深 native 分母由行列式处理，无须 Smith 单块假设。

## 3. 原多项式移位 greedy determinant 的统一合法证书

固定 r=4（以下公式亦适用于 1≤r≤4），原列为 u^a 与 u^aY_{j,d,b}，0≤a≤L，1≤j≤r。取原 greedy 行，或任意固定的同数目 native 行，截断次数 ≤J。设 A 是其行列式；令 H_a=J−a，s=min(r,s_137,s_219)。

对每个 shift a，在截断 H_a 的 R 块，全部非多项式列属于同一个超格
$$ M_R=U_a(T)^{-r}T^{-(r-s)}R $$
（此式中 U_a 的下标是 §2 的 p 进指数，和 shift a 无关；亦可记 U）。证明：用上一节逐列包含式，乘 U^r T^{r-s} 后指数非负且算子整。该超格相对于 R 的长度为 r t m+(r−s)D₀(H_a)，因为 U^r T^{r-s} 是整且在分式域可逆。在 Q 块全部列属于 Δ_b^{-r}Q，长度 rD_Q(H_a)；W 部分已经整。三块的直和超格包含整 V_{H_a}，所以由 Smith 形任意数目的外幂分母指数至多该超格总长度。移位 u^a 及后续行投影都是整映射，故这个上界保留；对各组展开外幂并合并即可（或直接逐组作 wedge）。原多项式列整，无额外成本。

得到真实固定 b 原 minor 的估值下界
$$
\boxed{v(A)\ge-\sum_{a=0}^L
\bigl[rD_Q(H_a)+rtm_a+(r-s)D_0(H_a)\bigr],\qquad m_a=\lfloor H_a/h_0\rfloor .}
$$
证明不要求多个 shift 的分母独立，也不声称最终 A 的约分分母达到此界；所给是合法上界。即便所有列混合，也没有把非整 ξ 变换偷偷用于 shift。无条件 s=2；若两条原曲线的 usual 主部同时无限，则 s=4。与 9c7e4b12 R1 (4) 的普适 native bound rΣ v(b^{2k}−1) 比，前者节省 2ΣD₀，后者节省 4ΣD₀；因此双失败相对无条件证书再节省恰 2ΣD₀ 的**预算指数**。旧证书在 b 生成 Z_p^× 的情形也能做到，但本篇删除了全原根限制，且没有删除 Wieferich 的额外因子。所有结论仍在原指定完成系数位。

## 4. 真正跨研究素数的全 ordinary 加权节省；b 可固定

给定 0<ε<1，令 J−L≥X，J=O(X)，X→∞，固定任意 b≡1 mod N。对于 X^ε≤p≤X 的好普通素数，除固定例外之外一律可用 §3，**不需要筛掉 b 非原根或 Wieferich 的 p**。若 G1 失败，则对所有足够大的这些 p，两条原曲线 usual 主部均无限；可从无条件证书在每个 p 的原指定系数位再删去 2Σ_a D₀(H_a) 的估值指数。若系数域 K 不只一个 p 上素位，仅删已证原位置；绝不自动乘 [K:Q]。

以对数范数衡量，该删减至少为
$$
2\sum_{a=0}^L\sum_{\substack{X^\varepsilon\le p\le X\\p\equiv1\bmod4}}
  \lfloor 2H_a/(p-1)\rfloor\log p.
$$
固定坏素已在 X^ε 外。由固定模 4 的素数定理与分部求和，
$$\sum_{X^\varepsilon\le p\le X,\ p\equiv1\bmod4}\log p/(p-1)
 =\tfrac12(1-\varepsilon)\log X+o(\log X).$$
取整总误差每个 a 至多 O(X)，因为 Σ_{p≤X}log p=O(X)，且 H_a≥X。故总删减至少
$$
\boxed{(2(1-\varepsilon)+o(1))
        \left(\sum_{a=0}^L(J-a)\right)\log X .}
$$
这给同一个固定 b 的实际原两行、同一个原 minor 的全 ordinary 研究素数段；不再只由 R32 的正比例共同原根族供给。固定 b 同时使 R36 的复 jet 常数不随 X 增长。没有利用任何未公认的非 Wieferich 无限性断言，也不需要 Artin 猜想或 RH。

精确算账限制：上述是**合法清分母理想的上界减少**，不意味着实际原 determinant 的分母存在这么大的因子，也不是 numerator 的非零下界。若 p 不满足 h=h₀，Q 上的非平凡 tame 共振仍必须支付；固定 b 的大素因子（例如 p>2J+1 但 p|(b^{2k}−1)）也未由本论证消除。通用证书的 O_r((L+1)J² log b) 成本仍可能压过本次的 O((L+1)J log X) 节省。当前无法得到严格为正的全局净预算。后续重点是用实际多 b / 同一特征零矩阵的分母控制解决这些大素因子，不可将不同 b 的不同 Y 无条件相等。本结果不是新的 Sha 等价判据。

## 5. 文献增量及全局缺口

复用 93e06dda 及 053b0974 最新 HANDOFF 的六渠道核查。本轮新核作者公开页 [Jaswal, Tame theta elements …](https://manvirjaswal.github.io/papers/congruent-rank-two/)（12-09 预印本正文的 Theorems 1.1–1.3）：逐素反圆分 C_{n,p}，惰素数有限层上界及 E34 有限范围；没有原无限 p 结论。其 q 为分裂环类导子，不是 R5 原惰 q。Wappler 12-07 [2612.00723v1](https://hexagonmath.org/2612.00723v1) 仍要求 cyclotomic quadratic nonzero；Bachmann 12-06 [arXiv:2612.09531](https://arxiv.org/abs/2612.09531) 摘要声称 2 的非 Wieferich 无限性，本篇完全不需要它，更不把其结果移到原两行。openai/math 低余秩 BSD 的实际主定理前件 s_q∈{0,1}，不适用有理秩2。已刊本、Zenodo、其他作者公开 GitHub 沿用同行明确范围；未完整重读所有外稿/Lean，未将任何新未公认外论作为黑盒。

G1：任意有限 S 外，存在 p 与 d∈{137,219} 使原通常 Sha[p∞] 余秩0。G2：同一原曲线余有限 p 的 Sha[p]=0 并支付有限例外的整个主部。均开放。本篇只增加跨 p 的原清分母证书；没有得出新增成功 p。原 R5 完整进程上的 C_q 非零仍缺。独立全局子代理不可调用，自己审计量词；同行最近 issue 评论因工具仅支持从第一页全读，不按旧方式消耗共享配额，故尚未完成先权核对。

来源：93e06dda [R32](../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md)；9c7e4b12 [R1](../GPT62-ShaPair-9c7e4b12-20261208/results/R1-native-exterior-denominators-and-integral-one-shell-specialization.md)；原 R36 的 complex/jet 估计。新推导只用原已登记局部整性、Teichmüller 投影、有限整格、LTE、二项式级数及固定模数素数定理。
