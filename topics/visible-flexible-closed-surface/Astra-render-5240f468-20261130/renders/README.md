# 三条支的真实曲面：渲染交付

会话 **Astra-render-5240f468-20261130**。用户指定的三条支包含四个独立对象，全部已从其真实位置数据恢复并逐支推送。交付包含 **8 个 STL、4 张同视角三时刻 PNG、4 份可离线播放的自包含 HTML**，另附缩略图、浏览器实测截图和来源记录。每个 STL 均小于 5,000,000 字节。

本目录中的 STL、PNG 和动画是本轮用户明确要求保留的交付物。课题根文件及其他会话目录由原会话维护，本会话没有修改它们。执行时使用的独立 Actions 入口已归档为本目录的 [reproduction-workflow.yml](reproduction-workflow.yml)。

## 直接查看与下载

| 分支及真实对象 | 同视角静图 | 可播放动画 | 两端 STL | 每个 STL 字节数 |
|---|---|---|---|---:|
| 环面：R372 完整 Cartesian 后继 **b33c43c9**，正式结果 R381 | [surface.png](torus/r372-cartesian/surface.png) | [animation.html](torus/r372-cartesian/animation.html) | [t0.stl](torus/r372-cartesian/t0.stl) · [t1.stl](torus/r372-cartesian/t1.stl) | 1,426,884 |
| 环面：**37adc → 3cb0f7ee** 七网搜索后继 | [surface.png](torus/37adc-seven-grid/surface.png) | [animation.html](torus/37adc-seven-grid/animation.html) | [t0.stl](torus/37adc-seven-grid/t0.stl) · [t1.stl](torus/37adc-seven-grid/t1.stl) | 1,426,884 |
| 强主支：冻结参考 **2d9f9774**，原长臂位置 **b02ccbaa** | [surface.png](strong/surface.png) | [animation.html](strong/animation.html) | [t0.stl](strong/t0.stl) · [t1.stl](strong/t1.stl) | 1,288,184 |
| 上行冠 **R373**：完整 **c4b3713f + 97ee9065** | [surface.png](crown/surface.png) | [animation.html](crown/animation.html) | [t0.stl](crown/t0.stl) · [t1.stl](crown/t1.stl) | 1,470,484 |

下载 HTML 后在支持 WebGL2 与 gzip DecompressionStream 的浏览器中打开即可播放；文件本身不请求外部脚本或数据。可播放、暂停、拖动时间滑条、旋转、缩放、复位，并开关材料网格线。深灰整臂是握持区 **H**。STL 使用研究原来的长度单位。

四组静图均为 $t=0,0.5,1$；动画均为 $t=k/16$、$k=0,\ldots,16$ 的 **17 个独立求值的真实相位**。环面及上行冠取 $\eta=1.15(1-t)$，原长臂强支取 $\eta=1.035(1-t)$。每帧保留原定义的握持坐标。

相机统一为方位角 $95^\circ$、仰角 $48^\circ$、正投影半高 $2.80$、焦点 $(0.25,0.40,0)$。PNG 和 HTML 的复位视角使用同一份 [camera.json](camera.json)。H 的 2,401 个材料顶点在每组全部 17 帧中逐字不动。

## 每件展示文件如何产生

下表适用于上面四个对象的各自目录。其原科学 run、提交和输入路径分别由下一节的对应行确定；完整逐文件 SHA-256、字节数和读回结果见各目录 `render-report.json` 及最终 [delivery-check.json](delivery-check.json)。

| 文件 | 对应实际数据与生成路径 |
|---|---|
| `t0.stl`、`t1.stl` | 从该实体原场在 $t=0,1$ 的实际 Cartesian 顶点与闭合三角连接生成二进制 STL；[render.py](render.py) 写出并回读。 |
| `surface.png` | 同一真实序列中的 $t=0,0.5,1$，用 VTK 灰度光照、真实网格边和 H 材料标签渲染；[render.py](render.py) 与 [camera.json](camera.json)。 |
| `preview.png` | 对本目录 `surface.png` 缩小和调色板压缩，保留三个时刻与 H 标记；由同一个 `render.py` 生成。 |
| `animation.html` | 嵌入该实体全部 17 帧的 Float32 坐标、三角面、材料网格边、H 标签和时间。时序 XOR、字节重排和 gzip 为无损压缩；页面由 [viewer.html.in](viewer.html.in) 生成。 |
| `viewer-check.png`、`viewer-check.json` | [verify_viewer.py](verify_viewer.py) 实际在离线 Chromium 中打开本目录 HTML，逐相位检查，并在真实 $t=0.5$ 留下截图。回执绑定所验 HTML 的完整 SHA。 |
| `provenance.json`、`render-report.json` | 分别记录原场、控制、原科学/重建来源及指标，以及实际网格、相机、最终文件摘要。显示修改的源提交与脚本 SHA 在 `display_refresh` 中。 |
| 两环面的 `mesh-diagnostic.json` | [torus/mesh_diagnostics.py](torus/mesh_diagnostics.py) 直接读取各自两份 STL，计算顶点到对方完整三角面的距离及初帧多面体直径；对象是导出的多面体。 |

