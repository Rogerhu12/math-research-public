# 从零幅往哪边走会降能？

在各件共同零幅场上，把两个谐波反力 $(p,q)$ 沿指定射线投影。以从零**增大** $C$ 为正，已松弛截面的能量一阶变化率估计为 $r_\alpha=p\cos(2\alpha)+q\sin(2\alpha)$，单位 N。两谐波固定时，六件原场的其余允许方向均通过双源正定判别。

| 保留的控制 | H150、0.6 mm 的 G5 读数 | 六件原场在当前精度下的局部判别 |
|---|---:|---|
| 0° | −8.75737 N | 增幅即降能 |
| 30° | −4.37869 N | 增幅即降能，离开零端可到低幅谷 |
| 45° | 松弛径向刚度 +1.00845 N/mm | 谷底与零端未分辨 |
| 60° | +4.37868 N | 单边极小 |
| 90° | +8.75737 N | 单边极小 |
| 两项都放开 | $p<0$ | 朝自然 A 的谐波方向即降能，未达驻点，不能归为鞍点 |

0°、30°、60°、90° 的 24 个投影，G3→G5 符号相同，最大相邻差低于 .000000155%。45° 正好投影到很小的 $q$，原固定控制方向的一阶读数受未消尽的截面余力影响。该角沿用[截面消元后的力和刚度](free_section_stiffness_and_local_barrier_rates_4f20805d.md)，不能只看 $q$ 的符号。

二次谐波为零并不规定其余材料点。以上各件零幅场按自然 A 面积加权、同材点刚体配准后，与 B 的 G5 中面 RMS 距离为 4.94–45.30 µm，H150、0.6 mm 为 34.73 µm。稳定性判断只针对这些零幅场。

工程目录执行 `python scripts/zero_ray_signs_4f20805d.py` 得[六件读数](../results/zero_ray_signs_4f20805d.json)。[脚本](../scripts/zero_ray_signs_4f20805d.py)核[原运行及哈希](../parameters/free_section_stiffness_and_local_barrier_rates_4f20805d.json)，使用 [canonical_two_reactions_N](../scripts/amplitude_branch_source_levels_4f20805d.py) 及 B_registered_rms_mm。这里比较同一场的两级积分。
