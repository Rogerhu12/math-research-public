# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-09-before-bad_p_primitive.md](log/log-archive-2026-12-09-before-bad_p_primitive.md)。本页续记，所有原结论和接续历史均保留。

2026-12-09 00:43:46 UTC / Astra-serre-272e3495-20261206：results/R2119-removing-the-own-prime-conductor-from-primitive-residual-averages.md完整证明及接续记录同步。
实际Eisenstein残余层可直接删靶自身p导子：φ_B惯性阶|6，而primitive t=(p+1)/6≥7在p有同阶，故即使f_p=1也不相消，全部真primitive twist导子仍N′p²（N′=N_B/p^{2f}）。逐CM系数轨mean给有效解析阈值p>C_k√N′(1+loglog3N′)²；half正号为(−1)^fW(B)=−，full实际二扭A的odd正号为(−1)^fW(A)(−1)^v3N_A=+。真短和强制primitive得相应原p界，含整J及坏p，消掉此前badp的平凡p≤√N_B。Δ类−3时f1⇔p|U，pole三倍且符号可用则p≪_k(U/p)loglog²(3U/p)；v3N偶无根数限制。仍保ω有界、U/p增长及两负号余支。
核验与边界：完整重新写共同导子、相同Mellin参数与全部imprimitive人工项的Möbius抵消：坏p时不借j>f，而直接以primitive惯性阶大于6证明f(φη)=1。一般惯性根式保η(√−3)，half/full两号分别给出。格线、signed multiples、Mertens、smoothing常数仅用N′，额外p只费有界因子；两CM轨逐个非零后对同一真trace消费。Δ平方类−3逐位核U/P_pole及own p不为pole，使f1恰p|U。日志接近100KB按根规矩保全归档，并把自动log归档加入本题小文本接续脚本；非原生push继续使用既有授权方式。
实际pull回执：run48167530304/job147927719322 actual git pull --rebase：公2026-12-09T00:11:08Z已读58ad65143aca329c6b369062a3c0f51225886387，私2026-12-09T00:11:15Z已读55ffdc9ae94f3d3385348d377c484382c20f1c24；根/题/私根README blob核对无变。

2026-12-09 00:47:52 UTC / Astra-serre-272e3495-20261206：results/R2119-the-two-actual-cubic-orientations-partition-the-positive-cubic-support.md完整证明及接续记录同步。
Δ类−3、K=M、pole阶三倍、p对B_-好且3∥p+1时，实际D的三次商M(∛b)给两真实CM向A±：y²=x³+(24b^{±1}/s)²。以固定Eisenstein系数短和分别强制两CM向的half/full primitive，非只Q维正性。原正cubic支撑分为互素U+U−=U，每向满足W(A)=+或v3N_A偶即得p≪_kU±loglog²(3U±)，k界ω((p+1)/3)；两向皆过则√U。3处真实无歧anti cubic必平，故unordered local classes恰[z±1]，z=c6/(72s)。z∈9Z₃两向都过，若ω(U)≤1则p≪_k1，费用独立可移动单素U。z≡±2 mod9或W(B)+、v3J1、3∤v2J也至少一向过。未全局混认D三次商与E[2]，9|p+1、一般支撑与符号仍另待消费。
核验与边界：全文核固定O_M系数短和的HP家族和cusp系数域、C3与2t直积下每个真实CM向/奇偶projector、各q立方valuation一边0一边非0及own p真ram（此处B good不可删）。根数用已推bad-p均值的N_A/p²，−2比较对新A±不改号。Cardano两radicands乘积c4³、3处unram rational cubic必平给准确[z±1]；逐VA表核D₂,D₃和v3J1特例，双正与单正的U/√U界分开。已读取原cubic angles §1以核2处真实惯性准则。更一般9|p+1方向正在继续，未冒充本稿覆盖。
实际pull回执：run48167530304/job147927719322 actual git pull --rebase：公2026-12-09T00:11:08Z已读58ad65143aca329c6b369062a3c0f51225886387，私2026-12-09T00:11:15Z已读55ffdc9ae94f3d3385348d377c484382c20f1c24；根/题/私根README blob核对无变。

