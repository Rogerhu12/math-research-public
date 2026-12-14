# 文献增量与固定矩阵接口

## Jaswal 2026-12-09

M. Jaswal, *Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two*, 2026-12-09, DOI 10.5281/zenodo.24993588.
作者原文 https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf ，[作者目录](https://manvirjaswal.github.io/papers/congruent-rank-two/)，[Hexagon v1](https://hexagonmath.org/2612.00903v1)。Zenodo DOI 入口尝试未成功，未声称核对该处独立文件。已读原文导言、Theorems 1.1–1.3/Cor 1.4、Theorem 4.2 的使用、§5.2 的结论段及 Remark 5.4/Question 5.5、Proposition 6.4/§6.3、Theorem 8.2 的 n=34 范围。未全文重证 114 页，不将其作为已证输入。Hexagon 作者披露亦要求独立核验。

- Th 1.1 声称：对固定平方自由 n>2、rank E_n(Q)=2、p≥5 且 p∤2n，有 C_{n,p}∈F_p。对其指定 split 辅助 q（q≡1 mod4、p|(q−1)/2、p∤#E_n(F_q)、q∤2n），二次矩由 C_{n,p}、#E_n(F_q) 与指定平方配对相乘读出；C_{n,p}=0 当且仅当通常 Sha[p] 非零。奇 n 的平方类约束不排除零。Th 4.2 固定 p 给配对非零的相对密度 1−1/p，不给 C_{n,p} 随 p 非零。不得将辅助 q 当研究 p；这里 split 辅助 q 也不是 93e06dda R5 的 q≡−1 射线。
- Th 1.2/§6.3 声称对 inert p≥7、p∤n，通过 Eq (6.2) 的指定 Hecke 值 V，得到 2a+log_p #Sha[p^a]≤v_p(V_{p^{a−1}})（按论文归一）。即使逐个 a 的右端有限，也不表示随 a 有界，更不表示无穷不同 p 上有 v_p(V_1)≤3。若后一个阈值真能无条件证明，则结合该文奇 p 偶性讨论才有 Sha[p]=0 的强结论。本文没有证明其前提。不能把 n=34 的 840000 有限窗口、Remark 5.4 的 E137 有限实例或 Th 8.2 的 n=34 特殊比较移植到原两曲线。
- Question 5.5 在相应有限性假设下讨论固定有理数归约，不能倒过来用作原有限性的证明。

## Bachmann 2026-12

H. Bachmann, *There are infinitely many non-Wolstenholme and non-Wieferich primes*, [arXiv:2612.09531v1](https://arxiv.org/abs/2612.09531), [5 页原文](https://arxiv.org/pdf/2612.09531)。读 Lemmas 1–4 及 §4 的完整秩—分母预算。作者报告 Lean 形式化；没有找到可核验主定理及公理的实际代码版本，本轮不以形式化为依据。不声称独立重证外部主定理。

原文最关键的不同点：Lemma 2 的固定有理矩阵 K_m 不是任取一个局部 Gram 矩阵。偶/奇有理核乘积拆成部分分式，平移区间后内部项借原 harmonic 消失条件取消，剩余两个端点 p/d 的有限边界项由 p=dQ±1 还原为 p 无关的有理数。故在每个满足原消失条件的 p>6m 都是同一 K_m 的归约。Lemma 3 在 q=24m+1 为相应坏素数时证明同一矩阵非零（4m 个根的偶/奇插值），而不是每个 p 选不同子式。Lemma 4 以行列 LCM 清分母，复端原 K_m 的 log^+|det|=O(m log m)，总 log|det A_m|≤(13+o(1))m²。原证明的 13 来自对行/列按极点重数分配清分母因子。

### 对本题的精确预算审计（仅算术接口，不是已取得的原矩阵）

假如将 Lemma 2 的秩损失原样获得在一个固定 2m×2m 整矩阵 A_m 上，即 p>6m 时清分母是 p-单位，在原反设下 rank(A_m mod p)≤p/12+1，则整数行列式每个这样的 p 至少有
v_p(det A_m)≥2m−p/12−1。
对所有 6m<p<24m 用素数定理，原文 §4 得 (27/2+o(1))m²。**但 R32 目前只供应 ordinary p≡1 mod4。** 用该固定进程的素数定理及分部求和，
Σ_{6m<p<24m, p≡1 mod4}(24m−p)log p
= (1/2)∫_{6m}^{24m}(24m−t)dt+o(m²)
=81m²+o(m²).
所以原秩模型仅给 (27/4+o(1))m² 下界。原文总成本 13m² 不能据此推出矛盾。

这也明确了正面的净预算门槛：如果实际原矩阵能保留相同秩损失、同一个非零行列式及 o(m²) 复端成本，并证明它只须付普通部分的同型 LCM 成本 13/2+o(1)（加惰性及固定例外 o(m²)），则 27/4−13/2=1/4 的严格二次余量足够。普通 LCM 的常数减半来自 Σ_{ℓ^a≤x,ℓ≡1 mod4}log ℓ=x/2+o(x)，不是说真实矩阵的惰性分母自动消失。旧 mixed Hankel 的线性惰性分母及小尾子式是不同对象，不能把这些预算与 Bachmann rank 界直接相加。原 93e06dda 的 β_X 共同生成素数子集也未必有完整 ordinary 的密度；若只在该子集成立，必须进一步按实际加权素数和重新算下界。

核心未证：在固定原 f_137/f_219 上建立类似 Lemma 2 的边界约简，同时保留真 Mellin 零阶≥4、固定原标记及同一个跨 p 的非零矩阵；或另寻原惰性四位的跨素数小估值。这个缺口不是一般代数独立或普通局部 Cartier 非退化。

## 其他来源及限制

复用 93e06dda 已登记的 Rosen、Matsusaka–Seki、Machide/Sczech、Sato 2026 的适用范围，不冒称本轮重证。增量检索 arXiv、Hexagon、Zenodo、作者公开 GitHub 及 github.com/openai/math：Chang–Xiao 2611.38422 及 Banwait 2609.08431 摘要未供应原无限量词；OpenAI math 的低 Selmer 余秩接口不能直接套入有理秩 2 的原两曲线。没有找到可直接闭合 G1/G2 的已核无条件证明。公开母题新 HANDOFF 的其他曲线纯权 p 值结果及固定几何投影，不等本题两原行。没有全量核查其他会话最近增量，故不声称优先权或所有路线穷尽。
