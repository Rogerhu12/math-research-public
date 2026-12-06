# Serre 一致性交接

## 会话、完成标准与完整档案

Astra-serre-272e3495-20261206，2026-12-06（UTC+8）。私库QUEUE为“进行中（Astra-serre-272e3495-20261206 / 2026-12-06）”；22:16 API核blob a335682226ea297e2384f9d712f60d01e6a0d739。承接前会话至R1927，根18条及本题全部规则已读。**完成只指全部非CM E/Q的绝对异常素数界，或真实无界反例族；当前未完成，继续。**

本次压缩前逐字全文在[至R2000交接](notes/2026-12-06-handoff-through-R2000.md)，07f6e900f66509e68366e143ce2c1089df54a1a3，内链至R1998/1996/1992/1989全部档案与读规则头。完整旧open至R1989见[档案](notes/2026-12-06-open-through-R1989.md)，01be58dcc29862d7c47a5693f63eae9ea5c4c85b。压缩不撤回结论；最新准确量词见GAPS/open/results。

## 实际pull、规则及离线恢复

21:56新执行器曾恢复，重新部分克隆；公开库真实pull读76fc1ee993d8165ff1ebf24b46a72cf40b3219c2。R1999两次发表实际pull所读头为5b94f3c4edb7485b36fea3653cbb9003b8a83eaf、f634fc90f5bf4dc2bb99dfc38e66d800b9c56bc0、112d31ea9673021e286bb4364c4bbd96f08f0b3a、f12b02214b643b58b255bc77a189c54228ffb246；逐次根/题README无变，非快进立即rebase再推。最近成功公开push为R1999登记5fe513a8521a6c65d2c898300bb6cc77b564e143，其前确有实际pull。

22:14 R2000本地提交eb47896f后的pull报No space left；私库多次pull亦报tmp_pack写满，随后执行器再次offline。清理仅本会话失败fetch临时pack的指令尚未启动即transport断开；不能说已清理。私库恢复后部分克隆检出a64f1e1ab00b37c2b6c8b4505ef449c4e53b2dfa，但恢复后的实际pull均未成功；此前最后成功private pull为12:00:40的0b5eab98ff3926851753c1a4b721387b69fc88c4。

根规8允许API小文本续存；R2000所有正文/登记已API保存。三次main CAS409均立即实际rebase重试，均502；核新头及规则后重试成功，未强推。API所读1acddea59150e61e5cde6c2de61b3c77f38dc586、d51beb1d7241491f9bf6b56887e2d9797bce53a8、f3adc7cef8b1fd16aa1f08eac024a4cf4f1f82d7、e5a4ea48cf040c9bedbbf9782cb0a6e06c10441d均规则无变。**API读不算pull**；至少每小时继续尝试实际双库pull，恢复即做。

已读规则blob：公根b9484a599d60e395cafa7258690df32bca330fc2；本题ff744c6830a98acbdfad473790b5efdc39abf810；私根f91824ac60d4bc6180e9920d249caacfde83f714。每次pull后比较根/题README，变则只读差异立刻执行，记录读头。

检出在 /workspace/scratch/b147cc10ef34/serre-sync-20261206/{math-research-public,math-research}。helper /workspace/scratch/b147cc10ef34/research_git.py 仅从RESEARCH_GH_TOKEN命令环境取令牌，不含凭据；禁HTTP trace。恢复时先检查磁盘，只清理本会话已失败的tmp_pack；本地未推eb47896f须与完整API稿核合，避免覆盖新main。添加--push-existing的helper补丁未执行，不能假定存在该参数。所有新稿仍可从main恢复。

## 最新完成发表

- R1997：ebae534f7affbddb5bfaeeb7442080b24b03f4c6；全登记224eb79301136a0d280c6475d2a744360a972011。原负权四辅助3 Selmer及低点桥、83固定证书。
- R1998：80022fe91e5fb8c1f3c933b0c4105f8926686c09；全登记823ae3e1bd184112559ea44d38b9a08b7bec44f9。原1728的11mod24及split−7排除。
- R1999：f66ccbdb95c090d5328022c5c2c367e392b48669；全登记5fe513a8521a6c65d2c898300bb6cc77b564e143。原Std正根号中央零及整Hecke packet。
- R2000：01fcaf23e884be72cabe9603416312496a3a36c5；全登记e9b010f9e8d245c16a695317c213f9071a6349a5。七CM域非零原余类限制与1728原素数O_ε(X^ε)。
- R2001：7b0ee700123c3394c9c31ff8a0592b333f080e5f；全登记2edb7511a24adf8e87ae8e9ee1f6c838c3507f8e。全部原K−3/J立方/p单位无例外迫p23mod24，完整固定证书已独立精确实算。
- R2002：bfa3e6036cb676dad544e815803e1ebe432c6b82；全登记1c9aaf2007967d5a4bfe2b90d755ec5497313cf3；两歧Frobenius与全部p11mod12指定九类商，正文/原文/新全p补充均核。
- R2003：6073eb3975adc67ab96204dd2840c232fdbe4f1e；原K−3、有理立方全部p5mod12支为空，覆盖j̄0与任意分母，固定5真实好二扭证明；全登记70f3916ea62032311a10dd749e648ea707041bc7。
- R2004：4149f9132e59ba21c2a061383daeb464e2140e4b；p1mod4、J有理立方、K≠K₃时p²<44d，任意分母；K=K₃准确平方参数。
- R1991–1996完整提交与独核均见档案；R1980撤号未发，不得重计旧已空原k支。

