# Serre 一致性交接

## 会话、完成量词与授权

Astra-serre-272e3495-20261206；2026-12-07（台北）。
**未完成：须证明全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务，不停于阶段结果。**
根18条及题README全文已读。root独写正式结果和五元，global/height/kummer各写notes并互核。
私QUEUE初次更新66cd830c598479a7409a848007bfc29fb8971664；root再次逐字核08:19实HEAD e00a50f2，仍本会话/2026-12-07进行中。

[至R2089逐字交接](HANDOFF-archive-2026-12-07-through-R2089.md)内链全部旧档，保全原结论、全部pull/CAS收据与待审路径。压缩不撤回旧量词。

## 最新实际pull与规则

2026-12-07 08:29:12 UTC公库实际git pull --rebase成功HEAD46e849cda18e3c8664148690551a7a6a37571bf8（从dd5a3f92快进），08:29:20私库成功HEADe5ea59ec07afc2f00519c0424193092f5f42a286；现有只读run47758374113新job146498913154，root已亲读完整日志。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均未变。下一双库实pull不晚于09:29 UTC。

R2090首写b0bfb827于08:28:56 CAS/UNKNOWN失败，立即上述双pull；也覆盖height08:28:55单note409，代理终端502不算pull，根核后才fresh重试。
R2087首写9541e557于08:07:01 CAS/UNKNOWN失败，即实际双pull，公08:07:14、私08:11:26；另height08:14:04–30实pull到e8882aa8，root亲读/dev/shm/serre-height-actual-0813.log。随后fresh树成功9a3f1f00。
R2088首写98a92707于08:19:16 CAS/UNKNOWN失败，即上述08:19实双pull；新树成功6e514cfa。失败树不回放，未force。其余历史收据全在log/档。

每次实pull后比根/题README blobs，有变只读差异并立即执行；至少每小时一次。
409/non-ff/CAS后立即实pull --rebase，核规则，再从fresh main树重建。
终端offline可rerun现有只读run47758374113最近job146498913154，必须亲读新attempt完整日志；API fetch不能冒充pull。
根LOG不动；Markdown<100KB，HANDOFF<10KB，open尽量<30KB。凭据仅CLI/env，禁文件/提交/输出。
原p探针DONE含983/run47187329247，禁止重扫或扩p；仅许固定证明证书。
本地旧根checkout/dev/shm/serre-root-current-20261207-0639不可直接推旧失败树。磁盘可能近满，优先/dev/shm、不删别题；所有正式写fresh树只动本题本结论+五元+必要逐字档。

## 最新正式结果

- **R2091：原p可见方向的四分之五判别式指数**：[R2091](results/R2091-the-original-visible-inertia-direction-and-the-five-fourths-discriminant-bound.md)。原K=k₂、θp三歧，c=−δ(p−1)/4mod3，A_c只计原旋转与二挠角在惯性上同为c方向的正活动q≠p。全有理√D A_c≤p^{1−ε}迫整，且D^{5/4}A_c>p^{1−ε}；无二处条件，另一方向可任大。六Weyl格递降付所有余特征，GHS自相关在同一复尖选真κ多项式幅，固定κ的纯下降Hecke列配对/Gram有效秩付复端。旧3/2被同稿5/4包含，R2083二消向不同，不混选。

- **R2090：原二号四次尺度与全部异商深度乘积**：[R2090](results/R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md)。k非平且非Q(i)、T=k(i)、D=|disc k|；任原K不含于T有Π_K²≲D^{1/2+ε}，所有有理J。更强同一相容符号s的P_s²同界，全部eligible最高层总积P_elig²≲D^{1+ε}。真T分裂偶二挠Frob迹非零；四Burgess卷积和保留同一Siegel留数的短块Tate筛支付所有q+1污染，常数无效。D的≥5根基精确B·sf(den J)，不含三活动积；K⊂k(i)及大D仍留。

- **R2089**：[有效纯三次四次接触](results/R2089-effective-fourth-power-contact-from-the-original-pure-cubic-ideal-lattice.md)。K=M、非cube，A全部正负三活动；A≤Π_M^η迫B≥Π_M^{4−ε}，η与常数有效，全分母。真正b₀导子、3D单位扇区短和、Stark三重留数与原四循环全层迹均核。5mod12旧支不重计；A<p时θp平不能接R2087。成功60bb695a33ebe9b08876e1832afcf732b1dde3e9，blob70508f572ff8c7a6e27adb85d95a6a1c8a83e029。

- **R2088**：[满二初消号与反向分子窗](results/R2088-the-full-two-primary-cancellation-and-original-reversed-numerator-window.md)。K=M,p11mod12、平方分母、k₃=M₃且Ω₂非平，真Θ=ΩρCM，无大χk导子，去3p f全有理3/4/整数1；Ω₃可野。p11mod24 v₂J8自动同一消向Ω₂野、k₃=M₃，给P_poleQ_residue3/4及整数Q1，无三进条件。p23保Ω₂条件。满2^t、两分量、PS排CM和联合格均保。成功6e514cfab78eee20d9185e02e4a1a0d5527817b6，blob88420e6b6ef2f0852d9029dd3b6133ace8392599。

