# A second-order test for breaking a meridian reflection at fixed metric and fixed cap traces

Consider a smooth circular annulus with metric \(dt^2+p(t)^2du^2\), \(p>0\), and \(u\) of period \(2\pi\). In the ordered orthonormal frame \((p^{-1}\partial_u,\partial_t)\) write its proposed shape matrix as \(S=\left(\begin{smallmatrix}\ell&m\\m&n\end{smallmatrix}\right)\). Assume \(S\) satisfies Codazzi, is invariant under the reflection \(u\mapsto-u\) as a tensor, and is invariant under the half turn \(u\mapsto u+\pi\). Its Gauss error is
\[
 E=\det S+p''/p.
\]
The conclusion below concerns the full angular Gauss equation on the annulus. The proposed field need not satisfy this equation. Both ends and the chosen cap can be held fixed.

## The exact criterion

Let \(H_a\), \(1\le a\le d\), be real symmetric Codazzi tensors for the same metric, vanishing on open neighborhoods of both ends, invariant under the half turn and changing sign as tensors under the meridian reflection. Let \(w\) be a fixed positive even angular weight, with any radial density. Write \(\langle f,g\rangle_w=\int f g\,w\), using the real pairing. The argument also holds separately for any fixed weighted sample measure invariant under reflection. For \(H(z)=\sum z_a H_a\) set
\[
 C_a=\operatorname{cof}(S):H_a,\qquad
 Q_{ab}=\tfrac12\big[\det(H_a+H_b)-\det H_a-\det H_b\big],\qquad
 A_{ab}=\langle C_a,C_b\rangle_w+2\langle E,Q_{ab}\rangle_w .
\]
Here \(Q_{aa}=\det H_a\). For every real \(s,z\),
\[
 \|\det(S+sH(z))+p''/p\|_w^2
 =\|E\|_w^2+s^2z^\mathsf TA z+s^4\|\det H(z)\|_w^2. \tag{1}
\]
Indeed the linear determinant coefficient is \(C(z)=\operatorname{cof}(S):H(z)\), an odd scalar, whereas \(E,\det H(z)\) are even. The linear and cubic cross terms integrate to zero. Codazzi is linear in the tensor at fixed metric, so all these perturbations still satisfy both Codazzi equations and have exactly the original traces on both collars.

In this entire linear space a decrease at some finite amplitude exists **if and only if** \(A\) has a negative direction. If \(\alpha=z^\mathsf TA z<0\), then \(q=\|\det H(z)\|_w^2>0\), since \(q=0\) would give \(\alpha=\|C(z)\|_w^2\ge0\). The best amplitudes on this line are \(s=\pm\sqrt{-\alpha/(2q)}\), giving an improvement \(\alpha^2/(4q)\). The two perturbed tensors are related by reflection. If \(A\) is positive semidefinite, even arbitrarily large amplitudes in this entire space fail to decrease the weighted squared error. A negative-direction witness uses a single evaluation \(z^\mathsf TA z<0\). A floating least eigenvalue or a finite measure must retain its corresponding numerical scope. A sufficiently small nonzero amplitude in a negative direction preserves any existing strict open conditions on \(S\). The formula does not furnish such conditions if they fail at the starting field.

## Explicit interior directions with both ends unchanged

