# R218. The first regular positive cell dominates the current true-root certificate

Within [R210](R210-first-bilateral-true-root-residuals-of-the-mixed-192-trial.md), the single first regular positive cell has unscaled waist upper \(.00170279014279\) on the 96 original columns and \(.00056647183564\) on the other 32. The other 31 regular cells together have the much smaller upper \(.00001062744778,\ .00000355276583\). This identifies the dominant contribution to the computed upper-budget, without an inference about a lower bound on the actual matrix. The partial root bracket is a distinct small contribution.

For every original positive panel and each of the 128 columns, retain its true physical width and R210 signed upper packet. Write \(L,H,Z,t\) for the charged \(1{:}64,\ 65+,\) mean and direct odd tent source. In the collar the four contributions to \(J^2\) per unit width are
\[
 81L^2/(64\cdot .83),\quad81H^2/(64\cdot .83),\quad .500576^2 Z^2/27,\quad0 .
\]
In the bulk they are
\[
 (4.62436L)^2,\quad(2.88918H)^2,\quad(.84164Z)^2,\quad
 2(4.62436)(.84164)LZ .
\]
Accumulate them in each stated set of panels. The direct \(D\) uses \(\int t\,dr\); its reported group upper is the square sum of these integrals over the original columns. All partial data use their outward bracket lengths. For each column the unscaled fee is \(7.83(3.877496J+D)/.73524916\), before taking the final group Hilbert--Schmidt norm. Compose the union of panels by summing their \(J^2,D\) before these operations. The final all-domain values reproduce R210 exactly in its original rounding order.

| Positive panel subset | Dual \(J_{96}\) | Tent \(D_{96}\) | Unscaled 96 | Dual \(J_{32}\) | Tent \(D_{32}\) | Unscaled 32 |
|---|---:|---:|---:|---:|---:|---:|
| all | 0.00004123733380 | 0.00000000027734 | 0.00170282457368 | 0.00001371853998 | 0.00000000008793 | 0.00056648340840 |
| all_regular | 0.00004123733174 | 0.00000000027734 | 0.00170282448855 | 0.00001371853929 | 0.00000000008793 | 0.00056648338008 |
| bridge | 0.00000001304009 | 0.00000000000001 | 0.00000053846700 | 0.00000000433809 | 0.00000000000001 | 0.00000017913327 |
| bulk | 0.00000025733668 | 0.00000000011214 | 0.00001062744778 | 0.00000008602771 | 0.00000000003814 | 0.00000355276583 |
| collar | 0.00004123653085 | 0.00000000016585 | 0.00170279022793 | 0.00001371827024 | 0.00000000004980 | 0.00056647186396 |
| first_regular | 0.00004123652879 | 0.00000000016585 | 0.00170279014279 | 0.00001371826955 | 0.00000000004980 | 0.00056647183564 |
| other_regular | 0.00000025733668 | 0.00000000011214 | 0.00001062744778 | 0.00000008602771 | 0.00000000003814 | 0.00000355276583 |

Here the partial bracket is physical row \(-1\). Positive row \(0\) is the regular cell
\[
 [2383968743003/10000000000000,\ 1192029371497/5000000000000] .
\]
These two panels constitute the collar in this trace. The remaining regular indices \(1,\ldots,31\) constitute the bulk in this trace. In the 96-column group, the first ordinary cell's separate square-root parts from \(L,H,Z\) are \(<.000029091230072,\ .000029137959763,\ .000002265157872\). The 32-column parts are \(<.000009659241924,\ .000009711957195,\ .000000753559777\). The positive dual first index is the largest in both groups. For the other rows, the descending next three indices are \(15,12,11\) on the first group and \(2,5,6\) on the second. Each has dual upper below \(5.74\,10^{-8}\) and \(1.95\,10^{-8}\), respectively. The current first-cell account includes its common root-shift interval, the selected parameter, and the complete charged Fourier/radial enclosure. The stored row vectors alone do not split those operands further.

The [read-only source](../scripts/fourfold_codazzi_true192_positive_source_parts.py), SHA256 eebf5b0964d86a5f1f7712a7ac463650582d8572f973ef1ea1dfc25e51c9d597, ran in 46396787285 attempt 1 job 141772725777, event 40afe7bc36c840eb4ab42f3965599263e2af62e1. It parsed the entire 115987107-byte original provider log from run 46387338490 attempt 1 job 141740871753, event 4586a79d06c90da1743a606de78c5f3f5d09deea, SHA256 d3fe0b84e488648638150b625e31c3ff71257e7cca383ec664ae131cc2e376b3. It verified all 33 ordered cell SHA records, each eight-band full 128-vector pair, both true seams, the terminal edb2007a7254970e8ac65914b1257e9c8738381650e11b73eae8e044decd24bb and the complete chain d3a15a8ba523976949583377f1f3da69cf58024ea91af1035609f0b1d75eccfa. The full 5418-byte canonical output independently hashes to 1757fe2031e27d2d90da8369564fa8cdddf15808060eddf7017c63cb74c20861. This reorganization used exact rational arithmetic and upward roots on the actual archived values. Effective Schur errors and infinite feedback need the other source terms and intervals.
