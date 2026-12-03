# 第53至55批复现步骤原文（4f20805d）

以下为第56批[REPRODUCE.md原文](https://github.com/Rogerhu12/math-research-public/blob/6a83c7c17dbdb3bd7f4db9b058189672e5aace37/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)中的连续字节，共 9345 B，SHA256 `924b468af9e5a318cdffacc9aaddb23437965d4c2d6408d5ecc8ad30a271f868`。其中的原始链接可从该版文件打开。

### 11.66 第五十三计算批的手持30°、30°折点两侧与47场源角读回（4f20805d）

[第53批四项请求](parameters/extension_jobs_4f20805d_batch53.json)的SHA256为 `4515bbd47747af5ef769966ac431b39bd704c051feac4587eb276887ccf6fa24`，其中逐项绑定入口及参数。沿用第52批的工程目录和 `--cache`、`--grid-dir`、`--out` 启动方式。

| 作业 | 参数与复现范围 |
|---|---|
| H150/.6固定指距、自由下端，去30° | 运行 `contact_F15_K24_M28_from_signed_M24_4f20805d.py`。父为run47170403207/job144481966689、工件15767576171，ZIP SHA256 `5d64737bc7f5bbb2556797665e059edb9647f5e7ebfdd89b9d0fbebe4cc2de05`。保留真实M24场和3537个允许方向，M28新增576个。两场在共同96×512峰网上比较，M24原驻点与谱沿用已保存结果。[M28参数](parameters/contact_F15_30deg_K24_M24_M28_4f20805d.json) |
| H150自由壳，30°、原48材料行K81/M5 | 运行 `fold_actual_K81_two_sides_4f20805d.py`。父为run47161130215、工件15764348841的G3/G5共同中心，恢复其G5完整截面分块。以实测 $h_c=0.0251595522283$ mm确定两侧厚度，在各自厚度验证驻点、截面及符号。薄侧另记真实能量差与两规则偏差。[两侧参数和原矩阵索引](parameters/fold_actual_a30_original48_K81_two_sides_4f20805d.json) |
| H150四厚定幅路径，同场128→256角积分 | 运行 `amplitude_fixed_path_angular_source_4f20805d.py`。输入run47156224346、工件15763087221的32个源合格实场，原四个i1预算断点及缺少的i2继续沿其原路径处理。[H150参数及32份实场回执SHA](parameters/amplitude_H150_actual_positive_L2_G5_angular_4f20805d.json) |
| D150/.6定幅路径，同场128→256角积分 | 同一入口读run47156224346、工件15757740124，输入各方位i1–3的15个真实系数场。[D150参数及15份回执SHA](parameters/amplitude_D150_actual_positive_L2_G5_angular_4f20805d.json) |

第52批已发的H150/.8软指K24、M8→12仍使用原入口。当前源码移除仅适用于固定指的开关辅助判别，保留两簧方向与1811维完整谱；第53批没有增发这一作业。若原作业实际在辅助判别处失配，再核实原存场、坐标及矩阵来源，定向恢复剩余步骤。

两项角积分都逐场核原能量、两表面峰、材料注册矩和完整梯度累加器。每个几何块供同一尺寸的实场共用，断点按系数SHA和厚度独立保存。G5经向节点及权重沿用原件，额外积分256网的奇数节点。膜能、弯能及完整梯度先取两半格等权平均，再在同一约束下计算余力和反力；能量和力的相邻差以256细值绝对值为分母，零分母逐项列绝对差。所得结论仅适用于各自场和此次积分轴。四项均以返回工件记录实际完成范围。

从工程目录运行下列命令，可用H150和D150的已签G5能量表重建五个方位、各两个近满幅控制的十行缩尺比较。计算对象是同一无量纲控制下的可行场能量；缩尺场的驻点和历史连接仍需各自求验。[十行CSV](results/free_shell_D150_H150_feasible_near_full_4f20805d.csv) · [公式和源SHA](results/free_shell_D150_H150_feasible_near_full_4f20805d.json)

```bash
python3 scripts/compare_D150_H150_feasible_near_full_4f20805d.py --base . --out /tmp/q151-near-full-size-check
```

### 11.67 第五十四计算批的手持峰、松手及自由壳膜应变（4f20805d）

[五项作业及完整参数](parameters/extension_jobs_4f20805d_batch54.json)共4200字节，SHA256为 `0669f81c09bea0992256a71cf24f6a9aae171574749a35f47e8c379cd4de94a4`。沿用原源积分、有限空间投影驻点和相邻物量门，角度按材料原注册、手持按各自去返历史读取。

| 工况及父工件 | 本次入口和所核对象 |
|---|---|
| H150/.4，固定指距、下端自由，去75°。第55次运行47168598134，工件15769682272 | `contact_thin_fixed_peak_K16_K20_4f20805d.py`读真实K16，保留825个允许方向、增加204个经向方向。两指行程为零；按原48×512峰网和各自源规则核K20。[K16→20签名参数](parameters/contact_H040_fixed_free_measured_75_K16_K20_4f20805d.json) |
| H150/.6，固定指距、下端自由，去80°。同次运行，工件15770010606 | `contact_F15_80deg_K24_M24_from_signed_M20_4f20805d.py`保K24、罚刚度256与96×3072指垫网，从实际M20接M24。原M20的96×512峰直接用于共同空间比较。[M20→24参数](parameters/contact_F15_80deg_K24_M20_M24_4f20805d.json) |
| H150/.8，弹性指距、同步下端，去45°持住与分别松一手 | `contact_actual_compliant_sync_release_sources_4f20805d.py`读原45°i9及同工况候选。持住622个允许方向，松腰620，松极629；后者包含六个位姿自由度。本作业另核16份原圈的i0、i72、i144实际系数、两指位置/接触和材料形状配准，独立保存结果。[真实握持和释放参数](parameters/contact_H080_compliant_sync_actual_release45_sources_4f20805d.json) · [原生16圈端点](parameters/contact_actual_native_sixteen_endpoints_4f20805d.json) |
| H150/.1，5°、F1.875的K49与K57。新场来自同次运行的工件15768424788 | `amplitude_H010_phase5_actual_K49_K57_membrane_location_4f20805d.py`从真实非零相位系数和注册变换还原两场，在共同G5/256材料网读膜能分布及应变热点，另读赤道与原控制环。程序保留K49自身网身份，旧平衡不再求解。[定位参数](parameters/amplitude_H010_phase5_actual_K49_K57_membrane_location_4f20805d.json) |
| H150/.6，自由壳90°满幅L4。工件15770446732的实测M11场 | `amplitude_actual_H060_full90_M11_to_M13_4f20805d.py`保7743个原系数及原天然度量，增加1344个周向位移系数。用实际G3/G5投影和两面、中面独立峰比较，赤道及材料环均读。30°低谷和零端M9→11各量已过，本项仅续满90°。[M13参数](parameters/amplitude_H060_actual_full90_M11_to_M13_4f20805d.json) |

以上前三项分别核手持场和相应边界，后两项针对自由壳。原生16圈端点的接触或配准结果仅限其原生层；对留手、跳变和整圈最大应变的工程结论仍要核实际分支和相邻级。第53批已发的30°两侧与47个已存定幅场角积分沿各自请求读取。

### 11.68 第五十五计算批的实际薄手后继、固定场源角及相位空间（4f20805d）

[冻结请求](parameters/extension_jobs_4f20805d_batch55.json)包含九项，共6349字节，SHA256为 `52649af24e6c637287bc659d1149352cb809cd45582f5cc9f69075d00a8f5755`。路径中的 task、cache、grid、out 沿用第11节的工程目录、四原始几何缓存、网格目录和各作业独立输出目录。请求的每项 args 已列明自己的参数文件、SHA与计算预算。

| 实际父状态 | 复现与相邻量 |
|---|---|
| H150/.2 固定指距/自由下端去90°，K20；同厚软指去、返295°分别从自己的K16 | 第一项保固定两指原行程、1029个已允许方向新增204个，目标K24。两个软指分支各保真实的壳和两弹簧，827→1031个允许方向，目标K20。四例正式数值由 `contact_held_measured_neighbors_4f20805d.mjs` 对各自注册回执重建。[固定90°](results/contact_H020_fixed_90_K20_actual_neighbor_4f20805d.json) · [去295°](results/contact_H020_soft_out295_K16_actual_neighbor_4f20805d.json) · [返295°](results/contact_H020_soft_return295_K16_actual_neighbor_4f20805d.json) |
| H150/.4 软指去270° K16；H150/.8 同角K24/M12 | 保两实际指行程和原壳空间，只改指垫读网为96×3072。前者分别核首次聚合失配的五分项；后者直接复用原G5壳梯度及两独立指梯度，从实际完整余力.01524065校正。[.8原场](results/contact_H080_soft_270_K24_M12_actual_neighbor_4f20805d.json) |
| H150/.2 软指去295°，实际K16 | 在原F15试形空间保旧列，加入12个直接材料半间隔列。72个以2.5°取样的几何标签用于基础表示审计；真实加载点仍为去295°。实际G3/G5抽样的规范列用独立三角递推，记录主格和半步格误差。原相位载体在两极标记区直接对照，保留材料坐标。 |
| H150/.6 的M11零端与30°低谷；H150和D150的五个定幅中面峰 | 两个实际M11低态复用原G5/128能量和全梯度，仅积分奇半格，合为256，再投影到各自完整M11和保留M9的允许空间。五个定幅场原G5/256均已驻定，各仅补512网奇数256角，直接核中面绝对应变峰。这里不重组变形切线。[H150的32场](results/free_shell_H150_fixed32_source_angular_received_4f20805d.json) · [D150的15场](results/free_shell_D150_fixed15_source_angular_received_4f20805d.json) |
| H150/.6 实际M7六份已保存全谱 | 归档选择仅排除两个已按路径与内容锁定的临时写出文件，1635个候选成员变为1633。六套完成的H及谱和四份已验收截面原件照存，只继续两份well30的JSON布尔标量写出。用原H/H0及最低物理向量恢复系数，原驻点、广义残差和符号门保持。 |

原F15空间从A去返的74个5°记录、多厚五个真F5首点、五个未过中面峰及各自数据来源见[报告第11节](REPORT.md)。H150/.1的K49/K57膜能变化为材料归属的同场读取，1110个源块面积和实际六量由两份原数据各自重放，未另求平衡。

