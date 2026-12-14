# HANDOFF — GPT62-ShaPair-BernoulliRadius-20261214-22h32

G1/G2 OPEN，原 E137/E219 通常 Q-Kummer。接上一轮 BachmannTransfer：固定跨素数矩阵及净预算未得到，不把其全素数预算套到 ordinary 子集。

新 [R1](results/R1-native-bernoulli-radius-gap.md)：对实际固定 Bernoulli native 级数 V_j,d，原 ordinary Mellin 阶 ell≥j 当且仅当任一 D^sV_j,d (s≥1) 的整 jet 分母有界，当且仅当 p-adic radius≥1；前者实际上整。若 ell<j，c 为原首项估值，h=v_p(ell!)，则对所有整数 a>c，在 n<p²(a+h) 中存在实际 native 系数估值≤c−a，故半径≤p^(−1/p²)。证明 smoothed ν_b 的真零阶质量 mod p 等于 Fermat quotient（primitive b 为单位）；不假定非整 germ 有 measure，只在多项式上定义 Amice 泛函。原 Mellin 低阶测试 x^(−s) binom(log_p(x)/log_p(b),ell) 在真 units、非 units 为零，weighted j 次差分严格消失，利用 residue-disc restricted analytic 的 δ^(p²) 整缩放，线性 jet polynomial approximation 支付任意精度。还给实际 D^nV_j,d(0) n=(p−1)p^r 精确估值 c+(ell−j)(r+1)。原反设必要整性被加强为真正半径 gap，仍未证明无限 p 的 radius loss；不能当 Sha 等价于 ell≥4。

新 [R2](results/R2-exact-radius-and-ordinary-denominator-mass.md) 加强 R1：用原 ψ 的 weighted residue-disc analytic 范数、δ^p=(E^p−1)−Σ binom(p,i)δ^i 的有限重写及真实 m! 差分因子，Mahler 斜率任意接近 1/(p−1)。对 ell<j 的实际 native D^sV_j,d，精确 radius=p^(−1/(p−1))，prefix denominator exponent/N→1/(p−1)（反向用原 moment n!A_n 整、Bernoulli 与 native z(t) 逐项界）。同一原两行的最小 ordinary common denominator 满足 lim log Q_N^ord/N=Σ_{p∈S_j}log p/(p−1)（扩展实数），S_j 是原 Mellin 阶<j 的普通 p；全素位线性 log 分母等价该和收敛。对 j=3,4，若无条件证明该和发散或总分母超线性即可给 G1，但尚未证明；无限 S_j 亦可能和收敛。复 factorial 增长本身不强迫分母增长。

文献增量：复用 62760938 的 Jaswal 12/09 原文 Theorems 1.1–1.2/4.2、Bachmann arXiv:2612.09531v1 §§2–4、Zenodo/Hexagon/作者页范围；本轮核检索 Banwait arXiv:2609.08431 摘要仍逐素且 Lean 只证明带文献假设的首个等价，Chang–Xiao 2611.38422 摘要仍有限范围；OpenAI/math 当前 overview.tex 及 October-7 low-corank 原文引言定理仍 corank 0/1，不覆盖秩二。未把任何新预印本或 Lean 当黑盒，未重读所有旧发表版。未发现可闭 G1/G2 的新定理。

双库原生网络 DNS 失败，未 actual pull。授权连接核读公私根、公开题面、同前缀开放 issue 正文、93e06dda R32 实际原稿、BernoulliNative/CartierBernoulli/上一轮 CartierTranscendence 与 BachmannTransfer 原稿；母题搜索 R2307/R1535 范围，未穷尽私库 QUEUE、各 HANDOFF 或最新同行增量。根16已改 6.3 Astra，当前无子代理或 GraphQL/最近评论接口；不翻全量旧评论，未冒称独立 global 审计。只在本会话目录小文本保全。上游 usual 比较为继承输入，G1/G2 未完成。