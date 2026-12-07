# Serre 一致性交接

## 会话与完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成：须全部非CM E/Q的绝对异常素数界，或真正完整无界反例族，持续原任务。** 根18条及题README全文已读。root独写正式结果和五元，global/height/kummer各写notes并互核。私QUEUE66cd830c598479a7409a848007bfc29fb8971664已更新；10:22在实私HEAD2fa7b0b8636f83d81d787e9838b026d5e737443e再核仍本会话/2026-12-07进行中。

本次压缩前精确原文见[至R2102正接触交接档](HANDOFF-archive-2026-12-07-through-R2102-contacts.md)和[至R2103及正接触开放档](open-archive-2026-12-07-through-R2103-and-contacts.md)，内链此前所有档案。旧量词、限制及候选继续有效，不因压缩撤回。

## 实际pull与规则

2026-12-07 11:05:35 UTC公库实际git pull --rebase成功HEAD3c86c9004b9ef51853afbcfc8f88892dba9d843a；11:10:49私库成功HEAD21206e4ff33dacf7adc627fd0b3ca7827e249c04。run47758374113/job146585909114完整setup至cleaning日志root已亲读。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均未变。下一双库实pull≤12:05 UTC。

R2102正接触初次CAS11:05:20 UNKNOWN立即触发上面实际双pull；fresh旧H/旧页确认0bc1a3b36819af40a79f9822a5bbf2a80c31fc0f未落地，另从fresh树重建成功b903cd1e446fb2b473c0e0b172489bb18fdcfbb2。更早失败、限流与超时收据在log/前档。API不冒充pull；每次实际pull比README blobs，有变只读diff立刻执行，至少每小时。CAS/non-ff/409/UNKNOWN写后立即实pull，读新日志和规则再fresh重建，不重放、不force。

根LOG不动；Markdown<100KB、HANDOFF<10KB、open尽量<30KB。凭据只CLI/env，禁文件/输出/提交。原p探针DONE含983/run47187329247，禁止扩扫重跑；固定证明证书可。工作区近满用/dev/shm，不删别题。终端反复掉线重连，恢复目录/workspace/scratch/b147cc10ef34/serre-recovery-20261207；本地旧checkout先核，git超时继续用可用接口。

## 最新正式结论

- **R2104**：[本原短式的实际商与任一系数](results/R2104-the-actual-cartan-field-and-either-coefficient-on-primitive-short-equations.md)。全互素整数A,B、全奇偶符号，若任一C∈{A,B}的每个q≥5估值被p整除则全p37满；尤其任一系数为带号2/3单位则另一系数任意互素，全p37。全部primitive原K只{i,M}精确二表，4∥B全空（公共奇因子1/3mod8亦空）。真实辅助核24/96/162、单位边和非有理81全付；一般24S Hecke determinant只无重复P₀，固定支撑M_T有效。非primitive一般支撑仍未全排。

a40d9491/blob7a427999与27dad2a0/blob76b05d75两全文根读，global/height/kummer交叉独核。BS和BVY原接口全核；root实际固定点数54的5迹±3，96的7迹±4，162的7迹−4/2/2/−4；81二次新形a7=2直接读。亏格/旧空间递推亦实际核完备。单位边界独立整数证明。无原p扩扫。

R2102正接触附录成功b903cd1e446fb2b473c0e0b172489bb18fdcfbb2/blob39a922f6365f2f7956020fd455edaa4ffc68cdb8：q≥5正三次接触含q=p、真野3的同一εp=δ提供全负元素；指定实号、奇极点和b6u5镜像行全P²≲Dk^.5+ε。三处正价仅p1mod3行与普通v3J0全p行各保量词，D任大/无效常数未消。源50b2cf29/blob54141bbd根全文、kummer全核。

R2100对角补充成功e55f6fd1b7fa0cbbaae743972a4d69c6ceb8111f/blobe25009cc6b42ca06162559a61c220ca33fe277cb：同一n的第二t′使负平方c4四轴U,V,U±V每e各供4e见证；x³+3A²x+(2A³±B)的合格B全A排，含B1。已有原则的新消费者，未另编号。

R2103成功b1252674866b4fe57059642d1c801b1579ba0592/blob2a5a4169f6eb08077fac8cc9f2ae531ec00ca870：c6cube原全P每e六Eisenstein线各供6e见证；全A的x³+Ax+2及合格v的2v³全p37，整864/1536/192固定23已付。源c5ce3b28根全文，height/global独核，BHV原定义经Patel§2直接核。