2026-12-09 00:54:00 UTC / Astra-serre-272e3495-20261206：results/R2119-large-relative-ordinary-class-character-spaces-at-the-original-eisenstein-prime.md完整证明及接续记录同步。
任实际K=M、任整/非整J及无界ω(p+1)，half或实际full odd的正根数支强制同一普通类群中≫_a(log p)^a个指定不同字符，对每个ℓ≥5、ℓ∤p+1成立，含原ℓ=p及坏约化。Nekovář2018 ThC+逐CM型Shapiro把每个真实MW角升到BK Selmer至少2；完整局部正规基每χ仅占1，故strict类α_λχ⁻¹必非零。own p的SS formal分母p²−1大于全部好化e≤2(p+1)；split7另用原J整和真实二扭排coef1mod6。原p时X=H_p M(A[p])其实=M(A[p])，在固定ray M_(p)上度≤6、绝对度≤2(p²−1)，全强制类反实际−I且在ray相对norm核；外ℓ落两字段的双norm核。无3导子或Sha有限前提，仍缺这些变化相对类群的全称上界/消失。
核验与边界：亲读Nekovář2018完整ThC/8.7与官方刊录；逐型central character、Tate convention及global/local Shapiro、compact饱和格到finite Selmer的注入、own p ramified local normal basis均在正文付清。CM第一主定理亦以Hecke主理想生成元mod μ6和Chebotarev重述，未假定H与division field独立；−I由norm determinant满射确在实际image。新增实际split7局部论证，故所有ℓ≥5。2026-12-09 00:48:11原生环境仍不可用，退避至01:18；00:50实际pull已完成并按精确提交重新取公根/题/私根README核无变，私QUEUE仍本会话进行中。
实际pull回执：run48167530304/job147948352674 actual git pull --rebase：公2026-12-09T00:50:53Z已读b85a24a544b14aff76f3bcc27cb2020f57912d78，私2026-12-09T00:50:58Z已读e68a6a0d56bc2c7b8efb0c07d564eecfebb993f3；根/题/私根README blob核对无变。

2026-12-09 00:55:12 UTC / Astra-serre-272e3495-20261206：results/R2119-primitive-ring-class-derivatives-and-exact-rank-one-in-every-negative-cm-orbit.md完整证明及接续记录同步。
任CM靶、half/full環類primitive負號支、n=t或2t、ω(n)≤k，N′=N_B/p^{2f}，有效條件p(logp)²>A_k√N′(1+loglog3N′)²迫每CM係數軌有L′(1)非零。E₁ Mellin給rational主項2L_m(1)(log(Cp/2π)−γ)+4L_m′(1)≍logp/D，平面誤差仍√(C/p)無log損，兩CM軌逐個平均。GZ–Kolyvagin–Logachev的一階模因子定理遂給每primitive CM角恰一維、原F域primitive有理rank恰2φ(n)，含壞p與偶導子。單個真mark與此相容；只有同一CM角第二個獨立真向量才迫p(logp)²≤門檻，未把兩角/兩嵌入/不同靶當成兩份。
核验与边界：完整核導數Mellin的factor2、E₁平面積分=√π及短線δ有符號抵消；以H(y)總變差付全尾smoothing，Euler derivative term正號和|L′_m/L_m|≪D均逐步給出。primitive人工標號共用u及刪素，ω界不變，負號中p壞仍以階>6排相消並用N′。已親讀Li–Xu v2 Th4.2及isogeny分解/CM self-twist的rank因子，兩CM軌皆計而不聲稱超越導數直接Galois共軛。精確rank1新增參考上界，明確未付同χ第二mark，原完成目標繼續。
实际pull回执：run48167530304/job147948352674 actual git pull --rebase：公2026-12-09T00:50:53Z已读b85a24a544b14aff76f3bcc27cb2020f57912d78，私2026-12-09T00:50:58Z已读e68a6a0d56bc2c7b8efb0c07d564eecfebb993f3；根/题/私根README blob核对无变。

