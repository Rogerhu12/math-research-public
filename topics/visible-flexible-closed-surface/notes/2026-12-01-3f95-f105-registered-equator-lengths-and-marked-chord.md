# Two circle constraints for the complete f105 return

The complete fixed metric is b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db. On exterior archive 3f5b5e6cfbdac65ed436ddfb9581def18f80f36e547a15555e5b03e73b435dc9, the 35-step and 63-step overlays have archives bacd02cec08ed643d86539ab4618815d8121513c1470a9bf68645c9a8b6f50d3 and c188ef501ec05c2aad71abe26bd3622699b921b06b83ac3678bc10db37bff602. The resulting last physical identity is 17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472. Both observations below concern this actual closed construction.

## A strict obstruction to equator-preserving registration

Let $G$ be the prescribed coefficient on the outer equator. Its exact value is $r^2+32b^2$, where $b=(r-r_{\rm high})/3$ and the intervals for $r,r_{\rm high}$ come from R417. The projected derivative of the bare Cartesian equator is $r e_\theta+8b\sin(3(u-h))e_r$. This follows from the position coefficients $A=-3B$ and $C=0$ on that circle. The 7ea correction is evaluated in its co-rotating coordinates. At the two time endpoints the additional world-coordinate derivatives follow from the literal control arrays by exact rational quintic de Boor at the halfway meridian arclength. Reflection of the shoulder and its vertical translation have zero effect on this circle.

The normalized squared speed discrepancy $z=|X_u|^2/G-1$ has angular degree at most 26. At 384 equally spaced angles bound its supremum by the grid supremum divided by $1-(26\pi/384)^2/2$ using the second derivative bound at an extremum. This gives $H<.003301$ at both times. The Taylor polynomial of degree ten in $z$ for $\sqrt{1+z}$ has angular degree at most 260, so its periodic quadrature is exact. The difference between the true mean speed and its quadrature normalized by $\sqrt G$ is at most $2H^{11}/(1-H)$ since every binomial coefficient in the expansion has modulus at most one. Interval arithmetic uses the same radius boxes and encloses every trigonometric evaluation. The resulting normalized circumferences are in $[.99920237938,.99920354748]$ initially and $[.99930748497,.99930865296]$ finally.

If the *image of that circle* is preserved by a one-to-one change of its material coordinate, then its length is unchanged. A pointwise relative metric error at most $\epsilon$ would require its normalized circumference to be at least $\sqrt{1-\epsilon}$. Consequently the initial and final relative metric peaks have lower bounds .0015922707172 and .0013822161363 in this class. Altering positions on the equator, or allowing its material locus to follow another curve, permits a change of this constraint.

## The chord joining the two upper marked germs

In the actual co-rotating family the original marked disks are rigidly registered to $R_hX_f(1.01,u-h)$ at their centers. The bump vanishes there. Near those centers the subsequent reflection in the flat shoulder plane and the common vertical translation are isometries. Both physical exterior corrections have support outside the protected radius 1.053. The upper marks at $u=0,2\pi/3$ are distinguished by different local Hölder orders.

Put $L=\pi/3$. Initially both points lie on translates by $2L$ of the zero mirror, and the first chord is $2|T(L)\cdot(\gamma(L)-p_0)|$ with $p_0=\gamma(0)-.01e(0)$. At final time their material angles in the co-rotating frame are $-L,L$. These are a reflected pair across the zero mirror, so their distance is $2|T(0)\cdot(p_L-\gamma(0))|$, $p_L=\gamma(L)-.01e(L)$. Here both mirror rulings have zero obliquity. In the R449 integral frame $T(0)=(0,1,0)$, write $D$ for the end rotation minus identity and $P$ for the integrated position in excess of the planar primitive. The signed half chord then equals $1.01\sin L+P_y-.01(D e_r(L))_y$. R449's root brackets are rechecked before evaluating each endpoint. The 512-panel outward calculation gives:

| Physical endpoint | Chord interval |
| --- | --- |
| Initial | $[1.74936928032565,1.74936929283067]$ |
| Final | $[1.74935932583886,1.74935932946279]$ |

The chord decreases by more than $9.95086286\,10^{-6}$. No Euclidean motion of either determinant matches these two corresponding germ centers at the endpoints. After the complete candidate's own embedding and local sheet separation at the marks are established, intrinsic recognition of its distinct marked image germs gives noncongruence of the unparameterized images. The calculation here supplies the chord part of that argument.

Run `node 3f95_strong_waist_corotating_rim_chord.cjs 512` and `python 3f95_strong_waist_exact_foot_equator_lengths.py EXTERIOR.npz FIRST.npz LAST.npz`. The 384-angle consumer binds all three archives before reading their controls.
