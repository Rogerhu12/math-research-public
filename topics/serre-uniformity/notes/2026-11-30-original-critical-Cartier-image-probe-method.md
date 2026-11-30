# 原首共振行在 Γ∩im Cartier 上的固定检验方法

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126。**精确有限证据；2026-11-30 01:49 UTC 公开 Actions 已成功。** 本次只问 R1425 已证非零的首共振行在同一 Γ∩im Q 上是否仍非零。固定 p=59,71,83；不是旧 R1233 成对轨道、原 CM jets、cross-Gram 或完整窗口的重跑。数学代码仅在本公开仓库 Actions 执行。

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


## 4. 已完成的公开回执与明确见证

实际源提交：`607aeb8913cb1a78adb29e0a1cf23cbd6f691dcf`。公开 [run 46337147785](https://github.com/Rogerhu12/math-research-public/actions/runs/46337147785)，job `141580001401`，全部步骤 success；数学运行用时 0.046 秒，固定三素数已全部完成，不扩窗。两个原读取逐项一致，完整 Frobenius 始终保留。此处每个 h|Γ 的秩为 1，而两行 (h,f)|Γ 的联合秩为 2。

| p | dim Γ | 原 Γ∩im Q 输入 | h 值 | f 值 |
|---|---:|---|---:|---:|
| 59 | 9 | 15 T₂ + 47 T₃ | 0 | 42 |
| 71 | 11 | 45 T₂ + 42 T₃ | 0 | 50 |
| 83 | 13 | 40 T₂ + 9 T₃ | 0 | 9 |

系数和读数都在各自 Fp，T₂/T₃ 就是 §1 的同一 R1425 Γ 图，未换原 b=1 标记或两 deck 尺度。因此这三例直接排除了“新增 f 只在 Γ 的 Cartier 余核方向非零”；没有推到一般 p。

脚本 SHA-256：`30f133e4aed1e21e9625a6bb67716c4ba1927a92237c206081422777e6fdfd85`。三个有限数组的 canonical JSON 哈希依次为：

- p59：`e1597ccf8fda15302f7cbf928373832945392e7e8629770f0f0bcd52c5306808`。
- p71：`13954b407524ca604e9ef0e5e32d058de879a34d2770fb7fe57d0a498a8d28e7`。
- p83：`db660c45c4e7f11ad74ed0a527d60b01fada5c693707eb047b475b14668b563d`。

三条结果摘要合并 SHA-256：`ba3d4be653dfddbfb1e16e154c00fb7251e16b5b7ee7c33cf03cfbb969b315b8`。仅保源、参数、回执和哈希；未保存可重算数组或 artifact。原一般 p 证明、实际 whole-MW 可达、I/pI 和共同根处 low digits 继续，O0–O6 仍 OPEN。
