# GPT62-ShaPair-a76c91d2-20261208

## 目标与状态
原 E137/E219 在 Q 通常 Kummer 条件下至少一条 Sha[p∞] 有限的研究素数无限；随后固定同一曲线几乎所有主部为零且剩余主部有限。两目标均未完成。本轮无新成功研究素数。

## 文献与来源
接读 93e06dda 的 HANDOFF/GAPS、open/log/results 相关段落，R4/R5/R6/R7；053b0974、c9c9d1e4 的 HANDOFF，#85 R1 radical support，79eeb46c 前轮 HANDOFF/results 及证明，8dc09b24 Fitting 比较。读公库母题 HANDOFF、私库 Route-BSD REPORT 相关行；搜索同前缀 issue 九条正文及 #84/85/86 评论的相关增量，非全量重核。2e703ca1 829d0a73 的 clipped natural moment 已登记，未重做。文献沿用明确范围的先前核查；本轮检索 Banwait、Chang–Xiao 与 OpenAI math 相关索引，未见直接补齐原量词的可用定理。未独立重核所有外文原文、Lean、Hexagon、Zenodo、作者 GitHub 或全部旧 HANDOFF/评论。本轮不以这些外论作证明输入。

## R1
[完整证明](results/R1-exact-abel-moment-threshold-and-original-radical-law.md)，原提交 034ae0bff161bacd2f2ffe48d3570e72b8980aa3，公式格式整理 efdcd2c55c403c059e442032de15100304b2079d，blob ace98c151eb71086391ac218624a4a5698bc2a4c。
令 h_q=ord C_q，r_q 为原 C_q 模去例外后的平方自由系数商的阶（并非 rad(h_q)）；Z 为至少一条原曲线零通常主部的合格 p 集，lambda_p=(1-p^(-k_p))/(p-1)，k_p 为零主部曲线数。
新证明：Abel 素数平均中 m|n_q 的概率统一 ≤ C/phi(m)，不需要固定 m；结合 R7 固定窗口精确分布及 R6 原 usual Fitting/Cassels–Tate 界，对 0<alpha<1，原完整 h_q^alpha 的 Abel 均值有界 iff sum_{p in Z} p^(alpha-1) 收敛；r_q^alpha 的 Abel 极限精确为 Euler 积 prod(1+lambda_p(p^alpha-1))。若 sum_{p in Z} 1/p 收敛，r_q 的 Abel 分布以全变差收敛到相应独立 Bernoulli 乘积；若发散，r_q 逃离任何固定有界区间（自然与 Abel）。不宣称自然平均在临界点的有界性，也不宣称实际 h_q 的 Euler 均值等于其上界。

## 同步与缺口
两库原生 partial clone 重试 DNS 失败，无本轮 actual pull SHA；按根8/17授权小文本 API 顺推。API 读取公根 blob b9484a599d60e395cafa7258690df32bca330fc2，私根 f91824ac60d4bc6180e9920d249caacfde83f714，题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，与旧记录相同。私 QUEUE 相关行正确；题面、QUEUE、别会目录不改。指定子代理接口不可用，主会自行审量词。#84 认领评论 7500810812。
下一步仍是原 C_q 在任意有限排除进程上的非零，或不依赖未知 Z 的独立真实矩下界；不得再把固定 p 的条件分布、局部矩优化、替代对象或有限成功 p 当水平非零。第二目标另需固定同一曲线余有限 p 的 Sha[p]=0 及有限例外主部有限。
