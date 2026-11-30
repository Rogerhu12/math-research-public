# R373 ascending crown | c4b3 + 97ee

真实连续族的17个相位样本。所有图使用同一相机和原定义的握持坐标系，深色臂是逐点固定的H。

[静态三时刻图](surface.png) · [自包含动画](animation.html) · [t=0 STL](t0.stl) · [t=1 STL](t1.stl)

动画需下载后在浏览器打开；播放只用实际求值的17帧，不在两个端点间插值。STL为采样三角网格，并非对原光滑曲面的精确表示。

完整输入和指标见 [provenance.json](provenance.json)，网格闭合、H不动、文件SHA和大小见 [render-report.json](render-report.json)。

## 源码与复现

R373 的原科学运行在提交 `77dd03521454f34d2d34e00fef27d042c91b4ff6` 上生成并验证了这条连续族。渲染在提交 `9547a32e38e92a0bcaefdf76531df92f82aa3111` 的完整课题快照上重建同一位置场，核对档案和系数的 SHA-256，再取 $t=k/16$、$k=0,\ldots,16$。每帧用 $\eta=1.15(1-t)$ 独立求值。深色的 $H$ 是完整第二臂，从圆形臂根、肩、弯段延伸到圆头。时间零对应紧相。 [原 run 46353209359 / job 141631212721](https://github.com/Rogerhu12/math-research-public/actions/runs/46353209359/job/141631212721) · [重建 run 46371838297 / job 141690276314](https://github.com/Rogerhu12/math-research-public/actions/runs/46371838297/job/141690276314)

完整上行桥在原 960 模供体和原角架上求和，$X=X_{\rm original}+W_{32,\mathtt{c4b3}}+W_{64,\mathtt{97ee}}$。下表路径从课题目录 `topics/visible-flexible-closed-surface/` 起算。 [固定重建源码树](https://github.com/Rogerhu12/math-research-public/tree/9547a32e38e92a0bcaefdf76531df92f82aa3111/topics/visible-flexible-closed-surface)

| 重建步骤 | 固定快照中的脚本与数据 |
|---|---|
| 重生 R358 有限供体，恢复真实 8 跨初场 | `scripts/3f95_short_arc_gentle_donor.cjs`，参数 `gentle07 6144 960 128`，随后执行 `scripts/3f95_r262_ascending_selected_replay.py` |
| 从 8 跨准确插结到 32 跨，复放 12 个原控制 | `scripts/3f95_r262_ascending_selected_32.py`，产出底座档 `c4b3713f`、系数 `3d2731f7` |
| 在该底座上复放 64 跨的四个原控制 | `scripts/3f95_r262_ascending_tail_continue.py` 的 `--replay-recipe` 读取 `notes/2026-11-30-3f95-r262-97ee-four-selected-controls.json`，`--steps 0` 表示不新增优化步。产出增量档 `97ee9065`、系数 `1aa1cc0d` |
| 接成完整闭环面并逐帧采样 | 本目录 `rebuild.py` 的 `Crown.bridge` 在底座物理位置上加入该增量。`scripts/3f95_r262_ascending_torus_meshes.py` 提供闭环面的中央带、两条臂、供体袖、冠、内赤道及原握持坐标架 |

从仓库内执行以下命令可将入口、相邻 `scripts/` 和控制记录同时钉在重建提交。原运行使用 Python 3.12.14、NumPy 2.3.5、SciPy 1.17.0、mpmath 1.3.0 与 Node.js 24.22.3。原档及系数校验通过后，输出包含 17 帧坐标、相同三角连接、$H$ 标签和时间的 `geometry.npz`。文件完整 SHA-256 见 [provenance.json](provenance.json)。

```sh
repo=$(git rev-parse --show-toplevel)
topic=topics/visible-flexible-closed-surface
render_root="$topic/Astra-render-5240f468-20261130/renders"
mkdir -p "$repo/$render_root/crown/work"
snap=$(mktemp -d "$repo/$render_root/crown/work/replay.XXXXXX")
git -C "$repo" archive 9547a32e38e92a0bcaefdf76531df92f82aa3111 "$topic" | tar -x -C "$snap"
python "$snap/$topic/Astra-render-5240f468-20261130/renders/crown/rebuild.py" \
  --frames 17 --shared-work "$snap/work" --output "$snap/output"
```

## 连续误差与显示精度

$D$ 是完整紧相曲面的直径。R373 保持的严格几何下界为 $\delta_{\rm hold}/D>83213/375900>0.22137004$。对固定完整目标 $g_{\rm asc,0}$，包含剪切的全域归一 Gram 误差满足 $0.025883743200509186\leq\mathcal E_g\leq0.031579263213909484$。下界取自校正保持原值的材料纬圈，上界覆盖全部材料点与相位。该误差仍高于 $10^{-6}$。 [R373 原结果](../../../results/R373-actual-additive-crown-descent-and-complete-strong-geometry.md) · [初相直径与严格比值](../../../results/R366-three-actual-closed-toroidal-families.md)

在 $t=0,0.5,1$ 的采样中，从双精度顶点坐标转换为 STL 的 `float32` 时，最大单坐标舍入量为 $1.192\times10^{-7}$ 以内（原空间单位）。已发布两端 STL 逐三角回读，顶点坐标与相应 `float32` 样本逐位相同。上述数值只衡量坐标转换。三角片与两采样点之间光滑曲面的 Hausdorff 逼近误差尚无全局界。 [源采样记录](provenance.json) · [最终文件回读](render-report.json)
