# Four-angle BF division and the next actual source sync

Recorded 2026-12-08 03:24:53 UTC.

实际R=O[C_m^4]上四角q²-depleted theta的完整ordinary Hecke/Galois格给真BF类。两层KLZ退化表配D_i=A11+(x_i/q)A22，EPW三列Ihara保证本原，逐face恰H_q²=(1+1/q)²，三角face类不假设为零。统一cocycle规一后∏(1−N_q/m)整且去面，真除∏(γ_q−1)得到A=R/(N_q)全球类；full-support特化恰BF/四δ。增广至O/m，在每q选中M-arm纯transverse、另arm有限，两原Shapiro分量同sing反finite。原类及其调节器非零仍未证明。

The starting single-character comparison is R57.31, commit ce7d3888fa8f89493d4f92bb716888fd93e55ec9. The four-prime Gaussian reference is R57.23, fef470e39f086f781d3654e82398ce20b335617c. The target is still the original quartic character with its fixed genus and dyadic data.

Root read the full draft and KLZ Theorems 5.3.1, 5.5.1, Corollary 5.5.2, relations (5.6.1a,b), Theorem 7.2.8 and its weight-one application. The author copy of EPW at https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf supplies the joint three-column residual injection in the proof of Lemma 3.8.2. The independent original-cycle reader checked the complete global-cohomology argument and both local computations. These checks do not assert nonvanishing.

Source-sync25 is requested through the existing read-only sparse partial-clone and literal-pull workflow. Until its completed log is read, the latest actual pulls remain public 9295fc5a88db761dddae6c2dc7d9e017e5880b6d at 02:44:57 UTC and private 5c075c73a70a0800c48a6c1fbb4900a91b1be830 at 02:46:52 UTC on 2026-12-08. Native probe at 03:23 UTC still reports the selected environment unavailable; API reads and mutations are not counted as git pulls.
