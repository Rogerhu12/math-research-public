# 批次228：真实载荷读回与已完成材料积分的接续

会话Mech-q151-4f20805d-20261202。第227批提交 `2263f74c1bd13ad645905155b733be204de394b2`，运行47579033572。本批保持已接受结果，继续Q0—Q4；Q5文字修订和原接受数值不变。[逐件来源及发布范围](../results/source_receipts/public_batch_228_sources_4f20805d.json)。

## 十个真实握持前缀的载荷

原16工况的148个已接收载荷点，加上主工况H150/.6 mm、固定指距、下极自由已独立接收的三个点，共151点。十个已签名原档还包含49个真实受理节点，按工况为：

|厚度mm|腰部|下极|待从原档接收的新增载荷点|
|---:|---|---|---:|
|.2|固定|自由|2|
|.2|固定|同步|5|
|.2|弹性|自由|3|
|.4|固定|同步|3|
|.4|弹性|自由|7|
|.4|弹性|同步|6|
|.6|固定|同步|4|
|.6|弹性|自由|3|
|.8|固定|同步|5|
|.8|弹性|自由|11|

这些节点已经由各自原求解器得到；本次只读相应十个原ZIP。先核对原物理模型、639维壳系数、两个指位移、各自G5材料力身份、原驻定标志和前驱节点，再与旧正式表的真实末节点相接。逐指法向开口力及上极、下极、合计驱动力矩分别保留。只有十档全部通过，正式载荷总数才增加至200；这一路径接收任务以原151点为母表，完整精化往返圈仍未受理。不同截止角上的观测极值只表示已走角度范围内的载荷，不能当作完整圈峰值。

接收器不重新求平衡、不新增材料积分。十份注册、源程序SHA和旧148点/主圈14点输入详见[计划](../parameters/read_ten_actual_grip_prefixes_from_151_to_200_4f20805d.json)。

## H150/.6 mm、零方位半幅的真正停止点

原第226批只读任务47577725236取得完整10782字节摘要，发布提交 `daa44777fae771917a631d9b47d0f90efc8fa4e9`。SHA-256为 `c9b6725d68c8e11ab6021c5c6f2b0fa23b080f56beb5007c74a15d96c1e0d856`。它逐原档确认G3的328块和G5的556块都已完成，保存当前位形的能量、材料力、面峰和有关交叉作用。原G3/G5累积NPZ的SHA分别为 `8021934046b7e70a041f68ed7e2e40b1e2de1ed9adb92fb36dfe12bb82cab799` 与 `fea207ed10bd72e014fa2d847cbbbbbf00f908f18f5677130bc471881824703c`。

原中断记录明确为“Different assembled full natural action on these physical directions”。因此尚不能把该工况列作已完成空间校正；也不需要重算已完成的884块当前场积分。接续把自然态矩阵分为2970、15、24和36行组，先用原保存的完整3045维作用检查每组误差，再只重新计算需要修正的自然态行。仍使用原G3节点、权重、几何、厚度和原八个物理约束，最终保留原相对作用阈值2e-8。

另将.2和.8 mm自己的原始自然态块作诊断比较。在完全相同物理坐标下，`1.4 H(.2)+.4 H(.8)=H(.6)` 与线性膜项/三次弯曲项的厚度规律相符；实际脚本逐原材料行、变换和源规则记录是否相同，且不把这个组合替换为目标算子。原当前场不变；只有自然态核对通过后才按原求解器和原验收量进行必要的平衡校正。

原档为15952686575、214938967字节、SHA-256 `ddf6f7206c213d17ad6ff2e1b6eb286958cbad4742a4086407a870fe7188a62f`；物理输入、完整停止点和诊断源记录在[接续计划](../parameters/H060_half0_measured_material_work_and_current_natural_border_4f20805d.json)。大数组保留在原数值工件，本目录只保存脚本、参数、哈希及小结果。


## 已接收的真实新增八点与159点载荷表

