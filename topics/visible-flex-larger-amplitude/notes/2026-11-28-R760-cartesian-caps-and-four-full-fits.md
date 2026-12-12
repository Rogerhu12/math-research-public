# R760 — 真 Cartesian 初帽、较缓返回墙与四项完整物理求解

会话 Astra-larger-e4e2a2bf-20261126。**全课题未完成；本件登记一个真正改变初g的输入和四个完整实际过程，不把原R758的失败读数移作新输入的费用。** 旧初帽的严格K>21000障碍已另见[R760原输入排除](../results/R760-original-R758-cap-intrinsic-curvature-obstruction.md)，原四路全部返回见[R758全记录](2026-11-28-R758-curved-crown-four-complete-fits.md)。

## 新输入的已证明范围

[完整初始厚度与活动两端证明](../results/R760-cartesian-cap-join-initial-global-reach-and-exact-active-ends.md)定义以下唯一新初场：

- 真实上返回弯段长 .95、初截高 .92、最大角速度5.4，四段平滑转向1.44/.71，初/全相位缩放分别<.356/<.833。原真实固定圆握及左右两半闭合保留。
- 两帽采用真实宽 .007 的法向平面领、1.5e−6端平高度，内部完整椭圆碗采用物理Cartesian二次函数和q宽 .014 的紧支撑延拓；两个支撑分离。领物理Hessian范数<.5、整个Cartesian碗<1.87，整体初帽梯度<.00075。
- 原完整闭曲面初始reach≥.132、D0<4.01、固定握径≥1.40。基线全相嵌入与初末整像held>1.09按完整证明；两完整活动右卷和真正曲帽领严格保持新初g，两个主曲率均≤1/.132。
- 初相之外的**整个**帽环带/过渡区同g、全t reach、优化后嵌入及刚体商位移仍欠。刚性内椭圆不能替整帽，准确活动右卷不能替其余整圆周。

新metric取本源码九图完整F0的pullback。R758只作为实际旧点对照及完整旧collar-clock/expj父函数；它的初metric不再作为目标。

## 四个原完整实际过程

两个signed半面各有outer_locked/free_end一项，共四个独立进程，每个数值库单线程。一个mode的两半在共同中央重叠一致，合起来覆盖九图全部真实闭面。所有空间三个分量均参与，不只拟合法向高度。每个原两径向/角包另有15个固定初始物理(x,z)高斯局部模式，共30个三分量函数；物理基函数的完整六jet参与独立metric和曲率读数。

每个相位先给整个内椭圆冠独立SE(3)姿态：24条真实原径向路径和24×24条完整初椭圆内部投影弦上真图长度，对对应新空间弦的正超额作六坐标拟合。有限旋转用真实旋转矩阵，原姿态预算96 nfev；姿态只是科学初候选，全部后续真实非线性拟合继续。各阶段同时返回这个原姿态和路径费用，不能用短弦必要条件代替存在。相位间使用五次端平插值作用于旋转向量和所有物理系数。

三原空间层仍为(角节点,横区间,积分阶,Fourier阶,径向阶,nfev,LSMR,独查角节点,独查横区间)：
(24,6,16,2,2,12,12,64,12)，
(40,9,24,3,3,20,16,96,18)，
(64,12,32,5,4,30,20,144,26)。
每层七拟合相位0,.15,.30,.45,.60,.75,.90和六独立中间相，不删低分/失败行。每支21拟合+18中相，四支全部返回原训练与独查五图的metric、绝对主曲率、support、面积/退化计数、全系数身份和真实路径费用。固定g/几何都重算为本R760，不读R758未来/旧优化系数。

科学程序还在旧R758与新R760各自真实右赤道rho=.84、七相位直接转换物理Cartesian梯度/Hessian并计算K；这是两套真实字段各自的诊断，旧高值原样保留。没有合成fixture、额外准入或缩短科学预算。

## 源码与普通启动

新完整件及全文证明：

文件|字节|SHA256|Git blob
-|-:|-|-
scripts/resume_20261126/r760_cartesian_curved_crown_and_lower_rate_walls.py|10422|`a20f2ee98d901cadb6290edbbb8ad1f8a52d5b6035e6507c171ddea93febf919`|`ec2e06753824f38d3c8ace40a8cf4deec0e51f23`
scripts/resume_20261126/solve_r760_curved_crown_middle_annuli.py|20834|`0e1e4d9f76221c43938b3c839c95f8ad51e487df1edf52b952d6f913cba2ed72`|`1bb5c19e45cc7e6e6b306309f5cae91a9875e346`
scripts/resume_20261126/run_r760_all_curved_crown_fits.py|10818|`f36a3fe3dd438ecfd9ea761171fce9a642bc6f379a9a5dca36787c7634791c65`|`6555d340f9054617aa7836716fc5ec095f1145bf`
.github/workflows/visible-larger-r760-curved-crown-physical-fits.yml|3488|`9d11c5b5e9c5b890e752f8050145828fc6c37263de91256f181f15b4be893279`|`387a2bfbda573887cafccb2a38c02ba31bc7ee8c`
results/R760-cartesian-cap-join-initial-global-reach-and-exact-active-ends.md|13736|`fb99639bd1f217165d98bce6007b18a9ab627210a832adca866f290ae64ce5e7`|`14fadd02ee0f46206a19dacb5d9eceb74835028c`

