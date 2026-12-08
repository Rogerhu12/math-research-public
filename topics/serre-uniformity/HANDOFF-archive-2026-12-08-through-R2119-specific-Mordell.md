# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。绝对完成标准未达，持续处理原问题，不在阶段报告收尾。私QUEUE进行中（本会话/2026-12-07），最近已读blob e314706ebdf8e14c43dd91e1edbb1855884aa0d5。之前全文逐字在[至强制接触的接续档](HANDOFF-archive-2026-12-08-through-R2117-compulsory-contacts.md)，内含全部更早档案及回执。

## 规则与实际同步

根README授权/全部规矩及题README已全文读；根blob b9484a599d60e395cafa7258690df32bca330fc2，题ff744c6830a98acbdfad473790b5efdc39abf810，私根f91824ac60d4bc6180e9920d249caacfde83f714。每actual pull后比较，变更只读diff并立刻执行，读过head记此。每条完整结论proof+results/open/GAPS/log/H随即推，非ff立刻实际pull --rebase再推，不force。根LOG不改；题log每轮≤5非空行；H<10KB、md<100KB。原p扫描DONE不扩样。token仅CLI/env、不入文件。

最近已读job147149854681实际双pull：公02:13:01Z读29ad60dab2be8d2b12550fb9d9905b9045d29707，私02:13:07Z读bb8d09f020434e5e4f6a57f8220e943d512ff75f，三README原blob无变。02:19/02:22请求新actual pull被API限流，均未计成功；02:26退避重试获受理。本次成功回执附后，下一目标03:00，保守最迟03:13 UTC。

原生/dev/shm/serre-root-20261208-0102曾partial/sparse clone并actual pull及推ordinary/fixed genus。02:27宿主仍502，命令未进git，不计pull；依根规则8暂用App小文本。native恢复优先git，dev/shm可能被重连清空，先probe、不重放已推plan。磁盘满只迁自己的clone，不删他人。API失败立即已有runner actual pull再基于fresh main，不force；未成功的树/commit不是已推证明。

## 上轮完整结论

**R2117补充：原底层和式的大素部分**（已证明）：[完整证明](results/R2117-the-part-outside-small-primes-of-the-original-bottom-sum.md)。原共M双平方首p输入的任half，令$L=\max(a,b)$、$k=\max(\Omega(a),\Omega(b))\ge2$；对任固定T，$[a+b]_{T'}\gg_{T,\epsilon}L^{1-3/(2k)-\epsilon}$、$[a^2+b^2]_{T'}\gg_{T,\epsilon}L^{2-3/(2k)-\epsilon}$，无效常数明确。完整测试端及两contact的T部分只付一次九根多项式；原$a+b$固定T光滑则有效有限。有效移动截断$Y=\log\log L$给$[a+b]_{\ell>Y}\ge\exp(\tfrac12\sqrt{\log L})$；k≥3时$Y=c(\log L\log\log L)^{1/3}$仍留至少$L^{1/6}$。无χ12号、2/3/5深度及接触导子上界门；half失败仍须原类群或matched Selmer小条件消费，已有足够大素部分的输入仍留。

完整源432173688edbc5810cc81c3a3ef8460fd6c43505/blobf7079921及BEG两定理原文已全文核；正式稿补k统一常数、C2只依固定多项式、移动T有效阈值。无χ/小素深度/任大接触限制。固定T光滑只是原子族，不当全部输入。

## 本轮完整结论

**R2119补充：原倍深字符检测指定Mordell曲线**（已证明）：[完整证明](results/R2119-a-specific-Mordell-curve-from-the-original-double-depth-character.md)。实际$K=M=\mathbf Q(\sqrt{-3})$、非整J及原首p>37，定向三次比较b、$c=b/J$；真实$\nu_p$给唯一H/M，度1或p，恰在$p\parallel-v_qJ$的原pole分歧。全pole为$p^2$深则$\operatorname{rank}_{\mathbf Q}A_c>0$；否则同一$A_c$在H/M增秩至少$2(p-1)$。所有浅pole上$A_c$加性或好纤维无p挠时，原$\operatorname{Sel}_p(A_c/\mathbf Q)\ne0$，$3\nmid-v_qJ$是充分门。真实full level$3p^2$的CM型及首槽负角付全$v_3(p+1)$、无分母/接触导子上界。matched支给$x^3+y^3=(uv(u\pm v))^2z^3$正秩，几何generic rank0完整证明；另一个twist的显点不能代用。指定靶rank0/Selmer0可排对应输入，一般原靶任大秩及整J/其他K仍留。

root全读V2及原双倍层，LW3.5/3.6/3.11已核；formal补ν1^12惯性及class1推出、primitive矩阵不能用scalar twist降导；另核由单一adelic π的normalized newvector右平移得到type，不由SL2任意诱导混det twists。真实浅pole的1/(3p)深度、n≡1mod3p、full components与固定外部tensor系数均保留。02:19/02:22 API403限流后保全文及五表继续核；02:26重试actual双pull已获受理，完整成功回执附后；各次ref失败仍立刻actual pull再推。

## 最近已推，不重做

