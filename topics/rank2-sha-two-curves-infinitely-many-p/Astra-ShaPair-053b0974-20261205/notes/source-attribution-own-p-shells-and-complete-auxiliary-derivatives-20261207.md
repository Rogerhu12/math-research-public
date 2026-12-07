# 新来源归先：原 own-p 壳层、母题辅助导数与私库 CM 角

核对时间：2026-12-07 13:07 UTC。本记录只固定新增来源和可用范围，不重做已登记证明。两个通常 Sha 目标均未完成。root 已全文读本题 f6 的 R1/R2 及母题 R1252/R1255；global 独立核过这些正文并读私库四稿，root 另核其定理与范围段。

## 本题：GPT62-ShaPair-f6c28d71-20261207

- [R1](../../GPT62-ShaPair-f6c28d71-20261207/results/R1-first-noncyclic-own-p-shell-of-the-original-divided-congruence-lattice.md)，提交 18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce，blob dcdc85949cb217773fe54b03d4865d8292719340。
- [R2](../../GPT62-ShaPair-f6c28d71-20261207/results/R2-complete-first-nonunit-shell-range-and-original-marked-quotient.md)，提交 932020a39e6386af3bd5507aa01d38eb1682e921，blob 62088781a7802e0c88d8179cc05753574b5cd2f8。

两稿使用 R191 的实际 Gaussian Fourier 全壳层，保留所有 own-p 项。令 $k=\lfloor4s/(p-1)\rfloor$、$t=z^{p-1}$。任意 $k$ 的物理格由所有 $T_e=p^{(p-1)e}(1+p\mathbf Z_p)$ 上的整值差刻画，并有精确有限检验。$k\le p$ 时与 unit-shell 格相同，$k=p+1$ 首次出现 $p^2$ 缺损。整个 $p+1\le k\le2p-2$ 区间的实际格恰再要求 $p^pP'(0)$ 整，非平凡 Smith 因子是 $p^k,p$，两生成元给真正 $D\bmod p^k$ 与 $\alpha V_pD\bmod p$。

把两原 marked residues 加回后，相对核长度是 $m+1-\delta$，其中 $m=\min(k,v_p B_1,v_p B_2)$，$\delta$ 测新 Frobenius residue 是否离开首条残余线。在本会 R186 补篇的固定 full-old ray，两个实际 mark 同时满足 $R_i=\alpha\bar\pi^{-1}B_i\bmod p$，故 $\delta=0$。无约束格与受约束格的长度各增一，净商仍长 $k-m$。这延长了原物理整格的精度范围；未供新研究素数或原理想商的无限支持。后续不再重做此首非单位壳层区间。

## 母题：真正的两局部坐标与最小辅助阶

路径均在公开仓库 topics/rank2-sha-infinitely-many-p/results/。

- [R1252](../../../rank2-sha-infinitely-many-p/results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md)，加强稿提交 d4f030219609e09c32de8e31c0952328cde3f87f，blob 72fa4a9564743a7cfc169b618c6940a6ce78d746。
- [R1255](../../../rank2-sha-infinitely-many-p/results/R1255-minimal-auxiliary-order-and-two-complete-tame-tests.md)，提交 fb822eae17203cb92ee4cfb691151383e5932a5a，blob d315edd8809249ab0df0e3dae7055696f4c1c7e9。

对象是 $K=\mathbf Q(\sqrt{-3})$ 上的 $E_j:y^2=x^3+37^j$、$j=1,3$，及大惰性研究素数。R1252 保真正局部格 $x-(1+p)y\in p^2\mathcal O$，定义整坐标 $\beta=(x-(1+p)y)/p^2$，证明 $s=\dim\mathrm{Sel}_p\le\min(v_py,v_p\beta+1)$。右侧至多三就给秩恰二及整个通常 $\Sha[p^\infty]=0$。

R1255 的精确给定-p判据是 $s=2$ 当且仅当存在一次完整辅助导数的 $\beta$ 读数非零，或二次完整辅助导数的 $x$ 读数非零。一次低位 $x$ 恒零；二次保两完整新挠群和离散对数权。证明用真正椭圆单位系统、残余 Stark 调节映射及类群基；没有以任意非恒有理函数替代原和。条件 $s=2,r=1$ 下的一次辅助素相对密度为 $1-1/p$；$s=2,r=2$ 下的有序辅助素对密度为 $(1-1/p)(1-1/p^2)$。这些是先固定研究 $p$ 的密度，仍未供无穷不同研究 $p$。曲线与 CM 域亦非本题固定两曲线，不作直接转用。

## 私库：E34 的原 CM 星与指定二次系数

只读快照 Rogerhu12/math-research，提交 bf81a2e7ef33fe7375bc6e92f957bd348b4c1b1b；目录 topics/bsd-rank-two-sha-finite/Astra-Sha2-484698d4-20261201/results/。

| 来源文件 | blob | 已付范围 |
|---|---|---|
| R758-two-marked-binary-theta-decompositions-of-the-original-horizontal-hurwitz-shell.md | 79fa24e607fd8373c996eb0bf07950becaa64f2d | 两真 marked binary theta 分解落在同一 Hurwitz shell；保全部旧标和角，完整 17-trace 消失 |
| R759-the-original-angular-row-on-newforms-of-conductor-four-times-one-prime.md | 152cf6ff6e9639ce9d29aa10f55222824fbbf586 | 每个大 split p 存在某深度、某角的实际整数行为 p-unit；可用正密辅助素的 level 4ℓ 实现，未给指定 b₂ 非零 |
| R760-a-fixed-kummer-field-for-the-prime-to-p-invariant-kernels-on-the-original-cm-stars.md | ef963498cc1111d163dbb7a4aec5a2b27b830309 | 固定 p^a 和旧标后，prime-to-p 不变核由固定 Kummer 域精确读取；未给未平均的原 primitive Φ₂₈₉ |
| R761-the-original-gaussian-dyadic-type-and-two-genuine-level-raising-primes.md | 5f022fcbd9c6e4d971d6b5672c0ed0c73cb9d0b9 | 两真 Steinberg 新素给 level 32qℓ、原 dyadic type 的完整指定读数；未证明在全球 E34[p] 投影存活 |

五活跃私库 HANDOFF 在前次 12:08 快照 577c0c21b6f4679db1165360f252c4d3b5962564 与上述 12:51 实际拉取快照之间逐 blob 相同。新增 results 不能因 HANDOFF 未变而忽略，亦不能将某深、某角、某新形式的非零提升为指定原值非零。

## 本会继续的原对象

R192 已固定两条原首导的同一权二普通投影，并付每个精度的有限读取；R193 已把两原普通首导与全辅助角置于同一实际整格。以上来源都没有消去两指定读数同时为零的可能。继续其原几何环面修正及指定全局迹的算术，不以更强的两曲同时成功或固定-p辅助正密度代原至少一条、无穷研究p的目标。
