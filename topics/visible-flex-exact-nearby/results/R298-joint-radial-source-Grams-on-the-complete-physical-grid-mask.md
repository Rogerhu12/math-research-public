# Joint radial source Grams on the physical 37-job mask

On the complete R289 mask, charge the original 128 source columns **together on each positive radial cell**, then the complete normalized low input through its true chart. With the R283 four physical source directions retained, the complement costs $<.791889$ in the full old-circle primitive and $<.606292$ in either characteristic density mean. With the eight R294 directions retained these become $<.367802$ and $<.281520$. All the original R289 negative charges on the same input are included.

| Actual original input map | Positive free-mean $J$ | Direct tent $D$ | Ordinary $O$ | Positive weak return | Full positive and negative raw | Each positive and negative characteristic mean |
|---|---:|---:|---:|---:|---:|---:|
| $L$ | .036826 | .000007130 | .026829 | .142799 | 1.523809 | 1.164615 |
| $(I-P_4)L$ | .019108 | .000005272 | .017636 | .074096 | .791889 | .606292 |
| $(I-P_8)L$ | .008877 | .000002514 | .007694 | .034423 | .367802 | .281520 |

Here $P_4=QQ^+$ and $P_8=P_4+XX^+$ with the exact R283/R294 directions. The full original trial is used throughout this table. The separate R291 trial modifies only the companion directions on its named intervals. The entire eight directions, all 32 stable inputs, and the original true positive/negative root and high-input feedback remain in the equations. All estimates concern 166912 negative and 105213 positive column cells of the named 37 jobs, with the exact pilot exclusions and cut masks of R289. They do not establish the full waist inverse.

## Receive the original 832 positive radial cells before summing the rows

The [radial source reader](../notes/astra-fa7bea82-waist-radial-input-gram.py) checks the five complete original R275/R280/R289 admissions and the identities of all 37 jobs. For each of their 16 positive jobs it rechecks the decoded byte count and SHA256 of the entire log, every canonical group row chain, the genuine physical radius of each row, and the prescribed five bands. It checks unique pairs (radial ordinal, original column) and verifies 832 radial cells and exactly 105213 column cells. The bands are the original nonnegative certified cell-RMS bounds before integration: $h_i^{\rm band},l_i,m_i,t_i,o_i$ are rows of 128 entries for high, low, independent angular mean, odd tent and full ordinary residual. All unsupplied coordinates of a particular masked source cell are set to zero. The physical union includes all 32 stable inputs at their own supported positions.

Denote the true cell width by $a_i$ and the original R156 free-mean MATRIX rates by $g_{Hi},g_{Li},\ell_i,z_i$. Form three nonnegative rows per cell,
$$
 V_{i1}=\sqrt{a_i g_{Hi}}h_i^{\rm band},\qquad
 V_{i2}=\sqrt{a_i g_{Li}}l_i,\qquad
 V_{i3}=\sqrt{a_i}(\ell_i l_i+z_i m_i).
$$
Form $V^O_i=\sqrt{a_i}o_i$ and $d=\sum_i\sqrt{a_i\int_i\psi^2}\,t_i$ from the exact R255 physical tent integrals. The complete 4650-row free-mean trajectory, mask, and radius/collar bounds are those of R255 with its original checked chain. The reader rounds every row entry outward on $2^{-80}$, uses the entire exact dyadic row vectors in the usual matrix products, and adds the tent entries on that same lattice. Write $G_J=V^TV$ and $G_O=(V^O)^TV^O$. Both exact rational matrices have nonnegative entries.

For **one and the same actual physical input** $c\in\mathbb R^{128}$, the Hilbert triangle inequality inside each original source band gives the legitimate upper seminorms
$$
 J(c)\le N_J(c):=\|V|c|\|_2,\qquad O(c)\le N_O(c):=\|V^O|c|\|_2,\qquad D(c)\le d^T|c|.
$$
Each coordinate of $V$ has already included its own true cell width and free-mean gauge. In particular these formulas keep the cross products of original column bounds only at common radial support before summing. All five source channels, their two physical parities, and the original scalar mean enter. Signs internal to an original individual residual are allowed to vary within its certified band.

## Positive diagonal bound and the actual angular chart

For every positive vector $p$ and symmetric entrywise nonnegative $G$, define $u_j=(Gp)_j/p_j$. Then
$$
 |c|^TG|c|\le\sum_j u_jc_j^2
