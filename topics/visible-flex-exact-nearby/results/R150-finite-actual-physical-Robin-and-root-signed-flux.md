# R150 finite. The actual physical Robin and incoming-root flux in raw signed energy

This result pays the two boundary terms of the [signed positive energy](../notes/2026-11-29-R150-finite-unbounded-positive-signed-energy-contract.md) for the actual full degree96-family linearization. Both endpoint bounds below are unconditional throughout $|\delta|\le10^{-8}$ on the fixed original background family. A quantitative whole-body response also uses its own bulk lower. The same proof applies to every cutoff $n\ge97$, including the original $n=97$.

Use the original normalized sine/cosine raw coordinates $(u_j,v_j)$ on $j\ge n$, $M=4j$, and any of the continuous forms $Q=\left(\begin{smallmatrix}0&1\\1&b\end{smallmatrix}\right)$ with $b(a)=0$, $0\le b\le1/8$. The Hilbert angular multiplier in the original Robin row sends $\sin(M\phi)$ to $\cos(M\phi)$. Its actual nonmean residual is consequently $-u-p_*v$. The nonmean even chart coordinate at the exterior is $y=P_{\ne0}h_2$. Its lower-frequency part, including all $1\le j<n$, is denoted $v_{<n}(R)$. The independent even mean has its original separate equation.

## The regular exterior has a strictly negative raw homogeneous flux

The actual full physical chart, inverse and Hilbert row are those of [R133 full-parameter exterior](R133-supplement-actual-full-real-delta-outer-and-positive-high.md), run 43615531666/1. On the entire nonmean space in ordinary angular $L^2$, the true homogeneous row obeys
$$
 -u-p_*v=\mathcal E v,\qquad \|\mathcal E\|_{L^2\to L^2}<.000002522949 .
\tag{1}
$$
To verify the stated operator norm in these units, use [S.28--S.32](R133-supplement-final-regular-Hs-and-Riccati-outer-graph.md), including the genuine even chart onto result and the physical mean contribution. In the [full-parameter source](../scripts/fourfold_codazzi_full_delta_regular_Hs_outer.py), the complete $L^2$ DN gate gives $T_0<5.898255\,10^{-6}\le T_{1/6}=1.11\,10^{-5}$ using its saved rational bounds. The source's \texttt{row_defect(T)} is the sum of the nonnegative (S.30) and (S.31) bounds multiplied by the common chart inverse upper $.03$. It is increasing in $T$. Its other coefficients, including \texttt{comp}, \texttt{Kh}, and the full multiplier bounds, apply simultaneously at orders $0\le s\le1$. Thus the same $s=0$ proof is bounded by the already executed value at $T_{1/6}$, which is strictly below the right side of (1). This is a comparison of the actual row formula with its checked $L^2$ input, not an inference from an $H^{1/6}$ operator norm by embedding.

For the affine row $\mathcal E v+\rho$ retain the three separate physical inputs $F_B=\|\delta f_B\|_{\dot H^{2,1/6}}$, the true nonmean Robin residual $r_B$, and the independent mean residual $r_C$. In (S.36)--(S.37) the raw affine upper precedes the common factor $3/(1-\mathrm{feedback})>3$. The actual full-parameter implementation uses these same ordered factors. Divide the three actual final **upper bounds** by $3$ and relax outwards. After projection onto $j\ge n$, all complementary column and affine terms in the raw exterior residual have norm at most
$$
 D_R=.000002522949\,\|v_{<n}(R)\|
       +.00000944231\,F_B+7.000155\,\|r_B\|_{H^{1/6}}+8.448592\,|r_C|.
\tag{2}
$$
The affine estimate uses the original $H^{1/6}$ input units and the valid embedding for its output into $L^2$. The possibly nonbanded physical exterior map is fully retained. The true height and the independent mean have separate columns.

