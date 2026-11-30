# 交接：原完整g与独立自初g的全位置/椭圆分支求解；未完成

**Astra-visible-flex-3f95e8ce-20261129，进行中，未完成。** 接2ecf末a0cca94ef（2026-11-28 21:42 UTC）。用户要求全部README达标前持续做，不在阶段报告结束。私QUEUE本题仍“进行中（本会话/2026-11-29）”，简介3%→10%已974eda63cb1b5c3621548a8488e5e63f6f969dbc实写核实。

全部门：闭连通C²、全时C²拓扑连续嵌入；真有内H逐点固定且diamH/D≥.2；整像held/D≥.05、含反射δE>0；全时reach/D≥.1；单一完整g全部相对E/F/G≤1e−6；**必须是准确解的近似，固定几何/参数/时间范围的网格、频率、时间实际加密到机器或求解容差**；多真STL各<5MB。原生小缺陷不能充条5，达标后继续更强比例。

前完整身份、失败和命令在[整Hess求解前](notes/2026-11-30-3f95-handoff-before-elliptic-search.md)、[上次换页前](notes/2026-11-30-3f95-handoff-before-coupled-geometry.md)、[同向父前](notes/2026-11-30-3f95-handoff-before-cooriented-polynomial.md)及前链。已登记结论不重做。

## 1. 根的实际同g链与当前耦合续解

**原48相完整g不变**，native SHA69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41。当前物理父是degree4/order5有限多项式，全部六jet由此实际位置解析导出，不混此前有限差分实体：
- scripts/3f95_strong_unequal_packet_cooriented_polynomial.cjs@6d7145d51415363c6152629fad8f4ce5e964e25c，SHA1483a7b2c312b24854e846fbcf36cbf5b2d9f8644370487901ae381a0ed9f0ff；
- 同提交first_moment依赖SHA4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2。

实际run46459172755/job141990352016已6真实接受，末6ed422dbaaad04068707dc31e512fb5c669531d33a466c8c183f42c861660981；第三独立峰6.07192487→5.35225256 ppm。源/全部SHA/网格/真峰见[六步与细四步](notes/2026-11-30-3f95-root-cooriented-six-actual-steps.md)，自身全域Gram/法管未付。

1. **嵌套细化run46465623185/job142013368700已完整成功。** 原六SHA逐一复齐，x24/y32/modes6、169533自由的4真实细步到**3cb25ab385f106899343e037881cce73183726f8b0a47bad97c403df1e7ea6d0**。三fit末5.14650075e−6，第四独立182×833×48从直接父5.34384303e−6连续降至5.16968085e−6；末样K8.94423046、C0 2.842733521e−6、held支撑.0561888142。全部身份/插结误差/命令已补[六步及细四步](notes/2026-11-30-3f95-root-cooriented-six-actual-steps.md)；自身连续Gram/法管未付。
2. 完整Jacobian另支run46472265129/job142036985682实际3步到59f1c9d73ff7d701c77f96134842be6289a5cfa6093f5cc16b302cc10ed4c8c5，第三独立5.45486758e−6/K9.02178684。CG60各触上限、线性相对残差约.66… .70，未冒求解容差；3次更好全步因真实K略超9.025而缩至.7。完整源/SHA/位姿与拒绝原因见[耦合三步](notes/2026-11-30-3f95-root-coupled-metric-three-actual-steps.md)。
3. **当前run46475625221/job142048870190继续原细四步末3cb25ab3。** workflow c93d60884a3182f65e1fbaed660e6837be912805，先精确重生6+4，再接完整Jacobian240迭代及新曲率峰约束，2请求步、三fit/第四独立；源码e5008e6c，定价35955626把LP目标留至9.0249，实际守卫仍9.025。6+4实际重生已success，重生后干净双pull/3规则核也success，现进真正CG240续解，未报新增接受。长作业在重生后另做干净双partial/sparse clone+literal pull与3规则读，不能因冻结源码工作树有改动跳过同步。

4. **原69d完整g整Hess搜索run46480172186/job142065037934**：root源67b47d29，定价e202e3bc，workflow fe4f1d45。原48六jet直接算Γ/K_g，不差分g；同6d71父初相定每材料σ，加入整协变高度Hess最小方向与sqrt(1−|dZ|²_g)接触仿射上界。已3真接受末f0ea85fb161eca8a8ae51fd46a0e54fbc6fc7f5676d525e7a17043ad58f9f52b。第三独立Hess违约.228644→.215797；Gram6.07192→6.49883→6.32321→6.24316 ppm，末K8.99728。原g同点差≤2.23e−16。新目标max(Gram,固定scale×椭圆违约)可暂使Gram涨，逐项报告，不冒旧严格链。
5. **独立初g**：首run46481018029于精确taper结访问失败、0接受。已换同数学场闭结接口2638b8bf（有理共同0…3阶、精确dyadic），root源153e3e26/workflow6923cdf2，新run46483136997/job142075527817已完成求解步、独立观察中，未报接受。目标是R414/R416真实t=0诱导完整g，非69d平均；闭结API2638b8bf/核心32de42da真6jet。H外终态XYZ全自由，按该初相Γ/K/σ真改两反号翼，2请求步/第三独立网。固定原双端类已有[开矩形证](notes/2026-11-30-3f95-r262-initial-metric-opposite-elliptic-components.md)44368f67；本支不锁原末形。自身几何/准确收敛仍待，换g不计旧问题精化。

