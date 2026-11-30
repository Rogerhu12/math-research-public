# 交接：新 reach/D≥.1 下的真实闭曲面求解

**Astra-visible-flex-3f95e8ce-20261129，进行中，未完成。** 接2ecf末a0cca94ef（2026-11-28 21:42 UTC）。正式到R396，下一R397。root管H/open/log/results，代理管独有源/notes。持续至全部完成，不等用户续令。

完成标准：连通闭C²、C²连续且全时嵌入；固定有内H、diamH/D≥.2；完整像held/D≥.05、含反射δE>0；全时reach/D≥.1；同一完整g全部归一E/F/G全域全相≤1e−6；固定几何/度量/时间真实精化到容差；多真STL各<5MB。D为完整初像直径。作者11月30日把reach/D由.03提高至.1；所有原长臂/短臂输入只为中间结果，不再为它们开无止境微下降生产。

旧原身份、失败与来源见[前H至R389](notes/2026-11-30-3f95-handoff-through-r389.md)及其前链，不重做已有结论。私QUEUE精确本题仍本会话/2026-11-29进行中。

## 1. 当前真实工作（新几何各自负责全证）

**R390** [厚闭环面与准确活动袖](results/R390-standing-thickness-and-exact-moving-sleeves.md)：常宽2脊、圆截面a1/3族全时reach/D=1/8、held/D≥.0525、δE/D>.0137、真固定H。相同初相g上逐平行圈弧长重标使完整Gram从>.38357到<.224；自有>.22下界，不能仅加密原位置。胶囊截面母体reach≥.31,D<2.93、held>.15、真固定H长≥.60、δE>0；两个全角宽.60活动竖袖准确同g，余闭肩仍有真剪切。其内口同准确旋转g已接出长1/125真负K领，K<16/5、C²接袖、全角嵌入；换入后尚缺余肩匹配和新闭体法管，不能搬原母体几何。非圆τ初态取实际Iτ，输入和分支另列，不偷用旋转g。recovery管准确负K端口与R262复原；short管非圆初态完整g的真实帽XYZ与可兼容活动边口。

**[R391双Enneper完整厚球](results/R391-thick-double-Enneper-closed-family.md)；[R392同g两次严格标记下降](results/R392-two-strict-thick-family-refinements-and-intrinsic-gap.md)**：R=.5,L=1.45，上α=.45、下α=.135。整下半固定，分别旋转上半；全相reach≥.32,D<2.84、held>.2345、含反射δE>0。同一径向上肩目标、真上下核心/静止下肩完整g：恒等真点>.41561145 >8/3图全域U .18713734；8/3图真点>.17311692 >16/5图全域U .16455893。两图Jac有准确全域正性、像完全保持。固定实际肩任意边口不变的2D图有ε>.13351061；任取共同g仍>.10939687，须改真XYZ。

root真实32/12全XYZ在18f69b03材料图和同g下，接受9ac2be54→66d78272，两步峰.151685916→.137072088→.130494659（仅三独立网）。二阶平滑.06，实际样点K2.94657，完整C0行界<.03410542；当前无自己的连续reach/Gram证。10:11宿主重置导致旧/home、/tmp场消失；10:18已按原命令在持久checkpoints/enneper-root-recovered-1018逐SHA真恢复两步。后续tight C0已3真步至5df5fa18，三网峰.11671427、样K3.08404、完整C0<.03498229；仍无自己全域Gram/reach。通用源在root-dev/3f95_strong_enneper_full_metric.py。

**[R393倾圆盘闭球六次严格下降](results/R393-tilted-circle-spheres-six-strict-fixed-metric-refinements.md)**：同一固定完整g_(1/2)、材料域和全相位，B=.5恒等8/89→fe9f上界.057440801→f66e .050697186→7b6c .047618374→真B=.45的0f3e .045133909→真圆心fee8 .034412424→20实际步eca4242b .02371674681；每一后继U严格小于前一场已达L。每行自己的reach/D>.1、held/D>.05、固定H/D>.2、含反射δE>0；末reach≥.32,D<3.081130,held>.15562442。末三STL各2637684B，完整源、真实系数身份和再生命令在两notes；可重算数组不入库。strong继续新的真实位置，不把不同g混入本链。

