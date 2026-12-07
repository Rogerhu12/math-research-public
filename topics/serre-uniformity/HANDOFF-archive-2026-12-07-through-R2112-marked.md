# Serre 一致性交接

## 会话、授权与完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成：须全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务。** 根18条及题README全文已读；root独写正式结果和五元，global/height/kummer写各自notes并互核。私QUEUE在13:53实私HEADb1bb88dbbbbd3fcaa1faae930746c8f9bc3db70a回读仍本会话/2026-12-07进行中，blob199fb68c9d83f89dab8e521e6a2b4b21ee581c2c。

压缩前全文逐字见[至R2112交接档](HANDOFF-archive-2026-12-07-through-R2112-selmer.md)，内链此前各档；旧证明、量词、失败收据与未审路径全部保留，不能因压缩重复登记或删去未排输入。

## 实际pull、规则与环境

2026-12-07 13:56:43 UTC公库实际git pull --rebase成功HEADcce28cbdffeebb869ba457e30620bc4772718ef1；14:01:42私库成功HEAD8b2a25e90a2b67809fc3ecc0830d20b4ba859a1d。run47758374113/job146687311130完整setup至cleaning日志root亲读；私pull网络延迟约5分钟但最终fast-forward。实际git对象给公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714，三规则均未变。下一双库实pull≤14:56 UTC。

每次实际pull后比根/题README，有变只读diff立即执行，至少每小时。CAS/non-ff/409/UNKNOWN即刻实pull，读全日志/规则后fresh主线重建，不force或重放旧失败树。令牌只CLI/env、不入文件/输出/提交。根LOG不动，md<100KB、H<10KB、open尽量<30KB。原p探针DONE含983/run47187329247，不扩扫重跑；固定证明证书可。

R2112首次CAS13:52:55 UNKNOWN，失败2f39a0d17b1972f40878951e926b1bf01d8d7022；同调用即刻实际双pull，13:53:10/18成功job146685012618全日志核。fresh H仍旧R2111§4、证明未动后fresh树重建成功。height三核单稿13:56再409，根13:56:29立即rerun本次实际双pull，私网络延迟约5分钟终成功。终端间歇502/离线，但推导/API/待交完整稿持续；不可把timeout当完成pull。恢复目录/workspace/scratch/b147cc10ef34/serre-recovery-20261207，磁盘近满，不删他题。

## 最新正式结论

- **R2112应用补充：原两点保留的真有理三挠标记**：[同一R2112 §5](results/R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md)。同一C的全层CM对照平方类仅1/−3，经Q上三同源取y²=x³+b²，保原两点与全部Selmer条件。2处tame三好模、p处固定基惯性选向全付；7·13·37|S，13/37新增相交迹全消。任预设p0十一模十二，两任大真惰极点皆3mod4、过原Tate同余且χ12正的原全族由13迹−5排全部p37；可使p本位两类零、接触幂筛不适用、D⁺>p0²。全部接触大且三标记约束相容的原输入仍留。

本次R2112§5完整源6ed6497c/blobe41ed75e根按SHA全文，2/p全惯性及固定三证书独核完成；原C未再二扭。R2108§6上次成功04612f290c5ac0f847eafc218082879d042702be/blob310d32e2270eb0ee72110687a567e0959bf01814逐字回读。

- **R2108应用补充：十一模十二的整裂接触**：[同一R2108 §6](results/R2108-square-c4-at-full-depth-and-fixed-supersingular-reductions.md)。原J=−432S²/(uv)²，D=u²+v²的1mod12整素幂部分D⁺必有本原M范数β，(β/β̄)³=χ12(uv) modpʰ；D⁺>1给3p²ʰ/4或p²ʰ/4下界，所有p11最高层另整除一个固定非零整数。D⁺1且χ12负合旧p5号排全部p37；两任大Gaussian素构造无界原族，能避两接触旧幂条件及任意有限小极点。不同p可异选向，矩阵近标量不损深度；一般D⁺任大、正号及其他原参数继续。


本次R2108§6完整并入a27335806c3e31dc07cf433898e835d1f57c7fe0/blob4a85470fb6b6e5970b1654e70569462ed525b8c7，root全文独核、kummer近标量独核。不同p的β取向不硬统一；全层累计由所有本原理想的非零整数乘积付。D⁺1负号闭支与无界族不等于全题完成。

- **R2112**：[两个原点与同一CM Selmer的极点质量界](results/R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md)。J=−432(u²−v²)²/(uv)²、uv素6，两个显示点的类在每个真实pʰ转入同一M扭Selmer；u,v>1时原点独立，准确p位/每极点阶全付。任原秩r有dim Selₚ≥r−t，纯根域Q(R¹/ᵖʰ)上保(Z/pʰ)ʳ。两指定类的阶m≳p²ʰ((G+W)/H)²≳p²ʰ/(1+t)²有效；若全零则t≳pʰ、log uv≳p²ʰlog(pʰ)且非裂/接触/最大极点质量≲H/pʰ。t≤1直接给有理Selmer非零；仍未把非零Selmer误作异常素排除。


