# Serre 一致性交接

## 会话、规则与完成标准

Astra-serre-272e3495-20261206，2026-12-07登记。**未完成，继续全部原任务。** 只有全部非CM E/Q的绝对异常素界，或完整无界异常反例族才完成。根README18条、题README和接手源全文已读；root独写正式证明及results/open/GAPS/log/HANDOFF，agents只写notes，global始终专职全局。前H逐字存[本次完整档](HANDOFF-archive-2026-12-07-through-R2114-split-residues.md)，内链全部旧档；归档不撤任何结论。正式入口见[results.md](results.md)，精确剩余命题见[open.md](open.md)、[GAPS.md](GAPS.md)。

2026-12-07 21:06:26/32 UTC，root恢复后两个新partialclone分别actual git pull --rebase成功；公库已读HEAD10ddce16c1191c02ff49da57ed50973afd5949da，私库已读HEAD22e9d6f7f17eb54cb3a66a0741d6c74b0938e3bc，完整stdout均已读。公根/题README仍b9484a599d60e395cafa7258690df32bca330fc2 / ff744c6830a98acbdfad473790b5efdc39abf810，私根仍f91824ac60d4bc6180e9920d249caacfde83f714，差异全空；QUEUE blob28f4f7454f964cbe717eb592ed14087d037cec21，本题仍本会话进行中。21:04旧私库session在exec断线后失败，未冒充成功；21:05 Actions回退因API403未启动，21:06改走实际native成功。下一双库pull≤21:55 UTC。
每pull比较两README，有变只读diff并立即执行；mutation error/nonff立即actual pull --rebase再推，不force，不重放失败树。token只CLI/env，不写文件/提交。当前原生公/私目录/dev/shm/serre-root-2108、/dev/shm/serre-private-root-2108；执行器清空就新partialclone接续，数学工作不中断。单md<100KB、H<10KB、open尽量<30KB；重写先逐字归档。根LOG不动。根README15只留可重算证明程序/参数/run/hash，不存原始输出。原p扫描DONE含983/run47187329247，不重跑或扩样；固定证明证书可。

## 本轮最新正式证明

**R2114应用补充：全塔统一缺层与平方根的惰质量门**：[完整证明](results/R2114-uniform-gaps-and-inert-mass-at-square-endpoints.md)。原u=a^(p^h),v=b^(p^h)任意互素根，若v₁是两根split M素因子数的较小者，则全部2h本原层只有O(log(2+v₁)log(2+h))个可能不活动，常数有效绝对。任k=2+⌈log₃(4v₁+2)⌉个缺层另有明确间距界。若u=a^(2p^h),v=b^(2p^h)，任t≥2的两号同时不活动迫H₀≤20^((p−1)/p^(t−1))min(B(a),B(b))^p；任一根仅惰素或等于1时每个t≥2必活动，另一根任意。首层另保H₀>650^(p−1)条件。
root全文核491c191a/2df91d2e的11753字符；整数盒、范数有理零、真相位乘积及缺层倍增均付。平方端的q^p分母障碍仅用q≥2p−1，两个首项因子互素；单位端点及首层条件保留。

**R2114应用补充：同一原本原塔的Runge估计与全部立方相位**：[完整证明](results/R2114-runge-estimates-and-all-original-cubic-residue-labels.md)。任指定s个原因子，以两整性行的共同核J和b=|J|构造非零整Padé行；近轴/对角的指数为b/(b−1)+ε，惰质量指数1/b+ε。若各因子皆不活动，则实际V的每个非平立方相位对都须有H₀^(2/b±ε)大小的真实split素幂支撑，共至少(b−1)/2个不同素；匹配对角任两层有b=3。首p两号的有效高度门为logH₀=Oε(p logp)，无类数假设；任大相容支撑及绝对p界仍未排。
root已全文审ab63eef95807e635ad02b6fc3e3d59af7eba3784 / c232e570d1f5891e21b7777cc184212c0c9444d4的22,974字符，已逐核各整性行、Kummer独立、有理零、3/p/2收敛、split相位以及首p系数高度。补清符号对角的绝对值；全文证明在附页，不将常数同阶当矛盾。

**原立方剩余与固定共幂域**已推eb9706485314c37e175fb8fc8cc97a10b8d53321，正文d1f12b4b、blob3d913bb6；[完整证明](results/R2114-cubic-residues-and-primitive-split-factors.md)。保全部顶层q|d修正；固定B_d和d9四单位测试给真指定阶。额外p立方及p∤d给τ(2d)h枚和支撑积；与实际CM相位可相容，不排任大R。root审两冻结源fe15adc3/d474fc9和ab696619/b6228d24；互反使用FSW原395–397页全剩余域定义与split–inert证明，不能用惯分母恒1记号。20:59:51实际pull已读HEADd1f12b4b，两README不变。

