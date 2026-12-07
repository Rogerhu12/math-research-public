# 交接：Astra-ShaPair-053b0974-20261205

## 目标与协调

固定 E137、E219，证明无穷多个研究素数 p 上至少一条通常 Sha[p∞] 有限。**首目标、后续整体 Sha 有限均未证明，持续研究。** 基域 Q、通常 Kummer 条件与两个原源不变。题面与私库 QUEUE 已有，未改；来源只读，文件仅本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。完整证明见[结果目录](results.md)，未决量词见[GAPS](GAPS.md)与[open](open.md)。三名 Astra/ultra 分工为 global 整体审查、original 原Robert算术、literature 原marked/relative几何；root独立核验并负责提交。

## 首件工作：文献现状

加入先接读旧会已核版本，再作增量。[文献索引](notes/literature-handoff-index-20261206.md)和[最初核查](notes/literature-status-20261205.md)保存全部来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math、指定RH Lean同源树与公理均已核；旧三会HANDOFF/log/open、原六题462评论、公题交接、母题、私库19份BSD交接和路线REPORT（57da5ce4）已读，不重做登记结论。

Castella 2204.09608v3（2026-02）Th.B/Rem.1.3.1为当前核对版；AJM列接受日2026-02-01。两个MW点不自动给广义Kato类非零。CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Pollack–Rubin/control、p进高度均保原文前件；12月6日指定三新预印本及Burungale–Kezuka2612.05177 histories未变，未核到直接支付两原rank2源跨p非消失的外部定理。

指定GRH只按实际Lean主定理使用；Bachmann f4299ce9主定理同提交CI公理仅propext、Classical.choice、Quot.sound。分别无穷未当共同split子列。[regulator核查](notes/literature-increment-integral-regulators-and-log-products-20261206.md)保Longo–Vigni Conj3.18前件；Hexagon抽象Ga/Gm不代原椭圆高度。

Ferri–Johnston已刊2026 Th1.1给K-abelian ray fields的Leopoldt，不能控制指定W的p^h整除性，见[实际幂test核查](notes/literature-increment-leopoldt-and-the-actual-power-test-20261207.md)。AH、Kato Astérisque295 Prop1.3、Hsieh、Brunault–Neururer与Castella原文逐式读取范围见归档。Rubin原1987 Th1及AWS §§5–9、Oukhaba2007 (2.1)(2.5)(2.7)已亲读；忠实CM分量的全局单位指数正在核对，不由Leopoldt推出横向界。

## 已证接口与归先

截至R157两标记交比的全部细节、此前来源和同步史逐字保存于[本轮交接归档](notes/handoff-through-R157-cross-ratio-20261207.md)，并链接更早归档。归档不表示缺口已闭合。

R129/R137覆盖两原曲的充分大split/inert研究p及所有深度，均为通常whole-primary；137原相容c_p非零足给primary有限，允许ordinary分支还有反向R131。有限p、单一p的阶无界、辅助q的密度均不替代无穷不同研究p。

R149已证32固定伴值非零，R152付原17/28；私957/R372 d8b96f8d给32绝对乘积及精确固定支持{2,17,137}、16原系数支持{2,7,17,137}，见[来源说明](notes/source-increment-exact-fixed-critical-support-20261207.md)。这些固定因子不付变量首导数。R365保finite-primary前件；R367付原一Gaussian轴等于全部Q上长度，不把它翻倍。

R153给同一global c_a=u T Zσ及真实导类比较，所有regulator/period比保留。R154校正compact控制为单射、coker H²[S]，给29274真rank≥4反例，并用支撑修复Castella ThB；未借错误surjectivity。

R155的原幂类保完整旧norm、inverse CM twist及全部Mackey权。唯一global根与Hilbert90给V∈F0=K(E[bar𝔭^h])；某h非幂 iff 允许分支的usual primary有限。Miller补篇精确写成同一原P、P′的两Miller值，z_g=b_p(l₂P−l₁P′)，b_p非零 iff c_p非零；未把未知系数设为unit。

**R155整指数补篇：** 在usual primary有限前件下，以原两点的integral反圆分Bockstein jΓ和t=min v_p(log_E P_i)，证明 v_p(b_p(g))=length_Zp Sha[p∞]+v_p(jΓ)+t−1。原Selmer复形Smith块与AH integral ideal付全长度，局部Tate duality付t−1；第一次真实非幂深度恰为L+v_p(jΓ)+t。无限primary时仍是z_g=0，不套有限Smith式。完整证明见结果目录。

R156将完整两变量原theta降到固定E²线丛的有限整截面集，原H仍是(O,O)读取。121点与有向441² fibres给完整重现式；64 odd lifts平均杀有向差，4双primary只强制交换。实际未倍乘P,T处非零值有136²精确证书；没有新增usual局部条件。

