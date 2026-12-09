# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-integral_complex_unit.md](HANDOFF-archive-2026-12-08-before-integral_complex_unit.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：integral_complex_unit

**R2119-bounded-fundamental-unit-exponents-for-integral-original-invariants**（已证明）：[完整证明](results/R2119-bounded-fundamental-unit-exponents-for-integral-original-invariants.md)。整原J、真实二除三次域F为signature(1,1)，且规范T真ordinary unit（含2唯一place或v₂J>8）时，T=±ε^n的指数|n|有有效绝对界，故H≪R_F。以λ⁶=(ε₂/ε₃)^(2n)和两个复对数直接控制log n，再用3h(T)=|n|R_F=H+O1消R，去掉此前logR_F。原period全实际层N/d_T≪R_F+logd_T中，d_T≤N^(log2/log41)使后项可吸，得N/d_T≪R_F、h_FN/d_T≪√Δlog²Δ、Δ≫(N/d_T)²/log⁴N；单素幂或有界真实商域次数遂将log⁶改为log⁴。一般dyadic S-unit、totally real及非整分支未擅自套用，regulator任大仍保留。

核普通unit rank1、真实fundamental unit的h=R/3、Norm T负号及cusp换标；γ根单位/λ⁶=1独立回有限J，非退化BW仅两log且|k|≤|n|+1。R1838全文原d_T与degree bound核对；先用N/d_T≥N^(1−η)吸period的logd_T，再乘h_F用已刊class-regulator估计。新结论只加强明确整J普通complex cubic支，不重计R1837已经排清的pure-cubic R=p积分分支，不据有限指数宣称全局完成。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：pure_cubic_dyadic

**R2119-a-dyadic-unit-test-in-the-true-pure-cubic-two-division-field**（已证明）：[完整证明](results/R2119-a-dyadic-unit-test-in-the-true-pure-cubic-two-division-field.md)。原二除三次域恰Q∛p（同一异常系数p，K不预定）时，规范w=−1/T=(1+sθ)³/(1+ps³)，J=6912ps³/(1+ps³)²；真实own contact先付k≥a，故w在p处真p^a幂，浅层余类筛不计新。两dyadic位给唯一ν=0或1..4，(w)=c₂^ν b^(p^a)。用已刊h(Q∛p)<p，定义仅依p的norm1 ε、(κ)=c₂^h及U=logε,V=logκ，所有ν>0必须V∈ZpU+p^aΛ；精确两坐标式可一并排四相位。ν0时设δ=content(U)，原w及同一λ、1−λ皆全局p^max(a−δ,0)幂；δ≥1则已有指定F(μp)中ε-root普通未歧且p处全裂C_p扩张。原非整任大pole允许；不假定δ0、不把Fermat点当无解，旧R1287五固定F/p1mod3及已有积分排除不重复计。

全文核canonical trace/norm参数式与正实mark唯一性、2处(1,2)分解和ν≤4、own sharp contact后才取p-adic log；范数一log格确为Zpθ+Zpθ²且e3<p−1，class principalization同实际pole，ν单位及δ坐标付足。Hirakawa–Shimizu Lem3.4/footnote7原PDF已亲读并归旧，另由ζ功能方程和Eisenstein ideal count重建h≤(.75+o1)p不靠新原p扫描；AAC coefficient conjecture及可换aux normprime方法未偷用。Kummer extension在p实分裂、其余由单位+Hensel未歧，global nondivisibility经prime-to-p norm保持。09:33UTC原生环境重试仍不可用，继续规则8小文本方式。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：h1_three_point_boundary

**2026-12-09-direct-j-hypergeometric-replacements-and-the-original-dihedral-line**（已证明）：[完整证明](notes/2026-12-09-direct-j-hypergeometric-replacements-and-the-original-dihedral-line.md)。直接原t=1728/J的normalized hypergeometric替代已完整定界：lower全1、不可约且M∞³/M1²皆scalar时，Levelt循环矩阵minpoly迫rank≤3；rank3唯一α={1/6,1/2,5/6}，整套ODE为原椭圆系统Sym²的quadratic twist。原nonsplit-normalizer E[p]的Sym²有实际det·ε_K一维线，任何arith character twist/稳定格约化皆不能给绝对不可约rank3。Jaswal(1/9,4/9,7/9)在1为order3反射，直接J替换不能消一般even1728接触。只登记有完整证明的路线范围，不用新预印本主定理，不新增原p排除；变参数/新增奇点/额外分歧路线仍可研究。 新附段去掉hypergeometric假设：任三点几何不可约H¹对象若0/1728处三次/二次monodromy为scalar、cusp单scalar semisimple且N²0，则三个centralizer下界之和≥4n²/3，而自足Scott/End线代≤n²+2，迫n≤2；rank2的projective triple直接矩阵唯一，几何上只是原universal E乘finite scalar character。有限性仅几何且用quasi-unipotence，算术常数角色/重数不偷除；多cusp特征值、额外branch、改base和高weight仍保留。不新增原p排除。

自足线代核im(P−1)三项映射f及coboundary d，fd=0、两rank皆n²−1给Scott；Jordan centralizer逐对block min公式及rank2 bc=1/4矩阵均付。SGA7 IX§3法文3.5、3.5.2/式3.5.3、3.6和GHK §4.3 Euler式已亲读。原J模型逐c4/Δ核j，rank2有限扭只对几何π₁；未把原残余dihedral提升Tate或把算术multiplicity说成几何rank。更新原路线边界同页及原位置索引，不增加原消费者数。

本次实际同步：run48167530304/job148170496126 actual git pull --rebase：公2026-12-09T08:56:48Z已读c5ddbc23b86936d553d721bb1374d4c35059f491，私2026-12-09T09:03:10Z已读fc77c13c0874cb3e6c249a9bc401557b374f053e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
