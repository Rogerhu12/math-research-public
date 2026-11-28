# 同一完整真场的分段线性时间精化入口

本条是独立源码准备，未载入真正 own-fixed 场，没有时间插值数值结果、全图时间常数或新的 BVP。原 CubicSpline 入口及其准备 SHA 保留历史；本入口使用 R98 已证明的分段线性算子。

## 两个对象明确区分

新源 `scripts/resume_20261128/analytic/qr_fixed_actual_linear_time_refinement.py` 只消费真实全图 R98 常数。生产者须是真正的 `tail/qr_fixed_complete_time_bounds.py`，其实际文件 ref/SHA、全部数学来源、同 source run、geometry bundle、实际完整定义、phase/held/cut/柱长和 canonical marker 元数据都核同。schema 为 `genuine-own-fixed-complete-closed-map-rational-R98-time-bounds-v1`，须完整覆盖、pending 为空并真实返回全图终态；前缀局部最大值不能作为输入。

原完整定义的 direct 壳和 own-geometry 扩展壳各按自己的真实 status 读取；不改标签。两者的 atlas provenance 必须与同源实际构造的 `model.definition_provenance` 准确相同，全部公共节点及同 canonical 帽也核齐。导入入口不构造假场。

对于真实数学场的**理想**线性插值，每个 level 的准确有理界为

$$
\|L_hX-X\|_{C^2}\le M_2/(8n^2),\qquad
\|D(L_hX-X)g^{-1/2}\|_{op}\le M_{g,2}/(8n^2).
$$

另保留 R98 端点 Gram 式的损失项 $V_{g,1}^2/(4n^2)$。初版不消费完整 endpoint operator metric 证书，因此不把该损失项单独声称为全域 metric 界；原完整连续 metric collector 的真实结果仍有独立责任。

数值部分复用原完整图的 stations、phase/held 变换及点查询。它逐材料点把同一线性权重作用于返回的六个空间 jet 分量，比较各 level 与同一更细时间格的直接返回值。报告明确：**finite-Gauss evaluator 提供的 jets 没有被证明是其有限位置求值函数的空间导数**。理想真场中线性算子与空间微分交换是 R98 的数学事实，不以此替代有限实现的误差支付。

有限诊断分别记录归一化 Gram 算子误差、位置/完整梯度/完整对称 Hessian 的 sampled returned-jet 差，以及相邻 level 差。前缀用物理 $(s,\theta)$，尾部样点原本用 $(R,\theta)$，盘用 Cartesian；这些裸样点差不会被当作已验证公共弧长/Cartesian atlas 的严格 $M_2$。严格界属于真常数生产者声明的公共图册。数值舍入、有限 Gauss 点查询误差及严格 $C^2$ 的实现差未由这个有限探针支付。

## 同一问题、完整谱和原来源

所有 level 冻结同一个完整 fixed problem、physical-H、全部 Fourier 模式、原有限 mean、空间站点、目标 metric、完整时间域、切口、柱与帽。只改变时间分段数；同一更细公共时间格包含每个 level 的全部节点。权重索引用整数计算，最后才转为浮点供诊断；浮点权重舍入不藏入理想有理证书。

真实 source gate 和完整 node-index 构造沿原 `load_closed_map` 执行一次。该旧模型构造会调用 `ActualR53CartesianPrefix`，按原声明的 mean_nodes 和 GL6 重新构造同一有限前缀 mean 供点查询使用；本入口没有省去这项成本，也没有另选均值或把重建当新科学结论。没有 BVP/native 求解或“自己和自己”的空间精化声明。每站保存 summary；结束时再核 time-bound 文件和全部绑定数学源码未改。输出在三个绑定仓库之外。

示意调用仅说明未来真实接口，本次未执行：

~~~bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/analytic/qr_fixed_actual_linear_time_refinement.py \
  --source-run /absolute/actual-own-fixed/run.json \
  --geometry-bundle /absolute/same-field/bundle.json \
  --time-bounds /absolute/same-field-complete-time/summary.json \
  --phase-end 4/5 --held-width 27/50 --cylinder-half-length .0025 \
  --cut-width .04 --intervals 4 8 16 32 \
  --outdir /absolute/scratch/new-linear-time-diagnostic
~~~

## 本次实际准备

源 SHA256 为 `03322e427db3873a17311e4daadcea9a97c8a3746b0b0cebf304be5a5092c284`。真实 compile 与 `--help` 返回 0，1.099769759000992 秒，峰 62908 KiB。小回执 `held10-root-preparation/linear-time-entry-20261128-a/preparation.json` 的 SHA 为 `2945ab860ad144cd3255f95e17d4c2fd68faaac7bab2d20337824f75a300a98b`。

这次准备时完整 R98 生产者仍在开发，消费者只按其已声明合同写成，尚未执行真实完整数据通路。不预造 producer SHA、全图报告或常数。报告将真实 sampled metric 是否单调如实记下，不强制写成成功；它不宣称嵌入、reach、空间 Cauchy 列或 README 完成。
