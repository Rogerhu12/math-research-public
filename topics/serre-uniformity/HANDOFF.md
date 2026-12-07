# Serre 一致性交接

## 会话与完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**尚未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务，不在阶段结果停止。** 根18条及题README全文已读。root独写正式results及五元，global保持全题，height/kummer独立notes待根审。私QUEUE本会话进行中，更新66cd830c598479a7409a848007bfc29fb8971664，07:02实头再次读未变。

[至R2084逐字交接](HANDOFF-archive-2026-12-07-through-R2084.md)内链全部较早档，保全每次pull/CAS、旧结论和待审稿；本页压缩不撤回旧量词。

## 最新实pull与规则

2026-12-07 07:38:15 UTC公库实际git pull --rebase成功HEADd8407dcbe3803476a39b8dc3f6ae3095a68ed848，07:38:20私库成功HEAD85c71ad3b352dde1435dac1e99c9a6c0c426b5a7；既有只读run47758374113新job146474924926，root已亲读完整新日志。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均不变。下一双库实pull不晚于08:38 UTC。

此前07:36:03/08实际双pull公0e7770fea16a182cd75bcbdbb1544538859cd818、私452f29400c131e2e1db980cc4419fc393771fcee，job146473960720，根亲读完整日志、三个规则blob未变，覆盖global07:34:51 CAS。07:38新双pull覆盖height07:37:03 CAS。代理实际pull07:25/26/33/34回执在各note与log；不能用API fetch冒充实pull。

每次实际pull比根/题README blobs，有变只读差异并立即执行；至少每小时一次。CAS/409/non-ff后立即实pull/rebase，核规则后再重试；不force。终端502/offline时可rerun既有只读run47758374113/job146474924926，须亲读新attempt完整日志。失败旧提交不回放。根LOG不动；Markdown<100KB、HANDOFF<10KB、open尽量<30KB。凭据仅CLI/env，禁入文件/提交/输出。原p探针DONE含983/run47187329247，禁重跑或扩p，仅许固定证明证书。

本地辅助/workspace/scratch/b147cc10ef34/serre-recovery-20261207/pending/root_git_apply_0639.py；根checkout/dev/shm/serre-root-current-20261207-0639旧失败树不得直接推。磁盘仅约229MB可用、/dev/shm约3.5GB可用（07:31），不删别课题文件。API用fresh main tree仅写本条及五元，CAS失败立即实pull恢复。

## 最新正式结论

- **R2085：二处好扭余型的双歧二分点导子窗**：[R2085](results/R2085-the-remaining-dyadic-good-twist-and-ramified-two-division-conductor-window.md)。原K=k₂、2惰，裸H₂/k在2和p均三歧，则全部有理J满足D^{5/6}f₂>p^{1/3−ε}。真正未被R2079覆盖的是原E在Q₂可二扭为好SS、v₂J≥12且3|v₂J的余型；整数及非Eisenstein全极点三倍赋值旧窗不重计。Bp中所有maximal orders的BT球计数不付h_K额外因子，正标签无+1计数给clean行；同一二旧/新奇首槽、全q范数和变化D的复尖完成一般分母窗。Siegel使阈值未有效化。

- **R2084：二处未定因子全消与原反向分子的二次测试**：[R2084](results/R2084-the-exact-dyadic-character-and-directed-quadratic-numerator-tests.md)。任意原K=M、p11mod24、全部有理J，R2052 II的未定位a恒0，ξ平方类精确为3^c|X|且s_T=−(sgn(X)n/p)，不需三进条件。另若原J在Q₃为cube且三处几何惯性无3，则两个实际Ω±在3同时平；原反向活动分子积P_rev满足全有理P_pole P_rev≥p^{3/4−o}、整数P_rev≥p^{1−o}。p23反向素必(q/p)=+；p11整数按[X]₃=±3分别必(q/p)=(3/q)或+，全无未知bit或B=odd(J−1728)上界。v4/δ−平方分母旧Hilbert空支不重计。

R2084已推10ab94cda8ae955abb2394b205f4f548bc80db0d，逐字核blobedecbbd3024c1b6096385306fda77f31e4a77d25；R2083已推0f24fef2c932d22651f66a23c4d04da932900bb7，blob5f5a5e1fa172d43678f3d7ea4b60f30adfae13b3。同K二处选向A*满足整数D^{5/4}A*>p^{1−ε}、任分母A*>min(p^{3/4−ε}/√D,p^{1−ε}/D^{5/4})，另一方向积可任大。

