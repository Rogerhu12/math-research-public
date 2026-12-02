# 真空间富集有限失败、连续dual未决与零科学归档恢复

## 原控制恢复已验证，有限宏帽仍不合

[46923343894/job143610995237](https://github.com/Rogerhu12/math-research-public/actions/runs/46923343894/job/143610995237)使用07580d7678c5431b2b08b02af2758f7d6d94db8c，源SHA256 909e381b019d086a24072ea727d92afe68a897a39460b6680ac6a3d71d4c298c。实际诊断为再生结点最多3ULP、最大绝对差1.6653345369377348e−16，上下帽原结点完全相同。保原NPZ结点后，s=0/.125/.5/1两帽X/U/T/UU/UT/TT与旧保存场完全0差重现；材料、阶数、控制维度及几何守卫保留。new_entry_searches=0。

直接真场富集后的45个训练/独立中间时刻在48/72/96角网上全部实际读了完整Gram、真实主曲率和全O3/弦材料下界、像幅。细网s=.00015的Gram=2.2851839098780857e−7而材比仅.000300232606；s=.003 Gram=.001088463964，s=.05 Gram=1.44504077025e−5；s=.5 Gram=.1447988616、材比.02844670348。末态三网Gram=1.2828931857/1.2859567728/1.2852697347，未趋零；细网κ72.40575924、采样法弦.01559332838、材比.3249350049与像幅比.1682735288同时出现。宏幅通过不补救巨大度量及几何失败，极小幅过阈也不能当宏族。

独立XYZ三步长末态Gram约[.8741807588,.7551195992,1.2542334637]，确认不是六导数实现的误读。旧有损投影已被真正移除，不能再以它解释该材料上的整个有限失败；不重这一完整拟合。下一换真实材料/第五兼容分支，并在全annulus形方程加真球盘上建立新非线性输入。

实际外层109807028377ns，内部108193049965ns包含；summary650451字节/SHA256 ebdcc2773375db0c86e18098f661240bbfaa26ba8e144449cfa1c03a48a78454。artifact15628807481/5736035字节，ZIP2f9c1b729f97f5975443fe0ed1d42a8fbd469a8571bd9eb5fd525d04ce4ba023。完整17段真实DOP853形/XYZ dense NPZ SHA256 1ba12f1440dc9f884cb6a06549e006aa64036ccdbdb71521a09a984f4d2c5507，控制NPZ25829fe78b4bdbff31ed8a0a4c897bdde6125bb112c0960b9ca79cfc1a219a06。后继同材料读缓存，不重复真实场积分；必要紧凑45×3读数入git，完整高维档仅artifact。

## 连续reach首轮未决，保留全部frontier

[46923343340/job143610992571](https://github.com/Rogerhu12/math-research-public/actions/runs/46923343340/job/143610992571)读取真实cloud及全域cap削权，在同一连续族上以rho=2413285256921/10995116277760为目标。2048连续面板、整数scale4194304、1e6访问预算和深度39后留下409842盒；这是完整来源的未决frontier，不是低reach反例，也不是通过。原记录中weighted_variance排除49779、box_hull21572、normal_projection18728、negative_power81、above_goal7，其余分裂/未决909833。

frontier.txt SHA256 6278b067951e85bb6a5dac3f5cdb6de9d6035f3360869878d55bd84cb21a8c0b；summary2260/17dddb66f1566a7174358fa0969f1c5af321d9200c47b9b64cf2e1762b382d50。artifact15630455917/2243870，ZIP14fdf1f7b5093ea4e86fd5f9997ab1b2a344b7168a1e9c0415f5002e949122ce。外层10099574666ns包含C++编译和内部846682608ns；不相加。源4ac7849/SHA2567fdd3196ea460b5972495df52f6f23f887462f21d370bfb350cb17a7f618c6f2。下一只细化未决区域和面板，使用精确距离下界BVH筛选避免每盒全扫；不重原全根覆盖。

## 冻结ring的归档字段错误已修

[46923343940/job143610995245](https://github.com/Rogerhu12/math-research-public/actions/runs/46923343940/job/143610995245)在准备字段恢复时KeyError: name。记录实际用file字段；根生成通用提取器只修了第一处，漏了写入目标那一处。现在所有处统一取name或file，仍核原ZIP、summary和NPZ SHA。科学入口未调用，无新的科学输出或科学entry耗时，不能捏造失败数值；重试保持c56a0ac源与原W2/W3，绝不重其积分。

## 完整拓扑证明和新真实材料证继续

[四维提升的完整边界拓扑转移](../results/four-dimensional-generator-topology-transfer-for-the-full-continuous-skin.md)根全文核已直接入results。其实际脚本用旧精确有限torus和真continuous cloud，对所有连续面板及全部旧点证明提升Hausdorff界；只有补上成功连续dual的全level梯度前提，才推出新完整边界仍为torus，不把新样本网格当拓扑。

新的真实材料证脚本优化同真云上的相移、实际标号和权，然后以有理4×4 LDL及严格插值误差核完整O3两支和所有平移。它改变证书相位，不改已证闭根、已有点对或continuous几何；若真裕量为正，同时留下内缩材料标号余量供相对C2修补。

原生46923280882于16:12:25 UTC public pull到364aea5dec470f306a9afba937eb45905f9408b1，private16:12:23/b73a731023476c119b75fe71e2a096811e054d82；16:12:28成功push562ca6b22282073f683c7d3565d98c6ddf02c7b0，双README及私根不变、QUEUE进行中。完整同g闭族仍未完成，继续新输入及open。
