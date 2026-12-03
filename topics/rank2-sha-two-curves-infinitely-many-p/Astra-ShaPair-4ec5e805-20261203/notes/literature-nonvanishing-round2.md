# 外部非消失输入续核：2026-12-03 第二轮

本轮专查实际非消失，而不扩充 Fitting / Euler-system 容器。以下来源均按实际读取范围记录；没有一项被当作本题已经完成。检索失败或未命中不作为不存在的证明。

## 1. Hexagon 2611.01165v1 与原作者仓库

Peter Graham, *Numerical nonvanishing of mock plectic invariants*，Hexagon 2026-11-27：
https://hexagonmath.org/2611.01165v1
https://hexagonmath.org/pdf/2611.01165v1

原 PDF 的 Theorem 1、§§2–3 和相关范围段已读。这里确有原类非零见证：十八个所选 (E,K,p) 中十六个，另有六个一阶单位矩例。研究 p 必须是曲线的乘法约化素数，剩余像为 GL₂(F_p)，故不是本题两条 CM 曲线的无穷良好研究 p。§3 对 augmentation 处的 Fornea–Gehrmann divisor inequality 另列假设 (H)，明确指出所引用局部 invariant control 的长度在一个例子随近似深度增长；正文没有将该条件性指数结论冒作无条件全主部结论。

Zenodo 链接 https://zenodo.org/records/24573129 本次工具无法访问；未声称检查其附件。Hexagon 指向作者发布 https://github.com/6/clank-lab/tree/mock-plectic-invariants-v2/results/mock-plectic-invariants 和另一原始来源 cosmosgeek0/BSD。

已直接读后者当前 README 全文、`finite-selmer-certificate.tex` 的假设、主定理、§§1–4 与较高阶定理陈述。当前 head `0a3ead64c6bf2abf1accdba46a938685c835deaa`，2026-12-01；README blob `8f24cbf4a945e8f382bf270869f5d92d6ca2b160`。
https://github.com/cosmosgeek0/BSD/blob/0a3ead64c6bf2abf1accdba46a938685c835deaa/finite-selmer-certificate.tex

它的准确主定理是：在同一乘法约化与大剩余像假设下，原 mock plectic 类非零当且仅当某有限精度、某 admissible 辅助素的一阶矩非零；假设类非零后才给正密度辅助素。正文明确从通常复 L''≠0 到矩见证还需另一定理。README 后续多篇稿件也分别保留 global lift / arithmetic lift / scalar 未算等条件；本轮没有据 README 代审这些全文。

## 2. Fornea，arXiv:2603.28327v2

*Plectic Heegner classes*，2026-04-13 当前 v2：
https://arxiv.org/html/2603.28327v2

已读引言假设1.1、1.4、1.5、Theorems A–C、Conjectures1.9–1.10。Assumption1.4 要求 p≥5 且剩余像含 SL₂(F_p)；S 的 p-adic places 来自乘法约化的 inert conductor support。Theorem A 构造 partially global 类，B/C 比较旧 mock / plectic 类。原全 Selmer 性与 rank 的关系、指定类非零与 rank=r 的关系仍在 Conjectures1.9–1.10。不能删掉 CM 不满足的大像条件，也不能把构造定理当作低阶非零。

## 3. Burungale–He–Tian–Ye，arXiv:2508.19706v2

*Mod ℓ non-vanishing of self-dual Hecke L-values over CM fields and applications*，当前修订 2026-03-13：
https://arxiv.org/abs/2508.19706
https://arxiv.org/html/2508.19706v2

已读 Theorems1.1、1.4、1.6、1.9、1.10 及6.1–6.2的假设与结论。Theorem1.1 固定 self-dual λ、degree-one tower prime 𝔭，所有但有限个 sign+ 有限阶反循环角色 ν 满足 L(1,λν)≠0。Theorem1.4 固定 coefficient prime ℓ，有 (ℓ,6𝔭D_F)=1 且 CM type ℓ-ordinary，给 cofinite ν 的精确 ℓ-valuation=μ_ℓ(λ)。关键是 ℓ≠p；不是改变研究 p 后原 ν=1 的低阶导数。§6 simultaneous theorem 的两角色分别 self-dual / not residually self-dual，并在另一个不等于系数 p 的素点 𝔩 的角色族中取值。

