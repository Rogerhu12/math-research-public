# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。题面 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。完整证明见[结果目录](results.md)，准确缺口见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原生角，literature 做实际双曲几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件见[文献索引](notes/literature-handoff-index-20261206.md)及其链接；[最初核查](notes/literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题及私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用 Th.B/Rem.1.3.1：已知两MW点不自动给 generalized Kato 类非零。finite MT arithmetic entry 与 BD/MT 解析 leading formula 分开，后者的未知 BSD 因子未作unit。Pollack–Rubin/通常control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella及整BSD、p进高度、toric μ、derived class/polylog均按原文前件使用；无已核来源给这两个原rank2源的 principal 非消失。12月6日重核三个指定预印本及 Burungale–Kezuka 2612.05177 arXiv histories，版本未变。

指定 GRH 只按实际 Lean 陈述使用。Bachmann f4299ce9096c29d65393aec86c31cfbd94ba0ac7 的主定理与同提交CI axioms已核，仅propext、Classical.choice、Quot.sound；分别无穷没有共同split子列或原Robert接口。固定Gram秩亏机制也已读，未把原两标量同零冒充它。

最新[regulator/对数乘积核查](notes/literature-increment-integral-regulators-and-log-products-20261206.md)：Longo–Vigni已刊2026文的 almost-all-p integral regulator 是Conj3.18，并被作为前件；权≥4/non-CM等适用性另不合。Hexagon对数乘积抽象属Ga/Gm，并非本原rank2椭圆height；未核其Lean证书，未采用为证明。更早irregular Stark/Asai、Brumer/parity、原units、固定29与height核查沿索引保存。

## 已登记接口与当前工作

截至R147首补篇的完整接口、方向纠错、来源和同步史见[交接归档](notes/handoff-through-R147-first-supplement-20261206.md)，其链接保全部旧版本；所有证明仍在[results](results.md)。归档不表示未闭缺口已解决。

**原方向与通常whole-primary：** e69abd5d纠正positive cycle=V_barΠ、Weil商VΠ、η后barρ⊕ρτ137；literal Φ、原角和old双标记保留，T5函数4i、push−4i。R129/R137给两原曲充分大split/inert p每层通常Sha的原角约束；137同一$c_p\in\mathbf Z_p$非零足给whole有限，split反向R131已证。有限例外未全部完成。

**真全深比较归先：** 私957/R363（73d911ee/c6213d7e）含所有singular Cartan、不除N；R364（f4e4f6a0/f8464483）给negative实角$jB=\xi c_pjV$、虚角0，$V=[2b]v_0+[Q-1]w_{iP}$，$V^N=Z^{2b}$，C=I时$jV=-2r[i]s$。全有限域$B^4=V^\xi$仍未证；固定29为旧R359/361所付。9d2/R1全深分布（e224b291/b2a9f1dd）已全文归先，几何供给不消$c_p$。

**同一旧源：** R132–143保原unary、U_ar、j、old Legendre、全μ4及两个独立标签；共同三次section已重建两源，尚未证明任一原检验水平非零。R143补篇给真实两原j同零、两个reference log同非零的正密negative辅助族，故reference质量不够。R144（964fdc0d）实际positive study p0=51093433与negative Q0=15641同步同$(p_*,106p_*)$、不同真dyadic因子和prime-to-p新增odd ray，得全深$M_{Q,j}=4c_p j(M_{[i]S})$。Miller读取unit尚不证明原M非零。

**R145/146：** 两支真实速度保U_ar余值，function-norm K₂恒等及完整Γ–Shapiro cup只把局部ε读成同$c_p$；最小底域和$j(\varpi)=0$额外前件保留。原positive零簇给rank31+48独立非挠点，abelian点迹零；ordered137-pencil归一E₁，原χ-Albanese零，完整μ4的mixed Poincaré线相消，非恒截面仍在。固定conormal数不冒作原角。

**R147（4e51df10、df951497）：** 原137两分量恰为fixed order17/34 theta的二维trace关系；8768级Sturm2208、系数span14、Gal稳定子1及原完整ray bins/Euler乘积双核。两真单侧F/S减双侧Ψ补齐right-kernel两轴，整式$\mathcal P U_Q\operatorname{Tr}(\beta\Omega_Q)=H'_Q\mathcal P f_\Pi$含全部Q次幂。Q41,n17右轴aug=−1+2i，不能偷用左image迹。第二补篇把χ8换为同一两表示的真2-old translates（只在P后），保F/S的[2]/[4]相位；固定Π=AI(ρχδ)的实际tensor分成原E137/E1的相反平方射线和两条fixed order17槽。仍须独立评价原completed period。

