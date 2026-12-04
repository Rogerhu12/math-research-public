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
- 指定 RH/Dirichlet GRH Lean 五主定理按其实际复零点陈述可用；本会 R1–R5 未调用它们，不将其误作 $p$ 进估值定理。

## 已读与协作

六份 HANDOFF 全文已读。旧同前缀 issue #14/#16/#17/#52/#53/#55 的正文及全部462条评论按线程接读：arithmetic 读 #14/#52（88+49）及94578025日志；global 读 #16/#55（95+59）及83a984dc日志；literature 读 #17/#53（132+39）及371d49f5日志。实际采用的证明另完整阅读。三子代理均按根规矩指定 astra/ultra；global 专管完成标准、其他会话及来源增量。

新 #85（053b0974）与 #86（c9c9d1e4）已协调并持续读其新提交。#85 R1 的原 radical 类素支撑对应通常主部为零。#86 R1（e1b840d4ecba5f2f75e19a84fb725579849d92bb）是当前真正放宽辅助族的输入。

## 当前最弱入口

私库 R88 (1.1) 已全文读，路径为 topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md，在846c3aceb378185b01e5fa31087e942fc88ba70c核读，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0。其指数是**通常 Selmer 总余秩**，对两原 CM 曲线所有奇 $p$、所有模数适用。

因此 #86 R1 接合 #52 R31/R39 后：每个非零原二次 $p^j$ 分量均推出某条原曲线的通常主部有限，不再要求研究素数普通，也不限制惰性因子的指数。给有限 $S$，可取完整正密度进程
$$q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}.$$
其 $n_q=(q-1)/2$ 无 $S$ 内素因子。**尚缺：在每条这种进程内至少一个原绝对类 $C_q\ne0$。** 旧 R39 普通素因子筛族仅为可继续使用的细子族。非单位非零已足够。普通分支的 R37 和 #85 R3（36170b48bf1928e4fe7c303feedc6eccf49babcb）的超奇异 ground Fitting 给全部奇分支的 $v_p\#\Sha\le v_p(b)$ 大小界（固定例外外）。

R88 还使任意模数、任意奇 $p$ 群商中的非零原二次方向（包括多辅助混合项）成为有限性证书。没有先假设整个 $\Sha$ 有限。私库首项课题当前仍以整个 $\Sha$ 有限为前提，不倒用；私库新 E34 原有号坐标结果亦未给137/219的无限非零。

## 本会已证明的结果

完整证明及范围见 [results](results.md)，均为中间进展。