$$
by $2|c_jc_k|\le(p_k/p_j)c_j^2+(p_j/p_k)c_k^2$. On any prescribed signed matrix $M$ this gives $N(M)\le\|\operatorname{diag}(\sqrt u)M\|_{2\to2}$. Distinct positive $p$ may be used for the three finite matrices in the true angular decomposition because each bounds the same underlying subadditive $N$. On its Euclidean error term use $N(c)\le\sqrt{\max_j(G\boldsymbol1)_j}\,\|c\|_2$. For the direct tent use $p_d(M)\le\sqrt{d^T|MM^T|d}$ and Euclidean bound $\|d\|_2$.

The [signed calibration](../notes/astra-fa7bea82-waist-radial-gram-calibration.py) applies this to the three real maps $K=I,I-P_4,I-P_8$. It verifies each symmetric projection exactly. For $K=I-P_8$ it uses the orthogonal projector onto the column span of the complete dyadic $[Q,A]$, identical to the R294 orthogonal sum. For the true lift $L=T_* P_{120}U_{\mathcal H}\mathcal B E/b$ it computes the finite matrices $KT,KTM,KTM P_{90}$ with the same original terminal, selected angle, and $b$-normalization as R283. For any of the three seminorms let $(t,b_0,b_{90})$ denote the three signed bounds and $C$ its Euclidean bound. With $e=1.335/4$, $r=\|T-T_*\|<10^{-18}$ and $\epsilon=C(1.02r+60000(2\,10^{-13}))$, use
$$
 [b_0+\epsilon+e(b_{90}+\epsilon)+(t+Cr)(e_{96}+e e_{90}+\sqrt{1.017}(.006214))]/.73524916 .
$$
This R283 inequality follows by subadditivity of the receiving seminorm and $\|K\|\le1$. The full change of angle, both Fourier signs, the original Toeplitz output above 90, all finite chart roundoff and the actual mandatory normalization are included.

Each finite matrix is first rounded on $2^{-40}$, costing at most $128\,2^{-40}$ in operator norm; each $\sqrt{u_j}$ is enclosed above rationally. The scaled signed matrix is then rounded on $2^{-65}$ with cost at most $128\,2^{-65}$. The first error is multiplied by $\max\sqrt{u_j}$, or $\|d\|_2$ for the direct tent. For every resulting dyadic matrix $Y$, a proposed scalar $s$ is accepted only after an exact rational congruence and strict positive row dominance certify $s^2I-Y^TY\succ0$. The [positive vectors](../notes/astra-fa7bea82-waist-radial-positive-weights.bin.gz) are fixed nonsingular weights. Their 4608 decoded bytes are little-endian uint16 in order whole/four/eight, $J/O$, $T/TM/TMP_{90}$, 128 rows. Each word $q$ gives the positive integer $(16+(q\bmod16))2^{\lfloor q/16\rfloor}$. They were chosen using a floating trial minimization of the signed spectral norm. Validity uses only the published positive integers and exact bounds.

Finally use the actual R255 weak norm $W=\min(3.877496J+D,19.464492O)$. The full unscaled positive primitive costs $(7.83/.73524916)W$ and either true characteristic mean costs $8.120197W$. Add the complete negative-only upper for that very same normalized input, from R289 for $I,I-P_4$ and R294 for $I-P_8$. The two companion formulations and all other height, exterior, phase, mean, high/low and metric equations retain their original inputs.

The source reader SHA256 is dfb51fc73769c4cea1bdd879db041ba842ad4c9ad4f3a96743e5741bb80731a4. The 1191519-byte full radial matrix receipt has SHA256 1d4743e6eb060fdda851e051349cd71837c10062cb4b31c1839c80fe4bbfb380, or 548671-byte lossless gzip SHA256 334a3e282c455f51d70a80e171cae9126f10b81d32342108868e6d8e9a1ad712. The signed calibration source SHA256 is 0720bad91d35b176578f756eb1b70cbae01c563afa20848da3318dd7877907db. The weights are 2658-byte gzip SHA256 1ab06a6190de11e5933702019d4f8a4da541801c0221a00762f6caeb4f92249d, with decoded SHA256 9eeef20f6bf2e6b846f79342417a87a0fdee819d0b9c8a48e82c4428f23b3a90. The new complete 1546-byte signed result has SHA256 c73efcde9133d3704b4f6be28129693da4f6c2a71bc6365f796067662b87977d. Both programs use --repo and --work; the radial reader also uses --grams for the complete original MATRIX/mask input.
