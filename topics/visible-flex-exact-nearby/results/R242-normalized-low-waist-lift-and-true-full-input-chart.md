# A signed R200 lift of the true normalized low waist targets through the full angular transformation

**Proved on the actual selected member.** Let $E$ inject the 96 normalized reflected low cosines at the actual centre $a/2=\mathcal H(0)$. Let $P_m$ project onto the first $m$ nonmean harmonics in the circle in which it is applied, with zero extension understood. Write $b=n_g/\sqrt{2q}$, $V=b\mathcal B^{-1}U_{\mathcal H}^{-1}$ and let $W$ be the full signed R200 raw $128$-square. Define one real linear lift from the prescribed normalized low waist by
$$
 Z=U_{\mathcal H}\mathcal B E,\qquad L=W^{-1}P_{120}Z/b .                  \tag{1}
$$
Here $P_{120}$ in (1) is the raw projection, identified with its coefficients in the orthonormal physical cosine basis. Keep all original 96 root-even and 32 stable inputs of $L$, use the original positive diagonal to recover $s_{97:128}$, and prescribe $s_{>128}=0$. All free outgoing amplitudes and the independent even mean of the trial still evolve.

| Per unit prescribed normalized input | Strict upper |
|---|---:|
| Original root-even part of $L$ | $13420$ |
| Original R200 stable-coordinate part of $L$ | $3370$ |
| Whole normalized trial waist minus $E$, including every high harmonic | $.00551$ |
| Each physical characteristic density mean of the trial | $8.61\,10^{-11}$ |
| Whole normalized waist correction from the R231 and R235 supported pieces on this same $L$ | $.216$ |
| Whole normalized error from $E$ after these corrections | $.222$ |

In particular the partially corrected low-head map $E^*X$ is invertible with $\|(E^*X)^{-1}\|<1/.778$. After that same change of low inputs its remaining complete high output has norm $<.222/.778$. For the uncorrected trial the corresponding two bounds are $1/.99449$ and $.00551/.99449$. The remaining physical sources, the two ordered strong high matching legs and scalar ports still require their estimates.

## The true angle and the complete chart leakage

Write $E_0$ for the ordinary cosine basis, $\psi=\mathcal H-\mathcal H(0)$ and $\Phi=\operatorname{id}+\sum_{l=1}^4 s_l\sin(4l\phi)$ for the first four **exact** sine coefficients of the original 24-mode $H_{\rm fin}$. Translation identifies $U_{\mathcal H}E=U_\psi E_0$. It also identifies every reflected target input after $\mathcal B$ with an even function before $U_\psi$. On a translated centered input $U_\psi g=\psi' g\circ\psi$.

[RW.8–10](../results/R149-supplement-reflected-finite-waist-rows-from-complete-conjugacy.md) bounds the true odd lift minus the odd part of the entire $K_{48}\circ H_{\rm fin}$ in the physical Wiener strip $1/128$ by $e_0=.000000221003$. Its derivative on the real circle costs at most $128e_0/e$ by the Fourier multiplier bound. The odd projection kills the cosines in the uncomposed $H_{\rm fin}$. The discarded complete $K$ periodic term has supremum bounded by $k_0=\sum_l(|s_l^K|+|c_l^K|)$ and its derivative by $k_1(1+h_1)$, where $k_1=\sum_l4l(|s_l^K|+|c_l^K|)$ and $h_1$ is the corresponding full derivative sum for $H_{\rm fin}$. These bounds survive odd projection. The pinned two native receipts give
$$
 \|\psi-\Phi\|_\infty<.000000246,\quad \|\psi'-\Phi'\|_\infty<.0000111,
 \quad h_1<.017,\quad .983<\psi'<1.017 .
$$
The last assertion uses [ASQ22](../results/R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md). In particular every straight interpolation of the two lifts obeys the same derivative bounds. Differentiating its density push in the interpolation parameter, then changing variables in each of the two $L^2$ terms, bounds the norm of $(U_\psi-U_\Phi)P_m$ by
$$
 e_m=(.0000111+1.017(.000000246)4m)/\sqrt{.983}.                       \tag{2}
