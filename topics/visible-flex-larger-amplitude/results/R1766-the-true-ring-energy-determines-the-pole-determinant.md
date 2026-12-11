# R1766. The true longitudinal ring integral also fixes the moving pole determinant

Use the actual two-ended [R1600 sphere](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) with its full, nonrotational initial metric. The negative fourth harmonic from [R1762](R1762-propagation-from-the-waist-through-the-curvature-transition.md) reached the change of type at every sampled stage on its finest grid. Here it is subjected to a whole-sphere solve with both true end maps and both poles. The integral imposed is the mean in the **original angular coordinate of the full longitudinal row**. R1609 used the arclength mean of the squared speed transverse to the ring. The two operations differ even when the entire angular speed is held exactly.

## Matching at the waist

Keep the notation and angular-speed primitive of [R1758](R1758-turning-interpolation-with-two-physical-end-conditions.md). With $y$ from 1 to $-1$ put
$$
 J=4d(1-y^2)\cos4q,\quad V=U+2cyC+JU,\quad
 T_0=U-2cyC-\frac{U^2-4c^2 C^2}{V}.
$$
The waist longitude is $y\arctan(cS)+d(1-y^2)\sin4q$. The turning $k=V/U$ is positive for $-.115\le d\le0$ since $1-.996|y|-.46(1-y^2)\ge .004$. Use the longitude
$$
 y\arctan(chS)+d(1-y^2)e^{-(x/b_0)^6}\sin4q
       +\frac{x^4}{24}e^{-(x/\ell)^2}\Delta+\eta,
 \quad
 \Delta=\frac{3Bp_0}U\left(T_0'-\frac{U'}{2U}T_0+Jc^2\sin4q\right)
$$
with angular primes. Indeed the difference of the fourth normal component from the endpoint interpolation in R1758 is $3Bp_0 T_0/\sqrt U$, and the difference of the turning from that interpolation is $J$. Differentiating the former, adding $J A$ and dividing by $\sqrt U$ gives precisely $\Delta$. All free heading and tilt fields have the same orders at zero and at the poles as in R1758. Both signs of the end maps survive exactly.

## Determining the center from the actual rings

Let $P$ be the angular mean-zero primitive of the prescribed Cartesian angular tangent, $Y=P+z_c e_3$. All functions except the center are determined by the two direction fields, as in R1758. On every regular ring put
$$
       D=\langle E_*-|P_x|^2\rangle,\qquad z_c(0)=0,\quad z_c'=\sqrt D .
$$
Here $\langle\cdot\rangle$ is unweighted angular average and the prime on $z_c$ denotes $x$ differentiation. Whenever $D>0$, the equation gives $\langle |Y_x|^2\rangle=\langle E_*\rangle$ since $\langle P_x\rangle=0$. At either temporal endpoint the velocity is exactly $Lr^2$. At the waist $P_x=O(x^3)$ and $E_*=L^2r^4+O(x^6)$, so the full physical waist jet through order four is retained.

This prescription automatically yields the correct polar Gauss equation. In fact as $r\to0$ on the upper cap write
$$
 P_h=r e_r+r^3 H(q)+o(r^3),\qquad
 P_z=e y d_\infty r^2 C+o(r^2).
$$
All little-oh terms admit the same estimates under the first two scaled derivatives $r\partial_r$, with angular derivatives as needed, by the R1758 envelopes and the differentiated R1600 asymptotics. Since $|P_q|^2=G_*$, comparison at order four gives
$$
    e_q\cdot H'=2 e^2 d_\infty^2(1-y^2)S^2,\qquad
    \langle e_r\cdot H\rangle=e^2 d_\infty^2(1-y^2)
$$
by periodic integration by parts, writing $e_q=\partial_q e_r$. In the initial map the horizontal mean on the right vanishes. Subtracting the meridian squares, using $r'=-ur$ and $u\to B$, the horizontal cross term costs $6 B^2e^2d_\infty^2(1-y^2)r^4$, while the centered vertical term saves $2B^2 e^2 d_\infty^2(1-y^2)r^4$. Therefore
$$
      D/r^4\longrightarrow L^2-4B^2e^2d_\infty^2(1-y^2).