R2082已推17727b1afd20e6f0d6addeea1c1cc5a645c755ef。原J=t³的χ_(t−12)ε^i和双反χ_Bε真谱给相应S近平方迫整；p1mod4非整v₃J0必须D_K≫p⁴/log⁸；全部p只保sfden与去p的四次支撑式。u23任分母族新排；表中已局部为空的行不重计。R2081已推72a2fc9a7a3ad906bcf347cefb38181f1dcd15e9，真2-sign用F=cond(ΩχkNorm)，无二标用f=condΩ，不混；中文3/4已改四分之三。R2080已推070746c0be4501fef3ae8822c85a7193a1ac4cda，两三歧号S近平方整性和S D_K^{3/2}近平方界。完整强谱证明、每次CAS恢复见档。

R2079 bab40a13f5d25f98034d6815740af416ddff1289：K=k₂、2惰，裸θ₂平或原p二惯性含三时√D f₂>p^{3/4−ε}全部有理；实际fΩ小单独只迫整。R2078正二号表必要D₀D_K^{3/2}近平方，负号表外仍留。R2077满三标Ω₃野β避κ±给f1/3全有理，整数1；R2076可适配小处f3/4全有理，近线性仅arch。R2074任意K裸三平F3/4或f2/3整性。R2073完整塔Qab独立不排孤立p；R2072整个Brau–Jones族绝对排。旧量词在档、open/GAPS。

## 当前审稿与原输入

1. **R2085正式**：347077ccb全文根核，前35b稿末端指数已改5/12。新原余型只二处好超奇扭、裸两端三歧；已付变化D的全部maxorders计数、同原源干净行与全q范数。后续相关角大窗需另全文审，不能由本条直接外推。

2. **global真立方Burgess**：d210bdb991293d8b8c709378db3ce2c608d124c9，notes/2026-12-07-a-burgess-comparison-for-the-original-four-cycle-of-a-rational-cube.md，根全文已审，Burgess原研究EBICM导言/Th1.1已直接取读。三实际虚二号K,K₃,M两两异的四因子Dirichlet比较给q≪H^{1/2+ε}；同K全深度Π_K²≲q。若同K有p1mod4，R1927给H≤D_K，故D_K≥Π_K^{4−ε}，全部有理分母/三进类型；p3mod4单独只保联合H。删Euler成本、真好化同Frob及q不是任何原异常p已付。Siegel阈值无效；尚未正式编号，须结论后立即推。

3. **global所有非立方二维Burgess**：永久对象513deb5ee310f942c8473b9f7e15e2036d319208，notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md，8969字符，根已取未全文。07:34 CAS失败已07:36实pull恢复，代理重建推送中。候选所有K≠M真非立方D_K A≥Π_K^{4−ε}，A含正负三活动素。必须审Eisenstein范数圆盘位移边界、碰撞预算、复合split/inert Weil矩、极长和周期尾及R251有效留数，不预报此界。

4. **kummer相关有限型**：已推68eed0042e46b9541a5d12c5afefce9949e000c0，notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md。p5mod12、K=k₂且二处好SS扭、θp野候选√D f≤p^{1−ε}迫整，旧R2042消费者给√D f>p^{5/6−ε}。root已取全文待读，量子递推代数独核，height/global各全文独核有限表示/实际角色。p11偶κ延伸已推56930a167f7a39b4ff15c0cdc802343b2340cefd，notes/2026-12-07-both-determinant-components-in-the-correlated-two-division-conductor-window.md，12005字符；两全算术分量、非底CM以实双二域Nek B(c)仍须根全文核。若二维Burgess也通过，可加强全部小窗消费；未审不计。

5. **height偶4初消大B**：永久对象0159a9730017c0438cb2a1f00f47cb714f2db03f，notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md，25007B，根已取待全文；07:37 CAS失败已07:38实pull覆盖，代理重建中。p11mod24、平方分母、k₃=M₃给ξ|GM=χk，真Θ=Ωρ4CM消大B。保偶源两几何分量，不平方丢quarter；真2sign源两端/额外CM项待根核。候选v₂J8无三进条件的反向分子积，全有理3/4、整数1；p23延伸另核。**旧去重纠正**：R2052已含(3,J−1728)₂=(3,J−1728)₃（平方分母、p11mod12）；t₂20mod32且v₃J≥6整支原本空，旧V/IV一般s_T/取向恒等式独立仍有效。v₂J≥8迫k₃=M₃，v₂J8/k₂split才是真新消费者。空支不新增编号。

6. Gaussian全惯性a473d0c97993edf7637f97830066e2146dceaa33根待全文；0aec/0b0b只谱机制，旧Gaussian/二歧/整数覆盖不重计。原四旋转单位bloba89a7da5、双原三导子/野三分母3bdd5e21已根核待去重；d2028398/0fb8bcb4 Baker、8738f3ce、cb70579a两色1728、cb00934c Lehmer待读，详细路径旧档。

变化大K/D、大导子、一般分母、单枚孤立p、真2-new整格仍有未付量词。所有新结论先根全文审、推送，才改覆盖。global持续全题；Hexagon2612.00570固定41/43claim未独立复演，其一般Kummer输入R1062/69/70已覆盖，不作完成依据。
