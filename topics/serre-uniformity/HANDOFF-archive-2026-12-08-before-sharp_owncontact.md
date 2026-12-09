# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-unit_nondegenerate.md](HANDOFF-archive-2026-12-08-before-unit_nondegenerate.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：unit_nondegenerate

**R2119-the-shared-unit-exponent-is-prime-to-every-original-coefficient**（已证明）：[完整证明](results/R2119-the-shared-unit-exponent-is-prime-to-every-original-coefficient.md)。完整消去原Eisenstein有理半点的共享单位退化：每个真p>37、全部P=p^h及任意原N，K=2k+1均p∤K，不需missing界、单位Wieferich限制或有限p扫描。若p|K，旧整descent给3^jW^{4P}−Y^{4P/p}=2z₁²且W|X，于同一C:y²=x³−12x构造Q=[N₁]H；所有真q|Y的两formal深相减得Y^{P−P/p}|N。取Y最大q使q³|N，den整除+Hasse+有理2扭迫D_q=D_{q²}=D_{q³}；显式dup高度误差<2.59、2hhat(H)>.08使x(q²H)>(10q)²，实积分[q]仍在原点小弧却令x(q³H)<x(q²H)，与相同分母下的高度增长矛盾。因此全部实际tested端点b=XY的每一素数均须满足其固定Lucas整数：X为V_Cq，Y为U_Cq；旧可仅退到opposite a的p|K例外彻底删除，a=1也无空端点。非退化p∤K本身仍可能，未推全体异常p绝对界。

根全文10837字符e7040c74及旧shared-unit14499字符0a4da712中整descent(3)(4)亲核；height已核原6064的W|X/gcd、同C生成元和所有formal差。根独算升级无阈末段：坏2,3处formal分母不能新入、w=q的even-Hasse排、gcd duplication≤2^8·3²、x4H49/4、telescoping误差log2304/3、x≥√12下同分母高度差及qU(x)<U5不绕周期。无需依赖primitive-divisor定理或未发表输入。03:48原生终端仍在命令执行前unavailable，保持既有GitHub小文本方式，实际rebase与三README回执见下；全G1–G5其余范围继续。

本次实际同步：run48167530304/job148028378829 actual git pull --rebase：公2026-12-09T03:45:04Z已读ac4bdf948c4a350d8867f16888cbd7254184244d，私2026-12-09T03:45:10Z已读4af966972055224b8e92d97f50ab60b58f6da370；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：general_rotation_ordinary

**R2119-an-ordinary-class-group-test-for-every-original-rotation-field-at-an-inert-eisenstein-prime**（已证明）：[完整证明](results/R2119-an-ordinary-class-group-test-for-every-original-rotation-field-at-an-inert-eisenstein-prime.md)。推广普通类群消费者到每个真实p>37且p≡5(6)、任意实际旋转域K、任意j（含整j），不需E[p]≅CM、root门或h(K)限制。K≠M时只依p先选一实际代数点P及其全部共轭：D₁在p完成d₀=Qp²(p^{1/(p+1)})，O_p[C_{p+1}]局部点格自由rank1；弱逼近与全共轭square roots给p处全split的多二次U/D₁，一点共轭的division塔V_t吸收两个p-place全部当地除点。原first-depth平移仍满：先用i¹²交换子保全部KM-abel底含H_p(K)的p部分，再用固定aux域平方交换子h分离原平移与所有aux高层的简单因子。K=M无CM比较时局地Ξ=χ由δ(p+1)/12整性精确付，选两固定CM源之一使global字符异。最终H_t⁰=V_tKMH_p(K)，F_t=H_t⁰D_E(⁶√b)，最后degree|6d_p≤36，Cl(F_t)/〈p和所有真分母位〉↠(Z/p^t)²，各层兼容。固定参考塔可大，未虚报总degree或类群上界；至少一个原测试必须通过，不保证测试不能通过。

根全文23125字符9d4c40db逐节核；global全文独审通过，重点确认h只需稳定H_p(K)不必逐点固定，aux未饱和子群的ambient p过滤仍使h−λ幂零，原残模该算子可逆。原局部d₀containment用Fr²项目标量，非忽略unramified twist；单P在唯一D₁ p位的全共轭及sign确保所有U位、两个k位同时满。K=M各原embeddinglocal同格首grade，global两个源只一可等，先残分离再Nakayama；有限群基变与普通Artin均保S全集。旧commonCM普通商为较小底的特例不重计；p≡1(6)及同域rank4继续另证。

本次实际同步：run48167530304/job148028378829 actual git pull --rebase：公2026-12-09T03:45:04Z已读ac4bdf948c4a350d8867f16888cbd7254184244d，私2026-12-09T03:45:10Z已读4af966972055224b8e92d97f50ab60b58f6da370；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：four_ordinary

**R2119-four-ordinary-class-group-directions-at-every-original-non-eisenstein-rotation-field**（已证明）：[完整证明](results/R2119-four-ordinary-class-group-directions-at-every-original-non-eisenstein-rotation-field.md)。补齐真实p≡1(6)并在所有K≠M支同时取得四个普通类群方向。p1时仅用p构造两小虚二次k′≠M,Qi、p惰、|disc|≤4p、h<p，选k′≠实际K；ringclass加固定noncube unit使所有p完成Qp⁶(p^{1/(p+1)})。有限固定点在每处覆盖formal格（不误删ordinary étale p-torsion）。真θ+θ⁻¹整数projector给两Fp独立首项，以两普通CM素分别除点；一侧用connected kernel精确非div，另一侧由真复共轭与同两行取得。i^{6n}分开两simple平移模块，平方comm与synthetic塔分离，故同一F及同S必有Cl/〈p,S〉↠(Z/p^t)^4；普通class norm下降在同一cyclic degree|6底仍保四向。p5且K≠M用G_M中真reflection取另θ行，排等同与p-conjugate后同样四向，联合中间degree|18、单方向cyclic|6；K=M,p5仅已付两向cyclic|6。全部p>37已有普通class必要测试，但未假定普通类群商或relative norm kernel必须小。

根全文25324字符5bc0e2d6亲核，global全文独审通过。小k′选择明确半数Legendre与每squareclass≤√p，Minkowski divisor sum<p不靠least-nonresidue猜测。弱逼近覆盖所有p-place仅用formal组，自身etale除核由全部[p^t]预像覆盖；原两行在复共轭下整数可逆基变，四向由两个不同真实connected地方付，非擅取四参考点。p5两η在i¹²均非Fp且公共扭非Fp，故不可能Frob等价；最后degree下降用p′norm/extension及averaging，未删真实S。该结果覆盖所有p与K的必要条件仍未排任大D/U、普通类数、孤立大p；下一继续类群/真分母的约束消费者。

本次实际同步：run48167530304/job148028378829 actual git pull --rebase：公2026-12-09T03:45:04Z已读ac4bdf948c4a350d8867f16888cbd7254184244d，私2026-12-09T03:45:10Z已读4af966972055224b8e92d97f50ab60b58f6da370；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
