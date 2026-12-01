# R330. Signed low read through both genuine densities and the eliminated coordinate and free-endpoint action

Use the selected R281 changed chart and both real Fourier signs. Put $P=P_{97},\ P_L=1-P,\ R=P_L\mathcal B^{-1}$ on the original nonmean waist, $M=P\mathcal B X_L A_L^{-1}$ as in R325. On independent ordinary high input the R326 changed coordinate plus direct physical free endpoint is $P+K$, after the prescribed finite row operation. On the entire unbordered high space,
$$
 \|R(P+K)\|<.671807433,\qquad
 \|PK-MR(P+K)\|<.715430346 .
$$
The proof observes the true first 96 output rows after both physical density factors. If the first $d$ entire original axes in R293's order are kept in the finite system and $C_d=P-F_d$ is their orthogonal complement, the following bounds apply to the indicated operators with right input $C_d$. The middle column includes the ideal input leakage $RP$.

| $d$ | $\|PK C_d\|$ | $\|R(P+K)C_d\|$ | $\|[PK-MR(P+K)]C_d\|$ |
|---:|---:|---:|---:|
|0|.430681820|.671807433|.715430346|
|1,2|.344225438|.452127214|.533730361|
|3|.317223629|.383517321|.476917363|
|4|.305940222|.354846896|.453160297|
|5|.301428298|.343382380|.443657071|
|6,7|.280058355|.289082703|.398612664|
|17|.280058355|.288666631|.398406417|

The first seven labels are $401,692,150,190,110,99,1314$. The rest are $230,361,441,321,983,652,1023,732,1645,1936$. These real ordinary axes precede $G_\Gamma,A,C^{-1},P,T_{97}^{-1}$ and the terminal scalar in their original right normalization. The full negative and coupled positive contributions outside the indicated endpoint still occur in the same equation.

## Observe the signed low commutator after the true outer density

Let $H=[\Gamma,R_d]G_\Gamma P,\ C=(U_{p^{-1}})_s,\ R_d=(U_p)_s$, using the same-sign compressions of the original densities. On one sign put $K_{jk}=\langle\exp(4i[kp(y)-jy])\rangle$, $g_k=1/(4k|q_k^\Gamma|)$, $q_k^\Gamma$ as in R279. By substitution in $U_{p^{-1}}$ its coefficient on output $\ell$, input $j$ is $\overline{K_{j\ell}}$; integration by parts in $U_p$ gives $jK_{jk}/k$. The actual two-factor product on one sign, up to an input unit scalar, has entries
$$
 (CH)_{\ell k}=\sum_{j\ge1}\overline{K_{j\ell}}\,4j(\gamma_j-\gamma_k) g_k K_{jk}.
$$
The real extension uses $\gamma_{97}$ for $1\le j<97$; both occurrences are the same actual scalar when $j=k$ or $j\le97=k$. The output $Q_a$ is contractive and preserves moduli under the reflection, $Z$ is a sign unit, and the factor $1+\nu I$ has modulus $(1+\nu^2/(4\ell)^2)^{1/2}$. The negative sign block is the conjugate, with orthogonal source and output. Estimate the matrix **after summing** the signed intermediate products, before taking the norm.

Take $r=96,\ J=144,\ K_0=224,\ T_0=2048$. Write hats for the original full IL compound $\widehat p=K_{48}\circ A_-$. Its second degree-64 terminal array includes its rational mean; its 48 postcomposition sine and cosine pairs enter at the original angle. The real independent terminal rotation is as in IL. R252 gives $\|\widehat p'-1\|_{1/10}<.05$, IL gives $\|p-\widehat p\|_{1/256}<E=2.211\,10^{-7}$ and the auxiliary slope error $<.026$ at $1/256$ from R285. For $1\le k\le K_0,\ j\le J$ evaluate the demodulated DFT of $\exp(4ik[\widehat p-y])$ at all 512 points. In position $j-k$ the total alias has absolute value at most
$$
 2\exp\{-0.4[512-\max(k-1,|J-k|)-.05 k]\}/(1-e^{-.4(512)}).
