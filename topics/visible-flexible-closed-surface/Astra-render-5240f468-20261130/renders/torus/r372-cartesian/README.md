# R372 的完整 Cartesian 后继（R381）

[三时刻同视角 PNG](surface.png) · [17 帧交互动画](animation.html) · [初相 STL](t0.stl) · [末相 STL](t1.stl)

图中深色的第二根臂是握持区 $H$，从根圈一直到顶端。固定它观察另一根臂相对环面的运动。图像和网格保留原始握持坐标，取 $t=k/16$、$\eta=1.15(1-t)$。每一帧均按自身材料相位计算。STL 沿用研究的长度单位，以平面三角片逼近光滑曲面。下载 HTML 后可离线播放。

## 完整物理位置

这里绘制的是 `b33c43c9235996678dcb9ec65edb94814e7c232b6b0075b89bcb52c3a8864b73`，对应冻结度量 `62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5`。原计算的科学提交为 `698e07ba`，触发提交为 `890c7c86`。 [原 run 46349906961 / job 141620802905](https://github.com/Rogerhu12/math-research-public/actions/runs/46349906961/job/141620802905) · [触发提交](https://github.com/Rogerhu12/math-research-public/commit/890c7c86dba47a68eb02eb58370b96b183135afe) · [冻结科学源码](https://github.com/Rogerhu12/math-research-public/tree/698e07baa6cf46ed1944ac39b8be601d9503d370/topics/visible-flexible-closed-surface/scripts)

中央腰带与两根实体臂沿用 R351/R317。原供体 `5db6aaf1` 保留到真实材料切口 $s=0.7292$。上桥接该场自己的非圆内袖，再与下半部在内赤道反射拼接。上桥叠加同目标的 96 段场 `0f85cb34`、原生供体窗口 `1b98090e`、局部样条场 `210b6cde` 和完整全段位置张量。三次全段位置更新及两次应力更新给出父场 `f16276fb`。此后四轮完整 Cartesian 求解各接受一次全段位置更新，共保留九个全段张量。末次系数 SHA-256 为 `1bf5e8279af0ef9ec1e34cb401e7bdbab9ede93c9d198e50fe9969c9e112e3b8`。各祖先身份和固定参考均随场记录。 [provenance.json](provenance.json) · [本次重建运行](https://github.com/Rogerhu12/math-research-public/actions/runs/46373430066)

## 振幅与误差

R381 对该末场的完整曲面和全部相位给出相对 Gram 算子范数的包围，含剪切项。真点下界为 0.0006545584628741242，全域上界为 0.0007333431190080278。六张原网的最大值为 0.0006554309961056359，独立第七张交错网为 0.0006526102930692355。严格下界已经超过课题要求的 $10^{-6}$。

以完整初相直径 $D$ 归一，R381 证明 $D\le 3.759$、$\delta_{\rm hold}/D>0.22137004$、$\mathrm{diam}(H)/D>0.38828677$。全时 $\mathrm{reach}\ge 0.115$，$\mathrm{reach}/D>0.03059324$。允许反射的刚体商下 $\delta_{\rm E}/D>0.06480047$。完整联合覆盖回执 `01d6e59d`。 [R381 正式结果](../../../../results/R381-actual-cartesian-torus-descent-and-complete-strong-geometry.md)

端点 STL 各含 28,536 个三角形，初末文件字节数分别为 1,426,884 和 1,426,884。两时刻共享 14,268 个材料顶点，其中 2,401 个属于 $H$。17 帧中这些顶点的坐标始终相同。 [网格与序列校验](render-report.json)

独立读回两个 STL，初帧多面体的顶点直径为 3.72312890。对每个端点的全部顶点查询另一端点整张三角网格，所得双向见证给出端点网格 Hausdorff 距离与这个初帧直径之比的数值下界约 0.22564702。这个值的对象是导出的多面体。 [逐向距离、最近点与文件哈希](mesh-diagnostic.json) · [端点与逐帧比较复核脚本](../mesh_diagnostics.py)

两组环面使用同一材料网格和握持坐标。逐一比较 17 帧的 242,556 个带标号顶点位置，有 64,600 个位置不同。欧氏距离最大为 0.00009814894，出现在初帧的第 8652 号顶点（编号从 0 起），全样本均方根为 0.00001359170。两组在 $H$ 上的坐标逐点相同。 [双环面逐帧坐标比较](../position-comparison.json) · [复核脚本的 compare 命令](../mesh_diagnostics.py)

通过 [定支重放入口](../probe_dispatch.py) 指定 `--branch r372-cartesian`，再以 [完整位置重建程序](../rebuild.py) 核验固定度量、整条物理祖先链及末张量。完整求解环境与参数保存在原科学工作流中。 [冻结工作流](https://github.com/Rogerhu12/math-research-public/blob/7a50fa88ce03831f32356b53aaf64ae8fe7655c5/.github/workflows/3f95-visible-flex-toroidal-marked.yml)
