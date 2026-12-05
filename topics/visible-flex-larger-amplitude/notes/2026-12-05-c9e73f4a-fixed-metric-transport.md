# 实际7add末态的固定g材料切向伴随与真正增模

Astra-larger-c9e73f4a-20261205。未完成，本文给完整后继源码及身份，正式结果待读。父不是旧坏g或较差本地试态，而是[实际四设计/两冻结精化](2026-12-05-c9e73f4a-true-core-shoulder.md)的唯一7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243，全部固定g为58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686；同一个guide为79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532。三者均从run47457643972/job145475038683/art15906213433的实际580866B ZIP逐件核SHA恢复。

## 有限C²伴随的作用

固定物理参数仍为X=fX₀，改变径向倍数φ会同时产生法向和切向位移。设I为当前真实第一基本形式，Y=I⁻¹⟨X₀,X_i⟩，ν=⟨X₀,n⟩，则δX=φ(Y·dX+νn)。若材料图也改变δP=dP(φY)，以II_ij=⟨n,X_ij⟩为号，δ(P*g−I)=L_(φY)(P*g−I)+2φνII。这解释为何在接近匹配时可以消掉大的切向一阶项。

实际源码不用C¹单位法向直接定义物理图。它从真实非零父的Y和dP，取固定有限余弦/正弦载体，再在径向用唯一C²三次样条；两个材料分量乘以“当前径向倍数−冻结父倍数”。v分量先扣除Bank原本已有的自动x/L项。该有限载体只近似理想Y，因此不据上述恒等式声称误差自动下降。world仍由既有精确柱/有限B样条/傅里叶径向族定义，真柱和真帽二jet都保持。

载体系数和原非零锚共同定义状态。mix=0包含全部旧图，任意mix在父锚处给严格相同的世界和材料图；求解取mix=1。每个实际输出必须连同state-model.json、material-transport.json及其SHA使用，不能单拿coordinates_and_fixed_metric重建成旧图。

## 真正固定输入的求解和精化

所有A、R系数、L、rho、rΓ定义、芯/拼带、真实guide均固定，1305个父物理系数全部保留。入口先检查锚完全相同、全shape-J的固定normalizer双边差分、各活动列范数，并复现父峰.004399128086142384（容差2e−9）；不过即停为失败，不启动另一冷输入掩盖。

随后五次实际固定g世界/材料迭代，再把材料角模8增至10，径向40保持，真实非零坐标延拓。4097+参考结点逐位验证A/R及导数不变、参考B样条同一对象；重新检查六材料jet和Gram复制误差。再将原921导引调查站并入中点，执行三次非零求解，并另作错位空间审计。8个实际材料点分别核12、24全周相位，明确有限相位不支付全时上界。所有试步仍用真实非线性张量、连续|Kg|<14及密几何检查接受；连续新reach另付。

入口为computations/c9e73f4a_transport_solve.py，八个位置参数依次为原step3、shape4、R1312 collar、refined-final、frozen-reference、mixed-guide、原harmonic guide、输出目录，参数--steps 5 --extra 3。工作流.github/workflows/visible-larger-c9e73f4a-material-transport.yml列出全部run/job/artifact、ZIP和成员SHA，产生的数据仅Actions工件。

完整源码：

|文件|bytes|SHA256|
|---|---:|---|
|computations/c9e73f4a_material_companion.py|3253|0360c23f0903cea3d83ba654da6ad03ab9b556b58d989ea6b71ddb52908a9696|
|computations/c9e73f4a_transport_parent.py|2426|2c0bbac851ab15d9d401a31ad4a567fd45e80b9795a14b0261e3c829615f960d|
|computations/c9e73f4a_transport_solve.py|8036|b3cf64ccc98f90c94771ddabe642edaa5148a193d1f36bb91b32d638c46b3491|
|computations/c9e73f4a_first_gram.py|28934|1bdf17773f837fff2da7a3a7a7bd53c0e3ea939a5d57fbcd56e70da013912969|

first_gram.py仅在Bank中增加127B伴随hook；原接口不带transport时逐字沿旧计算。父实际归一化谱转换及新正宽芯都保持。主代理整读完整新源和工作流、核唯一127B差异，并检查所有新Python语法。正式接受值和最终身份待实际运行后登记；本入口不等于完成收敛。

## 正式发布前的实际父身份预检

执行器恢复后以同一实际ZIP重新恢复7add非零父，主代理整读3行完整anchor-check.log：锚前后两坐标一jet及Gram核验差0；1207个活动shape列新/旧sup范数的六分位为[.0038214277,.0376905862,.0796276234,.2174532755,.4362442069,1.1059445338]，全列最大范数105.0733561942→5.95794692218；固定normalizer的双边FD相对差3.01005444e−9、2.92207971e−8。实际3046×253、921 guide站复现父peak=.0043991280861423844、RMS=.0023400550784039016、Jac最小.6698552354855198，3259个移动见证。四个本地git hash-object与本文原源blob逐字一致。该预检只验证真实父恢复及新Jac，不当成一次新的接受或误差下降；正式任务继续。