$$
An interval disk enclosed by a Cartesian square accounts for this in both complex factors. Multiplication of the two 192-bit complex interval matrices covers every entry of the finite product simultaneously. Apply the row weight above using $37$ for $|\nu|$. Each column uses a positive upper for $g_k$; the true multiplier differs from this column factor by a common contraction and a unit phase. For the 17 exceptional labels take the R279 signed divisor, for the other labels up to 2240 use $1/32$. The entire finite Hilbert–Schmidt upper is $<.004028179$, or $<.003950164$ after retaining all 17 axes separately.

Here are the costs outside that product. For a low trigonometric polynomial, integrating its derivative along the real interpolation between $p,\widehat p$ has $L^2$ cost at most $sE$, $s=1.013$, times the derivative norm, since the interpolated derivative exceeds .9749. Apply this to the adjoint of the low weighted outer density, for which the derivative multiplier has norm at most $\sqrt{(4r)^2+37^2}$. The omitted outer intermediate rows $j>J$ of the auxiliary density cost at most
$$
 \sqrt{1+(37/4)^2}
 \left[\frac{r\, e^{-.8(J+1-1.05r)}}{1-e^{-.8}}\right]^{1/2}.
$$
This follows from $|\widehat K_{j\ell}|\le e^{-.4(j-1.05\ell)}$. Multiply the sum of both outer bounds by $\|H\|<.148661998$ (R285); their total is $<.000013229$.

For the inner rows $j\le J$, set $a=1-.026-256E$. The coefficient error through $K_0$ is bounded by $\min(4kE,4kE \exp[-(ak-j)/64])$. Indeed the true and trial exponential difference is integrated in the complex phase, and on the upper contour $\operatorname{Im}p_t\ge(1-.026)/256-E$; on the real axis the difference costs $4kE$. For $K_0<k\le T_0$ add $e^{-.4(.95k-j)}$ for the entire auxiliary term. For $k>T_0$, use the true $e^{-(ak-j)/64}$ directly, both signs, $g_k<1.275676,\ |\gamma_j-\gamma_k|<2(.032955845)$. Thus if $b_{jk}$ denotes this coefficient upper times $|\gamma_j-\gamma_k|g_k$, the contribution after the outer density is bounded by
$$
 s\bigg[\sum_{j=1}^J\sum_{k\ge97}\big((4j)^2+37^2\big)b_{jk}^2\bigg]^{1/2}.
$$
The second weight follows from the physical primitive identity: the auxiliary density on the full output and on its primitive has norm at most $s$. The primitive of its push is composition of the input primitive followed by subtraction of its mean. The norm of $(1+\nu I)z$ squares to $\|z\|^2+\nu^2\|Iz\|^2$ for each nonmean $z$. Above $T_0$ both squared sums are geometric with ratio $e^{-a/32}$. This gives $<.001348610$, respectively $<.001074232$ off the 17 axes. The complete genuine low commutator costs $<.005390017$ unrestricted or $<.005037623$ on $C_{17}$. None of these small low bounds is applied to the high read.

## Sharper observations on the same other coordinate and endpoint terms

Use $g=1.275676,\ a_0=.839,\ v=1.08,\ c=1.335,\ N=37,\ f=.153033,\ f'=.781686,\ \gamma=.032955845,\ n_\gamma=12.786868$. Put $s=1.013,c_i^*=1.11,\ r_v=1.419063,r_1=1.419623$, $h_P=\sqrt{1+(N/388)^2}$. For each $d$ receive $g_2(d)=\|I^2G_\Gamma C_d\|$ and $r_2(d)\ge\|I^2Y C_d\|$ from the corresponding entire R293 original upper endpoints, $Y=T_{97}^{-1}PC^{-1}AG_\Gamma P$. Its calculation also bounds the twice primitive of $v_0=PC^{-1}AG_\Gamma P$ before the gauge by the same $r_2(d)$ (R281/R293). Set $t=n_\gamma r_2(d)$. No projection at an intermediate natural coordinate is introduced by $C_d$.

