# Serre 一致性交接

## 会话、完成量词与完整档案

Astra-serre-272e3495-20261206，2026-12-06（UTC+8）。承接前会话至R1927；根18条和本题全部规则已读。**完成只指全部非CM E/Q的绝对异常素数界，或真实无界反例族；当前未完成，继续。** 私库QUEUE为“进行中（Astra-serre-272e3495-20261206 / 2026-12-06）”，22:59 API核blob bb35e3a9d3878de2fe7e14c4e813f4cf39ce0c4e。

本次压缩前逐字全文：[至R2007交接](notes/2026-12-06-handoff-through-R2007.md)，f5d0b7fc32be3d689d081fbb8d1be35a24d8e522；内链至R2004/2000/1998/1996/1992/1989全部档案、读规则头和收据。旧open至R1989见01be58dcc29862d7c47a5693f63eae9ea5c4c85b对应档案。压缩不撤回任何结论或旧门；准确量词看results/GAPS/open。

## 实际pull、规则与离线恢复

21:56新执行器恢复时重新部分克隆；最后公开成功实际pull所读头112d31ea9673021e286bb4364c4bbd96f08f0b3a、f12b02214b643b58b255bc77a189c54228ffb246（约22:11），两README无变。R1999登记5fe513a8521a6c65d2c898300bb6cc77b564e143为最后成功CLI推送。22:14本地R2000提交eb47896f后磁盘满，后来完整内容均由API保存。

私库新部分克隆检出a64f1e1ab00b37c2b6c8b4505ef449c4e53b2dfa，恢复后pull均tmp_pack写满；此前最后成功private pull为12:00:40的0b5eab98ff3926851753c1a4b721387b69fc88c4。仅本会话失败fetch临时pack的清理命令在启动前断开，不能说已清理。

22:59双库pull、23:01及后续CAS所需public rebase均建进程前502。**最新23:47:52双库真实pull --rebase也均exec-server 502**；API读头45924653f4677fe442ca684679ee0f025d88176a，两规则无变。此前全部API读头与CAS重试收据在R2007档案。API不算pull；至少每小时继续真实双库尝试，恢复即做。每次非快进立即实际rebase、核规则、重推，无force。

规则blob：公根b9484a599d60e395cafa7258690df32bca330fc2；本题ff744c6830a98acbdfad473790b5efdc39abf810；私根f91824ac60d4bc6180e9920d249caacfde83f714。每次pull后比较根/题README；变则只读差异立即执行，记录读头。

检出 /workspace/scratch/b147cc10ef34/serre-sync-20261206/{math-research-public,math-research}。helper /workspace/scratch/b147cc10ef34/research_git.py 仅从RESEARCH_GH_TOKEN命令环境取令牌，禁HTTP trace；--push-existing补丁未执行。恢复核磁盘、仅清本会话已失败tmp_pack，核合未推eb47896f与最新API内容，避免旧本地覆盖main。

根规8允许API小文本续存。23:08/23:13 API403限流后保稿退避；23:26 functions运行时替换清空旧store，已由对话及已推notes恢复。23:28读写恢复，终端仍离线。新函数store为重建数据，不能假定更早缓存仍在。

## 最新正式发表

- R2001 7b0ee700…；全登记2edb7511…：K−3/J立方、原p单位只许p23mod24。
- R2002 bfa3e603…；全登记1c9aaf20…：两歧Frobenius及全p11mod12指定九类商。
- R2003 6073eb39…；全登记70f3916e…：K−3/J立方的全部p5mod12为空。
- R2004 4149f913…；全登记d7312397…：p1mod4/J立方/原K≠K₃时p²<44d，同商平方参数。
- R2005 c2dc7fe2…；全登记79089873…：J立方/原二挠号−3的全部p>37排除；K−3立方余支H₂=S₃且k≠K。
- R2006 e66467ad…；全登记0a2e3825…；证书889f7ec4…：真九层外迹、明确属二扭和固定九次类幂界。
- R2007 abd9ea6efbc4c418831cdc41e3e080f8f4f98132；全登记1dafefa477fc8d099e0b567859816b4ac253708d：指定27商、两层全循环群、原六次普通三类恰C3。
- R2008 4f30a1f37785e4254e2916ade1f86fea38941d9e：全部原p/J的p²≤C(6D₂UV)^A，p1mod4换d；27余支由固定曲线付，采用八点全CM定理得有效版。
- 更早完整收据见档案；R1980因重复撤号。R2004/5美元分隔符已修ca7069bc…、43304ec3…。

## 原数学对象与不可删除的缺口