$$
The full push has norm $<\sqrt{1.017}$ on $L^2$.

For $\tau>0$ put $s(\tau)=\sum_{l=1}^4|s_l|e^{4l\tau}$ and $d(\tau)=\sum4l|s_l|e^{4l\tau}$. The complete norm bound for $(1-P_n)U_\psi P_m$ on centered zero-mean inputs is
$$
 F(m,n,\tau)=e_m+(1+d(\tau))\exp(4m s(\tau)-4(n+1-m)\tau),\quad n\ge m. \tag{3}
$$
Indeed, for each $|j|\le m$ the Fourier coefficients at displacement $h=k-j$ of $\Phi'\exp(4ij(\Phi-\mathrm{id}))$ are dominated entrywise by the same symmetric nonnegative convolution kernel. Construct it from the absolute Fourier coefficients of $\Phi'-1$ and $\Phi-\mathrm{id}$ via the product and exponential series with factor $4m$. Its weighted $\ell^1$ norm is bounded by $(1+d)e^{4ms}$. To reach $|k|>n$ one needs $|h|\ge n+1-m$. Young's $\ell^2$ inequality gives (3), simultaneously over every input and both signs. Density change preserves the zero mean.

## True multiplier tail in the 96 input columns

Let $T=\mathcal T_w I$. [ABFP records 1–2 and BFP.16](../results/R147-supplement-actual-full-target-nu-forward-and-Theta-column.md) give $\|w\|_\infty<1.335$, because the recorded bound is $1+W_0/4$ with $W_0\ge\|w\|_\infty$. Write $Q_{>J}$ for the nonmean harmonics $|k|>J$. In the physical row the original [PO.12](../results/R147-supplement-observation-inverse-for-physical-parameter-tail.md) and [true target inverse](../results/R149-supplement-actual-direct-target-w-and-complete-B-inverse-rows.md) define $\mathcal T_w=\Pi_+M_w\Pi_++\Pi_-M_w\Pi_-$. Both sign subspaces are invariant. The positive input at $j$ contributes $w_{k-j}/(4ij)$ to the positive output at $k>J\ge m\ge j$; the negative half is its conjugate. On reflected orthonormal real coordinates this has magnitude at most $|w_{k-j}|/(4j)$. For the larger comparison with the full multiplication $M_w I$, the corresponding coefficient combines $w_{k-j}$ and $-w_{k+j}$ with the translation phases. The common entry majorant $(|w_{k-j}|+|w_{k+j}|)/(4j)$ dominates the genuine Hardy compression and this complete uncompressed comparison independently. Reflection and translation preserve the orthonormal norms.

The exact original [DWT.1–3](../results/R149-supplement-direct-target-w-from-complete-unit-disk-input.md) gives $|w_h|\le |v_{i,h}|/|\sin(\pi h\rho)|$, with $\rho=(5831714953207175+\sqrt5)/21212218271020390$. [ASQ10.2](../results/R149-supplement-practical-high-cut-with-paid-coordinate-errors.md) gives $\sum_{h>0}(4h)^6|v_{i,h}|^2<W^2$ with $W=12044/\sqrt2$. Put $x_h=(4h)^3|v_{i,h}|/W$ and $c_h=W/((4h)^3|\sin(\pi h\rho)|)$ for $h\le4096$. At $h\ge4097$ use instead the original bound $c_h=136W/(64h^2)$. Thus $\sum x_h^2<1$ and $|w_h|\le c_hx_h$. The squared Hilbert–Schmidt norm on the real reflected inputs is bounded by the full positive quadratic form
$$
 \sum_{j=1}^m\sum_{h\ge J+1-j}{(c_hx_h+c_{h+2j}x_{h+2j})^2\over(4j)^2}
 =\langle x,G_{m,J}x\rangle .                                             \tag{4}