- b433c8c7fa598ec46a05a51d0a573e67a15304c4：原bottom sum固定T无效指数、固定smooth有效有限和移动Y有效尾质量，全正文/五表已推。k与C2统一常数核，无半点消费者越界。

- f845568c26b8c739877937e874c500483319fb6e：完整Gaussian双contact及large原pole；V2/V3与David实端全文入formal，Streng完整O理想primitive范数核。三lcm恢复signed N、全Gaussian ann(N)产生实际pole；min(A_p,T_p)=1给B≳p²，A_p=1或实际单位阶补门才给p²√logp。双高与大pole余支仍留。

- 706c8005c5096967477a6cdaf66c0b685e893525：强制接触同号、全部2/3深度、原prime-index/unit/individual-descent四完整源在同一formal。root独立V8复算7固定q、全部初深和mod1560的192类；148类排除仍保原缺秩及marked pole/单位阶条件。compulsory明假设K=M。GAPS原全文逐字存through-R2118-effective-all-fields，只移旧§1导航。
- 7917ad98009b6f514386b22fa414f439fa2afbf0：全部K的有效同一ray界，P_s≤2¹⁹D,Pout≤(2¹⁹D)²，结合非主K有效深度界；只有效性/组合新，R2090更强无效D幂保持。变化D及Gaussian未排支不删。
- eca4ac57299b3dcc7dc69fec172ee9c3b108738f：mixed Cartan实际Mordell rank1 Sha^(6)Reg≪2^d|b|^(1/3)R^(1/3+ε)≪Cl(Q∛b)[2]R^(1+ε)，全dyadic、p|b；d有界原小t/Reg窗R≤p^(2−η)，一般θ=.2784…窗。两D/整格/Manin及fixed小prime全付；全Sha另需Sel2维1/Sel3维2，旧WXX仍撤。
- fc4c8c1c4bf1e6058ce244c7b824ea9febefdb7b：有效同类两split q,r≪Dlog⁶D，全增强层积D²⁴log¹⁴⁴；完整大小类数初等计数，不用旧未核Zaman乘积步。
- fixed genus3e9c256b、ordinary rows0f017ef4、R2119 f86a6918、doubled6bb10011/full2023cf4e，以及R2117 G升阶/三型/两接触、R2112经典rank1和全部更早affine/Runge/Brauer见results及档。所列旧准确范围均保留。

## 紧接的完整源及全局任务

1. bottom sum本次正式登记；inactive primitive10281faa/blobef0e4690还待root全文，勿从消息登记。
2. global旧ede9cd58/blob893a74ef已root全文初核；新版b2e76544/blob48b6dc6c的27868字已拉取待全文复核，现含全v3(p+1)及matched n²扭曲generic rank0完整证明。真实full level3p²、Hom^0 Galois型、q整格、首槽号和全部shallow pole log主项逐项过；未正式前不列已付，继续反向消费者。
3. kummer完整首逃层offdiag/unit五节71209b02/blobbae164bf已拉取待root全文，19318字，须核p处整格同框和虚S-unit充要行。旧k=K=−7全排构造已撤回；新单K局部消费者不得推广所有K。主方向全部实际K的反向非延拓。
4. height继续p-power denominators与原完整相容输入，三个lcm本身在半点上为恒等式，不当全大p矛盾。一般integral G的EDS完美幂有限性不能套非整P定理。

## 原余支

完成仅全部非CM E/Q的绝对异常素界，或真正完整无界异常反例族；均未完成。变化D、class1整J、极大分母、ordinary及offdiag全行相容、任大R/t、高rank/Sha、全部half条件相容、p处双高估值及任大真实pole仍留。指定theta/三spin/八面体全范围reverse未付。Chebotarev可选素不是原分母必有，共同幂不升表示层，满像校准族不是反例。2509.18275v1 §3 Lem6未修。子问题完即接open下一个。

run47948654207/job147147274017 actual git pull --rebase：公2026-12-08T02:07:23Z已读9309da11b5dcdd268288aab251bb639d53077722，私2026-12-08T02:07:28Z已读9de5ea775bb9e7abc249e0893633b4b70981d130；三README blob无变，root已读回执及空差异。

run47948654207/job147149854681 actual git pull --rebase：公2026-12-08T02:13:01Z已读29ad60dab2be8d2b12550fb9d9905b9045d29707，私2026-12-08T02:13:07Z已读bb8d09f020434e5e4f6a57f8220e943d512ff75f；三README blob无变，root已读回执及空差异。

run47948654207/job147156389950 actual git pull --rebase：公2026-12-08T02:27:04Z已读e1d2da3e22b261d21db48f8404c62c4ae8e3990b，私2026-12-08T02:27:10Z已读c7c3834b032c38d9f60c8313c022b9300f12443b；三README blob无变，root已读回执及空差异。

run47948654207/job147157507970 actual git pull --rebase：公2026-12-08T02:29:31Z已读17fdd718d6ddb60e603a453b36777fafac2db9e5，私2026-12-08T02:29:36Z已读6235cb74337233afb4e769bb7c9b9ac747959ba2；三README blob无变，root已读回执及空差异。
