# A continuous thick sphere motion through arbitrarily many exact poses with error of any prescribed amplitude order

Fix integers \(n\ge2\) and \(J\ge1\). For all sufficiently small positive amplitudes \(\epsilon\) there are a closed material sphere, one metric \(g_\epsilon\), and a motion continuous in spatial \(C^2\), with the following properties.

* The \(n\) prescribed angular clocks \(j\pi/n\), \(0\le j<n\), induce \(g_\epsilon\) exactly. Over the **whole** interval \([0,(n-1)\pi/n]\) the relative error on the **whole** surface is at most \(C_{n,J}\epsilon^J\).
* Every image has diameter below 2.80 and reach at least .34. Every two distinct clocks have noncongruent images. For even \(n\) the marked displacement between clocks 0 and \(\pi/2\) exceeds \(.90\epsilon\).
* The varying metric error has support in one compact strictly negatively curved annulus. On the two conical pieces and both polar regions the angular changes and prescribed north translation preserve the common metric exactly.

In particular one can obtain a continuous motion with error below one ppm and with nonzero marked and unmarked change, together with an arbitrary finite number of exact clocks. The amplitude threshold and the constants may depend on \(n,J\). This result refines in the amplitude parameter. It does not give the required excursion at a fixed nonzero amplitude or a fixed-input refinement to an exact large motion.

## Keeping the loss at the chosen amplitude order

Use the [finite exact embeddings of a common thick sphere](R940-arbitrarily-many-pairwise-noncongruent-exact-embeddings-of-a-single-thick-sphere-metric.md). In its perturbed meridian coefficient use \(R+\epsilon^q p\) with \(q=\max(J,2)\). This change is available in the [shared intrinsic jet theorem](R940-one-shared-intrinsic-jet-removes-the-finite-stresses-with-power-bounds-near-coinciding-poses.md), which permits any prescribed positive power in all the controlling jets. It leaves the leading order-one asymptotic directions, the coincidence curves and their strict transversality unchanged. The shrinking-cutoff argument for realizing the proposed finite jet applies at the new fixed power: the added coefficient, its first transverse derivative and its second transverse derivative still have bounds \(O(h^2),O(h),O(1)\) after removing their amplitude factor, and they have support of width \(2h\). Take a fixed positive \(h\) preserving the first nonzero formal minor. The common metric on the actual halves differs by \(O(\epsilon^q)\) from the reference rotation-invariant metric \(\bar g_\epsilon\) on this annulus, and equals it off the short perturbation region. The axisymmetric profile parameters, including the cone length, may depend on \(\epsilon\).

Let \(F_N,F_S\) denote the actual northern and southern shots in the common frame before the independent north translations. As in the finite theorem they can agree to order \(O(\epsilon^{L+1})\) on a fixed closed overlap compactly inside the negative ramp, in any required finite norm. Produce a global \(C^2\) base map \(F\) by a fixed cutoff in the latitude \(v\) on this overlap. This spatial cutoff interpolates the two shots only on that compact negative overlap. Its first form differs from \(\bar g_\epsilon\) by \(O(\epsilon^q)+O(\epsilon^{L+1})\).

Write \(A_\tau\) for the intrinsic coordinate shift by \(\tau\) in the reference polar angle and \(R_\tau\) for the ambient rotation about the vertical axis. Use the linear action on maps and vector fields
\[
 \mathcal T_\tau F=R_{-\tau}\circ F\circ A_\tau .
\]
Set \(\tau_j=j\pi/n\). The original finite construction first takes the actual shots \(\mathcal T_{\tau_j}F_N,\mathcal T_{\tau_j}F_S\) and then closes them on the negative annulus. Keep its north translation \(j\epsilon^{L+1}e_z\). The exact common-metric maps \(X_j\) can be chosen to satisfy
\[
 \|X_j-\mathcal T_{\tau_j}F\|_{C^2}\le C_{n,J}\epsilon^q .
\]
Here is the order of choices. Once \(n,q\), the jet and the separating tubes are fixed, the finite test and its differential inverse have a fixed power loss \(\epsilon^{-p}\) in a fixed norm controlling \(C^2\). In the smoothing iteration with \(N_0=\epsilon^{-a}\), increase \(a\) so the sum of the low changes \(C_L\epsilon^{-p}N_0^{-7d+1}\) and its subsequent more rapidly decreasing terms is \(o(\epsilon^q)\). Then choose the formal shooting order \(L\) large enough for that iteration, also with \(L+1>q\). The tube corrections and the interpolation discrepancy are \(O(\epsilon^{L+1})\); the inverse exponents were fixed before \(L\). Finally choose \(\epsilon\) small for these fixed parameters. Outside the compact negative annulus the difference on the north is exactly the stated translation and it vanishes on the south.

