# 37adc 七网搜索的后继

[三时刻同视角 PNG](surface.png) · [17 帧交互动画](animation.html) · [初相 STL](t0.stl) · [末相 STL](t1.stl)

图中深色的第二根臂是握持区 $H$，从根圈一直到顶端。固定它观察另一根臂相对环面的运动。图像和网格保留原始握持坐标，取 $t=k/16$、$\eta=1.15(1-t)$。每一帧均按自身材料相位计算。STL 沿用研究的长度单位，以平面三角片逼近光滑曲面。下载 HTML 后可离线播放。

## 完整物理位置

这里绘制的是 `3cb0f7ee942db69e29468c0e483865adbc06f182f877ca94915b572260e9f982`，对应冻结度量 `37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b`。原计算的科学提交为 `0bbb386e`，触发提交为 `c168bc5a`。 [原 run 46341709794 / job 141594667036](https://github.com/Rogerhu12/math-research-public/actions/runs/46341709794/job/141594667036) · [触发提交](https://github.com/Rogerhu12/math-research-public/commit/c168bc5acc066c0b18f2962975a71a6850662b02) · [冻结科学源码](https://github.com/Rogerhu12/math-research-public/tree/0bbb386e1531a504fc3a3d0c4a7b2da61d02c514/topics/visible-flexible-closed-surface/scripts)

中央腰带与两根实体臂沿用 R351/R317。原供体 `5db6aaf1` 保留到真实材料切口 $s=0.7292$。上桥接该场自己的非圆内袖，再与下半部在内赤道反射拼接。上桥叠加同目标的 96 段场 `3a9f581b`、原生供体窗口 `40761a0e`、局部样条场 `fb2c779d` 和完整全段位置张量。三次全段位置更新先到 `340edb2d`，两次应力更新到 `6774fd6c`。峰值搜索产生父场 `9085d7e7`，随后在七个材料网格上搜索，接受六次真实位置更新。末次系数 SHA-256 为 `4899a44d59a3cb833601a2462c60220d2f2ab1f2a911acc62c0c2d98f61917c4`。各祖先身份和固定参考均随场记录。 [provenance.json](provenance.json) · [本次重建运行](https://github.com/Rogerhu12/math-research-public/actions/runs/46373430066)

## 振幅与误差

冻结末审对最终缩放后的系数独立复核六张原材料网格，最大值为 0.000686688341113052。第七张交错网用于位置搜索。该有限网峰值超过 $10^{-6}$。

原实体包 `e7ba78ba270dd485c687666c37b337a311241662a856ac19650b40bf9f2325a4` 包含 15 个全段位置张量，末场的六网物理验收回执为 `f726cbe2678a72969e779a27510ac3ed7465377bcf604dab270944639b6149b3`。2026 年 11 月 30 日 16:24:42（Asia/Taipei；原日志为 08:24:42 UTC） 原 job 在联合闭盒覆盖第 20 步记录取消，第 21、22 步跳过。最后完成的一层为 $10\,240\times16\,384$，在所查的 3,098 个径向行中，993 行通过联合门，2,105 行仍需细分，后者中有 133 行的几何条件尚未核定。

已完成层的日志还给出一个较宽的相对 Gram 误差区间。末场在 $1280\times1024$ 网格径向行 $i=94$ 的有向点检的下界为 0.0006579333329895707。先前已通过的行均低于 0.0006958538181343053，最后完成层对所有其余行的最大上界为 0.0007293147397544208。两部分覆盖整座桥。保留供体的全域误差小于 $1.865606\times10^{-7}$，其余原有闭合块也有更小的界，因此整族可取 0.0007293147397544208 为较宽的度量上界。该上界高于直接父场有向下界 0.00069687220447。末场的全时 reach、光滑曲面直径及其连续握持比例仍待完整几何核验。可直接从下方端点 STL 核对本次显示网格的握持变化。 [原联合覆盖源码](https://github.com/Rogerhu12/math-research-public/blob/0bbb386e1531a504fc3a3d0c4a7b2da61d02c514/topics/visible-flexible-closed-surface/scripts/3f95_short_toroidal_composite_directed.cjs) · [有向 Gram 逐格计算](https://github.com/Rogerhu12/math-research-public/blob/0bbb386e1531a504fc3a3d0c4a7b2da61d02c514/topics/visible-flexible-closed-surface/scripts/3f95_short_toroidal_correlated_gram.cjs)

端点 STL 各含 28,536 个三角形，初末文件字节数分别为 1,426,884 和 1,426,884。两时刻共享 14,268 个材料顶点，其中 2,401 个属于 $H$。17 帧中这些顶点的坐标始终相同。 [网格与序列校验](render-report.json)

独立读回两个 STL，初帧多面体的顶点直径为 3.72312890。对每个端点的全部顶点查询另一端点整张三角网格，所得双向见证给出端点网格 Hausdorff 距离与这个初帧直径之比的数值下界约 0.22564702。这个值的对象是导出的多面体。 [逐向距离、最近点与文件哈希](mesh-diagnostic.json) · [端点与逐帧比较复核脚本](../mesh_diagnostics.py)

两组环面使用同一材料网格和握持坐标。逐一比较 17 帧的 242,556 个带标号顶点位置，有 64,600 个位置不同。欧氏距离最大为 0.00009814894，出现在初帧的第 8652 号顶点（编号从 0 起），全样本均方根为 0.00001359170。两组在 $H$ 上的坐标逐点相同。 [双环面逐帧坐标比较](../position-comparison.json) · [复核脚本的 compare 命令](../mesh_diagnostics.py)

通过 [定支重放入口](../probe_dispatch.py) 指定 `--branch 37adc-seven-grid`，再以 [完整位置重建程序](../rebuild.py) 核验固定度量、整条物理祖先链及末张量。完整求解环境与参数保存在原科学工作流中。 [冻结工作流](https://github.com/Rogerhu12/math-research-public/blob/84a5fbb7c1f5ec058d35bf98940eeac7acd05273/.github/workflows/3f95-visible-flex-toroidal-seven-grid.yml)
