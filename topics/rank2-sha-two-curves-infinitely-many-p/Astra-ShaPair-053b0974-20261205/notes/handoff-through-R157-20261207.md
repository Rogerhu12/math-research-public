# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

固定 E137、E219，证明无穷多个研究素数 p 上至少一条通常 Sha[p∞] 有限。**首目标、后续整体 Sha 有限均未证明，持续研究。** 基域 Q、通常 Kummer 局部条件及两个原源保持题面。题面 README、私库 QUEUE 已存在，未修改；来源只读，文件仅在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。完整证明见[结果目录](results.md)，准确未决量词见[GAPS](GAPS.md)及[open](open.md)。global 专职整体审查，original 做原始角与真正 Robert/Kato 类，literature 做两原 marked/relative 几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入先接读旧会已核版本，再作增量。[文献索引](notes/literature-handoff-index-20261206.md)和[最初核查](notes/literature-status-20261205.md)保全部来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核；旧三会 HANDOFF/log/open、原六题462评论、公题交接、母题、私库19份BSD交接和路线REPORT（57da5ce4）均已接读，不重做登记结论。

现用 Castella 2204.09608v3（2026-02）Th.B/Rem.1.3.1；[AJM出版社](https://www.press.jhu.edu/journals/american-journal-mathematics)列接受日2026-02-01。两个已知 MW 点不自动给 generalized Kato 类非零。CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Pollack–Rubin/control、p进高度/derived class 均保原文前件。12月6日指定三新预印本及 Burungale–Kezuka 2612.05177 histories 未变；未核到直接支付两原 rank2 源跨 p principal 非消失的外部定理。

指定 GRH 只按实际 Lean 陈述用。Bachmann f4299ce9096c29d65393aec86c31cfbd94ba0ac7 主定理和同提交 CI axioms 仅 propext、Classical.choice、Quot.sound；分别无穷不冒作共同 split 子列或原 Robert 接口。[regulator/对数乘积核查](notes/literature-increment-integral-regulators-and-log-products-20261206.md)保 Longo–Vigni Conj3.18 前件；Hexagon Ga/Gm 抽象未冒作原椭圆高度。

Ax–Brumer在每个有限K-abelian ray field的Leopoldt已由Ferri–Johnston已刊2026 Th1.1核明；它不控制指定W的p^h整除性，h变时域亦变。见[新文献接口](notes/literature-increment-leopoldt-and-the-actual-power-test-20261207.md)。

本轮已亲读 Hsieh §3.3–3.6、Def3.3/3.5、(3.17)，Brunault–Neururer Th5.3，Castella Prop3.3.1/§4.1/Prop6.2.1/§6.2，AH pp1022–26、Prop2.4.4/Th2.4.17。R154指出compact满射过强，给真实rank≥4反例及保主ThB的支撑修复。另读Kato Astérisque295 Prop1.3原文的规范theta、同源范数和证明，继续原Robert全旧范数的真实比较。

## 已证接口

截至R154的逐项接口、方向纠错、文献/来源/同步史逐字保于[交接归档](notes/handoff-through-R154-20261207.md)，再链接全部旧归档；归档不表示缺口已闭合。

**通常 whole-primary：** e69abd5d 已纠正 cycle=V_barΠ、Weil商=VΠ；T5函数4i、push−4i，literal Φ 保留。R129/R137给两原曲所有充分大split/inert p的全深通常Sha约束。137同一c_p∈Z_p非零足给整个primary有限，大split p反向R131已证。无需unit；有限p或孤立阶无界不代无穷不同p。

**R132–146真实规范几何：** 全unary/U_ar/Legendre/μ4/两个独立标记与actual norm均保。R143两原同网和R145真速度cup未独立付c_p；R146原31+48非挠零轨的abelian点迹及χ-Albanese零，mixed Poincaré线相消仍留非恒截面。marked reference非零不代原角。

**R147–149：** 真单侧/双侧completed ray及全部old校正已付；4226f02e将原period全去χ8，17664 dyadic项与Q89真order11核。R148原mixed商genus1089、lift18487，7347bf97证明几何Hom(E1,JacD)=0，只排每个固定有界扩张。R149/894bbae1付32固定order17伴值非零，548L/Ω、36992项证书保Néron周期；不付目标rank2 central值。

**R150–152：** 401fccca给primitive p幂完整trace、两cell与ordinary全分布。b59d9601逐式识别Hsieh实际star (V8g)h[k]、对偶first family、4q_g³和全部Eσ。438cd6a5逐σ bσ=(17/28)σ(barβ)，3312原态/142维/5376 norm证书；exact tame Hecke投影和ordinary congruence unit相对density1保原整series理想。原augmentation阶未定。

**R151：** a94d849a给真137最高角在固定T+的单残数，完整theta frame、34分支及top分母全保，Q73 degree5000核。b4456e8d将两原H同标记，C²后固定dlog、实际conormal [2^42 barδ73/u]、整数权Weil乘积全付；旧零轨g(D*)=(2^22·17/12)^4固定并被augmentation消掉。原角仍未独立评值。

**R153（79e13473）：** 实际twisted Robert类与逐σ真实diagonal类在同一global reversed Selmer给 c_a=u·T·Zσ；u是char0 augmentation DVR unit，保两regulator和Katz约定比。局部H⁰/H²零付H¹自由及W₂ basechange，global loc单射升恒等式。sp(c_a/S)=u(0)T′κ；不除T′，不需compact控制满射。

**R154（6045b71a）：** compact自然单射，余核为Selmer-complex H²[S]。29274曲线四实际点/六square-class行给rank≥4，故big relaxed rank1不满射到finite reversed Selmer。Theorem B所需的离散控制与char支撑等价仍成立，不从length推Jordan块数。

**R155：** 原integral导类z的mod p^h全Mackey权为W=∏(γ^iU)^−i，U保旧全范数及ρ*逆twist。唯一r满足NormU=r^m，Hilbert90 γd/d=r/U下降V=W/d^m到单侧F0=K(E[bar𝔭^h])；全层幂检验存在h非平凡 iff 原usual primary有限。F0度≤φ(p^h)，未称输入高度有界。V在p局部为幂、外p为virtual unit，扩μ_m给unramified split-p Kummer类，可能平凡。

**R155 Miller补篇：** 在原固定P、P′及primitive局部log核上，z=b_p(l_{P′}P−l_P P′)，全h的V精确等于两真实Miller值相应幂。b_p非零 iff c_p非零，未把比值当固定数。Hilbert90二次差分检验及inert辅助处两指定p次根的差异式已付，原global根r不可丢。

**R156：** 指定odd Gaussian lift的完整原截面在E²通过M†M=2QI和barπ双轴trace降到固定L^(2d)⊠L^(2d)；原H是其(O,O)值。theta群正交付统一复范数，relative duality integral trace付barπ分母，固定格内实际全截面有限。未将usual局部条件搬到新mark，未称不同lift在新mark相同。

**R157：** AH Θ与Kato θ_d^12经divisor及leading term精确同一；完整kerε旧norm保留。全h实际norm分成p−1个非坐标p同源，权为−a^−1 log_(1+p)(1+pb/a)。h1 Radon恒等把它再分成真正nonbacktracking第二同源的一列Gauss单位，未造替代source。Sah保证F×/p^h→L×/p^h注入；lower Euler及其唯一global根亦付。非幂仍未证。

**R157固定函数补篇：** 真旧packet P_{a,b}=χ(a)χ(b)J+aC+bD全p不变，Dold=Σ([-P]−[P])给唯一g∈K(E137)×、g(O)=1。完整原W=W(g)^{6d(d−1)} mod p^h，固定指数为unit；旧norm只做一次。g=A(−w)/A(w)，w=y/x、deg A=9248；g²精确为一个degree2函数的两137轴Legendre平移乘积。仍需其指定带权norm非幂。

**R156固定标记补篇：** 原两H用同一固定121点X([11]Y)=X(P)的Lagrange trace恢复；另以真实P、T=[i]P′的[21] fibres及各自唯一residue differential给有向441²点完整重现式，无须T/−T平均。全sum仍读原(O,O)，未等同R113随Q变Miller比。

## 新来源归先

[上轮来源](notes/source-increment-heights-total-length-fixed37-and-ray-symbols-20261206.md)：私957/R365保finite-primary前件，R367付全长2v_p(c_p)，R368付fixed37；公7c95/R1任意ε变更未保原moving norm。root全文已读。

[四份R1](notes/source-increment-old-scalar-all-depth-rigidity-and-mixed-centres-20261207.md)：1c92/0a24bf80实际monic old scalar非挠和未校准prime支持；4cb7/4a01fa5c原全深positive-density⇒唯一sign harmonic约束，density1⇒精确值；b26e/abbf14d0有限Frobenius模型需全marked division；bc7a/ef2653a3排固定纯torsion再abelian Kummer。均未排实际mixed relative/增深信息，未供无穷成功p。

## 当前继续与规则同步

继续原Robert导类的固定两点Miller值、全部非坐标同源范数、两原二维完整theta及marked evaluation；须对真实原类付跨p非幂，series非恒0不代原点非零。HANDOFF持续更新，达标前不收尾。

重连清空/tmp后，小文本R153/R154已按规则经CAS补交；00:40:57私库新partial clone actual pull至ae7ef921，reflog回执及根blob已核；公库新partial clone actual pull至ed5a2928，根/题面同，本会缓存与远端已衔接。API不算actual pull。每次actual pull立刻比较README，非快进立刻pull --rebase再推、不force，至少每小时。只写本会目录，令牌只临时CLI。HANDOFF<10KB、单MD<100KB、活跃log每条≤5行。

- public_read_commit: 68b13dbd91e72156cce1dd7f36bfa8688adc9146
- private_read_commit: ae7ef9212ecd0bdfc499e90f828153f3d469c443
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714