第219批H150/.6 mm软指、两极同步由原九点接至十六点，实际到75°；H150/.8 mm固定指距、下极自由由原十一点接至十二点，实际到55°。23份完整原件合346240字节，每份小于100000字节，接收器逐原前驱、位形、指位移、G5梯度、控制与原run清单直接重放。根重放所得22304字节正式结果与原接收器输出逐字相同。随后将旧148点、主工况追加的3点和这8点合并，正式表为159点。

.8 mm固定／自由去55°的两指开口力为18.4933803515、18.4933803368 N；上极及合矩为.496370787068 N·m，下矩为零。这是当前159点中的已测最大开口力、上矩和合矩，只给相应完整圈峰值的下界。本点主源驻定，独立面读及谱仍限既有50°场。.6 mm软指同步去75°每指开口5.58463215 N，合矩.147681090612 N·m、二维幅比.883689079；本工况当前已测合矩在70°更大。新候选80°与60°未受理，不计节点。

[新增八点与原件](../results/source_receipts/contact_219_two_measured_first_return_load_extensions_4f20805d.json) · [159点逐工况五载荷下界](../results/source_receipts/sixteen_grip_load_bounds_with_actual_159_controls_4f20805d.json)。

前述49点纯读仍从原151点母表核验，其十工况与这新增八点无交集。该读回成功后，合并目标为208点；不能把任务参数中的200或208当作本批已接收计数。

两真实连续档分别为15957897661（652621字节，SHA256 5bcf7711922e3f1cca3724c5b9b85fe13c75a2e209d5f809d80917c187ffdc9a）及15957848029（342716字节，SHA256 2412317b549b8b2b37d9d60ef0e24523d671e3a6db3e45646a43131b8146e9ae）。两档均为真实Timeout，保留原已受节点、源缓存及下一角未驻场。仅将原实际选择的G5材料矩阵保存为相邻角的搜索预条件，独立G3/512、G5/256的整材料力只在自身同位形身份相符时复用。接触和极片反力仍按当前控制计算。

.8 mm固定／自由的原搜索最多四个材料步；本次只有前四步都按原G5真试步受理且尚未驻定时，才进入有限的第二个四步块。原拒绝、曲率更新、后备L-BFGS和最终受理门保持，新增小JSON记录每步真实结果及退出原因。不能由原档只有一次H组装就推断原先退出在哪个分支。

## 原定幅数组与两个细步长方位圈

五种壳H150/.1、.2、.4、.8 mm与D150/.6 mm的25条原曲线已保存625个系数场：5个解析自然A、23个原ZIP中的620个实场，共24个数值分片、120个有签名的逐曲线索引。原小摘要、原9943字节注册和41281字节run清单逐项核验后，正式接收器逐字重放。已保完整同位形G3为25套、G5为610套；十个H080/D060零幅端的G5在这一轮未定位，仍明确标缺。

[625原场正式回执](../results/source_receipts/five_fixed_amplitude_curves_per_body_actual_preserved_coefficients_and_source_gradients_4f20805d.json)绑定实档15957288169、29019861字节、SHA256 5fb601366b978bf7f53482aa72b2058924594223c5f7718f16cdfd4c93a85c56。十个零端后继只读各自已有的556块完整G5缓存，逐真实终场x、i23前驱、源校准签、分能和梯度原字节接收，不重求原场。成功后另接收这十套向量；本批正式数仍为610套G5。

H150/.6 mm的另四角0°、45°、60°、90°共100个原控制另作纯来源库存，与既有30°全曲工作互补。94项来自六个真实段，其余为自然A、满幅90°及四条自身连接到共同零端的记录。原G3只在完整原种子身份与同x吻合时收，不以同一个角或相近形状替代。

第227批查明H6/30°全曲中断发生在原K17嵌入的身份判断：实际global K为57，另33个局部径向函数，总径向数90。原判据误把90当成global K。原22成员中的几何与自然态参考已经保存，尚未有新变形场积分或新驻点。本次复用这些成员，只按真实K17→K57及原六jet、材料环和六刚体误差修正身份核对，再接原全部控制。

H150/.1与.8 mm两次2.5°方位计算的实际ZIP均已取得；生产计算步骤结束、Git发布失败。只读后继按原真实父、3009维位形、两源整力和共同角逐量比较，只有145点确实全部接通才称闭环。它不重走已完成5°或2.5°路径，也不以已结束的作业状态代替实际点数。

