# A signed calibration of the first 21 completed physical grid jobs

On the true normalized R242 low input, the 125,952 new negative column cells and 15,101 new positive column cells together cost **less than $.178660$ in the full raw primitive and $.137245$ in either characteristic density mean**. The negative part alone costs $<.002189$ in that raw primitive and $<.003542$ in each mean. These are additional source supports, disjoint from the R231, R235, R238, R255 and R256 supports.

Adding the established R256 ledger gives the following simultaneous bounds on its enlarged, still partially corrected trial. The complete normalized primitive error from the original low injection $E$ is $<.408944$, the existing left-$\mathcal B$ high row is $<.312352$, and each signed characteristic mean costs $<.314051$. After recalibrating the low target by the inverse of this partial $E^*X$, its high row costs $<.528465$ and each mean $<.531340$. The remaining grids, independent high square with both physical feedback legs, finite constraints and other ports are still required.

## Complete original source and support

The 16 negative jobs of run 46639875865/1 (event 0639cf560d47834e54e9c3f6bfe5107896f09d78) supply all 128 original columns on $[40,256)\cup[288,1056)$. The five positive jobs of run 46647515267/1 (event 12479506d591ce4ef08139a7d710cd668818a088) supply the grid-prescribed groups in the following disjoint radial/column rectangles. Endpoints of every interval are left-closed and right-open.

| Positive cell interval | Original columns |
|---|---|
| $32{:}40$ | $32{:}128$ |
| $40{:}63$ | $0{:}128$ |
| $63{:}64$ | $0{:}125$ |
| $256{:}288$ | $0{:}96$ |
| $608{:}672$ | $0{:}128$ |

The last rectangle gives 8192 column cells. All other positive rows are included in the stated 15,101. The original worker and taper cut vector are unchanged. The receiver checks that each selected column lies in its untapered R235 prefix and that its radius is exactly the original radial interface. All negative pilot and previously admitted exact support sets are excluded. In particular the previously admitted negative $256{:}288$ and positive $256{:}288$ stable columns are independent prior supports.

[The log admission](../notes/astra-fa7bea82-waist-grid-log-admission.py) reads every complete job log, the exact run, event and attempt terminal, each complete group and source row. The canonical row-stream and receipt byte hashes and sizes agree with the terminal. Both adjacent dyadic endpoints agree on every internal seam. Whenever a saved R200 section is present, its whole $385\times128$ original hash and its actual binary64 column-slice hash are checked before use. At a nonarchived internal section the matching endpoints of the two directed continuous rows agree. Each interval source retains every original column, both physical states and its reported support. All four negative or three positive original numeric channels are independently resummed in exact rationals and checked for equality with the original group result.

The first receipt (18,321 B, SHA256 07143951accee0e1db3ef6280d77b5162eb19c30c401dc6c32a03fd06efdcfaa) covers negative jobs 142615923876, 142615924218, 142615924238, 142615924251, 142615924297, 142615924313, 142615924320, 142615924336, 142615924342, 142615924401, 142615924426, 142615924446, 142615924486, 142615924565, 142615924640 and positive jobs 142642590183, 142642590759. The second (3,957 B, SHA256 71dcf215c47100ab13185b321a78c5e1e114a04572f55b7642ce4e9847e22d73) covers negative 142615924327 and positive 142642590650, 142642590655, 142642590683. Both include each original full-log length and SHA and all original scientific group hashes.

## Receive all supported columns before choosing the right hand side

Use the [R255 actual radial dual](../results/R255-original-positive-prefix-residuals-through-the-full-Gram-dual.md) on precisely these selected positive supports. On each column, integrate its true $J^2$, direct $D$, and ordinary squared source from all its supported cells, using its original MATRIX row and gauge. With the original outward square root let
$$
 W_j=\min\{3.877496\,J_j+D_j,\ 19.464492\sqrt{\textstyle\sum\Delta r\,O^2}\}.
$$
The [joined receiver](../notes/astra-fa7bea82-waist-joined-grid-prices.py) restores the full 4650-row profile and its exact chain, the original 4656 positive radii, all 128 complete cuts, and checks these whole jobs against their admissions. For the negative rows write $g_j$ for the complete original raw cost on each and $m_j$ for its recomputed separate mean upper. Specifically the strict mean is the original R238 expression. Only on the root sources the original explicit $15.85\int g_{\rm mix}$ is replaced by $8.120197\int g_{\rm mix}$ from R250. This is substitution on the same nonnegative source, including its original scalar mean. Let
$$
 w^{\rm raw}_j=g_j+(7.83/.73524916)W_j,\qquad
 w^{\rm mean}_j=m_j+8.120197W_j.
$$
Both are nonnegative full *column* upper bounds. The induced norm after the true signed input $L$ is at most $p_w(L)=\sup_{\|x\|=1}\sum_{j=1}^{128}w_j|(Lx)_j|$. In particular no orthogonality of propagated fields on the common waist or between signed means is imposed.

## Signed Gram on the true R242 low lift