R2112成功ada5e212252e15036e96bf4db2d91fb5900d2087/blob503b73238761102c5d5d25a2be66508da4c6783a逐字回读。完整源80148b31/blobdc787c85、6455e790/blobd0bdd40a根全文，Petsche Th2、Vasiu–Zink Cor1/2低e、Baker–Petsche Prop4主页根读。真局部阶、r−t、纯根域仿射群论注入和后选Tate分量区间均付。Sha/有理点贡献未分，不以非零CM Selmer排原异常。

R2111主体成功7834b062309192d2713a5348bd3de5de00730e01/blob31b0483f5a909859ddca3fb182f1dcc842191118；§4整n/全高度应用成功7ae79cfd4483d3e418dabbd52b4241834699acde/blob3be43946875f7f87f832b8e47dddadf45c39df90，后R2112提交只修三处行内数学定界。源60cad2ba/blob25e5f8a0、ff7fb6be/blob52436c56完整根核，Zhang A/Mao–Rallis1及R1928/R1947主文根读。真原F三/六零、整n content、高度或全型增秩二择均完整；任意原W因子的反向非零仍未给。

R2110成功34d4416edce8daa988cc62b5e47c4b675b7d1703/bloba102c9da226ff9dd894cd50e45aeda5ae944bfc0：同一正J六次/四次本原方程、固定d准确表阈与类数条件，变化d仍开。R2108§5前版062da68739d26821847040999a7216e480ba0bf3/blobb736033c5e49a2b8356fa3979a31c7d45434db27：χ12负排全部p5和真两惰极点指定p0全族。R1318§4负七、R2109密度/双极点、R2106§6四次、R2099有理高度及R2107/05/04/02/00/03完整源/证书/范围均在前档与正式页，不再重登记。

## 下一真实消费者与待根审源

1. height三核已正式并R2112§5，不再重复登记。负号理想/固定b四处单位类全文a6f0159e8d93592c9cfcd187a1820d858fef2264/blobd4f322d951c98e620e5b6ecb71a6949e58cadecc，notes/2026-12-07-the-negative-ideal-class-of-the-original-pure-cubic-field-and-its-least-prime.md，root已按commit核准确路径、待全文。原F=Q(∛(2uv/S))、L=F(√(1+γ²))处处未歧且2/3/uvS全裂，Minkowski负素与三标记给单p无log界；不同p可能匹配三个不同CM迹，不可误合成一条迹的整积。该稿待全文/root证书。

2. global两新层源71c3dbabc8c16c2030ce403d98a496f0f6580230/blobc82bfc015bb52924996a75602de6b4a2a5ccbe60，notes/2026-12-07-the-two-new-neighbor-packet-and-the-integral-real-quadratic-torus-test.md，root直接全文已读、数学初核。原真2-neighbors加dual μ2，2p² St₂的−11 period非零每型≳p^(1/5)/logp；真F必要中心零/双零，2裂k下同实环面mod3测试需要原本征单位。此不是已存在的单位。BSV两权一伴角已推d620b9cec7632985469f44d8d5c1257b27e0501b/blob9d4b14befe9c66fcb596618f369280d9a7c94208，notes/2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md；消息全文数学初核，Münster Ass1.3/ThB主页根读，Ast§9.1(193)已根读，全部假设/四refinement待核；γ=1+8p√d给变奇ξ，p²/2p²原g所需全gcd squarefree与四奇线不能略过。

3. kummer三下降/CM全BSD完整稿已推8f4ef917ce751d603f876ac90c2fb099d6979a1b/blobfd496608b1f3b8c7dbb6a88e5b00ad861aabde26，notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md，19580字符，root待全文/完整wild下降核。**单ℓ活跃支已由BVY Th8.1旧x^p±y^p=Cz³(C1/2)全排，不能登记BSD小ℓ窗为新覆盖。** 正在转两/多活跃素、真实A_b的3下降消费者。BF2206.09874v3 Cor2及‘所有Q-CM’说明root已直接读；BT Annals2026摘要已根读，Th1.1全文待读。

4. 八线bf0e41d7/blob5ace0aa、单因子666bdc8a/blobe648aa2、七母dacd92cb/blob9624d7ff原全路径及已读原页在档。root已读两八线全文/有限型/同尖/矩，S₄ BSV桥仍待主源完整；七type/原period接口待核。已否定桥继续封口：同奇偶有向交数恒零；跨导子mod3本原性升导可失；逐Hilbert共轭另选CM图非同一全局图。

## 未完成总量词

任大D、变化有向支撑、任分母、未适配二型与θp平/低低、孤立大异常素仍未全排。密度1、必要高度/支撑增长、非零Selmer、原秩/中心零阶下界均不等于绝对界。Jaswal2611.25183有附加条件、Hexagon2612.00570未独立复演，不能结束。持续open下一真实输入，每条根审完成立即证明及五元同步推。