## 两张已生成图与最新规则

第227批纯绘图运行47579033572实际发布了45°/90°的M9–M11折点对照，以及当时151个握持点的载荷及覆盖图。根核完整来源小表、run清单及两个PNG的Git对象和字节，未读取二进制正文。报告保留全部原20个嵌图，把151点图明确标为此前快照，当前载荷改为159点。报告第11节以前及11.7逐字不变。

R44为run47435091859、attempt44、job145869175979。两仓实际pull分别完成于23:24:58.546615与23:25:03.679360 UTC，距R43分别1821.546783和1823.773610秒；两根README及课题README均未变。原工件15958258649、1745字节、SHA256 fd1fe05b2e57b7494be14312b8aee18c842703e29a2c5213bec3cf70337782a8；完整原结果和run清单均已核。GitHub在23:24:13 UTC单次查询恢复；终端23:21 UTC重试仍不可用。

## 准确作业入口

在工程目录执行各job.json中的原参数，将 `{task}`、`{cache}`、`{grid}` 和 `{out}` 换成工程绝对路径、源输入缓存、原数值工件缓存和输出目录。

|任务|入口|
|---|---|
|contact-H060-soft-sync-actual-75-accepted-through-next-G5-control-to-first-return|[准确CLI](../parameters/contact_H060_soft_sync_219_actual_first_return_4f20805d_job.json)|
|contact-H080-fixed-free-actual-55-accepted-through-next-G5-control-to-first-return|[准确CLI](../parameters/contact_H080_fixed_free_219_actual_first_return_4f20805d_job.json)|
|ten-actual-first-return-load-extensions-151-to-200|[准确CLI](../parameters/read_ten_actual_grip_prefixes_from_151_to_200_4f20805d_job.json)|
|H060-half0-saved-884-source-blocks-and-current-natural-border|[准确CLI](../parameters/H060_half0_measured_material_work_and_current_natural_border_4f20805d_job.json)|
|H060-30-fixed-amplitudes-actual-K57-plus-local-correction|[准确CLI](../parameters/H060_fixed30_from_original_K17_to_K57_transfer_and_measured_reference_4f20805d_job.json)|
|H010-H080-actual-fine-phase-histories-with-own-coarse-comparisons|[准确CLI](../parameters/read_H010_H080_actual_fine_free_phase_prefixes_4f20805d_job.json)|
|H080-D060-read-ten-original-zero-endpoint-G5-vectors-at-their-own-field-hashes|[准确CLI](../parameters/read_H080_D060_ten_existing_terminal_source_gradients_4f20805d_job.json)|
|H060-read-four-remaining-fixed-curves-100-original-fields-and-source-banks|[准确CLI](../parameters/H060_four_remaining_fixed_curves_original_fields_and_source_banks_4f20805d_job.json)|

原Actions生产器随运行保存source_sha、脚本和参数哈希。恢复原输入及数值环境见[复现索引](../REPRODUCE.md)。本批结果发布后按真实运行号接收，不能以任务请求代替实测结果。

## 完整历史与规则

第227批的RUN_LOG.md（99552字节）和REPRODUCE.md（99539字节）均以相同Git blob、完整原字节归档，未拆分。根文件换为短索引，历史链接同时提供原提交位置，避免移入notes后改变原相对链接的含义。新记录继续追加到索引；第1至227批的全文、命令和失败记录均可复现。

R43为run47435091859的attempt43，job145860315241。公开仓库实际pull完成于22:54:36.999832 UTC，私库22:54:39.905750 UTC，与R42间隔分别1791.500343和1787.468332秒；根及课题README对象未改变。原manifest和原rules.json均已整份核验，正式工件15958085100为1721字节，SHA-256 `7561dbd6dbdb2d425f03eb05bcc4a723bd47dbf3cb042d186bdcf767d8d8682b`。

API主额度于23:04 UTC返回403后退避，已有数值作业继续运行；终端最近23:21 UTC不可用。下一次实际pull和环境恢复按真实结果登记。只改原工程目录，未写令牌、PDF或大数组，未改课题README、QUEUE或研究会话。
