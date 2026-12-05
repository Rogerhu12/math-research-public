# R444. A quantified all-harmonic Dirichlet neighborhood on the original positive fourfold disk

Use the original R433 strictly positive disk \(0\le r\le1\), before flattening its outer collar. Write \(g=ds^2+r(s)^2\,d\theta^2\), \(s(0)=0\), \(S=s(1)\), and let \(z_0\) denote its exact height. For every smooth even fourfold boundary perturbation
\[
 h(\theta)=\sum_{j=4,8,\ldots}h_j\cos(j\theta),\qquad
 \sum_j j^2 |h_j|\le .006,                                                \tag{1}
\]
there is a unique strictly convex solution with \(|\nabla_g z|<1\) of
\[
 \det_g\nabla^2_g z=K_g(1-|\nabla_g z|^2),\qquad z|_{r=1}=z_0+h.          \tag{2}
\]
It gives an actual embedded positive disk on the original metric, with trivial spatial period, an umbilic pole and the prescribed physical height on its macroscopic boundary. In particular (1) includes both \(h=-10^{-5}\cos20\theta\) and \(h=-1.5\,10^{-5}\cos20\theta\). A single perturbation \(h\) may be fixed first and the all-mode R435 small-hole construction then gives an actual gripped disk with the same boundary height and outer metric. The boundary normal derivatives of the gripped disks converge to those of this very filled disk. The estimates below supply a coarse certified boundary interval; a particular computed high-frequency normal response needs more accurate enclosures.

## Smoothness of the R433 polar metric

For using the global smooth Dirichlet theorem it is enough to verify smoothness at the pole. In fact the chosen solution is real analytic there in Cartesian material coordinates. We detail the only resonant coefficient. Use the variables of [the R433 equations](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-polar.md),
\[
 x=\log r,\quad t=r^2,\quad p=f/r^4,\quad H=a/r,\quad v=rf'/f-4,
 \quad d=3+v,\quad k=4+v,\quad b=k/E-16.
\]
With \(G=b^2(1-16t^3p^2)-16tH^2(16-1/E)/E\) and
\(\Gamma=16d^2[(H/E)^2-t^2p^2b^2]/G\), the relevant exact equations are
\[
 (\log p)_x=v,\quad
 v_x=\frac{d}{-b}\left[(v(8+v)-16(E-1))/E+16t\Gamma\right],\quad
 (\log H)_x=\frac{16d^2(1/E-256t^3p^2)}{G}-1,\quad E_t=E\Gamma .
\]
All rational denominators at \(t=v=E-1=0\) are nonzero. The original estimates and [R439](../notes/2026-12-06-e68bc6c3-macroscopic-positive-boundary-response.md) give \(v,p-p_*,H-H_*,(E-1)/t-H_*^2=O(r^{1.9})\), and \(H_*,p_*>0\). The expression for \(v_x\) has linear term \(2v\). The order \(t\) contributions independent of \(v\) cancel since \(E-1=tH_*^2+O(r^{3.9})\) and \(\Gamma=H_*^2+O(r^{1.9})\). Thus \(v_x-2v=O(r^{3.8})\). Integrating the derivative of \(r^{-2}v\) in \(x\) gives a finite limit \(V_*\) and \(v=t(V_*+O(r^{1.8}))\).

Put \(V=v/t,\ A=(E-1)/t\), and \(J=(A-H^2)/t\). Now \(p_t,H_t\) are bounded directly by the equations; \(E_t=H^2+O(t)\) then gives \(A-H^2=O(t)\). Hence \(J\) is bounded. Substitute \(E=1+tH^2+t^2J,\ v=tV\) in the exact rational system. For \(X=(p,H,V)\) it has the form
\[
 X_t=F(t,X,J),\qquad
 tJ_t=-2J+B(t,X)+t L(t,X,J),                                              \tag{3}
\]
with analytic functions near each bounded range of \(J\) at \(t=0,\ X=X_*\). Indeed \(p_t=pV/2\); the numerator defining \(2tH_t\) vanishes at \(t=0\). The displayed formula for \(v_x\) gives \(2tV+O(t^2)\) identically for all arguments \(X,J\), so \(2t^2V_t=v_x-2tV\) extends analytically after division. Finally \(tJ_t=-2J-2HH_t+(E\Gamma-H^2)/t\); the last two terms at \(t=0\) are independent of \(J\), since \(J\) enters \(E\) at order \(t^2\). These observations prove (3) by analytic divisibility.


