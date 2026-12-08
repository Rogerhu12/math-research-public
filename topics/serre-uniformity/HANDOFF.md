# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-radicalclass.md](HANDOFF-archive-2026-12-08-before-radicalclass.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：radicalclass

**R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient**（已证明）：[完整证明](results/R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient.md)。对任意二次数域F、范数一u及仅由>37素数组成的n，原曲线全挠点域T中有n次根当且仅当F中已有；逐个原坐标的正规循环截面与χ_cycχ_F作用排除新根。原极点情形按每个真实p处的局部单位深度t_p定义R，精确求出T上全有限处分裂的最大根商R/m，并在每个有限L⊂T（含Fμ_R）得到Cl(L)同时满射Cl(F)_{>37}与C_{R/m}。该根商还下沉成实数域F(μ_R)^+的普通未分歧循环商；同一负极点的Frobenius为432^{−(q^f−1)/R}，共同主理想关系必须同时保留。普通类群商并未被设为零，仍不能推出绝对素数界。

根已全文核对22374字正文，height独立全文复核通过。已检查跨全部原素数坐标的正规循环截面、原p处局部根的排除、log单位深度和Dickson迹判据、有限底域处的普通未分歧性、全挠点域与类域的交、复共轭中心性和同一原极点Frobenius。GitHub首次更新服务错误后已实际pull --rebase并核三份README无变；无条件消失的实类群特征空间仍未证明。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：forcedpole

**R2119-a-compulsory-noncubic-two-at-an-original-eisenstein-pole**（已证明）：[完整证明](results/R2119-a-compulsory-noncubic-two-at-an-original-eisenstein-pole.md)。在真实F_u=Q(√−3)、非整J=A/H、A为整数立方、v₂J≥6且v₃(J−1728)=4时，原范数一单位的非平凡三次单位部分与Eisenstein互反律强制存在真实q|H，使2非q模立方且3∤v_qH。无需指定分母素数。结合已付共同极点定理，全部真实p≡2(mod3)深度的乘积只能为1或单一一次p；该p必须整除A、满足p≡5(mod9)，且2p在每个原极点都是立方。包含任大互素X,Y的J=1728X⁶/(X⁶+3Y²)异奇偶族。此处只记录该原极点结论，尚不宣称一般E的绝对界。

根与kummer全文复核；逐项支付π≡1(mod3)的唯一主生成元、2与3处实际单位、所有极点共用μ₃值、全P保留和原p|A处的互反乘积。已把Cox位置纠正为§4A Theorem4.12并以Fernando §3核对约定。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：inertia3

**R2119-the-original-three-cycle-and-surjectivity-on-the-eisenstein-denominator-family**（已证明）：[完整证明](results/R2119-the-original-three-cycle-and-surjectivity-on-the-eisenstein-denominator-family.md)。完整排除子族：任非CM E/Q若U₃=V₄=1且v₃j=3、v₃(j−1728)=4，则所有p>37的原模p表示都满；不限制j的实符号、3处单位符号或分子是否立方。真实E[2]的Newton三循环使I₃=C₃或C₆，商域未分歧于3，V₄条件再把K限为Q(i)或Q(√−2)。前者由已付Gaussian三次差消去排除；后者对11、17、19的真实好约化迹完整取Hasse范围，整数积gcd=2¹⁵·3⁶·5⁸·19·23，无p>37。故J=1728X⁶/(X⁶+3Y²)的整个非CM族已全部满射，包含无界分子、分母及素支集。

根全文核验13387字及所用R21、R1332全文；kummer独立全文核验。根实跑全部BigInt Hasse整数因子，确认无零因子及gcd=4077734400000000。已支付p本身的匹配惯性支、2处pro-2局部单位、3处实际非平凡三次射线、三个固定素数处原曲线可去的标量惯性；未把固定扫描充当对p的有限验证。同步修正Fernando原文题名。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：archheight

**R2119-archimedean-height-at-the-original-split-poles-and-the-common-eisenstein-residue**（已证明）：[完整证明](results/R2119-archimedean-height-at-the-original-split-poles-and-the-common-eisenstein-residue.md)。把共同保留根的极点标签分离推进到所有实号：任嵌套admissible a|a′，变化标签的同一原极点总权重≥(logH+logR∞)/3−11a′=2h(u)/3−11a′。在收缩实嵌入保留Padé消失阶，实高度以正号出现；无变化标签时P_all·R∞^{2/a′}<e⁶⁶，有嵌套对时|A|≤2160H^{3+66/logP_all}。故超该高度区间的所有真实p≡1(mod3)整层必须全部进入P/m的类群或单位损失。若另有真实Eisenstein商域，变化标签仅能落在q≥P_M²/4；每个真实该域p还使p·3^{−a_M(p²−1)/3}在所有原极点都是立方，J为有理立方时就是p自身。仍没有删除实单位或类群阻碍。

根与kummer全文核对15311字正文；根另核R2101及共同Eisenstein角度§§1–2适用范围。确认两个实嵌入的成对范数、正负Z的唯一实立方根、全部有限处的分母、常数10与11、θ对所有原层共同和固定B₀的三挠切空间方向。整数2160留有余量，未以单个局部根替代F中的共同全局根。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