$$
For a positive weight $p$, the Schur test gives $\|G_{m,J}\|\le\sup_h(G_{m,J}p)_h/p_h$ by symmetry. Each summand in (4) contributes exactly $c_h(c_hp_h+c_tp_t)/((4j)^2p_h)$ on row $h$ and $c_t(c_hp_h+c_tp_t)/((4j)^2p_t)$ on row $t=h+2j$. This retains the whole Hankel and Toeplitz cross term of the entry majorant. Use $p_{40}=8$ for $(m,J)=(96,106),(64,90)$, or $p_{11}=8$ for $(96,104)$; all other entries equal one. A 256-bit Arb comparison charges each row through $4096+2m$, including its edges to larger rows. Beyond this cutoff every neighbor has index at least 4097 and all weights equal one. Its entire row sum is at most $4c_{4097}^2\sum_{j=1}^m(4j)^{-2}$. Positivity and truncation give the same Schur bound on the infinite half line.

| $(m,J)$ | Finite row-square-root upper | Infinite row-square-root upper | $H(m,J)\ge\|Q_{>J}TP_m\|$ |
|---|---:|---:|---:|
| $(96,106)$ | $.003646852$ | $.000689215$ | $.003647$ |
| $(64,90)$ | $.003496821$ | $.000688131$ | $.003497$ |
| $(96,104)$ | $.006013516$ | $.000689215$ | $.006014$ |

For $Q_{>90}TE$, split the input orthogonally at 64. The second operator costs at most $1.335/(4\cdot65)$ by the primitive. Combining these two input groups in quadrature gives $\|Q_{>90}TE\|<.006214$. The [full reflected-tail checker](../notes/astra-fa7bea82-waist-reflected-multiplier.py) independently certifies all three complete tails, this split and both transported raw tails used below. Its source SHA256 is da733c8f6ecd6e2300406df170332f741af028b99b9cb972a1b5eb50b8ca91fc. Its 1054-byte receipt SHA256 is 03c50c29816e9f1ee1d5dfd504096274b491b03b148b41c979a0599f40b1ea63. The earlier finite checker used the sign invariance of the actual Hardy compression. Equations (4) and (6) also hold with the independently computed entry majorant for both the same-sign and the opposite-sign convolution terms. The earlier signed finite DFT, Gram and matrix residual certificates retain their original 823-byte receipt.

For the $E$ term in $Z$ use (3) at $m=96$. For the $TE$ term split the target directly before its density push at $m$. Its lower band has norm $\le1.335/4$, and its complementary band costs the full push times (4). Consequently
$$
 \|Q_{>n}Z\|\le F(96,n,\tau_1)+(1.335/4)F(m,n,\tau_2)+\sqrt{1.017}\,H(96,m).
$$
At $(n,m,\tau_1,\tau_2)=(112,104,.39,.29)$ and $(120,106,.42,.36)$ the uppers are $.0111$ and $.00386$. Also $\|Z\|<\sqrt{1.017}(1+1.335/4)<1.346$. The analytic large auxiliary strip here is used only on the explicit four-harmonic $\Phi$ in (3). The true selected conjugacy uses its own width $1/128$ in (2).

## Signed solve, whole output and true receiver on the same inputs

Let $O$ be the actual signed raw primitive rows $129{:}192$ of R200. The trial's still higher raw coefficients vanish. Let $X,Y$ be the original root-even and stable rows of $W^{-1}$, and $m_0$ the independent raw even mean row of the R200 trial. From the full saved dyadic waist and the true primitive weights $-1/(4j)$ the exact rational certificates give
$$
 \|OW^{-1}P_{112}\|<.00000157,\quad \|OW^{-1}P_{120}\|<.01954,\quad
 \|XP_{120}\|<7330,\quad\|YP_{120}\|<59500,\quad
 \|m_0W^{-1}P_{120}\|<6.90\,10^{-11}.                                    \tag{5}
$$
Splitting $P_{120}Z$ again at 112 and subtracting the **whole** raw target, the complete normalized error on the same $L$ is bounded by
$$
 {\|V\|\over b}[.00386+.00000157(1.346)+.01954(.0111)]<.00551.          \tag{6}
