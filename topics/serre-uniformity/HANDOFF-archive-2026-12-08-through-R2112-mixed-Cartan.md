# Serre uniformity 接续

会话：Astra-serre-272e3495-20261206。目标仍未完成，继续处理原问题；不在阶段结果收尾。私QUEUE本题维持进行中（本会话/2026-12-07），最近读blob e314706ebdf8e14c43dd91e1edbb1855884aa0d5。本次前全文逐字在[至固定属Heegner的接续档](HANDOFF-archive-2026-12-08-through-R1712-fixed-genus.md)，包含全部更早档案与操作回执。

## 授权、规则与实际同步

已全文读根README授权/全部规矩和题README。根blob b9484a599d60e395cafa7258690df32bca330fc2，题blob ff744c6830a98acbdfad473790b5efdc39abf810；私根f91824ac60d4bc6180e9920d249caacfde83f714。每actual pull后比较；变更只读diff并立即执行，读过head记此。每完整结论完整proof+results/open/GAPS/log/H，随即push；非ff立即actual pull --rebase/retry，不force。根LOG不动，题log每轮≤5非空行；H<10KB、md<100KB。token只CLI/env。原p扫描DONE不扩样。

最近双库run47948654207/job147121580884 actual pull：公01:12:36 UTC读8d75dfd1431fb2897acfe8ba19b6cc26d0f844a9，私01:12:44读9c9330360b8913501754fe2645380caec78f9b1e；三README blob逐字无变。此前job147115423930公01:00:22读3e4cc22e、私01:00:28读3280992b，回执全在档。root01:25重新成功读01:12日志，01:25:55重跑当前job147128219142；本次完整回执附后。root已读job147130976586：公01:32:01 fa27082059573a81ea3e3259b0165d3b6c6773f4，私01:32:09 4bd8d32f14d421ceed4d1b90d5f792a599431a92，三规则未变。01:37再次actual双pull的完整回执附后；下一目标02:20，最迟02:37 UTC。

原生/dev/shm/serre-root-20261208-0102曾完成部分clone/稀疏checkout及所有actual pull。普通class已原生推0f017ef4d4a40d8684e7e06d07df1177d653a9ba；fixed genus原生推3e9c256bf4d9734a018c9bd2bf494313a0c1043e，01:10:04读0dcaa7b38f69f4d41367777c63cfa9ae338d6a04且两README无差异。01:21及01:25:55宿主502未进入git，不计pull。API01:16–01:25限流，已保完整待提交文本、退避后恢复；按根规则8暂用App小文本，native恢复优先git。恢复会清/dev/shm，先probe不得重放已推plan。满盘只迁移自己的clone，未删其他会话文件。

## 本轮完整结论

**R2112补充：混合Cartan Heegner与原Mordell秩一大小**（已证明）：[完整证明](results/R2112-mixed-Cartan-Heegner-maps-and-the-actual-rank-one-Mordell-bound.md)。每个cube-free非cube $b$ 的实际解析rank1曲线$A_b:y^2=x^3+b^2$，无局部三同源比限制、含全部$v_2b=0,1,2$，$\#\Sha^{(6)}\operatorname{Reg}\ll_\epsilon2^d|b|^{1/3}R^{1/3+\epsilon}\ll_\epsilon\#\mathrm{Cl}(\mathbf Q(\sqrt[3]b))[2]R^{1+\epsilon}$，$d=\dim\operatorname{Sel}_2$。两真实辅助D分别控制2/3分母；有限三进整格与实际对应次数付每个Cartan位置恰一份3，潜在ordinary BSD移除Manin普通部分。原负支两类/小t/Reg假设下，d有界恢复$R\le p^{2-\eta}$窗，一般d给$R\le p^{2/(1+2\theta)-\eta}$、$\theta=0.2784\ldots$；含$p\mid b$。仅Sel2维1且Sel3维2时控制全Sha，任大R/t与高秩仍留。

root已亲读BF Cor2明确含2/3、BT所有prime converse、Matar0.3/0.11与BES Prop34表。完整finite Vβ residual heart及Q(c)非零、实际GL2模空间整对应、degree比与CCL高度/period归一化、q2 sign型全入formal；Pastén旧核Eisenstein给v2/v3统一界。旧cm_size§9同步说明独立恢复窗口，旧全BSD不消费。

## 前轮已推的有效同类素数


**R2118补充：有效同类双素数与全部原Cartan深度**（已证明）：[完整证明](results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md)。每个普通类数大于一的虚二域有同一非主类的两枚相异split素$q,r\ll D\log^6(2D)$，常数绝对有效；$h_K<\log^3(2D)$时更逐指定非主类有真素丰度。格点最短向量、primitive理想计数和精确容斥独立付小类数支，不用未核的Zaman乘积步骤。对同一实际K、原最高深$h_p$与$k_p=\max(h_p,\min(2h_p,v_p(d_E)))$，$\prod p^{k_p}\ll D^{24}\log^{144}(2D)$，同准确阶m组为$(D\log^6(2D))^{2\varphi(m)}$；整j或全部pole有$P_K^2$深时$P_K\ll D^{12}\log^{72}(2D)$。同一整B_m消费所有原p，重根模p不失深度；变化D仍留。