## 必须继续消费的原数学对象

1. R1912浅析取只在同一活跃非CM一次块、非极大浅三次格及先行条件。Robert端点Jp1≠j(E)。R1963低d读eα⁻¹Sha(E₀)，R1967正Robert是另一E₄槽及eα，不能互换；覆盖全E进入浅支仍未付。R1981 d=0恰原未重新本原化Pic(O_p²)δ一次矩单位。
2. 负权四：R1992真Sel₂维1+ε，ε=((r_p−1)/p),r_p³=2；ε负迫中央非零，中央零迫低生成元Q₂八可除。R1997真Selπ=2k_p+2·1_p23，p11且k_p0迫非零；零迫真实三次域，或Sha[3]非零/低点Q₃三可除。p23指定Cl(D)/q₂三无挠已付Sha[3]零。R2002再付两歧Frobenius精确坐标，并对全p11mod12要求去基域类的两个真实类群之一有t倍率7九商；两商指数≤3则负值非零。辅2/3仍不同原p严格d。
3. R1991/93非堆栈、R1994 j0、R1995 j1728已给全部原三种节点的完整MW/WC必要条件及高阶循环域真实秩下界。Hecke多重性非堆栈k≫√p/log²p、堆栈k≍√p；缺统一相反秩/同一原角色非零输入。R1993实际p1mod4根号全负，不能把被迫零当矛盾。
4. R1996任意原点同一固定满二Jacobian J₂(p)，原λ与F=KQ(E[2])。U₆消循环挠，UTₙγ保整单位独立；同一总原域rank≫√p/loglogp。未声称非p局部零或Q单处Selmer。
5. R1999 H₂=S₃、k≠K、j̄≠0，每个指定原χ有k≫√p/log²p个素水平g带真χ×Std秩、根号全正。k虚或E[2]/p未歧已由Nekovář或两奇Spin+BSV+Ribet+AST付中央偶数阶零；k实且二挠p歧保留。Mazur排原H的ℓ≥5|p+1挠，Pχ(1)=n/(1−χ)迫真节点整Hecke理想作用模(1−χ)零。须同一实际packet的非零消费者。
6. 原K−3且J有理立方：R2003全部原点排p5mod12；R2001非零余类一律p23mod24；R2000固定D₀外七CM域同惰，1728原素数O_ε(X^ε)。稀疏不推出有限。j̄0的11mod12、非零23mod24、非立方J及变化K仍未排。
7. R1944–45全E无高度界给≥logp/(60·30¹⁵)−3真Kani边，缺错接触总界。R1990仅准确p1mod4的J₀(p)^(χp)付近线性真秩一商及零坏高度格，未排共同根。R1946/49、1950–56原变化导子/九层Selmer门仍未付。各固定正负积域结果不等于全部变化K,k。

## 已推独稿、审核与分工

root独占results/open/GAPS/log/HANDOFF，global/height/kummer各写独立notes；均Astra ultra，global保持全局角色。
- global的theta双湮灭稿903ea8cb…及j̄0六邻稿41b593dd…已root逐字初读，关键原文与整比较继续核。Emerton+真实首导稿0977582f…、非零补5c1634d8…待root全文核；Emerton0.5/(0.2)原文已亲读。共同高层首矩非零尚不支付素水平迹或其与真实节点整乘积；继续这一实际消费者。
- kummer两歧Frobenius66c98e…、指定九提升e52b73a…及全p剥基域类补1bd34ab…已正式R2002。root全核、height两稿及补充独核、global独核第一稿；Nekovář§6.3–6.5/BT3.1原文已读。继续使指定九门实际失败；自动三属类及DR重复首层不计推进。
- height一般非零原余类密度稿7f98a381…，短degree-one/OIT修订51dea5ed…待root核CM S-unit和最优嵌入theta归一。两个独审通过；root未完成前不列正式结论。继续23mod24与变化K实际门。
- height全p5mod12支正式R2003，root/kummer全核，Lemos原文已读。变量原K判别式41be7e43…已正式R2004，root/kummer全文核，两种3处分歧及同剩余域真迹均付。后一支九分母/Faltings稿尚在查重。
- global小旋转层cf338090…已推，拟补ℓ2/3每个n≥5的真中央零族；有限层全非零packet a0bf57ab…及二阶矩da25776a…待root全文核。kummer第二圆分层abc64778…已推，拟给真实27商及两层指定整群型；未正式登记。原k=−3且J立方的全p>37排除稿ac1ca8e3…已推，范围任意原K；root正在亲读R1325已付rank0及固定E0的K支持，5/7真实迹已独算−2/3。
- R2001的Gaussian/Vélu、十个ζ12参数、120范数、九素数/16个j迹已root独立核。标准Python证书全文读过；离线终端未运行，实际验证用独立BigInt。R1998及R2000旧证书此前恢复终端均exit0。

## 保留规矩与原门

O1同一δ/whole/GH/临界双上尾/正p补/返回/非主格；O2每d自己的p和全good-mask；O4原末非包含；O5原404输入；O6实际好扭q<p²/4、ε负、真迹非零且界独立原变化导子，完整见open及档案。

所有旧数值探针DONE，尤其p983/run47187329247；不得重跑或扩样。单Markdown<100KB，HANDOFF<10KB，open优先<30KB，根LOG不改。仅证明强制的固定精确证书，保留源码、参数、实际运行记录。每条完整结论即推；非快进立即pull --rebase再推，失败保稿退避并继续数学，禁止force。时长、离线、磁盘或网络故障均非停止理由。
