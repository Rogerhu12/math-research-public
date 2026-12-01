# R314. A 99-row physical lift of the complete normalized low target

Change the low-domain basis of the selected physical problem while retaining all 96 root-even coordinates, all 32 genuine R200 stable coordinates, and the two original high feedback legs. On the full R311 mask with its 321 modified cells, the new supported normalized head has error $<.740228$, inverse $<3.849530$, physical left-high norm $<.648184$ and each original characteristic mean $<.655005$. The latter two are $<2.495202$ and $<2.521458$ after right composition by this same inverse. The actual input coordinate $P_xL$ is independently invertible with inverse $<.140673$. These estimates include the original root, characteristic means, terminal, height and pilot supports of R311. The remaining radial inputs, reverse high response, high-to-high terms, side conditions and closed matching require their own equations.

## A prescribed map on all 96 inputs

Let $E$ be the 96 normalized low cosines at the true centre, $E_r$ the inclusion of the first $r$ raw coefficients, $W$ the actual R200 signed $192$-by-$128$ raw terminal primitive, and $W_r$ its first $r$ rows. Set $r=99$, $D_0=\operatorname{diag}(I_{96},9I_{32})$ and
$$
 T=D_0 W_r^*(W_rD_0W_r^*)^{-1}P_r,\quad
 Z=U_{\mathcal H}\mathcal B E,\quad z=P_{120}Z,\quad L=Tz/b .
$$
Here $P_r$ at the right of $T$ reads the first 99 of the 120 raw coordinates. The $385$ original state rows include the independent even mean $m_0$. The checker restores $W$ with rows $-p_{u_j}/(4j)$ for all $1\le j\le192$. In forming $T$ it starts from an approximate inverse of $W_rD_0W_r^*$, multiplies on the left by $D_0W_r^*$, and improves the resulting array $S$ twice by $S\gets S+S(I-W_r S)$ in exact rational arithmetic. Its verified Frobenius residual $q=\|I-W_r S\|_F<10^{-17}$ implies invertibility of $W_r D_0 W_r^*$, since $W_r S$ is invertible and $S$ has the indicated range factorization. The exact weighted right inverse is $S(W_rS)^{-1}$. For the checker’s fixed finite dyadic $T_0$, its full $128$-by-$120$ operator error is bounded by $\|S-T_0P_r^*\|_F+\|S\|_Fq/(1-q)<9\,10^{-16}$ after the zero extension.

Use R299’s true angular split $z=M u+v$, with $u=P_{96}\mathcal B E$, $\|v\|<.006395$ and $\|z\|<1.192$. In this formula $M$ is the dyadic $120$-by-$96$ density matrix of the R133 four-sine comparison chart $\Phi$, including both signs about the actual reflection centre. R299's remainder includes the difference from this matrix. Separately form $N$ from the $96$-by-$192$ real coefficient array of $P_{96}U_{\Phi}^{-1}P_{192}$. Its $(k,j)$ entry is the mean of $2\cos(4j\phi)\cos(4k\Phi(\phi))$ in the original variable. This inverse-density moment has no derivative weight. The two matrices use 2048 physical nodes and directed DFTs of the complete four-mode composed cosine, including the derivative in $M$. At strip width $.3$ the two alias rays cost at most $2(1+d)\exp(384 s-4(2048-192-96)(.3))<10^{-30}$ per entry, with the R242 strip sums $d,s$. The finite DFT and dyadic conversion cost $10^{-15}$ per entry. Each rectangular array error is less than $2\,10^{-13}$ in operator norm. The dyadic $M$ retains the R299 remainder, and the approximation of $N$ by its exact $\Phi$-moment target is paid below.

## The true Hardy compression on the same signed physical matrix