**最新接读归先：** [来源增量](notes/source-increment-heights-total-length-fixed37-and-ray-symbols-20261206.md)记录私957/R365、R367、R368及公7c95/R1，root全部全文读、global独核R367。R365的$\Theta'_r=-2I c_p\mathcal E j/\log(1+p)$保usual primary有限前件；$(4dc_p)^2=2q_p$另需cyclodet非零。R37混合MW高度非零不取消此有限性前件。R367付整个长度$\ell\Sha[p^\infty]=2v_p(c_p)$（原大split饱和range），无独立跨p非零。R368付第二枚fixed37的usual Sel=2、whole Sha=0及$c_{37}=1/4\bmod37$；双窗仍有限。7c95在真实orbit fields内可任意改ε而保augmentation/其他local cups，但未保原moving norm，准确约束R145余下工作。

**R147第三补篇：** 原单侧ray至8768层的未归一trace第一系数恰H′_Q；两exceptional字符的old correction对所有奇数模数首角消失，含17整除角群阶。完整AL/Gauss/Euler/dyadic因子已root/global逐式核，未独立评价c_p。

**R148：** [真实mixed曲线](results/R148-the-fixed-mixed-curve-of-the-original-angular-section.md)由原A/B、A/C的两degree34映射给smooth geom integral genus1089；lift到E₁² geom integral，唯一四重点及四节点后genus18487。1009全resultant/gcd证明支值分离，原jet $w=\epsilon(z-770iz^5+O(z^9))$与node域K√482精确核；proper μ4²不变H¹为两augmentation sheaf tensor的2178维空间。branch差在两个ambient E上的像为零。最高Q−1原Cartier functional仍保完整frame，未冒作proper Frobenius特征值。

**R148补篇：** 73处完整1089方阵HW、四独立LU及cyclotomic有限像筛root/global独跑，几何E₁重数1089→4→0，已证Hom(E₁,JacD)=0，连其73几何特化也无此因子。只对每个预定有界扩张度给有限残余谱例外；原relative/marked/frame未删。

**R149：** 实际tensor全部32固定order17 critical L值已证非零；548L/Ω精确Néron周期与Eisenstein非全纯修正保留，good7806809处36992扭点项全证书root/global不同算法一致。因此这些固定伴值除有限p全unit；不替代原c_p或generalized Kato special类非零。

**R147第四补篇：** 原两weight1腿全去χ8，4384层只留137 simultaneous unipotent depletion；原17664 dyadic逐项与真Q89 order11 period双核。原Π trilinear向量已明确，有限ray非零不代varying p导数。

**R150：** primitive split p^e原单侧全迹两个cell及old Hecke行已付，体积/Gauss全消后给精确linear period；ordinary α^-e/Ver分布保原physical首矩。两个depth局部DFT共160式native通过。Hsieh指定star向量/对偶Π与special类仍须独立比较。

**R151：** 每个真137角已保完整theta frame化为固定T+的4iJ=Res Φρ^Qω，odd双腿/唯一mixed消零branch/33unit均保；top分母通过Φ(O)=0精确消去。原X-line Hasse式和Q73 degree5000 marked证书root native通过。二次contact被Cartier消，不冒作非零。

当前继续：primitive p幂完整trace/ordinary归一与其互反；真实single-angle marked残数及非分离moving units。只有无穷不同p的通常Sha结论才算首目标，两个原目标均未完成。

## 实际同步与规则

23:46执行端恢复但临时盘对象缓存已清空；旧工作树原件保留，另建isolated partial checkouts。23:48两库均实际pull成功，公b38e5945、私50fb04a0；三README blob不变，本会162文件逐blob对账，仅6份已知末尾换行差，实质全部一致。此前API结论已全部在实际公库，issue补报7467189764。R150已native推401fccca，实际rebase读819f6905；23:55执行实例再次更换，已核稿暂按规则门CAS，恢复后对账。完整操作与旧同步见log/归档；API不充作actual pull。

- public_read_commit: 284080ab9919cb56a4b28c9507ca405cb555f5d1
- private_read_commit: 50fb04a04fd54f7d9432bea4939e6f90c2a7ea90
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

两库actual pull至少每小时、每次核README差异；非快进立即rebase再推，不force，只写本会目录。令牌仅CLI临时环境；HANDOFF<10KB、单MD<100KB，活跃log每条≤5行。
