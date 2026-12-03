# 开工文献现状核查（2026-12-03）

本文件记录已查来源和定理适用范围，不把检索未命中写成不存在的证明。两条固定曲线的通常Sha主部在无穷研究素数处至少一条有限，在检查范围内仍未取得完整证明。

## arXiv、已发表文献、作者版本

1. B. S. Banwait, *Second derivatives of p-adic L-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*, arXiv:2609.08431v1, 2026。Theorems A/B给逐个良好分裂素数的原归一化二阶系数、p进高度与Sha的判据；有限表不推出横向无限性。原文：[arXiv HTML](https://arxiv.org/html/2609.08431v1)。作者仓库[BarinderBanwait/rank2sha](https://github.com/BarinderBanwait/rank2sha)的主定理依赖 ClassicalInputs 参数；检查无sorry或公理列表不等于构造了真实曲线的比较输入。
2. J. Coates, Z. Liang, R. Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication*, J. Algebra 322 (2009), 657–674，arXiv:0901.3832。Theorem2.2：所列CM普通条件下，最高临界值c_p^+的p赋值小于r+2给整个p主部有限；更强的等式与附加条件给零。它没有证明判据对无穷p成立。[原文](https://arxiv.org/pdf/0901.3832)。
3. 同作者第二篇，Milan J. Math.78 (2010),395–416，arXiv:1005.4206。Theorem1.1对充分大普通p给Sha余秩至多(1/2+epsilon)p-r；此界随p增大，不能迫使为零。Theorem1.3为五条指定曲线、p<30000的有限范围。[原文](https://arxiv.org/pdf/1005.4206)。
4. W. Stein, C. Wuthrich, *Algorithms for the arithmetic of elliptic curves using Iwasawa theory*, Math. Comp.82 (2013),1757–1792。Theorem6.1明确高度非退化、Sha有限与特征级数阶的关系，逐对算法不是横向非消失。主要大表实现另有非CM满像条件。[作者PDF](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)。
5. Chang–Xiao, arXiv:2611.38422v1, 2026-11-28。所查结果为y²=x³+39x和p<30000（其中1632个超奇异素数）；作者未宣称完整BSD或所有p。[原文](https://arxiv.org/html/2611.38422v1)。
6. C.-H. Kim, arXiv:2609.15328v2。Theorem1.1要求无CM、mod p满像；其导出Heegner点的所在位置也需实际验证。本题两曲线有CM，不能直接使用。[原文](https://arxiv.org/html/2609.15328v2)。
7. F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, arXiv:2204.09608，作者2026-02-13稿。TheoremB对所列良好分裂p将指定广义Kato类非零与二维通常Selmer相联系；反向包括局部化条件。已有秩二有理点可处理相关局部对数，但尚未给横向原类非零。TheoremC包含Sha有限假设。辅助特征的存在或非零big家族不等于指定中央专门化非零。[作者稿](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)。
8. N. Katz 的CM p进L函数（Invent. Math.49 (1978)）与K. Rubin的CM主猜想（Invent. Math.103 (1991)）提供所需比较；比较本身不证明随研究p变化的特殊值估价上界。对应已登记的本仓库原比较可直接引用。
9. J. Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*, Invent. Math.72 (1983),323–334，Theorem2及后续中央值公式。用于本会话固定73的精确计数与权四模符号。[原文扫描](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)，[DOI](https://doi.org/10.1007/BF01389327)。

## Hexagon、Zenodo与公开代码

已检索[Hexagon](https://hexagonmath.org)、[Zenodo](https://zenodo.org)的相关条目。所读Hexagon循环扩域条目2612.00109v2仍要求原中央L值非零/秩零；2612.00036改变曲线或扭曲，不是两个固定秩二曲线的横向主部有限性。Zenodo23102070列有三个开放障碍，受限附件未读；23130789未声称证明BSD。没有将索引、摘要或未取得全文当作完整证明。

已查[openai/math](https://github.com/openai/math)清单及有关低Selmer余秩输入，未找到直接覆盖此处秩二主部横向问题的完整模块。并核对Banwait代码、Castella/Stein/Wuthrich/Rubin相关作者公开页面。用户指定[TomasOrtega/RH提交](https://github.com/TomasOrtega/RH/tree/a6ac91a412dcbaab31801355ec5707024a71bf65)尚未作为本会话证明依赖；引用时必须核精确Lean主定理与公理，不以仓库题名替代核对。

## 最新补充与路线约束

- Calonge Fabregat arXiv:2611.09192 的p独立判别式等式为猜想；所读高度非退化结论先假设通常Sha有限，不能反向使用。
- Tanaka arXiv:2611.39345 Theorem1.1固定p与另一分裂素数ell，改变Z_ell塔中的特征，未给研究p的水平非消失。
- Kezuka–Zagier, *A Birch–Swinnerton-Dyer dichotomy*, §2 Conjecture1(1)，把Sha余秩对p独立列为猜想。不能据已知2主部为零推所有大奇主部有限。[作者稿](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)。
- 已读私库十九份相关HANDOFF及路线审计两节；它们与本轮核查一致：原中央读数、真实通常局部条件和横向非消失不可相互替代。来源目录只读。
