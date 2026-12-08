# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前本页逐字归档[HANDOFF-archive-2026-12-08-before-selfpole.md](HANDOFF-archive-2026-12-08-before-selfpole.md)，全部旧证明/量词沿归档与[results](results.md)保留，不重计。

## 规则与同步

公根/题/私根README已全文读，已读blob依次b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次actual pull查三blob，有变只读差异立即执行；至少每小时actual git pull --rebase，UTC/head附回执。原生15:14:27 UTC复测仍不可用，按根规则8用GitHub小文本及既有actual-pull工作流继续。令牌只CLI/env，不入文件/输出；私QUEUE已进行中（本会话/2026-12-07），已核blob415dabd2f9c53f76698f8f5ac1f16e2264656b24。H<10KB、md<100KB、每轮log≤5非空行；每条完整证明及results/open/log/GAPS/H同推并immutable全文核同。非快进/UNKNOWN立即actual pull--rebase再fresh树重建，禁止force；run47995037155。

## 最新已核与恢复

见本次新增与此前逐字归档。GitHub 15:19:51触发core API限流，15:30:29单次探测恢复；twologs末链接已修至R2118并推22474b786977cafb123719fffe621a9f45e47cd2，immutable逐字核同。V8保留selfpole§4–5、splitnorm与完整层Hecke草稿，尚待root全文审核；代理仅建不可变blob，不改main。

## 当前推进与尚未覆盖

root串行formal及五表，代理HOLD main。继续实际高阶接触、普通CM接触与五域正定块的原表示消费者。[open](open.md)、[GAPS](GAPS.md)保留全部未付量词；fixed E/域/S有限不替代全体E/Q绝对原p界。原p有限扫描DONE；Lean cf335989 sorry及2509.18275v1 Lem6缺口不用。每条结论后继续下项，不以时长、环境或阶段结果停。


## 新完成：selfpole

**R2119-principal-ideles-at-their-own-shallow-poles-and-all-original-quotient-fields**（已证明）：[完整证明](results/R2119-principal-ideles-at-their-own-shallow-poles-and-all-original-quotient-fields.md)。任真商域k无需CM/类数1：norm1主元可在自己split浅pole r=1(P²)非unit，真实Tate symbol把该位换成唯一单位y，得同一primitive行Σp^{h−e}cL(v)=−(α^12−1)/(Pη)。单浅pole首项B为p^{h+j}次幂当且仅当π^12=1 modp^{h+j}，额外任多深pole无效。R1318二挠sign给全部候选k，射线/反范数Kummer交域兼容逐域标pole，构造任signed squarefree D、任有限P集的J=1728+D(a/(R^L b^{L²}))²，任多新deep poles而所有原ℓ>37满像。

核验：root逐字读23459母稿及R1318§1，独立核每处主idèle的Artin正反方向、P和P²真实有限平坦character、带p类数仍可用及全部候选域ray/Kummer交域；height/kummer全文复核，root核Lenstra–Stevenhagen原文题名及ray-class degree-one出处。


本次推前实际同步：run47995037155/job147567187510 actual git pull --rebase：公2026-12-08T15:18:05Z已读3a8449e5a3488f7fbfdfb552bc1e83d48038131d，私2026-12-08T15:18:14Z已读21d3cfd9bbcd01634e093cc1ff6a24fa71fb533e；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 新完成：splitnorm

**R2119-two-rational-power-classes-at-every-split-pole-of-the-original-curve**（已证明）：[完整证明](results/R2119-two-rational-power-classes-at-every-split-pole-of-the-original-curve.md)。原五域每一真split pole及完整P=p^h：Tate primitive line给J为P次幂，精确c4=Z²g′(x_i)²使Z/(η/g′_i)、固定Q₂/v_i同时为P次幂，且同一cusp满足旧反范数行。外2d正估值列阶M₊与全部反范数/固定单位Kummer独立；原nonpower给四域所有p>37、163有效阈值后M₊≥P。命名cusp条件比例≤1/(PM₊)，全部≤3/(PM₊)，并有旧反范数及纯cusp ratio均通过而真Tate行失败的有效prime测试。只对split真pole新增限制，条件密度不当原Y素因子分布。

核验：root逐字核19003全文；global/kummer分别全文独审。独立核Tate完整P、c4所有缩放、正负共轭估值Kummer分离、三cusp共用及§4先定classes后local lift的量词；未把条件密度当实际Y分布。


本次推前实际同步：run47995037155/job147567187510 actual git pull --rebase：公2026-12-08T15:18:05Z已读3a8449e5a3488f7fbfdfb552bc1e83d48038131d，私2026-12-08T15:18:14Z已读21d3cfd9bbcd01634e093cc1ff6a24fa71fb533e；根/题/私根三README原blob无变，root已核实际回执与空差异。


## selfpole 新增共享浅pole与单深pole消费者