More explicitly the functions in (3) can be taken as follows. Evaluate all rational functions with \(\mathcal E=1+tH^2+t^2J,\ v=tV\) and put
\[
 D_v=\frac{d}{-b}\left[\frac{tV(8+tV)-16(\mathcal E-1)}{\mathcal E}
                        +16t\Gamma\right],\qquad
 B_H=\frac{16d^2(\mathcal E^{-1}-256t^3p^2)}G-1.
\]
Then
\[
 F=\left(pV/2,\ HB_H/(2t),\ (D_v-2tV)/(2t^2)\right),\quad
 B_D(t,X,J)=\frac{\mathcal E\Gamma-H^2-H^2 B_H}{t},
\]
\[
 B(t,X)=B_D(t,X,0),\qquad
 L(t,X,J)=[B_D(t,X,J)-B_D(t,X,0)]/t .
\]
At \(t=0\), \(G=144,\ b=-12,\ d=3,\ \Gamma=H^2,\ B_H=0\). The coefficient of \(t\) in \(D_v\) equals \((3/12)(8V-16H^2+16H^2)=2V\). Taylor division thus removes both powers in its third component, and one power in each of the other displayed quotients where needed. Every dependence of \(\mathcal E,\Gamma,B_H\) on \(J\) costs \(t^2\); after the division defining \(B_D\) the difference in its last argument is still divisible by \(t\). The denominators stay bounded away from zero on a common complex neighborhood of the limiting real data.

A bounded solution of the second equation satisfies
\[
 J(t)=\int_0^1 \xi\{B(t\xi,X(t\xi))+t\xi L(t\xi,X(t\xi),J(t\xi))\}\,d\xi .
\]
Consequently \(J\to B(0,X_*)/2\). This equation and \(X=X_*+\int_0^t F\) have a unique bounded solution on a short real interval and a holomorphic solution on a small complex disk, by the same integral contraction. In the norm \(\|\Delta X\|+c\|\Delta J\|\), the zero-order dependence of the right side for \(J\) on \(X\) costs \(c\,\mathrm{Lip}(B)/2\); choose \(c\) small first. Every other difference costs the disk radius times a bounded constant depending on \(c\). On a sufficiently small closed ball about the limiting data the integral map preserves the ball and contracts. Real uniqueness identifies the analytic germ with the R433 solution. Hence \(p,H,E\) are analytic in \(t\); \(h_{\rm radial,t}=H/2\), and \(r^4\cos4\theta\) is a Cartesian polynomial. The Cartesian metric \(g_{ij}=\delta_{ij}+[(E-1)/t]x_i x_j\) and height \(z_0\) extend analytically across the pole.

## Global subsolution and supersolution

Write \(u=r_s\). The certified original positive disk has \(K>.4168,\ N_z>.381\), and \(k_*<2.361\) by [R433](R433-an-exact-macroscopic-fourfold-polar-disk-with-an-umbilic-pole.md) and [R437 §1](R437-radius-0185-normal-balls-on-the-macroscopic-gripped-disk.md). Its second form is positive and \(\nabla^2 z_0=N_z\mathrm{II}\). Thus
\[
 \nabla^2 z_0\ge m g,\quad m=.067,\qquad |\nabla z_0|<.925,\qquad
 K<5.58,\qquad (z_0)_s\ge ms .
\]
The last inequality is along the radial geodesic starting at the critical pole. Since \(r_{ss}=-Kr\), \(u\) decreases from 1 to \(1/\sqrt{3.4}\); therefore \(r\le s\le\sqrt{3.4}\,r\) and \(.542<su/r\le1\).

Extend the height perturbation by \(\eta=\sum_j h_j r^j\cos j\theta\), harmonic in ordinary material Cartesian coordinates. Smoothness follows from that of the boundary. We have \(\sum j|h_j|\le.0015\). The gradient norm of each unscaled mode is at most \(j r^{j-1}\) since \(u\le1\). Its three Hessian entries in the orthonormal material frame are
\[
 j r^{j-2}[(j-1)u^2-Kr^2]\cos j\theta,\quad
 -j(j-1)u r^{j-2}\sin j\theta,\quad
 -j(j-u^2)r^{j-2}\cos j\theta .
\]
Consequently \(|\nabla\eta|\le.0015r^3\); the largest absolute Hessian row sum is bounded by \(r^2(2\sum j^2|h_j|+3.58\sum j|h_j|)\le.01737r^2\).

