# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-heegner_height.md](HANDOFF-archive-2026-12-08-before-heegner_height.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：heegner_height

**R2119-a-conductor-p-heegner-eigenspace-and-simultaneous-division-at-the-original-mordell-poles**（已证明）：[完整证明](results/R2119-a-conductor-p-heegner-eigenspace-and-simultaneous-division-at-the-original-mordell-poles.md)。四固定d=19,43,67,163、p=5(6)惰于k的真CM邻点，经原二挠标签的终层3-Kummer障碍独立得首个非零Heegner χ；Nekovář给每个primitive χ重数恰1及E₀/H的χ、χ⁻¹ Sha分量有限，实primitive维数φ(3^j)/2。若3∥p+1，原B_r=Z^p构成的非CM mark与同一CM mark S在同一三次域trace-zero秩1；存在共同3-unit整数0<|n|≪_d p(1+r/√logp)，所有q|Z、v|q的o_v q^{(v_qZ−t_v)_+}之lcm整除n。各真pole的S约化阶皆素于3、可任意3幂当地除；原三次域的p全歧给hhat(W)≥logp/12−O_d，故纯深度缺额总数无比例条件恒≤1。r≠p且q同时惰于k和Q√−3时缺额为0；r≡2(3)、r≠p且C_d p/√logp<r<c_d p√logp时全部q缺额为0。r=p仅双惰q可留一个缺额。参考结论无须假设EDS幂；没有排除一般r,p或控制全部参考返回深度。

root/global/height独立核同一trace-zero生成元必生成三次域；其p-local判别式指数2与Mahler给logp高度下界，n=o(pr)强制总缺额≤1。原q的split-k二次下界、r惰CM时full r²约化、r≠p双惰CRT和完整过渡带均核；无缺额不等于无分母，仍保全部原EDS余支。

本次实际同步：run48167530304/job147869536234 actual git pull --rebase：公2026-12-08T22:30:01Z已读bfdbe688f80a05e4e1b45ba7c634df0d12e78909，私2026-12-08T22:30:07Z已读10475b7ada1a8bccc6ca0abac67b756e0272d772；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：higher_class

**R2119-higher-residue-tests-for-all-primary-parts-of-the-original-cartan-class-group**（已证明）：[完整证明](results/R2119-higher-residue-tests-for-all-primary-parts-of-the-original-cartan-class-group.md)。任原Cartan域K的普通类给联合高次剩余测试：奇基本判别式的独立2^{l_i}类在p≡−1 mod2^e及真分歧平方条件下各通过比例2^{1−min(l_i−1,e−2)}；全部奇部在任有理abelian Frobenius细分上的共同通过比例恰∏ℓodd|Cl(K)[ℓ^{cℓ}]|⁻¹，cℓ=min(vℓexpCl,max(0,vℓ(p+1)−vℓ12))。所有主部分独立，任额外兼容abelian标签均保留。另对任先验B₀和ε，显式平方自由筛造无限奇K及单exact m阶类，使B₀每fiber内全体惰素的自适应测试总通过率恰φ(m)/m<ε，不须先选稀进程。只是原角色的可计算消费者和K构造；未构造异常E、未将小密度当绝对原p界。

root/Kummer全文独审24845字母稿，root重读R2118(4)；2部辅助自同构固定全cyclotomic、奇部首层导群抗任Q-abelian扩域、Nakayama满积和不同主部互素次度均核。两无穷基本判别式构造的平方筛误差、类exact order、所有惰素的φ(m)/m平均已付；无新增原p扫描，不覆盖class1四CM分支。

本次实际同步：run48167530304/job147869536234 actual git pull --rebase：公2026-12-08T22:30:01Z已读bfdbe688f80a05e4e1b45ba7c634df0d12e78909，私2026-12-08T22:30:07Z已读10475b7ada1a8bccc6ca0abac67b756e0272d772；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：heegner_chabauty

**R2119-effective-counts-residue-classes-and-local-depths-for-all-original-cm-exponents**（已证明）：[完整证明](results/R2119-effective-counts-residue-classes-and-local-depths-for-all-original-cm-exponents.md)。四个原CM序列d=19/43/67/163，对每个p>37惰于k=Q(√−d)均无同余限制地构造n>2|p+1：H/k在p全分歧而Md(H)tors=Md(k)tors=C2，排除全部邻点自由轨道只含阶≤2的角色；Nekovář给原CM非零χ分量逐个秩1，反射下降Tn/Q维φ(n)、秩φ(n)/2。两Weil乘子商曲线属g=1+n(p−1)²/(2gcd(n,2))；PSL2双传递增广表示给φ(n)个独立拉回微分，p-adic解析子群定理给实际参考日志的满F⁺张成维，5处自由群商保证好约化，即使5整除商群阶。令C=⌊(4/3)(2g−2+6+2g√5)⌋，实际[6p]有理j至多2C，R1336重建范围内正素指标r至多2C；每个精度b可算至多4C个模m5^b指标剩余类，个数不随b增大。每个拟议真q|Z、e=vqZ，原Tate共同相位与χ/χ⁻¹参考日志的非零行列式给6e≤max图表 min角色对 vq(det)，右端可计算、独立r，兼容r=p及任意Z素支撑。最差计数O(p³)，3∥p+1的n=3仍O(p²)。这不是指标最大值、分母最大素数或原p的绝对上界，G1/G2未完成。

最终稿53d1d8eb0e23d1fb01db0c7437f6a566d07105e9全文基础已由root/global/kummer核完，新增C2计算另由root逐项核；原文Fuchs–Pham Th2.2、Conrad Th3.2.7、Stoll局部计数已查。逐项核even n群中心/属公式、好5的自由商、两乘子、实际CM轨道角色非零、日志无代数关系及有限精度零盘判别；原EDS重建仍保留大r,p阈值，未把可算局部零盘当成可判定整数列表。

本次实际同步：run48167530304/job147869536234 actual git pull --rebase：公2026-12-08T22:30:01Z已读bfdbe688f80a05e4e1b45ba7c634df0d12e78909，私2026-12-08T22:30:07Z已读10475b7ada1a8bccc6ca0abac67b756e0272d772；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
