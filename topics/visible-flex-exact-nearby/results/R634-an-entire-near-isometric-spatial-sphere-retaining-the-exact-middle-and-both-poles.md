# Joining both stand-alone material caps to all spatial Cauchy data of the genuine middle

Use meridional arclength $r$ on each positive wing measured inward from its true root, and denote its actual weak-cap development by $X_a,F_a$ in the same original oriented frame as the [closed exact middle](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md). A single proper spatial registration of each cap is understood, and origins may be registered separately on the common symmetry axis. Put $R(\theta)=F_c(0,\theta)F_a(0,\theta)^T$, $b=X_c(0,\theta)-X_a(0,\theta)$, and write $X_0=X_a(0,\theta)$ and $\Omega=\log R$. Smoothly switch with $\chi=1$ near $0$ and $\chi=0$ near $L$. The formula is
$$
 T=e^{\chi(r)\Omega(\theta)},\qquad
 Y=X_0+\chi b+T(X_a(r,\theta)-X_0).
$$
At $r=0$ it gives the complete spatial trace, exactly the original meridian velocity, and by differentiation exactly the correct angular tangent at every angle. At $r\ge L$ it gives the genuine cap spatial development itself. The isometry $T F_a$ is an orthonormal comparison for both columns. With $d_*= \sup |D|/w$ for the [weak-cap angular error](R634-an-actual-spatial-development-of-the-two-r607-positive-wings.md), $\delta=\|\Omega\|_\infty$ and $\lambda=\|\partial_\theta\Omega\|_\infty$, the normalized column errors obey
$$
 |\partial_rY-T\partial_r X_a|\le|\chi'|(\|b\|_\infty+\delta r),
$$
$$
 |Y_\theta-w T V_a|/w
 \le d_*+[ (1+\delta)d_*+\delta^2/2] w_0/w +\lambda r/w.
$$
In the first estimate use the exact material radial unit speed of $X_a$. For the second differentiate the defining formula and substitute the exact boundary identity
$$
 b_\theta=w_0(R-I)V_a(0)-D(0).
$$
The coefficient of $w_0 V_a(0)$ left over is $\chi(e^\Omega-I)-(e^{\chi\Omega}-I)$, bounded by $\delta^2/2$ by one-dimensional linear interpolation and the orthogonality of real skew exponentials. The spin logarithm obeys $\lambda\le(\|\Delta A_\theta\|+\|e_a\|)/(1-\|R-I\|)$, by the angular frame identity at the root and the log power series. Here $\|\Delta A_\theta\|=\sqrt{(\Delta Q)^2+(\Delta P)^2}$, because the connection component $u$ is exactly the same. No angular derivative of the root mismatch coefficients is required.

To retain the original positive spatial collar and all its boundary jets, move the interpolation start from the root to any strict positive circle arbitrarily close to it in the true two-sided germ. All strict upper bounds persist there by continuity. Inside a further arbitrarily short strip on the cap side of that circle blend this formula with the actual germ using a cutoff equal to one nearer the middle and zero farther from it, ending before $\chi$ departs from one. The two maps have identical values and full first jets on the start circle. Their difference and its first derivatives on this auxiliary strip of width $\epsilon$ are respectively $O(\epsilon^2)$ and $O(\epsilon)$ for fixed smooth germs (class $C^2$ suffices). The first-derivative cost of this last interpolation tends to zero uniformly. The entire original exact negative annulus, true positive open collars, and both original R607 open polar disks are thus present in one closed spatial map.

## Registration on the actual closed middle

