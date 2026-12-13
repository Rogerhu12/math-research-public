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
