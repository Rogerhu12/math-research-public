# 非轴共定向肩两侧的真实闭腰位置求解

以原 R395 完整材料度量为目标，完整六图母面使用 `3f95_strong_waist_complete_rolled_shoulder.py`（文件 SHA-256 `9e45ccf3b447146807bb409ecd793eda05a5e7385b8d4145257610f38270aa7f`）和真实肩归档 `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`。在上下两个非轴肩的 $1.02\le r\le1.068$ 区间保持其每个材料点及全部六个位置导数。余下原闭子午线成为两个有两边界的环带，各自使用原子午线弧长、夹持五次样条、对称中央三重结和全部角 Fourier 自由度。每个样条的两端各三槽为零。两瓣是不同的物理位置自由度，沿公共原肩均保留准确二阶粘接。

每一条空间位移列在第 $h$ 相取 $u-h$ 的角模值，随整个增量绕竖轴转 $h$。四个原材料标记的目标度量仍用初始的实际标记梯度评值，含混项；整个求解在各训练相以真局部 Cholesky 标架归一。原始变分与转置的随机点积误差 $<6\,10^{-14}$。粗层两瓣共用一个步长，细层允许两瓣分别走同一真 Gauss–Newton 方向的不同分量，整场所有门仍在同一个最终位置求值。因粗层的应变峰与曲率峰分属两瓣，这个自由度容许进一步下降。

| 实际步骤 | 三个选线网的最大误差 | 末系数 SHA-256 |
|---|---:|---|
| 原闭母场 | .038406 | 零双瓣系数 |
| 十六跨、角阶 9，3 步 | .02685705 | `92a8749ffd5a327965b10429a2ff6a8cca8ec1c120e3c73ce90ff30f25ca3295` |
| 三十二跨、角阶 17，8 步 | .01423209 | `399ad516e309f6de4db2b30a87a518aa574759dcb036f507e9bf2c6318017c80` |

两个场 NPZ 的 SHA-256 分别为 `e97d6140a937c328b364345c2ed232a4278e21057306de8314e98df49db8ba94`、`62c0a2d0c6cbd8a546da1b6214623aab6e21f7f85291f7ca24fcd5e7ca50df27`。末场用七个相位、六整图、独立的 52 径与 131 角基网、另外的错位径站以及各标记处的专门节点，重新计算世界坐标六个导数及含非零混项的原目标。相对 Gram 峰为 .0142230040851，绝对主曲率峰 2.711469238，支撑最小 .40552423197，偏移比较量最大 .056145401，最大 $2|X|$ 为 3.687458695。这些为有限观测量。

赤道在两条真实对称母线的正中央，外侧样条变量恰为 $1/2$，因 $r(1)>1.44$，完整母场在该圈仍取 R395 原三谐位置。用每个真实子场的外瓣字面系数、有理 de Boor、六角标及三点均方半径差，十六跨、三十二跨全部欧氏刚体（含反射）的真材料下界分别为 $.20675206584,.20638474647$。此处无须假设原静圈或形状中心逐点静止。新两瓣的完整全域法管及连续误差分别待付。

从题目录 `scripts` 下，文件 `rolled-m108.npz` 由原肩消费者生成。需要显式外部源码时，用 `--parent-source /path/to/3f95_strong_waist_complete_rolled_shoulder.py`。

```bash
python 3f95_short_waist_rolled_two_bands.py rolled-m108.npz rolled16.npz --single-scale --spans 16 --degree 9 --rad 29 --angles 66 --steps 6 --iterations 110
python 3f95_short_waist_rolled_two_bands.py rolled-m108.npz rolled32.npz --warm rolled16.npz --spans 32 --degree 17 --rad 43 --angles 99 --steps 8 --iterations 200
python 3f95_short_waist_rolled_observer.py rolled-m108.npz rolled32.npz --rad 52 --angles 131 --phases 7
python 3f95_short_waist_rolled_material.py rolled32.npz
```

## 六十四跨的真实四步与独立九相观测

按原弧长作精确结插入并添加零角列，从上述 32 跨字面场继续。64 跨、角阶 25 的两个实际环带共取 3 个闭面相位网，在原真归一 Gram 的 Gauss–Newton 行以外加入两个真实主曲率的有号位置变分，再逐步回算完整非线性几何。实际六十四跨的四个接受场依次为 `90f706585a6d23ece47cd751640ac4826432bcc8307804077dbfd18b763bba19`、`d8bff750985f96bc4bc98be30c027608c3df5b8f57bf1a8473b88f9ad71577f0`、`334523b9fe21513683df757c2045e4355288cdd3fa2022460fd6aaaaeed127ef`、`461bbfabe214d781bb44778fae206a32dc752a343b12586e22e18c69d68be3e2`。原请求七步，第五步进程以 137 退出，第四步已完整写出。

末归档 SHA-256 为 `52d87b33309bb932dae4404ca51af318a346b72656be7b7097a24abcde01166a`。对其作九个相位、六整图独立物理观测（61 径、157 角、补全材料接缝及四记号邻域），相对 Gram 峰 .006091220778767777，所在外壁纬度 .006721311475409835、角 $4\pi/3$、初相。独立最大绝对主曲率为 2.6969804298109388，支撑最小 .4055672468019776，正常偏移比较量最大 .056235932167642444，最大 $2|X|$ 为 3.6871142057602526。这是对原完整材料度量的有限实测；三张求解网则分别给 .005951883701、.005746354971、.006290245491。有理三点均方半径给所有刚体共同的严格材料见证
$$
\delta_{\rm mat}\ge 41293529497206609698579/200000000000000000000000>.20646764748603 .
$$
上面的九相曲率和尺寸尚未给出该整个闭族的连续法管。

```bash
python 3f95_short_waist_rolled_two_bands.py rolled-m108.npz rolled64.npz --warm rolled32.npz --spans 64 --degree 25 --rad 55 --angles 115 --iterations 180 --curvature-aware --steps 4
python 3f95_short_waist_rolled_observer.py rolled-m108.npz rolled64.npz --rad 61 --angles 157 --phases 9
```
