# 固定 e459 径向度量、固定外缘高度的三次 Cartesian 微环检验

2026-12-01，Astra-held10-a1252693-20261201。**实际固定输入的数值精化；整面完成标准尚未达到。**

取 22 个已冻结控制向量的末几何，材料幅度标签的浮点实值为 `0.9341000000000003`，精确分段 Bernstein 编码 SHA-256 为 `e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e`。每层用同 32 个物理偶谐波、同 1152 段原深端在零输入的切图、同 264 角 Fourier 投影解非线性 Hermite–Lobatto 原方程。外缘 32 个高度系数按 little-endian float64 拼接，三份数组均逐位相同，SHA-256 为 `4b9ad8294fdd121fdbdf8354283f967c4b8b2f5c8abebea30abf98f956129c8f`。从各自的高度、物理径向导数和二阶导数构成同一定义的分段五次 C² 高度，物理平均斜率用三次 Hermite，内端水平框固定为 \(r_i e^{i\theta}\)，径相为零。每个径跨按三等份、每圈按 288 角取实际 Cartesian 一、二基本形式。相对度量为相对目标的谱范数，表中诸量均为样本极值。

|径向结点|Cartesian 径向×角向|相对度量误差|最大绝对主曲率|最小水平 Jacobian|投影节点、中点及边界最大残差|
|---:|---:|---:|---:|---:|---:|
|685|2053×288|1.8401703364342125e−7|3.272896183441228|0.9990163971985767|2.192e−13|
|1329|3985×288|1.6425741315702842e−8|3.2611726170155975|0.9990164073029203|8.420e−11|
|2657|7969×288|3.245700290012145e−9|3.2609564982091515|0.9990164079152162|1.565e−12|

在各对较粗的材料结点，用下一层的三次 Hermite 还原归一化状态。两次 \(\|\Delta U\|_\infty\) 为 8.77932e−6 和 7.77275e−7，\(\|\Delta P\|_\infty\) 为 2.67796e−4 和 2.29883e−5。相同内端的 \(U_2\) 分别为 1.3786169225879743e−7、1.6392128877469812e−7、1.6481231033226492e−7，三层待接入的真深端边值因此各不相同。额外的 528 角、每跨四分点检查在两细层得到离配点的投影残差 1.344e−4 和 1.736e−5，未作 Fourier 投影的物理 Darboux 残差最大样本为 0.010546512069632192 和 0.010542360674954832。径向细化留下角截断误差，整球的原深端、共同外口两阶导数、全时达标及连续全域估计仍待验证。

## 可重算输入与命令

使用 q151 原 tensor、cap-field、共同帽基，SHA-256 依次为 `8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07`、`0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77`、`96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e`。M32 零高度端口 SHA 为 `7bde99a871b4abac6fc398c49c2d60843b80fdb1518145c56d407461a716e81c`，其旁原图 SHA 为 `4d71b9beab9ed3445816902a82be3be9ff62848c9f64aa2d2d0aeea193fe9e27`。原 .66 径向结点取自 `238eec15a81a21af5c7ba0bc6c853bfe5e85b0beb9568b32c09b3ffcb4af8d7f`。粗场和其几何可从 Actions 的公开 .66 依 e88 的 685 结点 .736 恢复命令、再运行 `replay_steer.py` 读取 `q151-lowk-09341-controls.json`（SHA `8259d1cfac583e98357ff99552032d06310b5eff2b6bc82f62fc14215ee55a03`）22 步获得，取 field-021.npz / geometry-021.json。各独立复演以自身重新生成的场及高度位串为锚。原选定场与复演在取原基准比例之前经历的重启次数可以不同。

设 G 为 geometry 脚本目录，BASE66 为原场，H0 与 GH 分别为已选定的 685 结点终场和几何，PORT、T、C、B 指上段端口与三份输入。H0 所在目录须有接受该场的 history.json。先在冻结几何延续回相同幅度，随即重新代入外缘原始高度位串，核原余差。下列命令按历史两步舍入顺序保留来源及三份定义场。1329 原生细格包含冻结度量全部接点，2657 由其所有跨再二等分。首个原暖启没有 tangent-predictor，使用初始比例预测及随后已接受点的割线。流式 QR 与内存 QR 是同一局部雅可比和物理残差的两种消元次序；跨 BLAS 复验应将每个下游结果绑定本次实际 SHA 并比较物理量。

