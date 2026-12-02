# 首次三规范锥口返回：代数持出通过，独立物理精修尚未给新第五阶候选

**可信度：数值证据和一次真实失败尝试，非存在证明，非整个三口类的排除。** 2026-12-02，Astra-new-mechanism-4fe8b2c7-20261202。

## 真实来源、费用及重建

[run46964156358](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156358)，job143760223979，source commit09e6893bacc299c5c81cf4b5252a1a06ebbf2c68；[脚本](../scripts/r938_algebraic_canonical_cones_on_an_actual_cubic_material.py) blobff0c11b25cb72e0fced1e32f7aede136d6a40917，SHA-256 `ed2bf2ed12599607d4a9239c8a1d6ade9ad2c4a14c4cca6afc1199def4db6168`；[完整参数](../computations/run-canonical-conical-ports-20261202.json)，max-higher9是上限，不代表实际做了9个第五测量。

只读取真实global run46929729200的summary `0c8d31402089d39816ee2c2e789b2c9fbdfd89f926758b2884c1504009d76f31`，选中原长cone的参数[.44,.41583790958006484,.19,3.85,0,.58]、beta=.07252773809672962、cone=.09195、recovery=3.9。使用规范第三物理锥长度.17010817116932023；不重复原18条路径或旧908根。

外层实际入口/导入/输出19,265,620,768 ns，内部18,388,213,662 ns包含其中，不能相加。summary4163B，SHA-256 `dbaf5d72b797311bf7a390b83e8fe8c99d4bc99ff9dc45ae1bf5a9ee9ee61ad9`；官方artifact15652625781/13915B，ZIP SHA-256 `fddc30fcafa0a936f3d8714b900d06c3099128dedb2e89f9e58491aa4635ae0d`。保存的fixed_block_trace_polynomials.npz SHA-256为 `4ed3f629c28e3cd4fb67f36a09452b8af7dadc9cc075d1a01a3843cb80ea08e1`，后续直接消费，不再重构同一张代数表。

## 已算的代数验证与独立输入偏差

三个变量的程序多项式次数为[10,10,10]。以下逐字记录两个不同验证字段的数值；固定块持出检验与改变块离散后的检验不能混同：

| 量 | holdout_same_blocks | fixed_input_finer_discretization |
|---|---:|---:|
| H2 | 7.071303611105733e−15 | 4.962867187373382e−6 |
| H4 | 4.191601003634224e−15 | 8.058113082721235e−7 |
| H4B | 1.3503393230756175e−15 | 8.054972374384121e−7 |
| N3 | 1.7142586447548413e−12 | 5.916151986717449e−5 |

同一固定块上的小持出误差支持代数规约的实现；它不能证明该块近似等于独立物理ODE，也不能消去第二列较大的输入偏差。零口独立核验：
- H2=−2.014033384512004e−10，H4=382.0132766592072，H4B=438.69762248798435，H6=170150.4622091286；
- H8=4072916.10167502，H10=−32191693.456252888；
- I3_annulus=59172.679085974116，I3_disk=−59172.678608553564，报告I3=.0004774206196859802。这种大项相消下的小残差不是有向零证；
- 真实球项的独立积分差−.0000027101123123429716；
- 独立第五I5=178944976961.54697，原actualglobal值178944977894.63074，相对差5.21436131779106e−9。该返回校验了巨大正第五量，并没有把它消除；
- torsional4_required_physical_halfwidth=−.287095795677913，因此没有正物理扭转腰宽候选。相关sampled D/κ与条件macro仍不是全reach或有限弯曲证。

## 唯一代数提议及真正失败位置

唯一提议为Δ=[0,3.962835071202875e−9,−4.081745878820042e−6]。第三总物理长度仍为原.17010817116932023加该极小负增量，**提议本身没有负第三口**。

其coarse独立读数H2=.00004161803596947067、I3=−7.217571207065947、N3=−2756.9518691301346，不能称为新的真正首/三阶共同根。随后无约束独立精修曾离开非负有序物理锥长度域；higher只保存了上述predicted_deltas与reason=`left ordered physical cone lengths`，没有该行新I5值。程序正常结束不等于求根成功。

这次实际统计为trial_count1、repeated_old_paths0、positive_torsional4_width_rows0、positive_width_sampled_curvature_passing0；没有合法独立修正的新高阶候选。没有证明所有三个规范锥口都无解；未访问方向、奇异片和另一个正物理分支均不能由这次失败排除。

## 接续范围

既有[首/三阶多项式定理](../results/R938-polynomial-first-and-cubic-traces-on-canonical-conical-lengths.md)及[第五规约](../results/R938-a-polynomial-fifth-polar-obstruction-on-the-first-and-cubic-conical-port-locus.md)仍有效，但数值输入的固定块误差和物理根校正是独立义务。下一次若使用本分支，只读现有NPZ，用固定真块的传递和非负物理锥的精确shear直接消首模末口，在正象限中校正真正N3；不能再让无约束root把域外试点误作整个分支失败。距旧源极近的修根只修实现，不把仍巨大正的I5当新第五探索结果。

主方向继续从实际signed首模保持控和真实SL2传递叶寻找新的双输出兼容材料，随后固定新g检全部高频/均值、全几何和完整有限空间方程。没有降低README完成标准。
