# 第59、60批的原复现记录（4f20805d）

以下内容逐字来自[第62批复现说明](https://github.com/Rogerhu12/math-research-public/blob/c2121ceae9e4854ea7b96ecb2fd377bdf532326c/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)，共4530 B，SHA256 `1e962b7c9353887d7a99a2ab16bad8fdaaf0294681d86f1a07ee8d6e992e2324`。相对链接以原复现文件目录为基准。

### 11.72 第五十九计算批的材料终点、两种松手及位移空间复核（4f20805d）

在工程目录运行以下命令。第一个程序逐一核16组原生圈的实际起点、返零终点、独立姿态配准和活动节点，另核H150/.8软指双端同步45°的持住与两种释放。第二个程序用工程目录、已签参数、输出目录三个参数，重建M11两低态角积分、60°真实M7中心及90°同厚K49/K65势垒。后两个程序分别提取返零源驻点与两种释放、以及同步下端的极片反力矩。源件路径和逐件SHA256列于登记参数内，独立输出目录可用于与已签结果逐字比较。

```bash
mkdir -p /tmp/q151-b59-receipts
node scripts/contact_H080_soft_sync_45_and_native_closure_4f20805d.mjs . parameters/contact_H080_soft_sync_45_and_native_closure_4f20805d.json /tmp/q151-b59-receipts
node scripts/receive_actual_M11_fold_and_h005_4f20805d.mjs . parameters/receive_actual_M11_fold_and_h005_4f20805d.json /tmp/q151-b59-receipts
python scripts/contact_fixed_history_and_release_received_4f20805d.py . parameters/contact_H020_fixed_free_return_zero_and_torque_release_source_reception_4f20805d.json /tmp/q151-b59-receipts/H020.json
python scripts/contact_fixed_history_and_release_received_4f20805d.py . parameters/contact_H080_fixed_sync_return80_source_reception_4f20805d.json /tmp/q151-b59-receipts/H080.json
```

[七个作业、命令参数及各父签名](parameters/extension_jobs_4f20805d_batch59.json)（4967 B，SHA256 `a021b971f56bbd22d133c1d3c83ff35359d3eb452224b96f317299d55b44aab3`）。三个手持作业分别保持0.2 mm固定去90°K24、软指去295°的同一细指垫K16→20、软指返295°K16的真实两个指心；返支在25组中仅允许一组外围权重采用逐状态严格几何间隙验证。M11零端和30°低井各在自己的真实场组装完整变形截面，G5先合成主、半格两组源H和梯度，再作本级谱；G3独立。60°的M9折点固定原48环和K65，原M7的矩阵边框仅在同场、同厚时继承。90°、h=.010 mm两真谷鞍沿用已存256角，仅增加512角的256个奇点以复核中面峰。各作业的实际返回另记。

### 11.73 第六十计算批的实际第二圈、释放材料滑动与固定厚度势垒（4f20805d）

以下命令在工程目录运行。第一项读取.4 mm固定75°及软指270°、.6 mm固定80°、.8 mm同步返310°四个实场，逐件核对壳与手的真实终点、共同面网和原完整谱来源。第二项由原工件重建M13满端的256角读回、D150/.6三条60个场的角积分、90°共同h=.010 mm的K81谷鞍势垒。两项均输出到独立目录。

```bash
mkdir -p /tmp/q151-b60-receipts
python scripts/contact_returned_measured_spaces_4f20805d.py --root . --plan parameters/contact_four_returned_space_checks_4f20805d.json --out /tmp/q151-b60-receipts
python scripts/receive_M13_D60_orbits_K81_pair_4f20805d.py --base . --plan parameters/receive_M13_D60_orbits_K81_pair_4f20805d.json --out /tmp/q151-b60-receipts
```

0.2 mm四种握法中，原i144的材料形状和指节点均曾偏离i0。第一个手持作业从每种握法自己的真实i144继续第二圈，保留每5°实际前驱、系数、两个指心和材料六组位置/导数。仅完全相同的状态和相同控制允许引用第一圈确定性的其余段；近似会合记录后继续计算。另一个作业在同一真实返零固定／自由末态上将K12升至K16，再分别松腰和松极片。对两个实际松极片末态另作容许材料滑动试探，保持两个球心在世界坐标中固定，逐项检查膜能、弯能、接触功及两侧步差。近零斜率须同时超过原网差、步半差和正能量求和的浮点分辨，单一方向的结果仅属该条曲线。

D150两条未读方位的40个正幅值场、H150八个补回场均复用自己的128角实梯度，只读奇半格并在合并后投影。H060/M13的9079维定幅谱取各自源规则，G5使用真实256角，G3独立；固定h=.005 mm的90°谷鞍由各自K65真的场继续K81。.010 mm原工件仅提供同一几何与参考厚度的K81天然度量。完整固定材料相位网的首点入口只登记代码。待几何作业实际签齐16组材料源节点、主半格及原计算状态后，才可登记相应物理父；本批未对该相位网开始平衡计算。 [六个作业及完整命令参数](parameters/extension_jobs_4f20805d_batch60.json)（4237 B，SHA256 `9e0084bb6c5a75573e6e884a13604cc1df798eeb4aed624b47e90c11eee985b8`）。

