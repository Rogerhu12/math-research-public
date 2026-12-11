# Free waist-frame holonomy on the balanced physical band

**Status.** The frame and distance constraints below follow directly from the exact material metric. Four completed searches reached the prescribed outer material latitude. Their reconstructed Cartesian surfaces exceed the metric tolerance.

We use the affine physical sphere and material coordinate of [the R1763 physical reference](../scripts/r1763/balanced_nonplanar_waist.py), with affine parameter $.001$ and its numerical balanced phase $.785921669176776$. The exact phase exists by the intermediate value argument in R1759. Its numerical approximation stays fixed throughout this trial. The outer rim $y=2$ is free. On the waist the two curvature functions and the spatial frame can change. The given intrinsic metric and the distance between the two opposite material marks still constrain them. The present calculation uses central symmetry on that material circle.

## Reconstructing the waist

Write $E=g_{yy}, F=g_{yq}, G=g_{qq}$, $\Delta=EG-F^2$, $v=\sqrt G$, $d=\sqrt{\Delta/G}$. For an oriented position $X$ set $T=X_q/v$, $D=(X_y-FT/v)/d$, $N=T\times D$. Write $m=\langle X_{yq},N\rangle,\ n=\langle X_{qq},N\rangle$. Differentiating the frame in its material angle gives
$$
P_q=vT,\qquad T_q=cD+(n/v)N,\qquad
D_q=-cT+\mu N,\qquad N_q=-(n/v)T-\mu D,
$$
where $c=\Gamma^y_{qq}d/v$ and $\mu=(m-Fn/G)/d$. Indeed $X_{qq}=\Gamma^y_{qq}X_y+\Gamma^q_{qq}X_q+nN$, and taking the normal component of the derivative of $X_y=(F/v)T+dD$ gives the formula for $\mu$. With base angle $q_0=-\psi$, a centrally inverted half-period requires the frame change $\operatorname{diag}(-1,+1,-1)$ on $(T,D,N)$. Once the frame closes this way, centering the first half at minus half its endpoint displacement gives a closed circle by setting $P(q+\pi)=-P(q)$. Prescribing the length of that displacement fixes the marked chord. The radial derivative on the inverted half has the parity of $D$ after including the prescribed $F$. Thus the trial has three rotational closure conditions and one distance condition while retaining functions $m,n$ as unknowns. This construction ensures a closed parametrized curve. Simplicity would require an additional check.

## Continuing from the free circle

Let $B_+,B_-$ be the known second fundamental forms of the two exactly isometric endpoint positions in a common orientation. With $z=(1+\beta)/2$ let $(l_0,m_0,n_0)$ be the coefficients of their affine combination. This tensor is Codazzi, and its determinant differs from the common target determinant by $-z(1-z)\det(B_+-B_-)$. The code varies the entire waist and band through
$$
dn=n_0(\exp u-1),\quad dm=\sqrt{EG}\,v_1,\quad
dl=\frac{z(1-z)\det(B_+-B_-)+2m_0dm+dm^2-l_0dn}{n_0+dn}.
$$
The resulting tensor has the correct determinant wherever the denominator is nonzero. The baseline $n_0$ is negative on the computational grids. The two remaining Codazzi equations are linear in the correction tensor $(dl,dm,dn)$. At the waist $u$ is half-period even and $v_1$ is half-period odd. The imposed chord interpolates the actual distances of the two material marks at the physical endpoints. We transport the frame using two Gauss nodes per step and a fourth-order Magnus update on the Euclidean group. The search projects a damped linear step onto the linearized closure and chord constraints, then retracts each candidate by solving four nonlinear scalar equations.

Independent reconstruction integrates the frame and the position out to $y=2$ in 300 radial steps with fourth-order Runge–Kutta. The angular derivative entering the Gram test comes from Fourier differentiation of the reconstructed positions. All tabulated maxima are sampled. Row order is $yy,yq,qq$, normalized respectively by $E,\sqrt{EG},G$. The solver's transported angular vector is separately compared to that measured derivative.

| Word | $\beta$ | Marked chord | Worst row at the three successive resolutions | Three final reconstructed row maxima |
|---|---:|---:|---|---|
| `middle` | 0 | 2.00099932 | 36.158, 36.190, 2.92456 | $2.18\,10^{-9}$, 1.37866, 2.92456 |
| `middle_long` | 0 | 2.00099932 | 39.708, 35.241, 3.10766 | $6.87\,10^{-9}$, 1.36040, 3.10766 |
| `quarter` | .5 | 2.32383798 | 2.36941, 1.29792, .402573 | $6.74\,10^{-10}$, .365640, .402573 |
| `three_quarter` | .75 | 2.48525730 | 2.24512, .630859, .391395 | $6.42\,10^{-10}$, .314681, .391395 |

The word names are input labels. The listed $\beta$ values define the actual positions along the chosen chord interpolation. At the final resolution all four absolute chord residuals are below $9\,10^{-7}$; all rotational residual components are below $2.3\,10^{-7}$. In the best word the waist row maxima are below $1.65\,10^{-5}$, but at $y=2$ the angular-vector discrepancy divided by $\sqrt{G}$ reaches .47580. At the middle the corresponding discrepancy is 1.92520. The gap persists on reconstructing physical positions despite the small $yy$ residual and accurate half-period closure. The experiment supplies four outer-boundary data arrays for later two-sided matching. An exact whole sphere, a tube through the intermediate times, and a converged metric refinement remain open.

## Reproduction

Run [free_waist_frame.py](../scripts/r1771/free_waist_frame.py) with `FREE_WAIST` set to each word in the table. Use the existing scripts `r1739/deformed_two_eight_geometry.py`, `r1763/balanced_nonplanar_waist.py` and `r1767/balanced_elliptic_transfer.py` on the Python path. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3, and single-thread BLAS. The three computational grids and step budgets are $(13,24,14)$, $(19,36,19)$, $(25,48,23)$. The outputs include the fitted fields, all iteration histories and the reconstructed boundary data at each grid. Independent angular checks use twice the fitting resolution. All four original jobs completed in run 48710718313. Each `free_waist.npz` has 66112 bytes.

| Word | Job | JSON bytes | SHA-256 of JSON | SHA-256 of NPZ |
|---|---:|---:|---|---|
| three_quarter | 149733026447 | 7385 | `4caa094ab48709350f62bb9bb9091f622a8161bab0d47c51063d78f39d25080f` | `0cc22bc1c7a9e48c61f15724c0628c8d78dcbd3c09c9c8e0ed0b7952c23de7ef` |
| middle | 149733026699 | 7197 | `ce9cb8147c75f4a18864d8f53c6c4aca069efca8f15c365fdba6bdd28ab14224` | `d80740ae9b9fcc59861a225bf46d9f3812353c429aebd26fac7987deb85e69e9` |
| quarter | 149733026747 | 7316 | `6b5d588c7bb0358f1fffa3c94a5fe4f4db611d7e10a0df86dc30ad64033a8cdd` | `f49fac4014e8e4a7df36c068f7689a29918342c7a88441fbc991c50bd52789eb` |
| middle_long | 149733026772 | 7201 | `7a00fca5dc7d19a7e96d207da25e87c122e6e7ba931a99c00027cffe85fe6b96` | `3000271887d2684b20c2c8935fd68ba16dc9ed2a168dfbcd1c0738d34b6555be` |
