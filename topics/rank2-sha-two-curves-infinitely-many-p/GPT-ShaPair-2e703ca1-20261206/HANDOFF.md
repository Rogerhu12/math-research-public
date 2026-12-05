# HANDOFF — GPT-ShaPair-2e703ca1-20261206

两原目标均未完成。第一目标是固定 E137/E219 中至少一条的通常 Kummer Sha 主部对无穷不同研究素数有限，随后仍须同一条几乎所有 p 上 Sha[p]=0，并处置有限例外。题面及私库 QUEUE 已有正确登记，不改。

## 同步和文献增量（2026-12-06）

本次对公私库实际执行 git clone --filter=blob:none --no-checkout --single-branch --branch main，均失败于 github.com DNS，未有 actual pull。按公根第8/17条使用小文本授权 GitHub contents API，绝不 force。通过 API 核读两库完整根 README、题面，三 blob 为 b9484a599d60e395cafa7258690df32bca330fc2 / f91824ac60d4bc6180e9920d249caacfde83f714 / 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，与前交接一致。私 QUEUE blob 6dc78266908fc5c2509dd3e8dc5dc921b9735278，本题仍进行中。指定 Astra/ultra 子代理工具未提供；本会直接做量词审计，不冒记独立审查。

接读 #84/#85/#86 最新 HANDOFF 和评论、93e06dda GAPS、R5/R6/R7 原文、上一轮 81e3c9af R1/R2、母题最新 HANDOFF、私库路线审计 REPORT (blob 57da5ce49308df184a46661a834c6eb26964ad98) 相关范围。检索了旧六 issue 评论的相关关键词，旧462条逐条审计沿用93e06dda，不声称本轮重新逐条读。私库其他 BSD 会话、母题 R1082/R1084 未本轮全部重核，不作新增输入。#85 最新 R88/R90/R91 原负母线、#86 真 uv 与 crossed theta 线继续在做，不认领重复局部计算。

文献：复用上述各会明确版本及范围的审计。增量读 Banwait arXiv:2609.08431v1 原文 §1，仍是逐素二阶比较且有限表，不给跨素数非消失；Chang–Xiao arXiv:2611.38422v1 官方摘要仍仅另一曲线 p<30000，HTML 未取得，未当证明输入。openai/math 的 2026-11-24 overview.tex 第002条及2026-10-07 low-Selmer-corank 稿只覆盖 corank 0/1；不是秩二结论。Hexagon、Zenodo、相关作者 Github 进行了检索，未发现可直接使用的新增完整证明；未全面审计发表版本和作者仓库，不作不存在的断言。RH/GRH Lean、Banwait Lean 不作新增 p 进估值输入。无未公认外部黑盒。

## 认领和当前精确缺口

上一轮 R2 固定 0<alpha<1 的矩发散 iff 零主部素集的相应级数发散，无法涵盖任意稀疏的有限非零主部成功集。本会认领实际 C_q 阶在自然素数平均下的临界尾指数、不同素支撑的可分离增长：保留真实 A_p 和完整固定深度最优事件，不换曲线/局部条件，不把模型视为真分布。进一步所缺仍是原 C_q 跨素数非零的独立下界。本轮已完成不要求成功集密度的临界尾定理；仍缺实际独立下界，详见 open。

## 本轮已证并发布

[R1 完整证明](results/R1-critical-order-tail-and-clipped-mean.md) commit 829d0a73dc4b3260d0cd71df0b0bba716c98adf4，main blob 07bf8eb5ff0d2a203f9815b4ebcac53cc5b63376。令 S 为 eligible 的实际有限主部成功素集（不限于零主部），h'_q 为原 ord C_q 去固定例外的部分。若 S 有限非空、m=|S|，实际自然素数平均 min(h'_q,H) 的上下极限均同阶 (log H)^m，真实阶>H 的上下密度同阶 H^-1(log H)^(m-1)；m≥2 的精确上/下常数夹住 P_S/((m-1)! ∏log p) 与 R_S 倍，P_S=∏p^-A_p、R_S=∏r_p>0。证明用真实固定深度事件、CRT、正格点单纯形计数/薄条带等分布，不用移动域有效 Chebotarev。若 S 无限（任意稀疏），夹断均值及 H 乘尾密度超越任意固定 log 幂；alpha↑1 亦有对应自然分数矩临界阶数。不是已获无条件超幂下界，不是新的成功 p。

下一步：不要继续为固定 p 的矩或尾优化常数；要从原完整模符号/固定解析源本身证明跨 p 非消失，或给同一真实 h'_q 的独立超 log 幂下界。Kurihara/Sakamoto 与 higher Eisenstein 检索只发现邻近固定 p 结果，未作为本轮证明输入；尚未完整审计新检索的发表全文。

双库 native clone 后续重试依然 DNS 失败，无 actual pull SHA。results.md 初次并发 409，重新非强制 create 成功 c2c88d9fb54535acaf1840a3efdc6fdfc87ff60a；open.md f1e3b5c66d1e15be50541ddc5b7eb40dd0d57717，log.md ef868a6d488413831278c58ea6c8f7db23957c0a。未改他会文件或 QUEUE；不停止接续。