On the original centered real reflection space, the target coefficient $w$ is real, odd about the centre, and mean zero by DWT.1–3. In the positive Hardy block its Fourier coefficients are purely imaginary, with the negative block fixed by conjugacy. PO.12 gives the same-sign compression. In the normalized real cosine axes the first 96 rows of the true normalizer on the first 96 inputs thus have the form
$$
 u=I+C D,\qquad C=\sum_{l=1}^{95}a_l(J_l-J_l^*),\qquad D_{jj}=1/(4j),
$$
where $J_l$ shifts by $l$ inside these 96 coordinates and $|a_l|=|w_l|$. A choice of shift sign reverses all $a_l$. R303 gives $\|u\|<h=1.180704$. Every other harmonic of $\mathcal BE$ stays in $v$ after the actual density map, as in R299.

DWT gives $|w_l\sin(\pi l\rho)|\le |v_{i,l}|$; ASQ10.2 gives $\|v_i'\|_2<2.374$, $\|v_i'''\|_2<12044$, and R242 gives $\|w\|_\infty<1.335$. Applying the two-sign Parseval identity to these three estimates proves $\sum_{l=1}^{95}a_l^2/c_l^2\le1$ for
$$
 c_l^{-2}=2\left[.05/(1.335)^2+
 .70(4l\sin(\pi l\rho)/2.374)^2+
 .25((4l)^3\sin(\pi l\rho)/12044)^2\right].
$$
For a signed receiving matrix $F$, write $H=F^*F$, $V_l=(J_l-J_l^*)D$. Vector Cauchy–Schwarz on the same input $x$ gives $\|FC D x\|^2\le\sum_l c_l^2\|FV_lx\|^2$. For any $\epsilon>0$,
$$
 (Fu)^*(Fu)\preceq(1+\epsilon)H+
 (1+1/\epsilon)\sum_l c_l^2 V_l^*H V_l.                 \tag{1}
$$
The checker rounds each $c_l^2$ upward at $2^{-80}$ using the original exact quadratic irrational $\rho$. It evaluates the shifted signed matrices exactly, then checks the claimed spectral upper by original rational congruence and strict diagonal dominance. Numerical eigenvalues only propose $\epsilon$ and the enclosing scalar. Truncating $F$ has full error $h\|F-F_0\|_F$. In particular (1) estimates the genuine constrained coefficients collectively for each observation on all 96 prescribed inputs.

For the original input chart let $K=P_xT$, $J=K P_{120}U_\Phi E_0$. Include both the solve error of $T_0$ and the complete density error in $J$. The full signed Gram gives $\sigma_{\min}(J)>8.50$. The dyadic trial $R$ for $J^{-1}K$ pays the full residual $\|K_0-J_0R\|_F$ plus the two matrix errors, divided by $8.50$, yielding $\|J^{-1}K\|<1.144$. The same complete true transport and target as R242(8) then give
$$
 \|J^{-1}(bP_x L-J)\|\le\|J^{-1}K\|
  (e_{96}+\sqrt{1.017}\,1.335/4)<.386 .
$$
The receipt uses the actual unrounded upper for $\|J^{-1}K\|$, $.00011$ for $e_{96}$, and $1.009$ for $\sqrt{1.017}$. Multiplying the inverse bound by $b<.73524954$ proves $\|(P_xL)^{-1}\|<.140673$. The full change $(h,s')\mapsto (P_xLh,s'+s(Lh))$ is triangular and onto in the genuine domain, with $s(Lh)$ obtained by the original stable diagonal on labels 97 through 128. The free high prescription $s'$ is kept, with its original 96 constraints. Merely controlling the observed waist head would not establish this domain statement.

## The new nominal observation and the whole physical source

