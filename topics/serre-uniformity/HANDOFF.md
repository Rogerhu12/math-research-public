# Serre 一致性交接

## 会话与唯一完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北UTC+8）。**未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。继续工作，不在阶段成果停止。** 根18条及题README全文已读，规则不变不重读。私库QUEUE状态为“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”，66cd830c598479a7409a848007bfc29fb8971664；03:38成功pull后再核该行不变。

[至R2068逐字交接](HANDOFF-archive-2026-12-07-through-R2068.md)完整保留前账，内链至R2064/R2060及更早档案。open/log前档仍按各自原链接保全。root独写正式results及results/open/GAPS/log/HANDOFF；global始终负全题责任；height/kummer并行写notes，正式主张须根审。

## 最新实pull、已读提交和规则

公库root **03:56:33 UTC** 实际git pull --rebase origin main到 **dd38a0ea5fa2ac48835f489043902a0160b12db5**，两README unchanged，下次不晚于04:56 UTC。此前03:46:44到7d911537622af9e5ee7f49ab8ceed5827f369d6a，是R2067首CAS933d4eee未落地后立即pull；03:35:42读82cd3e8a及R2066两次non-ff后的完整实pull序列见前档。height新note 409后的旧promisor pull因磁盘失败未计成功；本次root小稀疏本成功pull覆盖该恢复。

私库root最后成功 **03:38:41 UTC** 实际git pull --rebase origin main到 **4fac2314bb3e06011b2ae416dc2a3591e7b0b6f6**，根README unchanged，下次不晚于04:38 UTC。重置后另一次private只完成fetch便退出247，没有算pull成功。旧只读双库CI run47737541961/job146361011567的完整日志已审，可在终端不稳时继续触发既有pull工作流。

已读blob：公根 **b9484a599d60e395cafa7258690df32bca330fc2**；题 **ff744c6830a98acbdfad473790b5efdc39abf810**；私根 **f91824ac60d4bc6180e9920d249caacfde83f714**。每次pull都核blob，有变只读差异立即照新规矩；API读、触发、失败fetch均不算pull。非快进/409/CAS拒绝立即实际pull/rebase并核规则，然后基于新主线重推到成功，不force。凭据只CLI/env，禁文件/提交/输出。

工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207。当前新小稀疏本及git_apply.py在/dev/shm/serre-root-live-20261207，终端重置可能清空；可重建tree:0、depth1、no-cone sparse，仅根README和本题元数据（私库仅README/QUEUE）。exec显式workdir=/、shell=/bin/bash、login=false。旧公库6669e32533cd262522c335f06219907c10188fd1和私库c216本勿盲推；公旧备份ref仍保。磁盘满不删他人文件或有效pack。终端offline继续API和推导，准备内容保全后恢复补交。

## 最新正式结论

- **R2069：原行列式三/四色单位、近二次整高度与第二层排除**：[R2069](results/R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md)。整J、任意变化K：p1mod3给h≪p²log³p/h₃+p logp，p1mod8给h≪p²log⁴p/(h₄/h₂)+p log²p；p5mod8保真实f=pD_K。真首常数在小域内吸收，四色消二次基本单位只付相对秩二。全深度P_E≤p^{2+o}、≥p深度和≤2；同K高层CM比较进一步在D_K≤cp⁴/log^{10}p（三色）或log^{12}p（四色）排p²层及同K另一ℓ≥p，固定K两类均只有首层。Shanks素数p=n²+3n+9时h≪p log³p，原D_K≤p^{2−ε}整支全排；任K也无第二≥p层。一般首层和一般分母仍开。