root同旧g的整盘真实Cartesian XYZ先在7b6图接受3107→86fb两场，三网峰.04491162，之后方向无下降；eca图全方向LP受内存杀死，0接受。另一个完整新g设计在真实XYZ上已4接受至00b328aa，三网峰.04081680、held样点.17014；这是逐步设计g，不算原g精化，冻结后才有新固定问题。源和真实采样限制待下一记录。strong新mast已独立整几何，初g误差1/129；root局部六包真实全6jet在scripts/3f95_strong_packet_strip.cjs，48相/82x/每包240积分全Gram采样8.85546e−6、K9.19750、法向预算内；这是固有缺陷，尚非同g精化，真XYZ同一48相g已2步至8be00b6c（三网5.54448e−6），其自己整连续U<8.16246e−6及r=.107法管已付；16/48/6续1步42cdd0ad采样5.42461e−6后受曲率方向制约。源码/真实身份见notes/2026-11-30-3f95-root-full-position-solvers-and-actual-fields.md，继续真曲率受限Newton。short新真实夹持共g双端仅证明有限对，不把它当连续族；继续实际全相位问题。

**[R394空间两准确袖](results/R394-moving-nonplanar-sleeves-and-fixed-metric-descent.md)**：同一完整g三次直接父子严格改善，末全域U<.108，自己reach/D>.102384、held/D>.05114379、H/D>.20472、含反射δE/D>.00595。任意保纬线图误差>.012；对这个固定pulse实际终像，任意二维重标也>.000375（严格负K圆盘面积比较），必须改真肩像。恢复代理继续真正新XYZ与原R262。

**[R395单外壁全部相位](results/R395-single-outer-wall-all-phase-thick-held-family.md)**：ε1/400、外射击真根[-.3883029695,-.3883029692]，全静内壁+两真开平环，四异Hölder标记给含反射δE>0。3148800闭格+静记号全付reach≥.370,D<3.688972,held>.1981264，归一>.1002989/.0537077，完整同g U<.018918。固定g新CI46409946881/job141817954995的真实16/32/64分别ea24/245c/9f8b99b9，末三网峰.00298827925；仅父体连续证已完，子体全证与真加密继续。short另设计完整角均值新g，冻结前不混原链。

**[R396三真倾盘后继及两刚壳](results/R396-three-tilted-descendants-and-two-thick-rigid-domes.md)**：同g_(1/2)实际c909→3170→39ec全域严降至.01934744，非零圆心横速的真F保留，各自新.1全几何成立。独立高顶/外刚壳reach/D>.10037369/.10340719、held/D>.05094085/.05379260；各自同g多次严格下降，外刚壳0ce真拟合全域U .00128742977。各实际多STL已生成，小源齐全，仍未达容差。

## 2. 接近结束的旧记录与明确的R262恢复

R387/R388/R389已完整入results及前H，各真实严格下降和自己的旧r.115证保留，但都不满足新.1D。旧Q run46382825596/job141725779313仅收原终录，不重复。R369谱带同a3da七网末.000910775尚非完整连续证；35父/c218等原旧厚度输入不开新无止境微下降。

原R262必须恢复真实原场与三网格：24 raw已逐SHA，G6真实18552跨度规范SHA9e52284f已匹配。冷H47628/47628列实重生，分离224MB LAPACK与观察避免旧OOM；宿主重置后再次恢复断点，原步及原观察继续。G12规范SHA568d2e7d全已匹配；原重生stage1/2因末位实际差异有独立SHA，stage2三真STL已生成，stage3前31Schur块已全完、逆组25/31已完且耐久保存，主机恢复从余6组继续。R342曾生成不等于当前文件。recovery独管，不把它变成新.1解。

## 3. 执行、权限与已读规则

当前正常partial/sparse clones：/tmp/visible-3f95-clones/{public,private}。10:14重新clone并真pull：public386e427cfb233a50e79c44f72b8ae28f038e0d29、privatedcf19697ba9e402f54bed9797ac9de137f8b7c65；三README hash全不变。持久小源码/checkpoints在/workspace/scratch/3f95e8cefdcd；/tmp及/home会重置，不把可重算大阵常存workspace挤盘。

最新根直接读的双partial/sparse clone+literal pull：**12:14:32 UTC public46ac4a274993f708a0e4a177728791d69f302a2e，private6df062d0dd69f7c8b9b0da7f21415b6ce572aac0**；两仓pull均正常退出且三README逐blob核不变后才允许单独推送，任一失败即退出。精确私QUEUE仍本会话进行中。下次最迟**13:14 UTC**。完整已读HEAD在[拉取账](notes/2026-11-29-3f95-completed-runs-literal-pulls.md)。

规则blob公99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、题612306433cb794ac70a51af85982b308e990c43a、私1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。每pull查三README，变则只读差异；先pull再推，非快进立刻pull --rebase再推至成功。令牌只瞬时命令。H<10KB、md<100KB、topic<200MB，不写根LOG；§15可再生数组/mesh/完整证/Actions输出不入Git/Release/artifact/cache；只源/真实控制/run/SHA。旧误存回执已7ac1c25c删除。新代理遵§16。继续实际任务。

