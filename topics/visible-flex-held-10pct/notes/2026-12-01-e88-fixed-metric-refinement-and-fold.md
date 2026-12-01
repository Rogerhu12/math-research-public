# e88b28b6 的 32 个实际偶谐波、同一径向度量与离散分支折返

固定相对幅度 0.736、固定几何 SHA-256 `e88b28b60b1e4af6cf044b057a53e31a33ebeb4ecfddd80601216470243d825c`。高度的 32 个物理偶谐波由原 q151 Cartesian 多项式在 R=0.295 的有理端值给出，角频率 50–64 的八项均精确为零。两组解都保留 U 的 32 项和 P 的 33 项。内端口只用真实同一 1152 段配置在零高度处的线性导数。

|计算|径向 Lobatto 结点|Cartesian 采样，径向×角向|相对度量最大样本误差|绝对主曲率最大样本值|水平投影 Jacobian 最小样本值|
|---|---:|---:|---:|---:|---:|
|原自适应格隔点并保留全部材料分段接点|685|2053×320|1.501554693236389e−7|3.0693099197668303|0.9992596361446134|
|原自适应格全部结点|1316|3946×320|1.1226562428847791e−8|3.062464731789329|0.9992596450048877|

几何、幅度、32 项高度、零高度端口、每级角频率与 Cartesian 重建的每段取点规则相同。该级间误差比约 13.38。此处只测微环；真实非线性深端、全幅状态、闭合框架与连续曲面的全域误差另需验证。

## 固定输入与稳定程序

|对象|SHA-256|
|---|---|
|原 0.66 的 49 态场，Actions 46639825781，仓库工作流 held10-a1252693-q151-deep066.yml，artifact 15486186734 的 q151-annulus/field-007.npz|238eec15a81a21af5c7ba0bc6c853bfe5e85b0beb9568b32c09b3ffcb4af8d7f|
|公开 Actions 原场 history.json（截至 .66）|8c01b3d681452c7ad66eecdccdc947592c4a378f0316d9e1601a9340e6fa0d67|
|本地生成同一原场所用 history.json，包括最后一次 .72 未接受记录|ef1b72ca790f14a2fb50db57865caa4126618957f85c7cad434f6f0ff1e92c85|
|原 M20 tensor.npz，Actions 46446943906 / artifact 15391484434|8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07|
|原 cap-field.npz，Actions 46445950602 / artifact 15391678210|0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77|
|共同 Cartesian 帽基，Actions 46635492522 / artifact 15480168552|96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e|
|M32 完整零高度端口 linear-port.json|7bde99a871b4abac6fc398c49c2d60843b80fdb1518145c56d407461a716e81c|
|M32 端口所核 graph.json.gz|4d71b9beab9ed3445816902a82be3be9ff62848c9f64aa2d2d0aeea193fe9e27|
|M24 原端口 linear-port.json（24 阶历史热启才须）|6d6a6f438bf5ae6e4012a797e4bf9161de2b6e1cdf57bc03d2a175a11dfec0c4|
|annulus_lobatto.py|ac17fda9daecb44817e123ebda5421e9be8ef2bff3141de2131f8c38f8b1e06f|
|annulus_arclength.py|c3a38a030023b4cd77417db8ed6ffa7834f606e0ae589ef1d4fb87b9dac09924|
|lobatto_cartesian.py，支持新增完整度量SHA检查|f7cb9caaae8b558e3a3674503c15b0646a34e5e8804bf57ebacba428efdd1458|

令 `G` 指脚本目录 `scripts/resume_a1252693/geometry`，`SRC` 指原 0.66 出包目录，`PORT` 指 M32 端口，`T,C,B` 指上表三个物理有理多项式输入。在 shell 中设置 `OPENBLAS_NUM_THREADS=1`。下列命令分别生成粗格、细格的同一输入解、实际 Cartesian 回执与固定 g 弧长延续。细格可以直接从公开 0.66 场逐级求解；原统计所用的细格场由同几何 24 阶 .736 场先行热启（其 SHA 见下表）。公开 history 比本地原 history 少最后一次 .72 失败行，两者记录的 .66 输入场相同。Cartesian 临时封包记入整个 history 哈希，改用公开日志时应比较物理量。不同线性求解方法之间只比较同一收敛根和报告量，原生成场和回执的内容哈希分列。