所有七个既有原父：

文件|字节|SHA256|Git blob
-|-:|-|-
r740_rolled_disk_seed.py|10834|`b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f`|`72ef28649a33d115ef9a646a581f61dc3f3ddece`
r742_tilted_disk_two_jets.py|9706|`5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd`|`eacaa69d88eae15963aee90d948391abfb9c745a`
r744_extruded_closed_two_jets.py|10327|`35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24`|`729efd888029dbaf9953617edfde81c0c7394fdd`
r754_coherent_mirror_bowed_walls_two_jets.py|9754|`aedac63cfc0ecab05108b7d1d8ea62d5fcc0ee48e3a60c09c6fe7214e829eb96`|`0f20d4a812f5f3c32526277548fc641b75864ddd`
r756_return_elbows_preloaded_exact_rolls.py|8933|`39e166b6482078f39dc8bd2ee360a7a42ec02650145c85f5ebd78d7e32ec5a38`|`3daf3aa1a455c8886cd7dd92ab2f3ff0f541883d`
publish_r734_exact_conclusion.py|10589|`a18fb8ef978c8220c5fa918ed25b348ac35b3d2b24758324bf73d51351a0b4dc`|`c07d8a51f944dbacddabd127522d673174498839`
r758_curved_outer_collars_and_fixed_elliptical_crowns.py|6352|`54554808a73d93149a297a7302093d0afcd0b8d433b2d119223a2a2792ff40bf`|`c88481deaffb78453316a31bd6e607ca774226ab`

公开workflow由本次普通main推送触发。controller将上述七父加三份新Python共十源从trigger SHA冻结在独立科学目录；规则/发布main另作真pull，禁止把后来规则HEAD偷换成科学源。固定Python3.12、NumPy2.2.6、SciPy1.15.3，避免已登记旧Python3.14/NumPy2.2.6别名破坏；原平台355分钟和全部拟合预算保留，没有新子进程截止。

两个bootstrap原源先冻结再真实pull，2700秒至少再次pull并仅读根和本题README差异；变规立即处理。NFF立即正常pull/rebase再推，无force。每个完整分支原JSON与完整索引在同原runner自然返回后发布，小件保全身份；可重算完整系数依根§15留runner。索引的final指标及last_tracked路径明确只指最细最后.90相，全部其他相位读原分支文件。

当前实际run/job/四支自然返回、全点、误差、reach与最终证书尚未返回。达到README全部标准前继续下一未付问题；初始厚度已证明或局部精确等距均不是收尾。

## 2026-11-28实际完整返回：四路全部失败，旧初帽尖点已真正修好

官方[run 46158942274/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46158942274)、job `141021685138` 已 completed/success；四支都自然exit0。科学源实际为 `3d6eb6ee2110c8248c82122d305be9dfd5d92b5d`，独立规则读取 `6582e65e2696893109253065d218bbeab1e296bf`。执行成功只说明原程序自然完成，四个科学结果均未达到题目指标。

