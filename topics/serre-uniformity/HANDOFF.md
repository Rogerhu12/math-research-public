# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-small_frobenius_same_rotation_radical-aba632616a44.md](HANDOFF-archive-2026-12-09-before-small_frobenius_same_rotation_radical-aba632616a44.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生2026-12-10 00:26恢复并逐条终端推送，00:34再次离线；当前按根规则8用小文本及现有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：small_frobenius_same_rotation_radical

**R2119-two-small-frobenius-tests-for-the-same-cubic-rotation-radical-at-its-coefficient-prime**（已证明）：[完整证明](results/R2119-two-small-frobenius-tests-for-the-same-cubic-rotation-radical-at-its-coefficient-prime.md)。原3∥p+1同一三次旋转实镜像radical，在v₂J=0或v₃J=0处的local cube与原Fp上的三固定多项式有根严格等价：2X³−6X+3，以及J mod3对应的3X³−9X+5/2。空估值支集且3∤h(F)时radical为唯一真实fundamental-unit线，2处化为F₄剩余1，3处取η=x+y√D的Pell系数得必须3|y且9|y恰等价对应Fp三次有根。原固定K,p和J mod3即可测试，不需任何分母。

两方向证明原Frobenius eigenvalue ratio在μ_{p+1}中为cube等价三次Fp根；核R20实际同J好二扭的a₂=−1、a₃=1/−2与非平方判别式。三处U³/U⁴由确切Artin–Schreier提升，Pell半整数赋值和Norm+1均另付；同一radical、同一原p，无任意辅助曲线替换。class数必要性已归属旧输入，不宣称每个候选都会失败。

本次实际同步：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：second_projective_character_ordinary_mirror

**R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth**（已证明）：[完整证明](results/R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md)。原整 J 的三/六型自身 p，第二项目角色 W₂ 的同一 F₂ 普通单位给下界 a₂,F=2−θ−4/(p+1)−v(A₂,−/A₂,+)≤ν，与已付 faithful 角色 ν≤b_F 同时成立。完整二阶 p 挠变分给两角度 2(p−1)、3p−1 的首项非零；θ=1/3、ν=1 时 W₂ 与其普通镜像均有 primitive 本位单位，迫同一原域 r₂=r₂′。不是另选域或独立调节子。

逐项支付隐函数二阶项、p²分母控制、Cartier 的 xω 非零首项、原交比标签矩与全ν尾项；角度和精确整数赋值均核于原标记。普通单位的全部有限素整性、跨所有 p 位的镜像维数式和 primitive 层也有完整证明；只增加同一实际域的深度窗口与类群等秩，尚未给变化 F₂ 调节子的全称界。

本次实际同步：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：complementary_small_ordinary_units

**R2119-complementary-small-torsion-characters-with-primitive-ordinary-units-at-every-nonquadratic-depth**（已证明）：[完整证明](results/R2119-complementary-small-torsion-characters-with-primitive-ordinary-units-at-every-nonquadratic-depth.md)。原整 J 的所有非二次自身 p 类型、每个 ν≥1，在同一 L=Q(E[p]) 的小挠点角色 V_i 中，CM展开系数 w_i 非零即给 primitive 普通单位，迫 r_i≥r_{p+1−i}。精确微分恒等保证至少一对不同互补角色同时非零，从而原普通 p 类群必满足该对等秩；包括三/六型与四型、无需深度或单位指数假设。若原 J 有分母而所有真实极阶皆被 p² 整除，同一交比为虚单位，相同类群约束仍成立。

证明在 O_M/π^p 的截断乘法群内取原标签，避免越过浅层 log 的不可逆区；全部 ν 的变形尾项严格高于保留角度。互补系数以精确 ℘ 微分恒等消除单独对角支，四型剩余479亦用第二条符号恒等排除，正式结论无本地数值验算。Tate真极逐项赋值使非整延伸满足虚单位要求；不把这对类群等秩说成必不可能。

本次实际同步：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：square_numerators_and_coefficient_rotation

**R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient**（已证明）：[完整证明](results/R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient.md)。原0<J=A/D<1728且A为平方：6|A时全部p>37、p≡1 mod12满像；允许2或3单位时，所有该同余异常素的原J模p只落七个固定非CM值，因而跨全部这些原曲线的异常素并集密度零。另给四个明确移位区间的原平方条件排除同一同余类。任原J的同一奇旋转商经实子域下降给全部真极conductor上的指定p素理想ω加权ray-class关系；9|p+1时无[J]₃条件也有真实实镜像ring-class立方约束。

完整支付R1927同一K识别、实际norm-one标记的全非极整性、R63主理想式和2/3的原Frobenius幂。七个值的符号计算、1600的有理5同源、各比较值非CM及密度论证分别证明；移位普通值由原有理3同源模型给出。后半区分已有R119逐p无穷禁K事实与新增显式根式及同一奇商全极ray条件。密度零和明确子族排除均不作为绝对p界。

本次实际同步：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
