# Request151：同次准确九目标的公共坐标全覆盖与字面参考比较

维护：ChatGPT /root/exact_refinement（GPT-6 Astra Pro，AI-assisted），2026-11-15。

## 1. 本次实际可执行范围

本请求保完整原147 request及原19源作为来源，在本次公开Actions重新形成原连续C、同cut两jet、实际M96 core、R323 recipe、v3准确definition及数值compilation。当前C重建明确把原147的1800s工作预算改为3600s，原f12f科学源、数学对象、完整范围及其余参数均不变；原构造wrapper仍逐字接原147 request。随后用一个独立消费者支付 [R326](../results/R326-common-coordinate-target-enclosures-and-same-field-metric-transfer.md) / [R330](../results/R330-centred-common-coordinate-difference-and-target-coefficient-bounds.md) 的公共坐标目标包含与参考比较。

它保留 [R320](../results/R320-actual146-direct-normal-responses-and-finite-parameter-resolution.md) 所记实际九参数，不自动归零，不继承旧搜索的域或尾响应。原147的已删除输出SHA不充作输入；本轮所有实际输出SHA均由同job文件真实形成。原147 wrapper仍诚实报告其原schema和request147子程序身份，外层151有独立trigger、request、concurrency、输出schema及新科学源。

这不是byte-only读者：新消费者在Actions执行严格有理/整数区间算术、全可能分支包含、中心差与误差系数界。它没有native、RHS/J、QR、非零场或fullDN调用。工作目标δ≤10^−7不替代任一原native门，也不要求域或误差检查先通过才允许原子147完成。

## 2. 冻结运行文件

