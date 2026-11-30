# 原首共振行在 Γ∩im Cartier 上的固定检验方法

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126。**计算计划；尚无运行结果。** 本次只问 R1425 已证非零的首共振行在同一 Γ∩im Q 上是否仍非零。固定 p=59,71,83；不是旧 R1233 成对轨道、原 CM jets、cross-Gram 或完整窗口的重跑。数学代码仅在本公开仓库 Actions 执行。

## 1. 两个原泛函

置 p=6k−1=12g−1，m=3k−1，Q 为原首一 Hasse 多项式。对 r=2,…,k，取 R1425 的负输入 U_r=b²(1−b³)^(k−r)，并由该文 (1425.2) 形成唯一 Γ 图 T_r=P_r(B)+b²R_r(B)，B=b³。使用同一 A₁=−Q(0)、G=(1−X)^(1/3)Q(X)/Q(0)，X=1−B；无需另求一个 Gauss 解或填补共振项。

原新行由 R1425.7 精确读取：
$$
f(T_r)=A_1^{-2}[X^{2k}](1-X)^{-2/3}G^{-3}(T_r-c_r A).
$$
脚本另按 R1229/R1233 的原实际线性 Cartier 两块读取 ((Q−1)T_r)(1)，两路必须逐项相等。这里构造同一原算子仅为核新行，未执行旧的 Gram、成对轨道或 whole-MW 秩探针。

原 im Q 的唯一正向余核来自 R1244：
$$
W(B)=-\frac13\int_0^{1-B}t^{2k}Q(t)^2dt,\qquad
h(P)=m\left(\frac{W(0)P(0)}{Q(0)}
+[B^{k-2}]\operatorname{rem}_Q
\frac{W(B)^pP(B)}{B(1-B)}\right).
$$
该多项式公式直接是 R1244.17 的全部 SS 留数。b=0 单独保留；每个非零 B 根的三条 b 分支抵消 A′=3BQ′ 中的 3；首一 Q 的 Lagrange 留数是余式的 B^(deg Q−1) 系数。W(B)^p 在 Fp[B]/Q 中取真实幂，不能换成 W(B)；这保留完整 B→B^p，而未假设所有标记在 Fp。该有限代数中 B(1−B) 可逆；脚本验证其逆和 X^(p²)=X、Q′ 可逆。

负向 Cartier 块单射且余核恰 h 已在 R1244 证明。故同一 Γ 图上的 im Q 条件准确为 h(P_r) 的线性组合等于零，不是原全空间或任意 C 的条件。

## 2. 接受所有实际结果

脚本只计算行向量 (f(T_r)) 和 (h(P_r))。若后者为零，则任一 f 非零列是交上的 witness；否则寻找两列的非零 2×2 行列式。所得组合严格在 Γ∩im Q，且输出真实 f 值。若所有行列式为零，记录 f=c h 及 c；不把这个可能的结果当运行失败。

完整数组只在临时内存形成，其 canonical JSON SHA-256 打印在 Actions stdout。脚本不写数据文件、不产 artifact、不给 Release 存档。输出只留三个有限结果、必要 witness/比例及总 digest。固定 110 秒，外 wrapper 120 秒，无扩窗。

## 3. 来源及边界

- R1425 原完整 Γ、有限 Lagrange 行及所有尺度。
- R1244 原全部 SS/Frobenius 余核与 Cartier 像。
- R1229/R1233 原 C∘sigma_coeff 两块；只用于上述新行的独立精确读法。
- 脚本：scripts/original_critical_gamma_cartier_image_probe.py。
- 复用现成 .github/workflows/serre-current-exact-research.yml，只更新本课题的 current-exact-research-request.json；不改共享 workflow。

运行成功只能给上述三个 p 的有限证据。它不证明一般 p 的非零、实际 whole-MW 可达、I/pI 的指定商类，或共同根处低 digits 的非零。若 f 只测 CM 余核，继续换原输入或求更高真行；不据此结束课题。
