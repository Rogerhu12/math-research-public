# Developing the whole resonant hemisphere from its actual pole with a material scalar

Status: complete derivation and four completed numerical budgets. The independent hemisphere tests do not attain the required full metric accuracy.

The saved degree-21 shoulder, degree-19 angular and degree-10 disk controls of [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) define the physical reference $Y_t$. Its six original time-denominator parameters and 118 paid fitting steps remain fixed. The target here is the actual first form of $Y_0$, evaluated by its derivatives. This calculation is separate from certificates on other fitted spheres.

We used the material height $h=W\cdot(F-Y_t)$ and the second-form formula of [R2027](R2027-a-transverse-scalar-for-the-enneper-disk-and-the-complete-closed-movie.md). Positive material rescaling of $W$ is permitted if $p=W\cdot N$ is retained in the denominator. Here $W=\operatorname{diag}(1,1,k)Y_t$ with $k$ selected by the smallest signed transverse cosine on the two sampled pieces. Both $dW$ and the spatial second jets then come from the same physical reference.

Write $F_s=eT$, $F_2=vT+wB$ for the prescribed target first form in an oriented adapted orthonormal frame. Along each ray of the polar disk, the second coordinate differential is taken in its fixed perpendicular Cartesian direction. The positional latitude derivative is $rF_2$ there. The physical pole position and one proper rotation of its initial tangent differential set the data on every ray. On the shoulder the meridian variable is $s=-x$ and $F_2$ is the ordinary angular differential. The two frames agree where the charts meet. Runge--Kutta integration acts on the *difference* between the transported position/frame and its known reference. Thus a zero scalar and the reference's own metric have zero forcing. The scalar has twenty spatial coefficients, including independent radial shapes in harmonics $0,2,4,6$ and shoulder corrections whose first two jets vanish at the cap join.

The published test uses the latitude derivative $Y_q+\partial_q(F-Y_t)$ with a periodic Fourier derivative of the position correction. The meridian derivative comes from the integrated first frame column. The norms below are the largest sampled operator norm of the whitened symmetric Gram defect, in parts per million. The last two columns give respectively waist departure from a horizontal plane and horizontal components of its meridional unit tangent, both multiplied by $10^6$. The two Gauss columns are unscaled maxima.

| Phase | Disk ppm | Shoulder ppm | Disk Gauss | Shoulder Gauss | Waist height | Waist tilt |
|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | 80.15 | 250.59 | 0.01799 | 0.05143 | 2.77 | 9.25 |
| 0.5 | 71.18 | 261.47 | 0.02336 | 0.05072 | 2.06 | 9.34 |
| 0.75 | 65.41 | 552.48 | 0.01968 | 0.04714 | 2.51 | 29.24 |
| 1 | 131.87 | 876.65 | 0.03414 | 0.06196 | 7.53 | 47.66 |

All four self-metric checks recovered the reference to a spectral first-form error below $7.1\times10^{-15}$. The fixed-target cap-to-shoulder frame discrepancies were below $10^{-14}$ and the smallest measured reference direction cosine exceeded .44. The original, undeveloped positions had maximum directly normalized individual Gram entries between 6 and 12 ppm on these grids. Development suppressed the meridional discrepancy to below .017 ppm while increasing transverse discrepancy. The outcomes do not demonstrate a closed reflection seam, a common metric, or an accuracy improvement over the undeveloped input. Four sampled times also leave time-continuous accuracy unverified.

## Checking the transverse transport without differentiating the reconstructed position

For any smooth development on an oriented meridian chart set $D=F_q-E_q$ and define $\Omega$ as the difference between the actual and formal angular velocities of the full oriented frame in direction $q$. With meridian unit tangent $T$, second tangent $B$, chart area factor $J$, the formulas of R2027 give
$$
D_s=\Omega\times eT,\qquad
\Omega_s=\frac{\delta b_{12}-(v/e)\delta b_{11}}{w}T-\frac{\delta b_{11}}e B
 +J(K-\det S)\frac Wp .
$$
Here $b_{12}$ uses the indicated second coordinate entry, $J=ew$ on the shoulder and $J=rew$ on the polar chart with the fixed perpendicular Cartesian direction. Indeed the meridian spatial angular velocity is $emT-eaB+\omega N$, with $a=b_{11}/e^2$ and $m=(b_{12}/e-va)/w$; differentiating its two material coefficients gives the terms displayed. The area factor is for the actual polar or shoulder coordinates used by $D$. The skew frame variation cancels the angular commutator just as in R2027. The fiber derivative is
$$
p\,\delta b_{ij}=-W_{;ij}\cdot D-W_i\cdot(\Omega\times E_j)-W_j\cdot(\Omega\times E_i)-b_{ij} W\cdot(\Omega\times N).
$$
The true smooth pole initializes both $D$ and $\Omega$ to zero: $F_q=0$ there, and the ray rotation $\partial_qT=(w/e)B$ is precisely the limiting polar frame connection. Under bounded coefficients in the regular Cartesian axes and a bounded Gauss defect, $J=O(r)$ gives $\Omega=O(r^2)$ and $D=O(r^3)$ by the integral equations. This identity provides a separate future transport audit; the reported numerical latitude test used the Fourier derivative.

## Reproduction

Native run 48805557525. The workflow `.github/workflows/larger-6b811939-whole-pole-scalar-development.yml` at that run contains the complete 12757-byte `scalar.py` (SHA-256 `c3e546ffdb6f0f233c9dbc0c06c91fbc370bf9d66bfe951f032dbfdc4430a92b`), its three pinned source dependencies, package versions and the saved R2042 input archive checksum. Per phase, both successive grids used two Gauss--Newton steps with all twenty columns and a physical backtracking comparison. The final comparison has 61 cap and 113 shoulder radial intervals and 165 angles.

| Phase | Job | JSON bytes | JSON SHA-256 | NPZ bytes | NPZ SHA-256 |
|---:|---:|---:|---|---:|---|
| 0.25 | 150054824494 | 9871 | 24e8a6a3be6fba802636158a55d0b6f18b7c885f8931a6000b45252ddccc86bb | 468929 | 9b7c6641cddea595ff37553cd16aaa178ac9435162c453689c46b25ad3bd37f6 |
| 0.5 | 150054823786 | 9880 | 3e983d14a2192b0576bfab16b7658a05271a4f2a840317153daa57cd8ccec94e | 467686 | fd7fe6c291c279c46064110660c8e42f4aa851681c42287281d4727f378b6f07 |
| 0.75 | 150054824509 | 9882 | c5bda8ea4c20c095993da3af3bbb4e6c4f70d017fe7785f48e4f5bdb396c2988 | 468923 | 369f38d72cacd0e7aa4e430f78c0bcb93625f3dae5380e6dbfaa1778a1faf16a |
| 1 | 150054824487 | 9888 | b942c9b5a8638351798d021d75a62a44bdceeae15daf5b4b991a92ddeff08720 | 471089 | 6a6b944cea879938093265ea855d6d2a5375f1a28df433bb619ce7462ab2195b |
