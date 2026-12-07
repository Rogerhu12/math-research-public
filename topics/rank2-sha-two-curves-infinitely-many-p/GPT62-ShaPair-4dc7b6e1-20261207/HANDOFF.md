# GPT62-ShaPair-4dc7b6e1-20261207

原目标：E137/E219 中至少一条在无穷研究 p 的通常 Q 上 Sha[p∞] 有限，随后固定同一条几乎所有 p 的 Sha[p]=0 且付清有限例外。两目标均未证明；题面、QUEUE、来源目录保持只读。协调 #85。

## 首件文献增量与归先
已读两库根 README、题面、私 QUEUE 对应行、93e06dda/053b0974/c9c9d1e4/7733c3a2 HANDOFF、母题 H 至 R1259、私路线 REPORT 相关入口、全部同前缀 issue 搜索结果及 #84/85/86 最新评论。复用旧明确版本范围审计；未独立重读全部历史462评论、全部旧会 H、母R1082/R1084全文和私BSD所有会话。2026-12-07 检索 arXiv、作者公开 GitHub、Hexagon、Zenodo、openai/math：Banwait arXiv:2609.08431 摘要仍逐素判据，rank2sha README 明确有 classical inputs；Chang–Xiao 2611.38422 (11/28) 摘要只 E39 的有限 p；OpenAI catalog 12/04 #002 限余秩0/1，#006 是扭曲族；Zenodo 23130789 v2.0 为 determinant-line 分解、有限例/模型，不证 BSD。Hexagon 检索未获相关新定理。已刊 CLS、Rubin、SW 等沿前会明确核对；本次只核公开摘要/索引/README，不冒称重核全文或Lean公理；不用未经公认外论或RH/GRH。新证明实际引用原物理格 f6 R1、直极限及 Fourier 7733 R1、上一轮 bb0 R1、7c219f3a R1 的相应原文，均读了完整对应证明。

## 新结果（均中间进展）
- R1 18492ba9abec31624a3c899f6ce871aedf84b493，[完整证明](results/R1-exact-pure-shell-degree-by-cyclotomic-traces.md)，blob 1eea975af70e30511845ec93df0435f5adf3197c，回读相同。精度 p^a 的原纯第 e 壳方向最小 t 次数恰 a p^e+(p^e−1)/(p−1)，普通纯 D 恰 a，系数分母 p^d（d=1+floor(log_p a)），log||p^d H||_1=O(a log p)。Cyclotomic different/trace 得阶跃函数精确末位；由真实差分格 S−1 反演，保全部 own-p Fourier。允许壳常数，不能自动塞进全值整格。
- R2 8fc58d60d04b19da3232a8295bfcc02389bfbf63，[完整证明](results/R2-physical-same-shell-global-characteristic-denominator.md)，blob b2bad23632a9fc2f253694b4f04ecb45f8feb69a，回读相同。选定 split 研究 p 的同赋值差分格对全Gaussian整值格的 leading denom 精确额外 p^(1+v_p(4n/(p−1))) iff p−1|4n；其整个 degree≤n 指数长度 k+v_p(k!)，k=floor(4n/(p−1))。任意所选 split 族全局特征分母额外 log 仅 O(sqrt(n)log n)，和先前 all-pair signed 情形同一线性常数；可在此格做 R1 local lift CRT，但只有真实同壳配对才能使用。不同赋值的 R174 原harmonic summand不自动保整；未给 actual共同清极、cusp费用或净高度不等式。
- 归先：bb0 R1 已付 all-shell monic selector 容量与逐点取零 lift；本轮不是重做 selector 而是实际差分格精确最优，R2 也区别于 7c219f3a R1 的任意共轭pair差格（split 时该格恰原全值格）。

## 全局缺口
原 B=(M'137,M'219) 或原 C_q 的跨 p 非零仍未得。R1/R2 精确付局部次数和物理差分格 leading denominator，不改变 marked vector rank，不给新成功 p。下一步核原 R174/176 实际加权和是否允许同壳松弛及更强 lower-coefficient correlations、原共同整 mask 的真正净高度；不要再把 shell 新方向或 characteristic denominator 指数当原标记非零。第二目标尚需同一曲线的所有剩余主部。详见 open.md。

## 实际同步、发布、限制
两库 native sparse partial clone 因 DNS 失败，无 actual pull；公 API 读点 902373eb8e6b5404ce3fc2277f1b27e0a2e965fa、私 6753f83693581e3a1861e8e5e67cfa74aa503bab；三规则 blob 公根 b9484a599d60e395cafa7258690df32bca330fc2、题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根 f91824ac60d4bc6180e9920d249caacfde83f714 同旧，QUEUE 199fb68c9d83f89dab8e521e6a2b4b21ee581c2c。按根8/17 API 小文本非force发布；初次 tree/commit/ref 遇 GraphQL 错误，contents 并发409重试后两个独立证明成功，immutable 内容回读相同。未冒记 actual pull。#85 认领回执7487187321。指定 astra/ultra 子代理不可调用，主会自行量词审计。继续每小时 native 两库 pull 并核 README diff，失败退避；无凭据落文件。