这是真正的强非消失，可为需要此类原 auxiliary twist 的论证提供候选输入，但本题尚无使其返回原 E137/E219 augmentation 的比较。其CM主猜想应用不补原零阶或二阶的非零。双库检索发现 `topics/serre-uniformity/notes/2026-11-14-primitive-nonvanishing-literature-scope.md` 已核 v1 范围；本轮增量是核当前 v2 与准确两素数量词。

## 4. 已刊或近期 CM / Rankin 结果的准确范围

Bertolini–Seveso–Venerucci, *On p-adic analogues of the Birch and Swinnerton-Dyer conjecture for Garrett L-functions*，Ann. Inst. Fourier **76 (2026), no.3, 945–981**，2026-07-10正式刊出，DOI10.5802/aif.3726：
https://aif.centre-mersenne.org/articles/10.5802/aif.3726/

已读期刊记录与作者稿引言：它建立 Garrett–Nekovář height / leading-term 框架并证明其提出的 p-adic BSD 猜想蕴含 Elliptic Stark 猜想。这里的 leading term 与 rank equality 仍作为 Conjecture1.1；出版状态不把猜想改为已证非消失。

Wan–Xiang–Xu, *The Birch and Swinnerton-Dyer formula for CM elliptic curves of analytic rank one*，arXiv:2611.29641v1，2026-11-22：
https://arxiv.org/html/2611.29641v1

已读 Theorem1.1及相邻引言，完整 BSD 的前提是 analytic rank **one**。本轮未审5007行全文，更未将其 transfer principle 外推到两条 rank-two 曲线。

Berta–zur Verth, *Non-vanishing of central values of L-functions with angular restrictions*，arXiv:2601.21642v1：
https://arxiv.org/html/2601.21642v1

已读 Theorems1.1–1.2。正比例同时非零的是变化 Dirichlet characters mod q 的 L(χ^a,1/2)L(χ^b,1/2)，角限制指 normalized Gauss sum 的复辐角。它不是固定 CM 字符的 p-adic valuation 非消失。

David–Devin–Waxman, *One-level densities in families of Grössencharakters associated to CM elliptic curves*，Mathematika **72 (2026), no.1, e70067**，首次在线2025-12-18：
https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/mtk.70067

已读引言与 Corollary1.3前提。变的是固定 CM 字符的幂族；central nonvanishing proportion 另假设这些 Hecke L-functions 的 RH。用户允许的 ζ / Dirichlet GRH 五定理不包含这些非零 infinity-type Hecke L-functions；即使加该假设，复非零也不是原研究 p 估价。

## 5. Zenodo 全 BSD 声称的自述状态

检索命中 Yoshinori Shimizu 的旧 record17010555。沿其“newer version”实际跳转到 record17168424：
https://zenodo.org/records/17168424

这是2025-09-21的v1.1，元数据更新于2026-11-08。原作者页面的 Disclaimer 明确说该工作稿的证明含有致命错误，并指向未在该条目明确链接的较新框架；同页摘要仍保留全 BSD 声称。故不能只引用摘要声称本题已解。本次读的是记录而不是PDF全文；未独立定位错误，亦未声称不存在其他修订。

## 6. 本轮去重与未取得原文的条目

- Adachi–Katagiri–Shii 2609.35626 已在本会话 `notes/literature-status.md` 和母题 `notes/2026-11-27-mixed-weight-period-audit-and-height-difference-scope.md` 核过，本轮不重做。原 Theorem1.9 的 Hyp4 还明确排除 ordinary CM；supersingular 两 heights 非平凡不等于二维 determinant 非零。
- Wu–Zhu 2611.29541 的 arXiv abs/html/pdf 均未通过本次工具取得。检索索引描述为变动 Fermat cubic 参数、固定3主部；在取得原文前不把索引描述登记为已核定理，更不作本题输入。
- 一个聚合检索页把 class-number 声称排在 query=2608.25406 的页面；原 arXiv2608.25406v1 实际是 Elkies 的 K3 rank17 论文。已以原文纠正检索关联，不从聚合页面臆造论文编号。

## 对当前三节点的影响

以上实际非消失都是有限原例、变动 auxiliary character、或有明确不同的表示与约化条件。没有取得对原两曲的无穷 p 低阶 Mellin / anticyclotomic Katz / primitive one-prime scalar 非零结论。此结论仅限本轮实际读取来源。继续优先原 G0；已知原交叉 U 非零，但 p端双源偶、原单源奇且完整射线 trace 保留 parity，不能用此 U 替代原 κ 低阶标量。
