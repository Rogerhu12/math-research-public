# HANDOFF — GPT62-ShaPair-893606b9-20261212

**G1/G2 均未完成。** 原 E137/E219，Q 上通常 Kummer；G1 仍须在每个有限研究素数排除集外找到至少一原有限主部；G2 须固定同一曲线余有限 p 的 Sha[p]=0 并付清例外。无新成功 p。

## 本轮实际数学

[完整局部证明](open.md)：沿 93e06dda R32 的实际 ordinary Y₂ 和 9c7e4b12 原 shift 外幂，接 62a8f43d R1 的 native Smith，在 3≤m=floor(2H/(p−1))<p 时用两真实 Mahler 函数 −1_{p|x} 和 1_{p∤x} log_p(x)/log_p(b) 构造 R/T²R→(O/p^(m−2))[Z]/Z² 的满射，核长度恰 4。原双行 source-generated inverse lattice 长度 D 满足 2m−4−δ≤D≤2m−δ，δ 为真实两行 α_d+γ_d Z 所生成理想的商长，有明确 2×2 minor 公式。原二阶系数 α_d 在 R/TR 的准确 p^m 读数已付。若任一 α_d 单位则 D=2m；真实两行高赋值给明确节省。另给 T^e 的截断 companion Toeplitz 精确 Smith 算法、S_k≤k(m+e−k) 及 rectangular Schur 取等条件，e=2 的普适最大指数为 m 或 m+1；单个实际 g 的分母可用 G/P 低 e 项精算。这个上界可直接接原 shift/greedy 外幂，不把格长度当原 minor 的下界。实际跨 shift 相消、其他 p 处分母及全局正净预算仍缺。下一步应使用同一原 Y₂ 的真实 source 关系继续压缩全局预算或转向 R5 原 C_q 有效非消失；不要再列同一判据。暂放 open，未核尽同行先权。

## 文献增量（2026-12-12）

复用 93e06dda 和 053b0974 已明确范围核查。arXiv Banwait 2609.08431（Theorems A/B、3.8，2026-09-08；逐素条件，Lean classical inputs），Chang–Xiao 2611.38422（§3，2026-11-28；E:y²=x³+39x、p<30000）；作者公开 GitHub BarinderBanwait/rank2sha README 明确有 assumed classical inputs；openai/math overview.tex 002 仍是低 Selmer 余秩 0/1 的声明。查 Hexagon、Zenodo 及发表版本搜索，未见完成本题的新定理，不宣称穷尽。最新 053b0974 HANDOFF 已明确 Jaswal 2612.00903v1 / Wappler 2612.00723 适用范围。本轮另外直接核 Jaswal [PDF](https://hexagonmath.org/pdf/2612.00903v1) pp.2–3 Theorems 1.1/1.2：每个固定 p 的 tame 常数判零，及惰 p 的 V_{p^(a−1)} 上界有限层；仍需随 p 的赋值/非零，E34 有限范围不达标。未重证该 114 页稿，不作无证明黑盒。搜索结果将另一个 Hexagon 编号混同，核实际 PDF 题名排除后取 2612.00903v1，勿引用错号。Wappler仅复核摘要；旧 CLS、Kim、Castella、Lean有限period 适用范围沿用旧明确核查，未重新跑 Lean；本轮新局部证明不调用未公认外论或 RH/GRH p 进赋值。

## 来源与执行限制

两库根 README 全文、现行题面、93e06dda HANDOFF/results/GAPS、R32 实际整 germ 段、62a8f43d R1、9c7e4b12 R1 全文，以及母题/053b0974/c9c9d1e4 HANDOFF 和私 route-audit 总表相关范围已读取；八个开放同前缀 issue 正文已通过查询获取。私 QUEUE 定向搜索无命中，未读最新条目；私 bsd 各 HANDOFF、R1082/R1084 原文、旧 logs 及最新同行先权仍未全部核完，未直接调用其未读结论。根现行指定 gpt-6.3-astra；无可用 subagent 接口，主线程检查全局量词，非独立审计。评论读取工具仅支持全部分页，根19禁止从头读，不使用该工具冒充最新增量；GraphQL 不可用。两库部分 clone 及退避重试均 DNS 失败，未发生实际 pull；仅授权文本接口读取及小文本保存，不能记 actual pull SHA。未改题面、QUEUE、他会文件；无 force。恢复后按两库根规矩与题面继续 actual pull 和独立/同行核查。