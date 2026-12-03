# R1308. A continuous Codazzi tensor on the whole sphere with the prescribed strong mirror waist and both actual crossed cylindrical caps

Fix the rotational metric and physical material angle. There is a continuous symmetric tensor satisfying both Codazzi equations on the entire sphere, matching all three entries of the second fundamental form of each actual polar cap throughout its disk and the prescribed three entries at the strong waist. There is a bounded two-moment inverse for the complete angular tail. The nonlinear Gauss equation remains open.

## Data

On one bridge let $\sigma$ be meridian arclength from the waist to the polar rim, set $dy=d\sigma/r$, and write $g=r(y)^2(dy^2+du^2)$ for $0\le y\le Y$, $u\in\mathbb R/(2\pi\mathbb Z)$. Assume $r>0$ is $C^2$, $r_\sigma(0)=0$, and $K_0=-r_{\sigma\sigma}(0)/r(0)<0$. Complete the sphere by an actual isometric cap, the reflected bridge, and its reflected actual cap; assume the metric agrees across the rims and is regular in the polar disk charts. Label the components of the tensor in the oriented meridian/parallel orthonormal frame by $(a,b,c)=(S_{11},S_{12},S_{22})$. Use the same material angle on the reflected half, so $a,c$ are even and $b$ is odd across the waist. Impose half-turn invariance in $u$, with $a,c$ even and $b$ odd under $u\mapsto-u$.

The prescribed planar waist is a closed speed-$r(0)$ curve with the correct period and a nowhere-zero signed normal curvature $c_0(u)$. Prescribe $b_0=0,\ a_0=K_0/c_0$. The cap supplies its actual rim tensor $a_C,b_C,c_C$ in the matching frame. Assume the angular Fourier coefficients of all specified entries are $O((1+|n|)^{-3})$. These conditions apply to the M12 turning-angle waist and the crossed cap. The waist radius of curvature is a positive trigonometric polynomial in turning angle, so passage to arclength is analytic. On the true polar disk the two cylindrical curvatures are quintic smoothstep profiles on disjoint crescents; on the material circle the tensor entries are $C^2$ and smooth on finitely many closed pieces with one-sided derivatives. Three integrations by parts give the stated decay. For the new quintic metric the implemented waist prescription is $K_0=(16/25)K_{\rm wide}<0$ (approximately $-1.46779$), obtained from the quadratic coefficient in arclength. R1305 supplies the sign of the *input* wide jet. The new prescription retains that sign under multiplication by $16/25$.

[Waist shape](../computations/bbc97128_radius_waist_choices.py) · [metric and waist jet](../computations/bbc97128_smooth_waist_metric.py) · [actual polar chart](../computations/bbc97128_crossed_polar_cap.py)

## The two physical endpoint conditions in each mode

Put $H=(a+c)/2,\ d=(a-c)/2,\ U=r^2(d+i b)$. Codazzi reads
$$
c_y=b_u+(r_y/r)(a-c),\qquad b_y=a_u-2(r_y/r)b.
$$
Consequently $(\partial_y-i\partial_u)U=r^2(H_y+iH_u)$. For Fourier coefficients in the $e^{inu}$ convention set $V_n=U_n-r^2H_n$. Then
$$
V_n'+nV_n=-2r(r_y+nr)H_n .
$$
For each positive even $n$, $H_{-n}=H_n$ is real. The real coefficients $U_n,U_{-n}$ can differ because $b$ is odd. Each end fixes $H_n$ and the values of $V_{\pm n}$. At the waist the latter both equal $v_0=-r(0)^2(c_0)_n$; call the cap values $v_{\pm,C}$. Set
$$
k_+=e^{-n(Y-y)}r(r_y+nr),\qquad k_-=e^{-ny}r(r_y-nr).
$$
Propagation forward for $+n$ and backward for $-n$ gives exactly
$$
v_{+,C}=e^{-nY}v_0-2\int_0^Y k_+H_n\,dy,\qquad
v_0=e^{-nY}v_{-,C}+2\int_0^Y k_-H_n\,dy .
$$
Neither kernel vanishes identically since $r_y(0)=0$. Proportionality would imply $[r(e^{ny}-\lambda e^{-ny})]'=0$ for a constant $\lambda$. At $y=0$ this forces $\lambda=-1$, hence $r=r(0)\operatorname{sech}(ny)$ and $K_0=n^2/r(0)^2>0$, a contradiction.