* Coordinate part. For the whole output use the R326 full formula with its original $u=\|I\mathcal T_\alpha I G_\Gamma P\|$ upper, and the improved derivative upper
$$
 d_\alpha=g_2(d)\min_m[(90/(4m))^2+(t_1(m)/4)^2]^{1/2}
                 +.023g/(16\sqrt{96}).
$$
Here $t_1(m)$ is the original DWT sum on $98-m{:}2048$ in R326, and $m=24,32,36,40,44,48,54,60,64$. Each split separately covers all outputs and the full $>2048$ tail. For the high read the same R252 same-sign identity and mandatory projection directly before $D=S-C$ give the sum of
$$
 c(.004491731),\quad .00024g,\quad (v/192+.008/4)a_0g,\quad Nv g_2(d),\quad
 (N/388)(90g_2(d)+.023g/(4\sqrt{96})),\quad .017710r_v .
$$
These use the global R281 changed-chart primitive and ratio directly; one may also use the original full high upper .068523045.

* Free first remainder. R326's actual eight-degree, two-sign, two-wave and infinite-endpoint coefficient multiplies $r_2(d)$ directly in its full proof. Its high analogue is the actual R281 factor $\sqrt{1+\gamma^2}[(47.675133+166.360423)/\sqrt{.96521}+.000000004255]/1.025$. This uses the already canceled terminal phase at the free endpoint.