已推fc4c8c1c4bf1e6058ce244c7b824ea9febefdb7b。完整proof已把原大/小类数两支都换成有效初等证：h≥H³时X=DH⁶,y=hH，Chebyshev主隙2logH；h<H³时z=H⁸，至多3个小split与log₂h个小ram，精确容斥误差h+sqrt(X)h^1/4，惯性norm=l²扣除保留V，primitive理想界付全部余下小素。全B_m是整系数对称多项式直接在有限环评价，不假装重根可升到特征零原根。q,r可避2,3。旧Zaman v1(4.10)乘积重计未核，正式消费者完全不用；不宣该引理为假。

## 最近已登记结论

- R1712固定属Heegner已推3e9c256b：[完整证明](results/R1712-fixed-level-genus-Heegner-points-and-unconditional-twist-windows.md)。四固定CM二扭rank1，固定b0/Σ及Σ外Sha整除，C·ShaΣ′Reg≪D5/6ε；原扭12/5窗口。同一full genus和不除类数；NelsonTh1.1用真正二扭Eisenstein平方付Weyl。旧全Sha(BSD1)仍条件，固定小素Sha未付。
- R2118全浅pole普通class行已推0f017ef4：F=Σc_qL_q所有c_q非零，ray角色充要、加权最低深度至少两项；无限K与单pole整进程全满像。原j−1728=c6²/Δ符号已修。角色存在不造E。
- R2119已推f86a6918：类数一非整J的den^(1/p)超所有固定p幂；全有限地饱和Fourier给每型rlogden≪p²logp，全p²深pole时r0。真原实S3下同F2/F6两次增秩和解析阶≥5；多数/全部增秩尚无反向矛盾。
- R2118倍深已推6bb10011；全深已推2023cf4e。有限平坦实际商、同一CM比较、普通虚p幂理想缺陷、准确pole惯性已完整；本轮新界取代旧D8358/4179弱界，不从字符推表示升层。Studnia局部先例已注明。
- R2117两接触8b9b9a9c、R2112经典rank1 4fd91dc0以及更早G生成元升阶、三型、全范数族/affine/Runge/marked/Brauer均见results及旧档，不重做。旧经典Sha^(6)Reg≤R5ε包含p|b，WXX全BSD仍未付。

## 接着消费的完整源

1. mixed Cartan全dyadic及两D消分母本轮已正式，见上；旧classic与完整固定CM二扭formal仍各自有效。后续专耗原任大R与更高秩，不重复推出同一窗口。
2. height129733b6实端Davidk3已读；固定小contact ae622119/blobeb369db6与inactive primitive 10281faa/blobef0e4690尚待root全文。最新固定T粗部与Gaussian原始分母源正在写；后者使用固定Qi点H=(i,1+i)、(i−1)H=G及两真实中心，须全文核Streng(3.24)与两标签原q映回，不从消息登记。
3. kummer同类note修正版48fc0e8c/blobc9d607ea与旧Zaman源勘误3ede3d25已推；本轮formal完全自足。新同二挠号多K有效ray-Minkowski 0a537da4/blob239d57de（10141字）root已取全文待读；R1314单p/R2090多p无效界去重已做，须付全部原符号和深度后才登记。
4. global继续同一原F和每个指定g的反向非零：跨变化三次域平均不代给定F，固定CM全层扭的新增p²群不增原cusp轨，同d的CM/原E Selmer比较未付共同扭存在。没有可声称的全族高秩矛盾。

## 完成量词与原余支

变化h_K>1的D、类数一整J、极大原分母、所有ordinary行相容、任大R/t、高秩/大Sha、全部half接触相容仍留。同一原theta/三spin/八面体或固定CM标曲线商的反向非消失未付。Chebotarev可选极点不等于给定分母必有，共同幂不使表示升层，满像校准族不是异常反例族。2509.18275v1 §3 Lem6缺口未修。完成一个子问题立即接open下一个。

run47948654207/job147128219142 actual git pull --rebase：公2026-12-08T01:26:14Z已读d565164030952b56714a851a11506947e3bf9c54，私2026-12-08T01:31:06Z已读3cce522451efba29d07e6888075ba474583d2fd9；三README blob无变，root已读回执及空差异。

run47948654207/job147133454935 actual git pull --rebase：公2026-12-08T01:37:16Z已读055ab59b915f8b044b91cd4590c72daddad7d1cb，私2026-12-08T01:37:24Z已读a0a6417d18bc43a762e4e953389f94c9bf44f6b7；三README blob无变，root已读回执及空差异。

run47948654207/job147135923424 actual git pull --rebase：公2026-12-08T01:42:35Z已读a42db206e86eea13b5dd6031f137962b9acfcf67，私2026-12-08T01:42:42Z已读55322d07408c8eba95b6e8065711e9da454a85e0；三README blob无变，root已读回执及空差异。