$$
Here $\|V\|<.990$, $b>.73524916$ from [RAW96](../results/R150-finite-actual-raw-odd-waist-coordinates-on-the-original-high-graph.md) and ASQ22. Equation (6) charges the raw high tail of the desired target, the signed high image of the finite solve and their true nonbanded transform. It reaches the canonical target $E$ itself.

The complete signed head of $YP_{120}U_\Phi E_0$ has norm $<2090$, and its first 90 input columns have norm $<3.80$. To certify the densities, take the 1024 uniform points on the physical circle. At every point evaluate $\Phi'\cos(4j\Phi)$ with Arb and take the complete directed DFT. Twice the normalized real DFT coefficient at $1\le k\le120$ is the real orthonormal cosine entry, up to aliases. All alias frequencies have $|k'|\ge904$, hence distance at least 808 from either carrier. The kernel from (3) for $\Phi$ bounds the total coefficient alias by $2(1+d(.3))\exp(384s(.3)-4\cdot808\cdot.3)<10^{-30}$. At every entry the checker pays also $10^{-15}$ for its directed DFT-to-dyadic conversion. The whole matrix error is below $2\,10^{-13}$ by its dimensions. Its selected dyadic approximation has norm $<1.02$ by the density norm and that error.

For every signed block $U W^{-1}$ in (5) or in the head computation, the checker chooses a dyadic trial $T_U$ and pays $r_U=\|U-T_U W\|_F/.000016724476$ by the original R200 least-singular bound. It certifies the dyadic norm padded by $r_U$, or by $1.02r_U+59500(2\,10^{-13})$ after multiplying by the approximate chart head. The same exact rational Gram comparison as R200 proves each strict bound via positive diagonal dominance after invertible dyadic congruence. All 128 original inputs enter the solved matrix.

For the stable input in (1) use the signed head just certified on $E$. On $TE$ split at 90 directly before the true density action. Apply the head bound $3.80+59500e_{90}$ below this cut and the full density and inverse bound above it. With (2) this gives
$$
 \|P_y L\|\le [2090+59500e_{96}+(3.80+59500e_{90})1.335/4+
     59500\sqrt{1.017}(.006214)]/b<3370.
$$
The root-even input costs $7330(1.346)/b<13420$. From (5) each original characteristic density mean is bounded by $.681(6.90\,10^{-11})(1.346)/b<8.61\,10^{-11}$. This uses the opposite signed multiples of $m_0$ for the two physical means on this trial, since $u$ is odd and the waist coefficients are radial.

Finally apply [R231](../results/R231-interior-true-root-and-bilateral-waist-error.md) and [R235](../results/R235-continuous-positive-exteriors-on-the-original-128-columns.md) to these exact two input groups. Their source bounds are for the entire $Iu$ on the old circle: the preprojection $7.83$ weak-root receiver reads the full unpushed half-sum, and the $208$ pure-ordinary receiver also reads the entire unscaled primitive. The separate terminal and height charges use the full same observation. See the [original full receiver derivation](../notes/2026-11-30-bilateral-received-volume-physical-charges.md). Thus the group bounds before the earlier 128-row contraction apply to all raw output modes. Summation on these inputs followed by the true $V$ gives
$$
 .990[(.000014379746+.0000006516045)13420+
       (.000004795364+.00000001734248)3370]<.216 .
$$
This uses no orthogonality between propagated errors. The result includes the R231 root unions, its conservatively retained terminal allowance, the once-paid R179 selected-height return, and the new R235 continuous positive exterior. The positive prefixes and negative complement, physical characteristic means of their corrections, all high incoming feedback, phase, independent external ports and the nonlinear closed family are still required. No stronger output norm is inferred from the complete normalized $L^2$ estimate.

