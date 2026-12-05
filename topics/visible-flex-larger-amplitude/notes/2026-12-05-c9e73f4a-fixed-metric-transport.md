# 实际7add末态的固定g材料切向伴随与真正增模

Astra-larger-c9e73f4a-20261205。未完成。本文记录实际固定g伴随求解、真实末态的严格厚度失败，以及保持完整输入的宽肩纠正。父不是旧坏g或较差本地试态，而是[实际四设计/两冻结精化](2026-12-05-c9e73f4a-true-core-shoulder.md)的唯一7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243，全部固定g为58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686；同一个guide为79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532。三者均从run47457643972/job145475038683/art15906213433的实际580866B ZIP逐件核SHA恢复。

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

first_gram.py仅在Bank中增加127B伴随hook；原接口不带transport时逐字沿旧计算。父实际归一化谱转换及新正宽芯都保持。主代理整读完整新源和工作流、核唯一127B差异，并检查所有新Python语法。正式接受值和最终身份已在下文登记；仍未完成收敛。

## 正式发布前的实际父身份预检

执行器恢复后以同一实际ZIP重新恢复7add非零父，主代理整读3行完整anchor-check.log：锚前后两坐标一jet及Gram核验差0；1207个活动shape列新/旧sup范数的六分位为[.0038214277,.0376905862,.0796276234,.2174532755,.4362442069,1.1059445338]，全列最大范数105.0733561942→5.95794692218；固定normalizer的双边FD相对差3.01005444e−9、2.92207971e−8。实际3046×253、921 guide站复现父peak=.0043991280861423844、RMS=.0023400550784039016、Jac最小.6698552354855198，3259个移动见证。四个本地git hash-object与本文原源blob逐字一致。该预检只验证真实父恢复及新Jac，不当成一次新的接受或误差下降；正式任务继续。


## 五步加三步真实固定g正式回执

