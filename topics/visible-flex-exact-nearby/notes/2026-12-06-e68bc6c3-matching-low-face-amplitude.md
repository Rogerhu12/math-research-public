# A cubic enclosure of the actual shooting amplitude on both full frequency faces

For the R422 true metric with \(s\in[-1,1]\), on each closed frequency face \(t=0,1\) let \(A_t(s)\) be the amplitude selected by the regular pole. The strict enclosure is
\[
|A_t(s)-P_t(s)|<1.3\,10^{-7}.
\]
Here the four entries in each row are the powers \(1,s,s^2,s^3\) of one polynomial on the entire face.

| \(t\) | Constant | Linear | Quadratic | Cubic |
|---:|---:|---:|---:|---:|
| 0 | 2.9944369910720 | -.0073291402461 | .0000394341575 | -.0000001378014 |
| 1 | 3.5137696354885 | -.0081948516837 | .0000397489789 | -.0000001853009 |

Fix either face, write \(P=P_t\), and set \(e\in[-1.3\,10^{-7},1.3\,10^{-7}]\). With trial amplitude \(P(s)+e\) solve \(a_y=v,\ v_y=-Ka\) from the exact R395 rim. The pole energy is \(E(s,e)=v(.72)^2+.025a(.72)^2\). The R422 uniqueness and shooting orientation apply. It suffices to verify \(E(s,-1.3\,10^{-7})<1<E(s,1.3\,10^{-7})\).

Use normalized Taylor coefficients \(f_k=\partial_s^k f/k!\) for \(0\le k\le 3\) and let \(*\) denote coefficient convolution. On a fixed frequency face, the translated bump \(J\) obeys \(\partial_s^kJ=(-.005)^k\partial_y^kJ\). This also holds for the smoothed profile. The R427 functions enclose its four radial jets simultaneously. Thus \(K_k\) and its mixed radial derivatives through total order three follow by multiplying the Taylor coefficient arrays of \(P+e\) and \(J\). The initial jets of the metric of positive parameter order vanish. The equations for their radial accelerations \(c_k=\partial_y v_k\) are
\[
 c=-K*a,\quad c_y=-K_y*a-K*v,\quad
 c_{yy}=-K_{yy}*a-2K_y*v-K*c.
\]
Here each equation is used only to the order of its available radial derivatives. The source checks a first-exit rectangle on every radial step using \(|v_k|<2,|c_k|<16\). It advances \(v_0,v_1\) by a third-order radial Taylor enclosure, \(v_2\) by a second-order radial enclosure and \(v_3\) by a first-order enclosure. It advances \(a_0,a_1,a_2\) through third order, and \(a_3\) through second order. The endpoint jets of \(E\) follow by squaring the two coefficient arrays. All enclosures use the R395 decimal fixed-point arithmetic.

Each face is partitioned into 32 closed cells of halfwidth \(h=1/32\), with centers \(m=(2j-31)/32\). For each center a 3000-step enclosure gives \(E_1(m),E_2(m)\), uniformly over both endpoint amplitudes. Another 3000-step calculation over the entire parameter cell gives \(E_3([m-h,m+h])\). The independent R427 fourth-order shooting evaluator at the two distinct endpoint amplitudes encloses each \(E(m,\pm1.3\,10^{-7})\). The change from that center in either energy is at most
\[
 h\sup|E_1(m)|+h^2\sup|E_2(m)|+h^3\sup|E_3([m-h,m+h])|.
\]
The final outward comparisons give the following bounds over all cells in each row.

| \(t\) | Maximum energy change | Minimum distance of upper bound for lower-amplitude energy below 1 | Minimum distance of lower bound for upper-amplitude energy above 1 |
|---:|---:|---:|---:|
| 0 | <5.170e-8 | >5.273e-8 | >5.262e-8 |
| 1 | <5.621e-8 | >3.611e-8 | >3.602e-8 |

The [checker](2026-12-06-e68bc6c3-matching-low-face-amplitude.mjs) accepts `face T CENTER HALFWIDTH AMPLITUDE-RADIUS STEPS`. The concrete run uses the 64 tuples just specified. It throws if either strict comparison fails. The radial result gives pointwise control of the true metric parameter for circular moment calculations. Angular comparison on the continuous faces requires a separate certificate.

