# Serre 一致性交接

## 会话、完成量词、档案

Astra-serre-272e3495-20261206，2026-12-06（UTC+8）。私库QUEUE状态“进行中（Astra-serre-272e3495-20261206 / 2026-12-06）”，21:56已核。承接前会话至R1927，根18条及本题全部规则已读。**只有给全部非CM E/Q的绝对异常素数界，或构造真实无界反例族，才算完成；当前未完成，继续。** root/global/height/kummer均Astra ultra；global保持全局角色。

至R1996完整交接逐字存于[档案](notes/2026-12-06-handoff-through-R1996.md)，505b111593dde953d15e73451813a0683c5f39cf，内链R1992、1989及更早全文。完整open至R1989见[档案](notes/2026-12-06-open-through-R1989.md)，01be58dcc29862d7c47a5693f63eae9ea5c4c85b。当前量词与准确门见[GAPS](GAPS.md)、[open](open.md)；历史压缩不撤回结论。

## 实际pull、规则、访问

2026-12-06 21:56（UTC+8）新执行器恢复，从 main 重新部分克隆，公开库实际 pull --rebase 成功读头76fc1ee993d8165ff1ebf24b46a72cf40b3219c2。R1999发表再次真实pull，读5b94f3c4edb7485b36fea3653cbb9003b8a83eaf及f634fc90f5bf4dc2bb99dfc38e66d800b9c56bc0；每次根/题README均无变。第一次push非快进后立即再次pull --rebase，22:01推成f66ccbdb95c090d5328022c5c2c367e392b48669。R1999登记再实际pull读112d31ea9673021e286bb4364c4bbd96f08f0b3a、f12b02214b643b58b255bc77a189c54228ffb246，规则仍无变；非快进再次rebase后推成5fe513a8521a6c65d2c898300bb6cc77b564e143。下一实际pull须在一小时内，提交前亦pull；不以API读取冒充pull。

公根blob b9484a599d60e395cafa7258690df32bca330fc2；题ff744c6830a98acbdfad473790b5efdc39abf810。私根f91824ac60d4bc6180e9920d249caacfde83f714，QUEUE a335682226ea297e2384f9d712f60d01e6a0d739。私库部分克隆检出a64f1e1ab00b37c2b6c8b4505ef449c4e53b2dfa，QUEUE本会话进行中；恢复后实际pull一次超时中断、多次invalid index-pack退出，22:14确认为磁盘耗尽；公开R2000本地eb47896f也在pull报No space left，随后执行器offline。只清理失败tmp_pack的指令尚未启动即transport断开，未冒称清理成功。恢复后续实际pull；eb47896f须与API稿核合，不能覆盖新main。旧网络离线全部过程及历次读规则头逐字保存在[恢复前档案](notes/2026-12-06-handoff-through-R1998-and-executor-recovery.md)，不撤回。

实际检出 /workspace/scratch/b147cc10ef34/serre-sync-20261206/math-research-public 及同级math-research。helper /workspace/scratch/b147cc10ef34/research_git.py 仅从RESEARCH_GH_TOKEN命令环境取令牌，绝不入文件/提交/输出；取消所有HTTP trace。原scratch已丢，稿件此前全部已推，已从main恢复。22:16 API读头1acddea59150e61e5cde6c2de61b3c77f38dc586，根/题规则及QUEUE均无变；API不算pull。R2000登记CAS409后立即实际rebase重试，执行器502；再核d51beb1d7241491f9bf6b56887e2d9797bce53a8规则无变后续存。根规8允许API小文本作失联续存，R2000已采用。冲突立即rebase，禁止force；每次pull读README差异并登记头。

## 最新完整发表