Set $T_*=W_{128}^{-1}P_{120}^*$, where $W_{128}$ is the R200 matrix formed from the full signed waist array and the physical odd primitive row $-1/(4j)$. Then $L=T_*P_{120}U_{\mathcal H}\mathcal B E/b$. The raw projections, translated angle, true normalization $b$ and physical stable coordinates are those of [R242](../results/R242-normalized-low-waist-lift-and-true-full-input-chart.md). For any real candidate $A$ one has
$$
 p_w(A)^2\le N_w(A)^2=
        w^T|AA^T|_{\mathrm{entrywise}}w.
$$
Indeed $p_w(A)=\max_{s_j=\pm1}\|A^T\operatorname{diag}(w)s\|_2$. Expand its squared norm and use the absolute values of the row Gram entries after taking the complete signed dot products. For an operator error of size $e$ one has $p_w(A+\Delta)\le N_w(A)+\|w\|_2 e$.

Let $T$ be the dyadic candidate for $T_*$, with one rational-residual correction. The original least-singular bound $.000016724476$ gives $r=\|P_{120}^*-W_{128}T\|_F/.000016724476<10^{-18}$. In particular $\|T\|<60000$. The new $2048$-node DFT supplies a dyadic matrix $M$ for $P_{120}U_\Phi P_{96}$ using the four signed actual finite harmonics in the R242 chart. Its complete per-entry Arb radius is $<10^{-15}$. For $|k|\le120$ each nontrivial alias has absolute index $\ge2048-120$, hence displacement at least $2048-120-96$ from both input signs. The original weighted coefficient series of $\Phi'\exp(4ij(\Phi-\mathrm{id}))$ at $\tau=.3$ bounds the sum on both infinite alias rays by $2(1+d(\tau))\exp[4(96)s(\tau)-4(2048-120-96)\tau]<10^{-30}$. Thus the whole matrix error costs $<2\,10^{-13}$ by Frobenius; the genuine finite chart push costs $<1.02$.

For $n=90,96$ set $B_n=T M P_n^*$, $A_n=N_w(B_n)+\|w\|_2[1.02r+60000(2\,10^{-13})]$ and $C=N_w(T)+\|w\|_2r$. R242's full true chart error on $P_n$ costs $e_n=(.0000111+1.017(.000000246)4n)/\sqrt{.983}$. Write $R=\mathcal T_wI$ for the original physical multiplier (its symbol here is independent of the numerical column weights). The direct identity part of $\mathcal B E$ has degree 96. The $P_{90}RE$ part costs at most $1.335/4$, and the complete $Q_{>90}RE$ from R242 costs $<.006214$. The true density pushes the last piece at cost $\sqrt{1.017}$. On this one original normalized input one consequently has
$$
 p_w(L)\le\frac{A_{96}+(1.335/4)A_{90}
   +C[e_{96}+(1.335/4)e_{90}+\sqrt{1.017}(.006214)]}{.73524916}.
$$
The Gram and all applications of each column weight use exact integer arrays with common positive denominators. Each final positive square root is rounded up. The resulting raw and mean bounds are $.178659735$ and $.137244286$. Restricting to only the negative contribution in each of the same 128 rows gives $.002188363$ and $.003541354$. This pays the complete angular change, including the part of $\mathcal B E$ beyond the finite chart, on the actual same normalized input.

The [signed calibration](../notes/astra-fa7bea82-waist-joined-grid-lift.py) uses the .990 norm of $V$ only when returning from the raw primitive to the normalized waist. For the already left-transformed high output it uses $\mathcal B V=bU_{\mathcal H}^{-1}$. Thus the [R256 partial response](../results/R256-sixty-four-further-full-column-negative-residual-cells.md) together with these new terms costs $<.232070+.990(.178660)<.408944$ on the full normalized primitive, $<.179861+.73524954(.178660)/\sqrt{.983}<.312352$ on its complete left-transformed high output, and $<.176806+.137245=.314051$ on either mean. In the final inversion use the unrounded sum $.232070+.990(.178660)=.4089434$ in the denominator. The new bounds apply on the original constrained square and its finite-input chart, with both characteristic means, true Robin, selected height, high input, metric, jump and phase ports retained.

The admission source SHA256 is 99d9f677e195e199873d3aa819653d6c7a4159c2176ab917ed04a69f6fc9228f. The joined-price source SHA256 is 3c9a533acd83897917985eabce6c6e8dff45b2c95dd64160e2b7349592dd1786. The complete 22,218-byte outward per-column price file has SHA256 30388affa11c9530bca563766c4189026b0f8dee1c634d746bc2dfff6b618afd. The signed-lift checker SHA256 is 1ffb35e406d4067ebe9db4455f542e0fe1e4a989229451a9d60dd1baec7f9af0, and its full 510-byte receipt SHA256 is e830079dd205df87b68e7520a29ec2a6506ac59c9a7c34f1abaf37a3c8193bd5. The R200 signed 394,240-byte terminal and all original H/K/Gram data enter with the same pinned identities as R237, R242 and R255.
