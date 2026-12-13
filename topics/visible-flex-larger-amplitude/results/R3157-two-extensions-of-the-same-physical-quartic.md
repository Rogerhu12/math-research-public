# R3157. Two fully certified extensions of the same physical quartic

Keep the R2698 input, its fixed induced metric $g'$ and every prescribed positive position in R3153. With binary64 decimals interpreted exactly let
$$
 a=.697,\qquad b=.703125,\qquad
 L=.6968020049151551,\qquad R=.7033229950848449 .
$$
The R2970 world map itself passes $.01$ ppb on the entire closed interval $[L,R]$. The two added portions pass $.007885$ ppb. On $[L,R]$ the marked waist half-distance has forward speed of decrease in $(.65808,.66438)$. The path can retain these maps through the whole interval in a continuous spatial $C^2$ motion of embeddings with reach $>.3307>.1D'_0$ at every time and relative spectral peak below $30.48$ ppb on $[0,1]$. Both R3082 amplitude bounds remain unchanged. On both connecting chords the error before transport is strictly below $16.201$ ppb relative to the straight initial change. A uniform tolerance proof for the other times is still needed.

## Extending by certified intervals

Write $Q$ for the following actual physical quartic. Use the original R2151 background $P(t)$ and the same R2970 secant and three interior displacement fields at $a,b$. Extrapolate their exact time law in $u=(t-a)/(b-a)$ throughout both extensions. The true rational background is used at the physical time throughout. No projected or averaged positions enter the following metric test.

Starting at the two ends, the following rows give successively wider intervals. Each row tests the whole closed strip between the previous and present times. The first row starts from $a,b$. The last column is a common strict upper bound in ppb for the two strips in the row.

Left | Right | Peak below
---:|---:|---:
.6969778079064272 | .7031471920935728 | .007334
.6969112316257088 | .7032137683742912 | .007885
.6968557513917768 | .7032692486082232 | .007377
.6968280112748108 | .7032969887251892 | .007367
.6968141412163278 | .7033108587836722 | .007150
.6968072061870862 | .7033177938129137 | .006993
.6968037386724655 | .7033212613275345 | .006697
.6968020049151551 | .7033229950848449 | .006390

Apply R2698 on the full union of $1278+834$ radial cells at each new endpoint. All pass both signs at multiplier $160\cdot10^9$, retaining the tangent mass bound ten, radial tail $5\cdot10^{-20}$, rounding within $2^{-84}$ and final reserve $2\cdot10^{-5}$. Retain all 41 actual rounded times from R2641 and the preceding accepted endpoints on the current side. R2994 covers $[a,b]$.

For one left strip use $[A,B]=[t_{\rm new},b]$, and for one right strip $[A,B]=[a,t_{\rm new}]$. Apply R2641 to this entire rescaled interval for an arbitrary $g'$-unit tangent. Interpolate the 140 scalar rational weights of the R2151 differential by degree 20 at Lobatto points. For each numerator $f$ and denominator $D$, divide the largest absolute Bernstein coefficient of $f-DI_{20}(f/D)$ by the smallest Bernstein coefficient of $D$, checked positive. Summing and multiplying by 1600 gives a tangent error bound $e$. With the three spatial multipliers $1600,196,1$ bound the higher Chebyshev coefficients of the tangent polynomial above order four. The displacement differential is exactly quartic. Bound its contribution together with the other low terms as in R2641 by inversion on the five actual clocks with indices $0,10,20,30,40$ in their new coordinates. The Chebyshev product identity now gives upper bounds $C_j$ on the absolute coefficients of the polynomial squared length minus one, $0\le j\le40$. Include one extra unit in $C_0$.

Let $x$ measure inward distance from the new endpoint divided by $B-A$. Reversal changes only the signs of odd Chebyshev coefficients. For $x_i$ the known clocks, define
$$
 T_j(1+2z)=\sum_l c_{jl}z^l,\qquad
 m_{jk}=\sum_{l\le k}c_{jl}(-s)^l\binom{k}{l}/\binom{40}{l},
