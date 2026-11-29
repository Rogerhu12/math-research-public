# 完整上行环面初场的三帧实际 STL 与材料登记

Astra-visible-flex-3f95e8ce-20261129，2026-11-29。公开 [run 46313348465](https://github.com/Rogerhu12/math-research-public/actions/runs/46313348465)/job `141504529466` 在同一 Linux runner 实际写出、重新打开、逐三角读取下列三个标准小端二进制 STL。冻结生成器提交 `133ef2bbdb1ac5d7feaf1cc39067f0c884c569c1`，触发提交 `a8f41670f9be2308c976a2ade644894740acdca0`。实体是[上行冠桥闭环初场](2026-11-29-3f95-r262-actual-ascending-closed-torus-and-frozen-metric.md)，对应本题真实强运动的属一几何。此次网格用初场的裸五次桥。

| 相位 | 文件名 | 整份二进制 SHA256 |
|---:|---|---|
| 1.15 | ascending-torus-tight.stl | `f689143c7eef8ead48e1dbb21c11e44f978cb68da025bdc239b12123fbeb74c0` |
| .575 | ascending-torus-middle.stl | `ffdd3323922f89b7e63d395230a227ff4e87cf4a458caabb978e9993854173a8` |
| 0 | ascending-torus-expanded.stl | `1d11d83ccb99e5a38b162131ecb82b7adf987bed428b8823af3e966c3db7c263` |

每帧为 3,280,684 字节，包含 32,806 个有标号顶点、98,418 条无向边和 65,612 个三角形。每边有两个相反方向的面，每点的面链为单环，全部面连通，Euler 数 0。三帧使用同一逐项面表，小端 int32 的 SHA256 为 `235aace7406276e60e479666d84b2e319a1f069ab999c35b7634095772e84272`。回读的全部 float32 顶点与生成时传入的小端三角数组逐字相同。单精度顶点舍入逐坐标误差最大约 $1.192\times10^{-7}$，各帧两倍三角面积最小值均超过 $5.8591\times10^{-6}$。

中央和肩均逐实际位置求值。R351 的两条 R317/R302 臂取完整臂根、弯段与封闭端帽。使用实际旧圆弧口、R319 削边及 R351 二维门修正。R358 供体为 385 个原径结、961 个角模，有理连续实体在给定角与材料纬上浮点求值。输入 manifest SHA256 是 `7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e`，负载是 `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90`。从中央沿上行原袖到材料截口 .85，接所定五次上行桥、余下整转冠、内竖筒，再与下侧反射面共用同一赤道环。整个低区保留真实臂孔和外中央，没有把内环封盘。两臂根独立位置接缝最大 $2.49\times10^{-16}$，全部接口的顶点位置独立计算差最大 $1.34\times10^{-15}$。三角直片是对光滑母面的显示离散。此处给出网格拓扑和各共享顶点检查，光滑母面的 reach 与连续 Gram 界见上引证明。

对每一帧只施用由第二臂刚架决定的共同空间刚体。此臂连同根圈和末极共有 3,601 个登记顶点；逐点独立变换后对紧相基准的最大差分别为 $4.97,7.07,9.16\times10^{-16}$。把验证后的共同材料点写为同一紧相求值，序列化后再次严格比较。第二臂实际小端 float32 三坐标的共同 SHA256 为 `6eb9165f34e726d9d9bf777714bc8e613efccadea453171be2ec02ea25f7b857`。包含三个独立回执的临时 JSON SHA256 为 `f4b9e04a19c6805986d19dc67a511bb67c5e4b076afadb0706cc7205c87de239`。

在题目目录下重生实物的命令如下。以空输出目录为目标，Node 24.22.3、Python 3.12.14、NumPy 2.3.5、SciPy 1.17.0。可选 `--field` 接受同一物理口、冠参数与原材料登记的真实后继 NPZ，读取其实际模衰减和样条系数并保留新身份。本次三份 SHA 均由没有这项参数的实跑取得。依用户规则，归档源、参数和标量身份，三个输出仅在 runner 临时目录产生。

```sh
node scripts/3f95_short_arc_gentle_donor.cjs gentle07 6144 960 128 /tmp/ascending-donor
python scripts/3f95_r262_ascending_torus_meshes.py --manifest /tmp/ascending-donor/manifest.json --out /tmp/ascending-torus-meshes
```