R2102原完整二表成功818edbccc3390de2e81b14c98242b964c389950b：b1/2/5/7/10/11全空，b8/12/6u1及b6u5负J/非平方分母全P四次；K=k二裂iffb0且E2全平。R2101已完整排±平方c4且m立方的全部p37，故全部这两类的p1mod3；正非立方与负非立方其余支不混删。R2100原一般虚二次类阶g|P及所有e双边见证、六h1完整族保留。R2099单系数素支撑有效界全K/全分母成立，一般变化双支撑仍留。R2090仅同一群元素全负才用同时P²D^.5，平均版本较弱。R2096二歧匹配入口已校为空，R2097校准继续有效。精确旧量词和成功sha均见逐字档、results/open/GAPS。

## 已冻结与当前根核

1. 拟R2105 c6cube母稿：85e1c719518cf5c1a318f033d07d8e899360cc3d/blobed377f5e72a406d75ee5d902e4fffac4fe96ef8d，notes/2026-12-07-the-level-twenty-four-frey-curve-at-the-original-cubic-c6-primes.md；合41b098a04e417dd2f8f6e913cf1cd56f9b0b140a/blob83b49b4a4ac0a136844d7a2e5bebd69506a73ee6，notes/2026-12-07-the-split-prime-at-three-and-supersingular-specializations-for-an-original-cube-c6.md。root两全文已读，BS精确层及FK作者arXiv1607.01218 Theorems7/13直接读。root实际h5有限整数证书及A24/H的5/7/11点数吻合，global/height/kummer独核。全部c6cube p1mod3空、K5/7/11/13裂，5理想阶≥6故hK≤5空，primitive(A,2v³)全v全p37；m立方时p11mod12且一真ram q≥p²/4，q2mod3则≥p²；全c6cube仅上密度0，非总绝对界。待写正式母稿。

2. 拟R2106 正平方c4的972母稿e5eb499b260efb302146ef658ac8888d96036090/blob656c21fbb44de760514dd9bcd9a881ca51decb8a，notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md。root全文、GP源码均亲读并实际跑：35轨，非零gcd{3,6,9,12,15,18,72,81}，10零项全Sturm匹配9个j0，10单位余空；global独跑、kummer BVY原接口独核。原m在6外立方全p37，含全部primitive A−3w²（180e稿并入不另号）。height在补同一原E的m−1728n在6外立方互补条件；q t0/∞均须单独列，不假反射J′异常。最新稿须根全文核后才更改覆盖。精确GP当前/dev/shm/serre-fixed972/cert-full.gp已执行exit0，终端丢失可从稿复现。

3. kummer同一CM全最高层稿f63bc6ab4356dedbb348fdc05a64777b4383d06f/blobe06ea94ee158fda82d8e20fe8620e1d824b63e2d，notes/2026-12-07-one-rational-cm-curve-at-every-exceptional-depth-of-a-primitive-short-equation.md，root待读。全部primitiveK仅i/M，同一个Q-CM同源类跨全部p再提全P。Gaussian A3x²且8|B输入早由R2101全空不计新；新Eisenstein A9x²两行P²相位、>.9906密度竖族和x=±5r^h任B素于3x全排，理论唯一47以固定j1296的四项Hasse付，不扫原p。有限迹不推原E同源，所有局部整格提升须根核。

4. global原位六次/四次3c42b5be99e2f4c9b9d0c95f2901d8505d8ac02c/blob04130aaab5e755427cc71756cbbb099b61c83110，notes/2026-12-07-primitive-sextic-and-quartic-equations-at-the-same-positive-rational-invariant.md，待根全文与最终主源核。固定d阈不得用旧稿；d2/3原六次及d1/2/3原四次全p37，d5/6/7等有各自阈值，d变大仍留。

5. 八线bf0e41d7e3b8c6e99ef646e7aec135d079c1fce8/blob5ace0aa2501f6adb900e92120140fb7f4d25393c与单因子666bdc8a0f56a5b868adca656770731ae4ad15c9/blobe648aa2ba0deb1e650418ab6b71ed40d2fe826f1，路径见前档。root待全文，global/height独核。必须先非零一个因子；另一因子或S4四次域至少三阶中心零不是绝对矛盾。七母dacd92cbf8c817a604f56d70307d9c26b9dd9ef7/blob9624d7ff30eac5b11f62bb7ef2d57375be76ae34根全文/global独核；Furio–Lombardo Th1.5与ELMV Prop3.4原页已直接读，固定七type与原period接口待根核。

## 持续剩余量词

任意大D、变化正负/有向支撑、未适配二型、一般分母、θp平/低低和孤立大异常素数尚未全部排。高度、塔独立性、必要支撑增长、上密度0、秩或中心零阶增长都不是总绝对界。Jaswal2611.25183有额外条件、Hexagon2612.00570未独立复演，不据此结束。继续open下一真实输入，每条完整根审后连五元立即推。
