# Serre 一致性交接

## 会话、授权、完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成，持续原任务。** 完成仅指全部非CM E/Q的绝对异常素数界，或完整无界反例族。根README18条与题README全文已读；root独写正式结果和五元，global/height/kummer写notes互核。私QUEUE在最新实际私HEAD全文回读，blob199fb68c9d83f89dab8e521e6a2b4b21ee581c2c仍本会话/2026-12-07进行中。

本次压缩前全文逐字在[至R2112标记交接档](HANDOFF-archive-2026-12-07-through-R2112-marked.md)，内链更早完整档案。所有旧结论、撤回/纠错、实际pull失败收据和待审路径保留，不以压缩重新登记。

## 实际pull、规则与环境

2026-12-07 14:46:48 UTC公库实际git pull --rebase成功HEAD3d8540dd4c603adeb700edeb3e38740adbfb6dfc；14:50:58私库成功HEADd8c5c7013a9ee23ab843f5ca490d242b1aec73aa。run47758374113/job146721587937完整setup至cleaning日志root亲读，私库网络延迟约4分钟后fast-forward。实际git对象根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714，三规则均未变。下一双库实pull≤15:46 UTC。

每次实际pull后比根/题README，有变只读diff立即执行，至少每小时。CAS/non-ff/409/UNKNOWN即时实pull，读全日志/规则后fresh主线重建；不force、不重放旧失败树。令牌仅CLI/env、不入输出/文件/提交。根LOG不动；md<100KB、H<10KB、open尽量<30KB。原p探针DONE含983/run47187329247，不扩扫重跑，固定证明证书可。

此前R2112首CAS及height409已即时pull成功处理，收据见本次档。14:56终端pwd恢复；此前离线时API/推导/完整稿持续。工作目录/workspace/scratch/b147cc10ef34/serre-recovery-20261207；不删他题文件，不把超时当pull成功。

## 最新正式结论

- **R2114**：[两条真实二分域的四次方正接触界](results/R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md)。原负平方参数中，C[pʰ]≅有Q三挠A_b[pʰ]而C[2]/A_b[2]不同，必有效p²ʰ≲ε(10+R)^(1/2+ε)，R仅S的非三倍q≥5；极点个数/大小任意。两真实立方角的乘除导子互补，短理想和及非实留数有效；检测素即使是真pole也由全层CM标量线付q≥3p²ʰ/4。等域精确[b/S]=[u±v]，p/3/所有小裂接触的单位类及单一reverse集合同步测试全付。等域与任大R仍留，不误并不同p的靶/迹。

R2114源42f0afc2/blobd2b55801与R2086原解析c89a64f9/blob12d5668d根全文独核；TZ Th3.1及R251留数证明亲读。两域相等替代、每p可异靶/反向集明确保留。

- **R2112应用补充：原三分划的指定负理想类**：[同一R2112 §6](results/R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md)。F₃=Q∛(2uv/S)=Q∛J上L₃=F₃√(1+γ²)非平、全部未歧且6uvS全裂。每枚负素理想𝔮|q均迫p²ʰ≤16q，故Minkowski给p²ʰ≤128/(9π)√|discF₃|≤128√3/(3π)rad₃(2uv/S)。同一真三挠靶支付任剩余次数，无ray模数；单层去log，不把不同CM迹误合全积。F₃异于原二挠三次域；变化判别式仍留。

R2112§6成功3fa4a4210d86a1eb8c8f475de0ca0a94c7bbb54f/blob58d8c19b759d3afdc29a1b50cdf5c6b38863b35b，源a6f0159e/blobd4f322d9根全文独核；F₃分划与F₂二挠准确区分。不同p迹不可并同差。

- **R2113**：[固定实域无条件张成与全部原二邻系统中央零](results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md)。任实二次k、任同余群的k型闭轨无条件张成紧模曲线复H₁；固定裂素幂的双截断分别余C^(−1/3+ε)、C^(−1/6+ε)。原J>1728非整S₃二挠，任何同一q首项单位的两parity高阶PS、每个p²或2p² St₂真g，均有L(gWε_K^e,1)=0；p²全双零，真扭G在原F增秩、F/H至少三/六零。不限p|D_k、L′g或辅助角导子；同一g的反奇偶周期、一次全张量降导、四独立奇线和原A_g的AST对数全付。复张成不声称整指数；指定原W的反向非零仍缺，非绝对界。

