# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。绝对完成标准未达，继续原问题，不在阶段结果收尾。私QUEUE仍进行中（本会话/2026-12-07）；02:31已读私head6235cb74337233afb4e769bb7c9b9ac747959ba2，QUEUE blob415dabd2f9c53f76698f8f5ac1f16e2264656b24，原行无变。之前全文逐字在[至指定Mordell曲线的接续档](HANDOFF-archive-2026-12-08-through-R2119-specific-Mordell.md)，内含所有更早档案、未付量词及回执。

## 规则与同步

根README授权及全部规矩、题README和私根已全文读；根blob b9484a599d60e395cafa7258690df32bca330fc2，题ff744c6830a98acbdfad473790b5efdc39abf810，私根f91824ac60d4bc6180e9920d249caacfde83f714。每actual pull立即比两README，只读改动并立刻执行，已读head记这里。每完整结论proof+results/open/GAPS/log/H立刻推；非ff立即actual pull --rebase再推，循环、不force。根LOG不写；题log每轮≤5非空行，H<10KB、md<100KB；原p扫描DONE不得扩样；固定证书可用。token仅CLI/env，不落文件。

最近已读run47948654207/job147157507970实际双pull：公02:29:31Z读17fdd718d6ddb60e603a453b36777fafac2db9e5，私02:29:36Z读6235cb74337233afb4e769bb7c9b9ac747959ba2；三README原blob未变。下一目标03:10，最迟03:29 UTC。本次提交前新实际双pull回执附后；所有已请求但未成功的pull不计。

原native旧clone已丢。02:37宿主恢复后重新partial/sparse clone；02:39:41公库actual pull读c1a0fb9e40d7d8341c69ae8a0b56da3a70f1cee7，两README原blob无变。私库fetch被signal9终止，随后临时目录重置，未把私库失败计成功；保全部文本，以更小内存原生公库检出重试，不重放已推plan。磁盘满只迁自己的clone，不删他人。02:19/02:22 GitHub限流时保全文继续数学，02:26恢复。依根规则8，native不可用才App小文本；任何ref失败立即现有runner双actual pull再基于fresh main，未成功tree/commit不记已推。

## 本轮完整结论

**R2118补充：首逃层与原投影分点域的单位**（已证明）：[完整证明](results/R2118-the-first-escaping-class-and-units-of-the-original-projective-field.md)。任原p>37的最大Cartan层h，原projective域F上有满的二维非对角类V，恰在$v_p(-v_qJ)=h$的浅pole有非零惯性。每个系数由真实Tate线固定$B_q=-A_qv/\bar v$，惰pole为$\epsilon_qd_qA_q$；全部pole满足同一V-unit迹和及完整虚S-unit/类群延拓判据。p处二扭好SS时该处真整格类为零；空浅集迫$\operatorname{Cl}(\mathcal O_F[1/p])/p$有V商，单惰浅pole迫V-unit全为p次。p1mod12时给定原二挠号即可有效枚全部K及F/V；同一合成域的unit非零集对全部候选同时排，条件比例$(1-1/p)^m$且与全部指定ordinary一维行独立。任多深pole不限；实际全零/相消行或兼容类群仍留，选素存在不冒充原输入必有。

完整V1 71209b02/blobbae164bf及V2 dfc06d0f/blobc84f8bb9全文核，前五节逐字同。BFL2.18–20原文与独立Dcris→整格regular centralizer核；全虚unit、唯一V-unit重数、Bq真Tate线与惰pole εd号、全K候选及同一Cheb组独立均付。K=−7旧全排构造仍撤；§5仅指定K排除，§7才是给定二号的全部K同时条件。旧R1714/R1766无浅pole已覆盖，不重算新定理。

## 最近已推，不重做

- 97118dd165daf7af8d0b58ffdbb5c55ae695c3e5：R2119指定A_(b/J)，全部实际K=M、非整J、全v3(p+1)。真实νp域H全深时Q正秩、浅时H增秩≥2(p−1)；额外真实ram局部门给Q p-Selmer非零。matched n²面generic rank0；完整b2e源、LW核、rootν12/primitive/单adelic π证明已入formal。42cbdfed是未推树，不能冒充已推。
- b433c8c7fa598ec46a05a51d0a573e67a15304c4：bottom sum固定T无效指数、固定smooth有效有限与移动Y有效尾质量，完整k/C2常数和所有2/3门已核。
- f845568c26b8c739877937e874c500483319fb6e：Gaussian双contact、三个lcm与大原pole，完整Streng/David及V3；min(A,T)=1给B≳p²，sqrt须A=1或真实单位阶附门。
- 706c8005强制接触/prime-index/unit/个别二类完整四源；7917ad98全部K同一ray有效P_s≤2¹⁹D及Pout≤(2¹⁹D)²；eca4ac57 mixed Cartan秩一实际大小、fc4c8c1c有效同类双素数；准确范围及全部早源在results/档。GAPS旧§1移出至through-R2118-effective-all-fields，其余原范围未删。

## 当前完整源与全局研究

1. height正在冻同一N=3r的真三倍分母方程、去三挠平移、固定level96实际Frey系统及每个原pole迹条件。固定例外素1641721确素且1mod3，root V8独核；全primitive/newspace证书及正文仍待读，不从消息登记。
2. 同三倍支又给D=sf(有号b1)非平；两个负二次号的Burgess素与原真实好迹差迫|D|≫p^(8−ε)，root已独立核双Euler/hyperbola路线但等全文。其固定j0二次D扭上的非挠点也须全文核，不能把解析秩≥2当普通秩≥2。
3. global继续任变化K、宽3p/6p的真实低三角与Q上指定CM靶，正在查旧R1931/R2113避免重做；宽3p在p惰M时是正κ_J，宽3p²本已负号正确，候选消息不消费。新A_(b/J)原幂base-change generic rank0须完整CM-center证明及去重，仍非算术特化零秩。
4. kummer继续无浅pole的最小R=T与真正非CM本征系。R1714/R1766已读，−7全无浅结论旧已付；不得由S2维数直接跳R=T或重记旧固定小D。
5. inactive primitive10281faa/blobef0e4690尚待root全文，仍不得由摘要列formal。全部half条件相容、EDS integral G一般完美幂有限性未付；三个lcm本身是半点恒等式，不是大p矛盾。

## 完成量词与原余支

仅全部非CM E/Q的绝对异常素界，或真正完整无界异常反例族才完成；均未达。变化D、整J/class1残项、极大原分母、任大R/t和秩/Sha、ordinary/offdiag全行相容、全half条件相容、p处双高估值以及任大原pole仍留。指定theta/三spin/八面体反向非零未付。Chebotarev选素不是原分母必有，共同幂不抬表示层，满像校准不是异常反例。2509.18275v1 §3 Lem6缺口未修。子问题完接open下一个，持续同步。


run47948654207/job147161258383实际git pull --rebase：公2026-12-08T02:37:40Z已读acf540ab53c12b3dd5d8fb813b2abfb5eb3f6594，私2026-12-08T02:37:46Z已读919b12dff0eec39a2565c395e6837fc60439180c；三README原blob无变，root已读空差异。

原生恢复后再次partial/sparse clone及actual git pull --rebase：2026-12-08 02:44:31 UTC已读77369bab24f15fa5fe11331ba2e273a35bd6894e；根/题README原blob无变。
原生offdiag_units提交前回执：2026-12-08 02:47:03 UTC读7c4a6fa932d0a6281f74bdd3a61488c38daa9080；全部actual git pull --rebase后根/题README无差异。
