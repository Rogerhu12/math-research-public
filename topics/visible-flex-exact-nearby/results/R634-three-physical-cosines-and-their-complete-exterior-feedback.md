# Three physical cosine directions with both complete exterior histories

The raw physical input and output at each turning circle use the three normalized cosines of material orders $2,3,4$ in $X=3\theta$. The southern and northern bases are orthonormal on their respective circles. The negative material interval, both positive wings, both regular polar disks, the retained exterior optical inverse, and the two exterior returns are included. The three-direction Schur inverse has norm below $2.311$. The weak inverse of the enlarged solved block is below $77.44$ in both directions. In the original fourth-order shifted norm its forward and reverse bounds are $465$ and $627$, respectively. Combining all three rather than the previous two leaves $37380$ physical finite coordinates, including the original three scalar parameters. The inverse on this remaining finite coordinate space is still required for the whole unrestricted linear problem.

## One physical pressure throughout each half

Write the true incident pressure as $P+d$, where $P$ is the literal physical comparison with 129 cosine coefficients and $d=\Lambda_e e_j-P$ includes the full positive wing and pole. Use the original 3933 cells, the fixed signed actions and the saved residuals $F_{0i},F_{1i}$, which are already integrated on each cell. In the signed pairing at a point on the relevant half, $m_i$ prices the comparison of the symplectic density with the mixed energy pairing, and $z_i$ bounds $z(t)=\sqrt{\kappa(t)}$. The four transformed Cauchy states used in the preceding two-row comparison give the two estimates $m_i z(t) F_{1i} E_0(t)$ and $m_i z(t) F_{0i} E_1(t)$. Either is an estimate of the same scalar action. The cell estimates used below are taken before summation.

Partition all incident pressure frequencies into the original groups $[l,u]$. For a unit $L^2$ packet in one such group put
$$
 A=\sqrt{19.7},\quad D=\sqrt{4.7},\quad
 b_0(\ell)=\begin{cases}1+21\ell&l=0,\\ \sqrt{52}/(3l)&l>0,\end{cases}
 \qquad d_1=D(69000+3u\,19.7)+2A .
$$
At a listed switch $\ell$, write $k_\ell>0$ for the certified lower bound on $\kappa$. The original complete homogeneous E0 and E1 propagators on this half have norms $g_0,g_1$, including their stated transfer margins. For the propagated unit-pressure datum they give
$$
 W_{0\ell}=g_0(\ell A+b_0(\ell)/\sqrt{k_\ell}),\qquad
 W_{1\ell}=g_1(\ell d_1+A/\sqrt{k_\ell}) .
$$
For the strong alternative only switches $\ell<.000299$ are used. Beyond the switch the old comparison applies directly. Before the switch retain the same translated pressure lift and its accumulated forcing through the current latitude. Its weighted direct contributions satisfy $zE_0\le b_0(t)\le b_0(\ell)$ and $zE_1\le A$. Its accrued inhomogeneous contributions are at most $g_0 t A$ and $g_1 t d_1$ in the unscaled energies. Thus, at **any** point of cell $i$,
$$
 z(t) E_r(t)\le J_{ri}:=\min_\ell \max(z_i,\sqrt{k_\ell})W_{r\ell}.
$$
This argument never divides by a zero curvature at the launch. The actual propagated lift is restored when the switch is passed. At the middle the complete bound is $W_r=\min_\ell W_{r\ell}$.

For each frequency group retain the integrated cap/volume cost
$$
 I_{l,u}=\sum_i m_i\min\{J_{0i} F_{1i},J_{1i} F_{0i}\},
$$
where the $F$'s are the other wave's true residual costs on this side. For the midpoint crossing with the opposite half's nearby volume use
$$
 I^{m}_{l,u}=.3951\min\{W_0\,g_{1,o}F_{1,o},W_1\,g_{0,o}F_{0,o}\}.
$$
Both formulas give operator norms on the group. In particular one can choose the smaller upper bound at each cell even though the unknown pressure on the group is the same throughout. Sum the costs for a fixed group before applying the dual norm of that one pressure.

For completeness the old form-plus-mass bound reads
$$
 |d(f)|\le r\sqrt{\mathcal K[f]}+b\|f\|_2 .
$$
The actual side bounds $r,b$ are unchanged, including all named comparison errors. On the first five coordinates the original symmetric form comparison has diagonal cap bounds $K_i$; on the rest the physical cap tent gives $T_i$ using the upper angular index of each group. Splitting the two parts with $\tau>0$ and the two terms with $\eta>0$ gives the group supports
$$
 B_i^2=(1+\eta)r^2
   \begin{cases}(1+\tau)K_i&i<5,\$1+1/\tau)T_i&i\ge5\end{cases}
       +(1+1/\eta)b^2.
$$
Hence the simultaneous cost in either formula is $(\sum_i B_i^2 I_i^2)^{1/2}$. Alternatively the first five measured coefficient intervals can be contracted directly and the high-only quadratic form uses $T_i$ without the splitting factor. Take the minimum of the two proven bounds. The tail beyond $2^{23}-1$ is separately bounded by the original true incident pressure tail $10^{-15}$ per normalized input and the last band's weak switch bound, which continues to bound every higher group. The global $z_{\max}$ bounds the switch and cell curvatures for this tail.

