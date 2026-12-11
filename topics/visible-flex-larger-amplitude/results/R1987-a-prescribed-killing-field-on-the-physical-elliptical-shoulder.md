# A prescribed Killing field on the physical elliptical shoulder

**Status.** The smooth-field reduction and the all-phase error estimate below are proved. Both complete physical shape searches failed the metric and curvature tests. The target remains an embedded closed surface with the same metric throughout the motion.

## From a static embedding to the moving material

Use the ellipse of semiaxes $5/2,27/20$, the cylindrical belt, the two round receiving collars, and the marked polar disks of R1979. On a static smooth central surface $X$ write $g=dX^TdX$. Its coordinates need not be geodesic, orthogonal or by latitude arclength. Let $V$ be a smooth time-independent tangent field equal on the open belt to the constant arclength clock of period $2\pi$. Require the ordinary positive azimuth generator on open flat round collars of both receiving disks. Along the edges of the remaining compact annulus these values are tangent. On the full compact shell with unmarked flat disks the field extends as ordinary rotation there, so the flow $\Phi_\alpha$ exists at all times.

Near the marked disk boundaries $X(\Phi_\alpha p)=R_\alpha X(p)$ for the spatial rotation about the common vertical axis. Thus $F_\alpha(p)=R_{-\alpha}X(\Phi_\alpha p)$ on the central region and the fixed material embedding on the marked caps join on open sets. These are actual Cartesian positions. The strong spatial $C^2$ time continuity follows from the smooth flow and the fixed $C^2$ cap patches. For a compact smooth motion of this form, exact common metric is equivalent to $\mathcal L_Vg=0$ on the central part. Indeed differentiating $\Phi_\alpha^*g$ gives $\Phi_\alpha^*(\mathcal L_Vg)$. A Killing field with the given belt clock has period $2\pi$ because $\Phi_{2\pi}$ fixes an open belt and an isometry equal to the identity on an open set of a connected Riemannian manifold is the identity everywhere. The two opposite major-axis material labels still give discrepancy at least $1.15$ at $\alpha=\pi/2$. The fixed marked receivers and the actual rotated waist give distinct images as in R1979. The support, curvature and diameter margins for each chosen physical realization must be checked.

There is a quantitative estimate before exactness. If the true metric operator norm of $\mathcal L_Vg$ has global supremum $\eta$, fix any initial material tangent vector $\xi$ and set $m(\alpha)=g(D\Phi_\alpha\xi,D\Phi_\alpha\xi)$. Then $|m'|\le\eta m$. Applying this to all $\xi$ gives
$$
 e^{-|\alpha|\eta}g\ \le\ F_\alpha^*\langle\, ,\,\rangle\
 \le e^{|\alpha|\eta}g.
$$
The full operator error relative to $g$ is bounded by $e^{\pi\eta/2}-1$ throughout the quarter turn. This controls both diagonal components and the mixed component in every $g$-orthonormal frame. A rigorous bound $\eta < (2/\pi)\log(1+10^{-6})$ suffices for this metric tolerance. A fixed nonzero field error alone cannot identify an exact embedding or establish convergence to the refined physical problem.

## Eliminating the full material vector field in a finite trial

For each trial physical shape use the actual positions, first derivatives and second derivatives in support-angle coordinates from R1983. Add $.90$ to the entire upper height, so its outer mouth is exactly at $.12$. The lower half is its spatial reflection. In any coordinates $(s,\theta)$ one has
$$
 (\mathcal L_Vg)_{ij}=V^\mu\partial_\mu g_{ij}
       +g_{\mu j}\partial_iV^\mu+g_{i\mu}\partial_jV^\mu .
$$
For fixed $X$ the three entries are affine in the coefficients of the two interpolated components of $V$. The prescribed outer angular component is $\rho_0/(h+h_{\theta\theta})$ for ellipse support $h$ and mean radius $\rho_0$, while the inner component is one. Homogeneous perturbations vanish to the prescribed order at the mouths. Whitening the three equations in the actual tangent metric, take their weighted squared Frobenius norm including twice the mixed entry and a $10^{-7}$ coefficient ridge. One positive definite linear solve gives the minimizer for each trial embedding. Differentiating the minimized objective takes its partial shape derivative at that solution, since its field derivative vanishes there.

The two words restored both original coefficient arrays from run 48784240651 with the R1983 checksums. Each read the four true shapes with original coefficient multipliers $0,.20,.50,1$. For mirror the refined maximum strain norms were $9.5121,10.8952,13.7727,20.8526$. For free they were $9.5121,10.6745,11.8688,15.0728$. The recorded initialization criterion selected zero in both cases. Each subsequent stage completed its full 45 or 50 optimization steps. The scalar field fit used a $43\times54$ shape grid and a $91\times114$ independent check. The physical flow check integrated both the material coordinates and their $2\times2$ Jacobian with 72 Runge–Kutta steps on a separate $27\times50$ grid, differentiated the actual displaced Cartesian positions, and whitened all three Gram entries by their own initial local Gram matrix.

| Word | Stage | Maximum strain norm, refined | Maximum absolute principal curvature, refined | Largest true Gram error at one quarter, one half, three quarters and the end of the prescribed turn |
|---|---:|---:|---:|---|
| mirror | 45 | 7.64156 | 2.51529 | 10.8444, 56.2206, 105.296, 139.699 |
| mirror | 50 | 6.82785 | 2.35667 | 6.90842, 35.5773, 72.4414, 82.4492 |
| free | 45 | 7.55061 | 2.36308 | 10.1361, 53.8395, 112.106, 164.355 |
| free | 50 | 7.26164 | 2.11319 | 6.51999, 35.4733, 82.7875, 93.7469 |

Final end-time relative entries were $(16.0826,11.2169,82.4492)$ and $(18.4018,13.7821,93.7469)$. Across both words and mouths the maximum error among positions and their full two-jets was below $9\times10^{-16}$. Final refined minimum supports were $1.3389,1.3459$, maximum radii $2.7683,2.7684$, and inward sampled radius-$.555$ ball penetrations $.01136,.00585$. The four-phase numbers are independent discretized samples. They rule out crediting either returned field with the requested motion.

Run 48786303607 completed mirror job 149987457698 and free job 149987457100. At its recorded revision, `.github/workflows/larger-6b811939-elliptical-shoulder-killing-elimination.yml` contains the complete `ELLIPSE_KILLING` producer, the original script restoration, checksum guards, both parameter words, and all environment pins.

| Word | Output | Bytes | SHA-256 |
|---|---|---:|---|
| mirror | ellipse-killing.json | 6410 | 9879d3a26e89d4e24c63fac0addca91d7e9311bedfd8d984e77076d4fd51daec |
| mirror | ellipse-killing.npz | 2308 | 26d6ee226e366778a1d9359148e404bfab70666fd265e606d30d1d6fb894f0a4 |
| free | ellipse-killing.json | 6399 | 766500876169b59b1d7f32051dacda8a172474fb1aeebfe61c0a1f5c311d062c |
| free | ellipse-killing.npz | 3570 | 4024a87bcbd8bfa1cff3e069d9107b453dd4ef7c175f51069b7a2647250addb6 |
