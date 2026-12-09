# R1492 — Continuous diameter bounds for three finite endpoint pairs

Proved for these exact finite words: every movie retaining their material endpoints passes the amplitude/initial-diameter test. Common metric, embedding, reach, image quotient and finite flexibility remain unpaid.

## Exact objects and reproducibility

All constants and runtime coefficients are their exact binary64 dyadics. The first word uses R1486's coefficient lists. The other two are separate changed endpoint pairs.

| Word | Bytes / SHA256 | Initial diameter | Material displacement / initial diameter |
|---|---|---|---|
| Original |1233 / fe58b1b77514c736cabbbd4cace7b9359511b049a69da7d3b7018e660663dcb4|<1.54|>.20057635945|
| Five marked updates |3166 / 9f9e43d41bf4bf7084fd06704fe7156f488aea4e023bfe23f10a21f04eb967dd|<1.544|>.20005673158|
| Subsequent mean-H adjustment |3159 / 74652ff363f56d61cacad2b3afe47a727ed876e8fc5a5884c944b6260a897b74|<1.544|>.20005673158|

The original certificate bounds both endpoint diameters; the other certificates bound their own initial diameter.

Complete source/proof/returns: f16e60d88d4b95ea888b4875790098f4b7f69f43 (original), 33fa47583fee239a7fad83b928c0ee087104a9b9 (integer-frequency correction and both full reruns), 487b8949c492adac8d9d69494237df0a6f3bdd47 (transformed checker), and 1e8dba213b664bd75c750558e0cc1f4194c71106 (four new sources, complete adjustment and released-intermediate trials). Read each whole JSON through the repository Git blob API.

Cold manifest 1f38d31516d521e64f3241b83611d81679736dd7 checks all 24 modules/92674 bytes, 16 parents, 56 imports, six export edits and two integer-power edits. Save the unchanged pure packages as PURE/<oid>.json; run `node r1492_cold_build.cjs PURE BUILT`. The original 39/25 attempted/accepted bilateral corrections, five changed mothers and 21/7 middle corrections finish fully before the same-process certificate. For the final word, follow the additional entry in 1e8dba2: four 40x80 mean-H updates, then two 96x192 updates, and pass the resulting matrix to the SAME transformed certificate. A changed runtime digest requires its own certificate.

## Original finite maps

Let x=sin(theta), c=cos(theta), R=.47,H=.63,m=1.000350973194,k=2.1,alpha=.025,v=(.03,.042,.025). Let U(x²) be the frozen degree-eight Bernstein polynomial and b(x) the frozen even Chebyshev polynomial. With primes denoting theta derivatives, set
```
r=R c U, z=Hx, B=c³b,
Z=R c²[U c b'+3c U' b-6x U b]/(2H),
E=(r cos q,mr sin q,z),
Y=(-2B cos³q,2B sin³q/m,Z cos(2q)),
D=1+alpha z,
N±=E±{v cross E+kY+e_z alpha k(zZ-2rB)cos(2q)}.
```
The actual maps are N±/D, including both poles. D>0. The identity E dot Y=(zZ-2rB)cos(2q) proves the projective numerator formula. Constant orthogonal registrations preserve distances.

For a proposed diameter d, prove Phi±=(d D/2)²-|N±|²>0. All arithmetic uses outward intervals with 112 fractional BigInt bits and exact IEEE754 decoding. De Casteljau applied to x²=(1-cos(2theta))/2 yields U's finite Laurent coefficients; their absolute sums weighted by integer frequency powers bound derivatives through order three. The two frequency powers use BigInt, as in the correction object. Leibniz bounds propagate to global Mtheta>=|Phi_thetatheta| and Mq>=|Phi_qq|.

Nodes theta=2 atan(i/N), i=-N,...,N, and four quarter-rotated q=2 atan(j/Q), j=0,...,Q-1, have exact rational sine/cosine. Their spacings are at most 2/N,2/Q. On each rectangle, bilinear interpolation differs from Phi by at most Mtheta/(2N²)+Mq/(2Q²). Thus a positive minimum nodal lower bound minus this charge covers every point, poles and seams included; no mixed derivative is needed.

Both complete original budgets returned: (N,Q,d)=(384,160,1.5435), 492160 nodes, and (768,224,1.54), 1377152 nodes, both signs. Both complete budgets were rerun after the integer-power correction and EVERY returned field matched. The final lower numerators are
12384099596233876732840516552217 and 12936306706589552451997264892550, divided by 2^112. Hence both diameters are <1.54.

## Changed marked pairs

Register both original maps by their actual stored frames. Let O_i be each first equatorial marked position, A=D(F0-O0,F1-O1), Q=|A_first3|²-|A_last3|² and W=(DA,D²,Q). For the actual finite 8x8 matrix M, put
```
u=M_row6 W,  E_j=M_rowj W+O_j u (j=0,...,5).
```
The changed pair is E_first3/u, E_last3/u. No exact neutral orthogonality of floating M is assumed. For its INITIAL image prove Phi=(.772u)²-sum(E_0²,E_1²,E_2²)>0. The stable exact identities u=D²+[(M-I)W]_6 and E_j=D N_j+[(M-I)W]_j+O_j[(M-I)W]_6 retain the identity cancellations. Absolute derivative triples and Leibniz rules give global second-derivative bounds. The preceding interpolation argument applies on every adaptive rectangle. Positivity of Phi excludes u=0 everywhere; a positive node fixes its global sign.