* Unsheared actual ranks. Keep the first R281 cutoff price .012930175, including the physical constant in $(1-P)M_FIY$. In the second term $A_F=P M_F I P$. On each $j,k$ inside both high projections, $|k|/|j|\le1+|k-j|/97$. Weighted convolution therefore gives $\|I A_FY C_d\|\le(f+f'/388)r_2(d)$ using the actual full first derivative of $F$. The physical density's primitive costs $s$ on this input. Integration by parts gives $|d(Y)|\le.162r_2(d)$ and $|\Pi(C_+ IY)|\le c'r_2(d)$, where $c'=.781686+.162(N+v)+1.0251^2(2.374)/\sqrt{.9749}$. Both identities use the actual periodic primitive. Thus all these nonmean terms cost at most
$$
 .012930175+(N+v)s(f+f'/388)r_2(d)+v(.162)r_2(d)+h_0c'r_2(d),\qquad h_0=1/.984466-1.
$$
The sheared ranks keep the R326 formula with the actual $t$ for $\|IZ\Gamma Y C_d\|$. The separate two signed characteristic means remain equations.

* Smooth leading shear and true density commutator. Keep R281's exact five-term collection and its single $J_f\Theta_\Gamma$ row operation. With $D_0=.022765,\ D_1$ the R326 full primitive upper for $IDP$, set $C_e=c_i^*(.08)s(.431)c_i^*$. The $A-1$ branch inside the outer density has ordinary upper $b=\min(\gamma c_i^*a_0g,n_\gamma c_i^*u)$ and primitive upper $\gamma c_i^*u$, since $\Gamma$ commutes with the physical primitive and $\sup n|\gamma|<n_\gamma$. The sum of the smooth terms, including both full $C^{-1}-R_d$ insertions, has whole upper
$$
 s h_P\gamma f r_1+(D_0+ND_1)t+s(b+N\gamma c_i^*u)+2s(1+N/4)\gamma C_e g .
$$
For its high upper use $h_P[s\gamma f r_1+D_0t+s b+2s\gamma C_e g]$. The first full bound uses the genuine high input $A_FY$ before the density with its ordinary and primitive estimates in quadrature. For the remaining true-density commutator use high $s h_P(.148661998)$, low as proved above, and full .179241478 from R326. The checker receives that last unrounded interval. The low characteristic observation and high projection act on one and the same state throughout.

## Eliminate the certified physical low head and keep each original finite equation

For each summand and a unit input let $x=\|PK_i u\|,\ y=\|P_L K_i u\|$. Its individual high, low and whole uppers $H_i,L_i,T_i$ give $x\le H_i,\ y\le L_i,\ x^2+y^2\le T_i^2$. R315 supplies $h=1.180704,\ e=hc/388$, namely $\|Rz\|\le e\|Pz\|+h\|P_Lz\|$, and R325 gives $m=.495698957$ for this actual $M$. For the reverse row maximize $e x+h y$; for the eliminated row maximize $(1+me)x+mh y$. With positive coefficients $A,D$ the disk alone costs $T_i\sqrt{A^2+D^2}$; if $H_i<AT_i/\sqrt{A^2+D^2}$, it also costs at most $A H_i+D\sqrt{T_i^2-H_i^2}$. The exchanged bound holds with $L_i,D$ first. Intersect these and $AH_i+DL_i$. Add the original leading $RP$ upper $e$, respectively $me$, once. This proves the table. All statements concern actual norms; the separately observed high and low components may be correlated.

In the genuine recovered graph write $w=Et+F_d p_f+C_d p_\infty$. Keep the original 96 equations $\Theta_\Gamma Et+\Theta_\Gamma F_dp_f+\Theta_\Gamma C_dp_\infty=s_0$ and every actual independent-column contribution in that equation. Subtracting $J_f(\Theta_\Gamma w-s_0)$ on the full waist accounts for its finite-range correction on **all** columns and the datum. Equivalently introduce $\lambda=\Theta_\Gamma(C_dp_\infty)$, retain its defining equation and put it in the same finite constraint; substitution gives exactly the original row operation. The other waist terms on those same columns persist.

As in R326 the actual low substitution is $d_L=A_L^{-1}R[f-Aw-G\xi]$. For each retained original axis enter $(P-MR)AF_d$ in the waist and recover the matching $F_d(P-MR)AC_d$ and $C_d(P-MR)AF_d$ outputs from their original rows. Any original independent row $J_dd_L+J_ww+J_\xi\xi=g$ keeps $J_w-J_dA_L^{-1}RA$, in both $F_d$ and $C_d$ directions. In particular all root/positive and negative responses, independent means, height, phase, true stable and exterior coordinates keep their original right charts. For $d=0$ the named independent-high action alone has a Neumann inverse bounded by $1/(1-.715430346)$; the actual full high row still includes $(P-MR)A_{\rm further}P$. For $d>0$ both finite feedbacks and the finite diagonal must also be received to close the original equation.

## Reproduction

With NOTES the original topic notes directory, WORK its complete waist-input and PHYS its physical-input, use Python 3.12, python-flint 0.9 and the same selected R271/R293 inputs:
```bash
python -B "$NOTES/astra-fa7bea82-waist-signed-low-density-shear.py" "$PHYS/R271.log" "$NOTES" "$WORK" > "$WORK/signed-low-density-shear.json"
python -B "$NOTES/astra-fa7bea82-waist-same-output-reverse-reception.py" --work "$WORK" --physical "$PHYS" > "$WORK/same-output-reverse-reception.json"
```

The first complete 626-byte receipt has SHA256 df6b3de58eac902ca177864ef947c8eef4f679165098c4692fec0c11e9834c8f. The second complete 6958-byte receipt has SHA256 e940d382e685a0b83faf51ac7bfe7606069d801a56cd99d3c95b2abca293fb7a. The checker locks R326's two whole original receipts and the exact previous R293 whole scalar suppliers. Only the new signed product, its two complete true/auxiliary tails and the new paired low/high observations were computed.
