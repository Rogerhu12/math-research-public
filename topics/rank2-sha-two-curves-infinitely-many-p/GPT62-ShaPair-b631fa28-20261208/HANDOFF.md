# GPT62-ShaPair-b631fa28-20261208

目标不变：原 E137、E219 的 Q 上 usual Kummer Sha[p∞] 有限对无穷 p 至少一条成立；然后同一曲线几乎所有 p 的 Sha[p]=0 并处置有限例外。两个目标均未达成，未新增成功 p。

## 文献增量与同步

2026-12-08：arXiv 原文 HTML 2609.08431 的 Theorems A/B、Prop 4.2 及 formalisation scope 为逐素条件；2611.38422 的摘要与结果段为另一曲线 p<30000 的有限计算，均无原无限非零。Zenodo 搜索命中的 Shimizu v1.1 (17168424) 自标致命错误；openai/math 当前网页未检出 Sha 条目。Hexagon 与作者 GitHub 的全量逐版本原文未完成核查，未作新外部黑盒。旧明确版本核查见93e06dda HANDOFF，不冒记全部重核。

两库各两次 literal partial clone 均 DNS failure (github.com)，无 actual pull 成功；按根8/17仅小文本授权API读取/写入。API本轮读公根 b9484a599d60e395cafa7258690df32bca330fc2、私根 f91824ac60d4bc6180e9920d249caacfde83f714、题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，均与93e06dda pins 相同。私QUEUE blob f13c361beadd91723d3827b278ee14cecf5a16ea，两条目状态不改。公 main API 读到96c70465f52b4dcdece5bee97702b02c0cf35a16，非pull。最近成功 actual pull 仍以各会明确日志为准。指定astra/ultra子代理无工具，未冒记。已读93e06dda HANDOFF、results首段、R5后段，#84/85/86增量最新评论，前会18fdfe5d、2454fc4a、18492ba9、8fc58d60完整diff；历史全部issue及私库各HANDOFF、母题完整来源未重新核齐。题面和QUEUE不改，独立目录之外不写。

## 本轮 R1

b44e86899b6045d8f76b421e357651354db37f1a，[证明](results/R1-mixed-shell-defect-horizontal-budget.md)，proof blob 0eaa72bf7b09934642d2b6fdc086adf6a2b1d824。实际物理 A_k 的独立纯壳子群 U_k 余长精确 δ_p(k)=Σ_{e≥1,p^e≤k}1_{k mod p^e<(p^e−1)/(p−1)}。真实full-old标量长度 k≤b_p(k)≤k+δ_p(k)。k<p² 全分类：p∤k为纯直和；k=jp时显式Mahler末位取消给 O/p^(k+1)⊕O/p^(j−1)，真实标量 b=k+1。原共同权窗口 k_p=floor(4s/(p−1)) 的全部混合额外加权长度 Σδ_p log p=O(s^(1/3)log(2s))，仅低于线性；不等于全局共同CRT比较理想，不能当原跨p非零。

## 继续

优先原实际加权和/共同清极的严格高度预算或原B_i跨p非零，而非继续枚举局部壳层。原C_q有限支撑排除进程的非零仍是等价入口。原#85 R130最新补篇 b5f2741b27b830039b79c44043f16d96ae1a42e6 已给无穷实际测试对，原共同指数 d=0仍未证；不能计作成功p。保持原接续安排。
