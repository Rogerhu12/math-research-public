# Signed Volterra averages in the complete R395 meridian reference

The historical complete reference stores enclosures with denominator \(2^{112}\). Its helper `hull(a,b)` returns `[a[0],b[1]]`. This encloses the span of two ordered values. The signed outer Volterra step also used this helper for a weighted mean that can decrease. The following independent check establishes the actual enclosures from 18 historical panel counts by direct inclusion. It also gives a smaller reference table for subsequent proofs.

## The recurrence and its repaired justification

Write \(P'=AB\), \(S'=F'P\) and \(B=S/F\). In a signed cell starting at \(v_0\), the historical program builds a provisional enclosure \(P_*\) valid on the cell using \(h\sup|A|<1\) and the positive averaging measure. At the right endpoint put \(\lambda=F(v_0)/F(v_1)\). A safe enclosure for all true means uses the minimum of both lower endpoints and maximum of both upper endpoints of
\[
 B_0,\qquad \lambda B_0+(1-\lambda)P_* .
\]
This follows by integrating against \(dF/F(v)\) for each intermediate \(v\). The interval of possible weights includes every \(F(v_0)/F(v)\). A single ordered pair of endpoints can miss part of this range if the mean decreases.

A diagnostic that replaced each endpoint state by its accurate Taylor intersection while retaining the ordered helper first produced a reversed range on native chart 5, zero-based row 727 of the 768 chart-5 rows at 256 panels per partition. The radial cell lies between 0.9289592633928571 and 0.9306919642857144 to outward rounding. Its two average numerators were 41178854560278361660021627056659116 and 41178092678024348587682900698243551 in that order. Forty-one averages reversed. This diagnostic supplies no certificate.

## Independent enclosure of the historical outputs

The audit reruns the original signed recurrence byte-for-byte, records its actual proposed average on every signed cell, and omits the downstream metric and arclength operations, which do not enter the recurrence. It checks the frozen reference Git blob `210b0154e9ac4661572d6ecd664c45aa828730c7`, SHA-256 `60d60eda918498ae8a59c2a702e4d474c237567572509b32fd122ca0c78e4cae`, and frozen arithmetic blob `597e23c5e2b38908e14fe7390e624acd58ad355b`, SHA-256 `00df36fac33f863e0915c3af6ef476a1793894676d664743fca57fe57cad9a56`.

Separately the 400-bit Taylor solver starts at \(2^{-45}\) with the enclosure supplied by the original near-zero Volterra bound. It uses the same shooting-parameter interval and the original analytic branches on either side of \(9/200\). It reaches the end in 2,794 steps. The last half is partitioned into 512 closed dyadic panels. In each, a uniform bound on \(P\), the true convex hull above, and \(B'=(F'/F)(P-B)\) give a direct interval for \(B(v)\) at every position relative to its exact left endpoint. For each original cell the audit intersects its native interval with these panels, takes the union of their directed Taylor enclosures, rounds its endpoints outward to \(2^{-112}\), and checks both against the recorded historical interval.

Every signed cell at each listed count lies in the final partition from the original binary value 0.5564285714285715 to 1. Each preceding outer cell took the nonnegative branch. From \(P(0)=B(0)=1\), positive averaging and nonnegative \(A\) give nondecreasing \(P,B\) there. Once the independently enclosed real \(B\) fits the signed-cell interval, its use in the historical \(P'\) bound is valid. Integrating the positive measure then validates the next endpoint average. This inductive argument preserves the historical whole-cell and endpoint states, hence its actual downstream arclength and metric enclosures, for the listed inputs. A future calculation using different source bytes, partitions or endpoint states requires its own inclusion or the ordinary convex hull.

| Original panels per partition | Signed cells enclosed | Minimum two-sided slack numerator over \(2^{112}\) |
|---:|---:|---:|
| 64 | 64 | 3724246189472431280054962663053633 |
| 96 | 96 | 2668418200003788205114347328153906 |
| 128 | 128 | 2078573202140810317318203525857105 |
| 192 | 192 | 1441094436422064794266059628959315 |
| 256 | 256 | 1102754443062536699283666404783451 |
| 384 | 384 | 750315161300568201835302782460591 |
| 512 | 512 | 568545657685637536089784585458881 |
| 768 | 768 | 382928153725702796635611014305803 |
| 1024 | 1024 | 288640205073387748672067287433784 |
| 1536 | 1536 | 193346273437062481055576519345724 |
| 2048 | 2048 | 145317314336616712385930234259266 |
| 3072 | 3072 | 97005650814117230951206942995831 |
| 4096 | 4096 | 72763554133850848287514124267235 |
| 6144 | 6144 | 48437231732758061003629831138780 |
| 8192 | 8192 | 36247343612897460439921674503349 |
| 12288 | 12288 | 24039592665873382268399819616455 |
| 16384 | 16384 | 17929008156001040356081882265989 |
| 32768 | 32768 | 8754733414813320529704871780704 |

The R395 initial construction predates this D2 material reference. The original four-hundred-bit Taylor source `ed3f65b24e791b4410bccd2d290a9a162b35333f` and the frozen panel source `de7bc7bad54cd2bbf4067dcf9ca2bfead9be7c1f` use independent two-sided bounds. The audit applies to mathematical evidence for this reference. Each spatial or temporal field still needs its own physical coefficient identities and completed proof trees.

## Tighter tables for continuation

The new reference consumer `3f95_short_waist_d2_meridian_taylor_reference.cjs` uses the full two-sided hull directly. It intersects each right-end state with the independent 400-bit Taylor solution before carrying it into the next original cell. A 1,024-panel run enclosed the complete half-meridian length in \([3.1399770706642838,3.1399818317892496]\), with every tested whole-cell interval ordered. The previous 2,048-panel reference enclosed this length in \([3.1398967943451113,3.140064604275455]\). A new proof using the tighter table must bind its own source and field, and can retain already paid original cells only on the same physical identity and bound.

```sh
node scripts/3f95_short_waist_d2_signed_volterra_replay_audit.cjs 64 96 128 192 256 384 512 768 1024 1536 2048 3072 4096 6144 8192 12288 16384 32768
node scripts/3f95_short_waist_d2_meridian_taylor_reference.cjs 1024
```
