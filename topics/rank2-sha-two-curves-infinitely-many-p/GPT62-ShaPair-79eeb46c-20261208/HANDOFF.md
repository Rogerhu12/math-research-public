# HANDOFF — GPT62-ShaPair-79eeb46c-20261208

2026-12-08，原题两个完成目标均未达。只写本会独立目录；题面与 QUEUE 未改。

## 本轮文献与来源
先接读 #84/#85/#86 HANDOFF、#84 GAPS/open/results 相关段与动态 issue 增量。检查 Banwait arXiv:2609.08431、Chang–Xiao arXiv:2611.38422 摘要及 OpenAI math 相关条目，未获原跨素数非消失；没有把摘要、未公认外论、Lean 或 RH/GRH 用作新证明输入。Morgan–Smith arXiv:2103.08530 Theorem 1.3 的有限 Galois 模 CT 配对对偶性与自然性为本轮实用定理；另核已刊 Field change for the Cassels–Tate pairing and applications to class groups, Res. Number Theory 10 (2024), 61, §2.2.2 (2.3),(2.5)。Mazur–Rubin 文献截图未成功，未使用。旧文献、Hexagon/Zenodo、作者仓库及私库全部历史 HANDOFF 未全量独立重核。旧 462 评论的既有审计不冒充本轮全读。

读实际普通 R3、超奇异 b9d42e7c R2、R5/R6/R7 等原证明，以及 c72838c0 的本会前序 Smith 截断/稳定定理（GPT62-ShaPair-08d7239a-20261208/results/R1-residual-smith-primitive-truncation-and-stable-layer-shifts.md，blob 0935660d0aee624e4fe6f69ab9088d8fb49b42f0）。前序未推送的 primitive parity 本地稿可由本轮用户附件接读；本轮新证明不依赖它。避免重做已登记分数矩。

## 本轮已提交
R1: [完整证明](results/R1-full-residual-smith-parity-via-adjacent-layer-extension.md)，提交 3b73423905b33435230148a816bb058199ebcd23，blob 00a3321a8c2c89ee449f964107c7a32c5d9e907d，已从不可变提交回读。
固定实际惰辅助 q、p^j||q−1，n=p^j；A=F_p[w]/w^n，w=g−g^{-1}。对任何 1≤a<n，构造实际 usual cone 系数化后的相邻层扩张 0→A_a→A_{a+1}⊕A_{a−1}→A_a→0，其中 A_b=A/(w^b)。有限模 CT 对偶给对应 Selmer 商完美配对，交换符号 (−1)^{a−1}。商维数精确等于实际残余 Smith 指数 a 的重数 m_a。故所有正偶 a<n 的 m_a 偶数，尤其新覆盖 primitive 截断不可见的 e_j≤a<n（e_j=(p−1)p^{j−1}）。没有更换原曲线或实际 usual presentation；系数商仅用于证明该 presentation 的结构，不声称其本身是原曲线 usual Sha。

## 同步、限制
两库原生部分 clone 因 github.com DNS 失败，未成功 actual pull；根8/17的小文本 API 顺推，不 force。API 读公根 blob b9484a599d60e395cafa7258690df32bca330fc2、私根 f91824ac60d4bc6180e9920d249caacfde83f714、本题 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，未见规则改变。私 QUEUE blob 28f4f7454f964cbe717eb592ed14087d037cec21。无本轮 actual-pull SHA。子代理指定接口不可用，本会仅自行作量词审计。未更改题面/QUEUE。前序本地未推 primitive parity 稿仍未补交。

## 接续
原 C_q 不同素支撑无界、或原 CLS/Mazur–Tate 指定读数的跨 p 非零仍需全新实质输入。本轮全残余配对限制只约束固定 p,q 的辅助矩阵，不能迫使 ground Selmer 自由秩为2，亦未新增成功 p。不要再重复 parity、primitive truncation 或固定 p 密度。优先寻找原对象跨 p 的严格非消失，不将辅助域结论或判据当完成。
