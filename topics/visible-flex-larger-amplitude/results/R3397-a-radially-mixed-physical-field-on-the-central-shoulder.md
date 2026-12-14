# R3397. A time polynomial on the material shoulder between the two attachments

Work with R3389. On its surviving unscaled clock interval $[l,r]$, where $l=.6296172111947489,r=.6590291767717364$ are binary64, set
$$
 u=(t-.622)/(2/3-.622),\qquad v=(t-l)/(r-l),\qquad
 Z(t)=L(t)+4v(1-v)(4u(1-u))^2 A.
$$
The same binary64 endpoints as R3361 define $u$. Elsewhere leave the movie unchanged. Use $Z$ below to construct a second, smaller modification.

[Field](https://github.com/Rogerhu12/math-research-public/actions/runs/49231159794), artifact 16725535970. Use the exact R3353 convention with the original shoulder knots $x_k$ and ten modes per coordinate on the stored radial rows. In the shoulder coordinate $x$ the Cartesian field obeys $A(-x,\phi)=(A_1,A_2,-A_3)(x,\phi)$. Its angular columns are $\cos((2j+1)\phi),\sin((2j+1)\phi),\cos(2j\phi)$ respectively. The first two components have equal first two controls, and the third uses $c_0=0$, $c_1=c_2 x_1/(x_1+x_2)$, giving zero value and zero second derivative at the waist. For this choice of basis the last six rows all vanish. On the disk extend by zero. The trial uses eleven cubic radial profiles, ten harmonics before the mark constraint, and supporting linear inequalities for both signs at sampled extreme directions.

**Geometry.** In job 151074473828 of R3458, the piece 13 shoulder report on 1125 cells has minimum signed margin above $.0000671$, stretch above $.19$, tangent and Hessian bounds $41,301$ after restoring the rational component. SHA-256

    94f4d6096e24064926333647b48d7f25efb31505c698a24c51adeab96adc7c6b

For $A$ sum the absolute local coefficients on the original spline cells in the forward power variable, with differentiation first. Take Euclidean component norms, then the usual first and second derivative bounds of R3353. The position, first and second derivative bounds are $2.728\cdot10^{-11},8.18\cdot10^{-10},5.008\cdot10^{-7}$. On the retained segment the polynomial multiplying $A$ is between zero and one. Thus the tangent perturbation $d$ rotates the normal by less than $5.3d$ by R3157, preserving the R3458 support comparison. With Hessian perturbation $h$, the loss in the signed test is below
$$
 3.02378(82+d)d+301(5.3d)+h<.0000671 .
$$
The marked pair is fixed relative to $L$ at every time, and the perturbation vanishes at both times of attachment. Thus every interpolation $L+s(Z-L)$, $0\le s\le1$, preserves reach, amplitude, spatial $C^2$ continuity, the prescribed positions and neighborhoods and both accurate intervals.

**Full verification.** [Run 49232039367](https://github.com/Rogerhu12/math-research-public/actions/runs/49232039367). Append one exact displacement column with the stated polynomial clock to R3381. The R3179 degree is unchanged. With 45 columns and absolute clock sum below 11 on the retained grid, the maxima over the three residues for native, spectral, correction and frame are below $1.790,.008,.000693,4.667$. The measured reference defect and transformed difference stay below $.01342,10^{-8}$. On the cells with native, correction and preconditioner bounds below $1.79,.00070,4.67$ use the grid charge $.013$ ppb of R3405 since $[3(45+6+132)(.00070)+7(.251)10]11\cdot 2^{-53}+2\cdot10^{-15}<2.5\cdot10^{-14}$. Keep $.023$ in the remaining cases. If the direct R3361 value on a cell plus $10^9(2.000002+e)e$, $e=d/.22476$ with the derivative bound for its containing knot interval, is below $.805$, keep this bound by direct comparison.

Else use R3381's kernel with degree 64 and radius $.1$, giving upper bound $.0034$ at distance at least $.1$ since $\cosh(6.4)>.0034^{-1}$. Retain all nodes in $[.745,2.44]$, indices 461 through 1488 inclusive. The phase gaps grow by at most $1+64/128=3/2$, so after R2686 a factor $1.020$ suffices. On the whole uncut interval $-.26<v<1.26$, so the clock multiplier has magnitude below $1.32$. $J=7.29$ bounds the maximum of $10^9(2.000002+e)e$ over the knot intervals. The uncut surrogate price is below $B=1.38+1.321J$ by R3377 and Cauchy–Schwarz, including the larger quadratic charge since $e<10^{-6}$ and allowing $.000201$ for the time approximation. For the R3377 spatial bound $m$ before time charges on the retained nodes, take
$$
 1.020\max\{.0034 B,m+.000201\}+.000201 .
$$
Include $10^{-7}$ ppb for final arithmetic. R3389 bounds the disk.

**Material cells.** [Check](https://github.com/Rogerhu12/math-research-public/actions/runs/49248349588). Write $a_i,b_i$ for the individual R3381 and present cell estimates on $[l,r]$. On either set of recomputed cells one can minimize again over window degrees $8\le n\le80$. For $L$ use the $.075$ window and external bound $1.372$. For $Z$ use the $.1$ window, retaining also the preceding estimate. For both sets the recomputed cells obey R3429's sharper arithmetic hypotheses. Use $.006$ ppb in place of $.013$ for the grid, and $.00015$ in place of $.002$ to return from the spatial truncation. For radius $d_*$ the omitted-node cap is $1/\cosh(nd_*)$ and the time factor is
$$
 1.00001\sec((\pi/24+10^{-6})(1+n/128)).
$$
Use $Q=10^9(8.18\cdot10^{-10}/.22476)^2$. For any constant $0\le s\le1$, polarization gives price at most $a_i+s(b_i-a_i)+s(1-s)Q$ on that cell.

**Radial polynomial.** Take $s$ in Bernstein form of degree 16 on $[0,X]$, $X=3.2$ in binary64. Divide the following nonnegative integers by $2^{25}$ to obtain the controls.

    33554432 33554432 33554432 9905373 0 10928094 33554432 5733707 0 18163122 33554432 3066035 0 0 0 0 0

These controls are in $[0,1]$ and the first two coincide. Use $Y=L+s(Z-L)$. The equal controls preserve the waist reflection conditions. The additional tangent term has size at most $|A||s'|/.22476$ on material unit vectors. On each cell take $a^*_i$ the smaller of $2.728\cdot10^{-11}$ and the largest of the six active control bounds for $A$, each formed by absolute angular summation per coordinate followed by Euclidean norm. This follows from nonnegative partition of unity. Put $w_i=2.000003\cdot10^9 a^*_i/.22476$. Since $|s'|\le64/X$ and the lengths before this last tangent term are below $1.000001$, the resulting price in ppb is bounded by the larger of
$$
 a_i+(b_i-a_i)s\pm w_i s'+Q/4 .
$$
Restrict $s$ to the cell by de Casteljau subdivision, extending each internal endpoint by $3\cdot10^{-15}$ for coordinate rounding. For its resulting controls $c_0,\ldots,c_n$ put $d_0=d_{n+1}=0$ and $d_j=(c_j-c_{j-1})/\Delta_i$ for $1\le j\le n$, with $\Delta_i$ the extended width. The degree-$n$ controls of $s'$ are $jd_j+(n-j)d_{j+1}$ by degree elevation. Take the largest of the controls of both displayed polynomials. This test after rounding the proposed controls and with an additional $10^{-7}$ ppb gives a maximum below .94251124 ppb. The largest verified cell bound occurs on cell 485, followed by 523. As intermediate bounds the same calculation for constant $s=0,1,590/1024$ gives respectively below $1.000603,1.033972,.955710$ ppb using $s(1-s)Q$. The choice of controls by linear programming is used only to find the candidate.

**Whole motion.** For the final perturbation the first derivative bound increases to $1.365\cdot10^{-9}$, and the second to $5.56\cdot10^{-7}$ by the product rule using $S_2\le2(64)(63)/X^2$. The preceding geometry proof still applies with signed loss below $.0000031$. Combine with R3429's $.910908$ on the exterior and R3369 and R3389 on the chords. Along $L+\lambda(Y-L)$, $0<\lambda\le1$, all geometry persists and the full price satisfies
$$
 P_\lambda\le(1-\lambda)P_0+\lambda P_1+4\cdot10^{-8}\lambda(1-\lambda)<P_0-.01943775\lambda
$$
by polarization, R3421's $P_0>.96194903298462$ and $P_1<.94251124$. This proves strict descent of the actual supremum.

Field ZIP, array, verification reports in residue order and final mixing report, SHA-256

    3c694b027f29a0c9eb1368ba9f090d022cbc800544655ca50a6d5abc41ac9023
    2d457441bfbdbee984d6d0957909f04529374d6bbd8d8f375893f09fdcc7d438
    b218b51fb813265c34496e0af6370baa9dd32d0487967849777c794663e13d20
    bd80f666aefa63c7f4fc2233ee96fe219cdcaa4ae62551578949c1bda6ebc0d5
    82887ecab03f92e38e3bd26a08fb9fadb1f9356756e1940f39d41c1a4252a6cf
    a86802498f1e04e8fc403f126f819c2d766f7f0b7870b70497f06b86642889d3