Both original adaptive budgets start with 24x32 rectangles and bisect both axes to maximum depth eight. The 3166-byte word used 94556 boxes/72070 nodes; the 3159-byte word used 100028 boxes/76194 nodes. Both have zero unresolved boxes. Their respective strict minimum Phi numerators are 1200304327711157461694024858 and 5872591695262274463928475204 over 2^112. Each initial image lies in the radius-.772 ball, so each D0<1.544.

## Full-E(3) material certificate and remaining gap

For ANY rigid placement, including reflection, the largest displacement at two fixed material points is at least half the absolute change of their distance. This follows by applying the triangle inequality to their difference vectors; translations cancel.

Use x=0,q=pi/2 and 3pi/2. For the original pair the two half-chord lengths are sqrt((v_z mr)²+(mr±2kB/m)²+(v_x mr)²). The projective vertical correction is equal at both marks and cancels in their chord. Here v_z=alpha=.025, but the first term comes from v_z. The lower half-distance change is 1603836081693008530637782620088944/2^112. The two changed words are evaluated directly with their own matrices: lower numerators 1603836081693004962920461149888244 and 1603836081693006214241508989312202. Division by the respective proven D0 bounds gives the table, uniformly over all Euclidean registrations.

Root reviewed all proof and checker code, the full cold manifest and integer patch; the displayed receipts are the original complete agent executions. No old-word geometry is transferred. On the last word, independent 133x256 mean-H quadrature differs by 1.28645e-15; this is numerical, not an exact equality proof. Its actual 33-time Gram maximum remains .03319236. On the preceding word, releasing all seven intermediate 360-dimensional position corrections completed four rounds: 28 attempts/25 accepted, independent 3055x65 Gram .03319807 -> .03320234. Marked intermediate chords changed by up to .03046146. These are failed whole-movie metric tests, despite the rigorously sufficient endpoint amplitude.

## Two further actual endpoint words: chord boosts and fresh complete diameter covers

A useful exact source transformation is the neutral boost of two endpoint position maps. Center each map at the first material mark and let u,v be unit directions of their respective chords, of lengths L0,L1 with L1>L0>0. On those two scalar components apply the matrix (cosh(beta),sinh(beta);sinh(beta),cosh(beta)), leaving the perpendicular components unchanged. Its neutral orthogonality gives dA_beta²-dB_beta²=dA²-dB² pointwise. Provided both resulting signed chord lengths stay positive, their sum is multiplied by exp(beta) and their difference by exp(-beta). Thus the two-mark material witness is multiplied by exp(-beta). With t=tanh(beta/2), this factor is (1-t)/(1+t); the positivity condition is beta>(1/2)log((L1-L0)/(L1+L0)). This identity does not transport a diameter, tube, mean-curvature condition, or intermediate movie certificate.

The native run48322536883, job148368705043, used the independently reconstructed joint mother, four actual boosts, all16 admissible stabilizing directions, five coarse plus three fine mean-curvature updates, and all original selected intermediate-position steps. Root read its complete14831B source7533a9394ad266a38b1983fe53cdcafbaa4bd4c2 and6311B receipt39ab56d4598f98999f4d043ee125848acfe55644. Each selected word received its OWN full112bit initial-sphere diameter cover and material chord interval, with no unresolved boxes:

|Actual finite word SHA256|Bytes|t|Strict initial diameter upper bound|Whole boxes/nodes|Strict material ratio lower bound|
|---|---:|---:|---:|---:|---:|
|02cb03d5f0dd543ef103a92a3c1177d85fc0f719e4035ab71b150ab835b2a13a|3399|-.01|1.5075|142964/108892|.20903996482|
|ada057adca52cc8e51e56d94afb217b094853338022dde5e79f6bf43833b20c4|3373|-.025|1.4867|157688/120052|.21842199702|

The ratio interval lower numerators at denominator2^112 are1085397552647495679951567974504993 and1134111848982575569841719476299329. Exact integer rounding down gives the displayed decimal bounds. The generated finite words remain in artifact16294118990, ZIP13621B SHA256 f8f7a72472a398aec2595111f53e56da1a0ed7a2521f35a4be5ce5dd24c1cd1d. This artifact and both raw receipt intervals are retained in [the full physical-return ledger](../notes/2026-12-09-native-registered-endpoint-transport.md).

Their original49-phase sampled movie errors were.01826656816974702 and.03477019721999208. Later complete whole-chord continuation and normal/tangent-frame attempts remain separate in the ledger, including all failed directions. The new end shapes have paid continuous initial diameter and full-E(3) material bounds only. Their mean-H balances, endpoint Gram comparisons and curvatures have only the stated numerical scope; no whole common-g or full-time reach certificate is transferred.