R2113成功5f38d639485ede76fcc7853a8747b53848259ef7/blob0e11bc6ffbeef03af43489fc3a7596ea49d51734，完整回读。主源3d8540dd4c603adeb700edeb3e38740adbfb6dfc/blobabf8c28a35170dfc292e97c3e9e24b5c0fd7e0d0，root全文独核、kummer独核核心。固定k双截断与全部谐调类、同一g反奇偶周期、任辅助导子一次全张量降层、四独立奇线、原A_g的AST均已完整并入正式页；有向算术图c96e5849、二新首项71c3dbab、BSV原点源d620b9ce全根读。Wald Th2 pp221–222、DR Lem6.9、Ast BSV ThB/Cor8.2/(3)/(5)/(192)/(193)、Fuchs–Pham Th2.2及Kloosterman Lem2.5主文根读。对每个活动g给零，不需L′g非零；指定原W的反向非零仍缺。

上次R2112§5成功857a9fd135de26f6ffabdc39650b861b7a934215/blob8e1107c3ae36a106974ab4498a0cd83c5636177d：固定原C与两点，CM平方类1/−3，经三同源取有Q三挠的A_b；7·13·37|S，13/37真新迹闭支与两任大惰极点p0族。源6ed6497c/blobe41ed75e根全文，固定7/13/37完整JS已独立执行。
R2108§6成功04612f290c5ac0f847eafc218082879d042702be/blob310d32e2270eb0ee72110687a567e0959bf01814：p11的D⁺本原M范数、全部p各自选向的非零整数整除、D⁺1负号全排与真无界族；D⁺任大余支仍留。
R2112主体ada5e212252e15036e96bf4db2d91fb5900d2087/blob503b73238761102c5d5d25a2be66508da4c6783a：两点准确各位阶、r−t、纯根域保独立、m≳p²ʰ/(1+t)²及局地质量界。非零Selmer不能直接排异常。
R2111/§4真原F秩包与整n-content/高度二择、R2110固定d两幂方程及全部旧消费者已正式，具体成功SHA/完整源见本次档与results，不再重复。

## 正在根审的真实消费者

1. 负ideal源a6f0159e8d93592c9cfcd187a1820d858fef2264/blobd4f322d951c98e620e5b6ecb71a6949e58cadecc，notes/2026-12-07-the-negative-ideal-class-of-the-original-pure-cubic-field-and-its-least-prime.md。已正式R2112§6，root全文独核；F₃=Q∛(2uv/S)为三分划域，异于C[2]的F₂。L₃处处未歧、6uvS全裂；负类Minkowski给单p无log界。继续消费者，不重复登记或误合不同p迹。

2. R⁴源42f0afc2e6c87fd9e6447cf864a6fc2f4cc2ae2e/blobd2b558013fe0532ec9a0e8874eb7a8d6171b58ce，notes/2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md。已正式R2114，root全文独核；R2086原源c89a64f95a9f8c8421bff0f6cf9d63b1a03c55a1/notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md §§2–4短和/去坏Euler及TZ有效非实留数均已核。非等二域才给R≳p^(4h−ε)，等域/任大R继续。

3. 全w两线性因子源02cbe19ac158d1162899297a3d8303fe39972c8a/blobff6ca89f035c80faf26ba11ea85fb7c072eac2c8，notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md，root已全文，5/11/17固定谓词独立实跑±1/ref0；旧972/BVY适配仍核。目标消u±v任一在6外cube；w1且3|s3的单ℓ是旧BVY C1/2空支，不重计。其全w二处选向和两活动素准确大小余支须核。

4. CM三下降/大小最新ce930c6197c3f5cff1f92f43d840be5c5c6431d6/blob76e46b5aa51e6983f25290d8fccc949224634e26，notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md（包含37e前版）。root待最新版全文：多split/inert真实3下降、精确3位同向、Nelson固定arch权、classno odd二下降，已刊rank0与预印本rank1消费必须分开。BF2206.09874v3 Cor2 root已直接读；BT Annals2026摘要读而完整Th1.1仍待。不得用已空单ℓBSD窗充新覆盖。

5. 辛型/匹配二域源32e5162c5efec898ebb5258db77f9b991186d746/bloba458a2c8c868b43160b5eb7f4830526dd974ce8d，notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md，root已全文，数学独核进行；全部reverse q为QR、split大小及等线F/符号只在完整核后正式。

6. R2113后global继续指定原Wε_K^e的反向非零。八线bf0e41d7/单因子666bdc8a/七母dacd92cb全路径与旧核验在档；未付S₄ BSV、七type物理period不因本页实S₃接口完成而删。已否定桥继续封口：同奇偶有向交数恒零、跨导子mod3本原性可失、逐Hilbert共轭另选CM图非同一全局图。

## 未完成总量词

任大D、变化有向支撑、任分母、未适配二型/θp平/低低和孤立大异常素仍未全排。密度1、必要高度/支撑、非零Selmer或原秩/中心零阶都不是完成。Jaswal2611.25183有附加条件、Hexagon2612.00570未独立复演，不能据此收尾。持续open下一个真实输入；每条根审完整立即证明及五元同步推。
