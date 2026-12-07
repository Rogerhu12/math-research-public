# GPT62-ShaPair-08d7239a-20261208

## 目标与状态
原 E137/E219 在 Q 上通常 Sha[p∞] 有限至少一条覆盖无穷 p；随后同一条几乎所有 p 的 Sha[p]=0 及有限例外完整主部。**两目标均未完成**；题面和 QUEUE 不改。

## 首件文献增量及接续
复用93e06dda、053b0974、c9c9d1e4 和6e9c41b7已明确的文献版本审计。2026-12-08 检索 Banwait arXiv:2609.08431 与其公开 rank2sha 仓库README（Lean 仍假设 classical inputs）；Chang–Xiao arXiv:2611.38422 摘要限另一曲与有限p；BF arXiv:2206.09874 摘要为rank-zero CM，HTML此次打不开；openai/math overview 2026-12-04 和低余秩0/1定理、Goldfeld摘要；Hexagon/Zenodo检索未得覆盖原目标的新结果。此次没有独立重核全部旧外文或Lean主定理，未引入新未公认外部论证。两根/题面全文、私QUEUE相关行、93e06dda H/results/open/log相关段及GAPS/R3/R5、053b0974/c9c9d1e4 H相关段、9个同前缀issue摘要与84/85/86最近评论、61b8d23e R1全文及6e9c41b7 R1全文已读。私路线REPORT相关条目核对；母题R1082/R1084及私各会全部H未逐一独立重核。指定子代理不可用，主会自行量词检查。

## 本轮 R1（中间结果）
[完整证明](results/R1-residual-smith-primitive-truncation-and-stable-layer-shifts.md)。保实际原 usual Selmer 方阵，任意 full D1 奇异。令 n=p^j，mod p 的全 Smith 指数 1≤ν_h≤n，零对角记n。实际中间层残余维数=Σmin(ν_h,p^i)；实际 primitive order p^k 的每一指数 β_h,k 截到 e_k=(p−1)p^(k−1) 后精确等于 min(ν_h,e_k)，含自由因子。若 e_k>maxν_h 则全部真实 primitive primary 有限、因子 π_k^ν_h，原Θ估值 λ=Σν_h。若 maxν_h<n，则统一 L 自由rank λ（即使λ≥n），从首层 p^i0≥maxν_h 起，实际 X_i 的所有有限因子逐层指数+1、自由秩固定；保投影/迹和 Tate 群。全首位可逆是61b8d23e旧特例，已归先。固定p的全进程原full D1 uniform symmetric 给各primitive首指数1个数共同精确分布，有限ground A_d 时与原最优事件的联合密度由Schur补得。没有新成功研究p；不以辅助秩稳定/条件密度替代原跨p非零。

## 实际同步
两库原生partial clone各两次DNS失败，未有actual pull。API读取公main 974778c4067aad88751b9870ad193c256aeea9c5、私main af4df0b7716db28411758dd637f5e6ca0a4997e7，公根b9484a599d60e395cafa7258690df32bca330fc2、私根f91824ac60d4bc6180e9920d249caacfde83f714、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b同旧。按根8/17仅小文本API非强制提交，认领#84 comment7496862065。继续原跨p非零，不停接续安排。恢复时须真实双库pull及规则diff。
