# Joint positive-ramp and polar matching for the fifteen-percent waist

**Numerical evidence.** Keep all the waist and metric coefficients of the [northern frame](R940-a-northern-frame-and-both-material-derivatives-at-the-fifteen-percent-waist.md) fixed, including the ramp center $\beta=.4951621323660736$, $b=1.458$, $q=2.13$, ramp width $.183$, and $c_1=-.66275$. Replace the forward continuation over the positive ramp by one boundary calculation coupled to the whole pole. At quadrant resolution 72 the previously observed $.113$ joining error becomes $1.84\cdot10^{-7}$. At resolution 114 it is $5.23\cdot10^{-9}$.

A separate coordinate differentiation test, after a polynomial adjustment of the limiting position and two derivatives at the pole, gave sampled relative Gram errors $4.88\cdot10^{-6}$, $4.74\cdot10^{-7}$, $2.38\cdot10^{-8}$ at the three resolutions. These are sample checks. They give no uniform certificate or existence proof at this amplitude. In particular the movement by angular translation has no change in the unmarked image, and the estimated amplitude $.15004D$ is still only about half the target.

## Reproduction and raw rows

Run the [Node script](../scripts/r940_match_the_positive_ramp_and_pole_and_export_the_fifteen_percent_sphere.js) without dependencies or command-line options for all three diagnostics. Requiring it as a Node module gives `rows()` in the format of the earlier northern frame. To use the medium or fine resolution call `sphere.rows(sphere.medium)` or `sphere.rows(sphere.fine)` for the imported module `sphere`. For a local data file use `--rows` optionally with `--medium` or `--fine` and redirect output.

The rows now use the material angles reached at the **first nonnegative grid station** of the ramp, holding these angles fixed onward. This differs from the old grid after that station. Every row includes the angle and Jacobian actually used. All fields in the raw rows are before the pole adjustment. The separate `poleCorrected(rows)` modifies only the three positions for the coordinate differentiation test. The other columns retain the original frame for comparison.

## A boundary recurrence on the elliptic ramp

Use $f,B,x$ and $A^2=1+f_x^2$ of the [shooting notes](R940-a-shooting-test-at-an-order-one-waist-mode-with-polar-and-two-sided-normal-checks.md). The initial negative calculation and its transported Jacobian remain unchanged as far as the first nonnegative station. The fraction of the first positive panel traveled this way shrinks in arclength under refinement. At that station convert the data to Fourier coefficients in fixed material angle. For the [polar variables](../results/R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) $u,v$, the shape entries are
$$
      n=\frac fA(1+A^2u),\qquad m=f^2 v,\qquad k=(K+m^2)/n .
$$
Write $u$ in cosines, $v$ in sines at all retained even frequencies $j$. In $x$ the exact equations take the form
$$
      y_j'=L_j y_j+w_j,\qquad
      y_j=\binom{u_j}{v_j},\quad
      L_j=\begin{pmatrix}0&j\\jB&0\end{pmatrix},\quad
      w_j=\binom{-f f_x}{-j A^2}
                      \left[\frac{B u^2+v^2}{1+A^2u}\right]_j.