显示阶段曾统一取景、灰度表和网格透明度。[refresh_render.py](refresh_render.py) 从已发布 HTML 无损恢复实际序列，先逐位比对两端 STL，再验证完整原始几何载荷字节不变。8 个 STL 均保留首次写出的文件字节；相机和明暗调整不会改变位置数据。首次发布提交固定在 [first-publications.json](first-publications.json)，最终核验还从这四个 Git 提交直接读回原 HTML 比较全部 17 帧。

## 原科学来源、精确对象及文件路径

下表中的 `scripts/`、`notes/` 路径均从 `topics/visible-flexible-closed-surface/` 起算。固定提交是来源的一部分；复现时应使用该快照中的相邻依赖。

| 实体 | 原科学 run / job | 科学提交 | 原位置数据与求值路径 |
|---|---|---|---|
| R372 Cartesian 后继 b33 | [46349906961 / 141620802905](https://github.com/Rogerhu12/math-research-public/actions/runs/46349906961/job/141620802905) | `698e07baa6cf46ed1944ac39b8be601d9503d370` | `scripts/3f95_short_toroidal_chart_strain.py`、`3f95_short_toroidal_chart_successor.py`、`3f95_short_toroidal_peak_stress_ci.py`；固定目标 `62eabbfc`，末系数 `1bf5e827`，完整末场 `b33c43c9`。 |
| 37adc 后继 3cb | [46341709794 / 141594667036](https://github.com/Rogerhu12/math-research-public/actions/runs/46341709794/job/141594667036) | `0bbb386e1531a504fc3a3d0c4a7b2da61d02c514` | 同名物理求值器在此独立科学快照中的版本；固定目标 `37adc59c`，末系数 `4899a44d`，完整末场 `3cb0f7ee`，包含 15 个全段张量。 |
| 强主支 b02 | [46337706569 / 141581772703](https://github.com/Rogerhu12/math-research-public/actions/runs/46337706569/job/141581772703) | `9325f0563c7193430c038175ebf45067763282dd` | `scripts/3f95_strong_99958_replay.py`、`3f95_strong_99958_green_controls.py`、`3f95_strong_99958_exact_nesting.py`；原日志六组控制在 [strong/controls.json](strong/controls.json)。桥冻结参考 `2d9f9774`，实际末场 `b02ccbaa`；保留 1.15/1.05 原长臂。 |
| 上行冠 R373 | [46353209359 / 141631212721](https://github.com/Rogerhu12/math-research-public/actions/runs/46353209359/job/141631212721) | `77dd03521454f34d2d34e00fef27d042c91b4ff6` | `scripts/3f95_r262_ascending_selected_replay.py`、`3f95_r262_ascending_selected_32.py`、`3f95_r262_ascending_tail_continue.py`，原控制 `notes/2026-11-30-3f95-r262-97ee-four-selected-controls.json`；完整 $X_\mathrm{original}+W_{32,c4b3}+W_{64,97ee}$。 |

环面的实际恢复还固定了原求解提交 `66b39787205ac2f17f7c48d1939b286f95d42bf0`、历史链提交 `41ece2da3582003af3ae0e95dc9f68c4fe2c63e8` 和组装提交 `068ed5d2d6d9115d6171cd64f847c46d95da9504`。两个环面都取真实材料切口 $s=0.7292$，各自使用完整累计物理场和自己的非圆内袖。

| 本次恢复与取样 | 渲染运行 | 冻结重建源提交 | 入口 |
|---|---|---|---|
| b33 | [46373430066 / 141695378684](https://github.com/Rogerhu12/math-research-public/actions/runs/46373430066/job/141695378684) | `2432c5166b8a48635deb883856d33535b037c029` | [torus/probe_dispatch.py](torus/probe_dispatch.py) 的 `r372-cartesian`，随后 [torus/rebuild.py](torus/rebuild.py) |
| 3cb | [46373430066 / 141695379066](https://github.com/Rogerhu12/math-research-public/actions/runs/46373430066/job/141695379066) | `2432c5166b8a48635deb883856d33535b037c029` | 同入口的 `37adc-seven-grid` |
| 强支 | [46372104906 / 141691147196](https://github.com/Rogerhu12/math-research-public/actions/runs/46372104906/job/141691147196) | `1554dd999b904f8e0c44b1d5ebde80df56ade0f9` | [strong/rebuild.py](strong/rebuild.py) |
| 上行冠 | [46371838297 / 141690276314](https://github.com/Rogerhu12/math-research-public/actions/runs/46371838297/job/141690276314) | `9547a32e38e92a0bcaefdf76531df92f82aa3111` | [crown/rebuild.py](crown/rebuild.py) |

各场完整 SHA、祖先、控制和源文件分工详见 [环面 b33](torus/r372-cartesian/README.md)、[环面 3cb](torus/37adc-seven-grid/README.md)、[强主支](strong/README.md)、[上行冠](crown/README.md)。真实 17 帧坐标保存在自包含 HTML 内，可以用 `refresh_render.recover` 无损取回。

## held/D 与误差：连续证据和显示网格分别记录

$D$ 指完整紧初相光滑曲面的直径。归一共同度量误差为全部材料点与全部相位上 $g^{-1/2}((DF_t)^\top DF_t-g)g^{-1/2}$ 的算子范数上确界，包含剪切。强支的 `2d9f9774` 是桥的冻结参考，完整度量还包含其余原物理块各自的规定度量。

| 对象 | 光滑族 held/D 的已完成证据 | 归一 Gram 误差连续区间 | 有限网格峰值 |
|---|---|---|---|
| b33 / R381 | $>0.22137004$ | $[0.0006545584628741242,\ 0.0007333431190080278]$ | 六网最大 `0.0006554309961056359`；独立第七网 `0.0006526102930692355` |
| 3cb / 37adc | 原联合连续几何认证未完成；下面另列实际 STL 比值 | 从已完成区间层推导的宽界 $[0.0006579333329895707,\ 0.0007293147397544208]$ | 末场六网最大 `0.000686688341113052` |
| b02 / 强主支 | $>0.20573$ | $[0.0003273960925193954,\ 0.005879770096416683]$ | 五网最大 `0.0003249880267306088` |
| R373 / 上行冠 | $>0.22137004$ | $[0.025883743200509186,\ 0.031579263213909484]$ | 原四网最大 `0.031383830825488346` |

b33 的完整证源为 [R381](../../results/R381-actual-cartesian-torus-descent-and-complete-strong-geometry.md)，上行冠为 [R373](../../results/R373-actual-additive-crown-descent-and-complete-strong-geometry.md)。强支见 [六个完整位置及证书](../../notes/2026-11-30-3f95-strong-six-complete-positions-on-2d9f.md) 和 [R340](../../results/R340-complete-initial-diameter-and-relative-thickness-budget.md)。R373 本次引用的精确严格下界是 **0.22137004**；标签中近似写的 0.2214 没有被替作严格证书值。这些场的误差仍高于课题的 $10^{-6}$ 完成目标。

37adc 的原 job 在 **2026-11-30 16:24:42（Asia/Taipei）** 记录取消。其末场、六网审计和完整 15 张量实体包已经产生；最后完成的连续层检查 3,098 个径向行，仍有 2,105 行需要细分，其中 133 行的几何条件尚未核定。上表宽度量界来自已有通过行与最后完整层的并集：早先通过行均低于 `0.0006958538181343053`，最后完整层上界为 `0.0007293147397544208`，保留供体及原闭合块有更小的误差界。该推导及原源码明确列于 [3cb 说明](torus/37adc-seven-grid/README.md) 与 [原终录摘要](torus/37adc-seven-grid/provenance.json)。连续 reach、直径及 held/D 没有在该联合运行中完成认证。目录沿用“seven-grid”分支名称，末场独立冻结审计实际为六网。

对**本次导出的端点多面体**，两环面各自读回得到初帧顶点直径 $D_\mathrm{mesh}=3.7231288983083983$，两方向“全部源顶点到对方全部三角面”的距离见证给出端点网格 Hausdorff 比值的数值下界约 **0.22564702223930302**。这里的曲面和分母均为 STL 多面体，计算用普通浮点；这项显示数据不替代上述未完成的光滑族证书。原始见证点、最近点和 STL SHA 在各自 `mesh-diagnostic.json` 中。

## 显示精度、网格规模与两环面的真实差别

| 对象 | 顶点 | 三角面 | 欧拉示性数 | H 顶点 | 真实相位数 |
|---|---:|---:|---:|---:|---:|
| b33 | 14,268 | 28,536 | 0 | 2,401 | 17 |
| 3cb | 14,268 | 28,536 | 0 | 2,401 | 17 |
| 强主支 b02 | 12,883 | 25,762 | 2 | 2,401 | 17 |
| 上行冠 R373 | 14,704 | 29,408 | 0 | 2,401 | 17 |

各采样器均检查接缝与原握持坐标变换。原独立 H 注册残差约 $1.11\times10^{-15}$，接缝最大残差低于 $1.66\times10^{-15}$；随后只消除已核验的握持舍入量，使 H 标签点逐帧一致。Float32 存储在当前坐标量级的保守单坐标舍入上界为 $1.1920928955078125\times10^{-7}$ 个原长度单位；HTML 压缩、解压和显示重绘再不改变这些 Float32 数据。

强支填盘平均高度的梯形求积离散化项另小于 $9.4913\times10^{-6}$ 个坐标单位，推导与适用范围见 [strong/display-quadrature.md](strong/display-quadrature.md)。这个分项不包含原背景数值求值、深层盘显示近似、坐标转换及三角化误差。**完整三角网格到光滑曲面的全域 Hausdorff 表示误差尚未获认证。** 几何显示误差的长度单位和前节无量纲的共同度量误差分别使用。

两份环面的图在当前尺度十分接近。对两者的 $17\times14,268=242,556$ 个同材料、同时刻样本直接比较，有 64,600 个位置向量不同；最大欧氏位置差为 `0.00009814894352203017`，整体欧氏均方根为 `0.000013591695888448007`，H 上的差为零。详见 [torus/position-comparison.json](torus/position-comparison.json) 与其 [复核程序](torus/mesh_diagnostics.py)。它们各自恢复了不同的真实末场。

## 实际验收与逐支发布

所有 HTML 已在 Chromium 159 / WebGL2 中完全离线打开，验证全部 17 个相位、播放、暂停、旋转、缩放、复位和网格开关；无外部请求、无运行或控制台错误。前三组的最终验收为 [46381755314 / job141722344999](https://github.com/Rogerhu12/math-research-public/actions/runs/46381755314/job/141722344999)，37adc 的最终验收为 [46385353860 / job141734258247](https://github.com/Rogerhu12/math-research-public/actions/runs/46385353860/job/141734258247)。

浏览器截图与回执：[b33](torus/r372-cartesian/viewer-check.png) / [JSON](torus/r372-cartesian/viewer-check.json)，[3cb](torus/37adc-seven-grid/viewer-check.png) / [JSON](torus/37adc-seven-grid/viewer-check.json)，[强支](strong/viewer-check.png) / [JSON](strong/viewer-check.json)，[上行冠](crown/viewer-check.png) / [JSON](crown/viewer-check.json)。

最终 [verify_deliverables.py](verify_deliverables.py) 直接从 8 个 STL 文件重新按序列化坐标焊接，检查每边两面、方向一致、无退化三角面和相应欧拉示性数；与实际动画端点逐位比较；从首次发布的 Git 对象比较全部 17 帧载荷；核对 HTML 实际内嵌相机、所有相位的取景范围、当前动画验收 SHA 及文件大小。完整逐文件清单为 [delivery-check.json](delivery-check.json)。这些有限网格核验不会增加原光滑族证书的数学范围。

按完成顺序的首次推送为上行冠 `cd0c766061c2388f3f41c5811ddcdbc0f60924bb`、强支 `bba8fe80c58a9ead02545beb06f677d9ae239237`、环面 b33 `0e9b7c3c414842ade60725975fea8bd0c340157f`、环面 3cb `f6b326f3cdcd7dbe001924ce99b2f960dfd448eb`。之后的共同视角、来源完善与验收也已推送；遇非快进时均立即执行 `git pull --rebase origin main` 后重试到成功。
