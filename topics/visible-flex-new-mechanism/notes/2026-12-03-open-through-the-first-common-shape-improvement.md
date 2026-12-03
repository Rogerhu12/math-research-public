<!-- 原根目录文件 git blob e78cd55e4727b233abcfa55c1fede316ff5b019d；相对链接已按本归档目录调整。 -->

# Open：大振幅新机制

**进行中，未完成；Astra-new-mechanism-4fe8b2c7-20261202。** [HANDOFF](../HANDOFF.md)给最近真实pull、原始输入、当前run与结果出处。[本次整理前全部open](../notes/2026-12-03-open-through-the-whole-complement-criterion.md)保留所有旧任务、适用条件、失败、材料与更早archive链。历史中的“待返/未证”按较晚实际回执和证明更新；归档不关闭其余问题，不允许重复已登记计算。

## 1. 同一个完整族必须同时通过

按[题README](../README.md)：闭连通M、全t∈[0,1]为C²嵌入且族C²连续；D=diam真实F0，扣完整O3和平移的δmat≥.3D，独立δE>0，全时reach≥.1D。全空间×时间对同固定g最大相对Gram≤1e−6，而且保持同g、参数和时间范围，网格/角频/时间精化至求解或机器容差。还须若干可重建<5MB网格、严格存在差距；达标后继续.5D/最大比例。

固定非零Ω的小误差流只可能通过误差阈值门，不能靠缩窄修缝带把固有误差变成同g收敛。形状优化层各选新g，不作第5条的验证；需要一个实际精确解机制及选定g。有限jet/矩/节点、另一g、开带或初态reach也不替代全族。

## 2. 正在执行的真实接续

| 工作 | 官方 run / job | 直接输入及下一检查 |
| --- | --- | --- |
| 原外域全高度方差与物理伴随：已返 | 47019034281 / 143955766906 | 全高度Ω6.336286、方差6.713611，实际clamped伴随通过双中心差，新+5e−5降3.574e−5；summary25f366e4。原H0重解，整补域另候9baa。 |
| 两真肩接至保护带的完整补域：已返 | 47019050952 / 143955823958 | 全24577/48770网与24194高度过；J3.622561，shape/中心差通过。真H d3c81df8/force44a7c97d供首joint；全g仍失败。 |
| 新固定材料的完整极桥：已返 | 47019727451 / 143958100994 | b32摘要，冻同场0fd96f5a，强Gauss仍大且单盘X缝.22926；fd53真正端逆向与aaf/e45真实闭图已据实际状态首发。 |
| 真负肩越过旧曲率斜率门：已返并排原长双肩 | 47017112459 / 143949229691 | 十二新站达1.05，β.38616、工作.81794；保原两镜肩至.83严格D>3.2而reach≤.32，停止延长该物理分支，继续短中桥。 |
| 全物理材料连续两次真实返回 | 47014082535 / 47024171312 | 原3步后11fb又13试/5接受，末78a0125c；I3=500.56、条件I5=−552.36、W+.01185仍未过，接同条真实异号线。 |
| 固定正G的真实二形：已返失败 | 47004863786 / 143907123128 | summary69db7111，节点Gauss小但Codazzi75403/真实Gram~3e11、极不闭；末da88d74a供强LC后继，禁只重弱窗。 |

全部实际结果以本节和后续带官run回执为准；不把queued当结果。最新actual公pull03:55:15 UTC（NFF后立即rebase），私pull03:55:10；两根与题README均未变。此前03:08首轮迟3m32仍保留；读过commit/回执及下一≤04:55:15期限见[HANDOFF](../HANDOFF.md)。当前全部题标仍未通过。

## 3. 真闭torus：求完整补域的一个实际好形状

已有真实闭C²载体、完整C²材料流、δmat>.3D与五标δE>0。[完整流](../results/a-global-periodic-material-flow-on-the-actual-closed-torus-with-prescribed-ribbon-phase.md)的全时误差精确来自logQ差和AC差。接后全reach≥.1D与共同精确g仍未得；原解析reach不能移给接后。真实所有w∈[.06,.11]接入和D≤2.194512728606014已有完整证明。

