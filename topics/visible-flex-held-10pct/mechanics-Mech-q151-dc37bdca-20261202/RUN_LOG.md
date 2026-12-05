# q151 力学计算记录

第1至227批的运行、实际恢复、失败位置和更正记录已整份保存。按原提交浏览时，历史记录中的相对链接仍从原工程根目录打开。[原位置浏览](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) · [完整逐字归档](notes/RUN_LOG_through_227_4f20805d.md)

| 截止批次 | 原提交 | 原文字节 | SHA-256 |
|---:|---|---:|---|
| 227 | `2263f74c1bd13ad645905155b733be204de394b2` | 99,552 | `ef9b5d391f4382b21fc3601dd31f71f6cdef9adc253a26df9299ebd491fac23c` |

## 最近的实测和接续

| 批次 | 已实测的范围 | 记录 |
|---:|---|---|
| 225 | H150/.6 mm固定指距、下极自由从自然形到65°。加入三个真控制点后，16种手持工况共有151个受理点。 | [去程原场及当批命令](notes/reproduction_batch225_4f20805d.md) |
| 226 | H150/.2 mm软指自由去295°在2048角点重新驻定。30°近满瓣井鞍得到新增972个方向的虚功。该批登记了625控原数组的保存任务。 | [独立源、折点与原数组](notes/reproduction_batch226_4f20805d.md) |
| 227 | 同一.6 mm真实去45°场分别松腰和松极。.8 mm固定同步返310°获得本场3584维谱。D150/.6 mm五个固定半幅和H150/.8 mm两个增密半幅已有两源读数。 | [释放及离散检验](notes/held_release_stability_and_material_space_checks_4f20805d.md) · [当批来源](results/source_receipts/public_batch_227_sources_4f20805d.json) |

各工况截止角、数值空间和待验收量按真实回件更新。[主报告](REPORT.md) · [当前缺口](notes/global_4f20805d/GAPS.md) · [复现入口](REPRODUCE.md)

### 228 — 原载荷与原材料块

已签原档中49个新载荷点由纯读任务核前驱，正式表仍151点；全部通过才变200。H6零方位半幅原328/556块完成，接续只修不一致自然态行。R43两仓实际pull22:54:36/39 UTC，README未变。[本批命令、真实停止点和完整历史归档](notes/reproduction_batch228_4f20805d.md)。

同批正式收新增八点并合159点载荷表；625原场及610套同x G5已保，十零端向量、两细方位原圈及H6另100场纯读。两真实握持从75°/55°继续，H6/30只改原K57身份。R44实际pull23:24:58/23:25:03 UTC。

### 228a — 任务名称入口修复

第228批run47583914554在规划阶段拒绝81/82字符的两个目录名称；八项数值计算均未启动。只缩短名称，八个原脚本和argv逐项保持，重新发起原请求。[错误、原日志哈希和更正映射](notes/batch228_planner_case_name_correction_4f20805d.md)。
