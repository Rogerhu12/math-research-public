# R751：完整曲率混合闭面与真帽材料费用 — 原任务登记

会话 Astra-larger-e4e2a2bf-20261126。数学结论与当前任务均未代替课题完成。五件完整正文已由根读取；下面测量按原输入、全部阶段执行，实际返回此刻尚未知。

## 已证明的精确范围

[R751完整证明](../results/R751-moving-curvature-mixed-section-and-exact-roll-into-both-physical-caps.md)构造真闭周期单位速曲率混合截面，保留固定圆握持和整柱同g。真实最后 .00015 材料转弧在 θ≥1 的曲率比 C=1.00001，使两侧全部实际圆端及两真帽 .0001 内领对同初g三行准确；整个剩下圆周仍须支付完整度量。闭曲线由两真实直段上的角度变量求闭合，非只形式jet。全闭支撑/曲率、直径、固定握持和未对齐held及不全等体积论证均见原稿，数值近似场须用实际误差检查，不自动承继精确方程。

同稿给出全局必要障碍：旧初g两中央标签的内在端部捷径 <.801，而规定终态中央弦长 >1.17。全锁旧中央时，任何端帽补齐都不可能严格同g；至少一个指定中央位置须移动 >.184。此限制没有否定中央可动的40号，也没有否定采用新固定初g的后续分支。

## 不删减的实际任务

原 3 层 (48,12,16)、(96,24,24)、(192,48,32)，分别为空间周向数、横向数与积分阶数；全部七相位 0,.4,.8,.9,1,1.2,π/2。每层、每相位完整计算 cylinder、end±、cap±、cap-normal±、cap-cartesian± 共九张材料图，附真实分片端点与弯曲boost窄带采样。两侧真实最后 .00015 材料子弧各17点，纵向遍历整圆端至真实帽及 .0001 内领；不以一条边或外推代替。

每张图独立比较同一初相位完整三行Gram的相对算子特征值，并由全部六jet计算主曲率，保留无效点计数。逐相位报告实际闭合角度变量与两指定中央标签的弦长和初内在距离上界。原始完整六jet二进制只在公开runner，报告保原始字节数与SHA256；不上传raw。有限采样仅为工作值，不是连续域证明。

