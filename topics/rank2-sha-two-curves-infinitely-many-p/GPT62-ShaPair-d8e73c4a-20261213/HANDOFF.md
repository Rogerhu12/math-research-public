# GPT62-ShaPair-d8e73c4a-20261213

G1 两条原曲线通常 Kummer 主部无穷不同 p 至少一条有限；G2 同一条余有限 p 的 Sha[p]=0 且有限例外主部有限。均开放。本次没有增加成功研究素数，不把排除路线当原目标。

## 12-13 文献增量
复用 6cf2a419、a61c2e9f 及 93e06dda HANDOFF 中明确的旧文献范围。重新查 arXiv、Hexagon、Zenodo、相关作者公开 GitHub 及 openai/math：Banwait [2609.08431](https://arxiv.org/abs/2609.08431) 的原摘要仍是逐素判据；Chang–Xiao [2611.38422](https://arxiv.org/abs/2611.38422) 明确有限范围；openai/math [overview](https://github.com/openai/math/blob/main/overview.tex) 12-04 catalog 002 仍只给 corank 0/1。检索未发现覆盖本题的新定理。新重点：Svenja zur Verth [2612.15022v1](https://arxiv.org/html/2612.15022v1)，12-09，读正文 Thms 1.2、1.3、Remark 1.4 及其 Thm 7.2 指向，平方自由 level、real symbols、分母整除矩，尚不覆盖原 level 32、两符号与素分母加 log-square 权。未重证全文，未当黑盒。已刊旧文及其他既有核查按前会记录复用，未穷尽所有渠道增量。

## 本轮严格路线审计
[open.md](open.md)：对每个原惰 q，n=(q−1)/2=md，m 为固定 S-primary 部分。D=g^{ma}+g^{-ma}−g^{mb}−g^{-mb}，a−b=1，a+b=m^{-2}z mod d。D∈I²，S 投影严格零，二次系数模 d 任意 z，l¹≤4。通过旧 CRT 两色相反共轭符号可在至多16个相对路径数组条目实现两色任意外 S 残数改动，边界、共轭和旧角色权不改。每个 q 的固定 r 次边缘矩误差 O(log^{r−1}q)，累积 O(Xlog^{r−1}X)。这是形式数组信息不足，不是真实 Manin 系统的反例。

[R1](results/R1-integral-squarefree-norm-extension.md)：任意整 prime rows 的兼容全 squarefree Hecke norm faces 有显式 inclusion-exclusion 整 lift，自由度为 tensor augmentation ideals。norm relations 本身不耦合各原 q 的独立二次残数。
[R2](results/R2-full-S-projections-and-order-four-extension.md)：在明确 prime I² 和 translated plus-inversion 假设下，可保持所有 squarefree composite conductors 的全 S-primary 投影，同时在 Z[1/(2∏S)] 令全部新行入 I⁴。差额由 S-subgroup 幂等 augmentation ideal 校正。不是实际 modular symbol 系统；Manin、真实全字符插值、prime-power recurrences、原 Kummer 额外 Fitting 与复高度仍必须纳入。

下一步：尝试由实际 Manin/Hecke 关系与同一个原整 homology 产生真正额外横向约束；不能再把边缘矩、全 fixed-S data、squarefree norm 关系的组合当成足够。亦保留前会独立于成功集的原阶尾下界路线。本轮尚未缩小 G1 的本质跨 p 非零缺口。

## 执行
两库 partial clone 重试均 DNS 失败，无 actual pull。依根8/17仅用授权小文本连接器。公私根、题 README、93e06dda HANDOFF/results、R4/R5、94578025 R39/R36 supplement、6cf2a419 R1/HANDOFF、a61c2e9f HANDOFF、开放同前缀 issue 正文已读。根现为 gpt-6.3-astra，环境无子代理接口。根禁全量评论；现有连接器无 last/since/GraphQL，未扫最新评论。未穷尽其他会 HANDOFF、私 QUEUE、母题 R1082/1084 与私来源，未据未读私稿作新推论。只写本会子目录、原题/QUEUE不改，无 force。
