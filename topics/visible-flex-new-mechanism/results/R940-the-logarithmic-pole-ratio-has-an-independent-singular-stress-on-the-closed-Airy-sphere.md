# The logarithmic pole ratio has an independent singular stress on the closed Airy sphere

**Proved.** At any sufficiently small fixed nonzero amplitude of the [closed Airy sphere with a fractional pole](./R940-the-closed-Airy-sphere-admits-a-common-static-right-inverse-of-single-exponential-phase-cost.md) the simultaneous phase differential admits a **third** row. Besides the angular compatibility and optical length rows prescribe the change of the logarithm of the ratio of the two principal curvatures at the north pole. Use static metric variations supported off the pole in the positive side, reflected to the south. Every finite even-frequency table for all three rows is attained by changing the meridian-meridian entry alone on the prepared positive band. The angular mean must be zero and the **other two means are independent**. The new row together with the phase normalization allows fixing the entire polar second form in a rotating frame. These are linear assertions.

Use geodesic Cartesian coordinates in oriented principal axes, with the positive normal differential convention for $B$. Write
$$
 A=B(0)=\operatorname{diag}(\lambda_1,\lambda_2),\quad
 \lambda_1>\lambda_2>0,\quad s=\tfrac12(\sqrt{\lambda_1}+\sqrt{\lambda_2}),
 \quad\mu=\frac{\sqrt{\lambda_1}-\sqrt{\lambda_2}}{2s},
 \quad Z=\sqrt{\lambda_1}\,x_1+i\sqrt{\lambda_2}\,x_2 .
$$
On a punctured disk the stress for the new row, with north-half normalization and density relative to $dx_1dx_2$, is
$$
 T(x)= T_0(x)+O(r^{-2}),\qquad
 T_0(x)=\frac{1}{2\pi\sqrt{\det A}}\operatorname{cof}
                            D^2\operatorname{Re}(Z^{-2}),\qquad r=|x| . \tag{1}
$$
The error estimate holds after every fixed number of $r\partial_r,\partial_\theta$ derivatives. With the convention of taking the $e^{2im\theta}$ coefficient, $m\ge1$,
$$
 \big(T_0:dr^2\big)_{2m}
       =-\frac{(4m^2+2)m(-\mu)^{m-1}}{4\pi\sqrt{\det A}\,s^2}\ r^{-4}.     \tag{2}
$$
The other two regular stresses in the [two-row result](./R940-two-independent-stresses-control-both-the-optical-and-geometric-rows-at-every-nonzero-even-phase-mode.md) are bounded at the pole. In particular no subtraction of those rows can remove this singularity.

## Definition on the actual closed differential

For a metric variation $h$ supported on a compact annulus away from the pole in the positive side take its angularly even, half-turn invariant projection. Use the actual even inverse with zero auxiliary forcing, including the solution on the polar disk. Write $\dot B$ for the second form variation in fixed material coordinates. The functional is
$$
                 {\cal T}(h)=\dot B_{11}(0)/\lambda_1-
                                     \dot B_{22}(0)/\lambda_2 .          \tag{3}
$$
It is well defined by the nonzero cubic coefficient and terminal inverse in the fractional pole proof. For the odd component a solution, when compatible, gives only an off-diagonal entry at the pole by reflection. Thus (3) is exactly the eigenvalue ratio differential even for the full input once the angular row is met. An infinitesimal change of phase adds a multiple of $\mathcal L_{\partial_\theta} B$ there. This has off-diagonal entry of magnitude $\lambda_1-\lambda_2$ and zero diagonal, so we can set the off-diagonal entry separately. The determinant at the pole already has zero variation by Gauss for the given supports. Hence enforcing (3) equal to zero and choosing this phase fixes both eigenvalues and axes to first order. The parameter $\mu$ has differential $(1-\mu^2){\cal T}/4$.

On compact annuli in either open chart away from the strip-disk join, (3) is bounded by $C\|h\|_{C^{30}}$. Indeed the inhomogeneous solves used for (6) of the fractional pole result give this bound at fixed amplitude. Evaluation at zero just takes the constant tensor of the polar solution, bounded in its weighted norm. Compactly supported displacements on these annuli pair to zero, by even uniqueness applied to their symmetrizations. Thus the representing distribution is an even stress, divergence free and annihilating $B$. The elliptic bootstrapping argument of the two-row proof gives local $L^2$ and then interior regularity. We treat continuation through the join separately below.

## Reduction to a planar singular integral

Let $h$ have support $R<r<2R$ and denote $H(X)=h(RX)$ in Cartesian components, without rescaling the entries. Use (8),(9) of the fractional pole proof on a fixed small disk. In particular
$$
 \nabla_i W_j+\nabla_j W_i+2wB_{ij}=h_{ij},\qquad
 \|W\|_{H^1}+\|w\|_2\le C R\|H\|_2 .                                   \tag{4}
