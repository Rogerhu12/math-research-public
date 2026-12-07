# Serre 一致性交接

## 会话、授权和完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成：须全部非CM E/Q的绝对异常素数界，或真正完整无界反例族，持续原任务。** 根18条及题README全文已读。root独写正式结果和五元；global/height/kummer各写notes、相互独核。私QUEUE66cd830c598479a7409a848007bfc29fb8971664已更新，11:53在实私HEAD6bc4d43029ea6b234c1e4114cef0e8245363cdbb再次回读仍本会话/2026-12-07进行中，QUEUE blob199fb68c9d83f89dab8e521e6a2b4b21ee581c2c。

本次压缩前精确原文见[至R2108交接档](HANDOFF-archive-2026-12-07-through-R2108.md)，内链此前全部档案。旧量词、完整失败收据、已登记结论和待核项继续有效；open/results/GAPS不因压缩撤回。

## 实际pull与规则

2026-12-07 12:10:01 UTC公库实际git pull --rebase成功HEAD6a4fe413f2ca18c9ff7f196227207890c9812a56；12:10:08私库成功HEAD0f29c39b82177cb891a8c6909a3fe9f643b71630。run47758374113/job146622375550完整setup至cleaning日志root亲读。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均未变。下一双库实pull≤13:10 UTC。

R2099高度初次CAS12:06:29 UNKNOWN，立即触发上述双实pull；fresh H仍逐字为R2108旧版，失败对象47a2944e8f0cb9ef5da82ad7e880cd82cb2a4c0b未落地，第二次CAS12:09:43 UNKNOWN（70363349f983d9f8ecdc64c43bc6772c6ffeff4d），亦立即实pull成功；逐次fresh重建不重放。此前11:44和11:49双pull均根读全日志/三规则不变；11:05/11:10及更早403、502、CLI timeout记录见log和逐字档。

每次实际pull比两README，有变只读diff立刻执行；至少每小时。CAS/non-ff/409/UNKNOWN写后立即实pull，读新日志和规则再fresh main重建，不重放失败树、不force。根LOG不动；Markdown<100KB、HANDOFF<10KB、open尽量<30KB。凭据只CLI/env，禁文件/输出/提交。原p探针DONE含983/run47187329247，禁扩扫重跑；固定证明证书可。终端反复掉线；恢复目录/workspace/scratch/b147cc10ef34/serre-recovery-20261207，近满可用/dev/shm，勿删别题；API/推导继续。

## 最新正式母结论

- **R2099应用补充：全部原有理点的有效有限性**：[同一R2099附录](results/R2099-two-effective-support-bounds-with-no-denominator-primes.md)。D=min{rad(6m)R₂(T),R₃(m)rad(6T)}固定时，全部可能异常的有理J可有效有限枚举，分母任意；实际p给h(J)≤3(18s)^(378p³s)D^(459p²)1728^(18p²)+log(3456D²)。只固定任一整c₄或c₆的素支撑即可，primitive短式亦只有有效有限对(A,B)。无Galois前提时n任e≥3次幂有h(J)≪D^(Ce³)；n平方只能用V=R₃(m)rad(6T)，Pell例禁止擅换min。两支撑同时变大仍未给绝对p界。

R2099高度源fe2dd75c/blob2c1b7a80根全文、BBGMS Prop4.3/Th2.1(i)/2.2原页直接读；R2108已成功9bdc3085ab5d9572bb233db9650c7024ea14c016/blobbed8f577d12ac7ba3dc0b58a6df78d586f0de56b逐字回读。

- **R2108**：[正平方c₄的全层极点与固定超奇异约化](results/R2108-square-c4-at-full-depth-and-fixed-supersingular-reductions.md)。原同一K由二处固定：v₂J3/6为i，8或≥14为M；任真裂极点q给每个实际pⁿ≤2√q+1，M支≤√q+1，故709极点全p37排。一般正c4全层λₙ=ψₙν̃，M中ν⁶=1；近模型log桥与R294.8付清p处，非仅残层推断。若2或3|ab，原全部异常素数落62固定非CM不变量SS素，计数O(X³ᐟ⁴)、倒数和有限；ab素6时只得同一J或J−1728的全P⁴接触（I选后者，M由mod3选），两个CM种子不能计入非CM上界。

R2108源2bef7ba4/blob0fefef5d根全文；R294全篇直接读，近模型唯一log校正/逆/等变根核；62个BigInt整数和BBM Table1交空、ElkiesB p131原页直接读。root实核709界，无原p扫描。R2107成功206dace0cdce9683240a7233059eb1482b736a66/blob64026ecb706ebd29dd1eb5faa95fb8c5a3fb9e70逐字回读。

- **R2107**：[本原短式全部最高层的同一有理CM曲线](results/R2107-one-rational-CM-curve-at-all-primitive-Cartan-depths.md)。全互素整数A,B的原异常乘积P=∏pⁿ有同一C_E/Q使E[P]≅C_E[P]，原K=i/M且C_E只取2/3单位扭的一个有理同源类；真裂极点的同一π_q≡(6B/q) modP，故P²|q+1−(6B/q)a_q(C_E)。A=9x²时B奇行P²|x³、B≡±1；B=2v奇行3x³≡±1、v≡±1，均为全P单一符号。由此x=±5rʰ、任素r及h≥0、任B素于3x全p37；另一完整竖族的充分常数集相对密度>.9906。twice-odd全族的所有异常p还属固定j1296非CM曲线的SS素集，只有上密度0；Gaussian已空坐标不重复计数，其他primitive及一般输入未全排。