$$
This is positive by the R1609 pole bounds. Consequently the center has polar Hessian $-(L/B)\sqrt{1-(1-y^2)\rho^2}$ times the identity with $\rho=2Bed_\infty/L$. The trace-free component is $2e y d_\infty\operatorname{diag}(1,-1)$. Thus the total determinant is the original one. Equatorial reflection supplies the other pole. These statements are about the exact formulas on the positive branch. They do not establish that the roots stay regular or that the spatial curvature stays small on every interior ring of a numerical trial.

## Actual continuous-time fits

Use [this program](../scripts/r1766-true-average-and-negative-fourth-harmonic.py), HIGHER_POWER as follows. The last column is the factor inside the free $\tanh$ envelopes.

|index|$d$|$b_0$|$\ell$|$k_0$|$N$|$J_{\max}$|$T$|focal weight|width|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|-.098|1.58|.44|.60|15|6|7|.00025|2.9|
|1|-.098|1.78|.60|.50|17|7|8|.00005|3.6|
|2|-.098|1.88|.29|.56|17|7|8|.001|4.8|
|3|-.067|1.65|.48|.52|16|6|7|.0009|2.4|
|4|-.115|1.35|.38|.53|17|7|8|.00015|4.0|
|5|-.089|1.56|.34|.44|18|7|8|.0006|5.7|

Use R1758's reference, differentiated angular primitive, penalties and masks for heading and tilt. There are no free center coefficients. The squared center speed in units of $L^2r^4$ is penalized below $.28$ and evaluated with a floor $.065$ as a guard in trial steps. Reported geometric derivatives use $D'/(2\sqrt D)$ on the physical branch. The normalized ring minimum is above $.95$ on all final fine audits. The original two Cartesian endpoint checks over 507 levels have errors below $7\cdot10^{-16}$ in the centered positions and $1.3\cdot10^{-15}$ in normalized metric entries. Initial directional derivative discrepancies are below $1.1\cdot10^{-14}$.

Train on the same 56 levels, $T+8$ times and $8J_{\max}+16$ angular samples per half-turn. The three L-BFGS stages have 720, 1330 and 1910 steps, coefficient penalties $4\cdot10^{-6},4\cdot10^{-8},2\cdot10^{-10}$ and focal factors $.1,1,1$. The raw audit definitions, grids, size, support and metric normalizations are those of [R1754](R1754-the-frozen-dihedral-endpoints-and-a-pole-constraint.md). The two coarse errors precede the fine readings.

|row|coarse $E$|coarse $F$|$E$|$F$|$G$|curvature|min det ratio|support|size|min mean|$y$|$x$|$q$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.02755963428665959|0.03365706515019666|0.027957721146499942|0.033794645883447286|1.6283698815156372e-15|4.298801281800955|0.9722874446412014|0.13296703908724705|3.22285153609675|1.0000000000022367|-0.22222222222222232|2.2|1.1780972450961724|
|1|0.033739391868891515|0.03861465126235187|0.045100652315948904|0.03924432858017727|1.5977212950964771e-15|5.07756582590691|0.9683306620344061|0.132967039087247|3.22285153609675|1.0000000000022367|-0.95|1.1666666666666667|0.0|
|2|0.024810421433514137|0.03419014399870228|0.025198430280143104|0.0341363411406273|1.71485347965883e-15|3.748863862520805|0.9770426849598473|0.132967039087247|3.22285153609675|1.0000000000022367|-0.29999999999999993|2.1666666666666665|1.2061471795032241|
|3|0.02985025909057589|0.03919521501765915|0.030345036247047444|0.039467533166995035|1.6088684623149442e-15|3.8789972165626017|0.9728187568569879|0.13296703908724705|3.22285153609675|1.0000000000022367|-0.16666666666666674|2.2|1.1780972450961724|
|4|0.028503815056613372|0.03491250209282607|0.028727124028029176|0.0350790427572634|1.764152900917595e-15|4.546019003894296|0.974880559107918|0.13296703908724708|3.22285153609675|1.0000000000022367|-0.35|2.0666666666666664|1.1780972450961724|
|5|0.028810992221360483|0.03660340427529195|0.0288068629872259|0.037209362829655174|1.789285188317385e-15|3.888332904777754|0.9764075383573302|0.13296703908724708|3.22285153609675|1.0000000000022367|-0.25|2.1333333333333333|1.1780972450961724|