## A single continuous physical motion and its two flat-region markers

Let \(D_j=\mathcal T_{-\tau_j}X_j-F\). On \([\tau_j,\tau_{j+1}]\) set
\[
 Y_\tau=\mathcal T_\tau\big(F+(1-\chi)D_j+\chi D_{j+1}\big)
\]
where \(\chi\) goes from 0 to 1 and is strictly increasing on the open interval. It can be smooth and flat at the endpoints. This gives exactly \(Y_{\tau_j}=X_j\) and continuity in spatial \(C^2\), including at the knots. The circle action is uniformly bounded on the fixed material atlas. Thus the induced metrics differ from \(\bar g_\epsilon\) by \(O(\epsilon^q)\) uniformly in \(\tau\). The exact node at zero gives \(\|g_\epsilon-\bar g_\epsilon\|_{C^0}=O(\epsilon^q)\) as well. Uniform positive definiteness of the reference metric converts these two estimates to the stated relative error against the single \(g_\epsilon\).

Take a cutoff depending on \(v\) which is one on the northern side and zero on the southern side, with its transition on the compact negative annulus. After subtracting \(j\epsilon^{L+1}e_z\) times this cutoff, each \(D_j\) vanishes outside that annulus. Thus on both outer pieces the only extra world displacement is the prescribed translation. Their original induced metrics are axisymmetric there. Curvature on the compact interpolation region stays strictly negative by \(C^2\) closeness. On the rest of the sphere the only open flat regions are the two original conical portions. The uniform \(C^2\) convergence to the thick reference sphere gives the stated reach and diameter by its original interior tube margin.

The oriented difference \(b_\epsilon\) of the area barycenters of the two conical regions of \(F\) has positive vertical component. On \(Y_\tau\) their squared distance is
\[
 |b_\epsilon|^2+2u(\tau)(b_\epsilon)_z+u(\tau)^2,\qquad
 u(\tau)=(j+\chi)\epsilon^{L+1}.
\]
Every rigid congruence must preserve their unordered pair and therefore this distance. It is strictly increasing over the whole interval, which proves noncongruence even between intermediate clocks. The even half-period pair is the original pair of exact nodes, with the original quantitative marked bound.

## A fixed-amplitude convergence test for repeated contact at one or two times

The [common-metric contact theorem](R940-exact-common-metric-contact-to-arbitrary-orders-at-any-finite-set-of-times-on-thick-closed-spheres.md) permits arbitrary finite time jets. There is a quantitative route from these jets to uniform error at a fixed amplitude. Its inputs include genuine growth estimates in a fixed complex time domain.

For two knots 0 and 1, assume a material tangent direction of unit length for the comparison metric has scalar Gram residual \(f_m\) holomorphic in \(|t-1/2|<b\), \(b>1/2\), with uniform modulus at most \(M_m\). Assume zeros of multiplicity \(m\) at each knot. With \(w=(t-1/2)/b\), \(s=1/(2b)\), divide by the two disk Blaschke factors at \(\pm s\), each with multiplicity \(m\). The maximum principle, first on radii increasing to one, gives
\[
 |f_m(t)|\le M_m\left|\frac{w^2-s^2}{1-s^2w^2}\right|^m
 \le M_m(4b^2)^{-m},\qquad 0\le t\le1 .
\]
The second inequality follows by monotonicity in real \(w^2\in[0,s^2]\). In the full strip \(|\operatorname{Im} t|<\sigma\), use \(w=\tanh(\pi(t-1/2)/(4\sigma))\) to obtain the factor \(\tanh^{2m}(\pi/(8\sigma))\). Either bound yields full relative spectral convergence when it holds uniformly for real material points and directions and the factor dominates the growth of \(M_m\). Only the residual on the compact nonrigid annulus needs a holomorphic estimate. For one knot at 0 in \(|t|<b\), the same argument gives \(M_m(\ell/b)^m\) on the fixed short interval \([0,\ell]\). Shrinking \(\ell\) once can accommodate any fixed exponential growth rate. The contact theorem's marked bound then retains a fixed positive excursion \(>.90e\ell\) if its amplitude \(e>0\) is held fixed across the construction. The cone-translation signal \(e^{L_*+1}\) needs a separate positive lower bound if an unmarked excursion is required in the limit.

