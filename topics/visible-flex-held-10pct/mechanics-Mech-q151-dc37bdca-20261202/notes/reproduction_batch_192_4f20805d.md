# 第192批：实际握持前缀、两种松手与原状态续算

会话 Mech-q151-4f20805d-20261202。冻结请求SHA256：`646a23697c30ca89d0d6b2699fb9c1957ef1c176a2a9ddf1dac6141f88688fd1`。沿用原几何、PA12、几何非线性材料线弹性Koiter壳、真实源驻定门槛和相邻工程响应2%比较。8项必要续算的完整argv、原提交、字节数和SHA256见[本批输入收据](../results/source_receipts/public_batch_192_inputs_4f20805d.json)。

## 七份接收结果与实际手力

根从78件原始小文本精确重放四条自然A握持前缀、两份罚参数比较、同一H080受持45°场的两种松手结果；七份输出与原提交逐字一致。四条新前缀均保留逐点实际前驱，不从独立局部基准拼接整圈。

| 工况，H150 | 已接受点数 | 最后转角 | 每指开口 N | 合驱动矩 N·m | 二维瓣幅比 |
|---|---:|---:|---:|---:|---:|
| H040_soft_sync | 3 | 10° | 0.0806533172 | 0.000618738154 | 1.02567828 |
| H020_soft_free | 4 | 15° | 0.0526463861 | 0.000563740707 | 1.05981778 |
| H080_fixed_sync | 6 | 25° | 4.46592901 | 0.0822115166 | 1.17652425 |
| H020_fixed_free | 4 | 15° | 0.0575595094 | 0.000614071506 | 1.06432053 |

对应下一15°、20°、30°、20°的未完成场各有原系数、完整梯度和履历登记，继续自己的状态。H080固定/同步25°的两端矩为+.0420717218和+.0401397948 N·m。其幅比1.17652425已经偏离满瓣幅保持不变的理想等距族；本批还没有任何新的完整高阶握持首圈。

十四条已实测路径的5°→10°比例只用于该有限区间。四厚度同步条件在10°的固定指距/软指对照也已按各自原场重算。H020、H040、H060的自然矩阵、七控框、两种积分规则和罚参数128均对应一致；每指1 N/mm弹簧下开口力分别降低7.5270%、25.0756%、47.4744%。H080固定与软指的罚参数为256和128，该行66.2108%的开口降低含两项条件共同变化。不能据此声称单独弹簧的因果贡献。

H080固定指距下，自由与同步下极的五个同角5–25°场均取罚参数256。开口、合矩、幅比最大相对差为.0143771%、.0148674%、.00156308%；25°上极单驱动矩为+.0821992939 N·m，同步时由两极分担。仍只说明这五个实际角点。逐值、来源及完整限定见[实测对照](section11_measured_comparisons_4f20805d.md)。

## 两个局部罚参数轴

H040软指同步去115°，256级每指开口2.1575018018 N，上、下极矩−.0309225730和−.0254034033 N·m，膜能.000378169808 J、弯能.022004159471 J、总势.027061839168 J，幅比1.14215816。128→256的手力、分矩、壳能与共同表面峰通过原2%比较；接触罚能、面积和峰穿透仍分别变化40.64%、40.12%、41.29%。原最低活动侧曲率+.00216570；较大探测步会切换活动集，原“inconclusive_active_set_switch_at_probe”分类保留。

H020固定指距同步去270°，每指开口.3362528994 N、膜能.000004220905 J、弯能.006236900202 J、总势.006242613805 J、幅比.998804374。手力、非零壳能与共同表面峰通过2%。上、下、合矩近零，绝对变化为2.421880959e−13、6.104792504e−13、3.682911545e−13 N·m，对应相对比91.24、313.46、521.02，不列为相对通过；横谐波S绝对差5.498957170e−10 mm、相对670.27。罚能、面积、峰穿透分别变化40.87%、38.81%、41.50%。最低曲率+.000114126在原±.0002判别带内，仍为unresolved。只停止已经回答手力/能量/应变比较的局部罚参数轴，不借此补上完整路径或稳定性结论。

## 同一H080软指同步45°场的两种松手

松腰时去掉两个指垫和弹簧、保留45°同步极片控制，直接复用原已完成632维末态：余力7.79099739e−8，幅比.99999999755，壳能1.592677208e−17 J，拟合自然族RMS1.07009e−8 mm，原全谱最低+.989252742。

