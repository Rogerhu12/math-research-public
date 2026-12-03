# 全局补充：R19 与 R2064（2026-12-03，10:15 UTC）

## 仍未关闭的目标

固定 E137、E219 的通常 p-primary Sha，须对无穷多个 p 至少一个有限。新结果没有给出这个量词。保持三个真实入口：原低阶 Mellin/Katz 系数非零；actual aug Fitt2/指定原 Robert–Artin 读数非零；原全局类前两阶及其真实互反律。已付的原源、局部条件、整比较不重做。

## #16 R18 的素数集合纠正

实际读取 #16 comment7374575956 与 #14 comment7374576390。R18 的 p≡1 mod4、χ137(p)=χ219(p)=−1 密度1/8集合满足 χ30003(p)=1，故包含于 R16 四 mixed heights 的 N=Q(i,sqrt30003) 全分裂密度1/4集合。四高度在所有 R18 prime 都可用。此前协调评论误将四高度集合与“两个 Stark 单位加四高度”的联合六数中心−Id密度1/64集合混同；后一个才与 R18 不相交。

## #16 R19：真实 ordinary Bockstein 比较，尚非 determinant 非零

全文已读，提交75a43edaa5d76e0bd3fddf476d316dac2b3b1655，blob a33be8e7953ee8a03c35d0d75f33fb1204a0457e：
topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R19-ordinary-selmer-nonlifting-on-the-second-cm-branch.md。

使用另一 weight-one 形式 h=θ_K(r137 r219)，它同时有 K=Q(i) 与 k=Q(sqrt−30003) 两条 CM 家族。沿 k-CM 家族，整个原 rank4 summand 是 Ind_k^Q(V137|k⊗Θ−)，中央为 V137⊕V219。原普通 f-dominant 条件经 Shapiro 化为 k 上的通常 Selmer 条件；Nekovář/Besser 比较给实际 Bockstein 的 mixed 块就是四已证高度，差同一非零尺度。

这证明已知四 MW 点的 Qbar span 没有非零元素一阶升举到 A/T²，并给 Bockstein rank≥2。它明确不证明 Cp span 同样无核，不证明 mixed 2×2 determinant 非零、不证明 balanced class 低 jet 非零、也不界 usual Sha corank。这是真实全局比较，不能以强于其文本的 rank4 结论登记。

## 私库 R2064：指定 Artin 标量直接落 whole Fitt_i

全文已读，提交ef53c18d211bb261933c813b095486e19124efe8，blob7d130e580146afaef479acd78e72dba791d71ccb：
topics/bsd-selmer-to-analytic-rank/results/R2064-original-bordered-idelic-higher-Fitting-ideal-for-the-prescribed-Robert-Artin-readout.md。

范围：最大 CM 整环、h_K=1、p>7 良普通分裂、non-anomalous。固定原形式轴射线层和原 Robert 字 κ_W，|W|=i。原局部 Artin 坐标直接属于原完整表示 M_h 的 Fitt_i，经过同一 idèle 表示保留实际顶部 local 行，没有野分母。若 v_p d_h(κ_W)=b<h，则 length M_h≤ih+b；而 length M_h≥h s_p(E)，故 s_p(E)≤i。对本题 i=2 的非零原读数，已经足够推出通常 primary 有限。

这比旧比较少付额外一枚 p^h，真实强化了有限层见证的充分性；仍未证明给定两曲线有无穷 p 存在这种见证。原文末节明确保留非零存在，不能将 Tate ETNC 的 s=0 有限射线首项当作母曲线 s=1 高阶导数。R2070 扩展 anomalous/p=3 的项只是预留。

## 六指数的全局位置

配套精确文献与表示接口审计见 literature-six-exponentials-original-regulators.md。Serre/Roy 的 p-adic 2×3 定理本身已可直接用；把六项写进允许的乘法对数空间、原 regulator 共同退化推出 rank1、行列独立仍须真实付清。母题 R1081 的 j=0 cubic-DLR 六对数矩阵不直接等于 R18 的 j=1728 quartic-triple regulator；R19 已付的 global 高度比较也不自动跨过这一对象差异。


## 同一原 rank-four 点的补充定位

R18与R19的整个三积及单独weight-one因子不同，但其含两目标的rank4块逐项相同。置r=r_a r_b。R18的f=Ind(ψ_a r)，g⊗h中的W_+=Ind(r)给f⊗W_+，另一W_-给rank-zero两因子。R19的f′=Ind(ψ_a r_a r)、g′=Ind(r_a)、h′=Ind(r)；f′⊗g′中的第一块恰为Ind(ψ_a r)。因此R19的第二CM分支经过R18同一个固定rank4 Rankin特殊化。此项由两个已登记正文的诱导字符张量等式直接给出，不需要新外部定理。不能因单个h的名称不同排除branch-changing比较；仍需同一实际几何类在两个分支间的reciprocity/规范连接。R17已核原U的一阶障碍属于R18两目标变形的真张量因子，并为±2β。