$$
We can project the input to the even half-turn symmetries and impose the same symmetries on the solution. The leading term in (1) has these symmetries. The field $dX_{\rm surf}\,g^{-1}W+wN$ localized by a fixed cutoff equal to one near zero leaves a residual metric input on a fixed cutoff annulus with $C^{30}$ norm at most $CR\|H\|_2$, by homogeneous interior estimates there. Its contribution to (3) is $O(R\|H\|_2)$. Admissibility of the subtracted solution on the full disk, including its homogeneous polar behavior, follows as in the cutoff argument in that proof.

For the local field at the pole the variation of the normal differential form is
$$
              \mathcal L_{g^{-1}W}B+wBg^{-1}B-\nabla^2w.
$$
This follows by differentiating the unit normal, whose normal-displacement variation is $-\nabla w$, and adding the tangential Lie derivative. The covector $W$ vanishes at zero by half-turn symmetry, and $\partial_i W_i(0)=-w(0)\lambda_i$ by (4), with no sum. Its contribution to (3) equals
$$
          -D:D^2 w(0)-(\lambda_1-\lambda_2)w(0),\qquad
             D=\operatorname{diag}(1/\lambda_1,-1/\lambda_2).            \tag{5}
$$

Choose a radial cutoff $\chi$ supported inside the fixed disk and one on a smaller fixed disk. In the planar constant-coefficient strain equation the field $(\chi W,\chi w)$ has right side $h+E$, with
$$
 E_{ij}=2\chi\Gamma^k_{ij}W_k+2\chi(A-B)_{ij}w+
                          (\partial_i\chi)W_j+(\partial_j\chi)W_i .
$$
For symmetric $P$ use $\mathcal C P=\partial_{22}P_{11}+\partial_{11}P_{22}-2\partial_{12}P_{12}$. It annihilates the flat symmetric gradient. Consequently
$$
          \chi w=\tfrac12 G*\mathcal C(h+E),\qquad
          G(x)=\frac{\log|Z|}{2\pi\sqrt{\det A}}.                        \tag{6}
$$
Indeed $G$ is the fundamental solution of $\lambda_2\partial_{11}+\lambda_1\partial_{22}$ by the indicated diagonal change of variables. The identity follows by convolution on compactly supported fields.

Normalize $\|H\|_2=1$. On each centered annulus with radii comparable to $b$ we have $\|W\|_2\le C b R$ by angular Poincaré on the odd Cartesian components and (4). Since $\Gamma=O(r)$ and $B-A=O(r^2)$ by symmetry and polar regularity, $\|E\|_2\le C b^2 R$ there, including the fixed cutoff support with a changed constant. On $|X|<3/4$, the scaled fields $W(RX)/R,w(RX)$ solve the homogeneous system and are bounded in $C^{3,\nu},C^{2,\nu}$ on $|X|\le1/2$, for some $\nu>0$, by (4) and the interior estimate for (8) in the fractional pole proof. The $L^2$ start for $W(RX)/R$ follows by the same Poincaré bound. Hence $w(0)=O(1)$ and $E(RX)=O(R^2)$ in $C^{2,\nu}$ there. A smooth localization to $r<R/2$ equal to one on $r<R/4$ contributes $O(1)$ to the Hessian of $G*\mathcal C E$ at zero. This follows by scaling and the order-zero Hölder estimate for the second derivatives of the logarithmic potential applied to two derivatives of the scaled error. Directly, its Hessian kernel off zero is homogeneous of degree $-2$ with circular mean zero by the divergence theorem on annuli, so subtract the value at zero and bound the possible delta term by the same norm. The remaining annuli $b\gtrsim R$ contribute at most $C b^{-3} b^2 R$ each, by the $L^2$ norm of the fourth derivatives of $G$ there. Their dyadic sum is bounded independently of $R$.

For the $h$ term in (6), $D:D^2G= -2\operatorname{Re}(Z^{-2})/(2\pi\sqrt{\det A})$ off zero. Substituting in (5) and integrating by parts gives precisely the leading tensor of (1). All remaining terms are bounded by $C\|H\|_2$. Hence
$$
          \|T(R\,\cdot)-T_0(R\,\cdot)\|_{L^2(1<|X|<2)}\le C R^{-2}.      \tag{7}
$$
Both tensors satisfy homogeneous stress equations on punctured disks, $T$ for $(g,B)$ in density form and $T_0$ for $(I,A)$. For the latter use divergence of the cofactor Hessian and $\operatorname{cof} A:D^2\operatorname{Re}(Z^{-2})=0$. On fixed rescaled annuli the difference of these systems' coefficients is $O(R^2)$ with any fixed number of derivatives, including $R\Gamma$. This follows for $B$ by its $C^{2,\nu}$ bound, evenness, and iteration of the rescaled Codazzi interior estimate with the smooth scaled metric and curvature expansions. Thus $R^2(T(RX)-T_0(RX))$ satisfies the elliptic system with bounded smooth sources of all fixed orders: the algebraic defect has this bound and elimination differentiates it only once. Apply the local estimates on slightly smaller annuli to (7). This proves (1) in the asserted norms.

In the radial component the cofactor is the ordinary tangential Hessian, which on this degree $-2$ function is $r^{-2}(\partial_\theta^2-2)$. Expand
$$
             Z^{-2}=(sr)^{-2}e^{-2i\theta}(1+\mu e^{-2i\theta})^{-2}.
