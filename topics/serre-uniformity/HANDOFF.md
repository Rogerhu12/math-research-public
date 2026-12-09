# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-split_p_global_division-74e836fb79cd.md](HANDOFF-archive-2026-12-08-before-split_p_global_division-74e836fb79cd.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：split_p_global_division

**R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles**（已证明）：[完整证明](results/R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles.md)。任原曲线/任K/任平方与立方类，实际p≡1(mod3)、原R=[p^t]G时有绝对有效阈值：每0≤j<i≤t各有不同真pole q_ij split M=Q(ζ3)，原G好约化的CM annihilator恰(π^iπ̄^j)；j>0还q≡1(mod p^a)、split真K。半place全深给12ĥG≥(N/p)log max(2p^a−1,√(N+1))−O(1/p)，故H及log denJ均≥(1/2−o(1))p^{2t}logp，完全不要求own p接触，包含p∤J(J−1728)。与3∤p+1时缺任何旋转角色的旧1/4上界冲突，故任缺角色/适用quarter分支原R必p-primitive；若R可p除则两个CM型全非平凡旋转角色皆出现。未迫一般R可除，不把full Kummer或普通p类商当矛盾。

根独立核固定B1缩放、各共轭μ6等距、小Bézout系数对所有π^b、2/3总费用log12及own p无pole、两个predecessor全深账、变twist惯性ε−1范数≤4排q|c、CM annihilator共轭区分真有理q、split place总权1/2及全N。全文读092161d分母定理和e0c28475稀疏norm，核任除数n=p^t的David误差一致o(n²)、缺角色1/4与下界1/2的同一原点比较；只在旧prime-saturation局地前件成立时回接Kummer。积分旧结果不重计，无原p扫描。

本次实际同步：run48167530304/job148320368824 actual git pull --rebase：公2026-12-09T13:07:46Z已读774abe1444bd20ed1e0f35884a378a14e0e75563，私2026-12-09T13:07:52Z已读a28191787c79b47c1e2db3edc8897e359f0e9202；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：own_p_second_cm_contact

**R2119-the-supersingular-residual-prime-and-the-elliptic-wieferich-alternative**（已证明）：[完整证明](results/R2119-the-supersingular-residual-prime-and-the-elliptic-wieferich-alternative.md)。四固定CM参考A_d，任非CM原E真E[p]≅A_d[p]、p惰时，若s=v_p(J−j_d)≥2则H+1≫_d(s−1)p²logp。关键[p]两formal series线性项同为pz，故s=2也能唯一匹配全部p挠；局地惯性满Cartan使该配对比原全局f落CM Cartan，从而一条G_k固定graph在全部p位支付，免旧O(p)共轭列表。真B_r=Z^p由此迫r≫p√((s−1)logp)；任r≤Cp窗口皆s≤1。同指标r=p,p≡5(mod6)于是v_pB_{p+1}=1，全部椭圆Wieferich/标量c=1支及R1387增长候选被有效排除，旧半截对数条件无条件成立；c∈F_p\{0,1}、h(z)=0、L≠0余支和任大r仍开放。

根全文复算s2严格Hensel误差、invariant differential给derivative深1、additivity与唯一性、I′index≤4中央化子、G_k固定graph全place权1。读directional母f7e919b8§§1–5，核逐点finite-flat jets含碰撞/Smith13、j=εp²及l≈√εp²的测试和logp吸附；读R1337原generator、R1366 TU.6、R1368 HU.1/HU.3、R1387首节及R1378 c0排除。既有普通q单处O(p)graph界不重计；不从非Wieferich条件或有限对数稀少性声称全局一致性，无原p扫描。

本次实际同步：run48167530304/job148320368824 actual git pull --rebase：公2026-12-09T13:07:46Z已读774abe1444bd20ed1e0f35884a378a14e0e75563，私2026-12-09T13:07:52Z已读a28191787c79b47c1e2db3edc8897e359f0e9202；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：two_cubic_trace_fourier

**2026-12-09-two-cubic-cuspidal-rows-as-fourier-transforms-of-elliptic-traces**（已证明）：[完整证明](notes/2026-12-09-two-cubic-cuspidal-rows-as-fourier-transforms-of-elliptic-traces.md)。结构恒等式，不计G1/G2新增排除：同一cubic cuspidal表示的两真实C角色1/δ，T₀(a)=p+Σ_z a_C(z)ζ_p^{az}，T₁(a)=p+Σ_z a_E(z)ζ_p^{az}。明确两椭圆族E_z:w²=D(X−1)²(X−4)+z²及C_z:v²=(z²−4D)Y³+9DY²−6DY+D，奇异z0均split nodal trace1。平面三次显式双有理、四个删除点、平方变量点数恒等式同时付N_z=p−1−a_C与W_z=−2−a_E。两j映射次数4/8，非泛型同源；原q≡±1modp处同频同prime ideal两值不同时零仍未证，不能从semisimple/正定性或单行norm冒推。无新增原p扫描。

根逐式复算线性方程的det=(1−Y)²(1−4Y)、v²−Y(−zY)²=Ddet，核所有z0节点及N0=p−2、A²4四个遗漏点、C_z常数η(D)=−1产生+1、两Frob Fourier常数p；独立核两j的不约分次数及dual-isogeny等次数理由。原p53单行反例只引用已登记，不新增扫描；该稿仅精确重写未付共同unit问题，并保留原Mordell/rank消费者前件。

本次实际同步：run48167530304/job148320368824 actual git pull --rebase：公2026-12-09T13:07:46Z已读774abe1444bd20ed1e0f35884a378a14e0e75563，私2026-12-09T13:07:52Z已读a28191787c79b47c1e2db3edc8897e359f0e9202；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
