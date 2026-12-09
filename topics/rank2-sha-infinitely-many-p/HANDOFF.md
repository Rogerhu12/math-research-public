# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1506-069dd761a051.md](notes/2026-12-08-handoff-before-R1506-069dd761a051.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1506：原水平展开的全阶约化与同一二次首导的固定行列式

逐个单双步组合证明完整GH坐标在x=u^(p+1)/p上整，约化精确为L0=1−x、L1=1。原全角投影的正式反演给每个m≥1的p^(m−2)h_(m(p+1))整性及完整闭式，保留m+pm的全部Lucas/Kummer进位。m<p时归一系数为同一A、B的仿射列，B正是原Robert单位判据；因此固定特征零K_n=3h_(2n)²−4h_nh_(3n)在n=p+1处为单位恰当原二次首导为单位，更一般有精确3m⁴a_p^(8m)B²剩余。原全scaled函数的三阶极与B非零相同，尚未证明这些研究素数无穷。[完整证明](results/R1506-the-complete-horizontal-reduction-and-its-original-quadratic-residue.md)。

实际同步：2026-12-09 08:41:00 UTC，Actions run 48263130801 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **069dd761a051abdc3936de3917908edd5400b872**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 根会话全文核验与当前继续（2026-12-09 08:43 UTC）

R1505与R1506均经根、作者及两位其他协作分别全读并独立核算。根对不可变源反读，并将正式证明正文与源逐字比较，除相对链接搬移完全一致。R1505源56b35599660238a34089139a1d22c4964f02f85d / ccec765774262870d9139f397022abc8e5288854（14314B，SHA256 74b4006519e417966c4fee14aba88cf2c77b404ae898f366b58b5fa06d988827）；R1506源02e11c7718d46bc5962d0ba6de9e4c103bb54f48 / 60b22aa500dcfc9fe198e19171be07bff1d81636（8000B，SHA256 64cbcddce3562659f4c34a71e221838950218a47b8cc2dc3023de0d102fb0cb5）。

两项共用Actions run 48263130801 / job 148161738486；根已完整读日志。部分克隆后08:40:57 UTC实际pull到f1a190cacb1cd32ccab965f19c16b53216fe84c7，两README差异空；R1505于08:40:59正常push，正式提交069dd761a051abdc3936de3917908edd5400b872，blob948cfca42c58bc84a605386fb602cc160dfcead2。08:41:00再次实际pull到069dd761a051abdc3936de3917908edd5400b872，两README差异仍空；R1506于08:41:02正常push，正式提交17ca3e092064cedfe94e971ee3120f5fb9755d05，blob2e2e4eae568f655a2fd0981f9a33c41ed28a0fda。注册已自动逐字归档此前HANDOFF，链首见上。

根另全读原absolute-central与all-six两篇，不另换canonical quadratic的范围；实读Yang原文(2.12)–(2.19)、Cor2.14及Th2.15，确认真正原旧型平方输入的适用范围，并读BDP2012 Th3.1、Lemma3.29原证明。后者可用于固定辅助普通支上的非零，不能直接当作研究惯素位的单位。

当前继续：原全权平方与R1506的仿射系数强制比例正在核定固定实系数域与精确原标；一般的更深平方约束仍容许真实同源四阶消失，故必须用原导子90及primitive旧型。另在计算高层二次Robert迹的首个不被幂坐标抵消的位，并核读新发表的tame theta文章是否给出真正额外输入。未读完的外文与未冻结推导均未登记为已证。

08:25原生工作树恢复尝试在命令开始前environment unavailable，仍不计实际同步。08:25的GitHub单文件写入403已恢复，未提交源冻结后成功写回。open与GAPS已更新到R1504，分别为24379B与59628B。QUEUE最近核验仍为本会话进行中；下一次核验与原生恢复按既有节奏继续。

### R1507：固定有理导数数列与完整通常Selmer群的非中心临界值上界

对原曲线 $y^2=x^3+225$ 的全部648个原导子90标点，独立构造非中心临界值 $V_{p,j}$ 及整局部泛函，逐项保留平滑、原Euler因子与共轭CM作用。依据已出版Kataoka–Sano的basic-element定理核完所有假设，直接用真实全局自由复形与局部末行的余子式矩阵，证明 $2a+\log_p\#\Sha[p^a]\le v_p(V_{p,j})$（$p^{a-1}\mid j$），不预设Sha有限。固定整导子递推给 $J_m\in\mathbf Z[1/30]$；精确首值 $V_{p,1}=\delta J_p/(2u(p-1)!)$，故惯素数 $p>11$ 上 $v_p(J_p)\le3$ 蕴含整个通常 $\Sha[p^\infty]=0$。每个 $J_p$ 非零且被 $p^2$ 整除；仍须证明 $p^4\nmid J_p$ 在无穷多个研究素数成立。[完整证明](results/R1507-a-fixed-rational-derivative-sequence-bounding-the-whole-usual-selmer-group.md)。

实际同步：2026-12-09 09:17:41 UTC，Actions run 48269203623 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5e318802d4f51ab37125a4acc281b4721025b42e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 根会话 R1507 核验与继续（2026-12-09 09:20 UTC）

R1507源497890e5d870a95de9a74b3ed7212b8ae325621c / fb590899ebef454a238820dd47e33b323d29df69（28089B，SHA256 c3dcc33f5d8e1a9a2d6b4780fd302ecf258ce4d1b1b8b1a5aa7ecc7b4c844843）已经作者、根与另外两位协作各自全文审阅。根独立读出版Kataoka–Sano Hyp2.3、3.12–14、3.16及Th3.20、有限图(3.4.1)，并读Kataoka Osaka Prop3.3–4，核完真实全局二项复形、局部末行、余子式与Smith截断；未以新预印本的一般Fitting断言作黑箱。

Actions run48269203623 / job148182363451已成功；根已全读job。09:17:41 UTC部分克隆内实际pull到5e318802d4f51ab37125a4acc281b4721025b42e，两README差异空。根另按该不可变提交核验根README blob b9484a599d60e395cafa7258690df32bca330fc2、课题README blob b886e004cde6a04de19351954aca986d939db3bb，均未变。09:17:44正常push正式R1507至08efc881d98469759b8293e33262c8ac7e10f041，正式blob f4d44cd3db807eec637e0d37c0f95f9814cb417d。全部正式正文与冻结源逐字匹配，仅相对链接迁移。

继续三个具体入口：原 $J_p$ 在同一648点上的固定一元分式及第二个非中心值；原半整数权theta经精确整除后与 $A/E_4$ 校准在同权空间的比较；完整Hamilton旧表在其自身辅助素数处的原余数阶及跨研究素数的矩估计。后两项与尚未冻结的展开都仍是正在证明，未冒列为已证。原 $D^pZ$ 的手算符号已在审稿中校正为 $+a_p$（因 $D^{p-1}x=-a_p$）；此前口头负号没有进入R1507正文。QUEUE于08:52:08 UTC核验仍为本会话进行中。原生环境下一次恢复重试与09:17:41后的小时同步继续执行。
