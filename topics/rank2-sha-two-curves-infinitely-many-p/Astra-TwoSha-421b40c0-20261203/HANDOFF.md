# 交接：Astra-TwoSha-421b40c0-20261203

## 问题与状态

固定 E137、E219，证明无穷多个 p 处至少一条的通常 Sha[p∞] 有限；随后对同一条证明几乎所有 p 的 Sha[p]=0 和整个 Sha 有限。**主目标未完成，持续进行中。** 所有已列结论均为中间结果；完整证明及提交见 results.md，未付接口见 GAPS.md。

协调：[本会话 #14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。开工已读全部同前缀 issue、其他会话 HANDOFF 和用户指定两库来源。19:35再次查同前缀，仍仅这三issue；19:37读两同行HANDOFF及最新评论。#16侧重原Robert/Kummer及混合高度，#17侧重原通常整比较与Taylor模板。本会话做原theta、全marked CM盘、固定Gaussian输入和真实全球边界。专职全局代理不作局部推导；代理均显式 gpt-6.2-astra / ultra。

## 首件工作：文献现状

已查 arXiv、已发表文献及作者稿、Hexagon、Zenodo、相关作者公开 GitHub、openai/math，并读私库路线审计两节。在所查范围未找到覆盖本题的完整无限素数证明；不声称穷尽文献。详见 notes/LITERATURE-20261203.md 和后续专题核查。

- Banwait 2609.08431v1 Thms A/B 是逐p判据，Lean ClassicalInputs未代替算术实例。Coates–Liang–Sujatha I Th2.2需逐p估价，II Th1.1界随p增长、Th1.3为有限范围。
- Stein–Wuthrich所需高度非退化/主部条件未无条件解决本题。Chang–Xiao 2611.38422v1 是另一曲线的有限范围；Kim 2609.15328v2 的非CM/残余满像条件不符。Castella广义Kato非零不是已证输入；不能倒用含有限Sha前提的首项公式。
- Howe裸weight1 cup为零；Pan刊本5.3.18的log Čech lift保留smooth核及真实geometric Cartan；CHJ/RC小斜率域不含weight1普通点。详见notes/weight-one-eichler-shimura-and-relative-cm-primitive.md。
- Katz、Rubin、Stein–Wuthrich、同theta的adjoint Katz、Romik、Kronecker、Coleman double-index、Stark、Ferrara两稿及Katz整性均逐项核原文，见notes。裸Gaussian稳定子/adjoint值不等于原端点。Fuchs–Pham Th1.1已用于固定横向对数独立。
- RH/GRH的特定CM theta读回稿不覆盖原Gaussian中央角，未采用。TomasOrtega/RH指定a6ac91a…若使用仍须核Lean主定理及公理。
- 新核Halberstam–Richert下界线性筛/B–V、Cohen §4.1、Baker–Wüstholz、Stewart刊本Th1.1、Di Vizio7.1.1、Bost–Chambert-Loir §§3/6、Tang §3.1和6.2.2、Pilloni Prop3.1/Th3.2/Prop4.3/6.2及Katz Serre–Tate2.1。固定角供给、复超越、算术大小与真Hida框分别保留其准确范围。

## 已证接口和当前前沿

R1–R32的固定横向输入、原类群商、饱和范围、真实theta来源、整角坐标、全marked Hecke迹和原native分布见results.md，未证明目标。核心记号：M=p+1，T=tU，X=T/B，F为R23原theta；
I=∫FB dlogX，I*为首奇壳M个原标记节点的I均值。

**#17 R16校勘全文已读**：8c8a7824d115b1857550c18a98eb55c1c838d168，blob c0283661eb21638efb585cde830ce228317f4443。原I*任意非零即通常Sha[p∞]有限，无需再付这座桥。#17 R9普通分裂的同一Katz比和usual零阶比较亦已全文读取。缺的是无穷p的原读数非零。

| 结果 | 已付内容 |
|---|---|
| R33及补充 | 原signed整元逐权精确为原中央平方；usual无限使每个参考非零的R_{jM}有v_p≥2(1+v_pj)，与#17普通比较覆盖全部大p |
| R37 | B/U全Newton及实际节点穷尽；原primitive全盘带log延拓，整moving p迹=M I*，保留全部tame/Frob标记 |
| R38 | U_C=λ_C¹²(1−z_C)，原even校正L₂h全角满秩且跨层Qbar线性独立 |
| R39 | 对BFθ测试的边界是固定weight2 Hecke值及整格；该测试无odd极点，故不能代替原log测试 |
| R40及补充 | 唯一全盘反差分W(0)=−I*；H/δⁿ为单Jordan块，完整原signed形式平方与δ-adic坐标相等；bad给二阶全盘可解 |
| R41 | 真crossed theta weight2微分为p-new，中环留数非零；其余原分支可抵消，无向原good-p曲线的char0投影 |
| R42 | 真geometric Cartan相对arrow lift，其even smooth Hecke defect恰为L₂h倍数；有限点值不能无刚化下降绝对Čech类 |
| R44 | 固定数域germ Hα=B⁻¹Σκ_m X^m/(γ^m−1)的整moving迹=−pM I*/(L_p T_source log_pγ)，无原根假设 |
| R43 | 固定13个Gaussian α的tame原根惰素并集每dyadic区间≫x/log²x，某一固定输入Σlogp/p发散；具体13个素性证书已复算 |
| R46 | 每个Hα+c/B在C(t)上超越，真实cuspidal投影与Gaussian球面严格正谱排除代数性 |
| R45 | 真ordinary CM Hida导数逐even壳抵消L₂h；Q_H−Q_(H−1)=M p^(2H)I*−(−p)^H A_p，三边界精确恢复I* |
| R50 | 原Hα普通完整p-root迹为−p log(1+p)K′/logγ；全ray的(Tp−a_p)Hα为明确同一常数，保留全部非水平支 |
| R51 | 真两步(p+U_geom²)I=pM I*；偶壳同源切向均值=(1−(−p)^−h)I*，代数切向精确减L₂h/(6e₂h) |
| R52 | 原普通Kθ′=c₀G₋′(0)(x)，真实tame半det提升的另CM支在原点恒零，全depletion及Igusa框已核 |
| R48 | alternate CM的原空间双jet来自固定Jacobi germ；真实中心Euler归一与对称延拓保留全部原对角系数 |
| R49 | 原普通ST测度的unit Mellin给整个原Katz商的规范signed平方根，原K′非零即usual有限 |
| R47 | p>n的真实系数分母由κ_m与γ^m−1逐位精确给出；原forcing在对角X中没有有限秩有理q-difference系统 |

R40完整形式平方为A_geom/(C√ℓ)=cθ²(1+Z)^λ Rθ(Z)²；ord A=2 ord Rθ且ord A≥2r等价Fθ⁰∈δʳH，仅已证小权盘收敛。R44在tame满阶且I*=0时消掉全部首奇极，扩大全纯半径至首偶壳；wild满生成另需非Wieferich条件。即使无bad假设也已有该处亚纯延拓，不能直接增加允许亚纯uniformization的André半径。R43不声称正密度或wild生成；R46也未从bad反设推出代数化。

R45保持两棵不同marked树，真Pilloni torsor/HT cone与annular log t/(p−1)。原odd贡献不变；Q_H+(p−1)Q_(H−1)−pQ_(H−2)=M²p^(2H−1)I*。边界收敛兼容I*=0和非零，仍要真实relative读数。R47的p>n除子出现在非central小order指标，现有j(p±1)整除不能直接代入。R47补充给大素分母精确主项3 log(Nα)n²/(16π²)，固定k角同s的gcd总质量O(n^(1+1/k))，有限表lcm主项相加。R47复补充又给所有复位统一亚纯uniformization半径≥b³Γ(1/4)^4/(6√3π²)>1；原κ_s具有factorial小素分母，不能从复C^s界假定Weil高度O(s)。

R49已完成普通split原theta的ST有界测度及其完整signed平方；R50已付固定Hα的普通full moving Hecke迹；R52已付真holomorphic CM单支tangent及完整有限向量比较，非零待证。两曲线joint边界必须保留weight1商G/F_i及实际相对端点；不能把weight2 cusp投影当全部原读数。

保留另一充分路径：母题原整属类α_q的阶之素因子并集无穷即可完成；R3/R5/R6排除了浅层/小包/普适高度收缩的假接口，完整圈整商未非零。R28/R32/R34固定Stark/Katz值与完整符号比较非零、R35真HT首商非零均已付，但HT与原GH端点须同传cusp divisor、mark和Hodge-line，尚不能认同。R36球面torus-log常数亦未等同原I*。

近期实际提交：R43 01da64810a294fe6b27cf24ca07d9da44b222f74；R46 75219b9db128329557c1cb1c9917c63d3ae1d68a；R45 cefdf90d30fcb2dbedd3037bcddc86464b574052；R49 15601f2601788029c6fc6cae17d0010e5736666f；R50 9e3d5cf80a8504405cc667c5a6a8a08d9ad84c72。其余完整历史见results.md/log.md，每条issue评论给真实提交。

## 规则、拉取及环境

- 两库均部分克隆并实际pull。私库QUEUE唯一登记90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”。
- 题README由#17在24bb65edc6db7dbb257a0fe05cfba07a200609a0创建，三节原文不改。来源目录只读。
- 18:31执行端恢复重新partial clone。最后成功实际 public pull：ae240be29466d31949ae82aac73b19de3e654f9c；private pull：52a25cff858ae84563cc828c29216a6ff1487121。每次pull后核根/题差异，至少每小时一次；私库19:32实际pull根blob未变，下一次不晚于20:32。
- 已读public根blob b9484a599d60e395cafa7258690df32bca330fc2（18条）、本题4efd0d91f756df1546b584bfcb5a0b57dd2a821b、private根f91824ac60d4bc6180e9920d249caacfde83f714（17条）。API核验不冒充pull。
- push非快进立即pull --rebase、查规矩、重推，不强推。公读无认证；写和私库只用临时CLI环境凭据，不落盘。首次公读附认证被自动审查拒绝后已改无认证，未绕过。
- 20:11执行端再次中断（transport恢复超时45秒），native本条未能启动，按根8/17继续API小文本发表；恢复后重取远端。20:12 API核public 558429a716f848fb3b6df9af5c58c38a03e80edb、private 37361dbcc02fd2bcba8eb48059d7f70e1f122789，两根及题blob均未变；此非实际pull。此前18:31已从远端取回两次中断的API进度。旧未发表847dc85不是成功提交，不覆盖其后结果。native副本/tmp/rank2-two-421b40c0-{public,private}。
- 自有HANDOFF/open/log/GAPS/results/notes/checks全在本会话目录；每条完整结论单独推并评论SHA。HANDOFF<10KB，其他MD<100KB。

最近API public规则回读：cbc96df00a37022bf2961c3075d8f4ef21079cc2。
