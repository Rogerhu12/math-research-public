# 补算205：握持前缀与原数值断点

会话Mech-q151-4f20805d-20261202。前批204公开提交 `32d05eaf87e0da736dbe789a7d2fcccbedc63323`、运行47526690887。几何、材料、Koiter壳与相邻2%门槛沿用。[本批输入清单](../results/source_receipts/public_batch_205_inputs_4f20805d.json)绑定以下全部文件、原工件及核验结果。

## 四个任务的执行

从本工程目录运行，TASK为本目录的绝对路径；CACHE、GRID和OUT分别是原几何工件、该任务格点和独立输出目录。恢复器先按既有目录取回原小记录，再校验绑定的Actions ZIP。数组和数值逆留在工件中，不进入Git。

### contact-H020-soft-sync-real-i4-G5-material-carry-to-first-return

```sh
python scripts/contact_190_compliant_chronological_archives_to_measured_return_4f20805d.py --registration "$TASK/parameters/contact_H020_soft_sync_first_cycle_from_natural_A_4f20805d.json" --registration-sha256 c7e8754ab5107fe49f55c0be754f4530bf2ea198facaaa6337017b80c379cbdc --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume "$TASK/parameters/contact_H020_soft_sync_190_original_archive_to_first_return_4f20805d.json" --resume-sha256 afb9efd9fec69d416e7924d6dd20c60d4bed71550690c14728e75c6f6df747ad
```

### contact-H080-soft-free-real-i10-G5-material-carry-to-first-return

```sh
python scripts/contact_190_compliant_chronological_archives_to_measured_return_4f20805d.py --registration "$TASK/parameters/contact_H080_compliant_free_first_return_phase_4f20805d.json" --registration-sha256 8251e6f4918b9396ff64dcd36eb159d5ec02aa811af873627b4d980f21fd3fe8 --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume "$TASK/parameters/contact_H080_soft_free_190_original_archive_to_first_return_4f20805d.json" --resume-sha256 32f9c033faf1e0193effb776c58b552c4a246772e38945c9a0c39a214539f425
```

### a30-connected-high-minimum-after-two-sections-G5-block480

```sh
python scripts/fold_a30_high_root_from_measured_G5_480_of_556_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --request parameters/fold_a30_high_amplitude_connected_root_from_measured_slopes_4f20805d.json --request-sha 4b7564957b233f2caf5025e26ea4d389d71926f9489358f4860029127b1a0bc1 --minutes 264
```

### H010-30deg-joint-wide-low-well-G3-at-95-with-own-current-gradient

```sh
python scripts/amplitude_H010_one_low30_joint_field_from_actual_iteration95_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --plan parameters/amplitude_H010_low30_joint_material_relaxation_4f20805d.json --plan-sha ce86aeeb09d73f60178e74ebafb0c6ab4cbe5176be96a221a0a2b13618649647 --minutes 266 --max-steps 200
```

## 两条手持历程

原运行47501539093的两个任务均已保留计算工件，随后小文件发布因工程容量门槛失败。205从原ZIP直接恢复，不假定未发布的run.json已经在main：

| 工况 | 原job | 原工件 | ZIP字节 | 原SHA-256 |
|---|---:|---:|---:|---|
| H150/.2，软指，同步端 |145616514870|15934774261|152808|`1b604f6687614a42c67cc50ef782da60196f78e26d8da313c94581569d950eef`|
| H150/.8，软指，自由端 |145616514890|15933979843|298034|`c1648883d7815040ea12729322c50f1ac76e14bc0a268123711e509df7ad0703`|

入口先逐一校验原模型、控制行、材料允许空间、全部已受理节点的位形与两根手指弹簧位移、源规则、约束余量、前驱关系、缓存梯度及实际待解候选。注册的5/11节点须由原pointer及节点正文同时确认；自然A计入节点数。随后输出 `actual_original_chronological_prefix_from_archive.json`，才继续自身序列。接触仍为原短轴侧片、法向单边、切向可滑，软指刚度与原模型相同。已有14条其他历程不重复启动。

