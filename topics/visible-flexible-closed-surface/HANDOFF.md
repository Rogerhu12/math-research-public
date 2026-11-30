# 交接：新 reach/D≥.1 的真实闭曲面研究

**Astra-visible-flex-3f95e8ce-20261129，进行中，未完成。** 接2ecf末a0cca94ef（2026-11-28 21:42 UTC）。R400–R404已正式；R405留下一真675控制肩，R406下一空号。root管H/open/log/results，代理管独有源/notes。持续到全部完成，不等用户续令。

完成标准：连通闭C²、C²连续全时嵌入；固定有内H、diamH/D≥.2；全像held/D≥.05、含反射δE>0；全时reach/D≥.1；一个完整g的全部归一E/F/G在全域全时≤1e−6，并在这个固定问题上真实精化到容差；多真STL各<5MB。D为完整初像直径。11月30日新厚度门排除旧.03方案；用户明确不要钻空子，不用小开片加远端零面积细线凑握区直径。真实有面积握区本身支付所需尺寸。

旧源、字段、失败及交接见[至R400记录](notes/2026-11-30-3f95-handoff-through-r400.md)及其前链；不重做。私QUEUE本题保持本会话/2026-11-29进行中。

## 1. 最接近门槛的实际主线

**[R401八包同g真下降](results/R401-shaped-eight-packet-sphere-strict-physical-refinement.md)**：独立真实种子2b4f，θ=.0415、四正半相(0,23,−20,43)π/40、C³包络；完整g是其48准确相位平均，静壳原I。母体自己的全时reach≥.107、D<1.059324568、held/D>.05100833、真开握区闭包diam/D>.20390332、含反射δE>0；全域ε∈(2.9329088891,3.208559140)e−6，三STL各3964284B。真实平滑后继610576自己的全域U=2.8588006199595357e−6<母真L，自己的K<9.211698、reach≥.107、全部新比例和端体积差>2.1023499e−7已付；其三新STL各3964284B已实际生成，SHA29b9f749/27ca05b7/695ed44a。第四阶相关余项+Cauchy高阶尾及31×40双Bernstein×192理性相位是完整证，不是采样。[R404](results/R404-second-strict-eight-packet-physical-refinement.md)实际610→六真步04fd同g全域U<2.623019304e−6<610真L2.71105617713e−6；精确局部Bernstein消去粗Hessian损失后自己的K<9.315379、r.107/D<1.059326151、held/D>.05100825、真H>.20390301D、含反射端体积差>1.04814e−7全部过。三真STL各3964284B；自身真点仍>2.4583167514e−6。第三实际空间层187141只是新有限下降，完整证继续。

八包旧98a/52d窄网约2.81e−6已被113×142×64真实跨度内部网4.61456/4.56488e−6否定整域下降；六包旧paired6b152四网5.2558e−6也漏了7.1817e−6峰。均只保真实失败，不借任何连续证。

**[R397六包同g首真后继](results/R397-thick-six-packet-sphere-and-first-real-refinement.md)**：裸ε∈(8.92110149,9.856368)e−6；实际8be全域U<8.16246e−6、自己r.107/D<1.060346368、全握持/真实大H/非全等已付，自己真点仍>5.61196467e−6。16/48/6的42c及两v3真步6441只是有限下降；加漏峰后6441三网4.83591e−6，更多内部观察4.83604983e−6。

root在字面6441上开放**整个实际握区补集**，不固定中央十字条、无y镜像额外握区，所有B样条真结区间中点与±.005纳入三观察。第一真实增量fa675968由180真LSMR、.02线步给三网4.74789148e−6、自样K≤9.37992789，附加完整C0≤3.13484420e−6；自己全域Gram/法管仍待。已再接受5828与9c7d两真步，三网最大4.65075006e−6→4.63511028e−6；第四方向三网无共同可接受下降，实际仅3新步。原g/基底不变，完整H的真实Green谱峰求解已启动，源b0472389、两网93×209×24/108×236×29、46180真自由度；实际选择与完整连续证分记。[源码与数学记录](notes/2026-11-30-3f95-complete-held-patch-and-curvature-adjoint.md)。旧v4在非C连续数组的reshape反传丢了曲率一阶力：真大网伴随误差3.16e−5，首版正确退出0接受；v5改坐标原位赋值，全问题伴随7.55e−16/1.22e−14。冻结v5 c1f78499；完整H源码678585a8。旧v4重作业137前0接受。各实际数据在持久checkpoints；生成数组/STL不入Git。

## 2. 其他已付新厚度的真实固定问题