首全外域用原闭合盒的实际Hermite传播、真entropy KKT和完整有向annulus验证，保存实际投影/切网/Dirichlet H/叶态。其全正则PL容量与有限整叶全相位是离散诊断，不能代光滑曲面的全域误差。若已有切网，直接用真实rim标签接入整宽肩至±.015，得到**整个补域**的新Dirichlet问题；不能只优化外中环而遗留两肩。

[全补域J和一次形状伴随](../results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)已证明J=0等价于保护带完整相位能延为全局等距流，含双rim通量、C²及横向period。下一消费实际H计算全标高方差/最坏叶，并用保持双缝全部2jet的真实法速度，核新物理网格的有限差和伴随。法速度大步必须重新控制真实D和全几何，不借肩部旧包络。[全空间凸包变形](../results/clamped-convex-combinations-preserve-the-true-diameter-during-whole-complement-shape-search.md)现用真γ锚、非负B样条和开放保护领，严格保D不增并给ε(1+6D*/h)<1的嵌入预算；消费收到的真实shape力可直接挑新方向。真锚与dyadic云、binary64显示三层误差分开，新增reach和精确J零门仍独立。

[单一C²图修双缝](../results/one-clamped-harmonic-cylinder-chart-repairs-both-true-rims-for-every-material-phase.md)给Ω及A的明确**全部相位**误差上界。现候选未有足够小的全域Ω，只有部分PL读数。L²→sup另需独立连续W0/Kp/Kt；最后同g条件不能由这个近似上界单独推出。条件性的C²α真嵌入紧序列/J→0定理也尚未提供序列。五标仅用于原两螺旋plateau覆盖的规定相位区间。

几何当前事实与禁止重复：

- 原.03固定缝所有保位置/切面的C²插值已严格失厚，原静态整移群另被真∂vK跳排除。不要再调其cutoff；不外推到新宽肩/真移动图。
- .06原quintic/flat κ样8.489/9.215；自由v/ψ实返36d6811半步κ7.032/log.3718、全步κ7.909/log.2971，仍不够。实际三个NPZ保留。
- .11实际58896e6/c7a1a4a6的κ样9.929、log.9644、法半径样.10167未过。χ″的小界不是真实κ。
- [mixed短双法弦排除](../results/all-mixed-bottlenecks-are-excluded-for-the-actual-wider-entropy-shoulders.md)已对原.06两形及原.11成立，[首精确Fraction核](../notes/2026-12-03-exact-wider-mixed-bottleneck-transfer-return.md)47004416413实返三者全过，.11真实mixed余量740085919470043/2350206104371200000>0。只剩改区全曲率和改区双方短双法弦；自由v/ψ或外域新变形须重新核位移/法向/修改区，不自动继承。
- 原normal-degree44456面已全部通过；旧float0接触不曾是严格嵌入证。完整940db atlas双Lip与Fermi/DtN接口保留。不重原22bump、已完成deck或旧百万frontier。

## 4. R938：从真实全角出口解同一完整帽

温和真腰的c=.07全非线性负肩已到t=.5。[全半长肩法管](../results/R938-the-full-half-length-true-shoulder-has-a-signed-tube-to-its-first-focal-distance.md)现给两肩+腰全signed半径.32单射及自身D<2.97；证明中虚延旧p到.65不属于实际mixed桥。真面积增量B(.43)−B0>.0119、B(.5)−B0>.0195，初始>.80缺额仍未付完。

完整正极盘的Monge–Ampère Dirichlet、全rim M唯一性/曲率max在rim、开弧(L,M)唯一性和盘内双切球均已证。实际a=.9斜spindle完整盘给明确非恒目标，两紧支径向脉冲对所有偶频完整匹L/M并独保n/均值，使Codazzi精确。**仍须解中环标量Gauss、真全rim位置/frame、两极regularity与闭合**。不能把每条经线各自配准当一枚物理盘；也不能把指定二形代替实际XYZ的形算子。