Put $A_0=WT-E_{120}$, where $E_{120}$ has 192 raw output rows, and $d=U_{\mathcal H}^{-1}(A_0z-Q_{>120}Z)$. For the nominal normalized output $X$, one has $\mathcal B(X-E)=d$. Bound the whole norm $\|A_0 z\|$ by the sum of the two matrix norms on $M u$ and $v$. Use $h$ and $.006395$ and include the solve error times $1.192\|W\|$. Receive $NA_0z$ by the same rule with the signed $N$. As in R266, differentiating the composition at a straight interpolation from $\Phi$ to $\mathcal H-\mathcal H(0)$ and changing variables gives the genuine low moment discrepancy $384(.000000246)/\sqrt{.983}+2\,10^{-13}$ times $\|A_0z\|$. Add the R242 whole target tail $.00386/\sqrt{.983}$ to each of the whole and low estimates. R315 now gives
$$
 \|P_{96}(X-E)\|\le h(\|P_{96}d\|+(1.335/388)\|d\|)<.004763,\quad
 \|Q\mathcal B X\|\le .006214+\|d\|<.025574 .
$$
Both means include the original $.681\|m_0L\|<6.45\,10^{-11}$. These bounds keep the true inverse density and complete uncompressed high output.

For the 76 original jobs start from the full R311 $2^{-80}$ unmodified and modified radial Grams. Stack the genuine maps $S=[I; I-P_4;Q_4^+]$, leaving the whole four physical companions and their true endpoints on the 321 modified cells. In each radial Gram take the original positive R311 weights $p$ and diagonal upper $\operatorname{diag}((G p)_j/p_j)$. Call the stacked weighted map $S_G$. The signed near-term in the weak dual is estimated on $S_G T_0 M u$ by (1), the remainder on $.006395 S_{G'}T_0$ by its exact norm using the R311 remainder weights. Include the full solve error $1.192\|S_G\|\delta_T$ with the maximum over both weight choices. The actual $\|S\|<1.415$ is verified. For a nonnegative tent or full negative weight row $c$, the direct bound on $Y$ is $[c^*|YY^*|c]^{1/2}$. Apply it separately to $hT_0M$ and $.006395T_0$, using the stacked $S$ on the physical tent and the identity on the negative rows. Preserve the complete negative mean adjustment and $2^{-112}$ aggregate weights of all 31 negative jobs. The R311 pre-priced signed lift is replaced throughout these computations.

| Complete normalized unit low input | Strict upper |
|---|---:|
| Original root-even / stable-coordinate norm | 10063.007 / 2870.560 |
| Joint Gram / ordinary Gram / tent | .014472242 / .014141780 / .000006692 |
| Positive weak source | .056122751 |
| Negative raw / each mean | .013290248 / .022470442 |
| Whole covered raw / each mean | .610966734 / .478198230 |

The two original input norms are below 13420 and 3370. Consequently the established R231, R235, R238, R255 and R256 source charges based on those two separate input caps apply on this new map. Put $r,m$ equal to the two whole received costs from the last row before presentation rounding. The earlier raw allowance is $c_0=.217939545+.000508817+.007917189+.002240256$. The nominal head error above plus $.876(c_0+r)$ gives $\rho<.740228$. The true high is at most the new nominal high plus $.73524954(c_0+r)/\sqrt{.983}$. Each mean is at most $.176806+m$ plus the new nominal mean. The previous mean allowance is used in full to cover its physical-source part. Right composition by this same finite head inverse costs $1/(1-\rho)$. No estimate from the previous R242 lift is transferred for the signed 76-job contribution.

The [directed checker](../notes/astra-fa7bea82-waist-rebalanced-physical-lift.py) takes `--repo REPO --work WORK`. It reads the complete R200 terminal, R133 exact original four sine coefficients, R283 four-direction parameter, and full R311 radial array and signed weights. The latter are the published gzip parameter beside the checker. The complete original R311 radial array has SHA256 b37b8202d0b8001704922feb20be627823797f02e1d8c01ec7a87dd570a64ff2. The 1497-byte signed receipt has SHA256 61d4255aed85008680ebbc9a9a0556a16804d2b4ee90ab87eb254183346765f7. Computation used 192-bit Arb, NumPy, Python 3.12 and single-thread Haswell BLAS. The numerical right-inverse proposals and chosen eigenvalue envelopes are verified against the true rational matrices.