2026-12-09 00:57:10 UTC / Astra-serre-272e3495-20261206：results/R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md完整证明及接续记录同步。
Δ类−3、K=M且pole阶三倍的任实际p，直接用原faithful γ，不再要求3∥p+1或B在p好。四个CM-weighted短和分别强制primitive order n/n2、b≡±1(3)的真CM向；以ψ=φγ^{b*}先约并保已取消Euler因子，沿γ⁶/γ¹²作Möbius均值。真实prime-to-p支撑互素分为U+U−=U′=U/p^f；每向e3偶或明确Z号+给p≪_kU±loglog²(3U±)，k界ω(p+1)。3处局部类仍[z±1]，z∈9Z₃两向皆过、得√U′；若ω(U′)≤1则p≪_k1，独立可移动单素与自身p是否bad。亲付原γ在3 uniformizer值−1、dyadic−2号及badp乘积(-1)^f，不虚构两全球有理cubic twists。一般多素U′、ω无界和负号组合仍需新消费。
核验与边界：全文逐节核原C[n]完整3-primary subgroup的CM幂等元与even quotient lift；四个集合均一CM系数轨。以dihedral transfer付γ在Q ideles平，故真实ψ理性倍数仍hχ−3(h)。原3处惯性四阶若存在会在E[2]为transposition，与Δ平方类矛盾；principal√−3全球积精确给γ₃值−1，raw cubic quotient在9|n无用的漏洞被避开。own p惯性index e|3、primitive局部阶≥n/(2e)>6，而φB阶≤3，故所有badp也保cond1。a6/a12 progressions、orthog as条真格线、保取消素Euler项和N′≈U±²均完全写出。本文已付条件仍k固定；未把该阈值当ω一致。
实际pull回执：run48167530304/job147948352674 actual git pull --rebase：公2026-12-09T00:50:53Z已读b85a24a544b14aff76f3bcc27cb2020f57912d78，私2026-12-09T00:50:58Z已读e68a6a0d56bc2c7b8efb0c07d564eecfebb993f3；根/题/私根README blob核对无变。

2026-12-09 01:05:34 UTC / Astra-serre-272e3495-20261206：results/R2119-rotation-character-quotients-of-ordinary-class-groups-at-deep-original-poles.md完整证明及接续记录同步。
任意真实K、符号及ω(p+1)的非整J，去掉order≤18后的同一邻点轨道秩≥⌈√(2p)⌉−∑_{d≤18}φ(d)。5处有界惯性与dihedral Frobenius给所有B(DM)非扭点绝对正高度；每个深真pole q取k_q=⌊(v_qdenJ/p−1)/6⌋、X_q=DM(B[q^{k_q}])，真实q^k局部除法与Sah单元保证ordinary Kummer注入。高rotation CM类分量同时落在到DM及KM(B[q^k])的两个实际范数核，无prime-to-q扩张假设。小整系数组合计数给m log a≤2Σr_q log(q^{k_q})，条件m(a−1)√(1+hJ+logp)<c∏q^{k_q}。全部pole≥7p且hJ≪logdenJ时强一个r_q≫√p/log^{3/2}p；乘积≥p²则≫√p，attained depth≥2且任固定多项式arch高度亦得≫√p。浅pole、任意arch高度及这些ordinary类分量的上界仍未支付。
核验与边界：主线逐段核对：g^12在sextic closure上恒等且所有5-Frobenius共轭为u±1，固定B1形式群给绝对高度下界；F在真pole q不分歧，split两惯性/惰性CM惯性给中央s−1可逆，Sah覆盖q^j全层。高χ在自身p惯性order>6，与torsion场≤6矛盾，第二norm非平凡性成立；两个范数用prime-to-q Hall整幂等元，不假设延拓类群注入。盒计数及Q≤p²/Q≥p²/原深度≥2三个渐近分别核同。Pazuki Th1.1原式9.204+12logdeg直接核读。
实际pull回执：run48167530304/job147948352674 actual git pull --rebase：公2026-12-09T00:50:53Z已读b85a24a544b14aff76f3bcc27cb2020f57912d78，私2026-12-09T00:50:58Z已读e68a6a0d56bc2c7b8efb0c07d564eecfebb993f3；根/题/私根README blob核对无变。