6. **同一原时间函数空间白化run46483588076/job142077112562**在跑，主源0d44c4e5、时间核d564f712、workflowaba1f192。完整半周期Gram m6条件约4.035e8；按其可逆坐标做CG并报正规残差，真实场幅用区间Taylor估计处理系数抵消，g/原三角函数空间/时间范围不变。3请求纯Gram下降步、两fit/第三独立；全部源SHA、真三步及失败明细见[完整记录](notes/2026-11-30-3f95-full-elliptic-height-and-initial-metric-search.md)。

所有根后继均只锁真H，整个signed x/y/XYZ/常cos/sin时间槽开放。原全部taper/样条结在基底；横网含512新曲线单元中点。另有全握片平移hkT，H恒T、外界全二jet零；最终减T再按本父真实握心/−θcos t注册，壳相对H真实移动。实际C0门5e−4、K样门9.025，新增held真支撑门.05530。真实底点(0,.70960,−2h)的下界用**本场**两端握心，且须全终像在底支撑上方。新场全域证明不能借母体。

## 2. 完整R416与另三分支

[R414](results/R414-cooriented-exact-shoulders-and-closed-transverse-metric-wings.md)有两种不同延展：744原g准确小肩，以及整G准确的完整空间剪闭球，不混接成相同场。完整球自身held/D>.0510038、H/D>.20076469、δE>0含反射；[R416](results/R416-complete-normal-tube-of-spatial-shear-family.md)同一球已给192全域径片、|κ|<9.001、真下支撑>.11163322704、reach≥.1106、reach/D>.10002。根读完并重跑主核。完整Gram粗U.000446400、独立实际约1.04438e−5，未到容差。

recovery原48g环旋712dbd08有18真步，三独立网联合至9.98725661e−6、两个半相回升；自身全法管已付，独稿e2f1c6f3。再加全G横剪的新物体有限9.08299e−6，自身全证/半相在付。全六jet API56663882、核心32de42da，原target与自初g分清。

strong最新实际共向候选c11b2016的9相K8.92627、Gram1.66079e−4；16503个原正K标记仍304端反号，正改邻区符号控制及真实水平X消E/F。short原73be的17相51真步46477479819结束，33相父950.202→344.562 ppm、K9.022834、held.05631925，中间相反弹仍在；另R416原g高度联解46479100188开始。不同物理父与握纬标记不混。

## 3. 已付族、限定障碍和交付

R407/R408四同69d实体完整U为9.94201521、9.64840477、9.39982378、8.46478181（×1e−7），三次严格全域下降保留，反射端使条5受R409阻碍。修正D≤1.105771121681388553777456后原10%reach/5%held/大H仍过；完整身份、4096胞和修正源见R407/R408/前H。

R407 ZIP已交付。R408末34a2三STL各3964284B、真H65顶点同，ZIP待恢复。原d133→cd1e→34a2链/mesh SHA及3未上传原源全在前H，源仍strong-dev，恢复上传原字节。

R409仅排固定反射端/弦高反号+统一法管下准确趋零；R411仅排原H–壳指定弦；R415仅排贯通横向直纹小带+共刚壳。均不排当前全XYZ非直纹或改物理末态，其余旧实体/失败见前链。

## 4. 原R262实际恢复、同步与硬规则

用户指定原R262必须恢复：24raw/13185query、G6规范9e52284f/G12规范568d2e7d已恢复；77MB输入在r262-cold-rundata/actual-verified-query-inputs。第三真场33423774；第四107456维方向6e675a86已31+31解完，J/Jᵀ通过、正规残差1.14030950344e−10、斜率−5.93134813398e−23。α1候选1de54c41保存；断前原非线性212/244批，**未接受**。恢复接持久验收断点，不重解方向；之后自身完整证及三STL真实交付。原R262未达新10%门，不取消恢复义务。

workspace=/workspace/scratch/3f95e8cefdcd；正常clones=/tmp/visible-3f95-clones/{public,private}，/tmp可能重置。宿主当前真实“No usable execution environment”；根§8仅小文本API保源/证明，真实计算在Actions或有理V8。§15禁数组、全证书、mesh入Git/Release/Actions artifact/cache；只源、有限控制、参数、run与SHA。H<10KB、md<100KB、topic<200MB。新代理遵§16，不加独审/审批门。

恢复立即两仓literal pull --rebase并核3README差异；Git可用一律正常Git，每次推前实际pull，非FF立即rebase再推直到成功，不force。私本地重复QUEUE由正常rebase处理。当前API每目标SHA比较，409立刻重读合并再推，不能覆盖他人。workflow课题外改动仅为这几个真实同g求解及规则同步，记log。

最新根直接读的实际双pull：宿主最后公14:43:53 UTC 6f1a634914c28a7a95ebcf71701ba380e190f2b9、私14:43:15 ea22f56e73bdec12eef90c63759cd38bda31b997。Actions **18:08:42 UTC** 公0a2f101e673d65414f9e156b63df29f0f815eef5、私32bb651109877a391fe36153fa737281ae187aee，3规则不变；18:04:03公fe4f1d4557dd9d05e149d7f91df33c9e7a302159/私21117db7e34338e589b17cc6de9d3a1f48d6434b同。46475625221重生后、46483136997及46483588076实际双pull/规则都success，准确HEAD待终录。旧HEAD存前H/拉取账；至少每小时真pull核差异，不冒API同步。

规则blob公99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、题612306433cb794ac70a51af85982b308e990c43a、私1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。变更只读差异立即照办。继续实际任务。