[新混合输入已实际返回](../notes/2026-12-03-actual-mild-shoulder-mixed-bridge-and-single-spindle-return.md)：末真.5实际Gram尾5.3166e−5，桥Gauss2.4337、单一刚体rim位置1.34007/框.79717、pole散1.33492、disk Gram尾6147，未闭。900a18完整肩与e0983完整桥是下一真正输入；用强Gauss/全rim/实际D共同修正，先核固定σ的高度必要条件，已排参数不再求。换真实入口/正盘/中环控制时保原态，不重旧狭腰Fourier升阶。旧397982已实际Gauss1.316、极spread.8763、XYZ Gram尾16020.05失败。

[新的短真肩](../results/R938-exact-extremal-fronts-and-a-short-physical-shoulder-that-consumes-the-circular-inlet.md)的完整极值前沿现用于[另一真实闭厚材料](../results/R938-a-closed-thick-carrier-with-two-true-short-shoulders-consuming-the-circular-inlet.md)：b=5e−7、p″≤5e−12，两真.30肩全消原极值圆区，真2jet回柱+.31凸core双帽给完整signed.303法管，标后D<2.93/reach>.30/材>1.04>.35D/δE>0。远strip与远cap的共同g仍须求；只几何已闭厚，不把小p″或另一个g当精化。原b=.17薄帽比较仍在，非此材料。

[真实闭球完整判据已证明](../results/R938-global-reach-of-a-mixed-sphere-from-the-horizontal-normal-curvature-of-its-true-immersion.md)：|S|≤1/r，kh>0且kh≥r|detS|，水平退化标签S>0，即给全嵌入及整个signed法管/reach≥r，包含跨区与两极。必须作用于**实际全局浸入的S**，或由精确全域Gauss–Codazzi和真极regularity整合得到的S。当前未解mixed桥未获得这种输入，不能用有限二形拟合代替。

## 5. 固定外传递的真实材料选择

[首有限SL2叶步](../results/R938-one-actual-finite-step-on-the-five-window-full-transfer-leaf.md)给真实7d842材料；两paired精度均降I3/I5，但只约1e−8/1e−6，仍远。直接I5相减误差同阶，不能充额外精验；新κD样不借旧严格初管。不要串接微步。

[全肩连续f″预算](../results/R938-the-continuum-acceleration-budget-for-simultaneous-cubic-and-fifth-descent.md)的五弱核、两clamp+三SL2矩、L¹商空间maximin及C∞精确矩修复均已证明。[首全肩预算已实际返回](../notes/2026-12-03-full-shoulder-budget-on-the-actual-finite-material.md)：43/75/123实际格的B=2共同相对收益仅2.117e−7/2.150e−7/2.156e−7，末高阶独读dual为2.278e−7；三份真实控制已保存，0新材料fit。不再链原微步或单升分片，改实际材料/外传递约束后重匹真出口。数值五矩尚未严格连续修复，求积双值不是有向证，B=2只约束log控制的二导。[完整释放物理极参数公式](../results/R938-releasing-the-spherical-scale-angle-and-first-mode-amplitude-in-the-cubic-and-fifth-residuals.md)现保真实首Robin而放开整个六段w、d/x和极幅；端项+三个waist消元完整。新87fd入口同时降I3/I5与独立R32/R52、原终腰weak窗，按新D/κ/极参数筛有限步，冻系数重读；不是只靠a_e缩小。[首47013205038已返回计划](../notes/2026-12-03-released-material-first-plan-and-exact-resume.md)：共同线性fraction .802318，但新probe读整数键时KeyError('3')，实际尚无接受新材。已存plan dac95ec6及完整3e6e08e摘要，恢复源码66688/config6ed6/workflow9278已逐字段核plan并首发，兼容所有数字键，初LP/adjoint均不重；每个新lower/upper一完成即独立存档。保最大弱窗正超量.5521，实际finite后才判下降。下一仍需两个真实障碍同零及完整有限宏族。

[有界转弯首方向](../notes/2026-12-03-the-bounded-turn-direction-stops-before-cubic-closure.md)已官返：小幅I3≈519290，大幅仍正346962且κD/10样1.27370失败。无cubic crossing/R32/I5。真实973eb5/2bdd99等态留，仅换受几何预算约束的新方向；不重复原首根或此单方向。

