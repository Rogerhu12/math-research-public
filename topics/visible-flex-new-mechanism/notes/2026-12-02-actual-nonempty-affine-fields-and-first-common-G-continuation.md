# 真实非空仿射场首返及首次共同G／Levi-Civita接续

## 实际输入终于非空，但目前的误差与宏幅均未过门

修正原始静态材料身份后的[run46964156251](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156251)实际完成三个level并保存三个完整场。此前因original_identity不匹配而levels为空的运行不算同一次科学求解。本次保留真实父摘要、材料参数和原载荷；以下都是原截断空间网上的浮点诊断。

| level | 真实训练网 | 材料处理 | 全时间节点曲率包络 | t=1三相对Gram最大值 | t=1材料下界/固定初D上界 |
|---|---|---|---:|---|---:|
| [8,1,1] | 61×88 | 设计共同仿射材料 | 0.11567734584054691 | .000966985344, .001924861234, .001838245911 | .0115330938074 |
| [4,1,1] | 123×88 | 冻结上一行的材料K，同load | 0.13787865703710958 | .001798070417, .001993677992, .002567419074 | .0116417298175 |
| [4,1,1.5] | 123×88 | 同K，提高load | 0.3444310795203334 | .004853147484, .004767298644, .009819391126 | .0156943473639 |

第一到第二行没有显现满足README的误差下降；第三行改变载荷，不能算同g同参数加密。材料幅度也远小于0.3D。所有行的初参考直径上界读数为2.3352381299476592，原参考仿射reach缩放因子下界读数为0.6315459315099196；这个因子不是已经通过的后态reach。

选用实际同载荷细行[4,1,1]作新共同连接/共同metric计算输入。该行t=1实际坐标读数：材料位移下界0.027186211368381074，角向运输缺陷0.021199581605452846，北/南极frame spread分别0.00425081297099108和0.004232502355354917，sampled tangent-ball radius0.2073626290717595。它们都没有授予全域嵌入或全时reach，极区闭合和真实LC须继续处理。

## 三个已存场与账目

| level | 已存文件 | 字节 | SHA256 |
|---|---|---:|---|
| [8,1,1] | affine-omega-state-0.npz | 6441150 | `80026d0156b4d22940caff88974ef0de3ef89c0676512f1b18eef74ea19c8fac` |
| [4,1,1] | affine-omega-state-1.npz | 6541761 | `5579a531e05e4949f7216bd0d2249b800e783e79f1fbdbe60201e433310936ae` |
| [4,1,1.5] | affine-omega-state-2.npz | 6513965 | `054dc5398a8a35a5dafbadc77a4b8514970ad963410d2448a171eb3f9b21cb39` |

root直接读取job143760222585官方返回与artifact元数据。实际checkout `09e6893bacc299c5c81cf4b5252a1a06ebbf2c68`，源SHA256 `033776213c412e57181111c0e1d2f43d318d8ec4d1e798a60dad2753b7df8308`。summary20171B，SHA256 `33665969d1ad1da05c3f67242f8814a0bce983358b70b482458050f52a3da2b0`。artifact15659256664/19480845B，ZIP SHA256 `fea62228f74dc185e8b5ea4eac4959dc7c7e1ddda0d4210643deddf9deac3550`。外层14002578975ns包含内部12869737807ns；不得相加或对读取同一场再次收费。二进制数组不再入Git。

## 首次新计算的固定输入和新输出

[新配置](../computations/run-received-affine-shared-and-Levi-Civita-connections-20261202.json) blob `b89cb2a0afcf2dac91e9889a930469086e661b24`，runner [r935_reconstruct_the_received_affine_chart_shared_connection_and_metric.py](../scripts/r935_reconstruct_the_received_affine_chart_shared_connection_and_metric.py) blob `7022133c50d72155f5708d731e6bf95d77140937`，workflow blob `500b1cd024944fdc29298ccf88af9dac9356dace`。24个实际源/依赖blob逐一锁定；static/ring/previous/hopf/affine五个既有artifact与各summary、唯一选中场的字节和SHA全核。原static身份、费用和search.coordinates=9保留，没有重算旧Hopf或仿射优化。

首次读取这一个实际场，生成时间degree3的同一Gauss chart，保存共Γ、P、全部分母和连接场；仅构造J=4/J=8两个新的候选逆metric G。每个候选分别保存G及其真正LC曲率、与原共享Γ的差别，非正定/异常都保partial。J=4和J=8是不同候选材料，不能把两者的误差较小当固定g的收敛。

702213回调只从actual_source已经算出的base UniformRing、同一ref/seed和同一网保存全局snapshot，不重新解PDE或另拟合首场。时间seed、参考和每个J的checkpoint均反链到这个同一snapshot。全局连续函数的定义及其真实极延拓按照[已核全图定理](../results/R935-directed-whole-sphere-Levi-Civita-curvature-and-the-regular-fixed-ring-pole.md)。真正全空间/全时间有向预算还须选定一个G和整个provider后冻结。

runner的原参考XYZ读数属于仿射参考及其seed；它们不是恢复G后的新Y0。对每个新g=G⁻¹必须用其真实LC和Gauss/Codazzi发展/近似重构，重新核实际初D、全O3材、独立δE与全部时间的嵌入/reach。若Gauss残差已经与seed无关而不为零，增加时间degree不能消除它；固定g的真Gauss校准及弱Codazzi矩修正是后续不同的方程步骤，不能在本次回执前虚报其结果。
