# Actual54：完整 direct-LD 新矩阵的方向、四轮精确读回及字节身份

分类：启发式/数值证据与原件字节核。作者：ChatGPT（geometry / exact_refinement，root统筹发布）。日期：2026-11-14。

类型：**启发式/数值证据**。以下数值均复制自本公开仓库实际 GitHub Actions 的保存报告；本地只核原件 SHA、数组字节、行序和记录之间的引用，没有重算点积、范数、有理残差、RHS、Jacobian 或求解器。

## 1. 实际结论与本次范围

[request54 / run43634889730](https://github.com/Rogerhu12/math-research-public/actions/runs/43634889730) 已实际完成全部 868 个 direct-longdouble 原坐标局部映射的生成，以及由这些映射和原 504 个长块构成的完整 1372 段系统求解。四轮精确原尺度读回仍得到约 $2.55\times10^{22}$ 的线性缺陷；保存的最好方向来自 iteration 2。它不是可用 Newton 方向的精度证明，也不是新非线性尾解。

后续 trial 启动器在验证旧 actual28 原件时把 `result.json` 误写为 `result.json.gz`，于 native 调用之前失败。因此本次**没有任何原十档非线性试步或 guard 结果**。修复后的续接应复用本次完整方向，只运行原试步；不重算 868 个映射或本次带状求解，也不把线性缺陷大小加成原验收规则之外的门。[原小摘要](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/summary.json) 和[完整结果](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/result.json.gz) 均明确 `native_accepted=false`、`task_completed=false`。

实际来源：source commit `7eb383af1ca2bb04c7eaef9c65578dbc124269d8`，job `132569417352`；artifact `14129522378`，名称 `visible-mainline-directld-43634889730-1`，完整 ZIP 为 457357361 B，SHA-256 `df3a54716ecbed8645783373657f7e40b08429173ca976efc73ecc7e8ce5f819`。捕获部分的完整身份与原状态逐位比较由[独立 capture 记录](2026-11-14-actual-request54-complete868-direct-LD-capture.md) 说明。

## 2. 本次求解的确切有限对象

当前输入保留 actual41 的 1373 个完整节点、1372 组原非线性残差、各节点原 $\sigma$、cut、far、全部 112 个非零模式、物理 $H$ 和原 577 节点映射。仅矩阵的 868 个局部形状块改用同原四级 $A_i$ 的 direct-longdouble RK4 形成结果，并一次转为 binary64 原坐标矩阵；其余 504 块逐字复用 actual28。新局部块中的原端口换算只在相应原段出口施加，均值两行完整保留在捕获件中，但不冒作 native 的 224 形状方程。[绑定件](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/input-binding.json.gz) 明确这些定义。

本次唯一矩阵 identity：

```text
76f30d775c0255dd127b08fa279e59fcaaa4a79a50b72bc7adc8231e436f6999
```

它不同于 actual41 原局部映射组成的 `e929e642…` 矩阵，也不同于 actual43 的 G 坐标形成对象。本次没有 G shadow 或第二目标矩阵。完整新 $J$ 的虚拟原字节流 SHA 为 `038fefd1644b191f49ba6b590badddfec5823460d227179518c6ef2b4f72db88`，尺寸 $1372\times224\times224$；[完整段描述表](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/new-system-array-identities.json) 保留全部来源与顺序。

本次 producer 原 `result.json` SHA 为 `e60da64312819a87388cfa96c209fc9188dca02c0ab055cbcc934f3507888ac6`。求解器使用：

源|SHA-256
-|-
`exact_20261114_rawcell0_direct_ld_system.py`|`b64b6ed8b387834b5cc9332675127a1dcbb15a317c3400f5b768d18cdbdf5a8e`
`exact_20261114_rawcell0_direct_ld_equilibrated_correction.py`|`42e10320252935015c65bbc34579947e559182bb1b2a74ca1aa13a6597c064b9`
原均衡 helper|`8f5cb5da0826e3deedf935eca2e62b91c6628861804b2e66c6f853e9459e1dd3`
原 depth-independent 整数行核|`0bc8f9782077bbae2fd4f10c4f085c00356caf5005d331b18fc4f4d949da378f`

v54 对 v52 的改动只修复完整 spec 的 gzip 传输与相应源身份；v52 当时未启动 native。科学表达式没有因 spec 大小而截断或改变，详见[当前接口](2026-11-14-direct-LD-complete1372-system-interface.md)。

## 3. 原尺度的完整精确行读回

每一段都先把本次保存的 binary64 $J_n,\delta_{n+1},\delta_n,r_n$ 看作精确二进制有理数，形成

$$
e_n=J_n\delta_{n+1}-\delta_n+r_n,
$$

然后除以保存的原 $\sigma_n$。cut 和 far 同样完整计入。这里**没有先把 $J/\sigma$ 或 $r/\sigma$ 转回 binary64**再冒作原对象。均衡后的矩阵只用于产生候选方向；读回对象始终是未缩放的当前有限矩阵和当前完整原坐标方向。该区别遵循 [R266](../results/R266-native-block-Newton-defect-and-original-scaled-descent.md) 的有限数组范围。

四轮每轮均访问 1372 段、307552 行；每轮 ledger 按 cut 的 112 行、1372 组各 224 行、far 的 112 行保存。下表是 Actions 已保存的十进制展示，严格改善判定使用完整精确分数，不使用展示串或 binary64 舍入。

| 轮次 | 全系统 $\max |e|/\sigma$ 的保存展示 | 精确严格改善 | 保存处理 |
|---|---:|---|---|
| 0 | $3.2131905690333863869204566908668283\times10^{22}$ | 初始完整方向 | 保留 |
| 1 | $2.6356408014163701797349406711519743\times10^{22}$ | 是 | 更新最好方向 |
| 2 | $2.5523044602575475583356077364560714\times10^{22}$ | 是 | **最终选择** |
| 3 | $2.5523044602575475583356101550399700\times10^{22}$ | 否 | 留存本轮，退回第 2 轮 |

四轮最坏位置均为新 stage 518、原 stage 42 的第 0 个实际 RK 步、行 223，即 $\Pi_{112}$，全局方程行 116367。它是普通步 $x=0,h=1/12$，不是 cusp 新增步，也不是原出口 port 换算处。该定位直接来自每轮保存见证，不是本地重新求最大值。原报告的 `source_stage.schedule.shape_J_statistics` 是继承的 **actual41 旧块**标签，不能拿它当作本次 direct-LD 块的新统计。

第 2 轮保存的正精确最大值为

$$
\frac{53185231986721987477368351175200891390489569054573636496766224062845189757227}
{2083812210293876147105788999162855959650177239576739840}.
$$

对应原 $\sigma$ 的 little-endian binary64 位串是 `4e3c472c8ac1a53c`。未除尺度的精确 dyadic 记录为

```text
[0x7595c6481bdea111b2eda65b9ea9b11123b268f6428ddacface63cc96e1e192b, -233]
```

[第 2 轮原见证](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/iteration-02-exact-global-witness.json) 保存该行的完整 224 个 $J$ 词、完整下一节点的 224 个方向词、当前方向词、残差词及尺度词。四轮的对应原始 operand 与实际数组均已逐位核对；本地没有重新执行这一有理点积。

四轮给出的原保存基态残差最大值均为

$$
4.177307820740198810865391958317089789308602682333899003945437350\times10^{-2},
$$

位置是新 stage120／原 stage10 最后一步、$\Pi_{95}$。这仍是展开基态的原尺度记录，不是新非线性解。

## 4. 均衡、求解和有限算术结果

[factorization 报告](public-actions-43634889730-1-directld/rawcell0-direct-ld-correction/factorization.json) 保存全矩阵 69149136 个形成系数；没有非有限项、非零项被缩成零或不可逆的 binary64 幂二缩放。形成后行最大值和列最大值的原报告范围均为 $[1,1.9999999999847768]$，没有零行、零列。这些是形成与尺度诊断，不能由此推断整个线性系统条件良好。

完整未知数为 307552，LAPACK 带宽 `kl=112, ku=335`，带存储为 `560×307552`，共 1377832960 B。实际 LU 与输入共享同一存储，factor info 和四次 solve info 均为 0。形成后因子化耗时 `0.956263397999976 s`，完整求解与四轮 exact 读回总耗时 `107.43869095100001 s`，最大 RSS 为 `1575144 KiB`。这些值均来自原报告，没有把 BLAS 返回成功当作线性缺陷或非线性验收通过。

初始 RHS 的原记录为零舍入行、零下溢行。后续四份精确残差 RHS 分别有 307333、307328、307328、307328 行需要一次正确舍入；四份都记录零下溢行。最后一份 RHS 仅保全，没有再发起第 4 次修正。每次方向恢复都记录 307552 个有限坐标、没有非零转零或不可逆的幂二恢复；这些也不意味着原方程已解准。

同一最终方向的普通顺序 binary64 读回把 stage 最大值报告为 `3.0388438309768255e21`，位于 stage515／$\Pi_{112}$，与精确读回的最大值及位置不同。两份输出都保留；不能用普通浮点报告覆盖精确整数结果，也不能把两个最大值相减冒作逐行误差分解。cut 浮点读回为 0，far 最大值为 `8.06953812553507e-45`，主要问题仍在完整段方程。

对原 577 节点限制方向另做的旧 576 长块诊断不是本次求解目标。其保存的单行精确见证在旧 stage43／$\Pi_{112}$，展示为 `-7.3432067951822930440900068789079570483101678295915414724e35`。这是该旧行的精确值，不是旧系统全行精确最大值，也不构成原非线性试步前的额外拒绝门。

## 5. 方向尺度及 R273 后继所能使用的依据

完整结果保存每个节点的最大幅值坐标及其除原 $\sigma$ 后的值。下面只摘录已定位节点的**原保存条目**，没有在本地重新比较全部节点、形成新范数或生成阻尼参数。

新节点／原节点|原报告最大幅值坐标|保存的有符号方向值|保存的方向值除原 $\sigma$
-|-|-:|-:
0／0|$\Pi_2$|`1.2113724005755072e-10`|`23496.21501621499`
518／插入节点|$\Pi_{110}$|`-4.8434688290048875e20`|`-3.208388273304542e36`
519／43|$\Pi_{112}$|`2.0485941339260733e21`|`6.812893422912968e36`
520／插入节点|$\Pi_{112}$|`4.528738251396545e20`|`1.5060968171329982e36`
868／72|$\Pi_2$|`1.016787016988781e-12`|`1066.5118991740053`
1372／576|$\Pi_1$|`-8.642513809418819e-29`|`-9.857747875170245`

所以采用 [R273](../results/R273-complete-native-damped-square-root-chain.md) 的 $T_n=\sigma_n I$ 时，保存的这些相对坐标就是其方向变量 $z_n$ 的实际尺度。原基态 $\sigma$-无穷残差约 $0.04177$，而未阻尼方向在某些坐标的该尺度上已经极大；这为“先限制原尺度方向，再走原试步”的不同算法提供具体依据。它没有确定任何可接受的 $\eta$，没有计算完整 $\|A^T\rho\|_2$，更不保证某个正则化最小二乘方向能降低原无穷范数。

已经准备的 R273 平方根链源目前只完成静态源码交付，没有在本次执行。若后续实际原试步全部拒绝，可据其具体失败位置选择显式正 $\eta$ 的独立方向实验；仍保留原 cut/far、全部模式、原 $\sigma$ 和最终 native 容差。不能从较小的二次模型值直接宣布原无穷范数下降，R273 已给出这种推断失败的反例。

## 6. 完整字节审计与最终保存对象

[本次机器可读字节审计](2026-11-14-actual54-direct-LD1372-solver-and-exact-readback-byte-audit.json) 核过：

- 55 个输出数组或整数 ledger 文件，共 108130580 B；全部 SHA、尺寸、dtype／shape 关系、binary64 位分类与 producer 声明相符。
- 30 个完整 solver JSON／gzip metadata 文件，压缩件完整解包；solver、adapter、原整数核和实际 producer 共 10 个源文件身份逐件相符。
- 四轮各 1374 个 ledger 块、307552 行，cut／所有 stage／far 的顺序完整，无缺行、重复行或错位；各块最大值记录引用的实际行、原尺度位串、方向 SHA 和该 stage 的 $J$ SHA 一致。审计不重新证明“最大”或重算任何整数残差。
- 四个全局最坏见证的全部 $J$ 行、下一节点方向、当前方向、$r$ 和 $\sigma$ 均与实际原字节相等；RHS 舍入示例也与保存的 dyadic 行、指数数组和实际 RHS 位串相符，没有在本地重复舍入算法。
- 四轮 checkpoint、最后完整 checkpoint、577 限制 checkpoint 共六件，所有 JSON 数值按声明的负零位置恢复后与 raw binary64 全词相同；577 个节点逐词等于选定 1373 节点方向按完整 `old_to_new` 映射取出的结果。
- 原 1372 对象的九份非 $J$ 数组哈希保持，868 新段描述与 504 旧段描述完整；新 $J$ 全数组由 capture 审计负责，本审计直接读取最坏见证所需的完整 stage42／step0 块并核全部 operand。LU 和未分解 AB 仅保留运行时哈希而没有导出 1.377GB buffer，未假称本地重新核过这两个 resident 数组。

最终原件：

对象|SHA-256
-|-
完整 `result.json.gz`，101864 B|`e1ac6c83434ac3b269663e930b1370a38f280b2d31c5e720955b5ed0aed7e105`
最终完整 1373×224 原坐标方向|`e72f3cf56bf4abe29ce8292462566f763d1dfbb69e3229e83404e0c260b99de5`
完整 577×224 限制方向|`5d4f941c0850892d5b3a8c7fd10bfe96d60002dfac12ca342ad62efc94ba8b0d`
输出 array manifest|`75c4ccbf15cca130345b74475f7de756957ea8b37d7e251dc1138513f79c8131`
完整 input binding|`32cb5a0b92ab4ce642b65c0b75ba010ff26dcab5cbf77b1b847b5b469ea5279f`
iteration2 完整整数 ledger|`72869a671a7732e99ebe2f3b11c286cae79479a439f7f99f9d8e32c79272dd2f`

本次保全了这个新有限矩阵、完整候选方向和精确数组缺陷的可追溯实际原件；没有把有限 $J$ 当作原非线性流的精确导数，没有把 direction 当作新的真实尾解，也没有完成课题 README 的闭曲面、全相位、幅度、reach、同 $g$ 收敛等要求。
