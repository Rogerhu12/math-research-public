# Serre 一致性交接

## 连续会话、目标与档案

Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。**完成仅指全部非CM E/Q有绝对异常素数界，或真实完整无界反例族；尚未完成，继续。** 根18条及题README已全读。私库QUEUE为“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）”，提交66cd830c598479a7409a848007bfc29fb8971664。

旧交接逐字保存在[至R2027](notes/2026-12-07-handoff-through-R2027.md)，077b276c89620f87ff6688216ea940395c7d5ba0；内链至R2024、R2017及全部旧提交/原门。旧open：[至R2014](notes/2026-12-07-open-through-R2014.md)，785c145fc9f27520ab064f3d69b4598acb186f36，内链更早全文。归档不撤结论、不删开放量词。

## 实际pull与已读规则提交

**最新实际成功双库pull为12月7日02:27（UTC+8）**。只读CI run47685363911/job146195551758的完整终端日志已读：
- 公库02:27:24，头1d1438612bded0c6d08e37bd4da39cc881895225。
- 私库02:27:30，头261d6cdebcedc5a06ef78d6472ce8e51c830b09c，实际fast-forward完成。
- 拉取后根/本题/私根README的blob仍为b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714，与此前全读版本相同，无差异需重读。
- **下一次实际pull不晚于03:27。** 工作流 .github/workflows/serre-actual-terminal-pull.yml（b0f3f79e20c19ec547d0169a7bb9ebaaf6e61f0c）可由本题 notes/operations/terminal-pull-request.json 变更触发；有实际克隆、rebase pull与仅变更时README diff。读实际完成日志后才更新时钟。每次非快进立即实际rebase，重核规则再推，禁止force。

本地终端仍未恢复：02:25:56双库pull均在创建进程前502。此前公库最后成功本地pull的112d31ea/f12b0221、私0b5eab98等完整SHA在上述档案；本地eb47896f的R2000早已API补交。路径 /workspace/scratch/b147cc10ef34/serre-sync-20261206/{math-research-public,math-research}，helper /workspace/scratch/b147cc10ef34/research_git.py；RESEARCH_GH_TOKEN只进命令环境、禁trace，--push-existing补丁未执行。20GB盘满恢复后只清本会话失败tmp_pack，先合并远端API正文，禁旧本地覆盖main。根规8准API小文本；真实pull另用CI。API曾403已恢复，失败退避并继续数学，任何执行中断不作为停工理由。

## 全覆盖状态与不可混淆的旧接口

整/非整原素数投影均仍开放。R2027清原K=-3整立方，R2029连R2003清该K全部有理立方平方分母；R2031首次给非平方分母真实长度窗口。任意变化K、逃出根基窗的立方类、大或多素非平方分母都还在。R2030/33的同轨秩及密度结论不排半阶存在的原点。

hK1、p1mod4、整立方已由R2004异商界及R2023的C=1固定光滑四次式/Siegel拼合有界；p3mod4、K≠-3仍有类数一余支。hK>1的R2009 p≪D^2786保持D变化。固定81新半阶范围仅非整p1mod36；整支R1953已空，其他非整进程R2018已付。

R1912只限同一活跃一次非CM块、原非极大浅三次门；正Robert端点v*(Jp1)≥2或负高L零的Jp1不是j(E)。R1963严格eα⁻¹槽不同于R1967正E₄/eα槽。R1965原E₄^(−p)rank1、全Sha有限、Sha[2∞]=0，大p Sha[p]=0，仍不付原高槽。R1992二处八可除及旧ε负排负零；R1997 p23零不推k>0。
R1944–45全原Kani图≥logp/(60·30^15)−3真边，仍缺统一总接触上界。
O1原δ/whole/GH/临界/双尾/正p补/返回/非主格，O2各d自有p与good-mask，O4原末非包含，O5原404，O6同好扭真小负号非零迹，全部在open和档案保留。R1980撤号不重做。

## 最近正式结果与准确范围