- [R1](results/R1-phased-prime-power-reconstruction-of-the-original-quadratic-class.md)：原有相位全素数幂重建与精度。9cecb708c4f5578c3c80519480b6c697367254cf。
- [R2](results/R2-all-depth-actual-auxiliaries-and-synchronised-relative-signs.md)：真辅助的全阶非零、相对相位同步、同域原点不增；仍无原迹跨$p$非零。2cefdc5c54ad65b18c775d583648def5887d61dc。
- [R3](results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md)：固定普通$p$的actual usual方阵与原首项最优值，首项估值为有限长度$A$。1d2aa2b0d2324696435e88ba30b736c9bfba6865。
- [R4](results/R4-simultaneous-original-witnesses-at-different-study-primes.md)：任意有限研究素数的实际两色读数、完整分裂、精确深度与有限排除可同$q$实现。45db0d31d1d0c434ef255811a766a9fd5b24d5fb。
- [R5](results/R5-all-odd-study-primes-and-optimal-original-classes.md)：最优反向推广至所有充分大奇研究$p$，含超奇异；第一目标等价于 $\sup_q\omega(\operatorname{ord}C_q)=\infty$。一个成功$p$已给任意高$p$幂阶，因此总阶无界不够。51d1e8a4809b561b811d6d9a7d6fa8db2dd2e219。
- [R6](results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md)：真实$\alpha$分数矩无界会迫零主部素集limsup计数指数至少$1-\alpha$，至少一固定曲线亦同；没有下界，也不称必要条件。3c18b81e89ffd4940e30a357105487d826058b2c。
- [R7](results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md)：全惰$q\equiv1\bmod p$的原单位精确相对密度为$1-p^{-k_p}$，可固定深度并对有限$p$独立；未知$k_p$仍不提供成功素数。50dcca87a9d25a55c9504adce77129b106d8fbcb。
- [R8](results/R8-prime-support-of-the-actual-gaussian-cm-norm.md)：#86原特征零CM范数$V_Q$的真素支撑界。固定坏素外，分裂素$\ell\ll Q$、全部$\ell\ll Q^2$；原标记的本原Serre–Tate提升环排除新增竖分量，水平判别式界及Lauter–Viray给二次分裂型。它不证明原幂剩余非平凡。f56738bb3b7526625d2efe83a36475183c7999b5。
- [R9](results/R9-signed-split-prime-valuations-of-the-actual-cm-norm.md)：实际CM范数在好分裂素数的有符号赋值等于各真实标记Gaussian非对角虚部的乘积赋值；保留源扣$Q^2+Q$与固定修正。7a9ef028f35eb46dc0308ae79e7aec2f0fece560。
- [R10](results/R10-signed-inert-prime-valuations-of-the-actual-cm-norm.md)：惰好素数的全部真局部权为Gross提升长度$(1+v_\ell N(x+ixi))/2$，或既有CM标记的$v_\ell\operatorname{Im}x$；实际正负重数、源扣和固定修正全保留。d1e5fbc8c40edaacf2a1f53e51bbc4838eb89e11。
- [R11](results/R11-fixed-curve-cm-norms-with-exact-moving-denominators.md)：新固定曲线$C_L$、$L=(5,5,13)$的真CM范数同原完整剩余，且与原范数的商在特征零精确等于方向乘积之商；#86 R12/R14的移动$P$给真实赋值$-2m[F:\mathbf Q]$、高度和固定域Kummer独立。尚无自身$Q$处整积非零。22fa18e0bfa5154478a32d330ccd3277140cbabd。
- [R12](results/R12-off-diagonal-kummer-readings-of-two-actual-cm-norms.md)：两个真实范数的对角剩余相同，但任意兼容有理阿贝尔$R$进程上外部Kummer读数以密度$1-1/p$不同；排除不依方向的共同原混合坐标身份。97689f781461350b9221f3a00fe31345b890227d。
- [R13](results/R13-nonzero-cm-kummer-symbols-with-zero-original-mixed-coefficients.md)把#85 R7已证的异素数反例落实到固定$C_L$上的实际CM范数：任意有限多行可同时指定全部Kummer读数，而两原曲线各行的真实二次混合系数皆为零。通常Selmer的两变量计算直接引用先行结果，不重复登记；没有原跨$p$非零。
  
#85 R3 ground Fitting、R4真MW高度，以及#86 R7/R8原CM/Hecke对象、R10固定S单位消去、R11精确整数乘积均复用。我们独立得到的同一R11重排不重复登记。仍缺移动原乘积的跨研究素数非消失；其固定数域不使所有移动值成为同一固定Kummer元素。

## 同步、规则与环境

最近两库 actual pull 的规则核读提交为公开6985825a73420c3cd87b00a033d1936f5cde2ad1、私有29c8af16dd8656bd98ab06f8ba46a63080d86884。规则 blobs：公根 b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714，均未变。继续至少每小时实际 pull；每次核规则diff，非快进立即 rebase/push，不 force。API 检查不冒充 actual pull。

执行端曾断连、清空临时缓存，本轮公库拉取又因磁盘满中止；已从已推提交恢复；本会部分副本在 /workspace/scratch/93e06dda4ee1/Astra-ShaPair-93e06dda-20261205/repos。可用时一律原生git，非快进立即rebase；不可用时按根8/17仅用小文本API、检查新父提交且force=false。详细中断记录见log，凭据只在命令行临时环境。

当前转向旧#52 R28（e8fd78dfa270c68b10a3340138f45b57851714cb）的真正原行列式$W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M}$，惰$p$、$M=p+1$。双通常主部无限迫$v_p(W_p)\ge4$；须证明无穷$p$有赋值至多3。既有char0非零及取消上界不重做，正在读R20补篇的真实固定尖点傅里叶式。#86 R18单Hilbert周期和#85 R8原Robert单位深度由对应会话继续；不重复。

每小时自动接续已启用，06:30轮已完成85a4227b会话并推90eef189f9415ef7c09c370bbee6f85feec8a6ea（四个有限p的原单位证书，不关闭无限量词）。下轮台北07:30；新轮用独立目录并读最新规则/issue。本会继续研究，不以定时设置当达标。