完整返回固定于[14396c116cc448c08b8e70575e57e2f9f2dc1386](https://github.com/Rogerhu12/math-research-public/tree/14396c116cc448c08b8e70575e57e2f9f2dc1386/topics/visible-flex-larger-amplitude/notes)。原四分支每份三层×七拟合相位21行、三层×六中间相位18行，合84拟合及72独立中间检查全部保留。各非零拟合真实status0，分别达到原12/20/30函数求值预算；没有把达到预算写成收敛。原24²全部帽注册、每相位真实SE(3)、所有独立五图和完整16条路径价格仍在以下原返回中。

完整返回文件|bytes|SHA256|Git blob
-|-:|-|-
r760-curved-crown-46158942274-1-index.json|3651|`b842dcfc27af7dc582194ae16db03b14126f7a2080acb3c9ee73e794b314e3a3`|`4ba20dd242d7c9df56f90cc215d1de8026284ea9`
r760-curved-crown-46158942274-1-free_end-minus.json|54672|`797bbdd2fcd3fd9bb65beec4f014b9e5d71b7b78a6b5469f591205a7760ae14e`|`5e1b208786ac2550df93eb458192af71460b8635`
r760-curved-crown-46158942274-1-free_end-plus.json|54628|`2cbf04b809dbb77f5157290c74be12883489969aa7353a272f07ca5711e39505`|`84f90e624067854b942f15af49a3e50886b7eace`
r760-curved-crown-46158942274-1-outer_locked-minus.json|54778|`10767df794d0baa062fe1b8f955eea5556f0a4a16a07689e7c9c0155df84f206`|`0ffae429e13c8889830c638fb6a158e00292556f`
r760-curved-crown-46158942274-1-outer_locked-plus.json|54783|`4ff16853de7831753cd31e49dd5836aae4c098df575d3bedf6a848a700f312dc`|`787b21fd9a081ec16311e09d7c57f3003b793bcb`

### 同一最细层、最后0.90相的真实几何

下表是四份原报告的最后 `level=2, phase=.90`、独立网格真实帽图数据；它不是把所有相位最大值偷换成末相数值。全相全层的原值由上述完整文件保留。每个系数向量2856B属于自己的mode/sign，不能以相同长度冒充同一点。

分支|帽谱metric误差|帽最大主曲率绝对值|帽最小support|最后完整系数bytes / SHA256
-|-:|-:|-:|-
free_end-minus|124845.22597804535|9296735.871140037|-1.3997156112615048|2856 / `82154d8a0c0ed6ce346764bfc04b5d7c7207d553e6dea50131c6727848d39787`
free_end-plus|124933.68307023842|484154487.60008085|-1.4255341909715056|2856 / `870b286fe945af6a19dd4280dc302274031a1037c14e2534d65c2f7da65f4984`
outer_locked-minus|107711.26697316894|4336894.693203524|-1.1592383843466063|2856 / `44741f702e5d571355b1282bbee0d59cef5d03fe388f081092b117577c4a3bd6`
outer_locked-plus|107170.68203252778|2024699.9064710888|-1.2752473487300804|2856 / `59b8bb643f6a8c2314d89377da9be3a9e3dd4a8a09c1b022f131191b5095793b`

同期四份独立cap-normal误差依次为181.11814782940158、177.7124903795992、190.74883144201095、188.109818593031；真实end误差为65.81320462190882、64.5774994510881、69.23956353981384、68.15750121002483。free_end两中央误差.26678548343236286/.23228647546834325，outer_locked中央约6.66e−16；四份规则Cartesian芯约8.88e−16。故保持刚性碗芯并不足以约束整个帽及卷。所有这些原独立网格的near-singular计数为0也不消除巨大的谱误差与曲率。

最细最后相位的原16路径最大“实际端弦减初始径路”分别 .18929707733138135、.1872880551885805、.2097567118678666、.20216473440551075，均为正。原24²刚体注册只减均方残差，没有最小化最坏路径价格：minus最后相位原最坏价 .21586099702151174，经注册为 .21955554457855708；plus注册为 .21955554484223516。这样的刚体初猜不能宣称已解决全部短路条件。

### 原真实尖点的Cartesian二阶证据

原R758与新R760都在相同材料标签 $s=4.744567442018519,v=.8337$（原径向 .84）求真实Cartesian图梯度/Hessian。旧R758初相一侧梯度约 $(2.239506742640836,0)$、Hessian主对角 $(60080.814150660044,22.625423778575147)$，另一侧符号全反，高斯曲率均 **37566.859228788635**。这是原物理Graph曲率，不是R751已排除的数组别名问题。

新R760初相梯度一侧 $(-.00010122422259563514,0)$，Hessian主对角 $(.0002103227638232579,-.0010329523218653798)$，另一侧符号相反；真实高斯曲率 **−2.172533827802726e−7**。该标签落在新的碗芯，全部七原相也保持同一微小高斯曲率。真实初五图最大主曲率中，cap为.2978668量级、cap-normal为.226007量级、Cartesian碗为.00103305785、中央6.90459923866、卷7.57575757576；零相Gram处于约4.4e−14或更小。它们数值支持已经单独证明的新初帽修正，不能外推后来拟合场。

### 本次已闭结论及继续方向

R760的新初输入解决了旧R758初始巨大内禀曲率，初reach证明仍有效；四条完整拟合则在全部图与原预算下失败，既没有全域 $10^{-6}$，也没有厚度证。不可再只对这个固定护领重复同一内部拟合。R762已从准确正弧长换坐标及二维局部场测清坐标与真实几何责任；R764另换真长曲率预卷带并释放两端/整圈/外围中央，重新支付新g、握持与几何。原R760完整结论至此已登记，不重做，课题继续。