**[R400真角谱厚腰](results/R400-rich-angular-thick-waist-and-strict-frozen-metric-refinement.md)**：同冻结e72f完整g，真32父L>.00047493921566，实际64/19→37→55得473d，自己全域U<.000118364075和r.370、D<3.689775、held/D>.0528329、真H/含反射δE通过。旧5786只同目标横向比较；128插结4384零新步。独立796a/43e52自己的全几何过，但粗Gram区间原重合。新CI46425308577的另一CPU谱系04b6/db3b已整域严降6.25e−9但子几何待；不能借43e52。short新全非轴初g用真全时空谱价，95c388/c097目前仅三错位网1.02673e−4；继续各自自己的全域证。

**[R398原R395厚腰](results/R398-two-fixed-metric-thick-waist-refinements-and-embedded-STLs.md)**：同原完整g，实际16系数87a31215 U .00355545586<裸L .01725203818；64系数fb668176 U .00314444613<16L .00319736129。两子自己r.370及10%厚度/held/H/δE全付。16三真实ASCII STL各<3.63MB，精确整数证明嵌入，已交付ZIP d2e655d4；路径与来源见前H。

**[R399](results/R399-physical-shoulders-same-metric-and-complete-normal-tube.md)→[R402真双空间分量肩](results/R402-two-moving-shoulder-directions-and-fixed-initial-metric.md)**：保R394全部真双袖、初相完整g与握区。R399真234控制末全U .10499927842；R402实际六步351控制5f232269给自己的全U .08979997549896597<父真点L .09552416128869494，差>.00572418578。9219264度量、348192几何闭时空盒0未付，自己r.273、初D<2.71823014、held/D>.05512778、H>.59985、含反射δE>.00144。末袖点对整个不变初像的单侧支撑>.14985明确付。[R403](results/R403-two-moving-shoulders-and-uniform-horizontal-support.md)同g十五真步06e1自己全U .08349994062398737<直接父R402真L .08546234989369413，25961472 Gram与389760几何盒全0。新增全水平支撑付完整肩相对整外袖外越仅4.01e−9，含反射商δE≥.01744299845，不再把内部物理位移人为限到.017；下一675真控制精化继续。

更旧R391/392双Enneper、R393倾盘及R396三子/两刚壳各完整定理保留；root更低的XYZ候选只有有限观察，所有细节在前H/根真实求解notes。不开不合新.1厚度的无止境微下降。

## 3. 原R262指定文件恢复

24raw、13185输入与G6规范9e52284f/G12规范568d2e7d全部匹配。重生stage1/2末位随机器不同各有真SHA；stage2三真STL各4471284B。第三真31/31反代场33423774255ab81977bdff2362a425caeaa05849af72ff63b9bceae6d4f7f50e已持久；两观察峰8.0575740353e−10→6.0725308570e−10，不借历史6aaf/5778身份。第四场5844训练行与244原包已真完成，独立逐角Schur核在13:51已完成31/31前推界并开始真实逆代，逐SHA滚动保存；主机重置后不再重生全H。recovery只跑单一原核进程，工作卷不足350MB自动缓写到home，原77MB准确query与关键字段不动。最终第四场自己的完整证和三真STL仍待，必须给用户实际文件。恢复义务与新.1解分开。

## 4. 执行、权限与已读规则

当前正常partial/sparse clones：/tmp/visible-3f95-clones/{public,private}。10:14重新clone并真pull：public386e427cfb233a50e79c44f72b8ae28f038e0d29、privatedcf19697ba9e402f54bed9797ac9de137f8b7c65；三README hash全不变。持久小源码/checkpoints在/workspace/scratch/3f95e8cefdcd；/tmp及/home会重置，不把可重算大阵常存workspace挤盘。

13:07–13:14主机不可用，/tmp及/home重置；workspace源码和真实字段完整保留。R399正式稿已按§8成功存7b5ab59f；R400 API候选045cdd0更新ref返回GraphQL未知错误，读回main确认未发布，改本次正常Git保存。13:14重建两仓partial/cone/sparse-index（private899B），并完成新的双literal pull；旧本地89b91fc6已由同正式稿保全。

最新根直接读的双partial/sparse clone+literal pull：**13:58:42 UTC public6aa601f435f126ebed6ef41ed9d9c9f2ab734174，private1b2d02e94fb6316f5c399fcffca17c55ebf5328d**；两仓pull均正常退出且三README逐blob核不变后才允许单独推送，任一失败即退出。精确私QUEUE仍本会话进行中。下次最迟**14:58 UTC**。完整已读HEAD在[拉取账](notes/2026-11-29-3f95-completed-runs-literal-pulls.md)。

规则blob公99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、题612306433cb794ac70a51af85982b308e990c43a、私1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。每pull查三README，变则只读差异；先pull再推，非快进立刻pull --rebase再推至成功。令牌只瞬时命令。H<10KB、md<100KB、topic<200MB，不写根LOG；§15可再生数组/mesh/完整证/Actions输出不入Git/Release/artifact/cache；只源/真实控制/run/SHA。旧误存回执已7ac1c25c删除。新代理遵§16。继续实际任务。
