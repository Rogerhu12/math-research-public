# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-hypergeometric_boundary.md](HANDOFF-archive-2026-12-08-before-hypergeometric_boundary.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：hypergeometric_boundary

**2026-12-09-direct-j-hypergeometric-replacements-and-the-original-dihedral-line**（已证明）：[完整证明](notes/2026-12-09-direct-j-hypergeometric-replacements-and-the-original-dihedral-line.md)。直接原t=1728/J的normalized hypergeometric替代已完整定界：lower全1、不可约且M∞³/M1²皆scalar时，Levelt循环矩阵minpoly迫rank≤3；rank3唯一α={1/6,1/2,5/6}，整套ODE为原椭圆系统Sym²的quadratic twist。原nonsplit-normalizer E[p]的Sym²有实际det·ε_K一维线，任何arith character twist/稳定格约化皆不能给绝对不可约rank3。Jaswal(1/9,4/9,7/9)在1为order3反射，直接J替换不能消一般even1728接触。只登记有完整证明的路线范围，不用新预印本主定理，不新增原p排除；变参数/新增奇点/额外分歧路线仍可研究。

已读BH1989 pp329–332的局部反射和Levelt唯一性，文中重给循环基线代；ODE对称平方恒等式与modp实际det·ε_K线逐项证明。原p残余dihedral不误升Tate module；算术Schur twist和稳定格半单化分别处理。Hoffman–Li–Long–Tu只复用几何comparison；Jaswal主定理未用。前次ref写入被并发拒绝后已立即完成公私actual pull --rebase并核三README无变、QUEUE仍进行中；09:01UTC原生环境重试仍不可用，按规则8继续。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：odd_pole_group

**R2119-every-rational-point-at-the-odd-original-poles-of-a-rank-one-mordell-twist**（已证明）：[完整证明](results/R2119-every-rational-point-at-the-odd-original-poles-of-a-rank-one-mordell-twist.md)。任原K=M四width6 cubeclass行与实际C:y²=x³+d³b² rank≤1，若有任一odd truepole，则全部C(Q)无扭且R=nG、(n,6)=1；原R有理半点的切线quartic正是原E的三等分线，Lemos排其有理根。每q oddpole的ramified quadratic使全Q点约化2tors，而R为formal、n奇，遂所有非零Q的U皆q非整，所有p>37有效。大p且|n|<p时同G在各q精确−vqU=−vqJ/3，任mG再加2vq m；与own-p最小深度同一G同时达成。odd-pole mass W给n²(W−O1)≤H+O1，一pole已有|n|≤(1/√12+o1)√p，W≥(1/25+ε)H即R=±G真生成全部Q群。负偶d的h3-free p8分支B(d)奇非空，任独立q-integral U点即排首层且容许p|r；不假定该比较点自有，不虚构异常曲线。 再去Sodd非空前件：C(Q)/2C(Q)由原R非零类生成，任何独立给定非2倍Q都在每q≥5|d与R同约化，故q为odd pole当且仅当vqU_Q<0；一个q处U整已自动证Q非2倍。全q-integral U点遂使Sodd空，和B(d)非空矛盾，不需p-unit。

全文核同一Q上rational sixth-power同构、原半点斜率quartic与原E三线、Lemos已刊Th1.1；q处分歧反号与formal log阈值2/(q−1)使tors注入2tors且实际p指数排之，n奇直接令G formal，无预乘2损失。绝对固定A1 Weil/canonical高度权重逐项付，W/3及H/3常数匹配。无Sodd版保odd tors对mod2无贡献，未知parity点的非零2约化自动证非double；只使用实际d/指定Q群，未假定所需比较点必存在。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：marked_pole_ideal

**R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound**（已证明）：[完整证明](results/R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md)。对原全部实际层积N与任变不可约二除三次域F，规范T满足Norm T=−1、J=256(T+1)³/T²、3h(T)=H+O1；在2外(T)=a^N且a只由实际pole给定，m=ord[a]|gcd(N,h_S)。加入a^m生成元的真实对数格以covol R_S logD/(N/m)重选基，得arch及任固定target接近≤C H(mR_S/N)logN，无额外logΔ或logH损失。任何正比例接近强N≪h_FR_F logN，故非整原Δ_F≫N²/log⁶N，涵盖全部混合已达层；整J给Δ_F≫εN^(2−ε)，单素幂保log⁶。S₃情形a的三共轭在真实S-class群内生成标准(Z/m)²且范数至二次子域为零，m²|h_L。有限处Σ只依target不含变动Δ；选T cubic最小残数度把1728及所有非零有理2-isogeny target的q代价一律降为q，mR_S≤N^(τ+o1)时其shifted numerator几乎全部高度在q>N^((1−τ)/2−ε)；一般target保最小f=1/3窗口，c0可选原F的degree-one位。允许class或regulator大、全部高度落大素窗的余支继续保留，不把判别式增长当绝对排除。

逐项核Norm负号、dyadic两可去S条件、奇N于半pole阶仍整除、每q signed norm零与绝对质量2d_q；格基的指数分情形消去logH，单位rank≤5加pole一维且所有常数bounded-degree。BW/Yu用已亲读原版，有限Σ不用Δ；固定坏素以bounded-degree单位化付费，根单位退化回固定J及R1838。1728选T=−1/4简单根而非二重根2，故不需目标1728在固定F有Q成员，且不误把一般2-isogeny target说成全L分裂。S₃标准模的mod-p不可约及norm/extension次数2分别证明，m²是实际ordinary h_L整除。积分混合d_T损失保留；旧R1325等特定K分支较强界不撤回。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