46d5的全频Green多项式角损失仍须一个实际认证h、极加权空间、全非线性矩和有限宏支。3c859完整全帽Green必须保所有整数频率、均值与两实k2条件，π腰不授权删奇bulk。旧三逆初态只指定旧终oval被排；换终腰/真实材料仍开放。4d1b/270c直口与物理边角校正的原适用条件继续保留，不能重49slice/18path/旧根扫描；历史I5未算的输入不能写成失败或成功数值。

## 6. R935：固定真实正G，消全方程及实际位置缺陷

旧J4/J8实际G不正，不能算其LC。新00bc93d1是全域严格(.5,2)的degree3候选，须一直冻结；24630e5f是它自己的LC场。已测空间节点全时Gauss≈8.48/Codazzi≈24，不再拟旧Γ或借旧XYZ。

新18472先校准真Kg的Gauss，再以6det1幂零/96幅度修二形，同时读取51弱矩和四真材料弦；最后全系数冻结，加密独立弱积分/时间节点/弦积分。P24/D6先空间清分子得到30阶全时间节点包络。完整XYZ的Gram、环holonomy、极spread、fullO3 RMS独立报告；四弦尺度不是真初D，51矩不是全PDE，节点全时不是连续空间。

后继继续同g全空间/全时间修正和真正全球位置；无真实Y0之前旧D/材不可搬用。b780有限Codazzi解空间、c6e8/d15全Gauss预算、真实13353最小预算、极/全图LC与时间多项式只能恒定等结论继续有效，不以单升时间degree或缩load冒同幅精化。

## 7. 其余未完成任务仍有效

R520厚精确小柔性仍欠宏材与可算系数；R940B/C、Cubic全时间分母、H101/108/109/110–120、H118/H116、Padé/O5/O7、刚芯/凸包/真肩及原七方向，按[此次完整archive](../notes/2026-12-03-open-through-the-whole-complement-criterion.md)、[更早全部open](../notes/2026-12-02-open-through-the-three-strict-initial-tubes.md)中的原任务和全部引用继续。没有通过最终同族门时，某个子问题结束就接真实下一问题。

## 8. 持续执行

每条实际结论立记源码/参数/run/hash/实际成本/适用范围并推main。科学只公开Actions；内时包含于外时不相加。至少每小时真实pull，之后含失败/NFF检查双README；变化只读diff立遵守并记commit，NFF立pull--rebase再推，不force。小文本API发表不冒终端pull。环境、队列、网络或记录缓存失效时保已写内容，恢复/退避并继续推导。HANDOFF始终明确未完成。

**同一材料新的可继续区间。** [有效低阈值定理](../results/R938-the-actual-noncircular-negative-shoulder-crosses-its-original-minimum-curvature-slope.md)已证明原c=.07肩能越过p′=.30；在.90真实全圆h_min>b²，重启合作系统和加权梯度可继续至p′=(b+β)/2。待原真实.5态返回后，仅接算.65/.8/.90/1/旧门及新出口，保存完整15列、β、位置Gram、水平曲率与面积。原.5法管不能借给新长段；仍须同g完整远帽。

- **实际外域失败后续，不重已完前缀：** [首次 full-site 残差及真实恢复](../notes/2026-12-03-actual-exterior-projection-failure-and-full-site-resume.md)锁定47004183517/art15674739368；5aae恢复同一852site、原gate、唯一已完NPZ，并首次记录真实坏查询。尚无cut/H/完整叶。恢复官方返回后直接消费新prefix或cut，不能重整旧拟合。

- **已严格排除原完整桥材料中的全部盘参数：** [真实有向高度证明](../results/R938-the-physical-pole-height-excludes-the-returned-spindle-from-the-global-thickness-target.md)排除真.5肩、W=.9、R=π/2−181/400、两镜及上下反射下全σ∈[0,.70]达到reach≥D/10；与Gauss残差无关。停止未发a91固定σ和仅放σ后继。新输入须实际改变桥长/极盘固有半径/出口或对称类，并先用两真实轴位姿与共H可达约束消除新空目标。