- **R2068** 1227ad3f8808d77bf32e4826f23fd4e73dc0f33b：[完整六塔及圆分底余交](results/R2068-abelian-intersection-with-the-complete-six-division-tower-and-cyclotomic-base-change.md)。全部E大p的合6∞/p∞交有限阿贝尔，2∞最后D₈亦清；Qab上至多二次，真二次迫e_p4、p3mod4、p在原二号分歧。pro3模无非平一维商、真混合平面R2062、同步中心平方及原符号高度均已根审。仍容孤立p。
- **R2067** 15b949d0d45ce7f075e75acedd978346b46030d0：[两野三净环类标签](results/R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md)。K=M真相对θ₃野/θp平，及裸θJ在3,p都野，任意分母f≤p^{1/3−ε}全排，已整扩大f≤p^{1−ε}。aR²<p的幂余量保R/logR个干净末点，r整除content支已付。合R2064，裸3∤v_pJ的三局部任意支在三分之一次窗排。
- **R2066** 29208d2dc294201b83c4a752da3e1a0ccf9d77b0：[原三色判别式普通单位](results/R2066-original-prime-line-discriminants-and-the-rotation-cubic-regulator.md)。任K、p2mod3、整J有h≪p(1+R_F)logp；F为原旋转三次域，无二挠匹配前提。Raynaud低e先延全部Fp²×给线判别式p赋值12/(p+1)；非整只得真(p²−1)次理想幂，未称普通单位。
- **R2065** cfe4012f：[变化K、高层及二号两全支](results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)。整h≳max(p,p²/(√Dlog²D))；全有理h≳max(p,p^{4/3}/(D^{1/3}logD))。同K多素/高层P保G因子。J−1728正/负平方两全部有理支已排；大p原E₂满S₃。
- **R2064** 5b7f1431：[三平全根号导子窗](results/R2064-all-root-numbers-in-the-original-relative-and-bare-cubic-conductor-windows.md)。相对/裸三平f≤p^{1/2−ε}，含两六邻根号，整性和亚二次高度全付，hK1全排。更大窗新稿仍待正式。
- **R2063** df8fd53b：九类数一原域任意有理h≳p^{4/3}及小分母根时arch≳p²。
- **R2062** 823c7d5c：K=k(E₂)=M、H₂≠H_J且HR为另两线的整个真混合六分平面全排，含所有分母和两种三深度。
- R2061九hK1整点p²下界、R2060原strict/Selmer类、R2059多素关系与完整大素塔独立等按前档保留，不重做。

## 未正式源及根审进度

1. global原四旋转相对单位源已推（blob a89a7da5d819bb56f5b0186c2dbab6767bafedbe），root全文核；高斯p7mod8原F=Q⁴√4p、hF/hL≪log³p必要条件，待正式。它不证明该类数比总大。
2. height Gram二阶矩源3097f1e1（blob bd0b2c57）惰M全文已根审：真同α独立多谱、分支值碰撞n^{7/2}、同物理尖首槽都核过；f≤p^{2/3−ε}给arch亚二次，整hK1排，密度一给全分母排。split扩展b96429a74f1e6745c6f39985fb7c14339ebd4c03待根读附节。更强全分母高度稿尚审，未据它删支。
3. height双真导子与野三非整高度源3bdd5e215d71856b6ff79f08d606ccd4aa44745a（blob e8664b20）已根读：f≤p^{1−η}真野两型给den=B^{3p}、p^{1/3}≲logB≲f p^{o}、arch≲log²B、h∼3p logB及P_E/p≤f p^{o}。Γ/裸两个实际角的局部s表和ZP²乘积另逐原标定核；未混同p平/非平。
4. global任意分母行列式三次稿d2028398（后续删去重复的三层分母旧Tate推论），以及原旋转三次任分母/导子稿0fb8bcb4c87d8f13f73027d7f7f3e1ef243f1909待根全文。前者真新增arch随logB的界，不能把两层本已得的Tate分母门重算。后者9|p+1或真立方时discF≪D_Kp²的消费者亦待核。
5. kummer原1728接触两色单位稿cb70579aa91c8840e48a65a1774e6f3ac3ace04c待根全文；含变K的最大素因子见证，不等于任意u的√2原支全排。

## 真正剩余和去重

原HR逃出混合平面、二号不等M、K任意变化、大D/大原三次导子、一般有理分母与孤立单p仍开。新近满秩、塔交、调节子/类数必要条件不是自行矛盾；真2-new整格未付。global持续追全题，子问题结清即接下一个。

R2030§3 k1早全有理；R2034 K=M,v₃J0早R1318排空，7cfa8f7e更正，不重计。R1980撤号；误读FK4/5全三进候选已撤。全部原p探针DONE含983/run47187329247；禁重跑、扩样、新p扫描，仅固定证明证书。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB，根LOG不动。每条真结论完成即推，只在真正完成时收尾。