Only the far-volume/near-cap terms and the middle-volume/cap terms are replaced. All body coefficients, both far/near volume terms, both linear pressure insertions, the true pressure/pressure term, the signed middle and the complete arithmetic margins from the preceding correlated calculation are retained. No second application of the cap coercivity is being counted as a reduction. Each nonnegative group formula uses fewer than 4000 summands. Products, square roots, minima and sums of the nonnegative binary64 inputs are rounded up at the positive scales in the code by $1+10^{-6}$, well above the sum of the rounding errors at these operation counts. The rectangular cap/volume subtraction reserves $5\cdot10^{-5}$ of its gain and $10^{-12}$ absolute error per entry.

In northern-row/southern-column order the resulting reductions of the previous enclosing radii are greater than
$$
\begin{pmatrix}.18602&.25876&.46891\\
.22832&.31742&.57121\\
.26754&.37073&.66210\end{pmatrix}.
$$
The original physical $3\times3$ action $B$, prior to exterior elimination, therefore lies in the following real box, with each endpoint independently rounded outward.
$$
 \begin{pmatrix}
 [3.4469,4.7311]&[2.8956,4.1924]&[1.9698,3.4822]\\
 [4.7112,6.1408]&[-4.0777,-2.6123]&[-5.5529,-3.8171]\\
 [.5384,2.1936]&[-4.0264,-2.2896]&[-.5121,1.5401]
 \end{pmatrix}.
$$

## The finite action and the full return

At each of its 512 rational corners $V$ the determinant belongs to $(-282,-38.34)$. At the **same** corner one obtains the strict squared Frobenius estimate $\|\mathrm{adj}\,V\|_F^2/(\det V)^2<1.22^2$. If $\lambda_V$ are the multilinear barycentric weights of $B$, then
$$
 B^{-1}=\sum_V \lambda_V \frac{\det V}{\det B} V^{-1}.
$$
Indeed every adjugate entry and the determinant are separately affine in all nine coordinates. These weights are nonnegative and sum to one. Taking the norm gives a bound on the bare inverse throughout the entire box. The program uses the exact maximum of the squared corner ratios in the final perturbation check.

Let $S_j,N_i$ be the bounds for the complete physical arms beginning at optical order 24576, and $s_h,n_h$ the corresponding tails from 64000. The actual three southern values are bounded by $(1.74524,1.70730,1.72081)$, and the northern ones by $(85.65185,87.15860,88.36411)$. Each southern or northern high tail is below $2.06\cdot10^{-24}$ or $7.49\cdot10^{-23}$, respectively. These are the same actual cap incidences on which the middle measurement and the strong-wave calculation were performed. The complete exterior correction entry therefore costs at most
$$
 F_{ij}=.000858 N_i S_j+29(N_i s_h+n_h S_j+n_h s_h).
$$
Their joint Frobenius norm is below $.387$. The exact vertex bound $b$ obeys $b(1+2.311\cdot .387)<2.311$; the full three-row Schur inverse is below $2.311$ even for complex exterior feedback.

Finally set $t=50/\sqrt3$, $r=(27501/24577)^{1/6}e^{-.00141(27500-24576)}<.016505$. The same trace estimate $C(1+J)^{1/6} e^{-.00141J}$ at the two cutoffs gives the ratio $r$. The arm-action bounds on each side are
$$
 \sqrt{50/3}\,\|H_0\|_2\sqrt{1/680+r^2/20}+t\|H_1\|_2,
$$
giving $s<.470$ and $n<23.719$. Here the three-vector $H_0$ uses all three low arms and $H_1$ all their high tails. The first factor on each side follows from $\||\Delta|^{1/2}P_5 T f\|^2\le50\|f\|^2/3$ and its transpose. The enlarged weak comparison is the two-block matrix with rows $(a,an)$, $(as,t+asn)$, using $a=2.311$, or its transpose. Its Frobenius norm is below $77.44$. For the shifted fourth-order inverse use the preceding full estimate $7.727839\|x\|+(67.710/\sqrt3)(\|(w-I)f\|+\|(w-I)C\|\|\alpha\|)$, $w=\max(1,j/2^{77})^4$. The three actual exponentially decaying columns together give $\|(w-I)C\|<10^{-199}$ on either side. Inserting the two rows gives forward and reverse bounds below $465$ and $627$. The mean, the original three material parameters and the rest of the unsolved finite coordinates retain their original definitions.

To reproduce the numerical bounds, unpack the correlated physical action archive from run 48549509251, artifact 16407712856, SHA-256 9573b5b5218cd36809f169a1a04325aab2ebf6c1554631bd86a3b062356ec7be. Run r634_three_physical_cap_directions.py with the extracted directory as its sole argument, alongside r634_critical_cap_residuals.py. The script fixes the three numerical member hashes it consumes. The measured middle and the two complete reaction arms are derived from the same archive's physical-middle.json and the existing measured-end calculation.


[Two original normalized exterior returns](R634-both-physical-directions-on-the-smaller-twelve-group-complement.md) · [Complete physical arms on the same three waves](../notes/2026-12-10-e68bc6c3-R634-the-ten-complete-physical-pressure-waves.md) · [Fourth-order exterior](../notes/2026-12-10-e68bc6c3-R634-four-derivatives-on-the-twelve-physical-groups.md) · [Directed cost evaluation](../notes/r508_physical_material_integral/r634_three_physical_cap_directions.py).

The normalized physical rows lie within the unrestricted original low material coordinates through 16383. Complete all three to orthonormal bases there, keeping all control inputs and observation outputs. Eliminate them simultaneously with the exterior, starting from the 37383-coordinate stage, not from the already reduced pair. This gives exactly 37380 remaining dimensions, with both rectangular reconstruction factors.