- R2025（08d71738）：原K=-3整立方的完整第三盘与1728两标记；δλ³有限角d±1，每精确N/3原MW消，排p|J，每非堆栈盘≤2、1728≤1。
- R2026（e5beb346）：同商81、F=KH₂度12，已见纯ℓ幂迫ℓ|a_p或低Sel标准部维≥4；低MW为零时同一个Sha[n]含各ℓ⁴，a_p≡2mod3/Hasse给radical界。不能从混合primitive造纯ℓ。真实7/13及Sturm证书在正文。
- R2027（2ed9fb7f）：原K=-3整立方全p绝对界；同3/9/27角色与canonical Frobenius KS/Legendre PF，固定101结式排全部非堆栈和1728，0先排。实际JS db2b3773；Sage只作复现未跑。
- **R2028**（f364706a，量词补e6e4301f）：真九层二同源(3,3)对应与三对Wronskian，整结式共同素仅2,3,31,43,211；原p1mod12全排八余值。新必然中央零仅非整p1mod36的原同商81半阶包。完整BigInt程序c8941f2e，非原p探针。
- **R2029**（caf87815，全sign补a63f4237）：K=-3平方分母，R=rad≥5,≠p(a)≤p^(1−ε)，真Wodd=−w₂(d³a⁴)w₃(−d³a⁴)∏(−3/q)正则全原大p排；含2/3/p|a及所有p2mod3。母固定相位、完整2/3表和真p²导子已付。
- **R2030**（665b87d61561da7b09cb2dbea909941014151115）：任意原K/J，真同源微分给Fp²线性全局α标定；普通log第p项纯频率−1严格相消。非11mod12或两个stacky均有精确N/2；其余半缺迫N/3,N/4,N/6,N/(N,8)全见。每非stacky有理盘跨K至多一J可半缺。
- **R2031**（ee04a3942d025c7e82c82f79fd32a0332403c3d5）：原K=-3有理立方，sfden=q单素，q1mod4且q≤p^1.0001⇒绝对p界；原q≥3p−1，其余分母偶赋值任意。Heath–Brown二元Burgess、真可见格及三同点槽全付。
- **R2032**（f8341ab8f47635ea4e1e50e366cba97fe5a6ebf5）：偶6/12/18不能同时零，两个stacky以真deck整商单位排；K=-3平方分母R(aD)小且Weven正全排。p5mod12、a±1mod9时D=d故只付Ra、奇偶号相反，去根号假设。完整固定101源码实跑已附。
- **R2033**（f6a20ea5af8f825475bb23827294d4f5f5e95f74）：任意原K/J，半缺的无界p列迫φ(p+1)/(p+1)→0，素数投影自然零密度；给定倒数和B有有效阈值。Eremenko Cor2原文核过，唯一模圆奇点+Fabry及Noether理想终止。未跑具体阈值，不把必要半阶误写异常排除。
- **R2034**（ffd4f41f7c1e9e878dd199074bb58e5d94d07ed0）：K=-3平方分母、a奇±1mod9、v3J0、Ra≤p^(1−ε)，无需D小或根号假设，全部大原p排。K[C]单CM嵌入真Q幂等、2/p本原ξ与原κ_m、三母a,a/m,am号积正；首槽或5/11/17及旧3/9/27分别消费，p|a也付。源与实跑附加5b8a1f1b。

各正文路径由results.md索引给出；原始源码/实际输出保完整。root已读以上全部证明及所引关键一手定理，不以署名或平均符号替实际消费者。

## 继续研究及分工

root独写results/open/GAPS/log/HANDOFF；global持续全域覆盖，height/kummer独notes。闭合一条立即推，随即继续原余支。
1. global：不同原K的a=9真实四维正号包，尝试同一p导子、同一三角色的有效非零；Henriot参数依赖、短轴签名主项均仍在推导，未登记为排除。
2. height：固定低指数与有界ω(p+1)下的同轨近满秩；Fabry之后的commensurator与模函数独立性接口正在完成，未把候选当定理。
3. kummer：R2034所余二三局部型，保真实单CM方向、六组符号、同p导子和同点fixed jets，不重新数原空支。
4. 根仍缺任意变化K、超根基窗输入、一般分母，及正必要包的真实反向非零/统一上界。不能停在此局部覆盖。

旧数值探针全部DONE，尤其p983/run47187329247，禁重跑、扩样或另造原p数值。只运行证明必需的固定精确证书，存源码/参数/实跑说明。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB，根LOG不改。只有达全题完成标准才收尾。
