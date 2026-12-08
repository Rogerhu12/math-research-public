# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-poleown.md](HANDOFF-archive-2026-12-08-before-poleown.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：poleown

**R2119-the-original-pole-unit-at-its-own-cartan-coefficient**（已证明）：[完整证明](results/R2119-the-original-pole-unit-at-its-own-cartan-coefficient.md)。对任一原孤立(p,h)，若真实K_p=F_u=Q√(J(J−1728))，无整性/2、3约化限制，真极点的全分解群标量性使其主理想角色贡献为1；所有剩余项仅来自2、3普通纤维。全层J modp^h因此落固定有限整表；6整除分子时u^g=1，全部p≡1(12)绝对排。一般p≡1(12)经真超奇异二挠符号筛成27、1024、1600、(4±3√77)²、(5±3√14)²七值。所有非端点表值非CM，所以全体E变化的此匹配支、J modp非端点的系数素集合自然密度零；不把密度零写成有限，也不删除F_u≠K_p或端点余支。 两外区间的对应真实单位给J>1728、K_p=Q√−3(J−1728)、p≡1(3)仅余p≡7(12)且1728的2h接触或3456；J<0、K_p=Q√3J、p≡1(4)仅余p≡5(12)且0的2h接触或−5184。进一步对所有奇分子A，p≡1(12)强制B=|A−1728H|≡3(4)、K_p=Q√−B；故|A|奇平方时两外区间全部排，中间区间自动满足F_u=K_p，余五值密度零，无须预设商域。

根全文核对26313字及新增两实区间、奇平方分子应用，height全篇独审。根另枚举F₃的四个ordinary形式核其迹，直接读Sutherland两讲及Bilu–Luca–Masser §5 Table1，将不可读的表格来源换为该核实引文。真全分解群、ordinary split CM线、q=3 C4在E[2]的符号、2处ordinary惯性标量及自身p单位条件均保留；没有把固定非CM参考的超奇异素密度零写成有限。

本次实际同步：run47995037155/job147791200103 actual git pull --rebase：公2026-12-08T20:31:58Z已读609a3977ad712faa2950cb43ecf0a0676992a7f0，私2026-12-08T20:32:05Z已读605da05e773b1cbc0632d685e9a3922fbc8f4eca；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：torsiongap

**R2119-the-torsion-growth-gap-over-all-singular-moduli**（已证明）：[完整证明](results/R2119-the-torsion-growth-gap-over-all-singular-moduli.md)。固定全奇异模数域H上，任[L:H]≤d、任L上几何同源于非CM E/Q的目标C，挠点指数≪εd^{1+ε}、基数T(d)≪εd^{2+ε}，统一于源、目标及任意同源次数。真实own-p野惯性提取全adelic纯主标量，真小槽/满槽二重导群与任同源格Haar指数分别支付同一扩域次数。进一步严格二择：limsup logT(d)/logd等于1/2当且仅当Serre一致性成立，否则恰2；任统一T(d)≪d^{2−δ}就足闭合G1。实际p层生成元的域度仍≥∏p^{a−1}(p−1)/gcd(4,p−1)，故已证挠点上界不限制H上稳定循环核；未证明所需次二次改进。

根完整读24761字，height独立终审，Lombardo–Tronto Th3.16与proof和DLRNS Th4.1原文已直接核对。真实pure野惯性及Σ固定点提升、固定small残余商的有界损失、不同满槽perfect独立、Haar换格的下界而非错误整除均逐项核验；全量词为有限相对度[L:H]且目标可任几何同源。增长指数二择不选择其中一项。

本次实际同步：run47995037155/job147792653658 actual git pull --rebase：公2026-12-08T20:34:06Z已读13fc518a3e6f480f483cda722b85a3e1af2d2a7f，私2026-12-08T20:34:14Z已读c26edec6411fa70858f7bd7db6de347027cf1424；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：globalcubelit

**R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons**（已证明）：[完整证明](results/R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md)。按完整原量词合并已有输入：J为有理立方时，全部实际Cartan深度乘积P_all≪(2+D₂)^C，唯一额外余支缩为d=19,43,67,163四个固定CM域、同一A′上的全E[m]比较、6|N且E[6p]同模。N奇时一个真奇阶极点就给P_all≤D₂+1；N偶排d=7,8的有理二同源，d=11由Eisenstein范数排除。剩余两平方类给t=12−3x²、x⁴−12x²+48=3dy²。Rubin–Silverberg已证明四条参考的六层同模各有无限有理j，故六层本身不产生有限性；新增p层和原极点阶仍须消费。一般D₂可增长，一般非立方J的旧五域余支仍保留。 文献核验另明确Freitas–Mocanu v4的无条件Hasse失败定理要求(D/p)=+1；本支(D/p)=-1所需Th10.6反而假设Serre统一性，不能循环使用。

只更新已登记四CM比较的文献边界，未重记旧结论；原文Th10.3的split条件与Th10.6的Serre统一性假设均已核验。所有原量词与当前G1/G5新消费者保留。

本次实际同步：run47995037155/job147796305239 actual git pull --rebase：公2026-12-08T20:39:33Z已读1a24bca693f0961662d79c3510ff826ca2d0f80f，私2026-12-08T20:39:42Z已读6ff99db0c8b05d866cfd2df3d6e5d8855dd5097f；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：finitetorsion

**R2119-an-almost-linear-torsion-bound-in-rational-geometric-isogeny-classes**（已证明）：[完整证明](results/R2119-an-almost-linear-torsion-bound-in-rational-geometric-isogeny-classes.md)。对所有有限数域F及几何同源于任一有理椭圆曲线的C/F（含CM），统一有#C(F)_tors≪ε[F:Q]^{1+ε}，不限制同源次数。每个原异常p的纯惯性在任意目标格上重建好超奇异曲线；形式群exact-order p^a全部根的赋值总和恰v(p)，以真实局部次数支付p^{a+b}，再与其余全部SL₂槽相乘。非CM全族的最大挠点基数上增长指数严格二择为1/2或1，分别对应Serre一致性成立或失败；前者另有√(d loglog(3d))界。有限绝对次数的该改进没有控制全奇异模数域上的相对次数。

完整核对任意目标格的真实好超奇异商、exact-order全根赋值和、纯惯性乘积及SL₂投影指数；两独审一致。已核Bourdon–Genao v2、Bourdon 2026 Th4/12及Clark–Pollack Th1，rational-j已知范围不重复计入增量。上条文献日志20:48为时间手误，实际提交时间20:45:24 UTC。

本次实际同步：run47995037155/job147796305239 actual git pull --rebase：公2026-12-08T20:39:33Z已读1a24bca693f0961662d79c3510ff826ca2d0f80f，私2026-12-08T20:39:42Z已读6ff99db0c8b05d866cfd2df3d6e5d8855dd5097f；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

同步补记：run47995037155/job147800524846 的 public actual pull --rebase 步骤已成功，private 步骤仍在运行；其后于2026-12-08 20:51:34 UTC复核公库提交0bbf50694ffdd7d4b3b1c91be1bb51350dcafded的根/课题README，blob与已读版本一致。上列完整回执仍用最近公私均完成的一轮，后续补记本轮完整输出。
