# R210. First complete true-root residuals of the 192-mode mixed trial

On the first root panels of the archived 192-mode mixed trial, the unscaled primitive waist error on the 96 and 32 original column groups is bounded by **.001703590857** and **.000566738377**, respectively, on adding the two sides. Both bounds exceed the \(8\,10^{-6}\) sufficient R155 perturbation scale. They concern these root panels alone. No lower bound on the exact effective Schur error follows from those comparisons.

## Domain and trial

The [true-root contract](../notes/2026-11-30-complete192-first-root-residual.md) specifies the original ordinary physical \(dr\), all 128 original columns and a joint root \(h_*\). The [scientific source](../scripts/fourfold_codazzi_complete192_first_root_residual.py) checked the full mixed proposal, its common lower/upper modal cubes, low 96 even data, independent mean and high stable condition. Each regular cell has the archived signed endpoints and six internal signed vertices. Both sides use the same exact algebraic trace with the full correction
\[
 P^*(r)=P(r)+(e-r)(h_*-P(a))/(e-a),\qquad a=r_*.
\]
On each side the polynomial spans its partial root bridge and its first regular cell. Thus the two first traces agree at the true \(a\) and every consecutive ordinary interface has zero jump. The partial upper uses the full bracket width, with lower zero. The negative domain has 32 physical panels ending at \(2137646073130371/9007199254740992\), and the positive has 33 ending at \(4314503174266407/18014398509481984\), in the respective outward directions. The ordered angular primitive is charged through quarter-mode index 288, and the retained residual through quarter-mode index 384 with its complete independent remainder. Each index j means the physical angular frequency 4j, so the last retained frequency is 1536.

The table gives group Hilbert--Schmidt uppers before application of the waist receiver. On the negative side the norm is the square sum over columns of their individual physical \(L^1_{dr}\) charges. On the positive side it is the grouped \(L^2_{dr}\) norm. All decimals are rounded **up** from the independently reconstructed rationals.

| Residual | Negative 96 | Negative 32 | Positive 96 | Positive 32 |
|---|---:|---:|---:|---:|
| whole | 0.0000000723813 | 0.0000000240870 | 0.0000236416587 | 0.0000078649154 |
| low64 | 0.0000000721290 | 0.0000000239567 | 0.0000235585906 | 0.0000078222242 |
| high65 | 0.0000000722446 | 0.0000000240870 | 0.0000235964343 | 0.0000078649154 |
| mean | 0.0000000719917 | 0.0000000239567 | 0.0000235131614 | 0.0000078222242 |
| tail129 | 0.0000000719917 | 0.0000000239567 | 0.0000235131613 | 0.0000078222476 |
| tail193 | 0.0000000719917 | 0.0000000239567 | 0.0000235131613 | 0.0000078222242 |
| mixed | 0.0000000719552 | 0.0000000239419 | 0.0000235133427 | 0.0000078222195 |
| tent | 0.0000000002722 | 0.0000000000902 | 0.0000000553856 | 0.0000000166391 |

Here mixed uses the separate physical weights \(\Lambda_j^{-4/3}\) and \(\Lambda_j^{-2}\) on the two component squares. Tent restricts the odd source to \(1{:}96\) and uses the first weight. The mean is an independent physical row. Genuine positive whole/high lower witnesses \(>3.0690\,10^{-10}\) occur on column 96, while low64 gives \(>2.0740\,10^{-10}\) on column 64. These are lower bounds on measured source residuals. All negative reported lower witnesses are zero.

## Reception and localization

For each column on the negative side, integrate its mixed upper and multiply by \(7.83/.73524916\). On the positive side form the original dual \(J^2\) by summing \(\Delta r\,[81(L^2+H^2)/(64\cdot .83)+.500576^2 Z^2/27]\) in the collar and \(\Delta r[(2.88918H)^2+(4.62436L+.84164 Z)^2]\) in the bulk. If \(D\) is its integral of the direct tent bound, use \(7.83(3.877496J+D)/.73524916\). Resolve each complete column before taking the group square sum. This gives
\[
 (\text{negative}_{96},\text{negative}_{32})<(.000000766283,.000000254968),\quad
 (\text{positive}_{96},\text{positive}_{32})<(.001702824574,.000566483409).
\]
No direct tent alone can account for the large positive certificate. The whole physical positive interval here has length below one, so its grouped \(L^1_{dr}\) tent is at most the displayed grouped \(L^2_{dr}\) tent. After multiplication by \(7.83/.73524916\), this part costs less than \(5.90\,10^{-7}\) and \(1.78\,10^{-7}\). The upper-budget contribution is driven by the positive ordinary dual-source account. The original recorded row packets permit its bridge/regular separation. Each band upper contains both the Legendre center and the unlocalized angular remainder; equal-scale mean, \(193+\) and whole upper bounds cannot identify the actual Fourier support or yield a lower bound on that remainder. The exact true root, centered coefficient row, common selected displacement, and their dependency require separate examination for a sharper certificate.

## Complete source records

The donor is run 46383399073 attempt 1 job 141727666083 at event 5bc5241835f7707a97f929c81d822d3834bebfd1. The complete 385060616-byte provider stream has SHA256 9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac. Its terminal SHA256 is ca88bfb6f3dfe464ac4bc7d31577a4435c2bcad7f4148b997d2c1e493a9381b0. Each side received its actual 35 selected arrays and verified the donor header chain.

The two original true-root jobs ran in 46387338490 attempt 1 at event 4586a79d06c90da1743a606de78c5f3f5d09deea, science source SHA256 270366cd50e7204853ada2da2d10452b74e465e35d9536a3bfc880e16b84e1ea.

| Side | Job | Whole provider bytes / SHA256 | Scientific terminal SHA256 | Verified signed vertex bytes |
|---|---:|---|---|---:|
| Negative | 141740871338 | 112757707 / 72279e08f482a726b76f5d5731c72a1d8f9484c24ad097af695f6b598b281c47 | 36882f66b6896aff83522a88ebc442bb521e90d9c7a71d8fd57d934f9b45bc6b | 85550080 |
| Positive | 141740871753 | 115987107 / d3fe0b84e488648638150b625e31c3ff71257e7cca383ec664ae131cc2e376b3 | edb2007a7254970e8ac65914b1257e9c8738381650e11b73eae8e044decd24bb | 88309760 |

The [read-only receiver](../scripts/fourfold_codazzi_complete192_root_log_receipt.py) ran in 46394675869 attempt 1 job 141765538470 at event 963034c966270fcac1d746f2fb2a1bd28c75743e. Its source SHA256 is f2682f73b59029eda67379eadc1009c7dbdea8d46a8f65d0b6b9990ab0f58bdb. It validated every provider byte, all \(31+32\) packets of \(7\times385\times128\) signed dyadics, every ordered row with all eight 128-column upper/lower pairs, their true physical widths, independent zero jumps, source seams and final norms. The negative/positive cell chains are aa724bf9fbddecc774915dc128df31de9d750d4951bc46ebbbb03ca752b1a661 and d3a15a8ba523976949583377f1f3da69cf58024ea91af1035609f0b1d75eccfa. The complete 6549-byte read-only canonical independently hashes to 14ca3cb6fba93a158474167683f0d415e3bd6c16b8835576d69efe65428c7016. The complementary radial intervals, true coefficient-family returns and full infinite feedback remain in the effective operator account.