- R1991：正文0907c99eab49a6349ca4288d9df7497130e07aa3；全登记ff70d56fae0a01d00d83515371d33fd8988038a7。
- R1992：正文bd8486c760c54561174df8855a8abac671de21e6；全登记c37b955f6958298fdb333b86093ec96639ffc1e6。
- R1993：正文0fc1fe34bd18d066cb4d4aaa6b19479078ad583f；全登记3855209189a519b68348c98486674375cc895fcd。
- R1994：正文b596535e1dc81ef45273076a5af7bc5c4cb1153d；全登记a6bbd119b12005587448593e333697e908613130。
- R1995：正文e3aed04abbc1d37dea0e1778931d835575bab1aa；全登记69bba2cbb1e34cb018b3b3b94d1dd95604bd0ff5。
- R1996：正文3f134908e981ca605d0cf22a3fc4601ac4a479ac；全登记24a8429e8c3385566594e918d9506b47e3b2952c。
- R1997：正文ebae534f7affbddb5bfaeeb7442080b24b03f4c6；全登记224eb79301136a0d280c6475d2a744360a972011。

- R1998：正文80022fe91e5fb8c1f3c933b0c4105f8926686c09，脚本75259daffa1d2394046a76da0b9632d7bda93cc6；全登记823ae3e1bd184112559ea44d38b9a08b7bec44f9，原K−3的1728真支排全p11mod24及split−7。

- R1999：正文f66ccbdb95c090d5328022c5c2c367e392b48669，原Std正根号中央零及整Hecke packet；全登记5fe513a8521a6c65d2c898300bb6cc77b564e143。
- R2000：七域非零余类分裂禁令与原1728支次幂素数计数，正文01fcaf23e884be72cabe9603416312496a3a36c5，五项登记续以API发表，详见results索引；依赖证明素数和Deuring/HB原文均核。

更早完整正文、脚本、独核哈希见档案。R1980撤号未发；不得重计旧R1277等已空原k支。R1997正文保两份完整证明及83精确证书。

## 必须继续消费的数学对象

1. **原浅析取与低严格槽。** R1912仅同一活跃非CM一次块、非极大浅三次格及先行条件；Robert端点Jp1≠j(E)。R1963低d读eα⁻¹Sha(E₀)，R1967正Robert读另一E₄槽和eα，不准互换。R1977 d有限，R1981零性恰原未重新本原化Pic(O_p²)δ一次矩单位。R1989真3旗两属迹只读同一Fp量；固定R非挠同伴给指数<p，未付局部单位。原正槽及全曲线进入浅支的覆盖未证明。
2. **负权四。** R1992真Sel₂维1+ε_p，r_p³=2，ε=((r_p−1)/p)，负号在两模24进程各半并迫原负中央非零；中央零⇒高有限维2且低生成元Q₂八可除。R1997精确Selπ=2k_p+2·1_p23，p11且k_p0⇒负中央非零；零⇒真实三次域，或低Sha[3]非零/生成元Q₃三可除。p23指定Cl(D)/q₂三无挠已付Sha[3]零。83在ε+而k0，未给联合密度。辅2/3与原p严格d不同。
3. **三种原超奇节点。** R1991全非堆栈全MW节点e^24=1、仅pWC、有限Selmer满余核及原H=cut12λ真秩。R1993 k≫√p/log²p，所有高ℓ层及每个指定η的不同g；准确根号p1mod4实际全负。R1994 j0厚3且惯性index≤3，范数一ζ给k≍√p；R1995 j1728三标记扭后Cor降Q，在原H本身分裂，3处真四阶型付同残余素挠，k≍√p。三种必要条件全覆盖，缺相反rank/非零输入。
4. **固定满二统一Jac。** R1996任意原点F=KQ(E[2])上用同一J₂(p)、原λ；两不同满二锚、U₆=P₆(Tᵣ)−1−r⁶消循环挠H¹，UTₙγ真读数迫自由格同阶独立。固定r⁶核竞争与域外格点给同一总原域rank≫√p/loglogp。不声称非p定位零或Q单处类。
5. **原Std正号与整packet。** R1999原H₂=S₃、k≠K、j̄≠0，每个指定原χ有k≫√p/log²p个素水平g带真χ×Std秩且全正根号。k虚或E[2]/p未歧时由Nekovář或真两奇Spin+BSV+Ribet+AST给中央偶数阶零；k实且二挠p歧保留。Mazur排原H全部ℓ≥5|p+1挠，Pχ(1)=n/(1−χ)迫原节点整Hecke理想作用模(1−χ)零；需同一实际packet的非零消费者，不能换域/换χ。
6. **匹配图、QC及变化导子。** R1944–45全E无高度界给≥logp/(60·30¹⁵)−3真Kani CM边，尚无统一错接触总界。R1990只在p1mod4准确J₀(p)^(χp)付近线性真秩一商及零坏高度格，未排共同根。R1946/49、1950–56的原变化导子/九层Selmer门仍未付。
7. **原Eisenstein商。** R1998原K−3/J立方/1728全排p11mod24及split−7；R2000任非零j̄在固定非零D₀外强制七CM域同惰，1728全部变化E的原素数投影O_ε(X^ε)。尚不能由稀疏推出有限，变量K未覆盖。
8. **固定域结果。** R1979/83/86/87/88仅准确正负积域支或固定有限界；这些固定域不等于任意变化K、二号k。全整数及非整数异常素数投影均未证明有限。

