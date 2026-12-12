# 从两个真实端构造全部肩：H、r与真实滚帽q联合设计

Astra-larger-c9e73f4a-20261205。未完成；这是[R1313](../results/R1313-scalar-gauss-residual-controls-a-closed-cartesian-shoulder.md)的完整实物求解入口。两臂分别使用原Γ和显式椭圆(y,z)=(-.594204 sin u,1.112609 cos u)；后一臂改变输入，旧mobile8狭窄径向移植的厚度失败不排除该全部张量族。

## 实际空间和闭合世界

以内禀经长s、r(s)和H=ra、B=r²b、P=rc表示II，完整Volterra关系为B_θ频率积分与P的双积分。H含0至112的偶角频（tail=56），活动模式0至16（active=8）；初始165个径向站，19结点径样条，96个象限角站。每次设计放开H、9个内部半径列和5个真实滚帽曲率列；帽是从实际q积分得角、曲线和二jet的可展面，不能把末端II自由拼成一张未实现的帽。

真实腰的弧长参数用8193站Hermite速度积分和逆图计算；它是近似计算，连续误差并未由该网格自动证明。起端取r=r₀(1+s⁴/2)后平滑接全肩；终端取r=rho+S−s，曲率控制在原帽平窗外且端二jet保持。Codazzi两矩在当前离散积分规则下逐角频重投；报精确离散端矩和真实腰/帽角尾分别的误差，不把它们冒称连续方程全域为零。

从真腰和真帽各积分正交架和空间图，在一个固定中点位置/架对齐；两端修正分别扣掉真实端几何，径向采用五次Hermite二jet插值、角向采用固定192点的有限傅里叶函数，中部五次截止混合。两端修正的二jet显式归零，所以每个有限残差已有真正C²闭合世界。起端6.3e−7柱和镜像下肩闭合为球面材料映射；是否嵌入及是否有完整reach仍须证明。真帽按同一刚体姿态拼入，整身材料网格含上下肩、腰柱和两个真帽，不仅一条带。

## 本轮实际完成的工作范围

正式入口执行12次H+r+q联合设计，接受依据含真实重建肩的Gram、主曲率和直径罚项，不仅Gauss标量。此时r、q在变，不能叫同一g精化。实际完整非零末态随后冻结，以289角×每径片3点和577角×每径片5点分别检查同一个192角源、同一165径站的连续世界。**这两次只是更密的审计，不是增加表示或求解空间的精化**；stage名已改为frozen_world_audit、audit_density。固定r/q/Γ下的真正H及发展积分精化由后继实现，不用评估加点替代。

程序输出离散矩、真实角尾、全肩有限采样Gram/κD、末帽转角、完整焊缝二jet误差、最小面积、支持范围和全材料网格。D_bound_sample只是离散2max|X|，不视为连续D上界；有限κ及支持也不是全时reach证。ellipse与原Γ两臂都要独立支付新全域几何。

全部原source/shape/field/mixed四工件的run/job/artifact、ZIP/成员SHA在.github/workflows/visible-larger-c9e73f4a-volterra.yml逐件认证，固定参数在c9e73f4a_volterra_driver.py。输入来自2286/2228、1c357射线场和c9cfd21b实际mixed step5；不混用其他step3。根已整读五个完整源码和工作流，核对实际C²重建、真帽和密审计的不同责任；两个正式设计分支实际回执如下。

完整源码|bytes|SHA256
-|-:|-
computations/c9e73f4a_true_volterra.py|11586|f595123c7305b5a84708378fea31d8eaa82529e6e2bf3e3d3201ab427bbaac72
computations/c9e73f4a_volterra_physical_fit.py|2759|556585773b589451e4c1f6338e08b7bf28971143e4a710fc868df58a32a41e6f
computations/c9e73f4a_volterra_free.py|3805|006efb480ed54f5796e2a5bad536ba5d34da3d067fa5eade48b7119fb199c379
computations/c9e73f4a_volterra_joint.py|3894|454d842ea16b47c4c621ca4fd2b5e0db0e93790b054f87344576bbd5c863d3a7
computations/c9e73f4a_volterra_driver.py|2234|844c4b345c8674be5d073edb09bef6bda9f4ce96b96444b4fd12a4dc0a128756

实际启动：c9e73f4a_volterra_driver.py source.json shape.json field.npy mixed.npz output/maps --waist original（或ellipse）--steps 12。完整系数、失败、parents、manifest与full-material.npz仅在该run的Actions工件，科学源和参数留题内。现有理论R1313所需连续精确Codazzi/端矩，以及最终1e−6和固定输入到容差，均不由本轮有限离散计算自动支付。


