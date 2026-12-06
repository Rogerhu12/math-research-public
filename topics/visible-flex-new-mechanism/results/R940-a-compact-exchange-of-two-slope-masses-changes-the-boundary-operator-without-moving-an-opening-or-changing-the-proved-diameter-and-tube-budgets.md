# An equal-height change in two slope plateaus retains the openings and their geometric certificates

Keep the [three closed surfaces and their terminal geometries](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). In each actual inward collar replace only its last dyadic cell, \(\ell=1/8\), \(\sigma=\ell(1+v)\), \(0\le v\le1\), \(q=\gamma\ell^2 Q,\ \gamma=1/8\). The positive balanced baseline has \(Q=1\) on the first \(3/8\) of the cell and \(Q=L=\ell^2/128\) on \([1/2,7/8]\). Define \(B(x)=64x^3(1-x)^3\) on \([0,1]\), zero elsewhere, and replace \(Q\) by
\[
 Q_d(v)=Q(v)+dL\{B((v-9/16)/.25)-e^{-\ell(9/16-1/16)}B((v-1/16)/.25)\}.
\]
The two support intervals lie strictly in their respective plateaus. Both centers, the shift and the width are exact dyadic values in the verifier.

The cell's actual height contribution is \(r_0\gamma\ell^3\int_0^1e^{-\ell(1+v)}Q(v)\,dv\). Translation by \(9/16-1/16\) in the positive bump integral cancels the negative bump contribution exactly. Hence both endpoint heights, radii, slopes and their derivatives remain unchanged. All other portions of the mother surface retain their positions. In the original collar the radius is the original coordinate \(r=r_0 e^{-\sigma}\), so each new member has its own genuine metric \((1+q_d^2)dr^2+r^2du^2\) on the modified cell.

For \(-.95\le d\le500\) the decreased low plateau remains positive, and the subtracted amount on the high plateau is at most \(500L<.062\). Both profiles retain their positive upper bound \(Q_d\le4\), including the untouched transition. Since \(\lvert B'\rvert\le12\), the new \(\lvert q_\sigma\rvert\) in either bump region is at most \(\gamma\ell\,(500L)48<.046\). On the original transitions the prior \(15/8\) bound applies. Consequently the signed-offset collar argument gives the same full unit tube, including at every time of the geometric yaw-and-height family. The collar still lies in exactly the cylinder used to enclose the complete initial diameter. The marked and unmarked witnesses, which lie on the real exterior and complete true nose, have identical positions. All three directed diameter upper bounds and displacement lower bounds therefore apply with no new integration of the old supports or old hard material marks.

The physical effect on the incoming bending equation is different. If \(k=m^2-1\) and \(z=U/(\gamma\ell^3)\), the last transfer changes to
\[
 z_v=k\ell z-m^2 Q_d H,\qquad H_v=k\ell^2 z/Q_d-m^2\ell H .
\]
Even though the height cancels, the transfer contains both \(Q_d\) and its reciprocal. The two independent columns of the true subsequent flare operator and the previously stored complete elbow propagators act on the changed regular input. In an angular truncation whose reduced matrix changes determinant sign the reconstructed field may be examined at one fixed \(d\) on every other order. Comparing different roots \(d_M\) without a subsequent fixed-\(d\) test would change the reference metric at every order. No root of a truncation alone supplies an infinite periodic bending field or a nonlinear flex.

## Actual periodic boundary fields after changing the physical collar

Run 47608014167, job 145950977741, computed 121 real collar parameters on each of seven angular truncations ending at modes 6, 9, 12, 15, 18, 21 and 24. The first four square elbow propagators were restored unchanged from the previous run. The last three were newly integrated. The singular determinant had 4, 8 and 14 sign changes already at orders 6, 9 and 12. Its successive roots are only finite-section diagnostics. Three specific collar parameters were held fixed separately while developing a spatial velocity field at all seven truncations. The finest results were as follows.

| Physical collar parameter η | Lower seam singular value | Actual normalized elbow Gram rate | Relative last-mode leakage |
|---:|---:|---:|---:|
| .35704264660676327 | .00004744572 | .71896911 | 3.19808 |
| .39718218624591833 | .00002287933 | 1.07764248 | 3.19824 |
| .7474275662501654 | .00001841561 | .72078403 | 3.19935 |

The polar regular line and the entire lower flare were included. The Gram rate comes from the developed position velocity and its two material derivatives. The saved large leakage and the finite physical Gram rate prevent interpreting these small boundary residuals as nonzero isometric bending fields. The normalized directions have small terminal yaw components .02758048, .02387549 and −.00046124 respectively. For the unchanged collar parameter the computed lower projective slope agreed with the archived calculation within 3.95e−9. Reference metrics at distinct values of η have different collar coefficients.

Artifact 15969768737, 6605818 bytes, SHA-256 `0b6588ad45d0c83ef56c218685f113ea16e2bc28d2d97b29fb72fcb38673e6fc`. It contains the two independent flare columns, physical changes at all 121 parameters, all seven sign scans, three new full elbow propagators and 21 developed fields with both reflection parities. Source `f1acbbf6964bc10ce6c8247021e76b15b5dee146`.
