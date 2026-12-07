# A finite displacement identity at a horizontal circle

The complete thick two-branch Sturm construction already exists in [R1367](../../visible-flex-larger-amplitude/results/R1367-a-thick-analytic-torus-with-a-validated-two-sided-infinitesimal-isometry.md). It gives a two-sided analytic infinitesimal bending, with no flat shelf. [R9006](../../visible-flexible-closed-surface/results/R9006-turning-ring-second-variation-obstruction.md) proves the obstruction to a twice time-differentiable fixed-metric path with finite angular spectrum. The following exact identity gives that obstruction for limits of normalized finite displacements, with arbitrary spatial $C^2$ angular dependence. No numerical shooting enters the proof.

Use the radius as coordinate near a simple horizontal tangent of a rotating meridian. Write $F(r,\phi)=r e_r(\phi)+z(r)e_z$, with $z'(r_*)=0$, $z''(r_*)\ne0$. For any $C^2$ isometric immersion $Y$ of this annulus with the **same** registered metric as $F$, put $D=Y-F$. At $r_*$,
$$
\int_0^{2\pi}\left[|D_r|^2-\partial_r\left(\frac{|D_\phi|^2}{r}\right)\right]d\phi=0. \tag{1}
$$
Indeed $2F_r\cdot D_r=-|D_r|^2$ and $2F_\phi\cdot D_\phi=-|D_\phi|^2$. Integrate the second equation after dividing by $r$ and differentiating in $r$. Its linear part equals $2\int e_r\cdot D_r$ by periodic integration by parts, which is the first equation's linear part at the horizontal circle. The partial radial derivative uses the metric equation on a neighborhood.

Suppose $\alpha_j\to0$, $Y_j$ are genuine same-metric immersions, and $(Y_j-F)/\alpha_j$ converges in spatial $C^2$ to $V$. Then $V$ is an infinitesimal isometry and it satisfies (1) with $D$ replaced by $V$ by homogeneity. In particular this applies at a one-sided differentiability time into $C^2$, regardless of whether an acceleration exists. It also applies after composing $Y_j$ by rigid motions whose first-order terms remove an ambient infinitesimal velocity.

Write $V=U e_r+W e_\phi+h e_z$. Linearizing the three metric coefficients gives
$$
W_\phi=-U,\qquad U_r+z'h_r=0,\qquad rW_r+U_\phi-W+z'h_\phi=0.
$$
It follows that $(1+\partial_\phi^2)U+z'(rh_r+h_{\phi\phi})=0$. At $r_*$, $U_r=0$ and $(1+\partial_\phi^2)U=0$. Differentiating the last identity in $r$ in the sense of angular distributions gives $r_*h_r=-h_{\phi\phi}$ there. Equivalently one can differentiate its pairing with each smooth periodic test function. This step uses the nonzero value of $z''$ and needs no third spatial derivative of $V$.

On that circle the in-plane values $U,W$ consist of a horizontal translation and an axial rotation. Subtract them, together with the corresponding rigid changes of the nearby immersions. The equations above then give $U=W=U_r=W_r=0$ on the circle. In (1) only the vertical component remains. Integration by parts yields
$$
0=\frac{1}{r_*^2}\int_0^{2\pi}\big(h_\phi^2-h_{\phi\phi}^2\big)\,d\phi.
$$
For an $H^2$ periodic function every harmonic $m\ge2$ contributes a strictly negative multiple of its squared Fourier amplitude. Orthogonality or Parseval thus kills *every* such amplitude. This uses no finite cutoff. Equation (1) also covers any material-registration-preserving true secant sequence with the stated convergence.

For any fixed $m\ge2$ the radial graph equations on each adjacent branch give $r p_{zz}+(m^2-1)r_{zz}p=0$, where the harmonic radial velocity is $-mp$. At the horizontal circle $p=0$ and its radial derivative vanishes. With $x=|z-z_*|$, smoothness and $z''(r_*)\ne0$ imply $p=O(x)$, $r_z=O(x^{-1/2})$, $r_{zz}=O(x^{-3/2})$. The angular mixed equation $mh=r p_z+(m^2-1)r_z p$ consequently gives $p_z\to0$ in that mode. If $M(\eta)=\sup_{0<x\le\eta}|p(x)|/x$, the ODE gives $|p_{xx}|\le C M(\eta)x^{-1/2}$. Two integrations from zero yield $M(\eta)\le C'\sqrt\eta\,M(\eta)$, hence $p$ vanishes on a neighborhood. Ordinary uniqueness propagates this along each regular graph branch. The low modes are the rigid motions as shown in R9006. In particular the validated nonambient mode of R1367 cannot arise as such a secant limit. Families merely continuous in the spatial $C^2$ topology need not supply a nonzero convergent normalized secant, so this argument alone leaves that case open.

Separately, the full rank analysis for compact exact single-frequency paths $X+A\cos t+B\sin t$ is already recorded in [R1264](../../visible-flex-larger-amplitude/results/R1264-every-exact-single-frequency-circle-pencil-on-a-closed-surface-is-a-rigid-movie.md).