Let $\chi=(y/Y)(1-y/Y)$. Take any linear interpolation of the real endpoint values of $H_n$. Add $t_+\chi k_++t_-\chi k_-$, choosing the two coefficients by the positive definite matrix $M_{ij}=\int_0^Y\chi k_i k_j\,dy$. This sets the two actual moments without changing the endpoint values. For $n=0$, angular oddness gives $b_0^{\rm Fourier}=0$; the single condition is $v_{C,0}=v_{0,0}-2\int rr_y H_0\,dy$. Add one multiple of $\chi rr_y$ to the interpolant. Its moment against $rr_y$ is positive because $K_0<0$ rules out constant $r$. Set the odd frequencies to zero.

## Uniform tail, the two true poles and what remains

As $n\to\infty$, substitution $s=n(Y-y)$ or $s=ny$ in the diagonal entries gives
$$
M_{++}\longrightarrow r(Y)^4/(4Y),\qquad
M_{--}\longrightarrow r(0)^4/(4Y),\qquad
M_{+-}=O(n^2e^{-nY}).
$$
Indeed $\chi\sim s/(nY)$ at the respective endpoint, and $\int_0^\infty s e^{-2s}\,ds=1/4$. The diagonal integrands after substitution are dominated by $Cse^{-2s}$ for $n\ge1$. The inverses are therefore uniformly bounded, including the finitely many lower modes by independence. The kernels have bounded $L^1$ norm; the two remaining moment targets are $O(n^{-3})$, as are $t_\pm$. Also $\|\chi k_\pm\|_\infty=O(1)$ and $\|(\chi k_\pm)'\|_\infty=O(n)$. Thus $\|H_n\|_\infty=O(n^{-3})$ and $\|H_n'\|_\infty=O(n^{-2})$. Solve $V_n$ forward and $V_{-n}$ backward on each subinterval with their respective fixed endpoint values. Their integral kernels have uniformly bounded $L^1$ norm as well, giving $\|V_{\pm n}\|_\infty=O(n^{-3})$; their differential equations give $\|V_{\pm n}'\|_\infty=O(n^{-2})$. The tensor and its first angular and one-sided radial derivatives follow by absolutely uniformly convergent series. Recover $d$ and $b$ as the real and imaginary parts of $U/r^2$.

Reflect across the waist using the stated parity. The mixed entry vanishes there and all three values agree. At each rim attach the actual disk tensor in its regular polar chart. Equality of the tensor traces eliminates the interface terms in distributional Codazzi, including across the mirror; the cap tensor satisfies Codazzi on its disk. This proves the claim at both poles as well as on the bridges. The construction imposes no radial derivative parity on $H$ at the waist. Indeed if the scalar Gauss equation were also satisfied by a one-sided $C^1$ solution, then $c_y(0+)=0$ from Codazzi and $2c_0 H_y(0+)=K_y(0+)$. A nonzero one-sided derivative is allowed when the reflected metric is only $C^2$.

R821 reduced Codazzi to angular cap moments on its annulus. R926 solved strong Codazzi with the full physical edge tensors on its two specified shoulders. R1238 excluded a uniform finite angular cutoff for an exact nonaxisymmetric sphere. Here the right inverse works on the fixed rotational bridge with the specified negative-curvature mirror waist and actual crossed caps, and the uniform bound covers every Fourier mode of these physical tensors. Even after all of this the scalar equation
$$
H^2-|U|^2/r^4=K_g
$$
has to be solved on the bridge. The tensor constructed above need not satisfy it. No embedded surface, diameter, phase-family metric error or reach estimate follows from this linear result alone.