- **真负肩继续输入已首发：** fd75d54（scripts/r938_resume_the_true_negative_shoulder_across_its_minimum_curvature_slope.py）配4f0c77c与a8f98a0，只恢复47002297778实际1536角/900a18的完整t=.5状态，向.65/.80/.90/旧t_b/1.05新增区段；独立双径导测真实XYZ Gram/两曲率/水平曲率门/输运β/面积工作，逐出口保存。单角网不声明空间收敛或新段全reach。输入ZIP e4166adc、summary90de27a锁定，无旧入口积分。

- 新完整Codazzi图见[e3e64证明](../results/R938-a-complete-clamped-scalar-Codazzi-chart-for-the-two-true-rims-of-the-mixed-bridge.md)：新桥可同时使用所有固定端迹偶频和均值，需实际强Gauss解及单盘全rim位置/框匹配。原W=.9模板严格排除，不能发旧a91或仅σ后继；选新g之后固定同g做精化。

- **负转平的真实几何已补齐：** [55b412完整证明](../results/R938-a-true-noncircular-negative-shoulder-crosses-to-a-developed-flat-cone-with-its-normal-tube.md)给同一原.5肩后一次选新p的真K=0跨越、非零shear和平锥全XYZ及短法管。当前新闭桥设计优先消费归档.10实际入口；该证明是可用替代输入，不得只继续扩展条件性局部结论而回避完整Gauss/闭帽。

- **首次完整外域官返成功，未达等距：** [47016611888完整记录](../notes/2026-12-03-actual-complete-exterior-and-its-full-harmonic-leaf-return.md)：5376旧点保留、全22228投影，19969/38582外域及双真实rim，H/全部18614正则PL高度单圈、21整叶；H=.1请求log-Gram7.9577，仍大。真正接续def0网格到±.015形成全补域，或直接从3e53旧H取方差/adjoint；旧外H/投影0重做。新材料计算与negative-shoulder run仍在列，完成标准未过。

- **完整实域的两条无重复接续已main首发：** b4ca/923c/c9df在ARM读取3e53旧H，全部高度方差、一个物理adjoint、四个新±5e−5/±2.5e−5形；9baa/597e/74a在ARM恢复def0旧mesh，追加真实两肩到±.015，过完整link/方向后只解这个新Dirichlet域，再两个新±5e−5形。两者不重旧外H或投影。9baa新的肩查询用已成功5aae全site解，锁9fb实际恢复源/model身份。

- **新唯一完整极桥输入已首发：** [792f0真材与双轴建设性余量](../results/R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md)。A=.10/W=1.83/单位盘R=.10/h10/11/极高1.155，从900a18真实t100000两representation恢复；p按一组固定C⁴分段给出，完整π周期Codazzi势上求强Gauss和同一物理O/极高单盘。244103 solver、4d1d定向几何、24df配置、cd56 ARM工作流；末0迭代只加密，另存桥/盘两个rim，旧逐经线盘仅独立诊断。双轴曲线不是全g解，参考D/reach不借新形；若失败消费新态继续。

- **指定极盘已真正封出整个正端：** [885426完整证明](../results/R938-the-actual-small-spindle-closes-the-entire-positive-ramp-and-outer-flat-annulus.md)在新固定g、σ=.21上给真.16球盘+整.04正K过渡+全部长平环，全部Gauss–Codazzi、真实XYZ和二阶缝均成立；整紧片含边界reach>.36。现在可把尚待解的中桥从这个真实外rim起求，不再把正端当未知近似。244当前σ自由盒[.19,.23]须另证统一延拓；此结论不迁给未接中桥或全时族。

