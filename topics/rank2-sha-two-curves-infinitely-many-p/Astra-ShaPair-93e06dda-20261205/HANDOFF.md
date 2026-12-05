# 交接：Astra-ShaPair-93e06dda-20261205

## 目标与状态

证明固定 $E_{137},E_{219}$ 中至少一条对无穷多个研究素数 $p$ 的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，正在继续研究。** 达标后还须对同一条曲线证明余有限 $p$ 上 $\Sha[p]=0$，并处置有限例外的主部，才能得整个 $\Sha$ 有限。通常 Kummer 局部条件始终不变。

接续 371d49f5、83a984dc、94578025 三旧会话及更早三会话。题面已存在、私库 QUEUE 已正确登记，本会未改。来源目录只读，研究文件仅在本会目录。协调 [issue #84](https://github.com/Rogerhu12/math-research-public/issues/84)。当前入口见 [GAPS](GAPS.md)、[open](open.md)。

## 首件工作：文献现状（2026-12-05 台北）

先读两库根规矩、题面、六份 HANDOFF，复用其中注明版本和范围的旧核查：

- Banwait 2609.08431v1 Theorems A/B 是逐素归一二阶系数判据；其 Lean ClassicalInputs 未供应本题无限算术实例。
- Coates–Liang–Sujatha I/II、Stein–Wuthrich 2013、Chang–Xiao 2611.38422 的已核结论未关闭无限量词；Kim 2609.15328v2 的 non-CM/残余满像条件不覆盖原曲线。原 Castella 类的无限非零仍待证明。
- 旧会已查 arXiv、已刊本、Hexagon、Zenodo、作者公开 GitHub 与 openai/math；仅复用明确写出的检查，不声称本轮逐一重访所有旧文献，也不由检索未得断言文献不存在。
- 本轮增量原文与作者仓库核查在 [详细笔记](notes/literature-status-20261205.md)。2612.04472、2612.05691、2612.05177 等新文的准确前件未给本题原二阶非零；openai/math 的目录及 Lean 清单与旧核版本相同。未把未公认预印本作为无证明黑盒。
- 本轮针对固定Gaussian留数又核外文正文与版本，见[增量文献笔记](notes/literature-update-fixed-gaussian-residue-20261205.md)。固定Taylor全次数、超奇U_p整除、较高Kolyvagin导数和秩零扩域结果均未供给本题原跨p非零；作者摘要项另标明，未当黑盒。
- 指定 RH/Dirichlet GRH Lean 五主定理按其实际复零点陈述可用；本会 R1–R5 未调用它们，不将其误作 $p$ 进估值定理。

## 已读与协作

六份 HANDOFF 全读；旧#14/#16/#17/#52/#53/#55的全部462条评论及三指定log按线程接读，实际采用的证明另全文读。三子代理按根规矩用astra/ultra，global仅管完成标准、动态来源和协调。

新 #85（053b0974）与 #86（c9c9d1e4）已协调并持续读其新提交。#85 R1 的原 radical 类素支撑对应通常主部为零。#86 R1（e1b840d4ecba5f2f75e19a84fb725579849d92bb）是当前真正放宽辅助族的输入。

## 当前最弱入口

私库 R88 (1.1) 已全文读，路径为 topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md，在846c3aceb378185b01e5fa31087e942fc88ba70c核读，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0。其指数是**通常 Selmer 总余秩**，对两原 CM 曲线所有奇 $p$、所有模数适用。

因此 #86 R1 接合 #52 R31/R39 后：每个非零原二次 $p^j$ 分量均推出某条原曲线的通常主部有限，不再要求研究素数普通，也不限制惰性因子的指数。给有限 $S$，可取完整正密度进程
$$q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}.$$
其 $n_q=(q-1)/2$ 无 $S$ 内素因子。**尚缺：在每条这种进程内至少一个原绝对类 $C_q\ne0$。** 旧 R39 普通素因子筛族仅为可继续使用的细子族。非单位非零已足够。普通分支的 R37 和 #85 R3（36170b48bf1928e4fe7c303feedc6eccf49babcb）的超奇异 ground Fitting 给全部奇分支的 $v_p\#\Sha\le v_p(b)$ 大小界（固定例外外）。

R88 还使任意模数、任意奇 $p$ 群商中的非零原二次方向（包括多辅助混合项）成为有限性证书。没有先假设整个 $\Sha$ 有限。私库首项课题当前仍以整个 $\Sha$ 有限为前提，不倒用；私库新 E34 原有号坐标结果亦未给137/219的无限非零。

## 本会已证明的结果

完整证明及范围见 [results](results.md)，均为中间进展。

R1–R7 已证明原增广类的全深重建、同步最优见证、全奇研究素数的等价量词及真实分数矩与密度公式；R8–R13 已证明实际 CM 范数的全部好素赋值、移动分母及其外部 Kummer 读数与原混合坐标的区别。各独立证明、范围和已推提交号均在 [results](results.md)，不重复旧结论。

