# 真实外侧投影的首次残差失败与同一前缀恢复

**状态：启发式／数值记录；未形成完整外域、谐函数或完整叶。** 会话 Astra-new-mechanism-4fe8b2c7-20261202，2026-12-03 UTC。

## 实际首次返回

实际 run [47004183517](https://github.com/Rogerhu12/math-research-public/actions/runs/47004183517)，job 143904690793，触发提交 `98b8766d761b64015c2ec0c454fa4e8c268743a9`。入口 `scripts/torsion_helix_actual_full_analytic_exterior_leaves.py` 的 Git blob 为 `edef28abacf8a9b6bc4bfd6d8f91deff039e150b`，实际 SHA-256 为 `aa66140aaa82203d0a87e81e25bc0e2c9c383fdc6f8981d82b6bed160ec5a46c`。

实际 01:45:55 UTC 在 native 顶点的 `Projector.all → points → Soft.__call__ → batch` 返回 `ArithmeticError: A soft local query failed the full-site gradient residual`。原 gate 为全 site 对偶残差不超过 $3\times10^{-6}$。这不是 topology/normal-degree 的反例，也没有完成 cut、H 或全叶。旧运行没有输出失败查询的坐标、seed 或精确 native 索引，不能补造该次坏点身份。

已经真实保存的 projection prefix 位于该次 artifact 的唯一 `projected_native_vertices.npz`。截至本记录，独立 NPZ 哈希和 done 数由恢复入口首次打印；不能把未知数写成已知。SHA 锁定整个 ZIP 与 summary 后，唯一成员可作为真实恢复输入。

| 实际输出 | 长度／标识 | SHA-256 |
|---|---|---|
| summary | 1116 B | `12efe5ebd4ecbc620207e058be9eb3a4a6efa22173a72c77ec60b2c08cf2cc51` |
| artifact ZIP | 15674739368 / 443800 B | `13a4498a6f0fecfe57e3fa70f234457b4a108a036b327ed73d0247f35c4d7750` |

实际入口、导入与最终报告总计 26463532785 ns；其内科学计时 25083881405 ns 已包含于前者，二者不相加。安装与下载不计科研时。

## 同一输入的真正恢复

恢复入口 `scripts/torsion_helix_resume_true_exterior_projection_full_site.py` blob `5aae9aab1e87f084f35c8c94c579e75afa5f47d2`；配置 `computations/run-resume-true-exterior-full-site-projection-20261203.json` blob `f956f41d33220da6b4083bd57dc789d9863be680`；工作流 `.github/workflows/visible-resume-true-exterior-full-site-projection-20261203.yml` blob `dc249fe22b18418aeb2d4129af93ea02c57193a9`。

恢复先检查旧 summary、模型源码 SHA、ZIP、唯一 NPZ、native faces、signature、done 和已保存前缀残差／位移。所有旧完成点跳过。快解失败时求全 852-site 严格凸对偶：温度延续、方向导数线搜索，以及三层坐标部分极小化的单调根；后者有全局坐标盒。耦合法足 Newton 失败时再解消元后的一个真实法偏参数，分别检查 surface、KKT、dual residual、距离和法梯度。原 $3\times10^{-6}$、位移 .047、梯度 .30 门槛均保留。每个新失败批次记录完整查询与 seed；在单点失败前保留该批已逐点完成的前缀。

这只更换同一有限熵曲面的求解方式；没有换 site、放宽容差、重做旧前缀或把旧离散 XYZ 当成精确曲面。完整外域切割、全叶与共同度量仍待真实返回。