- **实际全盘参数盒的真实端与固定宽闭合已补齐：** 1b06b在同一正端文件末给σ∈[.19,.23]、H∈[1.14,1.17]全盒真实延至整平环，统一reach>.26（指定.21仍>.36）。[eebd5固定宽真实位置修缝](../results/R938-a-fixed-width-physical-two-jet-polar-join-and-an-integrated-Gauss-bound-for-the-whole-material-Gram.md)用同一盘的三阶以内真实径向迹在d=.45内闭C² map；完整Gauss–Codazzi缺陷的积分给角框/实际位置Gram界。消费244真实返回，若误差仍大则保该数据接新控制；C² map本身不充嵌入或共同精确g。

- **原外域真实伴随已官返：** [47019034281完整记录](../notes/2026-12-03-the-complete-exterior-variance-and-its-actual-shape-adjoint.md)全18614高度Ω6.336286，允许相位窗PL-Q-log必要下2.112095；全高方差6.713611、finite J6.713618。一次真实clamped伴随与两个中心差吻合至1.00e−8/−2.92e−10，两个正步实际下降且保存。只新外中环物理步，不把微降当全域同g解。真正9baa全补域返后直接喂2141b8联合形状，无旧H重解。

- **新极桥已实返，直接进入实际闭图和缩域：** [47019727451完整记录](../notes/2026-12-03-the-actual-compact-bridge-return-and-its-single-polar-rim.md)末σ=.19/H1.17、同field0fd96f5a，两个网的Gauss max166.36/9.35不作收敛。单盘自身Gram≤1.25e−11/极点0，真正rim仍开.22926/框.30407，桥实Gram尾77.3166。fd53/ea7a7/a56ac锁真实末三档恢复整个正端，再只求剩余中桥；aaf880/e45bb9/855e8/56da7锁实际两套位置作d=.45闭图及可收紧全Gram。真实XYZ下一修正须保t=0/B两端，同g修正有限下肩而非永锁2.62e−5旧误差。

- **真实材料三步后的直接续算已首发：** [66688官返](../notes/2026-12-03-three-finite-released-material-steps-from-the-actual-joint-plan.md)末trial10=aea9d433，I3=989.359、条件I5=21888.798、旧窗+.03185383；不因κD样<1或条件材比>.3充闭族。11fb7/3ef562/b291ba锁真实终态及独立lower/upper，只新伴随/双LP和最多5个接受步，真实已过窗口以后保持≤0；旧3步/初LP0重复。正G[69db实际失败](../notes/2026-12-03-the-positive-J9-return-fails-Codazzi-and-closed-position.md)单独保留，强LC/实际XYZ仍需新机制。

### 原长双肩的新实返及严格排除

[十二站实返](../notes/2026-12-03-negative-shoulder-crosses-the-old-slope-and-the-horizontal-curvature-margin-changes-sign.md)越过旧$p'=0.30$，说明该截止本身不是崩溃点。但[真实高轴与对反射点](../results/R938-the-preserved-long-shoulders-and-the-old-high-curvature-waist-cannot-be-thick-together.md)已使保留原双肩至$t=.83$的任意闭合体满足$D>3.2$、reach$\le.32$。这是该物理分支的完整厚度排除，不能继续延长它期待达标。新短入腰/改物理腰/别的实现仍开放。负水平曲率余量只是充分判据失效，不是此排除证明。

### 真实极端已给缩短中桥的全部边值

[fd53实返](../notes/2026-12-03-the-actual-small-polar-end-reaches-the-new-middle-ring.md)已在三个角/径分辨率得到同σ=.19/H=1.17的整个正端和flat外圈。新边界在$t=1.471508820159193$，真X变化4.23e−15；原桥在同标签上仍差约.187。旧二阶导对半网不稳定，不能据其所有数字推严格曲率。该固定物理盘的[C²唯一性](../results/R938-the-single-positioned-spindle-forces-the-full-rim-of-the-shortened-middle.md)已用二维弱椭圆唯一延拓和真实直母线证到新rim，不能另选任意rim绕过匹配。

93b22d首发只改[.10,1.47150882]；恢复900a18、0fd96f5a及95945586/988b9030；完整Codazzi lift锁两端三场，双侧独立位置发展匹配中圈。报告真位置Gram/六jet/曲率/法弦，不能把shape Gauss小单独当闭合。整补域联合源码3a2265另保存已求master的完整有限行与行动，等9baa真H/force，不重旧外域。

