# Sano 2026 两篇来源增量：查重与三个主节点

日期：2026-12-03。专职全局代理只核适用性，不把未公认预印本证明作为已付款输入。

## 已登记来源，优先复用

私库 topics/bsd-rank-two-sha-finite/Astra-Sha2-834295e7-20261202/notes/：

- global-arithmetic-input-scope-continuation.md，提交 074c73936658197b0637bad9b996cb796756e387，当前 blob 8f08f8e2fd5b49a91d2e95778ca3ee2f5879a38d。
- global-integral-theta-and-refined-heegner-scope.md，提交 862a0faa370a27b43d6b0daddddea274236cf99c，当前 blob c89cee6eba333be2bb96719cd755684603f23be4。

两篇 audit 本轮均全文读取；其作者已明确记录原文读取范围。本轮又对照以下原文主陈述，未重审整篇技术证明。母题 OPEN-before-api-block-multiplicities-integral-norm-divisibility-20261201.md 也已经登记 Castella–Sano 的范围，不能把这一排除作为本会话新发现。

## Castella–Sano：2611.34704

原文：https://arxiv.org/html/2611.34704v1
当前 arXiv 仍为 2026-11-25 的 v1；作者页仍列 preprint。

本轮对照 §2.1、Th2.6、Rem2.7、Th3.15、Hyp8.5–8.6、ConjB.8、CorB.11。Th2.6/3.15 的 ordinary、p 在辅助 K 分裂、原 Tate 模限制到 G_K 满射等条件不适用于本题 CM 两曲线。§2.1 先假定 Sha 有限；Rem2.7 只允许替换成 primary 有限，未去掉有限性。模 p 导出细化另先设 Sha(E/K)[p]=0。Appendix B 的秩二外幂 Euler system 及其代数首项陈述也不提供原指定低阶分量的独立非零。

因此没有支付本题节点 (a)/(c)，也不能反用有限性假设取得 (b)。需区分“等变主猜想/行列式基”与“原中央分量非零”。

## Macias Castillo–Sano：2603.23978

原文：https://arxiv.org/html/2603.23978v1
当前 arXiv 仍为 2026-03-25 的 v1；作者页仍列 preprint。

本轮对照 Th3.4/Cor3.5、Hyp3.6、Th3.9/3.12、Rem3.14、Hyp4.1/Th4.2。抽象 determinant–Stark 同构是真正整有限层比较。具体 Heegner 应用给 Fitt^i(Sel^*)=I_i(epsilon)，但保 ordinary、残像满、square-free conductor、non-anomalous 假设；不能直接套本题。基 epsilon 在整个 Stark 模中非零不强迫指定 I_2 非零。

不能把全篇笼统写成排除 CM：普通情况下 Th4.2 的 Hyp4.1 只要求包含 Cartan 及所列局部条件，给 1<=k<=p-1 的 BD=-Nek 导出高度比较；它不证非退化。因而可以是高度识别接口，不能独立迫使原 split 中央阶 2 或 actual augmented Fitt_2 非零。Rem3.14 的 cyclotomic 解释也未提供指定最低系数非零。

## 出版状态与未读后续线索

作者当前页面：https://sites.google.com/site/takamichisanomath/home/research （本轮亲读）。

Burns–Sakamoto–Sano, On the theory of higher rank Euler, Kolyvagin and Stark systems, II: the general theory 已列 Algebra and Number Theory 20 (2026), no.9, 1677–1726，arXiv:1805.08448。不能继续写仅“2025在刊/未刊”。发表本身不新增指定原低阶 Stark 分量非零。

前述私库 audit 还核了 Bullach–Burns 2509.13894v2 的 CM 整等变 TNC：原曲线正秩中心不在 rank-zero 结论内；实际 R2032 的 rank-zero B_h 则应另核对象与原整群环，而不能仅用“rank zero”标签将它排除。已向 actual Fitt_2 分工代理询问是否正在核这一接口，防止重复。


## 本会话直接复核的另外两篇

主会话本轮直接读取 [Castella–Sano, arXiv:2601.14504v1](https://arxiv.org/html/2601.14504v1) 的 §1.1–1.2 及主定理：§1.1.1 明设无 CM，Theorems A/B 保留 (sur) 的满 GL2 残像；Heegner 版本 Theorem C 同样保留该条件。“惰素”在该 Heegner 语境指辅助二次域，不能替换成本题的 CM 超奇异素。全体辅助平方自由导子上的非消失也不提供原单辅助素数分量的非零。已登记的私库适用性审计可直接复用；本轮没有重证这些主定理。

主会话直接读取 [Sano–Venjakob, arXiv:2610.36607v1](https://arxiv.org/pdf/2610.36607) 的 Theorem 1.2.1、Theorem 2.4.1、Corollaries 2.4.5 与 2.4.7。其域类数一，研究素 $p$ 在 CM 域分裂；对 $\chi=\psi^k\bar\psi^j$ 的系数是 $V_\chi=\chi_{\rm cyc}\chi^{-1}$。扩展插值把 Katz 值精确识别为原类的对数或对偶指数，保留周期与 Euler 因子。Corollary 2.4.5(ii) 在 $k>0,j\le0$ 下另设 $L(\chi^{-1},0)\ne0$；这不能覆盖本题原秩二中央零。Corollary 2.4.7 在非正双权给复导数除调节子后的代数关系，右侧仍有实际 $p$ 进调节子；没有证明它非零或本题原二/三阶 jet 非零。本轮只用这些条款核定来源范围，未将未公认新论证作为本题证明依赖。

BSS II 的有限系数 Fitting 理论另经主会话核对作者接收本 Hypotheses 3.2、3.3、4.2、6.4、6.6、6.14，Theorem 5.4，Definitions 5.26–5.27，及 §§6.3–6.4。本会话 R13 采用这些准确版本编号，使用原 Robert 单位而非“存在某个 Euler 系统”的总和结论。