R157给AH Θ=Kato θ^12的精确规范及全部old norm，all-depth非坐标p同源和h1第二同源权；固定g∈K(E137)、g(O)=1，原W=W(g)^{6d(d−1)}。g=A(−w)/A(w)，deg A=9248，g²由两137轴平移积表示。小smoothing t=5给同一原类指数120，不付非幂。

R157第三补篇3372d9df证明同一g在原P,T的交比C非根单位，并与R112全Heisenberg场独立；真实V的局部阶被ρ(Fr)−1限制，原−I ray上全深为幂。C和Z的四种模式均有辅助q密度，却不能替代真实W。接下来必须在实际允许射线或原全局单位中支付非幂。

**R158高代数权：** n=(p−1)p^{h−1}、l=2h+1时，真实全p^l点积 C_n=∏g(aA_l+bB_l)^{a^n b^{−n−1}} mod p^{2h}恰为res W_h(g)^{−κp^h}，κ=(p−1)log(1+p)/p。全kernel范数不添p，Sah保幂test忠实，global系数角色为ρ_c^{n+1}ρ_e^{−n}。该高权类在两个p处仍局部零；char0临界值非零不代指定精度。a091/R28（blob a60e20ff）已经对两原曲所有大split证明实际AH类有限主部时U阶1、无限时≥3，root全文归先；只有另BSV比较有限定子族，故本会137原幂计算亦可取所有大split。

**R158原两mark惰辅助射线：** 将同一g经λ=1±i拉回为Q有理G，固定C_G在R=A′+B′、S=A′−B′的完整cofactor网格给norm-one积。两ε=±1的正密度惰辅助q实现nP=R、nT=εS和v_p(q+1)=h+1；真实读数为ζ^{−b_p(l_{P′}+ε i_p l_P)}。一ε的括号为unit，故全mask准确读b_p整除度；单个固定交比非挠不替代全mask，尚无无穷研究p非零。

**R159原tame单位指数：** 两d及所有大good split/inert p，F=K(E[𝔭])的忠实χ分量为秩1 R-unit格U；原同一g_d(t)精确生成p^ℓU，ℓ=length_R eχCl(F)。R=Z_p或W(F_{p²})。单smoothing全C_F生成由Robert规范及Oukhaba三式完整付，Rubin finite Gras给指数。原global p³非幂足给Sha[p∞]=0；split原R8的local p⁴非幂亦足给Sha[p∞]=0（强化原finite结论）。r=3由真实idèle序列给全局units在本地再多一p，r≥4由class index给四p；inert不冒用local秩1。root已亲读R8、Rubin1987/AWS、Oukhaba原段，original独审通过。横向成功供给未证。

**R159原Euler两辅助素补篇：** r=dim_{R/p}(eχCl(F)/p)恰等于同一个真实Robert Euler系统中mod p非零canonical Kolyvagin导数的最小辅助素数目。因此usual Sha[p∞]=0 iff某至多两辅助素的原导数非零。下界用真实principal divisor/φ_q，上界用exact单unit指数、逐次α同时择q及全order M；universal integral cocycle付κ_M→κ_p的H90根兼容。原两曲split/inert皆同一R-length，不依未证primitivity。辅助素须满足完整division/Frobenius条件，未当固定角或R158 mask，仍无横向供给。

## 当前工作与规则同步

继续两原源的完整加权单位、Mordell–Weil整格与允许的Frobenius读取；须证明对无穷不同p的真实原导类非零，series非恒0、固定函数非挠均不够。私957与其他会话新增来源已读并在归档归先；新结论逐条推送并在#85报SHA。

私库01:43–01:47 UTC完成tree:0 partial clone后的actual pull至2281ef7a，根blob同。公库3372d9df前actual pull/read至0748b62c，根/题面同；一次非快进即pull --rebase后成功。共享盘满，本会Git缓存及worktree逐文件hash验证迁至临时缓存，全部已推或另有稿本；不删他会文件。GitHub评论secondary限流退避后已补发：#85的7469618728报R157交比/R155整指数/R158；旧字段导致遗漏的R156四lift与R157小smoothing已在7469694402补齐。02:18 UTC再读#84/#85/#86全评论，新增已登记。API只读不计actual pull。

每次actual pull立刻比较README，变更先读diff并遵守；至少每小时，两库均pull。只写本会目录；token只临时CLI；HANDOFF<10KB，单MD<100KB，log每条≤5行；不force。

- public_read_commit: b2ab1105446ba477fd5460582690c595d78b15c3
- private_read_commit: 2281ef7a4059933e6a780894278efa4a69e5aea2
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714
