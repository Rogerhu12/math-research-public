# Independent speed and complementary energy pairs on the physical torus

Use Python 3.12 with NumPy 2.2.6, SciPy 1.15.3, python-flint 0.8.0, OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. Each integral program compiles its own C++17 source in its working directory with g++ on x86-64, no fast math and no floating contraction. The R1607 geometric literals are the original binary64 data. Use the center enclosures in [R1640](2026-12-10-r1640-continuous-energy-level-and-material-harmonic-charts.md), the two endpoint centers widened by $.0000200001$.

## Physical trials

Use [powers.py](../scripts/r1652/powers.py) with HIGHER_POWER from 0 through 13. Paired selector $2m+i$ has endpoint $i$. The pairs $(p,\mathrm{axis})$ for $m=0,\ldots,6$ are $(2,0),(4,0),(4,1),(6,0),(6,1),(8,0),(8,1)$. Axis zero assigns exponent $p$ to $dx$, conjugate exponent to $dy$, axis one interchanges them. Both are corrected by exact differentials in the parity basis of [R1632](2026-12-10-r1632-whole-surface-energy-bounds-from-closed-forms.md) with $K=J=6$. On $96\times144$ samples and 24 frame substeps use the quadratic solve followed by up to fourteen damped Newton steps for the required power at the trial increment $.097973i$. Only the signed dyadic coefficients rounded in units $2^{-30}$ enter the bounds. Under the quarter action the two forms transform by their own respective signs, so both power densities are invariant. The full closed meridians and all four angular quarters are included.

The first two selectors verify the quadratic tests at $(Q,N)=(1152,1104),(1792,1776)$, with the two different terminal speeds $.09832$ for the angular test and $.09765$ for the meridian test, entered as rationals. Use the last enclosure. In the remaining selectors the first grids are $(416,408),(784,756)$. The initial words at the last grid supply the initial higher powers.

**Correction for the terminal words.** For the first higher-power terminal run the same centered variable appeared in both the speed and the closure root. That result and its original comparison [first.py](../scripts/r1652/first.py) are only diagnostics. The quadratic words and the initial endpoint do not have this coupling. To reproduce the corrected terminal integration generate independent.py using [restore.py](../scripts/r1652/restore.py) with the output path as argument. Use selectors $3,5,7,9,11,13$ with the original named powers.json artifacts from run 48641247524, accessed via gh. Keep each original pair of coefficient lists exactly and use $(Q,N)=(840,792)$. The inactive centered time variable at this fixed endpoint now carries the entire speed interval $.097985\pm.00033501$. The center coordinate independently carries the entire closure allowance. Compare using [compare.py](../scripts/r1652/compare.py), checking original bytes and coefficient equality, with the two listed powers runs. To reproduce without the original service, supply the corresponding local archives at the same selectors to the archive reader. The integral inputs are determined by the selection code.

## Enclosures

The segment coordinates, two orientations, angular pullback, affine integration, primitive and rounding rules are those of the [R1646 integral estimates](2026-12-10-r1646-integrated-spatial-affine-enclosures.md). The four centered variables correspond here to the angular and segment panels, speed and closure error. Time itself is fixed. The two speed endpoints in the quadratic pair are constants. Use $Q$ angular panels over the quarter and segment counts $6,N/12,N,N/12,6$ in each half. In the chart with metric entries $E,F,G$ and $D=\sqrt{EG-F^2}$ the squared norm for entries $x,y$ is $v=(Gx^2-2Fxy+Ey^2)/D^2$. Multiply by $D$ after taking the required power. For even $p$ use integer powers to enclose $v^{p/2}$. For the conjugate exponent use the upper tangent
$$
 v^{p/(2p-2)}
 \le\frac{p\,v/b^{p-2}+(p-2)b^p}{2p-2}\qquad(b>0).
$$
This is concavity with contact at $v=b^{2p-2}$. The binary value chosen for $b$ need only pass the positive finite range test. Its approximate fractional power evaluation requires no accuracy assumption. Both integer powers use the enclosure operations. Increase upper printed endpoints by $10^{-10}$ and decrease lower ones by that amount before comparing with 128-bit Arb.

For selector 10 the initial conjugate upper endpoint is $6.7820671947465341$ and initial area lower endpoint $24.868614672120515$. For corrected selector 11 the angular eighth-power upper endpoint is $9.7875557660348562\cdot10^{-7}$ and terminal area upper endpoint $24.05186334403102$. The latter two area bounds refer to the physical surfaces before scaling. With the printed endpoint allowance the product in R1652 is below $.584446338$. For comparison the corrected products in the same direction for $p=4,6$ are below $.882721,.728969$. The products involving the two distinct quadratic speed walls only locate the crossing. They do not separate the actual matched pair.

## Original output records

Run 48641247524, powers.json, selectors and SHA-256

- 0 a86aa0c90eee32d4c0754067f08a3faa70b8b5e4218ac7e909aa29e86d7abae9
- 1 9876ddf37ed3dc116626f89fd581a8e0430abe1040a25138b2866ba062bdbddb
- 2 3025704a5e668fd20850a5c9a8cf2b07398bbc492362f0f2f921649cb8fad906
- 3 5e154bf06c45e6adca2afc16d52ff5ae010bd562b6cb15a9089e9e082daa5b48
- 4 4fec2216f23b6df4f4fa720c6670d64a072406d5032fea66fdb110e0d97a027e
- 5 08b99a0f0d1aa8e8a317420f051250b2f8cd83f9c4a0c82dbd9a990223ae1f9f
- 6 4d65968d6f65828288f6a06a903376f49ed8617d96f948936f76809be135a09d
- 7 2cb6a39b5e04fc96620407ec69f760e75926f88b23946093d90dd509eaf14170
- 8 0c035791ec4f06fb5c5a44273c7dd0ab08d4ecf4dae5772744f936425091c630
- 9 596f21cbee5d9ee05afdefc675ba872e80c3b18291ec5df076cb9a5795204938
- 10 0b5e5680c7991f79ef4436c8a3b7ff5007c9c4b891b60e1431cddb75b0c954a0
- 11 f17d55ef0f2e594302dbcad3812eb2580a25541726e8a15f0a3590bdabe46c61
- 12 f9706668184ebd0c0970e3cc2430b8b5751fc096563cbfe6ecda1d2d4ef13178
- 13 e86c46b7e9e329e9569a62c45d0a23914e1ecaae6e97d5d4a54b11bcfccf6869

Run 48641835646, compare.json, selectors and SHA-256

- 0 42318f72357c3bfb267101bbc45a5c6f70b2e518d3ea7dab0b89508f7fdaeece

Run 48655439366, powers.json, selectors and SHA-256

- 3 0d505c2522827d8998d3596464e3afbaef96dc6388ed07469e5963082af512ad
- 5 35ad93baa4a00951290679b4c818716cce63bb643fcc313218cdcf8eaddc0876
- 7 96b49e463a772412a68c58e067d4cff6c34f63dc16242cca953eba6b2607a0fd
- 9 5bea17513b8b9a8777716b54e5833ca3ad3fa35a41ebb80883afe33699e78c66
- 11 3c7a76caf4a32cc9270f0771b59aaeb2a45f614ccb2cbcbd9e73f6041f1ac320
- 13 3c8f0ce81afcce48fccb204f604635f618658c1d7d5054ee56f84829d9d1bd2e

Run 48655671255, compare.json, selectors and SHA-256

- 0 2071e2eb1d07692a751aed52f252a23391989e1c8ee0f3f33813f311b00ce274