$$
Taking the real part supplies the factor $1/2$ on the positive frequencies and proves (2).

## Independence across the terminal circle

We justify propagation from the punctured disk to the prepared annulus of the positive strip. The background is smooth to high finite order separately up to the two sides of the terminal circle. In meridian arclength $v$ the metric $dv^2+R_g(v)^2d\theta^2$ is $C^2$ across it: $K$ is continuous by matching $f,f',f''$ and $R_g''=-K R_g$. The positive $B$ matches continuously, with bounded one-sided derivatives and the required angular derivatives matching, by the terminal equations. In particular the principal coefficients are Lipschitz with the same control after the few angular differentiations needed below. In these coordinates $B_{\theta\theta}$ has continuous first meridian derivative by Codazzi. There is no need to match derivatives of curvature there.

Here is an extension argument through that circle for either even row. On a small **full** cylinder about it solve (4) locally with an $L^2$ to $H^1\times L^2$ bound. To see this, use the angular length coordinate at the join, rescale both coordinates by the half-width $d$, and divide the covector components by $d$. Eliminate $w$ by the angular equation. The resulting two-by-two first-order system has coefficients close in supremum to a constant elliptic system, by taking the amplitude and $d$ small about the rotational reference. The lower terms have an additional factor $d$. A right inverse of the frozen operator with uniform bound is obtained by extending the sources to a larger strip antiperiodically in the rescaled meridian variable, periodically in angle. The meridian frequencies have a fixed positive gap from zero and the symbol inverse is bounded by the reciprocal frequency norm times a fixed constant. Restrict back and sum the Neumann series as in (8) of the fractional pole proof. Symmetrize this solver. Fix the width from now on.

For inputs in a smaller central cylinder cut off the local solution in the meridian variable as in (9) there. The remaining input $-d\chi\otimes W-W\otimes d\chi$ is now on two fixed annuli off the join. Its row is bounded by the $L^2$ norm of the original input since homogeneous interior estimates on the cutoff supports give the required finite norms. For a smooth input vanishing near the join this prescription agrees with the original row. In fact the cutoff field induces the subtracted metric variation and has zero optical and polar responses. We give the transmission detail for using uniqueness here.

In an open interval about the join where the local strain is zero, $W$ and its angular derivatives have local $H^1$ bounds by the first-order system, using angular difference quotients with interior cutoffs successively. Its meridian derivative is expressed continuously by its angular derivative and the undifferentiated field. More explicitly the $H^1$ bounds for several angular derivatives give their continuity by one-dimensional Sobolev embedding in each variable in turn. The angular equation then expresses $w$ using only $W,\partial_\theta W$, the connection and $B_{\theta\theta}$. These give continuity of $w,\partial_v w$ with angular derivatives by the regularity just noted. Thus the angular and mixed second-form variations in the formula preceding (5) match continuously: the needed meridian derivatives of $B_{\theta\theta},B_{v\theta}$ are continuous by the two Codazzi equations. The remaining entry matches by linearized Gauss, since $B_{\theta\theta}>0$. This proves the required homogeneous transmission of the displacement solution. It vanishes near the waist and pole, so the even uniqueness applies.

For general $L^2$ inputs the cutoff prescription therefore extends both stresses through the circle. It annihilates compactly supported displacement tests on the smaller cylinder, since the difference of the test field and the cut-off solver induces exactly the remaining variation and is homogeneous in the central cylinder. The same transmission argument applies to this difference. Thus the extended stresses satisfy the weak homogeneous equations. They are locally $H^1$ in the two independent components by ellipticity and the Lipschitz mollifier estimate of the two-row proof. The continuation argument in its last section applies here too: the diagonalization has Lipschitz coefficients, and in the commutator of the skew fields there only first meridian derivatives of the coefficients and their first angular derivatives are needed, together with bounded pure angular derivatives. The integration by parts holds by approximation on $H^1$ tests, with no singular term from the join. This gives propagation of zero in either direction on every compact subcylinder of the punctured positive side.

If the two even rows were dependent in any open subband, their vanishing combination would thus vanish into the punctured polar disk. The new row has a nonzero singularity by (1),(2) while the optical row has a regular extension there. The latter is nonzero by the fractional pole result. Hence both coefficients must vanish. The odd angular row is independent by parity and its own nonvanishing.

Finally use the [two-sheet projection proof](./R940-static-material-controls-detect-every-nonzero-phase-mode-of-each-visible-stress-on-the-exact-Airy-sphere.md) on the prepared band. For any nonzero frequency a dependence of the three projected meridian entries would make the corresponding complex linear combination a stress invisible in that frequency, hence zero on the band. For frequency zero the same conclusion for the two even rows follows from the angular mean argument at the end of the two-row proof. Thus the prescribed finite lists are solved by smooth radial tests times the respective angular harmonics, with conjugate terms for real data. The base angular shifts give exactly the stated phase coefficients. This proves the finite assertions. The real remainder bound (1) alone does not imply the sharp exponential cost for the new row on polynomially shrinking annuli.
