# Both entire curved end rims continue into positive Gaussian curvature with one common metric

Keep the two finite-bending translation disks, their rectifying annulus, and the [two side ribbons joined to the round polar disk](R940-two-complete-side-ribbons-with-one-exact-metric-join-the-flat-helical-rim-seats-to-open-subsets-of-the-same-positively-curved-polar-disk.md). Replace the two unattached vertical guide curves by two genuine surface sectors. Each sector extends one unit outward along the entire corresponding curved end rim. This includes the varying transverse curvature of the central \(B\) profile and its two constant-tangent end pieces. The result retains \(D_0\le9.9047031,\ \delta_E>.5789635721,\ \delta_{\rm mat}>2.982138\). It adds a complete common first form on each sector. It still has free material boundary.

The construction specializes the existing moulding-surface equation to the actual material data. Put \(P=\tanh(.99\cdot3.2)\), \(q(y)=(.004/.3)\tanh(.3\,{\rm clip}_{.85}(y))\), \(f(y)=\int_0^yq(v)\,dv\), \(b_\lambda(y)=\int_0^y\sqrt{1-q(v)^2/\lambda^2}\,dv\), and \(m_\lambda=(\lambda^{-2}-P^2)^{1/2}\). At the non-generating cut \(x=3.27-Pf(y)\) and at the outer edge \(W=.15\), the entering upper rim is exactly
\[
 C_\lambda(0)+b_\lambda(y)e_y+m_\lambda f(y)n_\lambda(0).
\]
Here \(T_\lambda(0)=(\sqrt{1-\lambda^2P^2},0,\lambda P)\), \(n_\lambda(0)=(-\lambda P,0,\sqrt{1-\lambda^2P^2})\), and \(C_\lambda(0)=A_\lambda(3.27)+.15T_\lambda(0)\). The precise original rim endpoints satisfy \(.9973<|y|<.9974\); the new sheet is defined through \(|y|\le .998\). On the old side of the interface this chart is exactly the straight \(T_\lambda(0)\) sweep, including the true original transverse six-jet.