The ring columns are the minimum of $D/(L^2r^4)$, the maximum absolute mean longitudinal discrepancy divided by $\langle E_*\rangle$, and the largest difference of $z_c'/(Lr^2)$ at $x=12$ from its limiting value over the fine time grid.

|row|minimum|mean discrepancy|finite polar difference|
|---:|---:|---:|---:|
|0|0.958727622148825|4.277944098173474e-16|8.650927577735779e-06|
|1|0.9505907092431293|4.76808667182933e-16|2.5881275474981535e-06|
|2|0.9587275682984763|4.0434288801147414e-16|2.915032715988808e-06|
|3|0.958727589738711|4.566367147824593e-16|5.9220564629924866e-06|
|4|0.9587275669581588|4.461898796316351e-16|3.1003970976106743e-06|
|5|0.9587275666911719|4.2367688850787806e-16|1.481729350660821e-06|

Both true ends and the middle are compared separately.

|row|both ends max|mid radius 0|mid radius $\pi/2$|mid $E$|mid $F$|mid $G$|mid curvature|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|1.1020933814814665e-15|1.0334108184935866|1.0334108184935866|0.026188953734662273|0.03067557974826172|1.0356649385951952e-15|4.260070001370617|
|1|2.1720068093551754e-15|1.0334108184935866|1.0334108184935866|0.03368676871863704|0.034990110584747144|1.084579443059576e-15|4.872067398750657|
|2|1.187440494684568e-15|1.0334108184935866|1.0334108184935866|0.024209595078103822|0.031530869960652935|1.1209112858377234e-15|3.6510510252523067|
|3|1.1020933814814665e-15|1.0434130844343843|1.0434130844343845|0.02848264785947897|0.03689314977375644|1.0373950765460622e-15|3.8777341324829777|
|4|1.1020933814814665e-15|1.027713611891024|1.027713611891024|0.027890051565570676|0.03289389717227708|1.1316546921378283e-15|4.216849437976917|
|5|1.1020933814814665e-15|1.0363663590205168|1.0363663590205168|0.0288068629872259|0.03546896519539088|1.2711211494392688e-15|3.8074200359702335|

This achieves tiny ring errors by construction. The best sampled whole Gram discrepancy is still above $.03379$, and even the lowest fine curvature peak is above $3.74$. Except for row 1, the peak errors are again inside the positive-curvature band of R1762. The coarser audit misses the worst event on row 1. Neither the true-pointwise metric equations nor a full normal tube have been established for this interpolation.

[Six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48701696314) ran in the R1754 environment. The untracked negative-harmonic-and-exact-ring-energy.npz has case, knots, coefficients, stage history, time grids and both audits with per-time maxima, locations and radii.

|row|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149702617935|765/1417/2038|16114|24628d8847ff41720ba226bed7224889a143311f5c7af7dc64eb215576384292|
|1|149702618236|763/1398/2017|20125|8e8c217347b01e528fd3fc9a8fd1d19321ef3c4b859ab737e46d0764197ae890|
|2|149702618419|751/1406/2035|20138|3c39cb6f4114d718ebd711a4dfb65d6c215c7077d94964771af223a55731c644|
|3|149702618695|764/1411/2024|16478|e91a1574e3abb6445cdd151f17986b0b5989bc86b1d1d9e9750aac6d92e6a466|
|4|149702618308|763/1401/2018|20187|eb8394c3018fb5f4ac563789730e1ffd5312693d07882ee8a0861fb9fa96a9a7|
|5|149702618833|767/1407/2009|20767|13e4db2384c5125f128afd58ea60e589d6fa21682911efe4870df0078584f279|
