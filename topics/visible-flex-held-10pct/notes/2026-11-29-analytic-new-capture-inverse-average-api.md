# 新实际 capture 的完整逆角平均参数化接口

**可信度：沿已证明公式的独立来源/完整列接口准备；源码 compile 和 describe 实际返回，尚未消费新的参数向量。** 本条不改已执行的 M40 源和数字，不重新计算 576 点、25 个端点、24 个局部界或理想核。已付数值仍仅属于 f953 初始的完整物理系数。

## 1. 哪些可以复用，哪些必须重新支付

`parameterized_actual_material_inverse_average.py` 以一个新的真实原对象 capture 为输入，物理列数由其全部系数长度 M 决定，代码不固定在 40 列。完整实际 source、context、物理参数、字面 S/b/k/λ、blend、十二节点和权逐项绑定。允许域为原三重 r4 源、blend=1、GL12/24/64、S>0、b>0、S+b<π/3，且 A=Σ|(1−9j²)a_j|<1。此 A 是本区间证明的充分域；若不满足，入口拒绝使用这条证明，不声称原 BVP 数学失败或增加其接受门。

唯一直接搬用的数值证书是已付独立二进制规则 `7f7216d7…` 的六矩缺陷及绝对核。新对象全部十二 gx/gw 字面 bytes 必须与该规则逐位同，准确归一化节点/权也逐项同；否则不能沿用本证书。材料系数、实际执行角色及物理列绝不来自旧规则报告。

新系数的端点、完整局部范围及所有新规则点必须由该输入实际计算。每一项数学数据带完整 definition SHA，其中包含全部物理系数 C 字节、全物理设置、原数学源与规则字节。不同 p/设置/规则之间的旧数值行不能被静默接到新问题。对完全相同定义字节的已证数据，数学上可显式复用，但实际 producer/报告 SHA 和执行来源仍需另保；本 API 不自动扫描旧报告。

## 2. 精确调用接口

入口类是 `ActualInverseAverageProblem(new_actual_capture, paid_binary_reference)`。它载入实际小捕获和已付规则，不构造原 core、不调用任何原数值方法。各方法的完整契约如下。

| 方法 | 付清的内容与要求 |
|---|---|
| `endpoint(i)`，i=0..24 | 用该新系数的完整残差包围真参考端点，生成几何及全部 M 物理列的 0..6 阶数据 |
| `local_panel(i,left,right)` | 检查相邻端点/definition；复用已证有符号曲率、Bell、Leibniz 和 Bernstein 表达式，对本输入付完整连续局部界 |
| `reference_point(p,i,panels=48)` | 用全部实际二进制规则点，计算该新输入的 v、全部 v_a 及 g=v W′/b 各列 |
| `rule_panel(p,range,twelve,panels=48)` | 保十二节点全覆盖、所有列、准确权和与全部六矩/Peano 项；支持原 24 分片的整数精化 |
| `omega_reference(endpoint,prefix,panels=48)` | 必须是无缝单覆的完整前缀；以原 R95 逆角平均身份给所有列的真 Ω |
| `compare_original_tables(new_tables,all25)` | 核同新完整参数/rule/setting，读取真正原数组，支付 literal-grid collar 并直接包围全部 Ω、β 后验 |

各范围都在原过渡多项式的单一闭分支内，接头端取内侧高阶导数。W′全延拓只有 C3，不产生跨接头 D6 有限测度的新主张。每一新实际运行须外部持久保存完整 source/input binding、每个区间行及真实终态；本准备不冒已经存在新实际输入。

## 3. 与已证明公式的关系

对任意有限 M，同 [25/24 局部合同](2026-11-29-analytic-local-inverse-average-panel-contract.md) 的 D_u 有符号递推、完整 Bell/Leibniz 式均逐列成立，改 M 不改其中任何微分身份。类直接调用冻结的相应函数，不复制一个近似导数实现。`rule_panel` 对每个新宽度 h 重新计算六矩项，只有纯第六阶合计在二分时缩为 1/64。

`omega_reference` 与 `compare_original_tables` 使用 [已付 48 分片后验](2026-11-29-analytic-M40-inverse-average-48-original-tables.md) 的同一准确边界项、偏移 collar 和真 π 分母。唯一为一般固定正 k 写全的几何一阶界是

$$
F_0=\max\{|k-1/\rho_-|,|k-1/\rho_+|\},\qquad
F_j=\frac{|1-m_j^2|}{\rho_-^2}+\frac{B_1|1-m_j^2|}{m_j\rho_-^3}.
$$

因为 κ∈[1/ρ_+,1/ρ_-]，绝对值凸函数的最大值在端点，故不必对新输入额外假设 k≤1/ρ_+。原 M40 特例继续使用其已核较简形式，不回写旧源。blend=1 保 k 的全部物理导数为零；完整实际 `_kp` 也须逐列为零，否则这条接口不能消费。

## 4. 新表与接受角色

后验读取新 tables capture 的真实 producer 源、执行 context、对应实际 binary capture 和所有数组完整 C 字节。Ω、β、grid 维数为 25×(M+1)、M+1、25；物理系数与 gx/gw 再逐字节核对。即使两次原程序执行产生同一参数，也同时保留两个实例的来源，不把新捕获重标签为旧对象。

本 API 不推断“初始”就是“accepted”。最终 accepted 新 p 的误差消费必须来自真正该参数的自然捕获；若要将证书附到 accepted run，还要由实际调用者绑定该 run 的完整原参数/场身份。本准备没有构造一个最终 λ=1 capture。位置、中心、任意新 partial query 及有限位置与 supplied jets 导数一致性仍不由这些 Ω/β 表行自动推出。

## 5. 实际 source-only 范围

源 SHA `a1264558e08537db1a0b8c2a519bd32559a33e348f89643cbb24d8fc13d752e2`，23572 字节。工具 `5ad3f7` 内存 compile 真 exit 0；`510e56` 执行 `--describe` 真 exit 0（0.185976737 秒），只列 API/源身份。没有实际构造 `ActualInverseAverageProblem`，没有重新评价旧数学输入、产生新区间、构造原 core 或启动 BVP。后继有真新 capture 时即可按上列顺序调用，数字以其实际新回执为准。
