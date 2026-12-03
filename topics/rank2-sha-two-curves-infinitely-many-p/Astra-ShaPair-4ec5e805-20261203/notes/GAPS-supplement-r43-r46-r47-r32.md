# 全局接口增量：固定 tame 供应、复超越与原两点 Bloch 分布

核读：2026-12-03，本轮以下五份新正文均完整读取。本稿不含新的局部推导，且不把任何有限位剩余类的零写成 p-adic 数为零。

## 1. 固定 Gaussian 角的 tame 生成已在一个无穷素数集付清

#14 R43，提交 01da64810a294fe6b27cf24ca07d9da44b222f74，blob f572f9569ce75a3ed25ace379e57c1d394c84abc：
[正文](https://github.com/Rogerhu12/math-research-public/blob/01da64810a294fe6b27cf24ca07d9da44b222f74/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R43-thirteen-fixed-gaussian-isogenies-with-tame-primitive-primes.md)。

对任一固定共同 tame level N，原文给固定十三个 α_i≡1 mod N；每个充分大 dyadic 区间内有至少 c_N x/(log x)^2 个惰素，其中某个 γ_i=α_i/barα_i 生成整个残余范数一群。故至少一个**固定** i 的成功集满足 Σ(log p)/p=∞。正文还给 N=120012 的实际十三项及整数素性证书。该结果无需 GRH。

因此，对 R44 的“第一奇圈每个极点消去”入口，固定 α 在无穷 p 的 tame transitivity 已不再是缺口。反设两原 usual primary 在几乎全部 p 无限时，R16/R44 可使同一固定 α 的两个真实 Hα 在这个集合都有指定第一圈以外的全纯半径。这里没有得到正自然密度，也没有得到 v_p(γ_i^(p+1)−1)=1；后者仍是 whole compact angular group 的独立 wild 条件。

## 2. 对同一原 Hα，复超越端已付；真正算术大小尚缺

#14 R46，提交 75219b9db128329557c1cb1c9917c63d3ae1d68a，blob 69a8c8a9d2d6ebab99ccc6e15f33090aafaa1c36：
[正文](https://github.com/Rogerhu12/math-research-public/blob/75219b9db128329557c1cb1c9917c63d3ae1d68a/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R46-complex-transcendence-of-the-fixed-gaussian-difference-germ.md)。

对任一适用固定 Gaussian 素同源及任一 c∈ℂ，实际 Hα+c/B 超越于 ℂ(t)。这保持原 theta 与参考 period frame，通过有限指标（可非同余）模性及真 cusp 投影的球面相关得到矛盾。因而不能再把“证明同一原 fixed germ 超越”列为未付步骤。

#14 R47，提交 bd2b960d82ca8a066220315a6d9542620bb47e2a，blob c71c0fc7fe90f125aa9dd6e953fa5cd8770991c3：
[正文](https://github.com/Rogerhu12/math-research-public/blob/bd2b960d82ca8a066220315a6d9542620bb47e2a/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R47-large-prime-arithmetic-size-and-infinite-gaussian-difference-rank.md)。

其新账单针对真正 κ_m，而非删去分子的替代级数。对 p>n，Hα 前 n 项的最大分母估价恰等于 max_(m≤n)(v(α^m−barα^m)−v(κ_m))_+；按 residue order s 合并后须用所有 k≤n/s 的 κ_ks 的**最小估价**。Stewart 已发表定理保证每个充分大支持指标 s 有一个真正大素数 P_s；但不给 κ_s 在该素数的剩余类。对 s∈(n/2,n]，P_s>n+1，而 s 并非相应完整 p−1 或 p+1 的正倍数。因此已有中央 j(p±1) 估价不能直接控制这些分母。

R47 还已证明 g(γ^jX) 的任意有限集在 ℂ(X) 上线性独立，排除把原 forcing 或原 y 放入有限维 rational γ-difference module。因此 Di Vizio 的有限秩 curvature 定理不是一个现成接口。Bost–Chambert-Loir / André–Tang 仍需真实 arithmetic sizes、零尾或相应正全局度；普通收敛半径改善不提供这些前提。其 meromorphic radius 已在未加 bad 假设时达到同一圈，不能把消除全纯极点重复算作 meromorphic radius 的增益。

当前准确剩余门是原 κ 在真实多角分母上的抵消/算术大小控制，以及从 bad 反设到可用代数化定理的全部前提。固定角供应和复超越本身已付清。

## 3. #16 R32：固定原三函数的整 Bloch 分布已付，尚非 Xi_p 的值

提交 0b16fcdd62185315f4bfec98a76cdf08dd53de92，blob a48f389ce5ede77c3a244853c11fca6619d2e2e0：
[正文](https://github.com/Rogerhu12/math-research-public/blob/0b16fcdd62185315f4bfec98a76cdf08dd53de92/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R32-integral-two-point-bloch-distribution-for-the-original-smoothed-cup.md)。

真正固定输入是 F=[5]^*R137、G=R219、H=1/ψ5。B(P,Q) 是它们在两个独立平移中的 Chow dilogarithm。两个 [-p] 除点纤维共 p^4 项满足分布；共同分母 D0 与 p、层数、P/Q 阶无关。含 μ_p 的原 CM 除点域中，Bloch kernel 的 p-torsion 消失使已证 rational distribution 升为整 p-local distribution。它不是孤立 torsion theta 三元组的 N-dependent averaging，也不是单一对角 field trace。

边界有三项：真正 smoothed cup，以及两个各自保留 H(S−P)、H(T−Q) 的 moving 项。固定互评 U 只给后两项带权乘积的共同函数，不能删去各自 H 因子。此时已付的是**三项之和**的整 primitive。要读 R31 的 canonical Xi_p，仍须在两正圆分轴各除 C 后，处理这两个 moving 项并比较中心差。这一步未从统一分母、norm compatibility 或 U≠1 自动推出。

## 4. 普通 R28 的适用集扩大，原投影仍须保留

新版 R28-integral，提交 c78ffd02f37989ad0b5a2bdd8782634534833016，blob a60e20ff9b550b42a4630aad693a6e4c39929614：
[正文](https://github.com/Rogerhu12/math-research-public/blob/c78ffd02f37989ad0b5a2bdd8782634534833016/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md)。

原 AH/Robert 类的整 U-order 计数、usual 无限推出 U^3 整除、首 p 次反圆分层二次 Kummer 矩为零，现在对**所有充分大 p≡1 mod4** 成立，不再要求两 Legendre 符号。只有含 BSV 几何类的原式 (1) 与正规化 diagonal 中心仍限原 regular 子集。首层二次矩非零仍只是充分条件；其余来源的非零 cross-unit orbit 仍要经过本题指定 CM tame projector 才能用于这条全普通素数入口。

本次读取未得到任何一个原 low scalar 在无穷 p 非零。主门仍是原通常群的跨素数量词，不是上述容器或比较的存在性。