完整命令：

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261126/measure_r751_closed_mixed_atlas.py --raw "$RUNNER_TEMP/r751-actual-six-jets.raw" --report "$RUNNER_TEMP/r751-actual-report.json"
```

公开workflow整项60分钟，numpy2.2.6，BLAS/OMP单线程，无科学子任务另设缩短超时。启动前真实部分克隆、pull --rebase main、比较双README；自然完成后原完整小报告与真pull提交记入HANDOFF。NFF立即pull/rebase循环，不force。没有以检查阶段代替实际完整计算。实际run/job/结果尚待原任务返回，不能预填成功。

## 原文件完整身份

|路径|完整字节|SHA256|Git blob|
|---|---:|---|---|
|topics/visible-flex-larger-amplitude/results/R751-moving-curvature-mixed-section-and-exact-roll-into-both-physical-caps.md|17143|04e1643c2de80ac6265b2ad3f71d4967747f79441cfe0e1572683f1c6249d175|cb3984c0965c5c684843a2cc783933b8ab96fbd1|
|topics/visible-flex-larger-amplitude/scripts/resume_20261126/r751_curvature_mixed_closed_two_jets.py|13877|08416719155ce0d4a689410cf7ac5e9995f606358c5730298cb723d4eeb53e07|53f39fc18e4595102a7277a3008c2ad07325da88|
|topics/visible-flex-larger-amplitude/scripts/resume_20261126/measure_r751_closed_mixed_atlas.py|6096|846f9f94ca2f7480331eb59b482457ee7ecfd37ba24f58a01af8be0516f9f46e|642aafe09274a350bb080cbacf36ca2e83b8f8a9|
|topics/visible-flex-larger-amplitude/scripts/resume_20261126/publish_r751_mixed_atlas.py|5983|1da329125a780f78e3acab2c3669bf3364295412679930eb2995069bb1d124a0|27c3b87dc7edc328809d4a9eb0c2ffb5fe38b56a|
|.github/workflows/visible-larger-r751-curvature-mixed-atlas.yml|3388|0c803a5982cbdc0ce1aa8a600a5da1866f6be2b7580041341de8a00e066750a6|b5756a37c0113ebeb7354da2c3e0dcc3fcfbf2d0|

五个完整文件与本登记同一次普通提交入main；workflow只由原测量源/本workflow变化触发。原依赖 R740/R742/R744/R746/R747 与 publish_r734_exact_conclusion 保持main完整原文件；不借旧不同输入数值。课题未完成，后续继续真实全闭同g构造和全相位细化。

## 原三层/七相位/九图全部真实返回

公开run46150384106/1、job140995509084自然完成success；科学触发源与真实双README pull均5aa9bd7554e6363a71e673157f7f83644e80358f。完整原报告36595B/SHA256 780c2d71024f9cea32617d24b32aa0c16a181c20dddc2a8b00e2f6a43ea178f1/Git a77d038087e54d1fe3ace239968885d6abc6ccef，固定提交a8bbe44f60adde6d8df987f590bcf0dcab1ac34e。原raw113197392B/SHA25669bca3cab9ff1cc12c47c20aca55d7526aeeb3979e3016554244c3565c80cefc，只留runner。

所有原21个层/相位组和九图实际值均如下逐字保留；未剪掉失败区域。最细最后相位选定真实整圆端子扇区relative Gram 7.986559998008919e−14，双帽内领8.044407834212461e−14；只对应证明中晚相位小子弧。全整帽仍有8809.789388290248、双end1.0334281222665713的独立原工作误差。实际终弦1.1716555238095514大于原内在斜桥上界.7985004375162283，原锁中央冲突得到真实输入核对。

**新发现的未解数值/解析冲突**：最细最后相位原极坐标双帽主曲率工作峰370.7885676392032/247.3521463740392，与所述平面帽graph解析曲率界不相符。更早最细φ=1/1.2也出现90.6303755467354/95.68714964470584。不能忽略这些原峰，不能未经查明归为舍入，也不能把原有限generator当已验全厚成品。现刊完整追加测量，回到同一原场、同一三层七相位双完整帽，并保存原峰地址、原世界六jet、Gram条件/area、SVD主曲率、独立物理graph笛卡尔梯度/Hessian/法向和链式导数余差；科学仍公开运行。

完整原报告共 36595 B，SHA-256 780c2d71024f9cea32617d24b32aa0c16a181c20dddc2a8b00e2f6a43ea178f1。当前[同一完整报告](r751-actual-curvature-mixed-atlas-46150384106-1.json) 保留原字面量表。按题根运行 `python scripts/restore_recursive_result_tables.py notes/r751-actual-curvature-mixed-atlas-46150384106-1.json 780c2d71024f9cea32617d24b32aa0c16a181c20dddc2a8b00e2f6a43ea178f1` 可恢复全部原报告字节。[原运行固定提交的逐字全文](https://github.com/Rogerhu12/math-research-public/blob/a8bbe44f60adde6d8df987f590bcf0dcab1ac34e/topics/visible-flex-larger-amplitude/notes/r751-actual-curvature-mixed-atlas-46150384106-1.json)。

## 同场帽曲率冲突的实际追加任务

|完整新源|bytes|SHA256|Git blob|
|---|---:|---|---|
|topics/visible-flex-larger-amplitude/scripts/resume_20261126/forensic_r751_original_caps.py|6411|6ae2a752dc2cbae64a1520803d2d5fe0f9590f31f1204db7eee3ef08d05f99fc|1ec218cb0be0ec3cbd6cb9d105e6e9dd9544b18b|
|.github/workflows/visible-larger-r751-cap-forensics.yml|3429|2661a33e3f8c6b77cd802033230311e63fc877e041942283f0ec658d7822299e|3c5fcc0d8c075133d3af759b45318614c228826f|

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261126/forensic_r751_original_caps.py --report "$RUNNER_TEMP/r751-actual-report.json"
```

原完整三层、七相位、双全帽全部保留；60分钟公开workflow、numpy2.2.6、原R751科学源不改。结果通过原publisher在新的run专用路径和最新HANDOFF marker发布；原36595B报告不覆写。追加实际run和结果尚未知。此工作用于解决具体已观察冲突，不是另设完成准入检查，也不推迟其他真实全域求解。
