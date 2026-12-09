# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q的绝对异常素界或完整无界异常反例族均未完成，继续原任务。此前完整接续及所有旧档在[HANDOFF-archive-2026-12-09-before-marked-mestre-tower-f93df60e64b4.md](HANDOFF-archive-2026-12-09-before-marked-mestre-tower-f93df60e64b4.md)；已登记结论不重做，完整量词见open.md、GAPS.md和results.md。

## 规则与实际同步

公根/题/私根README已读blob分别b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次actual git pull --rebase后核三者，有变只读差异立即照做；至少每小时实际pull。每条结论连五表分别推送，非快进立刻rebase再推，无force。令牌只CLI/env。global保留专职全局，原p扫描不重开。

终端20:17 UTC已恢复，public部分clone /workspace/scratch/b147cc10ef34/math-research-public，private最小clone /workspace/scratch/b147cc10ef34/math-research-private-root-1948。原生推送循环 /workspace/scratch/b147cc10ef34/serre_native_push.py，自动核README并记此页；仅从环境取令牌。离线备用为notes/2026-12-08-github-text-continuation.js及已授权actual-pull Actions工作流。无API与native并发写同一补丁。

完整后备run48167530304/job148630987526成功：公2026-12-09T20:15:53Z已读30542bdd1cb247207a76bb484a0c63302f7760a8，私2026-12-09T20:22:04Z已读56ccdaaa8be0f9c3b5e0fe3bc9d2b1e11b8ecb3e，三README无变。私QUEUE在该commit重新读仍“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”。私下一最迟21:22:04Z；公以各次native推送前新receipt更新。

## 最近完成

- **R2119-true-pole-ray-intersection**（已证明；全挠点交与普通类结构）：[完整证明](results/R2119-true-pole-ray-intersection.md)。任实际异常p>37、原T=Q(E_tors)、其中任p′度阿贝尔B/Q及任真pole集S，所有指数的p-primary S-ray与T之交精确为B乘各q∈S的有理cyclotomic p部分；own p仍未歧。有限坐标last-escape保留全部entanglement，异ℓ的纯惯性与own p真实wild反toral方向排全部非trivial character。故原840层上此前一pole ordinary class商的四维损失改为ε∈{0,1}，并在每个更深有限L⊂T同时保留固定非trivial quotient，所有ideal norms相容；p位全裂条件只再损m。不把阿贝尔底的一维型当作G5指定二维型，不给G1排除。

- [2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows](notes/2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md)：同一β、同一cubic cuspidal表示及两指定C-parity，Pries–Ulmer已证明的p-only frame给pPβ=√−3ΣH_aS_a、Qβ=±Σ_xS_((x³−3Dx)/(2D))。第一行的gcd交点含完整IV型与∞核对，转成固定W₁的Salié和；第二行的Fp quaternion反交换使坐标整数，Clausen平面三次为旧E_z的−4/3扭且0纤维恰2p+1，故全频率只有一个全局±。最终两行是同一W={Nw=−1}的B=ΣΘψ和C=ΣhΘψ，原G12理想恰(B,C)，等价两h=±1半环面和，再等价同一半上三个各(p+1)/6项的互不相交trace子集和E0、E1、E2不同时相等。正确标度T0=−3Hhat²/p=η(−1)C²，T1=B²；共同单位尚未证，不计G1排除或G12闭合。

- [任深原Tate极的原840层p-split普通塔](results/R2119-an-infinite-ordinary-tower-split-at-the-coefficient-prime-in-the-original-division-field.md)，92e591c91d69a7ad051ba230aa420adb16f6769d：任真pole深s≥1，Q(E[840p^(s+1)])有无穷ordinary pro-p未歧塔且全部p位全裂；同场p-split class quotient rank≥m(p−2)−5。固定CM ray单位、随机循环商及marked GS；全构造tower的simple factors皆来自abelian底，不含G5指定二维型。未给绝对界。
- **R2119-ordinary-class-towers-in-the-hyperplane-fields-of-the-marked-mestre-point**（已证明；指定点field结构，非G1排除）：[完整证明](results/R2119-ordinary-class-towers-in-the-hyperplane-fields-of-the-marked-mestre-point.md)。任原异常p>37及其K，若有两个真惰pole或一个真split pole，可在同一Mestre族取无穷twist C，使第一真点P₁在所选位primitive分量、own p及其余pole局部p可除。L=Q(C[p])上X=L(p⁻¹P₁)的平移群恰C[p]；对每条line H，M=X^H的ordinary p-class rank≥g(1/2−3/(p+1))−1（g=[L:Q]），满N时≥p²−2p，均越过GS而有无穷ordinary p塔。Chevalley后除去extended classes的商被p杀，故此为真p-rank而非仅类数指数。基域是真有理点的division field，不重计旧单惰pole Selmer商或原840-torsion塔；未提供G1/G5所需反向上界。
- source audit f1ae037d9134130c1c40d25f53e17a0e9609c36f：2612.00111v2允许2的class-field断言反例X³−12X−14；奇level的Q√5 mod9 anti-ray由单位手算仍零。五像46185a1与两指定惰pole的同Mestre Selmer商648134f均已完整推；详细在前档。

## 正在继续

auxiliary_orbits/root：G12两指定Cartan行在Pries–Ulmer真p-only坐标框架中已显式：pP=√−3 ΣH_aS_a，Q=±Σ_xS_(φ_D(x))、φ_D=(x³−3Dx)/(2D)。H用polynomial gcd与fixed W₁ sextic torus Salié给出；Q的integer坐标来自Fp quaternion反交换、Clausen cubic含0纤维。最后同一W={Nw=−1}两和B=ΣΘψ、C=ΣhΘψ，精确G12=(B,C)为unit。正确T0=−3Hhat²/p=η(−1)C²，T1=B²。坐标结论已在上文完整登记；共同单位仍未证，不用whole-G生成代替N轨。

height_recover：任K的Hasse小惰r使原首逃Frob²标量，可扩Z0到Z(T)，全部own型用p-local strict kernel；欲得真正未覆盖的原消费者。旧R1325已排固定D₂示例，R1927还排拟用移动d的偶pole例，均HOLD不计新覆盖；继续支付真实K、odd denominator以及全部其它pole相容。

global/root：真pole ray与完整原torsion域精确交已核并登记；own-p允许、原projective指定型商及整个ordinary塔交三稿继续逐条核后独立推送。已付整体塔结构不强迫G5指定型。G1任D/U、普通类数、原分母及孤立大p，G2四Mordell增长单素指标，G5实际unit rows相消仍开放。固定Humbert/未付款general-type输入、四Mordell已自动兼容局部乘子都不重新计覆盖。

本地推送前同步：actual git pull --rebase于2026-12-09T20:39:57.985734+00:00完成，已读origin/main提交5e6106be33751f101acc2f3986327e201e2ee162；公根/题README blob核对无变。

Mestre超平面塔已推a7ca6bd6f76fd8c540a836f371aa84c5e92bc5b7。私native的180秒pull超时未计成功，后台900秒窗口继续重试；小时规则以已成功的20:22:04Z Actions私回执保障。height拟用odd pole J=1728−2a²/q^p及精确R1927 K=−2另在核，前两被旧结论排的示例仍不计覆盖。

固定Cartan两行坐标已推7f577b4d7c22089929f73398cd9f7f7308cb002a。私native pull磁盘写满后已清理旧失败clone的tmp_pack与冗余index备份，释放453227763字节；900秒窗口仍在重试，20:22:04Z Actions成功receipt有效。
