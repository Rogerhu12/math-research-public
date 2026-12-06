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

## 2026-12-06 — reciprocity and Eisenstein–Kronecker increments

- A. Bayad, C. R. Acad. Sci. Paris I 339 (2004), 457–462, [published text](https://www.numdam.org/item/10.1016/j.crma.2004.07.018.pdf): Proposition 0.1/Theorem 0.3 use an additive torsion phase. R104 proves its own three-leg formula, terminal and collision terms for the original two divisors; no multiplicative-Teichmüller estimate is imported from this paper.
- J. Flórez, *p-adic properties of Eisenstein–Kronecker cocycles over imaginary quadratic fields and p-adic interpolation*, JNT 282 (May 2026), 48–117, [publisher](https://doi.org/10.1016/j.jnt.2025.11.004), [full preprint](https://arxiv.org/html/2412.11332v1): the integrality/interpolation results impose split p. The cocycle and cap-product formalism do not by themselves yield an inert original principal valuation upper bound.
- M. Bordignon and P. Minelli, [arXiv:2604.17077v1](https://arxiv.org/html/2604.17077v1), Theorem 1.3: the Gaussian limiting distribution concerns Sczech sums over D=2,7,11 and all bounded-denominator fractions. It is not a result on the present shifted Q(i) table, prime denominators and its specified multiplicative Fourier component. No unaccepted external proof is used in R104.
- T. Asai, [arXiv:0707.3711](https://arxiv.org/pdf/0707.3711), introduction and quartic setup: its rational elliptic Gauss-sum coefficient uses a quartic residue character at split Gaussian primes (the displayed case has norm 13 mod16). This is a different character and prime setting from our primitive inert Teichmüller row.
- C. David, L. Devin and E. Waxman, *One-level densities in families of Grössencharakters associated to CM elliptic curves*, Mathematika 72 (2026), e70067, [published version](https://doi.org/10.1112/mtk.70067), [arXiv:2405.15597v3](https://arxiv.org/html/2405.15597v3): equations (2.5), (2.7), (2.13)–(2.15) at d=1 fix the primary CM character. R104 then proves the two quadratic twists' own finite character and conductor. The paper's quartic-twist conductor at its parameter 219 is not used for the original curve y²=x³−219²x.

- Katz, *Equidistribution questions for universal extensions*, author PDF https://web.math.princeton.edu/~nmk/univextn42.pdf，§6 Conjecture 6.1 与 §7 Conjecture 7.5.11、§9 Cartier/数值段已读。原点connection的横向零/等分布陈述在该文仍为猜想，未当作本题的无条件水平输入。

- Incremental source check for R107: Burungale–He–Kobayashi–Ota, arXiv:2408.13932v3, Cor.1.7/Rem.1.8 explicitly state two-variable strict µ zero and the tame class-module interpretation; arXiv history still labels v3 (22 December 2025), 71 pages, without a journal reference in that record. R107 does not use this as a new black-box premise: it uses the registered private R49 rank-one Euler argument and Johnson-Leung–Kings, Crelle 653 (2011), 75–114, Theorem5.2/Cor5.3 and the exact characterwise base change. The latter author v2 PDF https://arxiv.org/pdf/0804.2828 and its §7.3 were read directly. Agboola–Howard (2006), Rubin appendix pp.1042–1043, was also reopened to verify the already-recorded distinction between one infinite-order point's nonzero p-adic height and nondegeneracy of a higher-rank pairing; no new rank-two supply is claimed.


- Kwon, *Non-vanishing mod p of derived Hecke algebras of multiplicative groups over number fields, II*, [arXiv:2610.21278v1](https://arxiv.org/html/2610.21278v1), introduction and Theorem A, was checked directly. The result concerns constant-coefficient arithmetic $\mathbf G_m$ cohomology and the fixed unit group. The introduction explicitly treats imaginary quadratic higher cohomology as vanishing. It supplies no nonzero weight-two original toric moment here; no result from this unreviewed source is used as a proof premise.


## 2026-12-06 15:23 UTC 增量

- e10dfc8c / be14d45c、d8a61f37 / 6c07c6c9、a4e7c239 / e625dc3f三会H/R1全文接读，分别归先移动graph两Frobenius根、p² translate卷积及2p−1 translate module；未将其视为原principal NV。
- 72d3b519 / e37858fef827becbd05cdc3fa4d7117592a78ce8的R112 density/跨pCRT已归先；positive upper density比较即可给原好p倒数和发散，仍需该比较。
- [Castella arXiv:2204.09608v3](https://arxiv.org/pdf/2204.09608)，Th.B/Remark 1.3.1为当前编号。dim Sel=2前件下κ_p的规范线为log(R)P−log(P)R；已知P,R独立不支付反向识别。
- [Darmon综述§§6、8](https://math.mcgill.ca/darmon/pub/Articles/Tributes/4.Tate/tate.pdf)公式65、79确给finite MT biextension height；[BD §4.4 Conj4.8](https://math.mcgill.ca/darmon/pub/Articles/Research/29.Millenium/paper.pdf)的determinant与原137×1平方根不能混同。[Tan AIF45(1995)](https://www.numdam.org/article/AIF_1995__45_2_317_0.pdf)数域结果假设中间域BSD，未补原leading系数。
- [DHRV dihedral weight-one](https://web.mat.upc.edu/victor.rotger/docs/DHRV.pdf)Th1.2是finite Artin adjoint/Stark units并有discriminant条件；其derived-Hecke方法不直接成为当前weight-two marked comparison。原source若要套新表示仍须支付。

- DHRV明确旧归先：371d49f5会notes/literature-increment-derived-hecke-20261204.md（blob ebcc2eb550d743b274d4477d904648b4f9e0cf97）及本会R21（首次b714e83a596198ac22813b989865430447a2c5d2，#85 comment7430074791）。R21已用Th4.9核原T7=0与Shimura functional T7=8，保T7的该转移对p>7为零，不重做。


## 2026-12-06 16:04 UTC 增量归先

- 已全文读 public GPT62-ShaPair-6f31c8b2-20261206 HANDOFF 与 R1，commit ea01c4b64d316660dde1b7e675c91a507e40e3b9：固定原M的全p^a像、全跨p独立性、singular Cartan幂分布与metabelian误差。R124之depth-one联合分布归其§§1–3；R124只新增有效cutoff与稀疏筛。原Brandt比较未付。
- 已全文读 private Astra-Sha2-95751727-20261202 HANDOFF 与 R337-E137-ramified137-whole-primary-finite.md，research daa9e1ee888434cfc60717e218e68a7adb36e9b2、canonical dfd510c70b0e42523191e23679c114ac59d66907。其通常137∞ Sel corank2由good E1的ramified χ137 branch、Kato characteristic-zero augmentation bound、同步κχλ_T变量与精确modular symbols给出，故E137整个137-primary有限；没有声称阶1。依用户授权引用已登记证明，不重复其证书。坏2和rank2归Evink–Top–Top。该固定坏素数不代替无穷good p。
- R127 parity来源重新核 [Dokchitser–Dokchitser Annals 172 (2010), Th.1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)，陈述是所有E/Q、所有p的p∞-Selmer parity，无Sha finiteness前件。


2026-12-06 16:52:39 UTC — R129整延拓根核：[Conrad, Finite Group Schemes over Bases with Low Ramification](https://math.stanford.edu/~conrad/papers/gpscheme.pdf)，Lemma 4.1，作者稿p36。其generic-fibre fully faithful exact结论对完整p-power finite-flat范畴、e<p−1成立，足以此处e=1的每一层；未把单层p结论无证外推。


2026-12-06 16:54:35 UTC — R130根核[Cai–Shu–Tian发表原文](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) pp.2550–2551及式(2-4)：保central character和每处toric Hom/epsilon前件，inactive projection与polarization-adjoint conjugate配对才由零导数推出零height；若local Hom零则equivariance已杀该投影。只调用char0结论。Pan第一Drinfeld cover的char0 JL不含本稿所需整lattice，该部分在R130内单独证明。

## 2026-12-06 17:28 UTC：原Hecke方向与study-prime插值

- 根近读 Nekovář euler.pdf §§1.14、1.16、1.17的ES与Rosati公式，并亲跑原3312态证书，按私957/R340先行纠错统一修订R118–130；完整源标与影响见R118更正补篇。函数、covariant cycle及Weil商不能混用。
- 根全文重读4ec5 R9 canonical blob4ca5913594ab0a801851af658afa048344f4e756，§4明确覆盖所有充分大Gaussian split p的同一usual反圆分Katz order；旧R90 restricted Mellin子列不能代此量词。
- Bouganis–Venjakob arXiv:1006.1490，§2 Lem2.4、Cor2.5、(2.3)：原primitive Katz interpolation及ε duality逐项核，study深度p^j的两Gauss因子乘p^j。只用无条件measure插值，不用该文noncommutative torsion assumption。R131另付本原Φ的local toric integral与两实际unit roots，未套仅平方/未定相位的形式比较。


## 2026-12-06 18:33 UTC：irregular elliptic Stark 与 Asai

[新增原文范围核查](literature-increment-irregular-stark-and-asai-20261206.md)：Lauder–Rotger 的 irregular CM period 比较仍在 Conjecture 2.1；Darmon–Lauder–Rotger 的 Asai 定理有运行素数 p∥N 的 conductor 前件，不能套本两曲线的 good varying p；Kumar 2026 Duke thesis 尚未取得全文，未从摘要推断非零比例常数。主问题未由这些输入解决。


## 2026-12-06 19:24 UTC：全角阶分布、真旧迹与解析平均

[最新归先及原文范围](literature-increment-actual-order-and-old-traces-20261206.md)：root全文接读8f27 R1、私957 R343/R344/R350及到R354的research HANDOFF；actual-order无限尾、双central supply、指定MW norm线均归先，未提供原c_p的跨p非零。Constantinescu–Nordentoft Th1.2/1.6原文平均对象和Ônishi2010的quartic、rank0、BSD前件均明确，未移用为原完整角乘积非零。


2026-12-06 20:46 UTC：[fixed29、actual old scalar 与原p-adic height范围再核](source-increment-fixed-29-and-marked-scalars-20261206.md)。私957 R359/R361、公1c92 R1已全文归先；AH/Rubin appendix与Wuthrich原文未给固定rank2曲线的水平非零。


2026-12-06 21:18 UTC — 根核 Coates–Li, PLMS 121 (2020), §5 (5.7) 的[已刊原文](https://api.repository.cam.ac.uk/server/api/core/bitstreams/f04f256e-595e-4e01-8a4d-6565bc568f65/content)：height-one formal group在completed maximal unramified整数环上与G_m的unit-tangent同构，亦为本会R43所用Igusa事实。R142第三补篇仅用此局部群论；没有移用该论文针对另一family的p=2解析非零结论。


2026-12-06 22:06 UTC — [integral regulator and logarithm-product scope](literature-increment-integral-regulators-and-log-products-20261206.md): Longo–Vigni's published Conjecture 3.18 is still an assumed almost-all-primes comparison, in a different weight/CM setting; the Hexagon logarithm-product abstract is not an elliptic height theorem and its advertised Lean certificate was not adopted. Neither supplies the original $c_p\ne0$.