[完整证明§4–5](results/R2119-principal-ideles-at-their-own-shallow-poles-and-all-original-quotient-fields.md)。新增§4共享浅pole向量筛：每p的候选k只占(P_p)^t向量中一个，精确通过比例∏(1−a_p/P_p^t)，保留任意旧pole阶及有限/实近似。新增§5用每p各域trace0元之和与w_p=(1+pz)/(1−pz)同时保高阶绝对norm1、使每域π_k^12≠1 modp²；只加一个任意指定深度2∏p^{e_p}(e_p≥2)真pole，其完整E[p^{e_p}]分解群已scalar，仍以真实doubled主idèle排全部候选k/原ℓ>37，原任意旧pole及有限局部symplectic torsion数据可保持。构造满像族不代全体原曲线。

源9af208902359596423e1ac63afa64ca0999ebfde完整44181，root/height/kummer全段读核；前三节逐字保留，仅扩充状态及新两节。Hecke full-power源e405c2b744bd094951c86d46d532296556450adc已root全文读，待primary height引用核毕；绝对uniformity尚未完成，继续原任务。


本次推前实际同步：run47995037155/job147567187510 actual git pull --rebase：公2026-12-08T15:18:05Z已读3a8449e5a3488f7fbfdfb552bc1e83d48038131d，私2026-12-08T15:18:14Z已读21d3cfd9bbcd01634e093cc1ff6a24fa71fb533e；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 新完成：hecke

**R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole**（已证明）：[完整证明](results/R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md)。原B的D_{p^h}⊂S且p∤D_{p^h}时，Dimitrov真实Artin R=T（乘性p位unit Kummer给integral crystalline lift）把全部M=∏p^h整除同一非零H_{q,S}(ε_q(q+1))，L_S=2^10 rad(S)²、q为S外真坏prime；含固定d及全N普通probe。固定S且全部p充分大后同一个有限表非CM F满足B[M]≅F[M]，每split真pole以scalar determinant平方得trace modM²、实际endomorphism conductor f|(π−π̄)/(M√−d)，对应joint ring-class整数；逐pole r≫_{S,ε}M²(log M)^{2−ε}。无需固定S的残层结论D_p(1+√r/p)≫_ε(log p)^{1−ε}，仍不覆盖全inert或无界support的绝对原p界。

核验：root逐字25376、global全稿、height§§2–4全文独审。root亲读Dimitrov§1.2/Def4.2–4.5/Th6.6、Sutherland§2.2、Pazuki1.1(1)/式50、Murty–Pasten7.1；Artinian BT与wild conductor、同一sign整M、scalar²及actual f|v/M均逐项核。


本次推前实际同步：run47995037155/job147567187510 actual git pull --rebase：公2026-12-08T15:18:05Z已读3a8449e5a3488f7fbfdfb552bc1e83d48038131d，私2026-12-08T15:18:14Z已读21d3cfd9bbcd01634e093cc1ff6a24fa71fb533e；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 新完成：wiles

**R2119-weight-two-selmer-deformations-and-squared-jacobian-orders-at-all-original-poles**（已证明）：[完整证明](results/R2119-weight-two-selmer-deformations-and-squared-jacobian-orders-at-all-original-poles.md)。去前条p∤D_{p^h}限制：原B在系数p乘性时真Tate矩阵属于Wiles weight2 Selmer，2处有限κ（order|8,cond|32）支付最小A/B/C并用2.17去全部辅助局部限制。L=2^20 rad(S)²的全Γ₁ Hecke给完整M整除非零∏_{ζ⁸=1}H_q(ζ(q+1))，任何S外真坏q（含d/实际probe）。每个原split/inert pole r均有M²|#J₁(2^20 rad(S\{r})²)(F_{r⁸})；系数flat全层改J₀/平方域。原Artin商使T²/(Frob^a−1)满到(O/P)²，按O-length再整体H¹精确整除，未把prime-power system强作单一零特征form。S仍可无界。

核验：root/global完整18338、height §§2–3全文。root原Wiles Se、A/B/C、(2.24)/(2.25)/Prop2.15、2.17及3.3核读；κ二进局部、普通系数p、整数DVR length及J全H¹各系统一次均支付。


推进状态：非flat系数层及全部真pole平方Jacobian消费者已付；代理继续有界指数共同F（包括固定p任高层）、binary S-part真实分母质量、无先验二挠的五域孤立p分支。三者未核完前不计已证明。原生15:39:38 UTC复测仍不可用，GitHub已恢复正常；实际pull规则回执随下次同步补。


本次推前实际同步：run47995037155/job147567187510 actual git pull --rebase：公2026-12-08T15:18:05Z已读3a8449e5a3488f7fbfdfb552bc1e83d48038131d，私2026-12-08T15:18:14Z已读21d3cfd9bbcd01634e093cc1ff6a24fa71fb533e；根/题/私根三README原blob无变，root已核实际回执与空差异。


2026-12-08T15:45:09Z已读公050c61a45ad305b8ac1d5c187335242ea154b0cb；15:45:25Z已读私d4d01541bda726306849087027f74ab98f7be0b2（job147587058335），三README无变。写入UNKNOWN后立即再次actual rebase，下一回执为此次重试。


本次推前实际同步：run47995037155/job147588046477 actual git pull --rebase：公2026-12-08T15:46:29Z已读743a7074212d1f675faa7ad0990d4c2048248a9a，私2026-12-08T15:46:36Z已读92ecfde2642e02adea55a4d4fd97444831111bef；根/题/私根三README原blob无变，root已核实际回执与空差异。
