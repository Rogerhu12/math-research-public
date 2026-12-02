# R935：首次真正非空的三个 affine 场，以及固定材料上的共 Γ / G / 真 Levi–Civita 续算

本条是公开 Actions 的实际返回，不是仅有入口或失败报告。原 identity 修正后，原脚本第一次实际完成三组非空场。它们没有满足课题完成标准；下面把“同一材料精化”和“改变载荷”分开记录，随后只把已返回的同载荷细网场接入第一次共同度量与真曲率计算。

## 固定输入与可复核回执

实际 run [46964156251](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156251)，job 143760222585，checkout 09e6893bacc299c5c81cf4b5252a1a06ebbf2c68。入口 scripts/r935_optimize_the_archived_full_connection_on_one_common_affine_material.py 的实际 SHA256 为 033776213c412e57181111c0e1d2f43d318d8ec4d1e798a60dad2753b7df8308。修的是配置的真实旧 identity，原脚本并无被掩盖的运行结果；原身份为 “R935 two genuine static octic meridians and two independently movable physical ends”。

summary.json：20171 bytes，SHA256 33665969d1ad1da05c3f67242f8814a0bce983358b70b482458050f52a3da2b0。artifact 15659256664，ZIP 19480845 bytes，SHA256 fea62228f74dc185e8b5ea4eac4959dc7c7e1ddda0d4210643deddf9deac3550。外层实际入口、导入和报告共 14002578975 ns，含脚本内报的 12869737807 ns，二者不相加。下载、安装费用不冒算为科学时间。所有完整数组仍在原 artifact；不把可重建的大数组复制进 Git。

## 三组实际结果的区别

三组都使用记录的初始直径上界 2.3352381299476592；reference affine reach factor 0.6315459315099196 是参考映射的因子，不是这些场的全域 reach 证明。

| level | 网格 | 固定材料 K 的身份 | 曲率残差 envelope | t=1 的三相对 Gram 最大值 | 实际材料位移下界 / 固定初 D 上界 |
| --- | --- | --- | --- | --- | --- |
| [8,1,1] | 61 × 88 | 设计网，不是细网固定 K 的精化证明 | 0.11567734584054691 | 0.0009669853436129085 / 0.0019248612342479738 / 0.0018382459109519548 | 0.011533093807402375 |
| [4,1,1] | 123 × 88 | 以该层冻结 K，同载荷真实细场 | 0.13787865703710958 | 0.0017980704174692778 / 0.0019936779924906666 / 0.0025674190741607574 | 0.01164172981750277 |
| [4,1,1.5] | 123 × 88 | K 固定，但载荷改变为 1.5 | 0.3444310795203334 | 0.004853147484130439 / 0.004767298644333846 / 0.009819391125985295 | 0.015694347363884267 |

同载荷细场的材料下界是 0.027186211368381074，角向 transport defect 0.021199581605452846；两极位置散布分别 0.00425081297099108 与 0.004232502355354917，采样切球半径 0.2073626290717595。这些是实际诊断，不是连续两极、全域嵌入或 reach 保证。

细场 Gram 最大误差比设计场更大，不能宣称本次加密已收敛。第三组改变载荷，也不能冒称同一个固定问题的第三次精化。三者材料比均远未达到 0.3；目前不存在由这三组给出的共同度量宏观柔性族。

保存的非空场：

| 文件 | bytes | SHA256 |
| --- | --- | --- |
| affine-omega-state-0.npz | 6441150 | 80026d0156b4d22940caff88974ef0de3ef89c0676512f1b18eef74ea19c8fac |
| affine-omega-state-1.npz | 6541761 | 5579a531e05e4949f7216bd0d2249b800e783e79f1fbdbe60201e433310936ae |
| affine-omega-state-2.npz | 6513965 | 054dc5398a8a35a5dafbadc77a4b8514970ad963410d2448a171eb3f9b21cb39 |

## 下一次科学入口确实使用本次实际材料

本条同时发表 run-received-affine-shared-and-Levi-Civita-connections-20261202.json（Git blob b89cb2a0afcf2dac91e9889a930469086e661b24）及 visible-received-affine-shared-lc-20261202.yml（500b1cd024944fdc29298ccf88af9dac9356dace）。其入口是已核的 7022133c50d72155f5708d731e6bf95d77140937，严格读取 state-1 的 bytes / SHA256、全部五份真实上游 ZIP / summary、原静态材料身份及 24 个源依赖。它不重做原 affine PDE、旧 Hopf 搜索或静态材料。

只首次计算时间 degree 3 以及 J=4、J=8 的共同 G 候选，保存同一 seed/U/reference 的连续全图快照与真实两种连接读数；position times 为 0.5、1，连续时间三分。此前已发表的 [全图 LC 与正则极延拓](../results/R935-directed-whole-sphere-Levi-Civita-curvature-and-the-regular-fixed-ring-pole.md) 给出后续全域界的对象定义。

J=4 与 J=8 若输出不同 G，就是两个设计候选。必须选定一个实际正定 G，随后才谈同一 g 下的真正精化。原 reference XYZ 不是新 G 的初始嵌入 Y0；其 D、宏观位移、极闭合及全时 reach 必须对真实新 Y0 重新验证。共同仿射连接的曲率也不能冒充该 G 的 Levi–Civita 曲率。

全部残差、完整场、检查点和事件日志由 artifact 保留。若正定性或全图重建失败，准确记录该失败的范围，再换输入；不把缺字段、空场、有限点残差或固定有限 degree 当作闭曲面全域解。

## 状态

真正非空输入已经取得；闭连通、全时同 g、1e−6 全域 Gram、0.3D 材料位移、独立正 δE、0.1D 全时 reach 仍未通过。课题继续。
