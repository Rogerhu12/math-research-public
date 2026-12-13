# Both complete Airy ramps fit on the thick macroscopic sphere, up to an ellipsoid circle in the south

A single closed \(C^2\) movie contains both full Airy ramps of the exact donor, both of its joins to the polar ellipsoids, and a complete circle on the southern ellipsoid at reference angle \(\beta=.155\). The retained material disk has more than \(71\%\) of the area of the original exact sphere. Its omitted portion in the rotational reference is a single explicit ellipsoid cap. A second hard disk on the same carrier contains a moving hairpin of material radius \(2.35\) and its complete negative shoulder. The actual initial diameter is \(D_0<9.97\), the two-sided reach exceeds one throughout, and ten material labels force a terminal discrepancy above \(3>.30D_0\). At some arbitrarily late times the unmarked discrepancy is also positive.

Both hard disks use their actual fixed material metrics, with independent clocks as in the [widest-latitude construction](R940-two-opposite-clocks-keep-more-than-two-thirds-of-an-exact-Airy-sphere-in-a-macroscopic-thick-motion.md). The upper disk may also be taken from its sufficiently small genuine image-changing perturbation. The single complementary annulus has an intrinsic comparison with injectivity radius \(>\pi\) and with the hard-piece distance tests below. Its extrinsic metric is still to be realized.

## A varying allocation of two curvature bounds

Take \(S=1.72,\ r=1.003,\ Z=6.005\) for the upper scale, offset radius and waist height. Use the lower radius \(A=2.36\) for the extended hard generator, \(a=2.35\) for the four lower diameter labels, and \(u=1.018+o(1)\). The straight tip height \(Z_A=A+u(1-\pi/2)+o(1)\) lies in \([1.7785,1.7795]\). The southern ellipsoid starts at an angle less than .15, so the new cut is in its interior. Write \(s=\sin(.155),\ c=\cos(.155),\ Q=(M^2c^2+L^2s^2)^{1/2}\). Its inward center at the cut has radius \(l_P\), height \(z_P\), and radius slope \(m\) in the direction of increasing world height:
\[
 l_P=c(SL-rM/Q),\qquad z_P=Z-S(z_c+Ms)+rLs/Q,\qquad m=Ls/(Mc).
\]
These are center-radius and center-height units. The physical surface lies outside them. Use the [donor parameter windows](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md) \(1.215<L<1.216,\ .995<M<.996,\ 1.034<z_c<1.035\). They give \(1.07850<l_P<1.08223,\ .190<m<.190974,\ 2.36859<U=z_P-Z_A<2.37199\).

The generating solid at height \(z\) is a round horizontal disk of radius \(l(z)\) intersected with \(|x|\le f(z)\). Below \(Z_A\), \(f\) is the actual concave inward-center strip of the hairpin. At \(Z_A\) it has value \(\eta=u-r+o(1)>.0145\) and derivative zero. Above \(z_P\) use the true upper inward radius for \(l\). On \([Z_A,z_P]\) divide the height into eight equal intervals, in ascending order. The entries in each row of the table are \(1000 f''\) and \(1000 l''\).

| Height interval | Strip | Radius |
|---:|---:|---:|
| 1 | 478 | 128 |
| 2 | 458 | 188 |
| 3 | 424 | 257 |
| 4 | 370 | 329 |
| 5 | 297 | 396 |
| 6 | 211 | 448 |
| 7 | 120 | 481 |
| 8 | 37 | 494 |