For \(0\le s\le1\) fix the single material control \(k(s)=.06\,S_5((s-.05)/.20)\), with \(S_5=10t^3-15t^4+6t^5\) clamped outside the unit interval. Rotate \(T_\lambda,n_\lambda\) in their fixed plane by \(\int_0^s k(v)/m_\lambda\,dv\), and set \(C'_\lambda=T_\lambda\). The actual upper chart is
\[
 Y_\lambda=C_\lambda+b_\lambda e_y+m_\lambda f n_\lambda .
\]
The lower chart is its physical reflection about \(z=-1.015\). On \(0\le s\le.05\) this is an open continuation of the exact original cylinder. Everywhere
\[
 Y_s=(1-kf)T_\lambda,\qquad
 I=(1-kf)^2ds^2+(1-P^2q^2)dy^2 .
\]
In the phase-independent transverse arclength \(w\), \(dw/dy=\sqrt{1-P^2q^2}\). The principal curvatures up to common sign are
\[
 \frac{k\,b_{\lambda,w}}{m_\lambda(1-kf)},\qquad
 \frac{m_\lambda f_{ww}}{b_{\lambda,w}},\qquad
 K=\frac{k f_{ww}}{1-kf},\qquad
 f_{ww}=\frac{q'}{(1-P^2q^2)^2}.
\]
In the full rectangle \(.25\le s\le1,\ |y|\le.80\) this gives \(K>.00022669002046\). The physical width of the rectangle is greater than \(1.59998\). Every phase also carries the same complete intrinsic disk in this positive-curvature open region, for instance any sufficiently small metric ball about \((.60,0)\). Its material points and metric are fixed while its physical curvatures vary. The two sectors currently end separately from the spherical disk.

## Ordered source and target bounds

For the upper sector join the positive \(x\)-half of the original upper native surface to a complete graph extension. For negative \(x\) continue the native clipped parameter a short distance and make its derivative vanish smoothly, keeping the parameter above \(-.06\) and its derivative between 0 and 1. In \(y\), retain the physical field through \(|y|=8\), with the same constant \(q\) tails as in the real straight helical entrance. Then taper \(q\) to zero over length one by the quintic switch. Thus \(|f|\le9q_{\max}\), \(q_{\max}=(.004/.3)\tanh(.3\cdot.86)\), and \(|q'|\le\max(.004,15q_{\max}/8)\). This contains the original first straight return on both ends. Its physical longitudinal parameter there lies in the constant-\(p\) range since \(3.27-9Pq_{\max}>3.22+.01981\). The zero control extends the chart backwards into that entire incoming straight section. After \(s=1\) taper \(k\) to zero over length .1, then use its straight outgoing continuation.

The bounds on both sector principal curvatures throughout this auxiliary extension are .715361 and .320103. On the extended native part the two diagonal entries of the second form are bounded using \(\lambda |p'|/\sqrt{1-\lambda^2p^2}\le.99\) and the bound on \(q'\). Its off-diagonal entry is zero in the original \(x,y\) chart. The smallest first-form eigenvalue is at least \(1-p_{\max}q_{\max}\). Together these give \(\max|\kappa|<.993338\) on the extended native part. All bounds are strictly below \(1/.991\).

The world \(xz\)-heading stays between \(-.06\) and \(2.27214\). Projection onto \(e=(\cos(1.1),0,\sin(1.1))\) and \(e_y\) is everywhere regular; for each fixed \(y\) the longitudinal projection is strictly increasing with positive lower speed and covers the whole line. The transverse projection is strictly increasing and covers the whole line as well. The resulting graph is complete and proper. The [offset projection argument](R940-every-ordered-rolling-ball-between-two-complete-isometric-side-ribbons-and-the-entire-positive-polar-disk-is-empty-throughout-the-motion.md) verifies both source orders and signs for every pair on this graph. Reflection gives the lower-sector version.

Five directed phase intervals covering \(49/50\) prove separation from the remaining negative-\(x\) native half in the same physical half, and from the opposite native half. For \(|x|=u\), the horizontal displacement of a negative native point is at least \(\arctan(\sinh(.99u))/.99\). Its height above the central mirror is at most \(1.015+\lambda\log\cosh(.99u)/.99+q_{\max}/\lambda\). The interval enclosure for the true sector and these two bounds put all such pairs more than \(2r\) apart. The height bound also separates the upper and lower new sectors. Cross-comparisons with the winding parts of the helices and the two side ribbons require additional work.

## Initial size and actual evaluation

| New initial point versus | Certified distance upper bound |
|---|---:|
| Either new sector | 9.616923 |
| Both native disks and original sleeves | 9.274147 |
| Both product side ribbons | 9.616399 |
| Both terminal ribbons and the round disk | 7.900615 |
| Every part of the two helical returns | 9.046369 |

The calculation integrates every true sector tangent and encloses the transverse displacement. The initial side-rail radial maximum uses the two endpoints and the fixed length; its axial coordinates are monotone. The earlier hard width and four native marked points remain unchanged.

The [full six-jet evaluator and directed bounds](../scripts/r940_extend_both_complete_curved_translation_disk_end_rims_into_positive_gaussian_curvature_sectors_with_the_same_actual_metric_at_every_phase.py) have source 3178be0d7d8fefd1fe67ea33fc0cf37462b801e9, configuration 66df0576f2d284d96cd47ccaef968614e5e7be6b and trigger 1b750769cba3efb9c2a04df31e623f8794fe2ecc. Run 47704748109, job 146256597675, used .614980753 seconds including imports. There were 24,453 independent numerical six-jet points, a Gram discrepancy below \(6.67\times10^{-16}\) and a central-difference discrepancy below \(1.29\times10^{-9}\). The intrinsic identity and directed curvature bounds above apply throughout the domain independently of this audit. Artifact 16010418000 has 1,759 bytes and SHA-256 692ec8622156eb626b4fbbc69f7013e353e50b678cf885d730138850303fe8aa.
