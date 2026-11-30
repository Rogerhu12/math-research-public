# R225. Actual first positive-cell costs with both shared parameters, and the two complete root unions

For the same 128-column \(P^*\) trial as R210, the positive first ordinary cell now gives upper fees **.000013116545716** and **.000004357705710** on the original 96 and 32 columns. The complete 33-panel positive and 32-panel negative root unions together give **.000017656783040** and **.000005880403154**; the combined 128-column upper is **.000018610242571**. This last number is still above the R200 finite-center singular lower .000016724476. These figures concern root panels. The rest of the physical response and the infinite graph retain separate charges.

The [common-parameter proof](../notes/2026-11-30-true192-first-positive-common-parameters.md) and [source](../scripts/fourfold_codazzi_true192_first_positive_parameter_corners.py) take the original signed degree-seven polynomial, seven archived full vertices and the exact signed algebraic root target. In the first regular cell \(I=[2383968743003/10^{13},1192029371497/(5\,10^{12})]\), write \(h=|I|,\ z=(r_+-r_*)/h\), \(0\le z\le Z=1/9999999\). The root correction \(P^*=P+(e-r)S(z)\) includes a uniform entrywise chord remainder below \(2.80\,10^{-12}\). The endpoint residuals at \(\lambda=\delta_*/d=\pm1,\ d=4684129926501/(5\,10^{22})\), include the mean and whole ordered primitive; the exact quadratic \(A_2\) fills the interior \(\lambda^2-1\) term. At each \(z\)-corner the two signed endpoint operators use the same shift. The full residual has physical quarter-support \(|j|\le384\), Fourier frequency \(4j\). All eight source bands on every column are received. The following are upward bounds in the original R210 charges after the 96/32 column grouping.

| Root corner | Generator term | 96 columns | 32 columns |
|---|---|---:|---:|
| \(0\) | \(\lambda=-1\) | .000000059562405 | .000000021798998 |
| \(0\) | \(\lambda=+1\) | .000000059864391 | .000000021866041 |
| \(0\) | \(A_2P^*\) | \(10^{-15}\) | \(10^{-15}\) |
| \(Z\) | \(\lambda=-1\) | .000013116545709 | .000004357705706 |
| \(Z\) | \(\lambda=+1\) | .000013114563048 | .000004357082047 |
| \(Z\) | \(A_2P^*\) | \(10^{-15}\) | \(10^{-15}\) |

The outer root-position corner supplies the larger certified fee. These endpoint uppers do not give lower bounds for any chosen root. Taking maxima and adding the quadratic fee separately on each original column and band gives the stated first-cell result. [R218](R218-positive-root-source-localized-to-the-first-ordinary-cell.md) measured the former bound of roughly .001702790143 and .000566471836 on this cell. All ordinary endpoint states, true common root, partial bridge and interior traces are preserved.

The [transport checker](../scripts/fourfold_codazzi_true192_first_positive_corner_receipt.py) checks the complete original R210 log streams and this entire new 128-column packet. On the one identical first-cell trial it takes the smaller per-column upper for each of the same eight source norms from the old and new proofs. It then recomputes all collar/ordinary charges in row order, independently reconstructing the original 33 positive and 32 negative charges before the replacement. Sum the source squares/radial tent within each positive column, add the negative contribution to that same column, then take the normalized group norms. The observed values are

| Included original panels | 96 columns | 32 columns |
|---|---:|---:|
| Positive 33 | .000016890568569 | .000005625435221 |
| Negative 32 | .000000766282372 | .000000254967969 |
| Both full root unions | .000017656783040 | .000005880403154 |

The first admission attempt 46400666093/1, job 141785996954, stopped before every scientific prefix because the input-only donor guard saw NumPy imported too early. The correction moved that scientific import after genuine donor admission. The successful first scientific output came from 46401166306/1, job 141787710626, event 56b631b7c33a230c79101b70087952ca1ca7426f. The source SHA256 is c4cd2cca490846c283fcd17bfbd2940892d82643a1697d402769be8066cbe416; the seven original signed vertices hash to 4efffc5b410efc005f339dc2e261b7ed994c2735f51d57b1edb9d2540688cfc7; the completed 423048-byte provider log to e44da70cd0a71990a83d4d879b30e35458842814963fe1360160b172f3863546; the full per-column packet to 380a61ddcc6355c7d84aea5d7d5bfff48f91e477ed81094af9e0984fbda1357e; and the scientific terminal to 0c2f3df8036d46e1ce8a8d71f68ef03dd49aa8a5590dad769a85b0d4d02f44b5. The complete transport run 46403562812/1, job 141795957159, event 9e3a67d45516803c1ab09be0c3b01a57a9425809, used reader SHA256 c845166391e0568d61e456a6fd8982f55402c7a44b32f1d4fd117c431981afba. Its full 3304-byte canonical payload hashes to a285f2b5d678d43d1e6099158c868a59812ad97c3950293ca671e2c946395f17. The two old R210 complete source log sizes and SHA256 values are pinned in that receiver. Their successful scientific targets were only read.
