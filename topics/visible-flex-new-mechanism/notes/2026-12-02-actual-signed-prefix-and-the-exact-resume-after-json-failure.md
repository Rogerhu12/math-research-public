# Signed首案七步和三冻结网已保存；末次JSON失败的精确恢复范围

**可信度：数值证据和已定位的程序失败，不是完整兼容根或闭曲面弯曲。** 2026-12-02，Astra-new-mechanism-4fe8b2c7-20261202。

## 实际原计算与保存范围

[run46964155454](https://github.com/Rogerhu12/math-research-public/actions/runs/46964155454)，job143760220683，source commit09e6893bacc299c5c81cf4b5252a1a06ebbf2c68。原 [signed脚本](../scripts/r938_signed_first_preserving_fifth_on_three_returned_inverse_materials.py) Git blob6be4314280485874075dbd774575a49847bc7aa9，SHA-256 `3c7f384c64650e8a3c9e8afcad7354dba2b8510aae87fdd42f9ed29884f3bd74`；输入仍为actual inverse summary04dc0889067655d7fd3d183d25d0aefb1dd633f15731416a104fdb9261e622a5和NPZca7ff9a0040d4a88486b7db8e971bb77503fd6d9fa0ad3b822d295a7347b238c，不重2436行。

外层已实际收费7,892,909,575 ns，最后成功summary内部6,194,781,033 ns包含于外层。后面已执行但未保存的独立计算仍算在外层，不能把最后checkpoint费用当全部花费。summary81269B SHA-256 `597072a1d5f953919baa17d117a766be5fba0a2250d7670e6efa64884449bf7f`；官方artifact15653122032/22622B ZIP SHA-256 `8b0a20fc76ad08a34f3b318447dbf8712dd706dbe269e43196bd0478fd945035`。

requested_cases=identified_cases=3，started_cases=baseline_cases=1，fixed_material_cases=0。只进入[1010,1864]这个实际cubic crossing；后两案[2336,2306]和2336尚未开始。首案真实unmodified独立I3=−8.619426185343015e−12，首Robin=1.6148860026987677e−11，独立I5=.012294113008551882。该初案条件macro仅.11844644309984663；不能因比原巨大第五小就当宏材料过门。

七步全部实际接受，接受率依次1/16、1/32、1/64、1/64、1/64、1/64、1/64。源的10个完整signed系数和最后已算敏感矩阵都在signed_1.npz，SHA-256 `b0fc4a65d502d63d30d60b83896986d2d2bb916a0099aceddbdbcd8f4c473428`，step=6。七个历史行和三档冻结网已保存，后续不得重优化或重算它们。

## 同一末材料的冻结网

| 径向n | 首Robin R2 | I3 | I5延拓 | sampled D | sampled κD/10 | 条件宏腰比 |
|---|---:|---:|---:|---:|---:|---:|
| 48 | -4.256466525909275e-7 | -0.000042797450729402705 | 0.011067523044540452 | 6.004070935031425 | 0.8672401493533715 | 0.11961467607081845 |
| 96 | -3.5355552041593796e-8 | -0.000044449935311359884 | 0.011062504210291174 | 6.00407081610402 | 0.8671196347895391 | 0.11961467844012146 |
| 192 | -2.550741950990698e-9 | -0.0000445560887051581 | 0.011062183369116201 | 6.004070808360945 | 0.8671564588023679 | 0.11961467859438105 |

R4/R6/R8负、R10正的原符号一直保留；192档为−650.6092493591628、−11047.235273026283、−65561.61646279544、121405.47155604768。首场误差随网格下降，但I3没有归零，第五也没有归零；off-cubic的I5是明确指定的延拓，不能称闭第五jet。

读同一已付导数atlas的完整SL2传递三行，在全部七步估计rank3；其核上两尺度化迹的奇异值由[2048.4737002867446,1.6766460002983856]变到[1937.816729421207,1.281172919324666]。这是广支持10方向的浮点响应，尚无严格误差控制；不能自动转成真正局部肩叶的满秩/定量右逆，也不能把非零残差直接归零。下一局域伴随仍必须消费一条真正complete行。

## 失败点与可恢复内容

官log的异常在原脚本最终save（调用旧通用JSON保存器）报TypeError：NumPy布尔值不可直接JSON序列化。触发字段sampled_lower_residual_screen来自NumPy比较的and结果。原源码顺序表明此时final_independent及actual_fixed_upper已在内存计算，但最后成功summary仍为status=running，不含这两项，亦没有其他官档checkpoint可读取。既不能虚称它们未花费，也不能把没有保存的数字当已归档证据。

恢复 [r938_resume_the_actual_partial_signed_fifth_without_repeating_frozen_grids.py](../scripts/r938_resume_the_actual_partial_signed_fifth_without_repeating_frozen_grids.py) blob54df427d9360165c0ad7758421f1315594957754通过根全文核读；原6be和原已算配置不改。它强制原inverse、partial summary和signed_1 NPZ的所有hash，逐案名/参数/10控/末敏感矩阵/step6/七行/三网/实际状态核对；直接恢复first整个前缀，只有确实丢失的两项独立末读重算并单列新费。其他两案才首次运行同一算法。

新输出将lower和upper两项分别原子落盘，再写complete；布尔显式转Python bool，np.generic/array有明确JSON转换，所有非finite拒绝。完整summary和NPZ只在官方artifact保存；工作流紧凑stdout不重复大basis或敏感数组。配置blob e312c202f71753fcfc856e7c59f745dc9f1c3e07，工作流最终blob f0b67e86982b117726b8c33a8d945b03a209b213。新计算的实际费用、complete计数、整个高频/均值和物理几何以后按真实返回登记。

同一时段原2336及两缩腰初态的有向法管返回是另一组**零signed控制**输入；不能把这些厚度证书转借给本案已改10系数的末材料。有限全时闭族与共同g仍未取得。