```bash
export OPENBLAS_NUM_THREADS=1
base=(--restart "$SRC/field-007.npz" --history "$SRC/history.json" --port "$PORT" --modes 32 --angles 264 --native-mesh --tensor "$T" --field "$C" --basis "$B")
python "$G/annulus_lobatto.py" "${base[@]}" --native-stride 2 --scales .66,.68,.70,.715,.73,.736,.742 --out coarse
python "$G/annulus_lobatto.py" "${base[@]}" --qr --scales .66,.68,.70,.715,.73,.736 --out fine
python "$G/lobatto_cartesian.py" --field coarse/field-005.npz --source-history "$SRC/history.json" --per-span 3 --angles 320 --out coarse/cartesian.json
python "$G/lobatto_cartesian.py" --field fine/field-005.npz --source-history "$SRC/history.json" --per-span 3 --angles 320 --out fine/cartesian.json
python "$G/annulus_arclength.py" --left coarse/field-004.npz --right coarse/field-005.npz --source-history "$SRC/history.json" --port "$PORT" --steps 24 --angles 264 --out arc
```

|原实际输出|SHA-256|
|---|---|
|685 结点 .736，field-005.npz|b3c5f675948b58b71b783b377d3179281551658eca3cb078a533948a8c5c3ef2|
|685 结点 history.json，含 .742 的未接受记录|4331a5a8181b6f34c729530b3cd0a4a86249158ed81f9ee91b2673441c6f6494|
|685 结点 Cartesian 回执|71a6e030c066da9e1aa2c1bfede950498cbc38b4df90701100b88661cb394f7a|
|原 1316 结点 .736 的 M24 热启 field|bb3a202595a4acce05d744a0b4d264f8ae8e6b08dc3b9abdd17bdfd23e06e4c3|
|原 1316 结点 .736 的 M32 诊断场，零延拓该热启后真实 Newton|91f2fdbd7dcadb3e3e97f8137bf58cdd974b5c492cd91d91b9601229acec08e0|
|原 1316 结点 history.json，含 .7366/.7372|91e2c925a20f8691d4c90cc845cd12b97edf5e3228f3ca17df8ac4e7cba4d900|
|原 1316 结点 Cartesian 回执|1ca5575e97f3781cc83f3faa9a55c09d522022ca8000a8e59f5c54570e075746|
|原 685 结点固定 g 弧长 history.json，24 次尝试|b70ff951632e89747f8a505b96eb449a530f81784231c6a983215ff8131a59d3|

原细格同参命令为 `python "$G/annulus_lobatto.py" "${base[@]}" --qr --warm "$WARM" --scales .736,.7366,.7372 --out native`，使用 `native/field-000.npz` 作 Cartesian 开发。原 M24 热启的已接受倍率次序为 .66、.68、.685、.69、.70、.715、.73、.733、.736，角向 256，原 1316 结点。能从 0.66 单一公开场直接重建的简化命令见上。

## 弧长折返

以 685 节点的 .730/.736 两个相邻已接受 M32 根给定割线。两右端用同一实际雅可比，消去形态增量后求标量弧长约束。初段的已接受实际相对幅度，依次为 0.7390122179467632、0.7402040307771223、0.7408599080272492、0.7408250316083999、0.7403968412271696。其后同一弧长方向继续降到 0.6952823683264673。这里只得离散解曲线的幅度先增后减，未证明原无限维方程出现非退化折点。

|弧长场|幅度|SHA-256|
|---|---:|---|
|field-001.npz|.7390122179467632|65ef1976e2c13d0807a90c7a3ec5fbb8e60cf12eb54286119fea56419288fbe2|
|field-003.npz|.7402040307771223|99ba30b4ceb7d2495d0e818931285ca005474262a4ddfe200c19b74bb6755ff1|
|field-004.npz|.7408599080272492|ebadb7b69674af58e393001a1c5192a0759d5aa89411051415d093c23b8b0778|
|field-006.npz|.7408250316083999|60ae81b534108f4b29e454097d334bce60473a0da3de3bb651c8fa318a406483|
|field-007.npz|.7403968412271696|a48ade96078baff07d5483a5b3dcd7f5b6b942d5acafb3faddcd74e72db64df0|

仅从公开 .66 输入按上表简化命令的完整细格链现已实跑。末场 SHA 为 `afd38f5f208ad8a95083366c18a777dcfd80bc8abe9c4a234e17452b0d55084e`，history SHA 为 `8b8c030919129373ded5d9872b0b4e5558f8b907c33eba64ce0482257308a25c`。配公开原 history 的新 Cartesian 回执 SHA 为 `37b57d86a72d7db930dc3acaa2f9293a3389abae6d3aeb5eddcdd67346b45ba9`，实测相对度量 `1.1226562428847791e-8`、绝对主曲率 `3.0624647317943374`、水平投影最小 Jacobian `0.9992596450048877`。