松开极端握持时保留两球和弹簧，641维实际末场余力3.643918035e−6；幅比1.000013644、拟合族RMS5.798182351e−5 mm，壳能3.202254609e−11 J、总势1.048624499e−10 J。两指仍有.000247789738/.000247868352 N，不能称完全脱离。最低曲率−.000153968565落原±.0002带内，四个值在带内、无带外负值，保留“neutral_or_unresolved”。允许绕两球中心连线的整体转动，形状接近自然A不指定唯一实验室位姿。两种卸载各自从同一已登记受持场出发，不冒充从自然A开始的完整高阶手持首圈。

## 必要续算与可复现性

前四项握持续算使用各自原物理程序，只共用独立读场的四个不可变材料几何数组。G5×512主源和G3×256搜索源先占各自实际磁盘/描述符额度；G3×512、G5×256独立源仅用剩余额度。每个控制仍重读真实位形、完整力、接触、两表面峰及原判据。没有删掉独立读场、改小曲面网格或新增独立性能作业。

另一个H040固定/同步入口处理第190批真实“Different earlier source path”前置失败。它先读完整已归档失败ZIP、原第174批reference_replay和pointer，逐项记录模型差。38个原指垫带与已存权重bank逐SHA一致；只在本机重建数组确实不同时恢复其同一材料点、形状、正支撑和原SHA的字节。原两球中心、物理模型和请求的完整相等判断仍执行。若差不在这些权重，原门会保留实际差并拒绝，不能把元数据抄成匹配。它从已接受15°场继续，先完成缺少的独立读场。

H080自由相位返135°的旧失败来自六jet回放向原progress字典增加诊断项，再与归档原文比较。新入口对这次回放使用浅拷贝，诊断另存，原140°前驱、返135°真实候选、两源力、KKT与Armijo仍原样检查。H010自由相位去165°的旧失败为缺少输出诊断目录；新入口只先创建boundary_replay目录，并明确选择第184批实际165°/第65次迭代的系数、梯度和逆，而非旧160°未完成父场。其14个工件成员中8个非数组文本已由根逐SHA核验；127268字节原run清单只核不可变Git对象83145ec76ad6a0680c780921e6d90a9dd4f7cd59，不通过文件API转移大正文。两项修复没有产生新的平衡结果。

D150、0.6 mm五半幅续算作为第8项。第182批0/30/45/60/90°实际迭代为189/190/190/190/190，对应G3余力2.44786229e−5、2.25912390e−5、1.79336281e−5、3.52032379e−5、2.84438055e−5。只有45°达到原2e−5门槛，其独立G5实际累积531/556块，先补末25块；再按原角号处理0/30/60/90°四个保存的非驻定场。根读取16件原小文件，核全部32个登记工件成员、四个梯度/逆数组的载荷SHA，并复核两个64位整数游标的原字节SHA。完整五场双源比较尚为0，不把单源驻定写成空间收敛。[实际检查点登记](../parameters/D150_half_fields_actual_189_190_and_45_source_531_4f20805d.json)。

从本工程目录重现七份已接收小表；历史归档先用原恢复器：

```sh
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H040_soft_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H040_soft_sync_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H020_soft_free_actual_first_return_measured_resume_4f20805d.json results/contact_H020_soft_free_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H080_fixed_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H080_fixed_sync_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H020_fixed_free_actual_first_return_measured_resume_4f20805d.json results/contact_H020_fixed_free_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_two_actual_synchronous_penalty256_endpoints_4f20805d.mjs . parameters/contact_H040_soft_sync_out115_actual634_penalty256_received_4f20805d.json results/contact_H040_soft_sync_out115_actual634_penalty256_received_4f20805d.json
node scripts/receive_two_actual_synchronous_penalty256_endpoints_4f20805d.mjs . parameters/contact_H020_fixed_sync_out270_actual632_penalty256_received_4f20805d.json results/contact_H020_fixed_sync_out270_actual632_penalty256_received_4f20805d.json
node scripts/receive_contact_H080_soft_sync45_actual_634_waist_and_polar_release_received_4f20805d.mjs . > results/contact_H080_soft_sync45_actual_634_waist_and_polar_release_received_4f20805d.json
```

335个已经受理控制点的旧搜索诊断和8份被后续完整路径接替的旧相位汇总，按原不可变提交归档；保留其点结果、梯度登记、CSV与图。根核每个被归档对象实际为普通文件，116条既有相对链接原样保留。三份索引/恢复脚本的净增计入后，减少1308781个跟踪字节。原恢复命令逐一校验字节数、Git blob及SHA256，不产生数值积分。

原脚本与小结果均已实读；没有声称本地Python执行。第17次两库真实main pull在09:34:40.704738/09:34:46.642812 UTC完成，根README和课题README未变。REPORT保护段及20个原图链接保留；本批没有重新计算旧平衡场，也不声明Q0–Q4全部收敛。
