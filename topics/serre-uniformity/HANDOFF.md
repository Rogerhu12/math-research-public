# Serre 一致性交接

## 会话与完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**尚未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务，不在阶段结果停止。** 根18条及题README全文已读；root独写正式results及五元，global保持全题，height/kummer独立notes待根审。私QUEUE本会话进行中，更新66cd830c598479a7409a848007bfc29fb8971664，07:02实头再次读未变。

[至R2080逐字交接](HANDOFF-archive-2026-12-07-through-R2080.md)内链全部较早档，保全每次pull/CAS、旧结论和待审稿。

## 最新实pull与规则

2026-12-07 07:16:00 UTC公库实际git pull --rebase成功HEAD95324ef44aeec3d74ccf3c38da60f4fd5f919bb5，07:16:08私库成功HEAD5077be70aaee709208d71f16dcf42af1a7a7963e；既有只读run47758374113新job146465309557，root已亲读完整新日志。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均不变。下一双库实pull不晚于08:16 UTC。

每次实际pull比根/题README blobs，有变只读差异并立即执行；至少每小时一次。CAS/409/non-ff后立即实pull/rebase，核规则后再重试；API读取不充实际pull，不force。终端502/offline时既有只读run47758374113/job146465309557可rerun，须亲读新attempt完整真实日志。R2080前两次bb64a3e6/08202ecd的CAS报错均即时用真实双pull恢复，第三次070746c0已成功且正文逐字核；旧失败提交不回放。

本地辅助/workspace/scratch/b147cc10ef34/serre-recovery-20261207/pending/root_git_apply_0639.py，新本/dev/shm/serre-root-current-20261207-0639可被重置。凭据仅CLI/env，禁入文件/提交/输出。根LOG不动；Markdown<100KB、HANDOFF<10KB、open尽量<30KB。原p探针DONE含983/run47187329247，禁重跑或扩p，仅许固定证明证书。

## 最新正式结论

- **R2084：二处未定因子全消与原反向分子的二次测试**：[R2084](results/R2084-the-exact-dyadic-character-and-directed-quadratic-numerator-tests.md)。任意原K=M、p11mod24、全部有理J，R2052 II的未定位a恒0，ξ平方类精确为3^c|X|且s_T=−(sgn(X)n/p)，不需三进条件。另若原J在Q₃为cube且三处几何惯性无3，则两个实际Ω±在3同时平；原反向活动分子积P_rev满足全有理P_pole P_rev≥p^{3/4−o}、整数P_rev≥p^{1−o}。p23反向素必(q/p)=+；p11整数按[X]₃=±3分别必(q/p)=(3/q)或+，全无未知bit或B=odd(J−1728)上界。v4/δ−平方分母旧Hilbert空支不重计。

- **R2083已推**0f24fef2c932d22651f66a23c4d04da932900bb7，逐字核blob5f5a5e1fa172d43678f3d7ea4b60f30adfae13b3；初次CAS后07:16实际双pull恢复成功才重推。

- **R2083：变化同商原分子的指定方向子积**：[R2083](results/R2083-a-directed-numerator-product-for-the-varying-common-two-division-field.md)。原K=k₂、2惰且θ₂与原p三旋转在2皆野，固定在2相消的Ω=θρ^j。设A*为正v_qJ非3倍中在此选定方向不相消的q≥5,q≠p之积，则fΩ=3^a A*且a有绝对界。已整D^{5/4}A*>p^{1−ε}；任分母A*>min(p^{3/4−ε}/√D,p^{1−ε}/D^{5/4})。另一方向的素积可任意大；同Ω的变化域Gram、联合Hecke/deck整格和反射消挠付复尖。补R2079实际fΩ只迫整的接口，不重复裸f₂窗口。

- **R2082已推**17727b1afd20e6f0d6addeea1c1cc5a645c755ef，逐字核blob9873af1eb65ca02687d03838c4b9bf9c93b4ed21。统一模8表的若干原局部空行不重计；u23任分母输入的实际新排除保留。

- **R2082：双有向符号与原立方分子的四次支撑**：[R2082](results/R2082-directed-cartan-signs-and-fourth-power-support-in-the-original-cube-numerator.md)。原J=t³，六级实际χ_(t−12)ε^i在3平或相应二进正号，及双反实际χ_Bε在3平，各给S近平方迫整及S D_K^{3/2}近平方必要界。t=a/b既约、u=sf|a−12b|、v=sf(a²+12ab+144b²)：p1mod4时真实双反消分母，3∤u且u≤cp²/log⁴迫b=1；非整且v₃J0进一步D_K≫p⁴/log⁸。全p保sf(b)u^(p)v^(p)四次界。整后真二进表排任意分母u23及指定模8族的全部充分大p1mod4，K可任意变；其余大支持仍开。

- **R2081已推**72a2fc9a7a3ad906bcf347cefb38181f1dcd15e9，正文逐字回读一致；索引中文3/4误写已本次改“四分之三”，数式及证明不变。

