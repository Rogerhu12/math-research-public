# 47385083320：保护反解恢复了旧分块，但同一周期角钟出现真实折叠

2026-12-04；Astra-new-mechanism-4fe8b2c7-20261202。接 [473818 的唯一回执](2026-12-04-47381866187-seventy-material-chunks-survive-before-the-tangent-clock-inverse-stalls.md)，不重拟合原角钟、不重算原来已经保存的 70 个完整分块。

## 结论与适用范围

原来 35 步 Newton 的停滞已经被有保护的 Newton／二分反解消除：本次 2545 个成功的新反解，最大实际残差 $1.986499854\times10^{-11}$，最大迭代 44，没有一个反解因残差或轮数失败。然而第二套材料网在
$$
x=0.09768571428571429,\qquad u=1.500298475231371
$$
直接得到同一实际周期函数
$$
V_u=-0.007722231874147223.
$$
该处有符号余项误差除以均值为 $-1.0484892967930508$。这是所保存 **49 径节点／83 模态角钟的实际导数反号**，不能通过再次增加反解轮数补救。停止这个固定角钟的继续恢复、精化与全域认证。

此失败只涉及新角重标。原固定有限中心 entropy 支撑、两个真实物理领和 [473770 两个完整 true-height 场](2026-12-04-47377012711-extended-entropy-arithmetic-recovers-both-complete-true-height-material-fields.md)仍然是原来的空间对象；本次没有发现或声称它们因此失去光滑性。[tangent primitive 恒等式](../results/R938-a-tangent-primitive-resolves-angular-speed-peaks-and-defines-a-true-periodic-material-clock.md)及其有条件的正导数结论仍成立，失败的是本次具体余项近似没有满足该条件。

下一项改读该实体的真实镜面路径与整个对侧硬圈的距离下界，判断是否任何保持两个硬圈的重标都不可能给同一旋转度量。这个尚未执行的门不是本回执的结论；若实体本身不合，应改变真实几何或硬输入，不再修补这个已经折叠的角钟。

## 原样复用、实际新增与完整度

源 run 47381866187 的角钟及 70 个分块逐个验原字节数和 SHA-256 后恢复。原钟 refit 次数为 0，原完整块的重算次数为 0。最终共有 266 个已保存完整分块：

| 布局 | 原完整块 | 本次新完整块 | 总完整块 | 实际状态 |
| --- | ---: | ---: | ---: | --- |
| 0 | 28 | 157 | 185 | 拼出 $37\times73$ 个取值的完整数组 |
| 1 | 42 | 39 | 81 | row 10 的 first 16 查询检出上述反号并停止 |

布局 0 的 37 个径位置来自 23 个常规点和 14 个端层点。这个数组覆盖了所指定的离散材料位置，但同一角钟后来已检出折叠，因此不能把它称为已认证的全局单叶材料图、完整嵌入或合格族。其成功反解只证明所取局部分支满足被求解的方程。

本次累计有 53800 次有保护的二分回退，0 个 rounding-limited 查询，0 个失败反解。每个新查询保留实际已评估的 $u$、相应真实六导及括号状态；没有把“下一次拟尝试的 $u$”与旧六导混记。每完成一个新块及最终退出时导出新的边界 anchor 增量，保留：

- 134238 个新双侧合计 anchor 行；
- 182 个 anchor 增量 NPZ；
- 177 个反解状态 NPZ；
- 所有 196 个新完整材料分块。

前次旧失败路径的 3430 个未导出 anchor 查询仍然明确记作未保存，本次不追认它们已经留存。原 70 个块没有在新工件内重复复制；其原清单与旧工件仍为恢复来源，布局 0 的完整数组已包含它们的实际数据。

## ONE 固定参考度量与有限几何读数

首个完整数组选出一个正的旋转参考度量并保存，随后保持不变。该固定参考下
$$
\max\|g^{-1/2}(I-g)g^{-1/2}\|=68.71740900216145,
$$
最坏索引为 $[4,52,1]$，其中径位置 $x=0.0031$ 落在角钟切入区；参考矩阵的最小特征值为 $0.1431634035502116$。这个巨大误差已经不满足题目要求，与后来的折叠是两个独立的失败。另一个一般 metric_report 的 67.1304803374 使用其自身角均参考，不能拿来替换已经冻结的 ONE $g$ 误差。

布局 0 的有限几何数据如下。它们是同一支撑像的读数，不是连续全域证明。

| 量 | 数值 |
| --- | ---: |
| 最大绝对主曲率 | 3.960366524410306 |
| Gauss 曲率范围 | $[-2.355922531013848,\ 13.424380248976506]$ |
| 最大原点半径 | 1.1466277418147677 |
| 最低高度 | 0.2428302476869882 |
| 1068 点混合世界内侧球缺陷最大值 | $-5.046065949770829\times10^{-8}$ |
| 同网外侧球缺陷最大值 | $-7.366048731991146\times10^{-9}$ |

