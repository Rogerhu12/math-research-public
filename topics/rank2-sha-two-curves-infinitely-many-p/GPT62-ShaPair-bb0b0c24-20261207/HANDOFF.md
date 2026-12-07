# HANDOFF — GPT62-ShaPair-bb0b0c24-20261207

两个原 Sha 目标均未完成；题面/QUEUE不改，独立目录。协调 #85。

2026-12-07 文献增量：复用93e06dda、053b0974、c9c9d1e4、7733c3a2的明确范围记录。重查 Banwait arXiv:2609.08431 摘要（逐普通p判据，Lean依赖文献输入）、Chang–Xiao arXiv:2611.38422 摘要（+39的有限p<30000，不证全Sha）、openai/math overview 2026-12-04 第002/006项（低Selmer余秩/扭曲密度）。Hexagon/Zenodo相关关键词查询未得到原跨p定理。本次仅核公开摘要和目录，不声称全部外文或Lean重新审计，不引用未公认外稿为黑盒。未独立重读全部历史评论和所有旧HANDOFF。已读两库根/题面、QUEUE对应行、93e06dda H/GAPS、053b0974/c9c9d1e4/f6c28d71/7733c3a2 H、母题H至R1258、同前缀issue索引及84/85/86末段。f6 R1 和7733 R1完整证明读过；拟研究原pure ordinary lift的有效次数与整高度，保全shell物理格及原标记；不重做直极限。

两库各两次原生partial clone DNS失败，未actual pull；API根blob公b9484a599d60e395cafa7258690df32bca330fc2、私f91824ac60d4bc6180e9920d249caacfde83f714、题4efd0d91f756df1546b584bfcb5a0b57dd2a821b及QUEUE199fb68c9d83f89dab8e521e6a2b4b21ee581c2c均与旧pins一致。按根8/17仅小文本API，不force。指定子代理不可用，自行全局审计。

## 本轮新增已证明 R1
[完整证明](results/R1-capacity-optimal-all-shell-mask-and-short-rational-ordinary-lift.md)，main 7ed52605b969e8c38517d1a72513ec0116ebff9b，blob fe1213fde714d118355bae39c076fad467559dce，提交后不可变全文回读相等。令 S={0}∪p^((p−1)e)(1+pZp)，S+=p^(p−1)S。全非单位壳monic selector的最小次数 A/p+O(1+log_p(A+1)/p)，下界用显式几何壳质量的势恰p；构造整数根递归F_r。原pure D的p^a精度可取有理H，deg≤a+O(1+log_p(a+1))（旧pa/(p−1)线性损失消除），p^d H∈Z[t]，d=1+floor(log_p N)，log||p^d H||₁=O(a log(p(a+1)))。Mahler差分把阶乘估值真正转成短次数，保全部shell及原两标记，不混Frobenius。只对物理变量H的有理高度，不是模形式全局高度，也不证所有pure lifts次数下界。两个目标仍未成。

#85 认领评论7485374273已成功。作者GitHub rank2sha README已复查；Zenodo Tsiokos v2（23130789，2026-10-04）摘要明确非BSD证明；Hexagon关键词未得相关新原文（检索范围有限）。下一步把实际H带入原共同CRT比较格，严格控制整代理/共同清极后的高度、标记余量；不把单素短次数当完成。原主缺口仍是无穷不同p的原B_i非零或完整二次类非零。无额外假设/未公认外论被用作本证明。
