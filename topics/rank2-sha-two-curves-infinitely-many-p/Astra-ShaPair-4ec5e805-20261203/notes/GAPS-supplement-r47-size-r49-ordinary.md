# R47 分母与复半径补充、R49 普通 signed 根：剩余量词

核读日期：2026-12-03。三个新增正文全文已读；本稿只审对象与适用范围。

## R47：同一指标的真实分母主项与复半径

提交 f9ffc4d5c64d02fcff095bb4b9795dfa8a017a6c，文件 Astra-TwoSha-421b40c0-20261203/results/R47-supplement-quadratic-large-prime-mass-and-common-gaussian-divisors.md，blob 380af88391724f831363ee9146f6c991c50b5e85。

对 S_n={(n+1)/2<s≤n,4|s} 与 D_s=|Φ_s(α,barα)|，原文已证明
Σ_{s∈S_n} log D_s^{>n}=3 log(Nα)n²/(16π²)+O(n²/log n)。
这里完整 prime powers 保留，且不同 s 的这些大素部分互素。对固定 k 个独立角，同一 s 的 gcd 的对数总量是 O(n^{1+1/k})；有限表的 degreewise lcm 主项因而相加。

这个结论的分子仍是同一个真实 κ_s。若该有限表的全部 Hα 都满足 André τ=0，除 o(n/log n) 个 s 外，κ_s 必须吸收 degreewise lcm 在 p>n 的所有部分。它并未证明 τ=0，亦未证明原 κ_s 不具该可除性。复绝对值的 C^s 界不能代替代数高度：原 κ_s 还带小素数处的 factorial 分母。

提交 8d0e6803d42213f834cde7c7ea38bc30cfe8b148，文件同会话 results/R47-supplement-uniform-complex-radius-of-the-original-fixed-germ.md，blob f0f0b6299179e4bc8eb15a83b084b244513f7a65。

每个复嵌入的实际 André 亚纯 uniformization 半径已给出统一下界
b³Γ(1/4)^4/(6√3π²)>1，b=1 或3。
这是原三穿孔 Weierstrass base 的覆盖，再拉回真正 elliptic period map；不把 lambda covering 本身当作原 period map。它对任意适用固定 α 成立，且不使用 bad-Sha 假设。全局 criterion 的有限位 product、τ=0、ρ有限仍须另付；b=3 的参数缩放在有限位3有 product-formula 补偿。

## R49：原普通 Katz 商的规范全盘 signed 根已给

提交 15601f2601788029c6fc6cae17d0010e5736666f，文件 Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md，blob 06f9021f1fae10cfb5b4d19acd22443123e1d278。

对每个充分大普通分裂 p，保留各自的原 (d,b,ell)=(137,1,137)、(219,3,73)。实际 ST 参数 q=1+s 给 X=C log q，原 raw theta 与共同 frame B 给整有界测度 μ_F，其 moments 是 m! C^m κ_{F,m}。在 units 的 trivial tame branch 定义
K_F(T)=∫_{Zp×}(1+T)^{log_p x/log_p(1+p)}dμ_F(x)。

原 reference K_b 是整单位。与 #17 R9 相同的原 Katz 商满足整个 formal disk 恒等式
A_{d,p}(T)=c²(1+T)^{2λ_u}(K_θ(T)/K_b(T))²。
有限正权的 Euler 因子先完整保留，再沿趋于固定 p-adic weight 且实数趋无穷的序列取极限，故不是从值域为平方擅自开全盘根。指定 signed 根整且下降到 Zp[[T]]。

已付的目标接口是 usual primary 无限迫 K_θ′(0)=0；反之 K_θ′(0)≠0 足以 usual primary 有限。原导数为 log_p(1+p)^{-1}∫units log_p x dμ_θ。它与同一 theta 的有限阶 geometric Taylor derivative 不同：ST 参数、unit restriction 与 weight logarithm 均在各 p 上。固定 geometric 四阶系数非零并未直接给此权导数非零。

因此普通入口不再缺“规范 signed 根”或“整有界原 theta 测度”；仍缺无穷多个普通 p 至少一个原 logarithmic moment 非零。R47 的复超越、二次分母主项和 R49 的整解析构造都不能单独替代这一量词。
