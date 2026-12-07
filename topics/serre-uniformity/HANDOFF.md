# Serre 一致性交接

## 会话、完成量词与权限

Astra-serre-272e3495-20261206；2026-12-07（台北）。**尚未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务，不在阶段结果停止。** 根18条及题README全文已读。root独写正式results和五元，global保持全题，height/kummer独立notes待根审。私QUEUE更新66cd830c598479a7409a848007bfc29fb8971664；根在07:59实头e581ead4再次逐字核仍本会话进行中。

[至R2086逐字交接](HANDOFF-archive-2026-12-07-through-R2086.md)内链全部旧档，保全每次pull/CAS、旧结论和待审稿；压缩不撤回旧量词。

## 最新实pull与规则

2026-12-07 08:07:14 UTC公库实际git pull --rebase成功HEAD37238dc3e74236aff485a29a3205c42eb130601d；08:11:26私库成功HEAD61616b9031031c403a8237203be8db984a2e12e2；既有只读run47758374113新job146488002939，root已亲读完整新日志。另height在08:14:04–30新浅稀疏检出实际pull，公库从82c1bbec快进到e8882aa8226fd2dec531550f0d59d0eee7577968，root亲读/dev/shm/serre-height-actual-0813.log全文。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均不变。下一双库实pull不晚于09:11 UTC。

R2087首写9541e557在08:07:01 CAS/UNKNOWN失败，立即rerun上述实pull；新HEAD的HANDOFF逐字仍R2086，失败树未回放。07:59、07:38、07:36及更早双pull和代理409恢复全收据见档/log。

每次实际pull比根/题README blobs，有变只读差异并立即执行；至少每小时一次。CAS/409/non-ff后立刻实pull/rebase，核规则后再重试；不force。终端502/offline可rerun既有只读run47758374113/job146484222731，须亲读新attempt完整日志。API fetch不冒充实pull，失败旧树不回放。根LOG不动；Markdown<100KB、HANDOFF<10KB、open尽量<30KB。凭据仅CLI/env，禁入文件/提交/输出。原p探针DONE含983/run47187329247，禁重跑或扩p，仅许固定证明证书。

本地辅助/workspace/scratch/b147cc10ef34/serre-recovery-20261207/pending/root_git_apply_0639.py；根checkout/dev/shm/serre-root-current-20261207-0639旧失败树不得直接推。磁盘07:31仅约229MB可用、/dev/shm约3.5GB可用，不删别课题文件。API以fresh main tree只写本结论及五元，CAS立刻实pull恢复。

## 最新正式结论

- **R2087：任意二处的同二号近线性导子窗**：[R2087](results/R2087-the-near-linear-two-division-conductor-window-with-every-dyadic-type.md)。原K=k₂且H₂/k在p三歧，则全部有理J满足√D f₂>p^{1−ε}，f₂含二三；不设2惰/好扭条件，也不设两个三域不同。真球形二处在物理2-old标准型读同一尖，环类孤点及支持剔norm线、t=1/3下降、偶源两分量和额外CM实二次B(c)完整支付。相关β=τ^{±1}κ^B仅用同一q频率，有限Weil三权与短递推排极点，再以R2086/2040消费整数。Siegel阈值未有效化；θp平、大导子或不同K仍留。

- **R2086：全部原非立方与异商立方的四次导子尺度**：[R2086](results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md)。非cube且K≠M的全部有理原点、同K最高深度积Π_K满足Π_K²≲(D_K A)^{1/2+ε}，A计全部正负三活动素，常数有效；p|A时D_K(A/p)≥p^{3−o}。真cube、K≠K₃,M则Π_K²≲H^{1/2+ε}，H为D_K,D_K₃联合素积；同K有p1mod4时H≤D_K，得D_K≥Π_K^{4−ε}，无三进/分母限制，Siegel常数未有效化。固定Eisenstein短盘矩及Dirichlet四卷积逐项付边界、删素和全层真迹；大导子仍留。

R2086成功6f8df09b63cadad45154809c1733c60986be8efc，blobf541d8ba742f5438bf056acdc0ed7b1acf8aabf2。R2085成功976e9a061fcd8c26541a84c45d1778cbbfaca0c5，blobc5f003827e0de7009b8f5bdf34eb09e796bf39a9：二处好SS扭且裸二角2,p皆野D^{5/6}f>p^{1/3−ε}；其全maxorders/正j计数及正规化唯一提升是R2087依赖，当前同范围由R2087加强，不重复计新。