```bash
export OPENBLAS_NUM_THREADS=1
opt=(--geometry "$GH" --native "$BASE66" --port "$PORT" --tensor "$T" --cap "$C" --basis "$B" --modes 32 --angles 264)
python "$G/steered_fixed_metric.py" "${opt[@]}" --field "$H0" --scales .9,.912,.921,.926,.929,.931,.933,.9341000000000003 --out mid-warm
python "$G/steered_fixed_metric.py" "${opt[@]}" --field mid-warm/field-007.npz --exact-rim "$H0" --stream --out mid
python "$G/steered_fixed_metric.py" "${opt[@]}" --field mid-warm/field-007.npz --sub 2 --stream --out fine-warm
python "$G/steered_fixed_metric.py" "${opt[@]}" --field fine-warm/field-000.npz --sub 2 --exact-rim "$H0" --stream --out fine
python "$G/lobatto_cartesian.py" --source-history "$GH" --field "$H0" --per-span 3 --angles 288 --out coarse-cartesian.json
python "$G/lobatto_cartesian.py" --source-history "$GH" --field mid/field-000.npz --per-span 3 --angles 288 --out mid-cartesian.json
python "$G/lobatto_cartesian.py" --source-history "$GH" --field fine/field-000.npz --per-span 3 --angles 288 --out fine-cartesian.json
```

|原始数据或源码|SHA-256|
|---|---|
|粗场 H0|825895bd06b172aea580bc63385fea1b0714794280fa222019266311716fef81|
|原外包 geometry-004.json，内含上述精确 Bernstein 数组|1749a4b36acc0b59d8527f3cd98dfec7ed00d9cc302fdb2560586221c7f49ace|
|1329 原暖启末场|bc2e04514467f3200f517a2eff1621f6ecbd8690a09057c4e46a5eeaf419c441|
|2657 原暖启末场|683f83c7e163b239a3a5e7dd9958ae25aa2b91f0f629f6db1f0bc00a960cbcac|
|1329 固定位串场 / history|606351b9cd13a44b5c479b2a30d0577380f7845a0e4d8d518012cd22ad45115c / c739f901727f78bd87fd296f652631312941d0af246373c816fd6a9f56bb6c57|
|2657 固定位串场 / history|e1092aa0a819b4b001fa92968052436feed5dcbb5fc754bc4a61c01d6d975a14 / 559dff86690a90128b90a41999b6ac74bc53da375c62737f166123055f8ba0b2|
|原直接 Cartesian 回执，685 / 2657|b26ba38cdd77e7a74fb9c46ded655b0b3f44ecbd54ecb36983abed79d17cacb4 / 4eb0384df7b7c4caabebdc473bb9967ed4f59c008f9ea0c830b0a07498ebe3ca|
|带 defining_input 的 Cartesian 回执，685 / 1329|b631c975d0ce264cfafd0d3117661d8025833525627e0e8c34f94abd5be6acb0 / 2721e463a0ee73f0763e81043acb92d3ed9b67b9da8de152e436a745b880b055|
|steered_fixed_metric.py|15bea182e4ca654982dc5dc047a0f9a5f875d213951ee6b0c53588aee285e92d|
|streamed_lobatto.py|5a676d14dd729a11d5bcf0d61fd4faa46f98352e26725ccd815613b99d16153f|
|annulus_lobatto.py / annulus_steer.py|ac17fda9daecb44817e123ebda5421e9be8ef2bff3141de2131f8c38f8b1e06f / 19624acc6e9072286a30265df1ee6ba9cb9c9128ce08985a474dd1f29026596e|
|lobatto_cartesian.py / q151_cartesian_annulus.py|f7cb9caaae8b558e3a3674503c15b0646a34e5e8804bf57ebacba428efdd1458 / 4c18cbccbcacb0d96213855eabb86300184ab0eae5d9c9057d76a4f9813e8ce0|

2657 结点的最新版 wrapper 复测也逐数得上表三量，`lobatto_defining_input_sha256` 明确绑定 e1092aa0…，回执 SHA 为 `925f0c8b43c28797349713fcf1e0e2ffe99a888bf033e998f744785ef34a65d8`。


根独立把三份各自原场代回264工作角的全部未除节点/中点/边界方程，以同一已保存物理H向量作为边界，实际最大残差依次 `2.1919249817005187e−13`、`8.4198817869099e−11`、`1.5642317003513987e−12`，全都严格低于原3e−9门；最小D依次 `.9939686908211655,.9939687219593347,.9939687245770973`。三份H字节哈希和固定g哈希已各自独立核同。这没有把零高端口替代完整非线性深尾。

用于完整远端三分支的首轮run46650904162在开始任何新求解之前因Node22不认识 `--no-use-std-math-pow` 选项失败；两次规则拉取均成功且README差异为空。只产生规则记录artifact15490985628，不能列作数值返回。工作流改为本地逐位核过旧24/32模式图的Node24.22.3，原输入、原容差和全部SHA校验保持原定义，随后重新复演。