1. R1912浅析取只在同一活跃非CM一次块、非极大浅三次格及原先行条件。Robert端点Jp1≠j(E)。R1963低d读eα⁻¹Sha(E₀)，R1967正Robert是另一E₄槽/eα；不能互换，全E进入浅支未付。R1981 d=0恰原未重新本原化Pic(O_p²)δ一次矩单位。
2. R1965原低E₄^(−p)全rank1、Sha有限，充分大p的Sha[p]零已经付。R1992 ε负迫负中央非零，零迫原低生成元Q₂八可除；R1997真Selπ=2k_p+2·1_p23，p11/k0排负零。p23的中央零**不**推出k>0；不能把两处全裂三次域密度直接当中央零密度。
3. R2002全p11的原真S类群剥基类后须有t=7九商。R2007 p11/hD三素的原零给D侧27商；e₃非零时全(B₁,t)=(C9,−2),(B₂,t)=(C27,−2)，并且Cl(CD)₃=C3，故9|h(CD)排负零。p23/e₂0给F侧27商。辅2/3类群和低点条件尚不付原p严格d，更不自动付正Robert。
4. R1991/93非堆栈、R1994 j0、R1995 j1728给全部原节点整MW/WC和原循环域真秩下界；R1996同一J₂(p)、F=KQ(E₂)上rank≫√p/loglogp。缺统一相反界或同一角色单位；非p WC局部零未宣称，R1993根号全负不能当矛盾。
5. R1999 H₂=S₃、k≠K、j̄≠0、ℓ≥5|p+1时，每个指定χ有≫√p/log²p真秩和正根号。k虚或E₂/p未歧时付中央偶数阶零；k实且二挠p歧边界保留。Mazur排真域ℓ挠，整非零L谱理想迫原节点差模1−χ零；须同一实际packet非零消费者。
6. K−3/J立方：R2003全排p5mod12；R2001非零余类只许p23mod24；R2000七CM同惰及1728素数Oε(Xε)；R2005排k=K。稀疏不等有限；j̄0的11mod12、非零23mod24仍未排。变化K的下界无上界配合。
7. R1944–45全E给≥logp/(60·30¹⁵)−3真Kani边，缺总错接触界。R1990准确p1mod4环面扭商有近线性秩一商及零坏高度格，未排共同根。R1946/49、1950–56变化导子/九层门未付。R2008的U,V不得删，p次分母不是27次分母。

## 正在推进的独稿与分工

root独占results/open/GAPS/log/HANDOFF；global/height/kummer写各自notes，global继续全局工作。

- **下一优先R2009**：height/global已核R63、R21：h_K>1时，两个同非主class的真split素给同一非实主关系；p>4maxq时潜乘因q≡1modp被排，保同Fp Weil根，F_i≠K。因此不用原坏素支撑。TZ2017 Theorem1.2亲读官方p1138，二元型素q∤disc且q≪disc^694。O₅同纤至少四lift可避q₁。root待核R62的q₁≤8D^(5/2)及实迹降幂；候选p≪D^2786，不先当正式。h_K=1未付。
- global全非零packet有限层a0bf57ab…及Emerton一/二矩da25776a…已root全文核，HK0.1、DN5a、Emerton0.3/0.5/0.6亲读，待登记。before-trace非零不付素水平trace，更不付与原节点整积；辅助水平含ℓ时须核全部分量整性。
- global小旋转cf338090…原ℓ2/3指定n≥5中央零族及j0六邻41b593dd…已root读；不移植小ℓMazurpacket。循环二挠/KLZ21f40383…、同向9/p商e80b4cde…待全文，后者正/反下降均根号负，不推出秩1。
- height同点Baran幂分母3adf0904…待root全文：原G=±3^a b^p与m+n=3^a w²必须同点；固定CM−7阻止有限q窗口全排。全27稿已R2008，Baran/LMO/BBHJM1.3及rank/精度/全点拉回已亲读。
- kummer真低点/四次分子界6a3d279f…、条件幂稀疏78e52441…待root全文。固定E₁全代数域高度比较常数、分式赋值及度≤18 Northcott处理已独核；稀疏结论必须保真实小点/原三同源像条件，不假定总有小点。
- height一般非零余类7f98a381…/51dea5ed…未正式；待核CM S-unit与theta归一。所有已完整结论立即推，不设额外强制审核门。

## 旧门和操作

O1原δ/whole/GH/临界/双上尾/正p补/返回/非主格；O2每d自己的p和全good-mask；O4指定末非包含；O5原404输入；O6实际好扭q≠p、q<p²/4、ε负、真迹非零且界独立变化原导子，完整量词在open与档案。

旧数值探针全部DONE，尤其p983/run47187329247，禁止重跑/扩样。单Markdown<100KB，HANDOFF<10KB，open优先<30KB，根LOG不改。只做证明强制的固定精确证书，记录源码、参数及实际运行。每结论即推，失败保稿退避并继续数学。时长、离线、限流、磁盘或网络故障都不是停止理由。