仅将已经计算且属于本场的G5材料切线用作后续搜索预条件器，允许空间、源规则、前一受理位形与接触事件均须匹配。当前点的接触、约束、真实能量和梯度仍按原准则检查；该搜索矩阵不作变形稳定性的证据，也不为生成预条件器额外遍历壳积分。

## 30°高幅井和.1 mm低幅场

30°、厚.00365 mm的高幅分支先前已接受幅7.9319580472与7.7730692188 mm两个截面。第三截面幅7.2675256742 mm，真实场SHA-256为 `55c4b761d8ae771c27ec3f3609f400bed9b4f9418642561f73ba62836e2e8a9b`，G3的328块已齐，G5保有480/556块。新入口恢复原索引、块与本场检查点，只积余下76块及以后需要的新场，不复算完整截面。其井位置和井能尚未受理，因此本厚度的井鞍势差仍为null。

H150/.1、固定30°且放开瓣幅的3735坐标联合场在原第95步仍有G3余力1.0624471455×10⁻⁴，高于2×10⁻⁵。继续使用本场 `202c7008a0bc17e81c2f8a8d050851f2a9b6547defdde6940954394a2375f0bc`、实际梯度 `514570a5aa8c41a1e3f59c75d5e1a0d4ce7e56a0dafcd4e62339ee00ad74d6e0` 和3728维数值逆 `968b3a46e48e4127bcb94b760027a48be70de8ac98d8688d82f482f1f000a531`。原726×24自然边框同档恢复。普通BFGS步长是否需要本场G3曲率由原步历史决定，当前物理能量/余力和接受准则不改。

## 原测量的只读重放

```sh
node scripts/receive_a30_connected_saddle_and_a60_released_chord_at_affine_minimum_4f20805d.mjs . > "$OUT/a30_a60_original_readings.json"
```

此脚本只读八件已绑定的小JSON；输出15010字节，SHA-256 `d2ce7d156ce904922d0d5ff58aa0aa330e79c0e10e44da45663425039078eaa6`。本批根核验逐字节重放一致，不重算场、能量或谱。

30°已测鞍幅5.7704671901 mm，G5能量1.1135687891×10⁻⁸ J，径向刚度−2.6742500087×10⁻⁷ N/mm；固定截面正定。局部线性位置分辨量.0034975351 mm不构成连续壳的严格误差界。高井仍未完成，两者不能先拼成势垒。

60°原受限井固定一个弦系数。原场沿释放方向的G3/G5单向功为−4.69960/−4.75068×10⁻¹⁸ N·mm，面积加权位移RMS约6.08×10⁻¹⁴ mm；除以该RMS所得数值使用不同于原驻定门的归一化，不能直接与2×10⁻⁵余力门比较。原北极材料标记只在INNER以内。原帽积分用从0到R的16/32段开式Gauss规则，G3/G5首个正权节点分别为.00207793695543/.000432452272626，均未采到极小标记支撑；几何探针上的独立性不能替代实际求积所采材料点上的独立性。本批只保留实测浮点结果，完整允许空间内的近满幅井、可分辨下降及势垒均未受理。正权区域上的FFT导数与解析位移的一致性另作只读核对。

## 规则及并发发布

R25实际两仓pull为2026-12-05 13:34:41.300708/13:34:43.878788 UTC，根README未变；按既定间隔继续真实pull和差异检查。只写本工程目录，发布时核对每一目标文件的原版本与最新主分支，保留同时到达的结果。大数组仍仅保留原Actions工件及完整哈希，文档和源脚本均小于100000字节。本批没有删除当前在算的前缀、工件或材料状态。

本段来源范围已按[实际规则更正](a60_actual_cap_quadrature_scope_correction_4f20805d.md)，不改变原作业、物理场或数值读数。