[47462135764/job145489990687](https://github.com/Rogerhu12/math-research-public/actions/runs/47462135764/job/145489990687)，源60bb78e28892f52b8d27ec4182e2af07d0546dc5，于2026-12-05 02:03:12 UTC completed/success。artifact15908965704，452536B，ZIP SHA256 371e3667e505634bbac64da83bd062443a3529ae55bf5f5c8a7f9a0882239cda。根完整取得91380字符正式日志，整读42科学行及全部输出SHA，核全部实数有限。第一锥status=Solved，其余为AlmostSolved；它们仅供试方向，真实接受仍由非线性全调查及几何防护决定，不能用近解状态宣称锥的最终误差界已付。

|阶段/步|实际接受α|实际调查峰|
|---|---:|---:|
|transport/1|0.65|0.00420539728675873|
|transport/2|0.38|0.004063292913378055|
|transport/3|0.2|0.004024892509585227|
|transport/4|0.2|0.0040015471716276976|
|transport/5|0.04|0.003998332200967418|
|enriched/1|0.2|0.0039602649808499115|
|enriched/2|0.2|0.003933141471987477|
|enriched/3|0.2|0.003909756292527554|

角模8→10时真实材料六jet最大差2.22044605e−16、Gram差5.74627152e−16，物理世界与目标完全保留。末态4880×253、1841导引站峰.003909756292527554；独立4886×253错位峰.0039111630088214605、RMS .0023593610730922258，最小有限Jac .6739863016090352、v_t .7003624971636357、角导 .8090808861071627。8个材料起点×24相位共192个有限case峰.003852001353640996，固定目标协变误差3.35412339e−12。连续g的129片/903正叶|Kg|<14核保持；这些有限图/相位数不支付全材料Jac或整域1e−6。

原有限几何报告Dsample2.569973676653803、κDsample9.998922400361659、有限法弦比.10004782405632495，**以下连续核发现真实窄峰，这个末态不满足10%厚度**。约.00391不是一个合格最终解。完整SHA256：

|工件成员|SHA256|
|---|---|
|states/material-transport.json|14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7|
|transport.jsonl|203581f9169114196ebcdb82e6c2a622a847fef31a6506697f942d67d469de58|
|states/state-model.json|3f64e99b4daeb7a21111dbb6e5ee0817c8f65648a9ee190d9790925d33fb0727|
|states/enriched3.json|414c60ed47dd3900cf06860ba9149384f3603ab098726ae854e07ab6109f6a49|
|states/transport-final.json|414c60ed47dd3900cf06860ba9149384f3603ab098726ae854e07ab6109f6a49|
|states/transport5.json|454f857d149312528bf7541e46b405d62cf2b73318db217faa485cfdc92f59c0|
|states/enriched1.json|646b81a3cb3b0d71bcb4027d083f82e43837faec09b0eafbd888c5a7607e06fc|
|states/transport3.json|6e0abfa49fc5bcf09f482f955f9aa5ae14f6e7ba71833f8d8b8f857a5ecfcca9|
|states/transport2.json|8edde103dcc6f9738d704bf3189fc64652ef6e81cceeaf82f297278618bec2a6|
|states/transport4.json|91333e83aa3a79a9f0129983c29afe34e64def78fe797fee9d6b8b881e74f7a2|
|states/enriched2.json|973d8f660d2700dcaafe7c50adca4bc30288174ba1a131b3ef4c71f9c2502277|
|states/transport1.json|97d0c5afed1701742425f159c82937df1ac2cff539f1b1cdc195a74a08684a91|
|inputs.json|ec2da037196daf1536423028b988cbcf7e96033840f1bade6db932aec5f579cd|

## 同一414c末世界的严格曲率反证

末世界唯一身份为414c60ed47dd3900cf06860ba9149384f3603ab098726ae854e07ab6109f6a49。沿用[7add有向核](2026-12-05-c9e73f4a-refined-thickness.md)的完整实际有限曲面，把全部152真径片与128频因子精确还原。新上界全核40578盒/39745叶，最大深度7，最小正界4.7675254774498422e−7。真肩点t=.374931376096、u=11.5π/512与其未标反射点给严格下界，平方半径余量1.7470386179940786e−5；因此2.56996<D<2.57000。

在第48片local_s=1，即真二进结t=3466134040483511/36028797018963968，取u=1265π/32768。C=389112807/10⁸时，C I±II的第1个Sylvester行（从0编号）的有向上界为−3.1576358185623499e−16；C=10/2.56996时对应上界仍为−5.6479521747550687e−13。点处面积平方严格正，所以至少一个真实主曲率绝对值大于3.89112807。根独立核精确乘积

$$
D\max_i|\kappa_i|-10>\frac{108736943}{2500000000000}>0.
$$

闭C²嵌入若有reach≥D/10，必要有全部|κ|≤10/D，此处已违反。故414c不能是满足题目厚度的物件。这个严格失败仅排除该世界，不排除同一个58e g的其他世界。目标法管R=.257002和C=3.8909只是曾尝试预算，未通过，不得由其正的极区余量宣称全管成立。先前tube运行150/152片通过、48/49深32未闭；随后单点反证定位实际漏峰，不能将“未闭”写成通过。

根独立实读全152径D行和4行point.log；完整6229623B packet SHA256 2065f87ffc516746ba67178bb580c744abf7bcf5e00ecf6ff7aeb3e324beaa23，657B packet.json 632e393ff5322fb1330f2b218e10e203a7bcfe8edd27b7f6bf0d48a04c653d03，13261B diameter.log afa0d624c6b5a89eeea279ca2056c4e5d6e9db93c9a34fa3e03310ad09e359eb，398B point.log 3b3e1ae8ce5a2a0a0247b485cc49f7507c303f027047f806291fd847c4263a4c。

完整核参数化改动保留旧7add默认源/预算/包定义：refined_packet.py 7281B、refined_bound.cpp 8218B，支持完整stateSHA、Dlo/Dhi/C/R及真下界见证，再在point模式对指定片/点/有理C严格反证。独立transport-geometry工作流直接核四个真实ZIP/成员，152片D和同一个点，不再请求已知失败的414c全管。公开实际回执续收，全部生成数据仅工件。

## 保原载体、完整g与所有端点的宽肩纠正

下一入口直接接414c完整非零末态，原material-transport.json和state-model.json都逐SHA恢复，锚仍7add，参考仍58e，guide仍79ed。严禁对新父重算载体而丢已有非零偏移。实测复原普通峰.0039097562925274314及错位.003911163008820715，与正式相差<8e−16。

新增35个宽径B样条/低角模式的协同方向，通过精确结点插入表示成现有1305物理系数的组合，并与全部细方向共同解。组合列的曲率敏感度按完整列重新算；旧逐系数信赖矩形限制了这种协同幅度，不构成整个细空间不可能的证明。两条镜线长度残差及四类边界能量的真实形变导一起约束。真实参考谐函数拉回材料图，保持原场，计算真实度量能量及共轭流；此离散诊断不当作完整Dirichlet问题的区间证。每个参考行计算分块避免大N×1305数组。附加积分进展墙依次要求.76/.94比例，第三次重试撤销附加墙，仍保原全部实际几何/张量接受条件。

新每步几何先在**每一个**真实B样条结、底片结、三个释放片断点及滚帽接缝各取257角，逐结筛竞争极值再作六轮7角局部搜索，加入真实主动壁；不会因相邻径点更高而略过本结。414c实测148结、324个竞争峰，捕到κDsample10.000097177323788、(t,u)=(.09620454545454546,.12125392170249956)，修复先前漏峰。它仍是有限防护，最终还须同世界完整有向包围。

先复原原1841站调查并作4次真实纠正，再材料10→12增模，并在同一g再2次真实步。非法厚度的414c只作为中间父，所有接受须真实调查Gram下降、κDsample≤9.99996、材料见证和法弦防护；最终新世界另付连续几何。完整新增源如下，shared true_core_joint只增加351B可选strategy/逐结检查hook，不设策略时旧算法逐字不变。

|computations文件|bytes|SHA256|
|---|---:|---|
|c9e73f4a_shape_integrals.py|2403|39b69c54486b6fba2472f34eda9ccb6e065148a15c09fae2e0933adfac438f10|
|c9e73f4a_physical_hierarchy.py|3469|32e9ac0ae754f8aced9dc211c187624bf29e14cacf308a00b3a77d24294f4f07|
|c9e73f4a_boundary_forcing.py|4739|9eb03976cfcc4c89c60fc3e497f8015d40fb163dfe53473590b4c32bf8b6a633|
|c9e73f4a_boundary_tractions.py|3423|1cc7e186a25bcfd54f37d33ea917b48ea930a4e6eb05e7d79afa340a2576d7c2|
|c9e73f4a_hierarchical_step.py|6427|283151b306eac6e8495b420f2a696eae29050cb70c38284b3a065f2be0157598|
|c9e73f4a_wide_continuation.py|4242|d416387354ed054ea0393f79e04579b139543d0a86635be63845a74322cf3ed2|
|c9e73f4a_true_core_joint.py|10815|41c4d3b058b47b9f861c6d9420e8317af6a3b84605bcc4bc622a04e319b87337|
|c9e73f4a_refined_packet.py|7281|6624c7003c22bf5d9b6d63c6a3b6b1cee9d4850c3a188e0210fca82954a56425|
|c9e73f4a_refined_bound.cpp|8218|e6eb76348bf58921b94cf52f4c00892f45d2f048f25e69a8bbb3af115cd4def0|

工作流visible-larger-c9e73f4a-wide-shoulder.yml（6393B，c6ab35ac3ad57c5f52920269a4177dfb035752c51daa56d95cf80699c18b2abf）和visible-larger-c9e73f4a-transport-geometry.yml（8263B，05f232bf57f9601fa8620d5bf9361d83f3035b9b03ce50e92d1521866bf77b38）分别运行新真实纠正和已定位的严格失败复现；完整路径均在.github/workflows。实际依赖固定为父NumPy2.3.5/SciPy1.18.1/OSQP1.1.3及Clarabel0.11.1。旧两工作流只按本提交标记跳过冷重跑，其原输入与入口保持。根全文审新增源/工作流及仅两处shared hook，核全部真实父身份；正式新结果继续收取。


## Formal414c exclusion and actual six-step wide continuation

The failed414c thickness proof was reproduced by [47467668780/job145508392194](https://github.com/Rogerhu12/math-research-public/actions/runs/47467668780/job/145508392194), sourceab2a38c65f30418cacf0005dc19d44710857fbaf. Artifact15908884752 is1173364B, ZIP SHA25654538fc73d8a57e03b2fbbe80f9c7c91390915c4efa62d9390b18709031df69d. All152 diameter pieces passed (40578 tested,39745 leaves,depth7), giving2.56996<D<2.57000. The strict negative curvature pencils have upper bounds−3.1576358185623499e−16 at cutoff3.89112807 and−5.6479521747550687e−13 at10/2.56996. They independently reproduce D max|κ|−10>108736943/2500000000000. The exclusion concerns that complete414c state only.

|formal failure output|SHA256|
|---|---|
|physical.packet|2065f87ffc516746ba67178bb580c744abf7bcf5e00ecf6ff7aeb3e324beaa23|
|point.log|3b3e1ae8ce5a2a0a0247b485cc49f7507c303f027047f806291fd847c4263a4c|
|inputs.json|5070c2affed93d20e30ca04a3092c7f54ab09351f94c6f794e373c0e9a4cce82|
|packet.json|632e393ff5322fb1330f2b218e10e203a7bcfe8edd27b7f6bf0d48a04c653d03|
|diameter.log|afa0d624c6b5a89eeea279ca2056c4e5d6e9db93c9a34fa3e03310ad09e359eb|
|verified.json|ef2d6f3a039459bf8f7504d527e241ac0b800ef559a0b894a5f6c44915d44524|

The distinct wide-shoulder continuation completed in [47467668839/job145508392626](https://github.com/Rogerhu12/math-research-public/actions/runs/47467668839/job/145508392626), at the same sourceab2. Artifact15910807668 is409008B, ZIP SHA2561224aebc7c500bf89ccc515ab16fbf524764901399ade03a40b4820f44b0fa35. The root read all35 scientific rows and all11 output hashes. It preserves the full58e target,7add anchor and original nonzero14845 carrier. Six actual accepted steps were:

|stage|accepted multiplier|finite fixed-g spectral peak|complete state SHA256|
|---|---:|---:|---|
|wide 1|0.04|0.003907905256616592|c43082e995cb2a30afe35e13f3b70c5f88538274ff6764576588560d28afedb2|
|wide 2|0.04|0.0039071525750029815|e1ffe8b67cc4a64e94082be2d74192ac57b6f9d018d6cff61554611600e99e25|
|wide 3|0.04|0.0039061041311097187|ca2d4cb082632f0e3c63f1792431de1e399cc47fe4ea20bca527879710849b9e|
|wide 4|0.1|0.003904464743621982|e46a0c2d1bcb08829f9afa3275ec6f0443ec08eb45bab855b00ef50b6cf0e28c|
|wide-refined 1|0.04|0.0038994956885983843|042b593906972e0358815f02236a3a7dae45ebda97dafed5b6ab585db30ffb12|
|wide-refined 2|0.2|0.0038812803557163756|2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f|

The actual10→12 material enrichment copied all six jets within2.220446049250313e−16 and changed the Gram readout by6.096739866429113e−16. It retained the identical physical object and target before taking two further physical steps. Both final4880/4886×253 surveys peak at(.2284090909090909,0), with .0038812803557163756, and sampled Jacobian minimum .6741847167203571. The192 physical phase cases give .003807699415839045, target covariance1.8399974617492286e−12. These final survey peaks already convert each physical-normalized eigenvalue λ to abs(λ/(1+λ)), so are target-g relative scores, not raw conic epigraphs.

The final finite geometry readout was Dsample2.5692389464298633, κDsample9.999466422098246, max|κ|3.8919955016224557 at(.08923911051063052,.11802316506648582), and a finite chord-radius ratio .10003207556938412. Those samples alone did not prove reach. The subsequent complete **new-world** diameter, normal tube and805×256 material-map computation is now proved in [R1316](../results/R1316-certified-wide-2396-shoulder-and-global-material-motion.md): 2.56922<D<2.56926, reach≥.256927, detDP>.6291157. This uses neither the failed414c tube nor the7e1 certificate as a substitute for actual evaluation.

Each of the six cut-exchange solves reached its20-round cap while still discovering87–102 geometric rows near its final rounds. Their final whole-work predictions .00404–.00463 were above their active epigraphs; the first returned Solved and the next five AlmostSolved. These are finite linearized solve statuses. They are not certificates of a converged whole-domain minimax solution. The original side constraints, physical candidate line searches and changed peak locations explain the small accepted multipliers. The new route adds independent Cartesian directions and continues from the real2396 state.

|complete wide output|SHA256|
|---|---|
|states/wide-refined1.json|042b593906972e0358815f02236a3a7dae45ebda97dafed5b6ab585db30ffb12|
|states/material-transport.json|14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7|
|states/wide-final.json|2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f|
|states/wide-refined2.json|2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f|
|states/state-model.json|3f64e99b4daeb7a21111dbb6e5ee0817c8f65648a9ee190d9790925d33fb0727|
|inputs.json|586e170039518a51e967b2d81bb70ea5c6aa9525952a0535714b28a702b025e8|
|states/wide1.json|c43082e995cb2a30afe35e13f3b70c5f88538274ff6764576588560d28afedb2|
|states/wide3.json|ca2d4cb082632f0e3c63f1792431de1e399cc47fe4ea20bca527879710849b9e|
|wide.jsonl|dcebcd1d83cf58e4f40ce6745fddeea9c66ef3c421789bf51dce5803c165a8b4|
|states/wide2.json|e1ffe8b67cc4a64e94082be2d74192ac57b6f9d018d6cff61554611600e99e25|
|states/wide4.json|e46a0c2d1bcb08829f9afa3275ec6f0443ec08eb45bab855b00ef50b6cf0e28c|

## Actual cancellation of the earlier five-hour phase-cone job

The older source0a273a90b7496b3ad35bc7f95676542af035bb1f launched run47442378323/job145423142051. Its step9, “Solve phase cones and the full physical radial graph”, was actually cancelled at2026-12-05 03:55:30.356 UTC; the later manifest/upload steps completed. The root read the actual job status, full43,652-character log and artifact metadata. This is not a successful five-step solve and is not a mathematical refutation.

The only scientific rows were warm_transfer and actual_parent. The latter reports Gram.016706829062979763, sampled D2.5671620791339533, κD10.00038879433395, material ratio.20193688155828032, leaf λ range[−.002114420116331761,.0005133403852939939], any-fixed-leaf gauge floor8.690335143275e−5 and the chosen-reference floor.00015466051712009765. No accepted iterate, complete final checkpoint or five-step numerical result was returned. Its remaining partial bytes are preserved as such; they cannot be carried into the new3675 continuation as a solved parent.

Artifact15914127239 is1261B, ZIP SHA25674506dcecac5b50076d8ac7516e6c83b0b87f610a3d543448c7da706b9fad712. The actual cone.jsonl is614B, SHA256a5818bfe01439e23c30bea2dd06b6c805df32ba07e786f216743ed290ec4be9c; input.json is288B, SHA256a2c34b920bcfb5cb871f442c05959b324c4aaee178b2b1e9e1d6d07d763620fd. Original source, complete inputs and failure/unknown scope remain available. The original five-hour run is not repeated merely to try obtaining a different status.
