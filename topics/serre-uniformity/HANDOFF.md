# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-coleman.md](HANDOFF-archive-2026-12-08-before-coleman.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：coleman

**R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question**（已证明）：[完整证明](results/R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md)。完整全量词等价：Serre绝对一致性⇔所有非CM E/Q、二次χ及Q同源于E×E^χ的单个B/Q，其几何主极化模自同构类数统一有界⇔仅G_Q固定的这些类数统一有界。任单个原异常p给一真实有理B并至少(p−1)/4个不等价G_Q固定类，代表都在同一原Cartan二次域；未把不变类误写成Q上主极化。反向由Arai固定ℓ及假设uniform给M²M₂的整代数、统一degree≤M⁸的格饱和与二元正定整形约化，控制整个二次K上的E²同源类。归约不依赖Bombieri–Lang，原计数绝对上界仍完全开放；此不是完成标准的证明。 新附录给固定底域k₀=Q(i)上的等价计数：以真实D的四次Kummer角色及R(x,y)=(−y,x)扭E²，所有norm−1图商及其主极化都真定义于k₀，给同一指定源X(E,D)的同源类中≥(p−1)/4条几何不同属2曲线。它们的field of moduli是Q却均无实模型；共同精确下降障碍为(D,−1)，由Q(i)统一消去。反向仅将整格证明扩到次数≤8。这个固定同源类的统一计数上界仍开放。 同条新增精确整端同态环：对Q同源于E×E^χ、χ非平凡的B，End_Q(B)=O_c={(a,b)∈Z²:a≡b(mod c)}，判别式c²。固定原E,χ时c的>37部分恰遍历P_χ(E)的全部除数，每个除数由同一原模的CRT图商实现；反向从内在两椭圆因子的交与真整数格恢复全Cartan深度。因此这些整环的一致有界等价于原一致性，现有固定曲线族的Coleman定理不提供该变次数上界。

根全文核对新增6521字并确认前8304字逐字保留；height全文独审通过。核验primitive有理同源的p素性、D[p∞]的Nakayama满模、迹零intertwiner的非裂整数代数及同一χ、CRT逆向和2M²e₁整性。已查Orr–Skorobogatov–Zarhin Theorem3.4、A.2/A.3的固定族量词及Frengley既有全层二次扭同模接口；本条未假定Coleman猜想成立。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：globalcube

**R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons**（已证明）：[完整证明](results/R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md)。按完整原量词合并已有输入：J为有理立方时，全部实际Cartan深度乘积P_all≪(2+D₂)^C，唯一额外余支缩为d=19,43,67,163四个固定CM域、同一A′上的全E[m]比较、6|N且E[6p]同模。N奇时一个真奇阶极点就给P_all≤D₂+1；N偶排d=7,8的有理二同源，d=11由Eisenstein范数排除。剩余两平方类给t=12−3x²、x⁴−12x²+48=3dy²。Rubin–Silverberg已证明四条参考的六层同模各有无限有理j，故六层本身不产生有限性；新增p层和原极点阶仍须消费。一般D₂可增长，一般非立方J的旧五域余支仍保留。

根全文核对最终7630字整合稿，height独审原归约通过；根逐项核N奇的同一极点共用符号、N偶真E[2]比较与四个CM校准，并直接读Rubin–Silverberg Theorems3.1/4.1(a)及Studnia Conjecture2/TheoremsA、B的原文范围。依赖已有结论均明确复用，未把固定p有限性或六层同模当绝对界。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：singularfield

**R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli**（已证明）：[完整证明](results/R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli.md)。在唯一固定域H=Q(所有奇异模数)中，非CM原E的n次循环同源邻点（n只含>37素数）恰在n|P(E)时全部出现，否则一个也无；出现时数为ψ(n)，其中恰2^{ω(n)}个实邻点且都在固定H₀=Q(j(i√d):d>0整数)。全Hecke轨基数为统一有界小素因子乘∏(1+(p+1)(p^h−1)/(p−1))，其统一有界等价于Serre一致性。全层正规化子由H的metabelian性、三条真实线与迹单位恢复，未只读残余层。再给确定测试域Q(j(i p^a√|D_k|))：Φ_{p^a}(J,Y)有度≤gcd(12,p+1)/2因子当且仅当原层a≤h_p且k=K_p；所需环类导子的p指数恰a。仅取最大阶或固定导子支集S的CM域时，整个Hecke轨数已无条件对全部E一致有界，说明未控制的导子必须包括变化原p。

根全文核对21953+8857字两源，global逐字独核通过。已核正负二部分transfer、非CM循环核到j的一一对应、H₀仅指当前实嵌入、全层迹单位中央化、CRT计数、Arai两次交换子及小素全部层；确定导子篇核真Lubin–Tate全wild、惯性d_p与wrong-k非交换dihedral商。根直接核Sutherland21.1、Neukirch包含–Ver图、Furio–Lombardo1.5；Arai1.2原文已读。无全H轨的一致上界假设。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