### 从实际闭图直接修完整XYZ；新物理腰已先过必要几何预算

[aaf/e45实际闭图](../notes/2026-12-03-the-fixed-width-closed-Hermite-spheres-and-their-directed-Gram-violation.md)两档均在真实材料点经Arb严格违反1e−6：细档周向残差−.1870185014732939±3.88e−17，finite definition ac9cd716。二jet相接只给闭C² map；样κ331731及极小rank不是厚嵌入。接82eb1c强XYZ以该实状态起步，在完整0<t<B释放笛卡尔场，真腰与单盘三径迹锁住，固定.45宽/同g；独立位置、相对Gram、矩阵导/伴随、曲率和末同系数区间核完整记录。

[f9c新真实腰筛选](../results/R938-the-constant-low-sector-selects-a-macro-waist-for-the-actual-compact-meridian.md)明确排R.32/b.16自然低扇的κ>4.31；选R=.299/b=.275，仅外腰变、全部内在p与σ.19/H1.17端不变。真平滑四标签使δmat>.899>3R，若整body厚则D≤2.99而宏幅必过。入口8个精确有理段都过v²+R²q²<b²，仍须真实角过渡/完整中片与全法弦，不能迁旧.10入腰数据。首发只对新合预算输入做5+6次XYZ更新后同场加密；旧.16不发算。

### 当前完整镜对称材料输入已被严格排除，转入真正新输入

[3e24cf的连续有向位移证明](../results/R938-the-true-compact-mirror-waist-cannot-reach-its-small-spindle-with-the-original-long-negative-turn.md)无需任何边界Cauchy唯一性：真腰后全0<t<.48有K<0，镜轴m=0迫n<0，reach约束使切角仍在[0,π]，于是x>.1+1.26、z≤.49。到规定小盘剩1.45弧长，在w=(−√3/2,0,.5)所需投影>1.413而三维有界曲率投影≤1.402。排除原R.32/b.30及新R.299/b.275的所有C²镜类，第一.10自由也不例外；不是只排某次数值拟合。

已首发47025970179/47026554237若返，保存真实场可作新输入初值，不能晋升此被排目标；不追加同输入厚闭合迭代。两轴旧SE2曲线没有服从此负K镜轴转向，不能当全metric可实现。极端真片、单盘唯一边界、宏位移引理独立保留。

新的设计须共同约束真实两轴的Gauss/方向/长度、所有正负弯时间和端位置/二阶迹。只缩初.38而让Cramer把时长塞回flat1不能算修复；也可一次选择更低极端位置，整fd53片刚性平移无需重算。先择一个真正过全部必要门的新p/位姿，随后固定它求全角解与收敛。

### 整补域的队列恢复

原47019050952/attempt1/job143955823958现已03:45:39 success；8cee9e x64 guard实际03:47:32读取终态后allow=false、0科学、未申请取消（art15683701189/899/ZIPa2b876b3）。原恢复设计使用相同9baa科学体、597e配置、完整输入SHA。新runner先准备并核验全部输入，再复查原run/job均未启动，仅对这一个run发普通取消。必须确认原attempt终态cancelled且科学步骤未开始才运行原新整域计算；原已运行/完成、取消失败、尝试号变化或元数据不明均拒绝重复科学，保存guard回执。此为同一次尚未开始计算的恢复，不把排队或取消请求当完成。

### 全周向度量可以先严格消掉，再求另外两项

[固定双轴和固定端领的隐式长度图](../results/R938-exact-circumferential-Gram-and-both-physical-mirror-axes-from-one-scalar-per-material-circle.md)已完整给出。每一纬线用弦图C=A+qd+Z及一个唯一正长度根λ，严格总长πp/2后按真弧长定义材料u，故Guu=p²逐点恒等；轴Y/Yu/Yuu以及两真径端二jet保留。需统一弦投影、短参考长度、非零Δ与Lλ余量，端领宽一次固定。构造不靠高频坏底或每t单独数表宣称C²。