The [checker](../notes/astra-fa7bea82-waist-normalized-lift.py), SHA256 a1c83224410bfbdf9c01ddaf6c97b9c47c95bb562e33dabbe67684cc091fa7e9, used python-flint 0.9.0 (256-bit Arb), Python 3.12.14, NumPy 2.3.5 and one BLAS thread. Inputs are the RW manifest be8da3e31973d9c3725a4dcb4834287a1add06121e3853ea4308b08b656fac05 and its full original H/K receipts, plus the R200 selected waist 95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac validated by the [restorer](../notes/astra-fa7bea82-waist-restore-inputs.py). The complete 823-byte canonical output has SHA256 b63c7dbb532267125cc323ced428ca8edb24e2e4a87bb3f3e638b664f466ab46. The command takes `--repo REPO --work WORK`, with the R200 state in `WORK/anchors/negative_state_192/3073.bin`.

## A true invertible input chart and the remaining full Schur system

The low physical input coordinate $C_L=P_x L$ in (1) is itself **invertible**, with $\|C_L^{-1}\|<.160$. This permits using the 96 simultaneous inputs (1) as one finite part of the genuine augmented domain. To verify it put $K=XP_{120}$ in the notation of (5) and $J=K U_\Phi E_0$. The [additional exact chart checker](../notes/astra-fa7bea82-waist-normalized-chart.py), SHA256 39eea932dca9e52b5a2a32a1b0dfdcf236337016b2f432388225e26ddb3aad07, takes the previous full receipt, restores its signed DFT trial, and proves
$$
 \sigma_{\min}(J)>8.50,\qquad \|J^{-1}K\|<1.36158 .                    \tag{7}
$$
Specifically, for dyadic approximants $K_0,M_0$ to $K,P_{120}U_\Phi E_0$, put $J_0=K_0M_0$. With the previous $r_X$, $e=1.02r_X+7330(2\,10^{-13})$ bounds $\|J_0-J\|$. The exact Gram test proves $\sigma_{\min}(J_0)>8.50+e$. A dyadic solution trial $D$ satisfies $\|D\|<1.36157$ and $(\|K_0-J_0D\|_F+r_X+e\|D\|)/8.50<.00001$. This proves (7) including the complete matrix alias and solve errors. Since $bC_L=K U_{\mathcal H}(I+T)E$, translation, (2) and the full multiplier yield
$$
 \|J^{-1}(b C_L-J)\|<1.36158[e_{96}+\sqrt{1.017}(1.335/4)]<.459 .
$$
The Neumann series and the actual upper $b<.73524954$ give the stated inverse bound. The additional 313-byte receipt has SHA256 7c57668f2d7bd64b1c3291cc54d4913cc910b75d4c28a48de103985261fe46bb. Thus the change on the actual physical inputs is triangular and onto:
$$
 (d,s')\longmapsto(c,s)=(C_Ld,\;s'+S_Ld),                              \tag{8}
$$
where $S_L$ applies the actual positive diagonal inverse to the stable part of (1), including zero beyond 128. Its finite, smooth physical stable inputs have the original R200 qualification. The independent variable $s'$ is the same original whole stable space. Equivalently one can first superpose the two physical solutions, and use the original constrained WGB graph coordinate **only on $s'$**. The genuine graph's faithful stable change with all other original ports unaltered is [RNS.1–4](../results/R133-supplement-actual-root-faithfulness-and-complete-incoming-parameter-Schur-reduction.md). The extra finite input is applied once by (8), without identifying an input constraint with an output projection.

Write $X_L$ for the complete genuine normalized physical response of (1), and $X_L^{\rm paid}$ for the R200 trial plus the R231/R235 supported return. The R229 high block uses the additional left $\mathcal B$ in ASQ10.6; keep it on all columns and right-hand sides. On the two paid terms the cancellation $\mathcal BV=bU_{\mathcal H}^{-1}$ gives
$$
 \|\mathcal B(X_L^{\rm paid}-E)\|
 <[.004079008+.73524954(.217939545)]/\sqrt{.983}<.165735.
$$
Here $.004079008$ is the bracket in (6); $.217939545$ is the preceding same-input raw correction before $V$. Since $P=P_{\ge97}$ and $\|P\mathcal BE\|\le\|Q_{>90}TE\|<.006214$, in the actual R229 row the entire paid finite-to-high column costs $\|P\mathcal B X_L^{\rm paid}\|<.171950$. Additional true source costs on $L$ enter here through $bU_{\mathcal H}^{-1}$ in raw units. The reverse high-to-finite leg remains an independent operator.