源30a23c1972a9c7c35baf1f410a5d1b94f6331410/blob75d7f41d82f50b7ef1b1f7acaaf9e1fe589ebbc4根全文核。R1737局部§2直接重读，固定锚核、E0的5/7/47、Hasse四项和密度尾独立执行。注意B2b只容x奇；全r包括r2时只剩奇B。本文保留全部高层，不从有限迹推出E同源CM。

- **R2106** 已成功2a10e58c911f1b55c9aac35abc28df2f25a7b9e7/blob8ce7116eee4d64b9e85366b9dcc07fb3d003c34f，逐字回读。正平方c4的任一接触m或m−1728n在6外cube、以及全部整J，均全p37满；全primitive A−3w²包含。两真BVY母曲线同原E，972全部35轨、非有理norm、9CM系统、62整参数全精确付；原K仅i/M。余为p2mod3、非整、两接触都非cube。源a053bb1c/blob4b5f51d3根全文/本地逐字，两个GP根实跑exit0，BVY4.3/PARI主接口根读。
- R2105：c6cube全部原K/分母的5/7/11/13与hK≤5、primitive2v³全排，m立方的大ram接触；精确成功sha/源/固定证书在至R2108档，未排任大类数及孤立SS素。
- R2104：primitive任一系数的6外p幂及任一23单位全排；真K i/M、4∥B空，BS/BVY全谱与81非有理已付；精确sha/源见至R2108档。
- R2102正接触b903cd1e446fb2b473c0e0b172489bb18fdcfbb2：q≥5正非3倍接触含p、真野3给同一ε=δ；指定符号行全P四次D界，无效常数/任大D未消。R2100对角e55f6fd1b7fa0cbbaae743972a4d69c6ceb8111f原同n四轴U,V,U±V见证，x³+3A²x+(2A³±1)全A；原原则新消费者。R2103 b1252674866b4fe57059642d1c801b1579ba0592原c6cube六线、x³+Ax+2全A。R2102二表818edbccc3390de2e81b14c98242b964c389950b全部真实层/镜像限制；R2101±平方c4且m立方已全排，不能删其余支。R2099单系数固定素支撑有效界全分母成立。其他精确量词、成功sha、原证明与剩余见逐字档/open/GAPS。

## 冻结后待根审及正在推进

1. height全深稿已成R2108，继续ab素6的0/1728同一P⁴接触；新BS(p,p,2)平方自由核条件/四次接触正在核全二三行，拟作R2106应用、不混删余CM种子。global一般非平方c4负七范数及有限普通探针局限已冻1e394ea592d326a05f52dfaf45d9284d06ed57f8/blobd9e8fbac1047f09cdbf09366dcfad07d7a00cbe0，notes/2026-12-07-the-negative-seven-norm-in-the-original-contact-numerator.md，root待最终全文；须保三七条件。

2. 固定单项支撑的全有理有效高度已并R2099附录，无Galois的n平方只V条件继续保留。两项支撑同时变化仍需新全局输入。

3. 单极点母方向：primitive f50a1537b75b0752d141fc8330f0cffacb27ec4c/blob81a7bcc2917a6645b3f339a80ebf1a065d3f2918，notes/2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md；任意有限K/所有理想类最终c5de2316d49cf42e369d108fe33fe97d57f00848/blobc15e8ffb95e447c5fddeb626df9e35d1eb48f3ea，notes/2026-12-07-a-single-denominator-prime-for-any-finite-list-of-original-cartan-fields.md（有限Frob附节CAS恢复后已成功、回读）。global双I/M正平方应用9bbdec240a7d8ab7aa3acb0b8f9df590f43ce548/blobdd553ff4d4cc1b7414b4fa61ae021b5556feb2d6，notes/2026-12-07-the-gaussian-and-eisenstein-ray-tests-at-a-pole-of-a-square-c4-invariant.md。均待root全文及BT原接口；严格双尾/类域交域不能略。相对>.94和全参数密度1不等于全部原曲线。双极点新源64626135146f015d2fac875482e22300f09c73d3/blobb8794c4202b6faa93cbf39070a75c6bb5a2847a2，notes/2026-12-07-two-poles-passing-the-individual-rays-and-excluding-every-original-exceptional-prime.md，root待全文；R2009旧两类主元原理明确去重。

4. 原位六次/四次59bb8a4e35c6d79a01f9c741fed79fbc312cd79d/blobaeb8a58643903a67c5b33763d3d0f10f0cf29f23，notes/2026-12-07-primitive-sextic-and-quartic-equations-at-the-same-positive-rational-invariant.md，root待全文/最终刊本阈值。固定d2/3六次、d1/2/3四次全37；d5/6/7各有阈；变化d仍留，不用旧109界。

5. 八线bf0e41d7e3b8c6e99ef646e7aec135d079c1fce8/blob5ace0aa2501f6adb900e92120140fb7f4d25393c与单因子666bdc8a0f56a5b868adca656770731ae4ad15c9/blobe648aa2ba0deb1e650418ab6b71ed40d2fe826f1，路径见前档，root待全文。必须先非零一个因子；另一因子/四次S4域中心零≥3不是矛盾。七母dacd92cbf8c817a604f56d70307d9c26b9dd9ef7/blob9624d7ff30eac5b11f62bb7ef2d57375be76ae34根全文，Furio–Lombardo1.5/ELMV3.4原页读；七type和原period接口待根核。勿忘此方向、勿先前结论重复登记。

## 持续剩余量词

任意大D、变化正负/有向支撑、未适配二型、一般分母、θp平/低低和孤立大异常素仍未全排。高度有效性、塔独立性、支撑增长、零密度、秩/中心零阶增长均不是总绝对界。Jaswal2611.25183有附加条件、Hexagon2612.00570未独立复演，不能据此结束。继续open真实下一输入，每条完成根审即正式页与五元同步推。
