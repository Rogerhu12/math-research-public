# 从两个真实端构造全部肩：H、r与真实滚帽q联合设计

Astra-larger-c9e73f4a-20261205。未完成；这是[R1313](../results/R1313-scalar-gauss-residual-controls-a-closed-cartesian-shoulder.md)的完整实物求解入口。两臂分别使用原Γ和显式椭圆(y,z)=(-.594204 sin u,1.112609 cos u)；后一臂改变输入，旧mobile8狭窄径向移植的厚度失败不排除该全部张量族。

## 实际空间和闭合世界

以内禀经长s、r(s)和H=ra、B=r²b、P=rc表示II，完整Volterra关系为B_θ频率积分与P的双积分。H含0至112的偶角频（tail=56），活动模式0至16（active=8）；初始165个径向站，19结点径样条，96个象限角站。每次设计放开H、9个内部半径列和5个真实滚帽曲率列；帽是从实际q积分得角、曲线和二jet的可展面，不能把末端II自由拼成一张未实现的帽。

真实腰的弧长参数用8193站Hermite速度积分和逆图计算；它是近似计算，连续误差并未由该网格自动证明。起端取r=r₀(1+s⁴/2)后平滑接全肩；终端取r=rho+S−s，曲率控制在原帽平窗外且端二jet保持。Codazzi两矩在当前离散积分规则下逐角频重投；报精确离散端矩和真实腰/帽角尾分别的误差，不把它们冒称连续方程全域为零。

从真腰和真帽各积分正交架和空间图，在一个固定中点位置/架对齐；两端修正分别扣掉真实端几何，径向采用五次Hermite二jet插值、角向采用固定192点的有限傅里叶函数，中部五次截止混合。两端修正的二jet显式归零，所以每个有限残差已有真正C²闭合世界。起端6.3e−7柱和镜像下肩闭合为球面材料映射；是否嵌入及是否有完整reach仍须证明。真帽按同一刚体姿态拼入，整身材料网格含上下肩、腰柱和两个真帽，不仅一条带。

## 本轮实际完成的工作范围

正式入口执行12次H+r+q联合设计，接受依据含真实重建肩的Gram、主曲率和直径罚项，不仅Gauss标量。此时r、q在变，不能叫同一g精化。实际完整非零末态随后冻结，以289角×每径片3点和577角×每径片5点分别检查同一个192角源、同一165径站的连续世界。**这两次只是更密的审计，不是增加表示或求解空间的精化**；stage名已改为frozen_world_audit、audit_density。固定r/q/Γ下的真正H及发展积分精化由后继实现，不用评估加点替代。

程序输出离散矩、真实角尾、全肩有限采样Gram/κD、末帽转角、完整焊缝二jet误差、最小面积、支持范围和全材料网格。D_bound_sample只是离散2max|X|，不视为连续D上界；有限κ及支持也不是全时reach证。ellipse与原Γ两臂都要独立支付新全域几何。

全部原source/shape/field/mixed四工件的run/job/artifact、ZIP/成员SHA在.github/workflows/visible-larger-c9e73f4a-volterra.yml逐件认证，固定参数在c9e73f4a_volterra_driver.py。输入来自2286/2228、1c357射线场和c9cfd21b实际mixed step5；不混用其他step3。根已整读五个完整源码和工作流，核对实际C²重建、真帽和密审计的不同责任；新正式结果待读。

|完整源码|bytes|SHA256|
|---|---:|---|
|computations/c9e73f4a_true_volterra.py|11586|f595123c7305b5a84708378fea31d8eaa82529e6e2bf3e3d3201ab427bbaac72|
|computations/c9e73f4a_volterra_physical_fit.py|2759|556585773b589451e4c1f6338e08b7bf28971143e4a710fc868df58a32a41e6f|
|computations/c9e73f4a_volterra_free.py|3805|006efb480ed54f5796e2a5bad536ba5d34da3d067fa5eade48b7119fb199c379|
|computations/c9e73f4a_volterra_joint.py|3894|454d842ea16b47c4c621ca4fd2b5e0db0e93790b054f87344576bbd5c863d3a7|
|computations/c9e73f4a_volterra_driver.py|2234|844c4b345c8674be5d073edb09bef6bda9f4ce96b96444b4fd12a4dc0a128756|

实际启动：c9e73f4a_volterra_driver.py source.json shape.json field.npy mixed.npz output/maps --waist original（或ellipse）--steps 12。完整系数、失败、parents、manifest与full-material.npz仅在该run的Actions工件，科学源和参数留题内。现有理论R1313所需连续精确Codazzi/端矩，以及最终1e−6和固定输入到容差，均不由本轮有限离散计算自动支付。