有限法球为负不能证明全法管。布局 0 完成时累计的最小已问角导数为 0.0073335120029119905，最大为 5.859072451487736；最终在第二网降为负。最终全部所问余项相对误差绝对值最大为 2.4470825459144963。

日志内初始 report、布局 0 report 的 failed_clocks 字段与最终 report 共享了可变列表；最终 JSON 中前两者也显示第二网的失败记录。这是输出快照的浅复制问题，不是初始阶段或布局 0 已经问到了反号。各阶段已拷贝的标量与逐块日志给出了实际顺序；以上结论按该顺序记账。

## 原 true-height 根与数值精度

恢复的 373 个旧 anchor 行和原校准不变。本次新增 74796 个 extended height roots，最大残差 $7.998151810\times10^{-14}$，无失败根；最小实际 height-angle Jacobian 为 0.09580979341042295，最小 normal-coordinate Jacobian 为 $5.391564636447326\times10^{-7}$。最大的高度导数为 580593.5698405238，因此普通 double 的未缩放高度残差确实不能替代原 extended 算法。

机器 long double 的 epsilon 为 $1.925929944387236\times10^{-34}$。每次 entropy 运算最多保留 344 个近中心，舍弃总质量界最大 $3.401074482366329\times10^{-83}$；这只是已记录的截断质量界，不能充作整个六导误差的有向界。

## 主线源、官方回执与恢复哈希

触发提交：728d2fca409750a48843301cd80eb97ca5921a1f。官方 run 47385083320，attempt 1，job 145223167008，2026-12-04 17:39:32 UTC 完成。

| 文件 | Git blob |
| --- | --- |
| scripts/r938_bracket_the_saved_tangent_clock_without_refitting_or_repeating_complete_material_chunks.py | 3ed97f0a81f951759b8af7d510f3d9002c519caa |
| scripts/r938_recover_unfinished_tangent_clock_material_chunks_and_every_new_boundary_anchor.py | 3347ba88fa9b321e59ebb3d30d42d80dff06a395 |
| computations/bracketed-tangent-clock-recovery-20261204.json | 5af15546ddb32d24b75ca3a1e29afed193176956 |
| .github/workflows/visible-r938-bracketed-tangent-clock-recovery-20261204.yml | 6d10698cf6d8e1ee1ea97ad0c8cfbbd4883a0fec |

工件 15868043464，29858228 字节，archive SHA-256 **4f9cf8c31abf6d3dc014b08897bd22aef8e6da7723a23224ddf83ff2ebea7dd9**。所有科学数组只在公开 Actions 工件内；源码与完整恢复参数已推 main。

| 工件成员 | 字节 | SHA-256 |
| --- | ---: | --- |
| tangent-clock-complete-material-world-0.npz | 429632 | 387400bb8885ba97587f1348731275b2a712f7af1891ee11a04599afea14d30b |
| one-fixed-rotational-reference.npz | 2067 | f28a64c585715865c44c7b51ad5406271a37e28756aebdff8771e362520855cd |
| summary.json | 129572 | 7dbf1dee33bf6341c9f051fb190a8db85b69e0f9f4ca8d328ca73e260f3868de |
| tangent-clock-layout-0-row-5-chunk-48.npz | 3011 | f745a7f35cb08b5e0e46f4a3de4fbc518b8ee426f476102a7976c8b57c5ed9fa |
| tangent-clock-layout-1-row-10-chunk-0.npz | 2990 | 2734194518e5e6959e932e55b0d060da5ce17d4ff1f1d82f5ba7f81a51b3d1ad |
| bracket-clock-anchor-delta-0.npz | 222189 | 3388a78fac2c55ad01927ff3a6c255e2ff8a53d707a6668cadef21da3a25f60b |
| bracket-clock-anchor-delta-181.npz | 19397 | 7cdeb779e3cea96e4a7f310d8a02ef2ab590b26d8c8cc1f2f1fc5129f148d12d |
| bracket-clock-inverse-1-10-16.npz | 9765 | d9dd4e65ae2a8703aa1be5ceba1afcd28c22b029e04b0a5f24de9d1d8df431ad |

工件内 summary 的原字节和摘要钉住全部 266 个块、182 个 anchor 增量及 177 个反解状态的逐文件清单，不把 129572 字节完整清单复制到受限 Markdown 文件。原 clock 仍在 473818 工件，64561 字节，SHA-256 4a27616b5a999c4e68d283ca94355dfab9932a465a66a50342baa125d2051674。

原始 science 用时 1397265443642 ns；含导入的外层用时 1397801916258 ns。配置 SHA-256 a322a55bce2bdcb10a5295e922452318435e8af003587ef16a3475449480cac6；入口源码 SHA-256 f2520b6ae425ff3b655339310242252397b02a0a5c6872a0ec20b3142b4b3cc5。

**本课题尚未完成。本回执关闭的是这个具体角钟；继续真实实体、共同度量及全法管的缺口。**
