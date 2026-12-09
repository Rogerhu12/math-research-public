# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-third_frey.md](HANDOFF-archive-2026-12-08-before-third_frey.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：third_frey

**R2119-the-simultaneous-level-384-and-768-comparisons-of-an-original-half**（已证明）：[完整证明](results/R2119-the-simultaneous-level-384-and-768-comparisons-of-an-original-half.md)。原Eisenstein每一实际half、全部p>37和P=p^h，在旧level768比较外另有真实F₃=[2w,−2a^{2P}]，w=4sa^P−3^{1−e}Y^{2P}，满足w²+2a^{2P}=3^{1+2e}X^{4P}。Bennett–Skinner case(ii)给exact conductor384rad(aX)、residual新层384；3处nonsplit锁a₃=−1，旧同一t的5/7/13 traces与3^{−e}同twist完全选定：e=0为E₀=[2,−2]（384.2.a.b），e=1为E₁=[−10,−2]（384.2.a.a）。每真q|a、X分别带指定切线符号的(q+1)，每真q|Y给a_q(E_e)≡(sa/q)a_q([8,−2]) modp；所有三端均非任意辅助素。固定E_*、[8,−2]、E₀、E₁各fullGL₂且joint commutator为SL₂⁴，q5/7平方迹直接排每对projective同构，因而新行不等于旧行。t在5/13同时受确定有号限制；允许所有实际差迹整数为零，未把SL₂独立或有限trace条件当绝对排除。

根全文9751字符68a3d036亲读；height与auxiliary分别全审。根直接读取Bennett–Skinner官方PDF pp26–31，核primitive、case(ii)无额外c mod4条件、2^α乘积另含2故2^7、Cor3.1与Lem3.2–3.3精确新层及权/neb。LMFDB八维newspace/3处Atkin–Lehner四正四负及a/b/c/d的3,5,7,13 qexp均亲读；JS仅在固定辅助3,5,7,13逐点计数复核old-t过滤、新twist与四固定曲线迹，不增原p扫描。独核w mod3、全部a/X/Y切线和同一全局twist、三种pole分裂条件、projective迹与Goursat到SL₂⁴；未在所有整数可能为零时错误取gcd绝对界。 04:20 core限流未写入期间继续核证，04:30恢复后依次提交，two_regulators已875532e全文件复读一致。

本次实际同步：run48167530304/job148028378829 actual git pull --rebase：公2026-12-09T03:45:04Z已读ac4bdf948c4a350d8867f16888cbd7254184244d，私2026-12-09T03:45:10Z已读4af966972055224b8e92d97f50ab60b58f6da370；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：integral_owncontact

**R2119-the-special-fibre-cm-discrepancy-at-all-original-good-cartan-depths**（已证明）：[完整证明](results/R2119-the-special-fibre-cm-discrepancy-at-all-original-good-cartan-depths.md)。补原δ=0,6的good/二次good整接触：m=v_rJ/3∈Z≥1（r2mod3）或m=v_r(J−1728)/2∈Z≥1（r3mod4），任真实已达r^a，无a≤m限制。通过a=m的唯一近邻匹配，再以全惯性同构、unramified Raynaud及CM单位提升延至a>m；primitive r^b精确距离为m−b+r/(r²−1)（b≤m）或r^{2m−1}/[r^{2(b−1)}(r²−1)]（b≥m）。特殊纤维真Cartan作用与指定几何CM作用首差恰T^{r^{2m−1}}，kernel恰Frob^{2m−1}，全r^{m−1}挠同而r^m首异，非Lie替代。三次情形同原X_r=Σ_{q∤6r,v_qJ>0,3∤v_qJ}v_qJlogq在每个已达子层c同时满足G_c(X_r/3+ε(c,m)logr)≤C_c，取全部1≤c≤a有限最小值，保外部三次支撑和own接触。c₀=min(a,m)给有效H≥(3/√2−η)r^{c₀−1}logr，精确有限min更强且不猜舍入后最佳层。其它系数因子尚欠几何CM与实际Cartan的相位识别，故仅本原r层；没有把全局normalizer界或H上界混入。