Put $Y_R=(u_{\ge n},v_{\ge n})(R)$. Since $p_*>.1428571428570$ in the actual execution, (1) gives
$$
 Y_R^*Q(R)Y_R
 \le -d\|v_{\ge n}(R)\|^2+2D_R\|v_{\ge n}(R)\|,\qquad
 d=2(.1428571428570)-1/8-2(.000002522949)>.16069.
\tag{3}
$$
In particular
$$
 Y_R^*Q(R)Y_R\le -.080345\,\|v_{\ge n}(R)\|^2+12.45\,D_R^2 .
\tag{4}
$$
For zero affine and complementary exterior data the stronger original coefficient $d$ applies.

## The incoming Airy port controls the true root flux

At the genuine root $a=r_*$ the original [global Riccati frame](R133-supplement-full-real-delta96-positive-root-collar.md) has $g_M(a)=M^{-1/3}$, $W_M=p_M+g_M<4$ and $p_M(a)<66M^{-1/3}$. Its first column is the decaying-forward branch; call its prescribed stable coordinate $s_j=Z_{s,j}(a)$, keeping its original normalization. The exact frame and reflection phase give
$$
  v_j=M^{-1/6}W_M^{-1/2}(s_j+Z_{u,j}),\qquad
  u_j=M^{-1/6}W_M^{-1/2}(-p_M s_j+g_M Z_{u,j})
      =g_Mv_j-M^{-1/6}W_M^{1/2}s_j.
$$
No term uses an inverse power of the independent mean. Since $b(a)=0$, completing the square at each $j$ gives
$$
 Y_a^*Q(a)Y_a
 \ge \sum_{j\ge n}M^{-1/3}|v_j(a)|^2
       -\sum_{j\ge n}\min(4,67M^{-1/3})|s_j|^2 .\tag{5}
$$
For a zero incoming stable port the exact left flux is $2\sum M^{-1/3}|v_j(a)|^2$. The nonzero port and every free outgoing coordinate appear in the displayed derivation.

## Complete integration with the physical data

For any complete signed form lower
$H\ge \operatorname{diag}(c_uM,\ c_v[1+M(r-a)])$ with $c_u,c_v>0$ on $[a,R]$, denote the integral of its displayed diagonal lower on $Y=P_{\ge n}x$ by $E_Y^2$. Put $\sigma_n=\min(4n c_u,c_v)$ and $f_{\rm eff}=P_{\ge n}f+P_{\ge n}A P_{<n}x$. The source from the complete complementary head includes its independent mean and low-frequency components. On each original smooth interval integrate the physical energy identity. With $J_\Phi=\sum_i[Y_i^{-*}Q_iY_i^- -Y_i^{+*}Q_iY_i^+]$ over **all actual jump sites**, summing the intervals and using (4)--(5) gives
$$
 \frac12E_Y^2+
 \|M^{-1/6}v_{\ge n}(a)\|^2+.080345\|v_{\ge n}(R)\|^2
 \ \le\ {2(9/8)^2\over\sigma_n}\|f_{\rm eff}\|^2
     +12.45D_R^2+\sum_{j\ge n}\min(4,67M^{-1/3})|s_j|^2+J_\Phi .\tag{6}
$$
Indeed $\|Q\|\le9/8$ and $\|Y\|\le E_Y/\sqrt{\sigma_n}$ give the body source term by Young's inequality. The jump term vanishes under actual continuity; for an independent jump $j_i=Y_i^+-Y_i^-$ its signed summand is $-2\operatorname{Re}(Y_i^{-*}Q_i j_i)-j_i^*Q_i j_i$. Every jump remains present with its physical coordinates. No differentiated $L^2$ source, unexplained zero end datum, or exchange of input and output frequency weights enters (6).

Both endpoint flux estimates are now paid for the true physical high graph, including the unweighted exterior operator and the original root stable column. The low complement and its complete forced evolution, the affine jumps and independent mean equation still have to be solved with their original physical ports. The root norm in (5)--(6) is the explicitly written $M^{-1/6}v$ trace; it does not supply the stronger pointwise negative-waist natural-frequency receiver.
