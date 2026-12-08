# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-cmcontacts.md](HANDOFF-archive-2026-12-08-before-cmcontacts.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：cmcontacts

**R2119-three-rational-cm-contacts-and-original-numerators-of-square-classes-five-and-ten**（已证明）：[完整证明](results/R2119-three-rational-cm-contacts-and-original-numerators-of-square-classes-five-and-ten.md)。原p≡1(12)且奇分子A时，真实2处ordinary迹迫2在K_p分裂，故B=|A−1728H|≡7(8)。进一步0<J<1728、A=5x²（任意奇偶）时全部p>37、p≡1(12)均满；A=10x²时3|A或p≡1(24)也全部排。用s=54000、−12288000、8000的三个真实CM接触单位，在同一原K_p和同一p^h上消费所有support；非零固定交叉行列式唯一可取p≡1(24)的大因子2161与3处ordinary −11惰性矛盾。A=10x²余支仅p≡13(24)、3∤A、按J mod3的两固定非CM有理值同余，跨全族仍为密度零而未证有限。

根全文核验最终16076源；独审通过。以BigInt有理数独立重算三CM余值、四交叉行列式及全部固定因子，2161的−11分裂与真实3处惰性冲突。原2处已排奇A的部分不重计为三CM增量；A10余支与任意A量词保留。

本次实际同步：run47995037155/job147800524846 actual git pull --rebase：公2026-12-08T20:45:46Z已读b0a9173551f3358b7df303105e16b15a58ba63d2，私2026-12-08T20:51:06Z已读b2222fd72fe4caf2d6e2eb45443c9ec6b2608f64；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：singlepoint

**R2119-the-order-of-a-single-torsion-point-throughout-rational-non-cm-geometric-isogeny-classes**（已证明）：[完整证明](results/R2119-the-order-of-a-single-torsion-point-throughout-rational-non-cm-geometric-isogeny-classes.md)。所有有限数域F上的非CM有理几何同源类目标，若tors=Z/n⊕Z/m、m|n、D=[F:Q]，则统一n³m≪εD^{2+ε}；单点阶≪D^{2/3+ε}，平方自由阶≪D^{1/2+ε}。同一真目标格距c的两个实际指数费用为p^{2a−c}与p^{a+b+c}，后者由扩线轨道和独立中心标量的嵌套指数相乘，非正规仅用≥。最大单点阶的上增长指数为1/2或2/3，分别对应G1成立或失败；失败下p²/度≤2p(p²−1)的既有Bourdon–Najman构造给精确下界，不重复记为新构造。Bourdon 2026仅有理目标j的较强1/2界已准确区分。

全文两次独审及根逐式核验：原点全部深度、tame排双斜率、纯标量、同一格距c的两条独立下界与嵌套指数均成立；p²下界明确归Bourdon–Najman §3 Th3.1，Bourdon 2026 Th4/12仅按真实范围使用。原生执行重试仍不可用，小文本与actual pull继续。

本次实际同步：run47995037155/job147805755073 actual git pull --rebase：公2026-12-08T20:53:29Z已读fab15f5c47250e987dcf4503a10be3da16f534a4，私2026-12-08T20:53:36Z已读9af14046b5ad4c8901deadd6dd78b870e29b5e6f；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：hcyclotomic

**R2119-the-cyclotomic-concentration-of-exceptional-torsion-over-all-singular-moduli**（已证明）：[完整证明](results/R2119-the-cyclotomic-concentration-of-exceptional-torsion-over-all-singular-moduli.md)。固定全奇异模数域H及任[L:H]=D，某真实异常p出现在任几何同源目标C(L)的挠点中必有µ_p⊂L；反向µ_p⊂L时存在原E的一二扭在L获得全p²，给定目标只断言必要条件。任多个异常槽的标量号须与同一Hom二号相等。若L中根单位阶的素支撑限于任固定S，则全部目标统一#tors≪_S√D且界锐，允许S上任意深度。一般近二次增长强制同一target的实际m_R满足[L:H(µ_mR)]=D^{o(1)}及full/small挠点部分D^{o(1)}；非阿贝尔相对degree≥D^δ时得到2−δ+ε界。孤立p的H(µ_p)仍是允许的真剩余，未闭G1。

全文根核验及双独审一致：Hom号特征多项式适用于任意目标格，反向只对存在的二扭；higher µ_mR使纯标量深度降至max(1,b)，已逐项扣回而未重复计费。actual pull公私均成功，全部README blob无变；执行环境再次502后从immutable源恢复小文本接续。

本次实际同步：run47995037155/job147808513550 actual git pull --rebase：公2026-12-08T20:57:39Z已读5ed91a312164b7a90a23b607f2643c128f60eb79，私2026-12-08T21:02:49Z已读99302cde5ef9ca869e6c9ffdc7afd4c9c7c89aaf；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：habelian

**R2119-the-abelian-part-of-all-singular-moduli-and-independent-exceptional-scalar-signs**（已证明）：[完整证明](results/R2119-the-abelian-part-of-all-singular-moduli-and-independent-exceptional-scalar-signs.md)。全奇异模数域H包含任一二次数域任一元素的平方根，且H∩Q^ab=B[4]、µ(H)=µ240；原E每个实际p>37有同一绝对Galois元素z_p在T_p上−I、所有别槽上1且固定M=H Q^ab。故对实际N、t=ω(N)，H(E[N])∩M=H(µ_N)、[H(E[N]):H]=2^t[H(µ_N):H]；任几何target获满N的最小H相对度为2^{t−1}[H(µ_N):H]。固定E在M上的p挠点对H/B/B[4]定义targets分别恰见实际p≠1(8)/p=1(4)/p=5(8)，多二次或M内奇次定义target及M定义同源全torsion绝对有界；同K来源的GH标量角色一致，p=1(4)还跨不同K一致。一般几何扭曲仍可实现单个任大实际p，未闭G1。

root/height逐字复审24539字source，root另独审全部新域/惯性/非正规定义域/精确次数；完整代数包含证明不用错误的未分裂嵌入问题。O/p^a单位的全群不假设循环，§5仅用循环2-Sylow且要求真实global character等式；异K普适性只用nonsplit系数代数。各有限层可扭实现不当作全G1完成。

本次实际同步：run47995037155/job147815481322 actual git pull --rebase：公2026-12-08T21:07:58Z已读e9cfc9f91b0a32760fd330f023a23eff0d20f7b1，私2026-12-08T21:08:07Z已读0e475321f58b99627c845a0b57c92a79b453a2e7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

本条发布前另核main da2872aeed484a18b72047a049a183b04714853d 的根/题README，blob均与上述已读版本相同。新一轮实际pull工作流已请求；尚无完成回执，不记为已pull。
