# Strong branch | b02ccbaa, g = 2d9f9774

真实连续族的17个相位样本。所有图使用同一相机和原定义的握持坐标系，深色臂是逐点固定的H。

[静态三时刻图](surface.png) · [自包含动画](animation.html) · [t=0 STL](t0.stl) · [t=1 STL](t1.stl)

动画需下载后在浏览器打开；播放只用实际求值的17帧，不在两个端点间插值。STL为采样三角网格，并非对原光滑曲面的精确表示。

完整输入和指标见 [provenance.json](provenance.json)，网格闭合、H不动、文件SHA和大小见 [render-report.json](render-report.json)。

本次重建运行：[Actions 46372104906](https://github.com/Rogerhu12/math-research-public/actions/runs/46372104906)；源码提交：1554dd999b904f8e0c44b1d5ebde80df56ade0f9。

## 真实曲面与握持幅度

这四件展示文件共同取自 R327 原长臂闭曲面。两条弯臂的末直段弧长分别为 $1.15$ 和 $1.05$。中央带上下两侧各经过短领和完整桥面，连接至自己的 R329 M15 填盘。握持区 $H$ 为第二臂从平面根圆到末帽极点的整个材料表面，包含全部经线段和整个圆周。以该臂的解析刚架为坐标，初相为 $\eta=1.035$，各展示帧取 $t=k/16$、$\eta=1.035(1-t)$。17 帧的 2,401 个握持顶点逐点一致。[R327 原臂与中央带](../../../results/R327-material-unit-curvature-and-complete-two-arm-window.md) · [本次逐帧取样程序](rebuild.py)

以完整紧初相直径 $D=\operatorname{diam}F_0(M)$ 归一化。原双臂的扩相见证距整个紧相像大于 $0.7733594$，而 $D\le3.759$，故握持坐标中的 Hausdorff 变化满足 **$\delta_{\rm hold}/D>0.20573$**。同一见证体系还给出 $\operatorname{diam}H/D>0.38828$ 和 $\delta_{\rm E}/D>0.06079$，后者允许对齐时使用反射。这些数值是光滑族的严格下界。[R340 的直径和距离见证](../../../results/R340-complete-initial-diameter-and-relative-thickness-budget.md) · [本支实际输入和桥面几何认证](../../../notes/2026-11-30-3f95-strong-six-complete-positions-on-2d9f.md)

## 原科学来源与误差

原科学提交为 `9325f0563c7193430c038175ebf45067763282dd`。run 46337706569 的 job 141581772703 在同一冻结参考上先接受两步 96 跨位形更新，准确插结后又接受四步 192 跨更新。本次由原日志重放六组控制并逐步核对 SHA-256。`2d9f9774` 标识桥的冻结参考；完整度量还包含原中央带、双臂、短领与两张填盘自身的规定度量。[原科学 job](https://github.com/Rogerhu12/math-research-public/actions/runs/46337706569/job/141581772703) · [固定版本的求解器目录](https://github.com/Rogerhu12/math-research-public/tree/9325f0563c7193430c038175ebf45067763282dd/topics/visible-flexible-closed-surface/scripts) · [六组原控制](controls.json)

具体源文件分工如下。

- 产生领、盘、种子和背景，并重放每个已接受的物理方向。[3f95_strong_99958_replay.py](https://github.com/Rogerhu12/math-research-public/blob/9325f0563c7193430c038175ebf45067763282dd/topics/visible-flexible-closed-surface/scripts/3f95_strong_99958_replay.py) · [3f95_strong_99958_green_controls.py](https://github.com/Rogerhu12/math-research-public/blob/9325f0563c7193430c038175ebf45067763282dd/topics/visible-flexible-closed-surface/scripts/3f95_strong_99958_green_controls.py)
- 将同一粗场准确嵌入细空间，并为选定末场计算连续全桥 Gram 区间。[3f95_strong_99958_exact_nesting.py](https://github.com/Rogerhu12/math-research-public/blob/9325f0563c7193430c038175ebf45067763282dd/topics/visible-flexible-closed-surface/scripts/3f95_strong_99958_exact_nesting.py) · [3f95_strong_99958_whole_manifest.py](https://github.com/Rogerhu12/math-research-public/blob/9325f0563c7193430c038175ebf45067763282dd/topics/visible-flexible-closed-surface/scripts/3f95_strong_99958_whole_manifest.py)

| 原科学对象 | SHA-256 |
|---|---|
| 完整桥的冻结参考 | `2d9f977409cb05cb7c4e91ac0dccdb6b7476e13b1af783653e4e46ea27c2938c` |
| 末位置场 | `b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4` |
| 末场自身的完整桥面几何回执 | `085cea1b88d41abc9f7f8ec785bee52d64c1bf7e37abc124d8db9026e7f09c14` |
| 末场全桥连续 Gram 误差回执 | `a604b172422d5ec55dc83340f33d0f5714f26859d70856bac125698edc77f2c1` |

共同度量误差取所有材料点、所有时刻上 $g^{-1/2}((DF_t)^\top DF_t-g)g^{-1/2}$ 的算子范数上确界，包含剪切项。五张有限网格的最大实测值为 $0.0003249880267306088$。全域区间证书给出 **$0.0003273960925193954\le\varepsilon_g\le0.005879770096416683$**。桥部控制这个区间，短领误差小于 $1.030\times10^{-7}$，M15 填盘误差小于 $4.334\times10^{-12}$，中央带和双臂自身全时等距。因此这个强幅度族在同一度量上的误差仍高于 $10^{-6}$ 的完成标准。[求解与区间证书记录](../../../notes/2026-11-30-3f95-strong-six-complete-positions-on-2d9f.md) · [各材料块和原始文件身份](provenance.json)

显示盘的平均物理高度另有小于 $9.4913\times10^{-6}$ 个坐标单位的梯形积分离散误差项。完整三角网格对光滑曲面的 Hausdorff 采样误差仍未获全域认证。渲染回执中的 Float32 附加误差为零，因为 STL 和动画保存的正是已取整的显示顶点。[显示高度误差的范围和推导](display-quadrature.md) · [渲染回执](render-report.json)