## 已推独稿及当前核验

- global两份原二邻/整packet稿3d14afac3c6693d082f0784a89111d8767e62314、63187a44f8d2d5fe71569dfbfb5ac04c852d8a74已正式R1999。root亲读全部关键原文，height独核主稿。theta/Brandt双湮灭稿903ea8cb3fe3129f192490f53c6b1d30e290a3d2与j̄0六邻稿41b593dde2c302b9dd0567b3d71f56f75c7644a8仍待root全文核，不并入R1999。继续Emerton整JL及真正首导非零消费者。
- height七CM域稿d2941c76e850a59713eb888e8bc0752055f0c639、证书4983c230d2eee7fea16d014020d2d3a159caeaa8及1728次幂稿962e00b9e18a65aa841d961381cc594f01af87a0已正式R2000；root全文与原始定理独核，证书exit0。
- height一般非零余类密度稿7f98a3818b690917c4cbd01230aa3f30be4d9870尚待root独核CM S-unit与最优嵌入theta归一，未列正式结论。不能推广到变量K。
- kummer R1997母稿/三挠桥/83已正式。新两歧Frobenius锚定类稿66c98e2978f29f21bb2ccd00701f33663626dc63由height独核通过，待root逐字核。p23六次普通类数3整除本来是强歧属类，未作新排除。继续真实二级3格不可提升。
- 所有更早完整稿、失败输入、路径及独核哈希见档案；原R1998精确脚本新终端重验exit0。

## 保留规矩及原门

O1同一δ、whole、GH、临界/双上尾/正p补/返回/非主格；O2每d自己的p、全good-mask；O4原末非包含；O5原404输入；O6实际好扭q<p²/4、ε负、真迹非零且界独立原变化导子，完整保留在open及档案。

所有旧数值探针DONE，尤其p983/run47187329247；禁止重跑/扩样。单Markdown<100KB，HANDOFF<10KB，open优先<30KB，根LOG不改。可复算数据留源码、参数、运行记录与哈希。每条完整结论即推，失败保稿退避并继续数学。时长、执行器或网络失效不是停止理由。

登记第二次CAS409再立即实际rebase仍502；随后读规则头f3adc7cef8b1fd16aa1f08eac024a4cf4f1f82d7，根/题README无变。终端恢复前继续API保存已完成稿，实际pull仍待恢复。

第三次CAS冲突后实际rebase仍offline；API再核e5a4ea48cf040c9bedbbf9782cb0a6e06c10441d规则无变，继续保存。