For explicit assembly use the unextended ASQ4.1 input constraint and the [ASQ10.6 row operation](../results/R149-supplement-practical-high-cut-with-paid-coordinate-errors.md). Let $A$ denote the whole transformed operator on the original constrained coordinate of $s'$, with its reference extension; $w'=Et+p$, $p=Pw'$. Keep the original constraint $\Theta(Et+p)=s_0$ ($s_0=0$ for the homogeneous high graph). Denote by $G$ the complete other regular columns in the same transformed waist, including $\mathcal B g_{\rm met}$ on its original metric parameter when it is retained. For $z=(t,d,\xi)$ put $T_0 z=AEt+\mathcal B X_L d+G\xi$. The waist right side is $b_0=\mathcal B f+Us_0$ in ASQ10's convention. In the other original rows write $J_0z+J_p p=h$; these row actions are evaluated on the complete state represented by (8). The high block is precisely $H=PAP|_{PY}$. [R229](../results/R229-raw-physical-supplier-and-normalized-high-action-gates.md) bounds its coordinate error by $.441$. A complete normalized physical upper $b_H<.559$ would give $\|H^{-1}\|\le1/(.559-b_H)$. No such full physical upper follows from (1). If admitted, the exact remaining block system is
$$
\begin{aligned}
 p&=H^{-1}P(b_0-T_0 z),\\
 E^*(T_0-AP H^{-1}P T_0)z&=E^*(b_0-AP H^{-1}P b_0),\\
 \Theta E t-\Theta P H^{-1}P T_0 z&=s_0-\Theta P H^{-1}P b_0,\\
 (J_0-J_p H^{-1}P T_0)z&=h-J_p H^{-1}P b_0.                         \tag{9}
\end{aligned}
$$
The direct finite physical column in (9) uses the just certified complete paid $P\mathcal B X_L^{\rm paid}$, and still needs $P\mathcal B(X_L-X_L^{\rm paid})$. The reverse operators $E^*AP,\Theta P,J_p$ apply to the very same reconstructed $p$; $\|\Theta P\|<3.04$ and $\|(\Theta E)^{-1}\|<2.694$ are the actual ASQ22/18 receipts. A finite determinant requires the entire signed matrix after this elimination. Any independently unknown infinite radial or phase port remains in (9) until its own bounded equation is solved.

In the border $J_0,J_p$, read the original two characteristic means $\Pi[n_g(u\pm qv)/\sqrt{2q}]$ on each *same reconstructed* state. Reflection gives their precise parity relation on a homogeneous reflected physical state, but their affine datums and matching equations retain the original compatibility test. The trial mean estimate in the table does not extend to the other sources or ports for free. Retain the original fourth Robin and independent scalar outer data, true root conditions, jumps, full weighted nonmean raw phase, and world/frame and cap curvature matching. The already paid homogeneous R179 far-height return is included once in $X_L^{\rm paid}$. For the separate design parameter, the actual strict particular and height pivot in [HP.1,4–5](../results/R147-supplement-actual-height-pivot-and-complete-phase-mean-transfer.md) give $-.02547<c_H<-.02513$, $|c_H^{-1}|<40$. One can keep this complete bordered column in (9), then change to $u=z_0+\kappa Z_\nu$ and eliminate the mean-height equation by $\kappa=c_H^{-1}(\eta-\mathcal H z_0)$. The other regular rows become $\mathcal A_\circ-r_\circ c_H^{-1}\mathcal H$ and the scalar phase becomes $\ell-(c_P/c_H)\mathcal H$. The actual defect $r_\circ$, independent exterior world ports, both characteristic mean rows and full raw nonmean phase evaluated at that $u$ remain as in HP. This substitution does not set the metric Schur pivot of the remaining finite equations by the strict particular's phase entry. Thus (9) gives the necessary order and remaining tests, while the unconditional numerical additions concern the same physical lift and input chart above.
