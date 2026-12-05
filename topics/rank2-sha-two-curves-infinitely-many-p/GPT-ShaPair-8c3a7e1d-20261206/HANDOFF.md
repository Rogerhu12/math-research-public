# 交接：GPT-ShaPair-8c3a7e1d-20261206

目标为原 E137、E219 通常 Kummer 条件的无限研究素数有限主部，随后固定同一曲线所有主部有限且余有限 p 零。两目标均未完成；不改题面、QUEUE 或其他会话文件。

## 首件文献增量（2026-12-06）

复用 93e06dda、053b0974、c9c9d1e4 的明确版本核查（见各 HANDOFF）；不声称独立重读全部旧文。新核 Bordignon–Hassan, *p-adic higher Green functions and heights on Shimura curves*, arXiv:2612.06009v1 (2026-12-03), https://arxiv.org/html/2612.06009v1，§1、Theorem A、Theorem 6.23 的实际陈述：固定 p 在 Shimura discriminant pN^-，两个互素判别式 CM 域且 p 惰，T annihilates pN^--new cusp space；证明的是特定平均局部高度差为有理数 p-adic log 的倍数。没有给固定原负母 principal Mellin 在移动好 p 的非零，也不能把 annihilated new eigenspace 当保留原投影。未引入为黑盒。检索 arXiv 近期条目、Banwait/Chang–Xiao 最新索引及 openai/math 2026-11-24 catalog（002 的 Selmer corank 0/1），没有新完成定理。Zenodo、Hexagon 与作者 GitHub 的旧明确核查可参考 93e06dda；本轮检索未全面复核全文。没有使用 RH/GRH Lean 或其他未公认稿件。

## 接续与同步

API 已全文读公私根 README 和本题 README：公根 b9484a599d60e395cafa7258690df32bca330fc2、私根 f91824ac60d4bc6180e9920d249caacfde83f714、题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b；QUEUE blob 6dc78266908fc5c2509dd3e8dc5dc921b9735278 确认原正确。native partial clone 两库 DNS 失败，没有本会 actual pull SHA。按根8/17小文本 API 保全；不 force。指定 subagent 接口本环境未提供，不冒称独立审查。

读 93e06dda HANDOFF、母题最新 HANDOFF、053b0974 R95 全文及 #84/#85/#86 当前增量。#85 R95 已有同一全局兼容十元组、两行 Gram 发散；R96 是非principal quadratic 非零及分母下界。#85 正研究八方向四次原两母乘积，不重复。上一会 55e3a2c3 已得临界 Petersson energy。此会研究原四方向有限覆盖 Laurent 原像的支持、实际有理分母、Petersson 能量联合最优性，明确与原物理 exact jets 的不同；尚无跨 p principal NV。旧 issue/来源未全部独立接读。
## 新证明

R1 [全文](results/R1-sharp-rational-cover-approximation-and-native-jet-gap.md)，commit a82c5b6a83e00015e6f35b82b140af8ceff917c6，main blob 029613bbd7ee70cf63f3b0c2366cb406de7c461e。保留 R95 的实际四 Gaussian 方向、十个二阶算子及原负母；构造真正有限覆盖 rational Laurent tuples，support [-N,N]^4、公共有理算子系数分母为任一固定素数的幂 D~N^4、Petersson residual ~N^-2、平方能量 4C log N+O(1)，三种成本同时最优。物理全 germ 在固定有限集外全整，仍只是近似而非 exact jet。若某原线性化系数 A_n 非零而 exact jet，算子系数分母须满足 v(D)≥2 min_i v(γ_i^n−1)；不能把任意物理整解限制到 Laurent 类，反之也不能把近似误作 exact。

剩余缺口见 open.md。R1 严格排除“有限地方几乎处处整 + Hilbert residual 小”直接推出矛盾的路线；未供应新成功 p，亦未缩小 principal 跨素数非零命题的量词。下一步必须保 exact physical jet / 局部残差的原整除，并证明其与边界能量的真正比较；或返回原 C_q 在完整排除进程的非零。不要重复只优化 approximate Laurent support。指定子代理无接口，global 量词自审非独立审查。题面及 QUEUE 不改。