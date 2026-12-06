# Literature handoff index and version increment

The following is the full literature-status section carried in the session handoff before its compact update. Detailed audits remain in their linked notes; no previously registered conclusion is being reproved.

## 首件工作：文献现状（2026-12-05 台北）

先接读旧会已核版本，再做增量；完整版本、定理和限制在[文献记录](notes/literature-status-20261205.md)，另有[原根与Weil增量](notes/literature-increment-primitive-roots-and-weil-20261205.md)。

- 已核 Pollack–Rubin刊版§§6–8/原usual control、CLS I/II、Stein–Wuthrich、Banwait2609.08431v1、Chang–Xiao2611.38422v1、Kim2609.15328v2、Castella、2612.04472v1、2612.05177v1及已刊CM整BSD、p进高度、sigma、toric μ定理；逐项scope、版本与原文在上述文献记录。它们没有提供本两原rank2曲线所缺的principal非消失。
- arXiv、已刊原文、Hexagon、Zenodo、作者GitHub、openai/math、指定RH Lean同源树及公理已核；原GRH仅按其实际陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7三条终定理/同提交CI的axioms仅propext、Classical.choice、Quot.sound；两个分别无穷结论不带共同split子列或原Robert接口。

旧三会日志/open、全部新公题HANDOFF、旧6题462评论与#84/#86已读；母题、私库19份BSD交接、路线REPORT（57da5ce4）已核。旧MW反对称高度与Robert平移保留，未提供usual余商或净预算闭合。

已核Agboola2026与Burungale–Disegni2020的非零前件/变参scope，见[高度增量](notes/literature-increment-heights-and-reciprocity-20261205.md)。BCGS2026不界最小支持，Buium–Poonen2009只检实际CL关系，见[全导子与CL增量](notes/literature-increment-kolyvagin-and-canonical-lifts-20261205.md)。R188 arbitrary-pair先例已归先。Castella–Sano2611.34704v1的finite-Sha、非CM残余像及辅助torsion前件已核，见[等变Heegner增量](notes/literature-increment-equivariant-heegner-scope-20261205.md)；未给本题供给。

已核[多支容量/分行量词](notes/eight-marker-adelic-multibranch-scope.md)：BCL、CL–Noûs、Herblot、CDT均未给逐p挑一支的免费全位判据。已刊Fuchs等2026 Prop3.8/原S_sq逐项核，应用见R99全odd补充；Wei Zhang(11.1)、Voight28.5.3原文用于R100。新会8c3a7e1d R1及b3775ba7 R1已全文归先，近似/exact Laurent优化不重做。六新会交接已接读。另核2604.20662v1的Conj4.8/Lem4.10及2508.08472v2前件，见[polylog增量](notes/literature-increment-polylogarithms-and-wieferich-20261206.md)。2611.09192v1、已刊definite toric-period与global splitting增核见[增量](notes/literature-increment-derived-classes-and-definite-toric-periods-20261205.md)。

已核 PW §5.3、BK supersingular Fourier 及 3dda 原半周期先例，见[新增文献记录](notes/literature-increment-supersingular-fourier-20261206.md)。

新核Tsuji已刊元数据及2001原讲义全篇、Han1997 §§5.2/6.3；mixed dual-exponential 的精确整格已由本轮R102证明支付，原pEuler全保留，见[互反律增量](notes/literature-increment-mixed-reciprocity-20261206.md)。

新核原unit条件、Kronecker、Brumer线性输入及usual p-parity的精确前件，并接读dd64160f原ordinary Cartier化简，见[文献增量](notes/literature-increment-brumer-parity-and-original-units-20261206.md)。未把线性非零或有限层阈值当作无限p供给。


## Primary version check, 2026-12-06 UTC

The current arXiv submission histories were reopened directly. [Banwait 2609.08431](https://arxiv.org/abs/2609.08431) remains v1 (8 September 2026); [Chang–Xiao 2611.38422](https://arxiv.org/abs/2611.38422) remains v1 (28 November); [Kim 2609.15328](https://arxiv.org/abs/2609.15328) remains v2 (24 October, reference-only update); [Burungale–Kezuka 2612.05177](https://arxiv.org/abs/2612.05177) remains v1 (3 December). There is no changed version in these four records to supersede the session's existing scope audits. Banwait's criterion and Chang–Xiao's finite-prime computation do not assert the present infinitude. Kim retains the semistability assumption. The last paper's integral signed decomposition is at the prime two and its displayed application is to the conductor-27 curve.

## The exact non-Wieferich matrix mechanism read

For the already audited Lean commit f4299ce9096c29d65393aec86c31cfbd94ba0ac7, root additionally read [Defs.lean](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Defs.lean), [Reduction1.lean](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Reduction1.lean), [Interval1.lean](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Interval1.lean) and [Interp1.lean](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Interp1.lean), alongside Main1.lean. The fixed rational matrix K1q uses the endpoints −1/4 and −1/6. A base-two Wieferich condition identifies its reduction with a Gram sum on p/6<n≤p/4; this is an actual matrix factorization with a short inner dimension, not a deduction from one arbitrary scalar being zero. At a prime 24m+1 the two rational-function evaluation matrices are invertible on the 2m distinct squared nodes. This verifies the precise source of the growing rank defect and nonzero global determinant. No analogous factorization for the original Robert contractions has been proved here, and no common arithmetic-progression subfamily follows from this terminal theorem.