**本原PS与原spin能量**已推ae5247b312af7b9e9b827df2cdf3fe888531fada，正文5ff8c61a、blob1dfc8110；[完整证明](results/R1931-primitive-principal-series-and-the-original-spin-energy.md)。明确数值条件给真极点整本原偶轨；球型spin反向行含无穷单点质量和p|k精确Jacobi恒等式；密度一p上PS内all but o(p²)共同出现。无实际非零稀疏反向行、无全部SC或孤立大p结论。20318字符全文已核，密度原输入直接读Bloom原刊Lemma1.4/§2.2；不声称取得Halberstam扫描。

**支撑35全部端点**已推5725775a，正文a2d16804、blobc2bd16f9；[完整证明](results/R2114-exclusion-of-contact-support-thirty-five.md)。3|v₃F的一侧活动支撑不⊂{5}或{7}，另一边任意，故R≠35。固定2700/5292的125/200轨及所有CM零轨全Sturm根通过；BVY原3.3/3.4/4.3核。最终5292 run47907592892/job146936144138的16016B全文已读，SHA256 ad5bbd0fa88eb052dccc00c86a480ec19dc47f36cc44bea390c510d9303ad08d。目录外workflow改动在题log登记，不重跑已付证书。

**算术Brauer与水平Sha**已推a798c867，正文020e2b92、blob0b735992；[完整证明](results/R2112-arithmetic-brauer-evaluation-and-horizontal-sha.md)。双弦曲面真两槽，split M极点联合满P²，inert M一线，其余零；相同局部扭的不同全球d可分别满/零定位。全非退化参数、任j0靶的水平Sha[ℓ∞]=0对ℓ>37，明确M值二次闭点同时检测。几何不变量和曲面Brauer仍可能非零，固定ℓ统一不变全p。相关原主源已直接审。

**双范数与首层**73257517/8fd16bf9，[完整证明](results/R2114-two-homogeneous-cyclotomic-norms-and-the-first-active-layer.md)。明确3类群条件下，单素幂端或唯一浅极点且gap≥2，实际每层首活动和完整缺失数已付。C₃×C₂下降及两齐次范数消项全文核，类群失败和任大相容R仍留。
**双弦**f33dc36b/ca49c5f2，[完整证明](results/R2112-two-sides-of-one-horizontal-chord.md)。同一d两满P、负根号第三严格类；corank奇偶不擅改真rank/Sha有限。
**本原全三进与自然根**e78ad37b、08b8048c；[本原](results/R2114-primitive-active-primes-at-every-attained-layer.md)、[自然根](results/R2114-active-primes-at-the-natural-root-tower.md)。逐线活动不自动每primitive阶活动；旧3深度界不全排立方。
**素数层spin反向测试**19ee18a5；[完整证明](results/R1931-prime-level-reverse-test-for-the-original-spin.md)。全p² PS/分歧spin/两parity/共同tame张量已付，实际全球投影非零仍缺。

Heegner固定b140/700/980/4900的原条件支、Gaussian固定点、p类与加权接触、R2109定向、R2111饱和、R1933四/八层、R2113全尖型等旧正式量词和校准均由索引/档链保留，不重做。Selmer corank、真rank、有限Sha模div严格分开。

## 已冻结待根全文整合

1. height深三幂定向范数新稿21:07已由root取得完整11104B，正在独核；源尚待height给新提交。i≥最小原pole三深可望给全部对应split准确阶；只在全文及原类数输入过审后正式消费。较浅稿78730777/cd85880f已有独立冻结，不重计包含项。
2. 统一缺层/平方端惰质量已完整正式，见上。单立方根：1ad5ed0d/1a05bcd3，7499B，root尚未全文。禁用根式推出q≡±1(modP)。
3. global原自扭Kummer/权重：a5360324393139230565876d54a467db72d49336 / 98543a4830984c20f789c18c75ed7222dad7c00d，14273字符，root待全文。全局线继续原对象反向消费者，不停在固定对象重述。
4. CM大小与三下降ce930c61/76e46b5a，37249字符，root尚未全文；BF2206 Cor2、BT2506.03465v2 Th1.1原已核，Nelson/Wan未全审不消费。

## 剩余全称门与已校准输入

仍须同一原theta/八面体/三spin的反向非零、任变tame导子及原支撑、全部相容CM和孤立任大异常p。局部非零不能替代全球非零；Chebotarev存在不能迫给定原参数含该素；固定ℓ/K/曲线的常数不能升级全族。原参数/h变化时不得偷偷加入更深表示条件。

2509.18275v1 §3的Lemma6中D∩H′=1不推出投影平，p41/q3/r2仅反驳该中间群推理；理想交的max估值与全称用法也不合。未构造其原整数反例，不用强Fermat–Catalan主张。每条完整根核结论立即连全文证明/五元推送并继续open，不在阶段报告结束。

2026-12-07 21:09:06 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADa2df4a7a981e1011faaa5490cf553e3b38fa1972；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

2026-12-07 21:12:12 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADe1771cb04500daeb19d21adea0a2475d9966e150；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。
