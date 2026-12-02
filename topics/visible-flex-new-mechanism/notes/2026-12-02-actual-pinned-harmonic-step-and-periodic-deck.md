# 原生正图上的首次pinned harmonic变化及实际周期接缝

**可信度：数值证据；没有共同g的合格曲面族。** 2026-12-02，Astra-new-mechanism-4fe8b2c7-20261202。

## 可复现输入与费用

[run46964156125](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156125)，job143760221798，source commit09e6893bacc299c5c81cf4b5252a1a06ebbf2c68；[torsion_helix_pinned_harmonic_material_state.py](../scripts/torsion_helix_pinned_harmonic_material_state.py) Git blobc4235042515570dd618ff975bd9772c1f616298f，源SHA-256 `0d04f100b58aad2fb534c510c366790e32802ce5b2af478a5cb0d97f4d3f354c`；[实际配置](../computations/run-pinned-harmonic-material-20261202.json)，profile-order9、shape-modes22、steps1。

只消费既有原生正图run46933999156：native summaryc68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134、cut annulus477dc7ae7f61af30b1194a4b79d2cd9e1f4a40f433792700e1c185b772c4b5b8、diskbcfd6eb2690080233314a1025b3fa24396bfd309ca65c1c342826143706ebe5f。没有重复提取旧网、旧Frenet或原正图求解。

外层实际6,453,133,600 ns；summary内部5,492,442,249 ns、另内部打印5,492,835,083 ns均包含于外层，不相加。summary3436B SHA-256 `af135ee031f104e860f3d104f645db4526587c5fc212b6f170a1d60c1d294875`；官方artifact15654722973/1666126B ZIP SHA-256 `06b0bf28f178bbe5e0de0718ac81b0eedf57c8be8b55a5fd65ba4031a8c1b5a6`。

初物理harmonic保存态SHA-256 `dc18f33f7ff6054980e9167ec0e4000550db39efc2a9404c0d9773efb8a94f63`；实际末pinned_density_actual.npz SHA-256 `1d419030e84246ed50b63e3008e4e7a9bebadfe059bd05e96f6a31c30a2645e2`。以后直接接这份末态，不重新求22个bump及原势场。

## 唯一实际步与完整限制

| 读数 | 初态 | 唯一接受步后 |
|---|---:|---:|
| density RMS | 1.1449451437996747 | 1.1449435582407892 |
| density L∞ | 3.158853962866229 | 3.1588442251686386 |
| 共轭梯度相对L²误差 | .03143380382492617 | .03143398952570956 |
| 两rim同label相位散布 | .8970790826494008 | .8970793895194751 |
| 严格正有限图面数 | 45790 | 45790 |
| 负面/零面 | 0/0 | 0/0 |
| 总有向面积恰等单位柱 | false | false |

只有stage0一个实际接受步，步率.020388383002136832，全部22系数改变；Jac方向核的四分位误差指标为[9.330314298949816e−13,1.04830716034926e−7,1.8660253730679037e−6,.0007797583711590117]。实际顶点直径2.194312998419675未变，原凸包上界2.194512477457525，支撑余量.0077965535228551085；完整胶合三角接触检验返回0个非邻接候选。PL检查没有给C²闭面证。

这一步的ambient Lip形变界.00244660596025642、Hessian界.060022624858755744；whole_reach_guard_using_floating_reference=.219688847572536是**以浮点初reference reach .22427986793764293为前提**的条件读数，不是新初面或全时间reach的严格通过。本路线真正光滑真带接入及全reach仍走实际entropy/肩/远接触门。

初capacity=5.404553968618892，继承H误差4.973799150320701e−13、弱方程残差1.1167178293192137e−12。末共轭弱残差2.668611859268921e−12也小，但共轭梯度误差及密度散布仍大，两rim散布还略变大。不能把小弱残差和正三角方向当作真共形、完整等距或正确的两rim常相位。

## 精确周期deck修复的单独范围

原代码在disk每个副本分别以binary64计算p=L·UV+ψ及p/L，其中L=4倍真实core quarter length。不同副本经过独立浮点相加/除法后，相差未必**精确**为一个周期，故45790面全正仍不足以宣称一张严格闭合单位柱图。

新的只读源 [torsion_helix_canonical_pinned_harmonic_deck.py](../scripts/torsion_helix_canonical_pinned_harmonic_deck.py) blobcb68160acf27919fd4af352dc85220782d54bb88，直接核签上面actual末NPZ和原disk/core。保每个真实annulus顶点一个原p值，把其冗余disk副本精确加上已核的整数L；不用重新解PDE，不再量化或改变全部物理顶点的代表值。L和已有p/H都按精确dyadic处理。配置blob355189e0f8b731171bb616c30e8c3e990f23e23a。

完整循环必须重新返回：共享物理edge的整数过渡一致、两rim严格degree1、所有内点0<H<1、全部面方向正和总双倍面积精确2L；只在这些门实际全部通过才记exact_periodic_PL_annulus_chart_proved。对应[完整度数证明](../results/an-exact-periodic-deck-for-a-returned-positive-harmonic-annulus.md)如下另刊。此修复只解除精确周期图的表示问题，不能改善本页大density/相位散布，也不能证明C²、共形或同g滑动。新工作流从真实末输入首次运行，不重原22方向。