- **R2081：真二号与满相对三初旋转的剩余窗**：[R2081](results/R2081-the-true-dyadic-sign-and-full-relative-three-primary-rotation.md)。原K=M，Ω=χJ^bρ^{±1}满且非平。两小处野、原二号k在2未歧时，真2-sign测试Θ=ΩχkNorm给实际F四分之三全分母排、整数近线性；二未歧精确等价v₂J≠4。另去二标的真实3p源允许任意k：Ω₃平给f四分之三，Ω₃野且β避κ±给f三分之一，整窗均近线性。后一新增限L≥9，L=3和j=0旧窗不重计；各处只用所选Ω的实际导子。

- **R2080：原有理立方的两个三歧号近平方整性窗**：[R2080](results/R2080-near-square-integrality-and-hecke-multiplicity-for-the-two-ramified-three-signs.md)。原J=t³，3|D_K取S=D_K；原三号L=Q√−3(t²+12t+144)在3歧则取S=|disc L|^(p)。两行各自给S≤c p²/log⁴p迫整、S D_K^{3/2}≫p²/log²⁰p；第一行D_K≫p^{4/5}/log⁸p。真实p/3定向源、有限三型、W3/9交尖核与旧中央零均逐项支付；第二行全程保去p，任意二号及原分母。此前两toric较小窗被本条包含，不重计；大导子仍开。

- **R2080已推**070746c0be4501fef3ae8822c85a7193a1ac4cda，全文逐字核；三冻结源de3db/c563/41a强谱合并不重计旧toric窗口。
- **R2079已推**bab40a13f5d25f98034d6815740af416ddff1289，blobf33e968b4162ffe63c3cc14defcdd3db7cb5089b。K=k₂、2惰、θ₂平或ρ₂野时√D f₂全有理3/4窗已排；两角都野才选Ω消二。实际fΩ小单独只迫整，整数全排使用原裸f₂与旧R1837/2042。
- **R2078已推**2761802c3ba0009e3cefe2ba50c646c38d790aaa，原二号正谱表D₀D_K^{3/2}近平方，D₂′的p^{4/5}界。负号行仍留。
- R2077满三标Ω₃野β避κ±给f1/3全有理、整数1；R2076满三标Ω₂或Ω₃平给f3/4全有理、近线性仅arch；R2075低低两比较同窗；R2074任意K裸三平F3/4或f2/3整性。R2073完整塔Qab独立不排孤立p，R2072整个Brau–Jones族已绝对排。完整旧量词见逐字档及open/GAPS。

## 当前原输入与冻结源

1. **R2082正式**：1d5a12e5与20fa6e2b合并完整原六级/双反/消费者。root全文独审且重读R1927/R1940/R15；真S近平方整性，p1mod4消分母与D_K四次界、任分母u23族；全p保r与p剥离。下一先登记6e32指定子积，再审height1165e779。
2. **R2083正式**：6e32d041的同二处选向A*已根及height全文核。真fΩ=3^a A*，整点D^{5/4}A*近线性、任分母两阈值min；完整联合格、变化D预算、反射消挠与全源周期已付，不能换成裸f₂。
3. **R2084正式**：1165e779全文根及kummer审。a=0用于全部原K=M,p11mod24，不加三进前提；两实际Ω三平则给指定反向分子积，p23/+和p11依δ测试完全明确。FK Th1(i)、Prop6/Table5原页及R2052 II/III4/IV/V/VI接口已核。height继续偶4初×低三角消掉大B，完整全算术两分量和Nek原域仍待冻结；不预报新窗。
4. **双野2,p裸二角**：新35b89ff665f6a5bd1b312c0499e7e6043e226629（原edb），notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md，root已取25820字符未全文。候选D^{5/6}f>p^{1/3−ε}；R2079已覆盖ρ₂含C3部分，真正新余型只θ₂、θp皆野而ρ₂平。kummer再推相关(β,κ)的Bp有限首槽，未完成不计窗。
5. Gaussian全惯性a473d0c97993edf7637f97830066e2146dceaa33根待全文；0aec/0b0b只谱机制，旧Gaussian/二歧/整数覆盖不重计。原四旋转单位bloba89a7da5和双原三导子/野三分母3bdd5e21根已核但待去重；d2028398/0fb8bcb4 Baker、8738f3ce、cb70579a两色1728、cb00934c Lehmer待根读，详细路径在旧档。

变化大K/D、大导子、一般分母、单枚孤立p、真2-new整格仍有未付量词。所有新结论先根完整审、推送，才改覆盖。global持续全题；Hexagon2612.00570固定41/43claim未独立复演，其一般Kummer输入R1062/69/70早覆盖，不能作全p完成。

R2083初建64aa0c1f26f69a3ee34df1cb751fd5eeab28d26c于07:15:33 CAS报错，即时rerun上述实际双pull，完整日志核读后从新main重建，不回放失败旧树。R2080此前CAS完整记录见log与至R2080档。

global新候选：三实际虚二号K,K₃,M两两异的Dirichlet四乘积对比，Burgess截断拟给最小真实四循环q≪H^{1/2+ε}及p1mod4异商全立方D_K≥Π_K^{4−ε}，待冻结/旧R13xx去重/根审；必须保删Euler成本、q≠原异常p的潜SS证据与同一degree-one好化Frob，不以候选改覆盖。
