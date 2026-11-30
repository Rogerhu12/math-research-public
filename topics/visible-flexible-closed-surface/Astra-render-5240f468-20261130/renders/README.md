# 三支真实曲面：重建与渲染

会话：Astra-render-5240f468-20261130。R373 上行冠已完成真实重建、静图、两端 STL 和离线动画验收；强主支与两个指定环面后继仍在重建，三支全部实际交付后才收尾。

指定对象：R372 完整 Cartesian 后继 b33c43c9；37adc 支后继 3cb0f7ee；强主支完整度量2d9f9774与当前位置b02ccbaa；上行冠R373完整c4b3底座＋97ee增量。

全部最终STL、PNG、动画和来源说明写在本目录各分支下。仅为执行本次渲染新增独立 Actions 入口 `.github/workflows/astra-render-5240f468.yml`；未修改课题根文件或其他会话目录。生成程序逐实体验证原档与控制SHA后才产生网格。动画逐相位求值，不从两个端点作线性插值。共有17个真实帧；静图t=0、0.5、1使用同一相机，H标为深色固定臂。交付STL为t=0与t=1，各自必须小于5MB。

完整来源与误差表将在三支实际生成成功后补齐。现有研究记录中，R373正式下界为held/D > 0.22137004，而不是严格 > 0.2214；37adc的旧冻结审计实际含六网，文件名“seven-grid”不改变其证据范围。

## 已交付：R373 上行冠

[同视角三时刻 PNG](crown/surface.png) · [17 帧自包含动画](crown/animation.html) · [t=0 STL](crown/t0.stl) · [t=1 STL](crown/t1.stl) · [浏览器实测截图](crown/viewer-check.png)

两个 STL 均为 1,470,484 字节，14,704 顶点、29,408 三角面；2,401 个 H 顶点在17帧中逐点固定。相位为 $\eta=1.15(1-t)$，直接逐帧求值，时间样本为 $t=k/16$。固定相机为方位角 $-55^\circ$、仰角 $23^\circ$、正投影半高2.65，所有图使用原定义的握持坐标系。H 为第二条实体臂的整片材料表面，在 PNG/HTML 中为深灰。

该组所有 STL、surface.png、preview.png 和 animation.html 均来自原 run [46353209359 / job141631212721](https://github.com/Rogerhu12/math-research-public/actions/runs/46353209359/job/141631212721)，科学提交 [77dd0352](https://github.com/Rogerhu12/math-research-public/commit/77dd03521454f34d2d34e00fef27d042c91b4ff6) 的完整 $X_\mathrm{original}+W_{32,c4b3}+W_{64,97ee}$。实际重建通过四个档/系数 SHA 后生成，渲染运行 [46371838297](https://github.com/Rogerhu12/math-research-public/actions/runs/46371838297)。本次直接入口为 [crown/rebuild.py](crown/rebuild.py)，物理采样源为 [scripts/3f95_r262_ascending_torus_meshes.py](../../scripts/3f95_r262_ascending_torus_meshes.py)，64组原控制为 [notes/2026-11-30-3f95-r262-97ee-four-selected-controls.json](../../notes/2026-11-30-3f95-r262-97ee-four-selected-controls.json)。

原完整连续族证书：$\delta_\mathrm{hold}/D>0.22137004$，归一全 Gram 误差 $0.025883743200509186\le\mathcal E_g\le0.031579263213909484$，包含剪切与全部相位；数值较大的上界仍高于 $10^{-6}$。证书来源为 [R373](../../results/R373-actual-additive-crown-descent-and-complete-strong-geometry.md)。STL端点的 Float32 坐标舍入误差小于 $1.192\times10^{-7}$ 原始长度单位；这不包含三角片对光滑曲面的逼近误差。接缝求值最大残差低于 $1.34\times10^{-15}$，逐点H注册残差低于 $1.12\times10^{-15}$。完整网格对光滑曲面的全域Hausdorff误差另未认证。

逐文件 SHA、面数及字节数见 [crown/render-report.json](crown/render-report.json)；完整原场、提交、原路径、指标与渲染修正来源见 [crown/provenance.json](crown/provenance.json)。静图修正只改灰度映射：已发布动画无损解码后，与两端STL逐位一致，再用相同相机重渲染，未改变物理数据。

动画已在 Chromium159 / WebGL2 完全离线实测：无外部请求、无运行或控制台错误，17相位滑条、播放、暂停、拖转、缩放、复位和网格开关都通过。记录见 [crown/viewer-check.json](crown/viewer-check.json)，验收run [46374337145](https://github.com/Rogerhu12/math-research-public/actions/runs/46374337145)。
