# 原全 minus 整商的绝对高度预算（2026-12-12）
沿用 GPT62-ShaPair-0a7858e8-20261212/results/R1-fixed-denominator-minus-shells.md 的真实 A_B,D_p,G_B、单向相容素数集 B、固定周期分母 C。令 k=|B|>0,n_p≥2 偶，M=∏p^{n_p+1}, N=Σn_p, P=∏(p−1)，X_p 为本原 p^{n_p} 次根。h 为绝对 Weil height。证明（绝对正常数 c,C_1，常数 C_E 只依两原曲线）：
c√N ≤ h(∏D_p(X_p)) ≤ C_1√N+μ，其中 μ=Σ_p p log p/(p²−1)(1−p^{−n_p})。
h(G_B(X))≤ (log M+log P)/2+log(1+log M)+C_E+C_1√N+k log2。
令 J=2/(∏D_p∏e_q)，则 c√N−k log2≤h(J)≤C_1√N+μ+k log2。固定 B 时真实 signed 除因子成本 Θ(√N)，不是逐层线性，亦非仅 geometric norm 的常数。低阶 selected tuple 先按原R1降层和删除平凡方向，应用同一证明。
## 证明
p 固定，a 均匀遍历 units mod p^n。X_r=log|1−exp(2πia/p^r)|，F_r 由 a mod p^r 生成。p 个提升的乘积为 1−exp(2πia/p^{r−1})，故 E[X_r|F_{r−1}]=X_{r−1}/p (r≥2)。E X_1=log p/(p−1)，于是 m_r=log p/φ(p^r)。L_p=log|D_p|=Σ_{r=1}^n (−1)^{r+1}X_r，E L_p=p log p/(p²−1)(1−p^{−n})。精确 Cov(X_r,X_s)=p^{−(s−r)}Var(X_r) (s≥r)。
一致二、四阶界：d=min(a/p^r mod1,1−a/p^r mod1)，4d≤2sinπd≤2πd，故 |X_r|≤C+log(1/d)。在全部非零 residue 上，以 H=p^r，用递减函数积分比较，H^{-1}Σ(C+log(H/min(a,H−a)))^j≤2∫_0^{1/2}(C+log(1/x))^j dx。限制到 units 增加至多3/2。j=2,4 均有绝对界。
Y_1=X_1−m_1,Y_r=X_r−X_{r−1}/p 为 martingale differences，四阶矩一致有界。L_p−E L_p=Σ b_rY_r，b_r=Σ_{s=r}^n(−1)^{s+1}p^{−(s−r)}，2/3≤|b_r|≤1。正交性给 Var(L_p)≪n。反向：r≥2 条件分布是 g((x+j)/p)，g(t)=log(2sinπt)，x∈(0,1),0≤j<p。p≥48 时，[1/24,1/12] 与 [1/4,3/4] 各至少 p/48、p/3 个点，g 值有固定正间隔，条件方差≥绝对正数。有限其余奇 p，条件方差连续、严格正（g 同值最多两点），两端趋无穷，故其最小值亦统一正。于是 Var(L_p)≫n−1≥n/2。
不同 p 的 Galois 参数因 CRT 独立；连接这些 martingale filtration，令 T=∏D_p,Z=log|T|−μ。全部 N 个 differences 的四阶矩≤A，一致 Var Z≍N。若 S_j 为其部分和，四次展开、条件期望和 Hölder 给 E S_j^4≤E S_{j−1}^4+6√(A E S_{j−1}^4)+4 A^{3/4}(E S_{j−1}^4)^{1/4}+A。取 B_0≥A 足够大使 6√(AB_0)+4 A^{3/4} B_0^{1/4}+A≤B_0，由归纳 E S_j^4≤B_0 j²。于是 E|Z|≥(E Z²)^{3/2}/(E Z⁴)^{1/2}≫√N。T 非零代数整数，μ≥0，h(T)=E(log|T|)^+≥E Z^+=E|Z|/2，且 h(T)≤μ+√Var Z。故第一式，h(T^{-1})=h(T)。原 CRT 序列还可任意要求 p_i≥2^{i+2}，使 μ 在全部有限子集和深度上一致有界。
原R1证明各 e_q=u_q+u_q^{-1}，至多一个 u=1，其余奇阶非1根对应 e 为代数单位（Φ_H(−1)=1）。于是 h(e^{-1})=h(e)≤log2；V=2/∏e 的 h≤k log2，h(J)=h(V/T) 双向三角不等式给第三式。且 E log^+|T^{-1}|≤E|Z|≪√N（μ≥0），所以 E log^+|J|≤C√N+k log2。
真实原 s(a/M) 统一 O_E(1+log M)：连分数把 {∞,a/M} 分成 O(1+log M) 条 unimodular edges，因每两步分母至少翻倍；边为 SL_2(Z) 变换的 {∞,0}，Γ_0(N_E) 有限指数，归一积分只取有限个值。真实 A_B 的每个 principal-unit 指数纤维恰 P 个 a，系数 |a_j|≤C_0 P(1+log M)。全角色 Parseval 给 E_all|A_B|²=Σ|a_j|²≤(∏p^{n_p})C_0²P²(1+log M)^2。本原 tuple 比例 ∏(1−1/p)，恰为 K 的 Galois 参数，故 E_prim|A_B|²≤C_0²MP(1+log M)^2。Jensen 给 E log^+|A_B|≤(log M+log P)/2+log(1+log M)+O_E(1)。原 R1 的 C G_B 整性付全部非 Archimedean 贡献 ≤log C。G_B=±J A_B，合并得第二式。
## 缺口
这是动分圆域中的归一高度，未得到指定有理二次分子上界。向 Q 取 norm/trace 或 coefficient 时须付实际维数或另证抵消；不能拿此式与 m^t 直接比较。不同原轴仍非同一有理数。G1/G2 均开放，暂不登记新 R（同行先权未核齐）。后续直接支付原有理分子或完整进程 C_q 非零，不重复核范数。
## 接续状态
两库原生 clone 及重试 DNS 失败，无 actual pull；接口读到两根 README、题面、前轮 R1、93e06dda 核心文件部分，私库 R88 取件遇403。未完成 QUEUE、全部必要来源与同前缀最近 issue/先权协调。现规则要求6.3-astra、git/GraphQL；无指定子代理及 GraphQL，独立审计未执行。文献增量检索 arXiv 2609.08431、2611.38422、2204.09608 及 openai/math 2026-12-04目录；摘要范围与旧核查一致，前两 HTML 未能打开，其他原文和 Hexagon/Zenodo/作者GitHub 增量未齐，无新外部黑盒。未改题面/QUEUE/他会文件。