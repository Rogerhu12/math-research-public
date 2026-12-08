# The cubic thick carrier reduces both hard-end traces and the angular variation on interior levels

On the [complete physical cubic contraction and elliptic expansion](R940-a-projected-rolling-disk-produces-a-thick-cubic-contraction-beyond-the-previous-jet-box-and-one-Green-field-tests-its-entire-annulus.md), one harmonic field gives the following two independent prices. The comparison is a fresh evaluation of all the inner levels of the retained four-sector parent and of the changed cubic surface. The old forward solve was restored. The geometric diameter, reach, two hard pieces and panel have the continuous certificate in the linked construction. The numerical values below concern the P1 realizations of both physical meshes.

| Quantity | Four-sector parent, coarse | Cubic, coarse | Four-sector parent, fine | Cubic, fine |
|---|---:|---:|---:|---:|
| Both nonconstant end energies, $T/2$ | .01480559487 | .00096953369 | .01469628042 | .00092323985 |
| Absolute waist harmonic 2 | .02600962 | .00619248 | .02590102 | .00600931 |
| Absolute polar harmonic 2 | .00051796 | .00055065 | .00008440 | .00011110 |
| Interior Cauchy–Schwarz difference $I$ | 4.14243272 | 2.20102604 | 3.90680988 | 2.00307496 |
| Interior $I$ divided by $2\pi$ times physical area | .00979487 | .00443136 | .00926210 | .00404488 |

The new physical height was 2.1494070916424635. All polar facets kept their orientation. The finest boundary potential had a residual below $8.4\,10^{-12}$, the two retained circumferential cuts carried total flux $2\pi$ to within $9\,10^{-11}$, and the physical annulus had no constant-potential triangle. The new finite computation covered every one of 127852 / 455418 level intervals. On the fine mesh the $I$ contributions in $[.4,1]$, $[1,2]$, $[2,4]$ were .873283, 1.065742 and .046859. The largest remaining flux mismatch is at the waist; the cubic step improved both complete prices although the much smaller polar harmonic increased.

The source was c2e79bc983da767899e9185558a96857de90c2bd, trigger 769e75c0f64a6907daf91c8509d438930f1c4e44, run 48006314470/J147273275235. Archive 16143526877 contains 124220141 bytes, SHA-256 6b08cc0fb6ed869d8616312848f836515d6be96444b0b0e5601b958fcc5e257e. It retains both complete physical shapes and ordinary jets, both solved actual potentials and adjoints, all four coarea partitions and the two world-load fields. This does not certify the continuum Green error.

## A finite-step sufficient cone for genuine changes of the full physical annulus

At a fixed horizontal normal $n(\theta)$ and core height $y$ denote the current support by $h(y,\theta)$, put $b=h_y$, and let $A=2R$. A new support $h+v$ has all the required exterior $A$-balls provided, throughout the smooth region,
$$
 v_{yy}-\frac{3b\sqrt{1+b^2}}{A}v_y
 \le \frac{(1+b^2)^{3/2}}{A}-h_{yy},\qquad
 v+v_{\theta\theta}\ge-(h+h_{\theta\theta}).
$$
Indeed $z\mapsto(1+z^2)^{3/2}$ is convex. Its tangent at $b$ gives the full finite rolling inequality for $b+v_y$, and the second inequality keeps each horizontal section convex. If $b$ lies in a known interval, use its projection $\bar b$ of zero onto the interval in these displayed coefficients. Convexity and $f'(\bar b)(b-\bar b)\ge0$ make that version sufficient too. The same core stays in a ball of radius $D_0/2-R$ if for all $y,\theta$ one also has $h+v\le\sqrt{(D_0/2-R)^2-y^2}$. The coordinate origin in this last formula is the center of the complete reflected body, including the .030 translation of the upper soft core. The earlier slab and true polar graphs remain unchanged by support variations compactly contained in the free height interval. Choosing $v=v_\theta=0$ on the two mirror axes for all heights retains the whole equal-length meridians.

The ordinary world map of the $R$-parallel at fixed $(y,\theta)$ is
$$ F_h=hn+h_\theta n_\theta+R n/\sqrt{1+b^2},\qquad F_y=y-Rb/\sqrt{1+b^2}; $$
here the first term means $hn+h_\theta n_\theta$. The exact first variation is consequently
$$ (v n+v_\theta n_\theta-Rb(1+b^2)^{-3/2}v_y n,\ -R(1+b^2)^{-3/2}v_y). $$
Both prices can therefore act on the same whole physical support coefficients. The [coupled computation](../scripts/r940_move_the_whole_annular_support_under_the_two_Green_pressures_and_finite_projected_rolling_constraints.py) restores the cubic forward solution and all its levels, backpropagates the interior price through the actual two-end Dirichlet-to-Neumann system, and transposes that variation and the saved end-energy stress onto a signed height/angle basis. The height functions are degree-13 Bernstein polynomials with four vanishing endpoint orders. The angle functions are $\sin^2(2\theta)\cos(2k\theta)$ for $0\le k\le3$. The finite control matrix can choose both signs. The continuous cone above is the sufficient theorem; evaluations at finitely many trial inequalities must separately be extended to all angles and heights before transferring its reach guarantee to a selected new step.

For the exact annulus with $T=0$, in the flux-normalized harmonic angle $\phi$, $d\ell=|\nabla u|^{-1}d\phi$. Thus $I=2\pi\int | |\nabla u|^{-1}-\langle |\nabla u|^{-1}\rangle_\phi |^2\,du\,d\phi$. It measures the full angular variation of the conformal length density in that case. Boundary energy alone does not imply that the angular length density is constant, and the measured positive values still leave the common metric and its fixed-input refinement open.