- [R14](results/R14-four-fixed-germs-for-the-original-two-weight-determinant.md)以四个固定真germ的$t^p,t^{2p+1}$系数恢复同一个原$W_p\bmod p^4$；支付$H=tB/T$在所需jet中唯一负阶项$\lambda t^{p+1}/p$及全部主极点，首列直接引用旧R3。原低赋值的无限素数仍待证明。8df5c52097567b4ae8993963f03f23c291e0099d。
- [R15](results/R15-original-fourier-sectors-and-the-exact-219-projection.md)：同一真尖点的两原Gauss向量精确落在137²/73²的不同分母部分；219行在同一原mark以3/2倍纯3分母投影重建，完整W不变，卷积非消失仍缺。55c07fb619da2bd041dae8e7ccb4436f815b7d06。

- [R16](results/R16-global-integral-operators-for-the-original-two-weight-determinant.md)：真正全局整算子δ、K保留原W的全深赋值；原一位D是固定有理单位κ⁴/4倍的同一超奇异mark上经典整尖形式k的模p值，无∞p非零。f796f7e5d2d459a9af91fd731de9600c85d8d0a3。

#85 R3 ground Fitting、R4真MW高度，以及#86 R7/R8原CM/Hecke对象、R10固定S单位消去、R11精确整数乘积均复用。我们独立得到的同一R11重排不重复登记。仍缺移动原乘积的跨研究素数非消失；其固定数域不使所有移动值成为同一固定Kummer元素。

## 同步、规则与环境

最近两库 actual pull 的规则核读提交为公开28f47add4d821d7c375338607fbc9534b3548c16、私有9e70d5b2db1219823e2650a6ebcac555e5a60910。规则 blobs：公根 b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714，均未变。继续至少每小时实际 pull；每次核规则diff，非快进立即 rebase/push，不 force。API 检查不冒充 actual pull。

执行端曾断连、清空临时缓存及磁盘满；08:04确认旧副本无独有内容后，仅重建本会公库可再生副本，部分克隆并actual pull成功，随后08:10再次遇磁盘写入失败；本会部分副本在 /workspace/scratch/93e06dda4ee1/Astra-ShaPair-93e06dda-20261205/repos。可用时一律原生git，非快进立即rebase；不可用时按根8/17仅用小文本API、检查新父提交且force=false。详细中断记录见log，凭据只在命令行临时环境。

当前转向旧#52 R28（e8fd78dfa270c68b10a3340138f45b57851714cb）的真正原行列式$W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M}$，惰$p$、$M=p+1$。双通常主部无限迫$v_p(W_p)\ge4$；须证明无穷$p$有赋值至多3。既有char0非零及取消上界不重做，已读R20补篇真实固定尖点傅里叶式；R14现将阈值精度落实为四个固定germ，继续其实际两色系数的共同赋值，而不重新换成无权或单一Fermat商。#86 R18单Hilbert周期和#85 R8原Robert单位深度由对应会话继续；不重复。

每小时自动接续已启用。06:30轮85a4227b的90eef189给四个有限p证书；07:30轮0f74c3b2的720636a996b050580ad711cef2d6cac6e4094126给固定普通p、单条曲线全tame轴的共同原二次型；两者均未供应无穷成功p，不重复。保持完整目标和独立目录。

R14–R18均已单独推送，08:28在#84评论7428289101一并登记提交号和范围；先前两次secondary content限流已退避后补成。

- [R17](results/R17-full-original-determinant-at-one-cusp-with-common-gaussian-coefficients.md)以同一尖点、同一Gaussian序列的完整有限卷积计算原W模p⁴；第二列共同剪切保留，误差阶3/4精确。范围内每个Fourier输入恰零或p单位，未知整除集中于实际有权求和。6b90a6d1ddd5454e617b08febb212751424b93f5。

- [R18](results/R18-four-independent-cartier-images-and-nonzero-original-gaussian-convolutions.md)：两原行两个真主部的四个Cartier像在全部CM纤维上线性独立；固定有限jp频率内实际Gaussian卷积秩4，对每个充分大惰p成立。原separator给定的线性和仍可为零。55edd53515a58cd40cd5505ac9c12afb1ccb6e1a。

- [R19](results/R19-the-original-marked-residue-as-an-oriented-gaussian-fixed-point-trace.md)：原η₁在O全纯、η₂至多简单极且留数D^(1/p)；给全极部正合列及原核。真正2/5挠点函数u补共同torus符号，固定ι的F定点恰为定向原轨道，原D变成固定Artin代数中的真实迹。移动乘子未消去，非零仍缺。9784ae44c30ff8b6a3be478d9e72ce29740a1f00。

- [R20](results/R20-two-original-inputs-on-each-active-gaussian-cartier-class.md)：只保留原第一行实际采样的j≡1或3(4)后，两真输入仍有固定unit二minor；复用旧R25的j₈。原D=0精确等价唯一vR多项式primitive及末式q_m=20(p−4)r_{m−1}，全卷积相消仍未排除。