根全文20135字符45aa及新增完整3715字符§5亲读，作者同意根23760字符接续版本；补a=m直接Raynaud及特殊Lie措辞、primary引用后保存。独算两Hasse线性项、[r]误差唯一最小与m=1边界；低层WPT最近根距离和全群加法；高层利用e=1使非unit系数深≥1，原r^m点精确值强唯一首unit degree r^{2m−1}，再共轭λ−λ^r非零，kernel按整个finite-flat坐标代数付。原R2118全部层惯性已核；此次直接读Conrad Cor1.6/Lem4.1 primary，确认不限killed-r。§5同一实际inverse pair在每子层与所有真实q三次惯性一致、X_r不变、每层只一个minor、有限min不假独立；uniform高度误差对c₀=1另用H≥3mlogr。没有偷渡跨factor相位，δ0/6局部全Tate normalizer仍允许。

本次实际同步：run48167530304/job148028378829 actual git pull --rebase：公2026-12-09T03:45:04Z已读ac4bdf948c4a350d8867f16888cbd7254184244d，私2026-12-09T03:45:10Z已读4af966972055224b8e92d97f50ab60b58f6da370；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 在研与实际同步：2026-12-09 04:36 UTC

run48167530304/job148049242230 actual git pull --rebase：公2026-12-09T04:34:07Z已读8045a993977f630edab894bb8aecab6f65e7ead3，私2026-12-09T04:34:14Z已读82eda8850a7113f1db60e2edea881209a3d0edba；根/题/私根README blob核对无变。

已完成two_regulators（875532e）、third_frey（b57da97）与integral_owncontact（f134877），各不可变提交的全部文件复读一致。04:20 core限流后继续数学，04:30退避重试恢复，预备结论已逐条提交。

正在全文核global的实际平方对端11进双高度证书（e40a276，未正式登记）；根已独算11处同t过滤仅留四boundary盘，三rank1、bad2/3 cancellation、校准与coefficientwise整性继续审。height的未扭toric正P0应用因原(c4,c6)基点已覆盖而暂不登记，改核真正p*扭支的原order2消失及同实际pole/height消费者。完整主问题的任意squareclass、D/U与孤立大p仍未排，继续。

## 本次完成：square_a

**R2119-the-square-opposite-endpoint-of-an-original-half-is-impossible**（已证明）：[完整证明](results/R2119-the-square-opposite-endpoint-of-an-original-half-is-impossible.md)。完整排原Eisenstein负平方half的对端平方：每真p>37、每P=p^h、全部N，a均非平方。若a=A²，真有序数据给两固定quartic、三固定rank1曲线点Q₁,Q₂,Q₃，其精确分母为Y^P,Y^P,A^P。新384/旧768同t比较在11仅留(T,x)=(±1,±3^e)四盘。三点在坏2、3各与±boundary同成分，故全部division cancellation相等；Bernardi二次高度按任一非挠boundary校准，不需饱和生成元或ordinary假设。两个11进解析高度差的约化分别(8u²+10u,3u²+10u)及(4u²+7u,8u²+2u)，每组共同根仅0且首函数导数为unit；完整restricted-series系数界保证不是仅有限取值匹配。于是各真盘唯一boundary，强X=Y矛盾。正式证明含exact BigInt复算证书，根以有理群加法独核六校准。旧fixed-sf(a)仅Faltings有限的A₀=1支已全部排除；任意变化A₀>1仍继续，未声称两无标quartic全部Q点已分类。

根全文18087字符e40a276亲读，height与aux全文独审通过。根直接读取Stein–Wuthrich §4 p14的Bernardi σ/den定义、任good ordinary/SS下quadraticity，以及Naskręcki–Verzobio Th1.1、Def2.3、Rem2.4的全部bad component correction；补整数x平移仅加log²项的模型归一说明。独核三个2-isog descent rank1、E₁在2的minimality与其余∆、所有q分母精确、2/3斜率及e1 E2额外v3(T²−1)≥4。原JS在V8实际执行得到六(τ,H)=(5,1),(5,10),(2,4)/(4,9),(1,10),(1,1)，四二次系数全一致；另自写BigInt有理弦切群加法（不用division recurrence）重新计算六个mQ₀，曲线方程/分母平方/精确11赋值/τ,H全部相同。根固定11处全枚举两actual Frey过滤，aux独立低阶ψ导数手算四系数；σ积分分母loss≤2floor(log₁₁j)、C val≥−1、系数wise degree≤2与Hensel共根唯一全核，不借有限p扫描或数值根近似。

本次实际同步：run48167530304/job148049242230 actual git pull --rebase：公2026-12-09T04:34:07Z已读8045a993977f630edab894bb8aecab6f65e7ead3，私2026-12-09T04:34:14Z已读82eda8850a7113f1db60e2edea881209a3d0edba；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