剩两强场B=Yt·Yu/p、V²−1=|Ct⊥|²−1。完整relative Gram=[[V²−1+B²,B],[B,0]]，谱范数及det有明确式。后继须在真新clock/两轴数据上解这两个全域场，并对同一隐式根/导数和同一p做有向精化；纬线自嵌不代整面/全法管。所有角圈与端含物理标签，不以shape代位置。

### 2026-12-03：真实闭XYZ的镜轴区间失败与旧双侧桥的代码失败已回

82eb/47026554237实际末两层是同一map f377f7f3，112bit真镜标签直接排1e−6（tt −.82194875、uu −.55277748）；[完整回报](../notes/R938-the-direct-Cartesian-macro-waist-fit-fails-at-a-verified-physical-mirror-label.md)。93b22/47025970179在首次目标点云索引异常，0接受/0完整物理层；[回报及修复范围](../notes/2026-12-03-the-first-shortened-middle-stopped-before-its-first-update.md)。886fc仅修索引供新g，不重跑原p已严格排除的厚目标。

### 2026-12-03：真正新径向材料的两条物理轴与单一正时钟

[共同钟证明](../results/R938-one-common-positive-clock-for-two-physical-mirror-meridians-and-their-true-polar-traces.md)从真实Gauss轴推出六个线性位置/半径/时长矩，正密度有限精确修正及满秩局部稠密性；R=.31/b=.21保留条件宏下>.93。5c266/3070/3ff6仅一新输入，含真负扇域、两轴主曲率、所有采样有向经线/纬线必要门、统一H与真实极端新t；全flat g_t/tt从实际m_u恢复。100+70eval/第三层冻结；只消费fd53的95945586与988b9030，不重旧解。通过双轴必要门后仍须求全角两强场/完整嵌入与全时法管。

### 2026-12-03：剩余两项度量有完整局部几何式

[隐式长度图增量](../results/R938-exact-circumferential-Gram-and-both-physical-mirror-axes-from-one-scalar-per-material-circle.md)给B_q=aH/p、镜轴B=0；H=pCt⊥·k+p′、J=|Ct⊥|²−1。全域|H|≤h、|J|≤j即给|B|≤πh/2和完整Gram谱范数/秩界；需整条轴到点路径，采样非此证。e10dd局部两行Jac与transpose不含角不定积分，仍含λ/λ′两个全纬标量。真实曲率速度公式有双支与ℓ=0退化，主导导数幂零不保证稳定初值推进；全BVP须处理∫aH=0与每纬Δ缩放两种依赖。

### 2026-12-03：整个补域和五个新增材料步均为真实已收状态

[整个补域官返](../notes/2026-12-03-actual-whole-protected-complement-harmonic-field-and-shape-adjoint.md)保存mesh f9dc6dde/H d3c81df8/force44a7c97d；最坏叶跨度覆盖旧外域与新肩，Ω4.571018、J3.622561，两rim流不均。3a226+a73c/fb057/61c12首joint只消费该真实H/force，28依赖逐个核main、全U/C/master/对偶已保存接口，不重旧H或旧外域伴随。

[11fb五步官返](../notes/2026-12-03-five-real-material-steps-cross-the-conditional-fifth-projection-and-leave-a-positive-waist-window.md)末I3=500.55950、条件I5=−552.35933、W+.01184866；原13试不重。真实同iteration3的trial9/10条件第五异号，从保存节点与字段定位其辅助零叶并压真W/I3；第五仍条件量，不能当三阶已零、正式五阶族或宏闭面。

### 2026-12-03：首共同clock已回，低扇覆盖失证须换成真实全角出口

[实际回报](../notes/2026-12-03-the-first-common-clock-moves-the-old-obstruction-but-misses-the-true-entrance.md)：末控制5b23a29e，T=.3311158363/peak=.97288837；旧斜向余+.1066，但端差.0187956、曲率限负余与低扇覆盖−.195585仍未过。首次完整负Cauchy计算只消费该新T/peak、保存实际全环和逐段prefix；不得将自然圆扇公式失证的轴当合格边界或仅加原拟合预算。正片959455/988b保持原物理输入，随后依据真实全环重配中段。
