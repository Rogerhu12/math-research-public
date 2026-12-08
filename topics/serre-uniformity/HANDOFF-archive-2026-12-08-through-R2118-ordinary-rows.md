# Serre 一致性交接

## 会话、完成量词与规则

Astra-serre-272e3495-20261206；私QUEUE本题仍进行中（本会话/2026-12-07），最近读blob e314706ebdf8e14c43dd91e1edbb1855884aa0d5。**未完成，继续原任务。** 仅全部非CM E/Q的绝对异常素数界或完整无界异常反例族算完成。既有结论不重做，root负责完整正式证明和五表，agents只notes，global维持全局方向。上一H逐字在[倍深字符后档](HANDOFF-archive-2026-12-08-through-R2118-doubled-character.md)，内链全部旧档。

公根/题/私根README blob依次b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次actual pull只读规则变化diff，HEAD记录，至少每小时；每完整结论和五表立即推，非ff立即actual pull --rebase循环，不force。md<100KB，H<10KB，open尽量<30KB，美元数学，根LOG不动，题log每轮≤5非空行。token只CLI/env。原p扫描DONE，不重跑扩样。

## 实际同步与发布

最近完整双库run47948654207/job147107803686：公00:45:05 UTC读5b1bf6f5454cac269ad60ff17ca817d9ebcd7d96，私00:49:47读681bde228acefce49789e89a8037fdcb8e9db937，三规则无变。新双库job147113534001已成功，发布回执见文末；下一目标01:40 UTC、最迟距新回执一小时。
原生/dev/shm/serre-root-20261208-0047完成部分clone、稀疏checkout及pull；00:53:26读9c74a4ee0fb98425b41a02d1bce095a4f388a77c，根题README无变。发布脚本写入时再次offline，尚未本地commit，不能重放旧稿。此前满盘只迁移自己clone；未删其他会话文件。native不可用依根规则8走App小文本，恢复后优先git。
R2118全深主理想已推2023cf4ef7a4203a1940d0246c3e8cbe3f2fb156；倍深字符已推6bb100116b738d4abdbd6b54f61f277b6a444247；此前本地508d7162和API准备66ac4940均非远端，不再使用。

## 本轮完整结论

**R2118补充：所有浅极点的普通类群行与单极点全族**（已证明）：[完整证明](results/R2118-ordinary-class-rows-at-every-shallow-pole-and-a-one-pole-family.md)。原$V=\mathrm{Cl}(K)[p]$上的p处缺陷F与每个真实浅pole剩余行L_q必须满足$F=\sum_{q\in S}c_qL_q$且每个$c_q\ne0$；这也是具有指定p惯性和准确tame支撑的度p反循环ray字符存在的充要条件。全深虚p幂理想的精确截断权中，低于截断的最小值须至少两次。每固定p可构造无限K及非零$\ker F$类；选真实单pole使该行不相容，再在同一CRT进程逐一排所有其他K′，得$J=1728-d(A/q^p)^2$的整进程全部$p'>37$满射，可加任多估值一正接触。全相容行与一般原J仍留。

R2119上轮已推f86a69189cdddcbd0d728549a18976e0cfda2688，完整分母及有限地证明如下。

**R2119：小Frobenius、超多项式分母与同一邻点系统**（已证明）：[完整证明](results/R2119-superpolynomial-denominators-and-the-same-original-neighbor-packets.md)。原类数一K的首层异常若有真实浅pole乘积S>1，则$\log S\ge(1/(2d)-o(1))\log^2p/\log\log p$，$d=[(K\mu_{(12,p+1)})^+:\mathbf Q]\le4$；真同CM比较时d=1。所有非整J的$\operatorname{den}(J)^{1/p}$超过每个固定p幂。完整有限地饱和Fourier矩阵给每个原PS型所有阶>4的$r\log\operatorname{den}(J)\ll p^2\log p$，故在原实S3二号域假设下，除$O(p\log\log p/\log p)$系统外，同一$A_g^{\epsilon^j}$沿原$\mathbf Q\subset F_2\subset F_6$两次增秩且解析阶≥5。若全部pole有p²深，则所有适用系统均检测每个原邻点映射，不限K类数；未宣集体高秩矛盾。

证明分母超多项式后直接消费有限地矩阵，未调用探索稿的复处Hecke算子。小split Frobenius的同一实际p²根、产品环内无碰撞、一个D和Bα控制全部q及全部pivot已写完整。全p²深给每个系统非挠；相应原实S3假设下同F2/F6两秩与阶≥5，不构成总矛盾。

## 最近已登记结果