$$
Use the same formula at $j=0$ with $v_0=0$. Evaluate the nonlinear term by angular collocation. Keep the $w_j$ from the preceding iterate fixed in one linear sweep. For a panel of length $h$ use left, middle and right quantities denoted $l,m,r$. Integrating the interpolated derivative and using cubic Hermite interpolation at the middle gives
$$
 \begin{aligned}
   y_m&=(y_l+y_r)/2+(h/8)(y_l'-y_r'),\\
   y_r-y_l&=(h/6)(y_l'+4y_m'+y_r').
 \end{aligned}
$$
Eliminating $y_m$ gives a local map $y_r=T y_l+C$. In detail set
$$
 \begin{aligned}
    D_r&=I-\tfrac h6(L_r+2L_m)+\tfrac{h^2}{12}L_mL_r,\\
    D_l&=I+\tfrac h6(L_l+2L_m)+\tfrac{h^2}{12}L_mL_l,\\
    T&=D_r^{-1}D_l,\qquad
    C=D_r^{-1}\tfrac h6\left(w_l+4w_m+w_r+\tfrac h2 L_m(w_l-w_r)\right).
 \end{aligned}
$$

For $j>0$ propagate the linear relation $v+Zu=Y$ from the polar join back to the cut. Its starting data are $Z=q$ and $Y=2q b_j$, where $b_j$ is the positive Fourier coefficient returned there by the polar integral equations. For each panel
$$
    Z_l=\frac{T_{21}+Z_r T_{11}}{T_{22}+Z_r T_{12}},\qquad
    Y_l=\frac{Y_r-C_2-Z_r C_1}{T_{22}+Z_r T_{12}} .
$$
Starting with $u_j$ from the negative part at the cut, recover $u_r=T_{11}u_l+T_{12}v_l+C_1$ forwards, $v=Y-Zu$, and the midpoint fields by interpolation. For the mean, propagate the polar mean backwards by subtracting $C_1$. The mismatches at the cut are the unprescribed $v_j$ and the mean. At the polar join supply $u_j-b_j$ as the negative Fourier coefficient of $u+iv/q$. One simultaneous iteration includes this ramp sweep and one step of the original polar iteration. The relaxation factor for the ramp nonlinear sources and polar coefficient updates is $.65$. All grid sizes use the same 18 input coefficients, with zeros appended for larger truncations. No new fitting is used.

At the fixed material angles propagate the position and frame through this ramp by the meridian equations in the earlier notes, with $ds/dx=A/f^2$ and the just-computed three entries $k,m,n$. Use fourth-order Lobatto panels. Then continue the same meridians to the pole as in the earlier calculation.

## Coordinate differentiation

Here is a distinct diagnostic on the resulting positions. Denote by $L$ the last arc coordinate and $r=L-s$. For each sampled polar meridian let $P,T,N,k$ be its endpoint position, meridian tangent, normal and meridian rate. Use the desired common position $P_*=(0,0,H)$ where $H$ is the first endpoint height, $T_*=(-\cos\theta,-\sin\theta,0)$ and $k_*=k(0)\cos^2\theta+k(\pi/2)\sin^2\theta$. In the last unit of arc add to the coordinates
$$
   \chi(r)\left[P_*-P-r(T_*-T)+\tfrac{r^2}2(kN-k_*e_z)\right],\qquad
   \chi(r)=1-r^5(126-420r+540r^2-315r^3+70r^4).
$$
This uses $\chi(0)=1$, $\chi(1)=0$ and zero derivatives of orders one through four at both ends. The second polar correction has the form of a quadratic in planar polar coordinates. It makes the formal two-jet compatible with one pole. The magnitude of the correction is determined anew by the computed endpoint defects.

At each row other than the pole use periodic trigonometric differentiation of the positions in auxiliary angle $\eta$ after the two vertical reflections. With $4N$ angular samples the off-diagonal entries are $\tfrac12(-1)^{i-j}\cot(\pi(i-j)/(4N))$. For the arc derivatives of positions and angles use local Lagrange differentiation at the given arc nodes with a seven-point stencil within each of four segments. The segments end at the start of the ramp, the cut, the end of the ramp and the pole respectively. The adjoining segments are both tested at their common row. Using $\theta_\eta$ from the transported or frozen Jacobian, form
$$
       B_2=\partial_\eta X/(R\theta_\eta),\qquad
       B_1=\partial_s X\big|_\eta-RB_2\,\partial_s\theta\big|_\eta .
$$
The error reported is the maximum spectral norm of $(B_i\cdot B_j)_{ij}-I$ in these samples. This checks both derivatives from the positions and includes their mixed Gram entry. It is sensitive to dividing the position error by a small $R$ near the pole. It does not estimate differentiation error or test a specified continuum interpolant.

## Fixed-input measurements

The three panel counts are those on the constant negative, cubic ramp and polar portions respectively. The joining error is the maximum of both shape variables $u,v/q$ over the sampled cut and polar join. The pole defect is the maximum of the twelve endpoint position and frame component errors before corrections.

| Polar modes | $N$ | Panels | Join | Pole defect | Raw Gram | Adjusted Gram |
|---:|---:|---:|---:|---:|---:|---:|
| 18 | 48 | 78, 36, 60 | $1.17\,10^{-6}$ | $1.75\,10^{-7}$ | $3.22\,10^{-5}$ | $4.88\,10^{-6}$ |
| 24 | 72 | 140, 64, 100 | $1.84\,10^{-7}$ | $2.52\,10^{-8}$ | $9.78\,10^{-6}$ | $4.74\,10^{-7}$ |
| 36 | 114 | 248, 110, 162 | $5.23\,10^{-9}$ | $6.74\,10^{-9}$ | $3.56\,10^{-7}$ | $2.38\,10^{-8}$ |

At the last resolution twice the largest sampled distance from the origin was $2.93894$ and the inverse of the largest sampled absolute curvature was $.294016$. The [two whole-shift diameters](../results/R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md) on the subsample agreed at $.4409573$, both at the opposed waist axes. This suggests the ratios $.15004$ and $.100042$ for the material movement and local curvature radius respectively. No global reach bound follows from a local curvature sample. There is no proof here that the finite input has zero residual in the continuum, and a subsequent refinement could still reveal a truncation floor.