Put \(\psi=(s^2-S^2)/2\), \(c=.035\). Its Hessian has diagonal entries \(1,su/r\), so the two functions \(z_-=z_0+\eta+c\psi,\ z_+=z_0+\eta-c\psi\) share the requested boundary data and satisfy \(z_-\le z_+\). Relative to \(\nabla^2z_0\), the lower barrier increases the Hessian by at least \((.035\cdot.542-.01737)g=.0016g\); the upper barrier decreases it by at least the same amount. Both Hessians are positive since \(.067-.035-.01737>0\). All barrier gradients have norm less than \(.925+.035\sqrt{3.4}+.0015<.992\).

For the lower barrier, expansion of the squared gradient and the bound \(r^3\le s^2\) give
\[
 |\nabla z_-|^2-|\nabla z_0|^2\ge(2cm-2(.925)(.0015))s^2\ge0 .
\]
For the upper barrier, \(r^3\le s\) also gives
\[
 |\nabla z_+|^2-|\nabla z_0|^2
 \le[-2cm+2(.925)(.0015)+(c+.0015)^2]s^2\le0 .
\]
These gradient signs and the strict Hessian ordering prove the subsolution and supersolution inequalities for (2).

Extend \(1-|p|^2\) outside \(|p|\le .993\) to a smooth globally positive radial function of \(p\). It agrees with the original function for both barriers. The actual polar ODE at radius one is ordinary analytic with nonzero denominators; its metric extends a short distance to either side there. The disk is therefore the compact closure of a smooth domain in a smooth Riemannian manifold. Its boundary datum is smooth. The extended right-hand side is smooth and positive on the whole tangent bundle over this closure and independent of the height variable. On a smooth compact Riemannian domain, a strictly locally convex subsolution of \(\det_g\nabla^2 z=\Psi(x,z,\nabla z)>0\) with the proposed Dirichlet values gives a smooth strictly locally convex solution; uniqueness holds for \(\Psi_z\ge0\). Apply [Bo Guan, *Transactions of the AMS* 350 (1998), Theorem 5.1](https://people.math.osu.edu/guan.19/Papers/guan1998a-tams.pdf#page=13) to this extended equation. Comparison gives \(z_-\le z\le z_+\). At the boundary all three have the same tangential derivative and the outward radial derivative of \(z\) lies between those of the barriers. Therefore its full gradient has norm \(<.992\) there. A nonzero maximum of the gradient norm of a strictly convex smooth function cannot lie in the interior, because its squared norm increases in its own gradient direction. The solution thus satisfies the original equation everywhere. Any other strictly convex spacelike solution obeys the same comparison with the barriers directly for the original equation, and the same bound, so uniqueness also holds for (2).

## Spatial development and the fixed gripped port

By uniqueness, \(z\) has the even fourfold symmetry. The metric \(g-dz^2\) is positive, and its curvature vanishes by (2) (the Darboux curvature identity). A simply connected disk with this flat metric develops as a single-valued local isometry \(\pi\) to a plane; \(X=(\pi,z)\) then has exactly the original first form and the positive vertical normal \(n=\sqrt{1-|\nabla z|^2}\). To verify global embeddedness, orient \(e_s,e_\theta,N\) positively. At \(r=1\) write \(C={\rm II}(e_\theta,e_\theta)>0\). The signed curvature numerator of the projected boundary is
\[
 e_z\cdot(X_\theta\times X_{\theta\theta})
   =r^2 u n+r^3 C z_s>0 .
\]
Indeed \(z_s\ge(z_+)_s\ge(.067-.035)S-.0015>0\) there. Orienting the development positively makes the signed boundary turn \(2\pi\) by Gauss–Bonnet for the flat disk. A regular plane loop of positive curvature and turning number one is a convex Jordan curve. The local positive Jacobian and its boundary degree imply that \(\pi\) covers its convex interior exactly once, and no exterior point. Interior preimages of a boundary point are excluded by openness. This proves that \(X\) is an embedded disk.

At the pole, symmetry gives \(dz=0\) and \(\nabla^2 z=cg\). Strict convexity and (2) fix \(c=\sqrt{K(0)}=H_*\) independently of \(h\). The cubic tensor vanishes under the material half turn. Hence \(z=z(0)+H_* r^2/2+O(r^4)\) in the original material Cartesian coordinates with the differentiated smooth remainders. For each fixed \(h\), apply the [R435 shrinking-hole and temperate sleeve proof](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md) with this function as the exterior reference and with its prescribed outer height fixed. Here are the dependencies of that application. The normalized switching error on the annulus \(r\asymp\rho\) is \(O(\rho^2)\) by this Taylor formula for \(z\) and the same order for the material metric coefficients after subtracting their common polar terms. On the large exterior subset the true positive Jacobi equation of this *new* solution is uniformly elliptic, since both its Hessian and \(1-|\nabla z|^2\) are strictly positive on a compact disk. Its fixed zero-Dirichlet inverse exists by the maximum principle and elliptic Dirichlet theory. Its coefficients still tend to \(H_* I\) at the pole, giving the same small-scale exterior control in the [nonlinear hole estimate](../notes/2026-12-06-e68bc6c3-nonlinear-exterior-hole-response.md); the constants on fixed outside bands may depend on \(h\). The inner reference and its positive sleeve are chosen with this same \(H_*\), so the limiting full matching operator in the [temperate sleeve proof](../notes/2026-12-06-e68bc6c3-temperate-positive-sleeve-hole.md) is unchanged. The full nonconstant seam residual tends to zero and the independent scalar flux selects the period just as there. The resulting actual gripped disks have the requested outer height and converge with both boundary curvature traces, in every fixed finite smooth boundary norm, to this filled disk as \(\rho\) tends to zero. The positively developed outer boundary of this fixed disk is strictly convex, so that property persists under the small-hole correction; positive Jacobian and its boundary degree again give embeddedness. For trigonometric \(h\) the data are analytic at the outer circle. This result assigns no numerical value to its entire physical output \((C,M)\) on a later negative cut.

## A residual test for the physical boundary data

The elementary barriers also give a pointwise error test for a computed trial on this fixed disk. Suppose a smooth strictly convex \(\widetilde z\) has the very same Dirichlet values. Let \({\cal F}(v)=\det_g\nabla^2v-K(1-|\nabla v|^2)\). Direct expansion in dimension two gives
\[
 {\cal F}(\widetilde z\pm d\psi)={\cal F}(\widetilde z)\pm d A+d^2 D,\quad
 A=\operatorname{cof}_g(\nabla^2\widetilde z):\nabla^2\psi
       +2K s\,\partial_s\widetilde z,\quad
 D=\det_g\nabla^2\psi+K s^2 .
\]
If \(A\ge A_0>0\), \(D\le D_0\), \(\|{\cal F}(\widetilde z)\|_\infty\le dA_0-d^2D_0\), and \(\widetilde z\pm d\psi\) are strictly convex with gradient norm below one, they are ordered barriers. Comparison gives the pointwise enclosure \(|z_s-\widetilde z_s|\le dS\) on the whole rim. Thus the physical angular normal curvature
\[
 C=\frac{z_{\theta\theta}+ru\,z_s}{r^2\sqrt{1-z_s^2-(z_\theta/r)^2}}
\]
is enclosed from a scalar residual and known tangential data. For the mixed row set \(q=z_\theta/r\), \(D_\theta^*=\sqrt{1-q^2}\), \(n=\sqrt{(D_\theta^*)^2-z_s^2}\). The exact boundary identity is
\[
 rM=\partial_\theta\arcsin(z_s/D_\theta^*)
       +\frac{z_s\,\partial_\theta D_\theta^*}{D_\theta^* n}
       -\frac{u z_\theta}{r n}.
\]
Consequently the same pointwise enclosure of \(z_s\) controls both the entire primitive and each fixed Fourier row of \(M\) by integration by parts, as long as the resulting interval for \(n\) stays positive. A strong bound on \(M\) itself requires angular derivative control. A gripped disk may then be chosen sufficiently close at this fixed outer circle to preserve any such strict estimates. The candidate numerical screens would still have to certify the complete trial residual and any subsequent physical transport and boundary matching. The construction in this result stops at the outer circle of a disk.