[Original interface specification, lines 14–24](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request151-common-coordinate-target-enclosure-interface.md?plain=1#L14-L24).

## 3. 原子147与当前完整来源

[Original interface specification, lines 26–55](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request151-common-coordinate-target-enclosure-interface.md?plain=1#L26-L55).

### 3.1 原1800s来源与本次3600s实际预算分开

根提供的actual148原读数为1800.010812505s到期时仅完成1432/1440头部片，首未付sqrtE_B callback为ResourceStop，Rout/cut均null。这支持为151真实重建增工作预算，不支持假定3600s一定完成，也不是ODE或共振的数学失败。

已读f12f `argument_parser` 的 `--budget-seconds`只是默认1800；main只核有限且严格正，`WorkBudget`直接使用实际args，原`input-binding.work_parameters`逐字记录实际值。原cut reader及factory不硬锁1800；原147构造wrapper只核其construction的256/65536/32/300/112，不把上游E预算硬写成1800。

因此无须改任一原数学源。151的新`actual_continuous_E_reconstruction`参数表逐项等原147 scientific_parameters，仅budget_seconds=3600。workflow显式用该表形成当前f12f argv并打印原1800表、实际3600表和完整命令；原147 request仍为17398B/4b6f原件。消费者进一步核真实tail input-binding的完整work_parameters，预算按原argparse实际float类型3600.0比较，其余各项原样。原构造调度日志中的旧“E budget unchanged”标签已改成明确原1800/实际3600，不能用来源表冒实际运行参数。

四原输入为T112 config（2161 B / 01930f3bcb365d77f7e7959b021b95e7c38a3f5c8d05671747ec6359349454c5）、calibration ledger（109004 B / 563a99973230a7f15d1c1ba8537edae34bc02158a0cfff90160d37f57e3ab2f6）、stored-ready（29774 B / c1c44f2384845c25d2dcb0ec7127934fa46b54aa74613efcd6f9f6bcf0eb541d）、完整accepted M96原gzip（2614352 B / b4d2b98abc1da2dd149ca28e83ea17963a0d2a50b3c454baabc92f6229b412ff）。实际路径及历史ref完整保在原request和151的input表。

准确core取真实`/fixed_scalar_profile/geometry`，core_end取`/mesh/-1`的binary64字面精确值；cut取同config的实际binary64 rCut，不改成3/10。九参数顺序固定`[p1,p2,p3,theta1,theta2,theta3,eta1,eta2,eta3]`，完整原值如下：

~~~json
[0.3055213835477326,0.21645013203050154,0.34270051957744246,
 -0.06322334619266512,-0.01747451701873286,0.9376115689625685,
 1.0751306255033548,0.6886900390922872,0.9385431607625546]
~~~

它们只作为真实参数recipe；本请求不声称存在这些参数的接受场。

新消费者的已发表证明|字节|SHA-256
-|-:|-
R326-common-coordinate-target-enclosures-and-same-field-metric-transfer.md|11814|f6e26927885fa52283808fc486a81aac5b04c01f4e8a546b3fc88f779fe8b6c4
R330-centred-common-coordinate-difference-and-target-coefficient-bounds.md|6297|027efb88834bd95ea15b0f35730b070aba161fea51e59d8eb3dbeaae428bc6bb

原R300/R323、原C/R297/R306的proof仍由原147实际检查。当前已读README根blob21bd547f56590b7f2dd279d0297efb289a9b2783，题blob bff8aea253a9e6a7a4fac28d810ac454c5499fec。

## 4. 重新构造准确definition，逐字段相等

`rebuild_actual`不以definition自报source/hash作为准确对象的替代。它读取并绑定本job原construction-result、factory result、model recipe、width selection、accurate definition及numeric specification的实际原bytes；原C result/cut readout和factory/construct的run/source必须确为当前job。

随后按原source执行以下最小准确重建：

1. 原factory `cut_jet_from_actual_cover`重新绑定完整实际C/cut合同，保共同语义E0/E1/E2盒、自然域、cut原字、point全部leaf来源与原未付范围。
2. 从真实core/末点/cut/九参数调用原147 `select_recipe`，逐字段核完整实际R323 recipe与calibration；这是在Actions重新形成小准确表达式，不运行原两次全域搜索。
3. 调原factory `build_expression`及`Tree.evaluate(...,256)`，核原十一construction条件与完整数学DAG、各piece、真实local_interval、三支撑、各derived roots和九个系数。
4. 从原输入receipt、tail binder和实际proof重建原`definition`的全部字段；每一顶层字段作canonical比较，最后原factory canonical完整bytes（含LF）必须等实际definition bytes。

`base_complete_domain`是原已执行factory的证据字段，不在151再次做其数学。其原完整ledger只流式核size/SHA，完整原factory报告如实保留；原九域ledger即使数百MB也不再读成巨大JSON对象。不把“已绑定原报告”写成151重审了每条旧域算术。新151的独立公共坐标域结论来自后面的新完整cover。

原requested-nine-domain=false不阻止151。若本job尚无实际definition/numeric compilation，消费者给明确source/input未付，不捏造目标。原严格construction条件、正宽/正长度是形成这个准确表达式与合法除法的数学前提，不是给native额外加门。

## 5. 固定网格表示及包含性

设S=2^320。原factory逐节点用其原准确Fraction算术和256-bit向外sqrt给闭盒[q_−,q_+]，151转成

$$
I(q)=\left[\frac{\lfloor Sq_-\rfloor}{S},
             \frac{\lceil Sq_+\rceil}{S}\right].
$$

每一个原Q节点都保原端点与新整数盒记录，并直接核包含。目标的准确语义叶和表达式没有改变，256是原sqrt工作精度，320是本消费者的后续表示精度；它们都不是把真实叶替换成字面常数。

之后区间运算只存两个任意长整数。加减精确；乘法取四端点乘积最小/最大后分别向下/向上除S；除法先排零，对正分母四端点商按整数floor/ceil取外包，负分母同时变号；平方跨0时下界取0，其余取两端平方极值。多项式Horner、真实导数、支持项、hull、交集和相对界均在这个外向网格上完成。不会在每次poly运算中引入不断相乘的Fraction分母。

这些端点运算逐步包含准确实运算；由运算归纳，新值包含原Q盒所涵盖的所有实际准确对象。量化可以放宽结果，不能据此缩减语义叶盒或宣称准确实尾根被算出。分母含0、两个独立有效差盒空交等情形明确为消费者/输入/包含责任失败，不能作为原几何或native拒绝。

所有整数bounds用`lower_integer`、`upper_integer`和`binary_exponent=-320`记录，避免只保display float。最终误差上界也是准确dyadic上界值，不冒实际误差恰等上界。

## 6. 全公共坐标与准确/字面两套片

公共域固定u∈[0,1]。准确目标是

$$
\alpha=L^2,\qquad\beta(u)=a_p(Lu)^2.
$$

准确L来自共同E0/E1/E2表达式，字面参考ℓ取实际numeric length word。两者身份不同。每个准确piece的anchor/width/系数取同一DAG外包，保其原local_interval；对任意U，枚举所有可能非空

$$
T_i=(( [L]U-[A_i])/[W_i])\cap I_i.
$$

代码只先用合法physical外包作空交快速排除，再做这个完整商与交；不按中点选准确piece。所有非空piece结果取hull，端点可保多片。每片当前位置用([A_i]+[W_i]T_i)∩([L]U)收紧，仍包含所有实际位置。

三支撑都保真实left与stored_width。全部九控制为p_(3k+i) w_i² B_k，k=0,1,2；对s的一、二导数分别p w_i B_k′与p B_k″。B_k是原degree6/7/8多项式。支撑坐标与[0,1]取交；可能落支撑外时再与0取hull，不能直接删掉跨界部分。原数值addition order `[0,1,2,4,3,5,6,7,8]`保留；准确实目标本身不依赖浮点加法顺序。

准确公共u导数完整为L a_s、L² a_ss。每个叶保存a/as/ass、u两导数、α/β，原控制系数和所有候选piece/support索引完整。

字面参考的piece取实际numeric compilation原word表：anchor/width/DAG word及全部多项式系数按原索引核同；实际common lookup partition有419片、420边界字、首0末ℓ且严格递增。每片除ℓ得到自己的准确闭u区间，两侧seam都保。参考piece local t不截到[0,1]，也不改成准确piece的local_interval。参考支撑右端是准确left+stored_width，保另一个rounded-right字作来源，但不用它换准确支撑。

对原有限系数的导数是其准确实多项式导数；不是重复调用IEEE程序，也不拿原rounded first/second临时数组作准确导数。原所有compiled words和参数word保持实际来源。没有重新运行原numeric float DAG，更没有声称程序形成/舍入误差证书。

## 7. R330中心差与三个独立域/宽度判断

固定一个numeric piece内的闭U，以准确有理m为中点；准确目标在m处仍保所有可能piece。

$$
D_0=[N_j(m)]-[A(m)],\qquad
D_1=\ell[\widetilde a_s(\ell U)]-[L][a_s(LU)],
$$

$$
D_{\rm ctr}=D_0+(U-m)D_1,\qquad
D=D_{\rm ctr}\cap([N_j(U)]-[A(U)]).
$$

R330保证两个差盒都包含准确差；交集空说明包含/绑定责任出错，不是域反证。所有准确/参考半径、导数、中心项、整段导数差、直接差、交后差均输出。

若准确a盒下界a_−>0，令ε≥maxabs(D)、ρ≥ε/a_−，以向外算术得δ_β≥2ρ+ρ²；径向独立得δ_α≥maxabs(ℓ²/[L]²−1)。叶的共同δ是两上界最大；全覆盖的共同δ必须纳入全部现存叶，不能丢掉过宽/未决叶后取最大。

各叶分开报告：准确a严格正、准确|as|严格小于1、参考a严格正、相对比较工作目标是否达成。只有a上界≤0或整个as盒≥1/≤−1时，才能记录该闭范围严格域反证。这样的已反证范围不再反复细分；其他未能通过的宽盒保持unresolved，不声称真实域失败。

“有完整目标包含”“准确域已证”“比较δ有有限上界”“δ≤10^−7工作目标”“δ<1可用R326合同转移”是不同字段。本消费者无实际场，因而即使δ成功，也不单独付同场metric或闭面责任。

## 8. 先完整粗cover，再原子细分

策略先按实际numeric lookup的419个闭片逐片形成合法粗包围；只有419片都已有包围才进入adaptive。它避免深度优先把全部预算耗在一个片而没有其他片的粗证据。若连首遍也被真实预算/异常中断，所有未开始/未完成的原片准确区间、index、depth0和reason均完整保留。

adaptive用显式队列，对尚未证明域及工作目标且未严格反证的叶二分。两子成功返回前，父粗盒始终保在当前cover；只有两子都完整才做一次替换。每次替换保存真实parent/children IDs和准确端点。若仅左子完成即停止，父盒保全域，已完成左子仍保原记录但不冒完整两子替换。

总上限65536次实际查询尝试（含初419）；每个原片深度上限32；900秒从消费者进入开始，包含绑定、实际表达式重建、首次grid转换与全部科学查询。预算时不是新数学拒绝，也不保证在给定盒/资源内达到任一δ目标。最终保存全部cover、逐numeric piece闭覆盖身份、全部frontier、depth与原因、当前中断事务和未访问整片。

R330固定语义叶盒的宽度不能靠无限u二分消除；本请求不改E精度/尾根族或另外运行参数搜索。

## 9. 真实文件与中断恢复

[Original interface specification, lines 172–190](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request151-common-coordinate-target-enclosure-interface.md?plain=1#L172-L190).

## 10. 实际CLI与同job编排

[Original interface specification, lines 192–216](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request151-common-coordinate-target-enclosure-interface.md?plain=1#L192-L216).

## 11. 静态完成与尚未执行

当前完成源码AST、workflow YAML、18段bash -n及16段inline Python AST；完整source/request/workflow字节hash和20pins接线检查均只是静态。未在本地import任何科学模块、未运行原core/factory/profile、没有本地区间/范数/矩阵/求解或fixture。可由原公开源重得的静态回执/生成脚本/diff仅临时，不作为科学执行前新增审核门。

此接口没有预填151 run、source commit或未来输出SHA。实际运行完成后读取全部原范围与flags，才能报告本次准确九目标的域与比较结果。新C完整非零尾、真正112边界响应/338及means、完整BVP/FD/audit、同场六jet/全tail/two caps、强C²/闭嵌入/reach/整像held/冻结后精化等责任仍未由151支付。