Integrate \(f\) forward from its true tip data; integrate \(l\) backward from \((l_P,m)\). Continue \(f\) linearly above \(z_P\) and use \(l''=.496\) below \(Z_A\) before clipping the entire radius from above at \(2.37\). The [integer calculation](../scripts/r940_check_eight_curvature_allocations_for_both_complete_airy_ramps.js) gives \(f(z_P)>1.09486,\ f'(z_P)>.70909\). The true upper radius lies below its tangent line \(l_P+m(z-z_P)\): its graph is concave from this cut up to the southern widest center latitude. After that point the tangent line increases while the true inward radius never exceeds that latitude's radius. The strip is consequently redundant over the entire upper piece. Its radius there is below \(1.121\), so the upper portion also passes the constant clip.

For any \(\lambda,\mu\ge0\) with \(\lambda^2+\mu^2\le1\), the one-dimensional function \(\lambda f+\mu l\) has distributional second derivative at most .496. Inside the eight intervals this follows at once from the maximum squared row norm \(245825<496^2\). Below them use concavity of \(f\) and \(l''=.496\). Above them \(f\) is affine and \(l''<.49\) by the complete Airy profile estimate in the [hemisphere proof](R940-an-entire-moving-Airy-hemisphere-and-a-macroscopic-hairpin-share-one-thick-sphere-with-one-return-annulus.md). All join slopes agree. Clipping adds only downward jumps and preserves the bound, since the minimum of two semiconcave functions with the same constant has that constant. At each two-face point, a unit outward proximal normal has horizontal part \(\lambda(\pm e_x)+\mu e_{\mathrm{rad}}\) with nonnegative mutual scalar product. Its coefficients satisfy precisely the preceding norm inequality. At a clip corner take convex combinations of the one-sided supporting slopes. The one-dimensional Taylor estimate, using the supporting radial and strip directions at the starting foot, gives
\[
         n\cdot(q-p)\le \tfrac12(.496)\,|z(q)-z(p)|^2
                           \le\tfrac12(.496)|q-p|^2 .
\]
At the lowest strip height and upper pole use the same square-root opening and vertical support as in the hemisphere proof. This proves reach at least \(1/.496>2r\) for the center solid. Its \(r\)-parallel boundary is a sphere with two-sided reach at least \(r\).

## Hard-disk containment and the comparison metric

The unclipped lower radius is increasing in the downward direction below the tip, with \(l(Z_A)>1.78416\) and \(-l'(Z_A)>.61464\). At and below height \(1.021\), covering the entire central bend, it exceeds \(2.39205\). The clip \(2.37\) covers \(A\) with room. On a leg at distance \(v\) below the tip the outward integer calculation covers 21,000 cells of width \(10^{-4}\) and gives
\[
 l_{\rm raw}(Z_A-v)^2-.017^2-(2Av-v^2)>2.52673
 \qquad(0\le v\le2.1).
\]
Thus the true prescribed hairpin, including its small outer chart, is on the parallel shell. Do the lower [negative-shoulder preparation](R940-a-strictly-negative-collar-through-both-generator-tangencies-of-the-deep-flat-disk.md) starting at \(2.35\), keep it through \(2.355\), and cut it off by \(2.359\). All four simple asymptotic tangencies persist.

The lower radial clip bounds the lower/lower diameter by \(\sqrt{4.74^2+(z_P-r)^2}<6\). Upper/upper center pairs have radius less than \(1.121\) and height span below \(4.5\). A ramp-to-lower pair has vertical difference at most \(Z+1.72(1.175)-.169-r\) and horizontal difference below \(2.37+1.121\). The upper ellipsoid against all lower centers is covered by 1,000 intervals in \(\sin\beta\), giving \(7.946931\) as the upper distance bound. Adding \(2r\) gives initial diameter below \(9.952931\) before smoothing. The tangent-matched center graphs and the extended regular hard charts give the same relative \(C^2\) rounding and small true-patch insertion used in the hemisphere construction. They retain both full prescribed material disks, initial diameter below \(9.97\) and reach greater than one. The physical cut height is \(Z-S(z_c+Ms)>3.95\), giving a hard-disk gap above \(2.16\).

For the ten-mark bound substitute \(a=2.35,\ u=1.018,\ Z_a=a+u(1-\pi/2),\ H>9.46,\ h>2.068\) in the rigid-alignment inequality of the widest-latitude proof. The limiting lower bound on \(M\) exceeds \(3.0128\). Choose the individual preparations sufficiently small to keep \(M>3\), with the lower curvature varying nontrivially in time. Its open cylindrical piece gives positive unmarked discrepancy at some poses in every sufficiently late interval. For the reference area, the retained southern band has unscaled radius at least one everywhere and gains height at least \(1.034+.995\sin(.155)>1.1876\). The reference hemisphere area divided by \(2\pi S^2\) is less than \(2.81\). Thus its retained fraction exceeds \(1/2+1.1876/(2\cdot2.81)>.7113\), leaving \(>.71\) after the preparations.

For the rotational material metric one can keep another \(1.16\) units of the true southern cap as **intrinsic** collar in the annulus. An arc of length less than \(\pi\) between upper hard points that went beyond this collar would spend at least \(2.32\) of that length in the cap below the cut. The remaining length \(<.822\) cannot reach the southern parabolic latitude from the cut. Their world height difference exceeds \(1.72[1.1876-.6394/(1.6\cdot.913)]>1.28\). Throughout this positive sector the two principal rates have absolute value \(<.77\), as in the widest-latitude proof. Schur would give chord at least \(2\sin(.77\cdot1.16)/.77>2.02\). Hence all upper hard pairs at chord \(<2\) retain their original short paths. A margin of .005 in collar depth is available for preparation.

At depth \(1.165\) the ellipsoid angle is below .81. For instance its meridian length from .155 to .81 exceeds 1.17 by summing \(1.72\,d\beta\,\sqrt{.995^2+(1.215^2-.995^2)\sin^2\beta}\) with the left endpoints of 16 equal intervals. There \(j_c\ge1.72(1.215)\cos(.81)\), \(\sin\alpha_c\ge .995\cos(.81)/\sqrt{.996^2+(1.216^2-.995^2)\sin^2(.81)}\). These give \(j_c-(1-\sin\alpha_c)/.97>1.04\). Take the earlier rotational auxiliary connector with descending-angle speed .97, a 12-unit vertical section, and the same small angle cutoff to the true ellipsoid. Its minimum cylindrical radius exceeds one. The constant-\(\pi\) interval has positive length, since \(2.35+.9-1/.97>2.21\) and \(j_c<2.13\). Both principal rates of the auxiliary immersion are strictly below one; the conjugate-radius and closed-geodesic estimates give injectivity radius \(>\pi\), stable under the small lower material preparation. The lower and upper distance retractions of the widest-latitude proof apply with this \(j_c\), and all lower/upper pairs have material distance greater than 12. These intrinsic tests constrain the free annulus independently of its eventual extrinsic realization.