[R2118倍深](results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md)：仅原p^h正规化子给真实p^{2h}对角字符，有限平坦商付p惯性；极点tame阶p^{max(0,2h−vp(nq))}。剩余行通过才可用倍深主理想式。固定非主K通过层积≪D4179，无条件gcd(P_K²,gcd nq)≪D8358；普通虚理想缺陷排指定无限K中的整j与全p²深首层。非对角扩张不消失。
[R2118全深](results/R2118-full-depth-inertia-and-principal-ideals.md)：lambda_h^12主理想式及同一实际CM扭，固定非主K全实际最高层积≪D8358，虚p幂理想α^(p²−1)=1modp^{min(h,r+1)}。Hattori实际degree、Raynaud全深延拓已全核；Studnia有局部先例，不计新局部分类。
[R2117同步两接触](results/R2117-simultaneous-orders-on-both-original-contact-factors.md)已推8b9b9a9c：同一奇N，LU|N²+9、LV|N²−9、gcd≤6、pole/contact gcd≤3、U三部≤3；Gaussian取向、p-Kummer本征线与准确高价付。失败仅排half，再接真实二类/匹配Selmer。
[R2112经典秩一](results/R2112-a-classical-real-rank-one-bound-for-the-actual-CM-target.md)已推4fd91dc0：同一I_D付素于6的Sha·Reg≪R1²|b|^{2/3}R^{7/3+ε}≤R5ε，R1=1为R11/3ε，含p|b；Sel2维1/Sel3维2时全Sha。原小t恢复2/5及6/11窗，WXX未付全BSD仍撤。
旧G生成元升阶、三型、全范数族、原affine/Runge/marked/三深/Brauer及全部自动形式证明见results和旧H/open档，不重做。

## 接着完成的完整源

1. ordinary class全浅pole行及单pole满像族已正式化，见本轮；实际标准恒等式j−1728=c6²/Δ符号已修，余下全相容行继续开。
2. 固定四个CM二次twist genus-Heegner：a3900056/blob847f5302，notes/2026-12-08-fixed-level-genus-heegner-points-on-the-two-original-quadratic-twists.md。root全文核固定分母、环导g、未除h_g全属和；CCL刊版Th2.14及FH有限局部条件原引文现已读。R1712原完整页blob068992f0已读；新5/6和12/5窗仅Sha的固定Σ外部分、指定p>163，旧有条件全Sha BSD1不能冒充已付。
3. global两不同D消秩一分母67fef3be/blob700d727c root全文已核，2处可D5mod8修正保留。混合Cartan全dyadic af9f0d04/blobf939efa4待全文，必须核实际积分格/对应次数；不从消息登记。global继续固定CM全层扭曲曲线的同一rank1商/局部整数对数路线，尚无反向非零。
4. height实/2、3大小129733b6已全文核DavidTh2.1；ca1152ee prime-index、a47f5ff0 division-unit、32547411 quartic待全文。最新固定小contact全文ae622119/blobeb369db6（同名small-contacts note）尚未root读：含2/3精确价、同小素统一号、χ12(ab)与原p阶、正密度两分支。后续3/5阶消息未登记，须等完整源；EDS B1=1不能套B1>1定理。
5. 非主理想小辅助量：988b0a7c四因子完整源待读；kummer正写更强Chebyshev与极近零小素理想和的新独立稿，预计指数未登记。该路线必须继续对变化D消费，固定K幂下降不是总完成。

## 原剩余量词

类数一非整输入现迫原分母极大及多数/全部同型增秩；整j、变化h_K>1、全部ordinary class行相容、任大R/t、更高秩/大Sha、所有half条件相容仍留。同一原theta/三spin/八面体或固定CM标曲线商的反向非消失未付。Cheb可选极点不能当给定分母必有；共同幂不使原表示升层；全类群不代指定等型；满像校准族不是异常反例族。2509.18275v1 §3 Lem6缺口仍未修。不在阶段结果收尾，完成一个子问题继续open。

run47948654207/job147113534001 actual git pull --rebase：公2026-12-08T00:56:24Z已读a42af70331bd5f57ad3a39b3487a2d9e66f69cbb，私2026-12-08T00:56:31Z已读76c05357888cd817642bfc79401de8a1f60b14e9；三README blob无变，root已读回执及空差异。
原生本次提交前回执：2026-12-08 01:04:04 UTC读63b59b722044f2586bf9d337e788c1d7352f09dd；2026-12-08 01:04:18 UTC读e334a81acacf50c53835347039ca09b575a159c7；全部actual git pull --rebase后根/题README无差异。