- **R2087**：[共同二号全部二处近线性窗](results/R2087-the-near-linear-two-division-conductor-window-with-every-dyadic-type.md)。原K=k₂且θp三歧，所有有理J有√D f₂>p^{1−ε}，f₂含二三、无二处限制、三域可重合。fullC用FL Th1.5，t=1/3下降及Ω1/2、偶源额外CM B(c)皆付；真球形二处Std来自物理2-old，同一尖有限Weil相关型不作独立平均。Siegel无效。成功9a3f1f009a7e70f6410f0f55dd09fc8b57edabd1，blob8faeaba2a9eb7243883a87a7dbf5dac892c208b3。

- **R2086**：[原三次/四循环四次尺度](results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md)。非cube K≠M全部rat：Π²≲(D_K A)^{1/2+ε}有效，A正负皆含；cube K≠K₃,M：Π²≲H^{1/2+ε}，H联合根基；有同K p1mod4才H≤D_K，全v₃/分母，Siegel无效。成功6f8df09b63cadad45154809c1733c60986be8efc，blobf541d8ba742f5438bf056acdc0ed7b1acf8aabf2。

R2085二处好SS扭且裸θ₂,θp均野的D5/6 f>p1/3窗口被R2087相关范围加强；全部maxorders/BT球与正j无+1计数仍为依赖。成功976e9a06。
R2084原ξ二位a=0、全部rat p11mod24及准确原反向素(q/p)测试；R2083共同K的二消向A*有整数D5/4A*近p/allrat两阈值；R2082有理cube双号S近平方整性、p1mod4原D_K四次及u23任分母原族；更早全部量词见档/open/GAPS。
R2052旧平方分母Hilbert恒等(3,J−1728)₂=(3,J−1728)₃已迫t₂20mod32且v₃J≥6的消费者窗口为空；一般s_T/普通Frob独立有效，R2084不受影响。该旧空支更正不另计结果。

R2090成功2099abb060dc15def593de72692b2c604bb13e12，逐字核blobfb76be4f28c9dc151652ce32d630c9d24d51f124。

## 当前已读待正式与正在验证

1. **height a676445e21c501023f4da13acb8eb751cb920eb5**，blob98404a5b7505d28a52ed6271a97b100fd81e97f0，
notes/2026-12-07-independent-weyl-translates-and-the-original-forward-cubic-conductor.md。
root全文已读；固定μ6/μ12全嵌入格极大点递降给任char q>p+1 Weyl独立；同一无二标完整3p尖。
K=M、3∤vpJ、指定forward Ω₃非平给Q_poleQ_forward近p全部rat，另一向可任大；原p型g非平及复端尚须最后汇总登记。

2. **R2091正式**：481581865b9529d535151414a87f0403d2647e50/blobdeb2c707bb0bede28c0b1c5c9fe525dabadc704f。root全文核，height全§5独核。真p可见方向A_c的D5/4全rat窗，无二条件；六Weyl模q与GHS复幅分开，固定κ纯下降Gram用真有序碰撞对，无h_a额外乘数。原3/2被包含。

3. **global1d388f10cb2e6369a79705f9de4a8462007708c7**，blobbd9290f7e3c79defc0fadf99f1596b13c6c5812c，
notes/2026-12-07-a-short-positive-numerator-witness-over-the-varying-two-division-sign-field.md，
root已抓全文待读。候选K≠k、D_k≤Π_K^η迫纯正三活动U≥Π_K^{4−ε}有效、无分母素，含k=√3,K=M。不得提前改覆盖。

4. height新PS多κ/同α轨候选在/dev/shm/2026-12-07-simultaneous-cartan-characters-at-an-original-eisenstein-pole.md。
固定κ限制C[6]/C[12]使真实导子与小处型不变；大阶α全轨非消失后两次有限Fourier不确定性排极点，拟把PS正号原窗提高近p。kummer并行同K=k、θp平的B₂∞版本。root尚未全文，不计正式。
global另核原模4 S4四循环及v_qden=2mod4真实分母V四次，满像及小层外支必须独立处理。

5. 更早Gaussian全惯性a473d0c、原四旋转单位bloba89a7da5、双原三导子3bdd5e21、Baker d202/0fb8、8738、cb705、cb00934c候选路径与审查状态保存在逐字旧档；未核者不算覆盖，已核旧窗不重做。

## 持续剩余量词

变化大D、大正负/定向导子、一般分母、θp平/低低和一个孤立大异常素数仍未全部排。
R2065原K高度下界并非绝对p界；完整塔独立性R2073也不排孤立p。
Jaswal2611.25183只给额外CM/局部MW条件，Hexagon2612.00570的41/43claim未独立复演；不能用来收尾。