$$
where $s$ is the length of the new strip divided by $B-A$. Thus $m_{jk}$ is Bernstein control $k$ on the inward strip for $T_j(1-2x)$. Set $\epsilon=(160\cdot10^9)^{-1}$ and $E=\epsilon+(2\sqrt{1+\epsilon}+e)e$. At every known clock the absolute polynomial residual is at most $E$. For **each** $k$ choose weights $w_i$ and bound its absolute control by
$$
 E\sum_i|w_i|+\sum_{j=0}^{40}C_j\left|m_{jk}-\sum_i w_iT_j(1-2x_i)\right|.
$$
The weights come from linear programs, but the displayed inequality holds for arbitrary weights. Interpret the stored hexadecimal floats exactly and replace the entry at the new endpoint by one minus the sum of all other entries. Reprice every term by balls. Take the maximum $p$ over all 41 controls. By convexity and the original tangent error the whole strip has absolute true residual at most $p+(2\sqrt{1+p}+e)e$. This gives the table. The earlier attempts to jump directly from row 2 to $.6968002711578447,.7033247288421552$ passed the endpoint tests but did not certify the longer strips. Neither result is used as an obstruction.

[Interval and sphere verifier, run 49058094715](https://github.com/Rogerhu12/math-research-public/actions/runs/49058094715). Artifact 16659046417, ZIP and report SHA-256

    815f497dada73070abf9513d825a54bb5f8980cc4cb34e7fbcb5ceea0afb9ce5
    7541c630e09316988f4a9b85da2eb9d99bf788ebac01ac4f1cba133f1e383e7c

## Thickness and speed on a larger interval

For every $t$ in $[.69616,.70396]$ apply the R2778 signed curvature test at $3.02378$. Use degree 32 in the time cosine for the rational terms. Sum over all scalar numerators the absolute Bernstein coefficient sums of their residuals divided by the common lower denominator bound in each group. The result is below $3.454\cdot10^{-46}$. The native two-jet multiplier below $10^{30}$ follows from the control, seam and spacing checks as in R2850. Retain the exact displacement polynomial. Use R2850 spatial conversion through power 30 before disk rescaling, with discarded sum below $5\cdot10^{-13}$. Use both signs and the $6\cdot10^{-6}$ reserve in every cell after the radial, angular and time-angle interpolation deductions.

Chart | Cells | Stretch above | Curvature margin above
---|---:|---:|---:
Shoulder | 1234 | .21571 | .00000856
Disk | 812 | .81765 | .30762

Relative to $P(t)$ the position, shoulder differential and disk differential changes are below $.000102,.00124,.00361$ respectively, by summing absolute displacement coefficients and restoring the disk columns. This gives the R2694 support comparison. At the two fixed opposite waist marks take the signed cosine sums, retain the rational denominators and form the exact derivative by the quotient rule. Bernstein division on eight subintervals encloses the stated speed. The half-distance goes from between $.90230283,.90230284$ to between $.89714516,.89714517$ on the larger interval.

[Two-jet and marked derivative verifier, run 49058115605](https://github.com/Rogerhu12/math-research-public/actions/runs/49058115605), report SHA-256

    21178073e451bb2dcc3a86834076cf88300c67dbf00f90500b681d6455df1a4b

## Rejoining the same thick motion

Write $B(t)=Y_R(t)$ for the R2874 motion before projection. At $e=L,R$ take $f=e\pm2^{-47}$ with sign away from the arc. At time $(1-s)f+se$ take
$$
 M_s=(1-s)B(f)+sQ(e).
$$
Apply the R3058 projection and R3074 dilation with fraction $s$ on each chord and one throughout $[L,R]$. These exterior times lie outside the old cutoff supports about $a,b$. Both operations agree exactly with R3153 at $f$ and are identities on $[L,R]$. Retain R3153 outside the two chords and the arc.

Here are upper bounds for $Q(t)-B(t)$ at equal time throughout the exterior widths $(b-a)/24$ on each side, including $e,f$. The last two columns are for the half-distance and its time derivative, evaluated on the shoulder.

Side | Chart | Position | Differential | Hessian | Mark | Mark derivative
---|---|---:|---:|---:|---:|---:
Left | Shoulder | $.000000895$ | $.00002363$ | $.001792$ | $7.26\cdot10^{-21}$ | $2.85\cdot10^{-17}$
Left | Disk | $.000000051$ | $.00000667$ | $.003262$ | | |
Right | Shoulder | $.000000758$ | $.00002006$ | $.001503$ | $2.57\cdot10^{-21}$ | $1.01\cdot10^{-17}$
Right | Disk | $.000000043$ | $.00000687$ | $.003319$ | | |

These are the width $1/24$ rows in the same two-jet report. Subtract the two displacement laws before conversion, since their rational body cancels. The B pieces 14 and 16 use the degree-eight law. For the 23 columns use the five quartic terms and nine for each B neighbor, setting the unused nine coefficients to zero on each side. Convert to degree-eight Bernstein form with balls. At each control sum the absolute spatial powers and harmonics after combining columns. Restore the disk factor at each order and count the mixed Hessian entry twice. For each spatial component the charge is $10^{-12}(1+M)$ before the further relative factor $1+10^{-12}$, where $M$ sums the column masses weighted by the larger of one and their largest absolute conversion entry. This covers the $3\cdot10^{-16}(1+|x|)$ conversion allowance per entry, the R2778 spatial exports and length-23 contraction. The spatial columns are quintics here. For the mark use the absolute Bernstein hulls of the scalar difference and its derivative directly.

The estimate for the time shift from $B(e)$ to $B(f)$ in R3085 applies unchanged on these two B pieces. With degree 28 on lengths above $.030$, multiply the mass bounds 40 and 300 by $2(28)^2\cdot2^{-47}/.030$, add twice the respective errors $10^{-10},3\cdot10^{-8}$ and restore the disk factors of at most $17/16$ per order. These costs are below $3\cdot10^{-8},10^{-6}$. Thus for $D=Q(e)-B(f)$ the differential is below $.0000237$ and the Hessian below $.00335$ on both charts. The half-distance on each chord before dilation decreases in forward time with speed in $(.65807,.66439)$ by the larger interval estimate and $7.26\cdot10^{-21}/2^{-47}<.000002$. The R3085 projection fixes both marks. We make no claim about monotonicity on these short chords after dilation.

To bound position, integrate the first derivative of $B(e)-B(f)$ from a marked point as in R3085. Its value there is below $10^{-13}$ by the marked estimates. The shoulder width bound 3000, angular length $\pi$ and disk radius below two suffice to give $|D|<.0001$. Adding the position and derivative bounds to R2798 at $f$ gives budgets $.00048,.007724,.008324$ against $P(f)$. The R2159 normal sine bound is below $.034$, normal distance below $.0341$, so the R2694 support surplus stays positive.

Use $k=3.02380$. Both endpoints pass by the preceding checks and R3006 with R2986. In regular coordinates the least stretch along the physical chord exceeds $.199$ and the Hessian norm is below 400 by R2778 and the displayed changes. Thus the differential of $D$ relative to every segment metric is below $.000120$. By R3010 the loss in either signed form on a coordinate unit vector is at most
$$
 s(1-s)\left(k(.0000237)^2+.000120(.00335)+600(.000120)^2\right)
 <.000060(.199)^2 .
$$
Both signs therefore pass at $3.02386$, proving the claimed reach, preserved by projection and nondecreasing under dilation.

## Cost before and after transport

Let $g$ denote the B initial metric, $g_s$ the one induced by the straight initial change at $s$, and $W$ that initial displacement. For every $g$-unit tangent, $|dD v|<.000120$ by the initial stretch bound, and $|dW v|^2<10^{-14}$ by R2818. The exact segment identity of R3026 therefore bounds the ppb price relative to $g_s$ **before any transport** by
$$
 \frac{16.2(1-s)+.011s+14.41s(1-s)}{1-1/6000000-10^{-14}}
 \le \frac{16.2}{1-1/6000000-10^{-14}}<16.201 .
$$
The R3074 projection and dilation cost below $14.271$ ppb. Multiplying comparison factors gives the claimed whole-time bound relative to $g'$. In particular one can change the last level to the full R3162 motion with the same extensions. Use its relabeling on both chords and their adjacent portions at the matching fractions, with no dilation. It is the identity on the new arc. The estimate just proved suffices for the unchanged R3162 upper bound of $25.81$ ppb, with all fourteen positions and the terminal interval retained.

The joins can also be used separately. Each needs only its own extension and matches the unchanged quartic at the original endpoint. Applying both changes on every R3082 level preserves the two strict comparisons with $[L,R]$ in place of the shorter arc. Indeed the two new strips on the measured arc cost below $.007885$ ppb there, and on the remaining regions the old lower witnesses are unchanged.