R2084成功10ab94cda8ae955abb2394b205f4f548bc80db0d：K=M,p11mod24的ξ未知二位a全消，任意有理分母；三平两个真Ω给指定反向素积必要窗和p23/11准确二次测试。R2083成功0f24fef2c932d22651f66a23c4d04da932900bb7：K=k₂二惰两角野、在2相消的指定Ω，fΩ=3^a A*，整数D^{5/4}A*近线性、全有理两阈值min，另一方向积可任大。

R2082成功17727b1afd20e6f0d6addeea1c1cc5a645c755ef：原cube的真六级/双反符号S近平方迫整，p1mod4非整v₃J0原D_K四次，任分母u23族排；全p保sfden与去p。局部空表行不重计。R2081真2-sign用F=cond(ΩχkNorm)，无二标用f=condΩ，3/4中文已更正；R2080两三歧号S近平方整性与S D_K^{3/2}近平方界。R2079原K=k₂二惰、θ₂平或ρ₂野有√D f₂四分之三全有理窗；同p野范围由R2087加强，其p平部分保留。更早全部量词见档/open/GAPS。

## 原输入与当前待审

1. **R2087正式**：68eed004有限Weil/同q首槽、56930a16偶两分量与额外CM、2efb4997任二处球形/重合三域三全文根核。GH原Th2.2与AppendixA、Nek原A/A′/B(c)、FL原Th1.5全相关条款直接核。原p型β=τ^{±1}κ^B，真实fullC而非Ip假满；t=1/3、Ω1/2和norm线均处理。旧5/6被R2086新消费加强；全部√Df近p窗已付，θp平/不同K/大f仍开。

2. **height偶2初消大B，根全文审通过待正式下一条**：c2b6d849214d16bc005b438b0af6b2dc1a74b37e、blob b37e2446d0f2e9e3e470be023886bb70e84ee238，notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md，24970字。K=M,p11mod12、平方分母、k₃=M₃，满2^t初与χk相消使真Θ=ΩρCM，去3p导子不付大B。Ω₂非平则全有理f3/4、整数f1，无Ω₃限制；p11mod24、v₂J8自动k₃=M₃且同一forward相消方向Ω₂非平，给P_pole·Q_residue3/4、整数Q_residue1，无三进条件。p23仅保Ω₂非平条件，不能套(2/p)−自动选择。两分量/真PS排CM/联合整格与FK同一标记已核。

3. **旧Hilbert空支纠正须保留**：R2052已蕴含平方分母、p11mod12下(3,J−1728)₂=(3,J−1728)₃。t₂20mod32且v₃J≥6的旧消费者原本空；原一般s_T和普通Frob取向恒等式独立有效，R2084不受影响。v₂J≥8迫k₃=M₃。此旧蕴含不是新增编号。

4. **global纯三次格根全文审通过，待正式**：最终3bcecb8d3bf7d690e0bfc852d91e6108d6b74ff0/blobeb91be81f6958708d0f67f702d71d09b5711cafb。K=M非cube且A≤P^η ⇒B≫P^{4−ε}有效，全分母。逐类格、单位长1扇区、短/长U、三维CRT矩及H³⁰尾已根审；Widmer原Th2.2和R2040全文核。Stark留数最终修为1/log(3A b0)，真实|D_N|≪(A b0)^C，精确修改已核；height/kummer独审通过。A<p必θp平，不能用R2087消费。

5. **height μ6/μ12 Weyl稿已推、根全文已读待末核**：a676445e21c501023f4da13acb8eb751cb920eb5/blob98404a5b7505d28a52ed6271a97b100fd81e97f0，notes/2026-12-07-independent-weyl-translates-and-the-original-forward-cubic-conductor.md。固定代数数格/有限旋转的唯一极大点递降迫p维Weyl轨道有限维，对任q>p+1亦有效；统一无二标同b、K=M野三vpJ非三倍的全部分母指定forward近p窗。kummer另推共同二号单方向的Arch稿140d80，root待全文；D^{5/4}加强代理审中。global新全部真二号四次界/跨不同K乘积82c1bbec root待全文；不把未核候选计入覆盖。

6. Gaussian全惯性a473d0c97993edf7637f97830066e2146dceaa33根待全文；0aec/0b0b仅谱机制，旧覆盖不重计。原四旋转单位bloba89a7da5、双原三导子/野三分母3bdd5e21已根核待去重；d2028398/0fb8bcb4 Baker、8738f3ce、cb70579a两色1728、cb00934c Lehmer待读，详细路径旧档。

变化大K/D、大导子、一般分母、孤立p仍未付全量词。新结论须根全文审且推送才改覆盖。Jaswal2611.25183只给CM互素判别式/实际局部MW块条件，不能把原非CM点直接代入；Hexagon2612.00570固定41/43claim未独立复演，旧一般Kummer已覆盖，不作完成依据。