Put \(v=p'\), \(g=v/p\), \(L=p\ell,\ M=p^2m\). For a nonzero even signed frequency \(k\) the two Codazzi equations are equivalent to
\[
 M'=ikpn,\qquad
 \left(L-\frac{g M}{ik}\right)'=\frac{i}{k}H_kM,\qquad
 H_k=\frac{k^2}{p^2}+g'.
\]
This follows by substituting \(L'=ikM/p^2+vn\). Choose a real smooth amplitude \(B\) supported in an open subinterval \(I\) compactly contained in the bridge, with \(\int_I H_k B=0\). Starting with zero tensor on its left, take the real parts of the three coefficients below multiplied by \(e^{iku}\):
\[
 \delta m_k=B/p^2,\qquad
 \delta n_k=B'/(ikp),\qquad
 \delta\ell_k=\frac{i}{kp}\left(\int_{-\infty}^t H_k B-gB\right).
\]
Thus \(\delta m\) is even and \(\delta \ell,\delta n\) are odd. These are precisely the required tensor parity signs because angular reflection reverses the first frame vector. The zero moment, compact support and the formulas imply that all three components vanish outside \(I\). If \(H_k\) is nonzero somewhere in \(I\), fix \(\phi\ge0\) supported there with \(\int\phi H_k^2>0\). For any compactly supported seed \(b\) use
\[
 B=b-\phi H_k\frac{\int H_k b}{\int\phi H_k^2}.
\]
If \(H_k=0\) throughout \(I\), the moment condition is automatic. All integrals and derivatives refer to the actual fixed \(p\). Finite interpolations of an archived \(p,L,M,n\) must be identified as such. Calling an interpolated base Codazzi requires verifying or reconstructing its base fields by the same Codazzi equations.

## Relation to a closed carrier

The half turn can still remove the first spherical Robin harmonic. The upper and lower halves can still be related by reflection in the horizontal waist plane. The desired intrinsic circle is fixed by the metric \(dt^2+p^2du^2\), independently of an additional meridian reflection of the second form. The unchanged open neighborhoods are sufficient for carrying previously specified endpoint shapes, including a rigidly moving mark whenever the material trajectory stays inside its qualifying open patch. For an exact Gauss solution, a registered periodic initial circle fixes the annular Euclidean holonomy as in the [free-meridian theorem](a-free-meridian-volterra-chart-eliminates-the-whole-angular-mean-gauss-and-selects-its-positive-cap.md). With nonzero Gauss error the integrated position and frame must still be checked on independent paths.

In the [free-meridian chart](a-free-meridian-volterra-chart-eliminates-the-whole-angular-mean-gauss-and-selects-its-positive-cap.md) the radius \(p\) is determined by the angular mean Gauss equation. Holding a shot's \(p\) fixed in (1) generally changes the angular mean by \(s^2\langle\det H(z)\rangle_u\), even when its starting mean Gauss error is exactly zero. Equation (1) includes that change in the full error. If the mean must remain exactly zero at every radius at fixed \(p\), the extra condition \(\langle\det H(z)\rangle_u(t)=0\) at every radius is necessary and sufficient for the perturbation of a mean-exact base. Reintegrating a moving meridian requires recomputing the actual new metric, its endpoint traces, sphere and remaining Gauss error. The fixed-metric quartic need not be the moving-meridian objective.

The additional mean at fixed \(p\) has its own signed global identity. For one of the real amplitudes above put \(I_k(t)=\int_{-\infty}^t H_kB_k\). The real sine signs are \(\delta\ell_k=-(I_k-gB_k)\sin(ku)/(kp)\) and \(\delta n_k=B_k'\sin(ku)/(kp)\). Squaring and averaging gives
\[
 2k^2p^2\langle\det H\rangle_u
 =-I_k B_k'+gB_k B_k'-k^2B_k^2/p^2
 =(-I_kB_k+gB_k^2/2)'+g'B_k^2/2.
\]
Different positive frequencies have zero angular cross average. Combining seed amplitudes at the same frequency first and integrating in \(t\) yields
\[
 \int p^2\langle\det H(z)\rangle_u\,dt
 =\sum_{k>0}\frac{1}{4k^2}\int g' B_k^2\,dt .
\]
There are no endpoint terms by support. In particular, on a region where \(g'=(\log p)''\) is strictly of one sign, no nonzero combination supported there keeps the whole angular mean Gauss equation at fixed \(p\). This only constrains a *pure* antisymmetric correction of a mean-exact base. A simultaneous even correction at quadratic order, or a newly integrated meridian, changes the conclusion.

This test can expose directions missed by a reflection-symmetric first derivative or rule out a prescribed finite search space at all amplitudes. It gives no quantitative closed reach, no bound on an unsampled supremum, and no existence statement for an exact closed carrier without the full equations and geometric checks.