## 实际正式12步设计回执

[47462135974](https://github.com/Rogerhu12/math-research-public/actions/runs/47462135974)，提交60bb78e28892f52b8d27ec4182e2af07d0546dc5，两臂均completed/success。主代理分别完整取得44704/44680字符日志，整读每臂23条科学/输入/manifest记录，不把执行成功等同几何合格。

真实指标|original，job145489990963|ellipse，job145489990513
-|-:|-:
初始实际世界Gram|.2163843590358029|.4439182440348799
末态289角×3审计Gram|.11660320852900966|.1516847828180855
末态577角×5审计Gram|.11686487175311797|.15174197469534506
末态采样κmax·(2max‖X‖)|11.69896506401371|11.686271768103271
末态有限2max‖X‖|2.577875063162849|2.5698136441149346
腰见证/该有限值|.20109768395018346|.20172863553245823
两端发展位置差最大|.024289856122488386|.04247082653284542
supθ∫abs(F)/r ds，离散|1.6214014458167567|1.6957082903293135
末帽转角绝对值最大|.06127907326456325|.073725918921146
端二jet焊误差最大|3.3306690738754696e−16|8.881784197001252e−16

上表有限2max‖X‖不是严格全像D上界，也未必等于有限点对直径，故报告的乘积不能不加说明写成已证κD。两臂都尚无厚度证、全域Gram或固定输入容差收敛。每步记录先前训练值和实际接受倍数，完整12行及参数在science.jsonl；训练的末次前态峰.10119805/.13761891不能替换最终独立物面审计峰。

末端离散B/P矩分别约(3.32e−17,7.07e−15)与(1.17e−16,7.92e−15)，而真实帽角尾(H,B,P)分别为(1.25390e−5,1.41791e−6,2.12181e−5)和(9.24369e−6,1.20236e−6,2.44081e−5)。原Γ的腰P尾约4.97e−5，椭圆约1.93e−13。这些非零尾和径向积分误差必须真实处理，不能由C²焊缝回执抹掉。

original工件15907056677，ZIP4561794B，SHA256 c15ceb75d1e053ce1313f5b7a99d90df828971678facf7be2594e7307cac3416；ellipse工件15907083816，ZIP4590145B，SHA256 be59a14b76a37c05aaa9d4a2d9e96d666d2d7c2bedf9196219dff55ed67f279e。实际runtime为CPython3.12.16；以下都是SHA256。

完整工件成员|original|ellipse
-|-|-
parents.json|c525099ba8a46803bf3580e344e50a1a175d02448cf8d7d0660cac5201514a47|c525099ba8a46803bf3580e344e50a1a175d02448cf8d7d0660cac5201514a47
science.jsonl|25dc5d5c3486e81c06321251c609d5ff806e194b2e3793fc60089b0f70713641|31780eba2a8009a0bf93ba901e8a849c3325d3353ebcb0933079c30f6b7abc34
maps/full-material.npz|63eb08bebc736c5a32f26b066d54cb7c3109f1feeb1cb66bc04e76201a1c562b|c3c9740036fea848842e3ff17f14eb82c47192f01bc840535c3178e3f044f675
maps/checkpoint.npz|d0ad1fd266f7a16802558fe06cbe50aaf1d3b9ca7c074b496bc057192f125069|48037a5273f10e168888a87e4bf5f6947e29336845ba05ca5d32c07cbc57805b
maps/field-final.npz|2fba167bca193b91c2fcd15bd702c46176a9bbb7738ae11a408a6681c2bccfa0|3f0bfd8fbb40bfc3e405f6f515c9849d65e6542e2475fecf9f4806f6b1253ae7

这些全材料网格是诊断物件；其误差不满足最终交付标准，不能拿它们宣布交付完成。下一固定输入只接各自的真实field-final.npz，不从零H或旧小样本重新开始。

## 已完成源码的真正固定r、q、Γ后继

新增完整c9e73f4a_fixed_shoulder.py（7558B，SHA256 82865711f0c8ffb7311632a64bd6b9fbf540b7579d9db070c7a90f08c79dd390）和c9e73f4a_fixed_shoulder_driver.py（3112B，69491a397eb9f486aadfec656a97379e2b3f667f15946bc31c9626ef2172221a）。工作流.github/workflows/visible-larger-c9e73f4a-volterra-refine.yml为5888B，SHA256 ec87c7e091ee808180c04082a4cf3a15cd718de8b4846de5ad2f569899a41333；逐件核上述两个不同真实父的ZIP/成员，并沿原四工件恢复原完整输入。

固定对象b在整个两层运行中不变：r及其一、二导，滚帽q/转角、腰Γ与S/r0/rho全部固定，另在4097站记录fingerprint作实现核验；这些采样hash不被当成函数全域证明。父曲率/度量由同一源、全部14个控制系数和同一算法重建，原165站的r还先核与实际归档相同。

第一层继承非零H，将原19结点和13结点修复空间合并，增加到68个双频、217径基础站和9个活动双频；第二层直接读取第一层的非零H及全部实际结点，把每个结区间平分，增加到84双频、285径基础站和12活动双频。三次H加上独立S5末端权的整个旧函数先最小二乘重建，转移误差必须<2e−8；并不是仅把旧末端几个采样重新拟合。每层记录实际未知数与源径圈数。

所有H、全部1001个原r样条结点、freeR真结点和拼带切点进入共同积分分区，逐片11点Gauss计算两独立Volterra端矩，再严格在该离散高阶规则下重投。不把投影所致非零H改变冒称恒等复制，逐层输出moment_projection_H_change。先前165站Simpson锁的离散帽矩不能替代这项连续积分责任。

真实发展使用两个Gauss时间节点的四阶无交换子SE(3)步，两个指数都含其完整平移Jacobian；物理源角数301→369也实际增加，随后每层做两张更密的独立实物审计。每层五次真实H求解，另在至少2max频率+1角站检查试步后才接受；真实Gram、主曲率与径向直径预算共同进入接受。两层状态和全材料网分别保存，全部冻结fingerprint和控制值不一致即失败。主代理整读核/driver/workflow，复核SE(3)系数、端重投和真正传承；正式两级实际回执如下。

同时记录本题腰有符号面积缺额、全肩有符号剪切和加权平均Gauss残量，作为R938已有恒等式的实际诊断；有限积分闭差不当成新精确解。两端真实矩、微小全域谱、曲率与非局部reach仍须在同一最终物件完成。


## 固定完整输入的两级实际公开回执

[47464008808](https://github.com/Rogerhu12/math-research-public/actions/runs/47464008808)，源44fe95d1e0536132bd738d22633d3200d127f799。original job145496168881、ellipse job145496168503均success。根分别完整取48868/48836字符日志，读全16条科学/输入/manifest行，核各层相同六fingerprint及固定metric_and_cap身份。两层每层五次是求解尝试，不承诺五次接受；actual original接受2、5次，ellipse接受5、2次，零接受行完整保存在工件。此前log的“每层5次接受”据此更正为五次求解尝试。

实际量|original第0层|original第1层|ellipse第0层|ellipse第1层
-|-:|-:|-:|-:
真H未知数|241|625|241|625
物理源径圈/源角数|222/301|334/369|222/301|334/369
非零H复制误差|1.5044e−14|2.2510e−14|1.5266e−14|2.3023e−14
实际端矩重投H改变|5.9478e−5|6.4868e−7|3.5053e−5|1.1372e−6
独立较密实际世界Gram|.11718812334351211|.11043348801258832|.13884031729647228|.13555447646873614
采样κmax·(2max‖X‖)|11.673780896231849|11.645453852377036|11.013543385413186|11.031251372249285
有限2max‖X‖|2.578653361232283|2.5804332238901067|2.5675637220075345|2.5673765323161915
腰见证/该有限值|.2010369879522106|.20089832200093358|.2019054076658584|.2019201287675222
两端发展位置差|.024021924283063482|.021756273072540116|.03350657683030002|.03724428472070865

较密审计是第0层611角×每片5点、第1层747角×5点。真实两端二jet闭合最大分别4.45e−16、8.89e−16。最终原Γ腰P角尾1.98113e−7，真帽(H,B,P)角尾(3.47263e−6,3.46862e−7,5.87103e−6)；ellipse腰尾1.25234e−13，帽尾(2.81618e−6,3.83856e−7,7.44392e−6)。最终supθ∫abs(F)/r ds仍为1.59428650734、1.55718071164。不能把严格端焊当作Gauss或角尾已归零，更未达到1e−6/全时reach。

original artifact15907828135，16668121B，ZIP SHA256 a2c23c8931a51f120e3701ff412df45ed69cf8f518a9dd5a308104d7bf73f240；ellipse artifact15908263954，16750724B，ZIP a350657b8706b1a28db2d0fb80cd8ab9f407a01775c72403052248a816287f68。实际CPython3.12.16、NumPy2.5.5、SciPy1.18.1、OSQP1.1.3、Clarabel0.11.1；完整输出SHA256如下。

工件成员|original|ellipse
-|-|-
parents.json|a53f6ec69e47a874ce60eca746cc696964cc3fd9e98b89d57fc0fa4281045f3f|e8d774e9d449b5e025133d83a44d82e2a1b8dcda25fe09cf9c74861ab6cfd8d7
science.jsonl|3df9317766e5f7905429561a95bc5bf058bc63dfd77161b0af086d424e712b29|e9decc405f5a92cad94c0feab3b9504c8c7177d23fe23edf97f8542b5efd8606
maps/level1-world.npz|b25f233f3c6d92d87f137dfc1ddb2d6efbca680fe76c357642853131eef32bc8|70346d94b2bc88eb8898ae8e76e4bbc196823d7f0c9f5d4ff13e886f46b2e32b
maps/level0-world.npz|60fa7a80aab15c66c18dd720c0a4a489f028042a82ac3cc0aa5d6e0c30176e2c|454b44a6f5a784b03de9cf0f95009790255b18013c75cd7ac75ba62065c03fb9
maps/level1-field.npz|ef3f79284d17c96d7ac0f65a980bc1ce29cea6cd50ddd9b00ff131893dde1845|881d7cd3174474e2ad4553f3f2c0e4629b08a155e9ed26bd9765bd87b8097500
maps/level0-field.npz|ac1bd76f77dadcc44db1a33d0771d99cd4afffa53eaeac72c95931a21f0f80d0|f8f4652f17ed1f597868f2a348e7d4f8ab55ee40cab953bddc6fee1e0ce11cfa

## 直接接真实625列末态的全物理主值后继

新增完整低内存消费者保存全部参考函数：原半径分段幂系数、半径控制样条、S/r0/rho、全部门位置、腰定义及真实滚帽q的结点/系数/底帽，连同原输入SHA存为fixed-reference.npz。恢复整径函数公式，不把4097站fingerprint作为其定义；重建半径与归档核到2e−13、二导核到1e−9并逐项打印实际差，两层使用同一b对象。

实际Cartesian审计仅在内存保相邻两个源圈，完全采用原CF4架/平移和五次Hermite二jet，不换世界定义；原Γ正式父369源角、747审计角×每片5点已独立重放.11043348801258832、曲率预算差1.1e−11。物理主值变分直接计算双端空间架、真Gram两特征值及曲率/直径方向；角积分的变分与有限步CF4存在离散差，方向不被当成严格Jac证明。OSQP状态1、2、7均只给试探方向，所有实际接受须重新发展真世界并过较密145角护栏；完整更密实物审计另报，仍非全域证。

新入口只接original实际maps/level1-field.npz（ef3f79284d17c96d7ac0f65a980bc1ce29cea6cd50ddd9b00ff131893dde1845）。第一层恢复625未知空间，5次170列实际尝试；第二层继承真实非零H再平分全部H结区间，84→96双频角尾、12→14活动双频、285→361基础径站、369→417物理源角，5次200列尝试。每次接受原子保存，两个层次各作两密度审计和完整网格。冻结r/q/Γ、所有真帽和腰端物理输入保持；这不是换g加密审计冒充求解。

完整新增源码与SHA256：

computations文件|bytes|SHA256
-|-:|-
c9e73f4a_frozen_port.py|2904|5341e64bb3821298c7a3a58cb65aaef30ef63f32bd7e294319185b82fc46cc23
c9e73f4a_ring_audit.py|5161|1c1cad269deced13ff7cab3ad54d5d9e74f680a404e4127eea8fccde0fafc1f6
c9e73f4a_variational_shoulder.py|6554|2dff3b0492fed250e4910a59d49251d8778e9f1c3dc05a8a980267fe7aaed614
c9e73f4a_principal_driver.py|2711|9cfe33564ac7150fa1d9a64c76dd69f8bb3b7a6b92b3ebc07c8ebf9e33b0e24f

工作流.github/workflows/visible-larger-c9e73f4a-principal-shoulder.yml（5541B，SHA256 0213bddc8659a098d9c90ee499216d2dd5fda09a8f9de239b796ae7bcf97a15d）固定上述实际runtime版本，四个真实ZIP/成员逐件认证。根全文审四新源、继承的Physical/CF4及workflow。正式回执续收；较密世界若比有限护栏曲率差，照实报告，不用护栏数覆盖它。


## 主值后继的完整实际两级回执

[47466672013](https://github.com/Rogerhu12/math-research-public/actions/runs/47466672013)/job145505074883在源3c163b75893001732587d389f6480d4aee942830上success。根整取53909字符官方日志，读全25条科学、输入和manifest行；两层完整参考身份始终bc278705fe1d62b3b13d2f436557d3b15364333e7795ab9dcca184f09d1d6314。第0层五次均接受，步长.055,.17,.17,.17,.17；第1层四次接受，步长.17,.17,.055,.055，第五次无接受，真实失败尝试未抹去。

实际量|第0层|第1层
-|-:|-:
真正H未知数|625|1441
物理源径圈/源角|334/369|389/417
双频尾|84|96
同一非零H复制误差|1.292022044907526e−14|1.1393663790215669e−14
端矩重投H改变|9.270362255620057e−15|4.799793232133071e−7
第一实际世界审计|.09974167342997636|.08349211590610028
第二较密实际世界Gram|.09965862889004817|.08463196662088174
较密κmax·2max‖X‖|11.196374386212502|10.8617110252722
有限2max‖X‖|2.5772388293475568|2.570986696965899
腰见证/该有限值|.20114732822266962|.2016364788377813
两端发展位置差|.01753379769899303|.02351660765522473
supθ∫abs(F)/r ds|1.6902759267958307|1.9988050722730322

第一网分别399角×每片3点、447×3，第二网747×5、843×5。有限径向2max‖X‖不是已证整像D，也不是点对距离下界，故此列>10本身不作严格reach反证。真实闭世界的Hermite端差校正显式将端二jet置零；日志中的校正前重建末二jet差为2.7611468667032568e−11、3.017341931865758e−11，不冒称已复现到1e−16。

末态腰P真角尾2.166322554675304e−8，真帽(H,B,P)尾为1.853644906641555e−6、1.8641455345677627e−7、4.880084321444433e−6。高阶离散端矩余量1.38e−16/1.50e−14；有符号W=.3805526337555406、平均Gauss工作=.049506439266150226，离散面积闭差−.0016604017246001357，不是精确面积恒等式的已付零余量。真实世界Gram下降而源F积分上升，后继必须直接审世界，不能以源代价冒充物理改进。

完整r/q/Γ描述归档为fixed-reference.npz，运行中的PPoly浮系数负责数值重建。若作精确C²定义，应取原1001个binary64节点/值及夹持端导数0/−1所定义的唯一三次函数，再加同一精确门与控制修正；不得把分别舍入的PPoly各片当作自动严格C²。新的消费者须补存原节点值/端导并计入二者实现差；原全部物理参数及参考身份仍保留。

artifact15909443200，ZIP25928455B，SHA256 e57b74bd4ecc33e6a4f9041060b569e28f2b7c94eb4138cf14340acf7cbcf915。全部输出SHA256：

工件成员|SHA256
-|-
parents.json|d2ce4765949be3af57a18552d9f68758b1d53efd3d625b01dd96254efbbd706a
science.jsonl|5494ad3bc492f6c2ca92b4f1e46f0fa30f7a766a6be44764725a5d71e3efe4a0
maps/level1-world.npz|a13e42f4a7ea2d70ce60610df92a0331b9910fcda440cfbd7be12ec45ce3e41c
maps/fixed-reference.npz|850c9e97f41d916c03949fdc1c707fe898c8c5a1ee5c018569ae74d1adf1e6b5
maps/level0-latest.npz|ac140def9e9d6f35ecab7286502fd622993674bd2564f207fbab5c58c890dd83
maps/level0-world.npz|6d3e58992d83a60fd0cdd2917edd0d6beea7069ae5bfa69468f748f128857b08
maps/level1-latest.npz|96a0ae19aaa6af2cca870b34188e058c4fe071253b67377314a86d1d7b2966cf
maps/level1-field.npz|8f79b90b77fc33ce35650dd72d63c644f5053a0bea13d060268823b5e7f6d62d
maps/level0-field.npz|ea1fd522d5a1a493009e0d02e39228dbc745fccc24f99c07d9d90bc6c2d97226

实际父8f79和fixed-reference两个完整成员又由后继消费者独立下载核SHA。新实际非零Cartesian形变必须在其上接续，保持源角定义和全部g/r/q/Γ；本回未达到共同g门槛、全角尾/全时厚度或课题完成标准。
