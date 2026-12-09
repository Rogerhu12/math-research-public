# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-power_density.md](HANDOFF-archive-2026-12-08-before-power_density.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：power_density

**R2119-power-sized-rotation-indices-and-a-density-zero-set-of-actual-eisenstein-coefficients**（已证明）：[完整证明](results/R2119-power-sized-rotation-indices-and-a-density-zero-set-of-actual-eisenstein-coefficients.md)。真实Eisenstein系数轨允许power-sized kernel：每δ<1/4及η>0，a≤18p^δ、C≤p^{1−2δ−η}时，在每[P,2P)外仅一套O(P^{4δ+ε})有效exceptional p，两sign同时分别rank0/multiplicity1；例外集独立全部E、导子、CM向。用短向量projective阶h的整数Norm(α^h−barα^h)与min(1,A/h)加权总预算，把旧union的6δ改4δ；保全部dyadic层与真实rational-multiple取消。固定k真primary projector后，BT控制p+1小素幂部分；先P→∞后k→∞，推出存在任原E及正号family且C≤p^{1−ε0}的系数p并集自然相对密度零，无ω/height门。两faithful向皆通过时，密度一的p上每个真输入U′>p^{2−ε0}；ω(U′)≤1的全族系数p密度零，允许任大单contact及bad自身p。这是实际输入的统一密度约束，未证明有限，更未排单个孤立大p。

主线全文亲核：Σh h min(1,A/h)≤O(AH_R)，按所有短α求和给P^{4δ+3ξ}，阈P^{-ξ}后exception P^{4δ+4ξ}；actual quotient d=h/gcd(h,a)，长/短两段与O(logP)个annuli均支付。归一化正/负main与a2^ω√(C/p)实际导子门严格；所有E共用同一个exceptional set。BT使用Montgomery–Vaughan1973刊本Th2(1.10)，根已打开作者PDF和页121；ℓ^j>√P尾O(P^{1/2+1/k}logP)，选大bases再加2,3只用k+2个差。固定k先取极限再k→∞，不要求HP阈有效或统一随k增长。孤立大p及普通类数仍保留。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：auxiliary_orbits

**R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve**（已证明）：[完整证明](results/R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md)。任实际非CM E/Q 若有原异常p>37，则每个辅助素数ℓ（含p）的全部循环ℓ核均为单一Q-Galois轨，故Φℓ(j(E),Y)不可约。Lemos先排有理同源及split normalizer，Zywina小素完整分类中5的index3群亦在split normalizer；13的S4三个仅存非CM j各有−13负估值，与原p整除负估值矛盾；≥17再用Furiò–Lombardo排index3。满像ℓ≥5在任可解Galois扩张仍传递（SL2完美）；满像3在原二面体D_p及D_pM仍传递（GL2(F3)二次导群Q8）。只限裸循环核，不混六根标记相位；两个非满辅助域的非二次交域及小2/3层仍可能分轨，未排这些第二向量或原全部p。

root逐段读完proof；亲开Lemos刊本Th1.4、Zywina各小ℓ群生成元/Th1.11/Prop1.13、Furiò–Lombardo v2 Th1.6，及BDMTV2019刊本Cor1.3和2023刊本Th1.1/§5.1三j。逐项核13分母无抵消、潜Tate至多二次惯性仍含p幺幂；非CM同Hom秩一付Φℓ根互异；满GL的SL2完美与3的Q8射影V4付可解/亚交换下降。不存在额外原p扫描，也未声称加权Hecke相位无关。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：two_rows

**R2119-two-prescribed-character-values-can-be-avoided-at-every-original-pole**（已证明）：[完整证明](results/R2119-two-prescribed-character-values-can-be-avoided-at-every-original-pole.md)。任K、任非整原J的每个真浅pole、每个同一CM型，在R,S≠1且RS≠1的任两指定角色值u,v之外，必有一个真实χ同时避开两值；允许同子群或相关子群，无额外p阈。原f(t)和f(t⁻¹)=c/f(t)若被两row覆盖，互逆权四差给两对和及倒数和相等；μ_p∩μ_{2(p+1)}=1排零和/交点，迫矛盾。故任两full primary parts同时发生，ω(p+1)≤2则真primitive；每C3和C4的全部有向值亦各非空。局部谱在s_q q次幂下稳定，若3|p+1且s_q q≡−1(3)，上述primitive会同时给两个CM半轨；K=M真实pole永不满足此交换测试。任意ω的primitive、整J及全p排除仍未证明。

root全文亲核：S_q⊂S_ι靠同CM tangent formal log与n分母可逆；对f∨用互逆权，无Sι=−S假设。四项中A与H位置不同且无−1 μp比，和非零；R=S时两中间点重复仍无跨对相等。C4孔coset为0,w,1,w⁻¹，单行缺失迫(uw)^3=1与ord w=p矛盾。field Frobenius是qS=s_q S，乘数q>n可逆；两CM primitive轨仅由3分歧区分，K=M的极点测试确无输入。已对原generic_rotation及deleted_rows去重，本条新增所有实际p>37的无阈两值/三四向，未改固定k旧阈或宣称全ω。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
