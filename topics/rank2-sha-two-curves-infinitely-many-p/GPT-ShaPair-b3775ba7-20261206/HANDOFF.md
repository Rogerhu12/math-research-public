# GPT-ShaPair-b3775ba7-20261206

两目标均未完成：原 E137/E219 至少一条在无穷研究 p 的 Q 上通常 Kummer Sha[p∞] 有限；随后同一曲线几乎所有 Sha[p]=0，并付清例外主部。题面、私库 QUEUE、旧会文件未改。

## 文献增量（2026-12-06）
接读 93e06dda、053b0974、c9c9d1e4 的已核范围。复核 arXiv 2609.08431、2611.38422 公开摘要及 openai/math 2026-11-24 overview：Banwait 是逐 p 二阶判据及带文献输入的形式化；Chang–Xiao 是另一曲线 p<30000 的有限结果；OpenAI 目录002为低 Selmer 余秩0/1。这些不供给本题原秩2水平非消失。仅摘要/目录增量，未冒称重新全文核过；未全部覆盖 Hexagon、Zenodo、作者GitHub、Lean主定理/公理，不以这些作黑盒。

## 已证 R1
[完整证明](results/R1-exact-rational-laurent-jet-denominator.md)：a35d1d59fd2a5ddd590819e25b6b8697b972d58f，修正文档链接/公式分隔 6d36b455df4d075671326133b78fc1c1d95caddb；main blob 0ed7f4f40a8af3f02e7bec904c7416ecd423c214。原 R95 十算子、四 Gaussian 方向，若 I 为实际特征零非零 jet 指数，同一有理 Laurent 算子精确拟合的最小公共分母（固定例外 S 外）恰 D_I=∏_{p∉S} p^{2Σ_{n∈I} min_i v_𝔭(γ_i^n−1)}。加强 a82c5b6a §5 的逐指数最大值为全部 signed nodes 的共同消零次数，且局部/全局充分性均证明。共轭成对使导数条件不额外付费；两曲共用算子取 I 并集。R95 ideal-power count 给 log D_I=O(H^(5/4))。仅 restricted operator 系数分母，不下界任意 physical 原像，不断言 moving-p 的 active 指数或 principal 非零。

## 接续
原 R5 每个有限 S 的完整排除进程内 C_q 非零未证。R95 原 principal M′ 横向非零或任意 exact physical preimage 的净预算仍缺。此前近似 Laurent 已最优，不再优化。#85 R97/R98 原两曲正乘积八方向四阶像及原分子费用，母题 R1172–1176 指定 Heegner 槽/真实 Zp 非零缺口见其最新 HANDOFF，不重复。

## 同步与规则
两库实际 ls-remote/partial clone 都 DNS 失败，无 actual pull。按根8/17用普通 contents API 小文本非强制提交。API 核公根 b9484a599d60e395cafa7258690df32bca330fc2、题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根 f91824ac60d4bc6180e9920d249caacfde83f714，和先前读点一致。私 QUEUE blob 6dc78266908fc5c2509dd3e8dc5dc921b9735278 原行正确。读93e06dda核心记录、85/86/母题HANDOFF、84/85/86最新各6条；未重新逐条核全历史、私BSD全部HANDOFF。指定子代理接口不可用，未冒称独立global审查。恢复原生后实际pull两库并按根逐次查规则diff，不强推。