The [physical frame calculation](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) defines its comparison $F_{\rm ref}$ by the exact original $A_\theta$ angular ODE at the middle, followed by the original radial ODE. The true closed frame there starts at precisely the same orthogonal frame at $\theta=0$ and changes the angular spin by less than $10^{-8}$. The reference origin for its position convention and the symmetry center of the true material development were placed there in a common ambient coordinate system; in true centered coordinates the axis runs through the origin. The tabulated position comparison incorporates the change of center. To compare a true polar development, make its support origin the spatial origin of this same comparison, align its middle zero-angle frame with the reference at that mark, and continue across the sector. The absolute polar angular spin defect there is at most $8.4\,10^{-9}(2.70+5.44)<6.84\,10^{-8}$ on either route. The clock length is below twice $5.76$, the two middle legs together have axial arclength below $1.56(1.726)$, and the larger pole-to-root distance is below $2.74$. Therefore the cap frame differs from the reference by less than $(\pi/3)6.84\,10^{-8}$ on this sector, and from the exact frame at its second mark by less than $(\pi/3)(6.84+1)10^{-8}$. The [two-mirror axis registration](R634-two-actual-polar-developments-give-one-closed-spatial-near-isometry.md) costs at most $2/\sqrt3$ times the latter bound and matches both ambient dihedral actions. After that rotation
$$
 \|F_a-F_{\rm ref}\|<1.68\,10^{-7}
$$
throughout this entire middle sector and at both roots over that sector, because the radial ODEs coincide. On the fundamental sector the position comparison costs at most $2.70(1.68\,10^{-7})$. Add these two allowances to the tabulated true-versus-reference results. The final quantities are between two genuine periodic, identically equivariant developments, so their estimates extend to the entire physical circle although $F_{\rm ref}$ itself can have monodromy. This gives the following working bounds at the true roots.

| root | $\delta=\|\log R\|$ | $\|b\|$ | $\|\Delta A_\theta\|$ | $L$ |
|---|---:|---:|---:|---:|
| south | $.00018858$ | $.00003131$ | $.06203$ | $.028$ |
| north | $.00001644$ | $.00000809$ | $.007893$ | $.034$ |

For instance the two spin bounds come from the original measured pairs $(.055993,.026661)$ and $(.007641,.001976)$, respectively. Use $\|\log R\|=2\arcsin(\|R-I\|/2)$ and the spin bound $\|e_a\|<6.84\,10^{-8}$ at the root. We may take a switch with $|\chi'|\le1.3/L$. At these distances $w\ge w_0-L$ since $|dw/dr|\le1$ by cap concavity and the original pole and root slopes. The [physical root table](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md) gives $w_0>.7042,1.4464$. Use $d_*\le4.91\,10^{-8}$ in both estimates. The Euclidean combination of the two normalized error columns is less than $.00310,.000385$ before the arbitrarily thin exact-germ interpolation. In particular the final map can be chosen with
$$
 (1-\epsilon_i)|v|_g\le |dY(v)|\le(1+\epsilon_i)|v|_g,
 \qquad \epsilon_S=.0032,\quad \epsilon_N=.00040
$$
on the entire respective positive wing, equality of the first forms holding on the retained outer collars and polar patches. Across the whole negative body the original exact immersion and all its original material coordinates remain in force. There is no angular reparametrization.

## Embeddedness and scope

In the two short interpolation bands $|Y-X_a|\le\|b\|+\delta L<.00004$ by the original radial unit speed. The true unit normal is within $.014$ of $TF_a e_3$ from the two normalized column bounds and the cross-product inequality, including the sufficiently small exact-germ join. Also $|X_a|\le5.45$ and $X_a\cdot F_a e_3=-\sqrt{W_A}<-.78$ there. Thus $Y$ has strictly negative support everywhere in the bands, as it does on the exact middle and on the original pole developments. At exact-germ joins use continuity or the arbitrarily small $C^1$ alteration above. The radial direction map is a local diffeomorphism on the resulting closed sphere. It is one sheet by compactness and simple connectivity, giving an actual embedded sphere. At matched material faces the regularity guaranteed by the original input is $C^2$; both exact positive collars keep their full original analytic germs at the true turns. This construction controls the entire material first form, while the curvature area form of the transition and the exact first form of the two intervening shoulders still require additional work.
