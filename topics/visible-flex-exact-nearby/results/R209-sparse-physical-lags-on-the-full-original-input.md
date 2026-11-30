# R209. Sparse physical lags on the full original input

The complete finite natural band \(97\le j\le1023\), acting on the full normalized original input, contributes less than **7.386493595744** to the projected local negative waist estimate. Adding the high and infinite bands as in R206 gives **9.734064924744**, above the required \(5.5\). Both numbers are upper bounds. They do not give a lower bound on the actual map.

## Certified calculation

The [signed physical lag contract](../notes/2026-11-30-sparse-physical-lag-contract.md) uses every original column and both mode signs. It retains the signed Laurent center \(h=-128,\ldots,128\), the entire central natural range, all 16 physical radial slabs and the separate strip remainder. For a fixed \(h\), each physical output \(p=\epsilon j+h\) has a unique signed input; the angular mean \(p=0\) vanishes. The two weights are the real physical \(\Lambda_p^{-2/3}\) for \(0<|p|<m\) and \(\Lambda_p^{-5/3}\) for \(|p|\ge m\), where \(\Lambda_p=(1+16p^2)^{1/2}\). Apply the R150 strong projected cost \(0.0262\) and the R199 weak high cost \(C_m\) after taking the squared Hilbert--Schmidt sum at that fixed lag. Summing these separate lags and integrating in physical radius gives \(H_{m,d}\) on the selected original columns. Projection on each reflected pair is contractive after taking the larger of the two sign coefficients. This identity uses orthogonality in the input and in the finite pre-evolution physical rows only. The full unprojected analytic remainder is received through R203 on the actual projected left read.

Put \(B=2.936765(4.394308)\), \(w=388^{-1/3}\) and denote the independently received strip tail by \(T\). For each of six physical cutoffs \(m=12,24,32,40,48,64\) and five original signed denominator thresholds \(d=256,128,64,32,16\), the bound is
\[
 10.611\sqrt{(Bw\,1.013/d)^2+
 \big(H_{m,d}+T\,4.394308\,w(1.013)(.573)\big)^2}
 +10.611 Bw\big(d_J+\sqrt{1.026}(.491)(.573)/388\big).
\]
The circle restriction gives orthogonal original subsets at each threshold. The complete original input includes the analytically controlled large original frequencies entering \(d_J\). The separate identical \(10.611\) in both terms restores the original scalar inverse normalization. All 30 tests are valid. Their recorded danger counts in the displayed threshold order are \(128,65,37,15,8\).

The full sum selected \(m=64,d=32\). Its central \(H_{64,32}<.689931754677693\), normal term \(Bw(1.013)/32<.056011247795684\), and \(T<3.099335239487\,10^{-9}\). The complete \(d_J<.001478195413789\), isolated alpha error \(<.000734476777421\), and last additive term \(<.041542169460820\). The reported old-total bound was \(7.386493595744+2.633882607=10.020376202744\). The later [R206 high-band result](R206-projected-strong-low-tail-of-the-high-natural-bands.md) replaces that single high/infinite term by \(2.347571329\), giving the stated comparison. Independent nonlocal columns, positive return and the infinite Schur graph are separate obligations.

## Complete reception

The [scientific entry](../scripts/fourfold_codazzi_sparse_physical_lag_reception.py) ran once in Actions run 46391264819 attempt 1, job 141753993565, event 4816fc9a6d4cf527ec656d84146b8d0fac0669f9. The source SHA256 is 2d46ef0561d1efc608063889a894f9629fa398026c7e7c9371ff56c1e7cf12ee and manifest SHA256 is 60d9734c5dd8253d7fa5722f276129fd1a661de2b3e6719c0f7e634289a8e471. Its complete 455655-byte provider log has SHA256 4689cd779df39db1624eb10fc7d0b42e7c08404b719833ffbb87a3e7d3881ad3, its 5452-byte scientific terminal SHA256 is 7305ebe534722451b17d2da7e2f9262cb0b2a02f9346fda0b0c98378bae4ded6, and all 18 canonical prefix records give chain e0b18e5b2905d4f8742dc5dfe2b0d4008b675fe918124a4024374a9c5156154c. Its terminal actual pull was 5f8ac9a1dd2d1a1a209cd2d317a76d465273220d.

The [read-only checker](../scripts/fourfold_codazzi_sparse_physical_lag_log_receipt.py) received this entire provider stream in run 46394332244 attempt 1, job 141764366115, event 29ac0b8c94e1486a768238cd5867ab6d6817d946. It verified the exact prefix and slab progression, coverage, source and final record, then reassembled all 30 complete fees with rational arithmetic and outward \(2^{-200}\) roots. Its source SHA256 is fdaf1a712c451e4207248f6ed394cbe25534a983993b00e23fdd39e0d5070b55. Its 6324-byte canonical payload independently hashes to 193e95620c82890b58141035094f1435c8878fc29bfd58a68fc866611bbcafbc. Neither job re-evaluated any completed ancestor scientific norm.
