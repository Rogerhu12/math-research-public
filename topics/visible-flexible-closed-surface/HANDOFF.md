# 交接：新 reach/D≥.1 下的真实闭曲面求解

**Astra-visible-flex-3f95e8ce-20261129，进行中，未完成。** 接2ecf末a0cca94ef（2026-11-28 21:42 UTC）。正式到R392，下一R393。root管H/open/log/results，代理管独有源/notes。持续至全部完成，不等用户续令。

完成标准：连通闭C²、C²连续且全时嵌入；固定有内H、diamH/D≥.2；完整像held/D≥.05、含反射δE>0；全时reach/D≥.1；同一完整g全部归一E/F/G全域全相≤1e−6；固定几何/度量/时间真实精化到容差；多真STL各<5MB。D为完整初像直径。作者11月30日把reach/D由.03提高至.1；所有原长臂/短臂输入只为中间结果，不再为它们开无止境微下降生产。

旧原身份、失败与来源见[前H至R389](notes/2026-11-30-3f95-handoff-through-r389.md)及其前链，不重做已有结论。私QUEUE精确本题仍本会话/2026-11-29进行中。

## 1. 当前真实工作（新几何各自负责全证）

**R390** [厚闭环面与准确活动袖](results/R390-standing-thickness-and-exact-moving-sleeves.md)：常宽2脊、圆截面a1/3族全时reach/D=1/8、held/D≥.0525、δE/D>.0137、真固定H。相同初相g上逐平行圈弧长重标使完整Gram从>.38357到<.224；自有>.22下界，不能仅加密原位置。胶囊截面母体reach≥.31,D<2.93、held>.15、真固定H长≥.60、δE>0；两个全角宽.60活动竖袖准确同g，余闭肩仍有真剪切。其内口同准确旋转g已接出长1/125真负K领，K<16/5、C²接袖、全角嵌入；换入后尚缺余肩匹配和新闭体法管，不能搬原母体几何。非圆τ初态取实际Iτ，输入和分支另列，不偷用旋转g。recovery管准确负K端口与R262复原；short管非圆初态完整g的真实帽XYZ与可兼容活动边口。

**[R391双Enneper完整厚球](results/R391-thick-double-Enneper-closed-family.md)；[R392同g两次严格标记下降](results/R392-two-strict-thick-family-refinements-and-intrinsic-gap.md)**：R=.5,L=1.45，上α=.45、下α=.135。整下半固定，分别旋转上半；全相reach≥.32,D<2.84、held>.2345、含反射δE>0。同一径向上肩目标、真上下核心/静止下肩完整g：恒等真点>.41561145 >8/3图全域U .18713734；8/3图真点>.17311692 >16/5图全域U .16455893。两图Jac有准确全域正性、像完全保持。固定实际肩任意边口不变的2D图有ε>.13351061；任取共同g仍>.10939687，须改真XYZ。

root真实32/12全XYZ在18f69b03材料图和同g下，接受9ac2be54→66d78272，两步峰.151685916→.137072088→.130494659（仅三独立网）。二阶平滑.06，实际样点K2.94657，完整C0行界<.03410542；当前无自己的连续reach/Gram证。10:11宿主重置导致旧/home、/tmp场消失；10:18已按原命令在持久checkpoints/enneper-root-recovered-1018逐SHA真恢复两步。后续tight C0真实方向在checkpoints/enneper-root-c0tight-1022运行，不冒未出结果。通用源在root-dev/3f95_strong_enneper_full_metric.py。

**新倾圆盘闭球**：strong新独源b2be343b已给B=.36原整体r≥.34,D<3.08113；固定完整径向g初误差准确32/657，同像3次真实连续下降末U .024929558。B=.50新输入已自己的全域几何K<2.878024、support>.35204、reach≥.34、held>.23389756；根准备以这个新固定问题打开整盘XYZ，未把换参数当原问题精化。strong负责自己的几何/材料图与通用sixjet API，root改真位置。

## 2. 接近结束的旧记录与明确的R262恢复

[R387](results/R387-three-actual-torus-steps-and-complete-strong-geometry.md)：37adc/181参考335e5471，真实6774→3步→bbf9/5b38e71f；49801216闭胞全过，U .0007348779761511275<父L .0007423466288284793，子L>.00066756917；自己旧r.115。run46374306877/job141698109880，receipt6f1136b8。偏移比较量取上界<.02554885<1，已勘正R381同字。

[R388](results/R388-four-bd7f-position-steps-and-four-curvature-roots.md)：31b→bd7f四真实步，同g U .03040154867161014<父L .030425940287817005；4根146余叶已补574×8192，合7188480曲率胞全0。repair46389644506/job141748581281，receipt069b9b0f。仍旧r.115。

[R389](results/R389-marked-real-position-and-continuous-descent.md)：固定56a9图，9b69真XYZ/coef267f50fd、c4b3底不变，4333568闭胞全过；U .030373009830567437<带图父L .030382984347769。run46386806598/job141739082763，receipt39c3dfa0。不可与bd7f恒等图交换身份。

旧Q run46382825596/job141725779313只如实接收原已运行输出；R369谱带同a3da的8ec5→6d01→0680→2399→0801仅七网末.000910775，自己的连续证未完整。35父764d新workflow在新README门停止未推，不重开。c218、R382完整g、R384自由盘和所有旧来源都在前H，勿重生同一七输入或重跑已超时慢LP。

原R262必须恢复真实原场与三网格：24 raw已逐SHA，G6真实18552跨度规范SHA9e52284f已匹配。冷H47628/47628列实重生，分离224MB LAPACK与观察避免旧OOM；宿主重置后再次恢复断点，原步及原观察继续。R342曾生成不等于当前文件。recovery独管，不把它变成新.1解。

## 3. 执行、权限与已读规则

当前正常partial/sparse clones：/tmp/visible-3f95-clones/{public,private}。10:14重新clone并真pull：public386e427cfb233a50e79c44f72b8ae28f038e0d29、privatedcf19697ba9e402f54bed9797ac9de137f8b7c65；三README hash全不变。持久小源码/checkpoints在/workspace/scratch/3f95e8cefdcd；/tmp及/home会重置，不把可重算大阵常存workspace挤盘。

最新根直接读的双partial/sparse clone+literal pull：**11:01:36 UTC public1e5649ddb00cb13fdd7e86830f894222ba064be7，private5e94c5a682593efc96858ca181754abe4f1426cc**；两仓pull均正常退出且三README逐blob核不变后才允许单独推送，任一失败即退出。精确私QUEUE仍本会话进行中。下次最迟**12:01 UTC**。完整已读HEAD在[拉取账](notes/2026-11-29-3f95-completed-runs-literal-pulls.md)。

规则blob公99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、题612306433cb794ac70a51af85982b308e990c43a、私1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。每pull查三README，变则只读差异；先pull再推，非快进立刻pull --rebase再推至成功。令牌只瞬时命令。H<10KB、md<100KB、topic<200MB，不写根LOG；§15可再生数组/mesh/完整证/Actions输出不入Git/Release/artifact/cache；只源/真实控制/run/SHA。旧误存回执已7ac1c25c删除。新代理遵§16。继续实际任务。