In these implications the residual uses the complex bilinear extension of the Euclidean dot product, so that its restriction to real times is the physical scalar Gram residual. A sequence of real bounds alone gives no such inference: the polynomials \([4t(1-t)]^m\) have the stated two contacts and value one at the midpoint. If the material metrics vary with the sequence, convergence to an exact physical movie also requires a common compactness and continuity estimate for the maps and metrics. These tests identify the bounds still needed at a fixed amplitude.

### What the multiplicity costs in the leading directional equations

For fixed nonzero amplitude \(e\), consider the speed polynomials of the [radial stress test](R940-radial-metric-jets-alone-kill-the-stresses-including-coalescent-time-derivatives.md) at two fixed endpoint clocks. On a compact region assume analytic speed charts about each clock, with a complex inverse on a disk of radius \(c e\) about each speed value. Assume same-sign centers are separated by at least \(4ce\), the two opposite-sign clusters are separated by a fixed positive number, and all four centers are bounded. The inverse disks can be taken strictly smaller whenever necessary. These analytic hypotheses are explicit; the real pointwise rank conditions alone do not assert them.

Let \(\lambda_a\) be these four centers, and let \(B_a\) be bounded analytic data on their disks, obtained by composing the order-\(m-1\) time tables with the local inverse. It suffices for boundedness to price the actual table by \(\sum_{j<m}|a_j|\rho^j\), where the inverse disks map to \(|t-t_i|\le\rho\). Put \(W(z)=\prod_{a=1}^4(z-\lambda_a)^m\). On the four circles \(\Gamma_a\) of a smaller fixed radius \(c'e\), the polynomial
\[
 H(z)=\sum_a\frac1{2\pi i}\int_{\Gamma_a}
 B_a(u)\frac{1-W(z)/W(u)}{u-z}\,du
\]
has degree below \(4m\). For \(z\) inside one circle, the ordinary Cauchy term equals \(B_a(z)\) and the other terms differ from it by a multiple of \(W(z)\). Thus it realizes all four jets in the speed variable. On each integration circle \(|W(u)|\ge(c_1e^2)^m\), from two same-cluster factors of scale \(e\) and two factors of scale one. Bound \(H\) on a circle containing all disks at a fixed positive distance and of radius at least two. Cauchy's estimate there bounds the sum of absolute monomial coefficients by \(C(C_1/e^2)^m\max_a\|B_a\|_\infty\). At a **single** repeated clock the same argument with two separated centers gives \(C(C_1/e)^m\). The angular crossing curves and their buffers for one repeated clock, or the two fixed repeated clocks, are independent of \(m\) after the first derivative tests have been included.

Even for two nodes separated by \(d\), a polynomial of degree below \(2m\) taking the values one and zero and having all derivatives of order \(1,\ldots,m-1\) vanish at both nodes has leading coefficient of modulus \(\binom{2m-2}{m-1}/d^{2m-1}\). Its derivative is a multiple of \(x^{m-1}(d-x)^{m-1}\), and its integral fixes that multiple. Thus conditioning in unscaled monomials is a genuine cost. The estimates above isolate the confluent interpolation part of the directional inverse. The full prolonged spatial stress inverse, its perturbation domain, and the physical analytic remainder require their own bounds as \(m\) increases.

Sá Earp and Toubiana constructed exact isometric smooth closed surfaces through horizontal reflections with a parameter in a prescribed nowhere dense compact set, including sets of positive measure. Their Theorem 2 does not produce an interval of shape changes. For any two marked realizations with opposite signs of the definite second form at a common positive-curvature point, a path continuous in spatial \(C^2\) that preserves the metric cannot join them with the continuous material choice of normal: the sign cannot cross zero while the determinant equals the same positive intrinsic curvature. Thus the cardinality of an exact set of poses cannot replace interval control in the preceding estimates. [Sá Earp and Toubiana, 2002, Theorem 2](https://www.mathnet.ru/eng/smj1338)
