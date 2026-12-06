# Positive cylindrical graph of the complete moving annulus and a separated positive hemisphere

Use the original two finite translation disks, their rectifying annulus of width (3/20) and quarter return length (5.89), and the unchanged radius-(1.15) receiver. The complete original assembly and both signed-ball orders for radius (r=.991) are established in the [whole-annulus result](R940-every-signed-diameter-budgeted-tangent-ball-of-both-native-disks-the-original-receiver-and-the-complete-helical-annulus-is-separated-throughout-the-motion.md). At each physical phase (1/50\le\lambda\le1), append the separate positive half of the sphere of radius (R=1.05) centered at ((c,0,h)), where (h=-1.015) and (c=6.25+1.75(1-\lambda)/.98). Its common metric is the round metric, its integrated Gauss curvature is (2\pi) and its area is (2\pi R^2). The union has the same certified initial diameter interval ([9.8797452,9.9047031]), terminal unmarked displacement lower bound (0.5732), four-point marked lower bound (2.982138), and both ordered tangent-ball inequalities at (r=.991). The hemisphere currently has a separate equator. A material joining annulus and the other exposed boundary curves are still required for a closed surface.

## Global chart

On the first quadrant write (Y=X_y,Z=X_z-h), (\beta=\operatorname{atan2}(Y,Z)). Use the annulus's original increasing arclength (\ell), (T=X_\ell,B=X_s,N=B\times T). Orthogonality and unit speed hold in the entire strip. The two Jacobian tests are

\[
 (Y^2+Z^2)\beta_\ell=ZT_y-YT_z,
 \qquad
 \left.\partial_s X_x\right|_\beta=(Y N_y+Z N_z)/(ZT_y-YT_z).
\]

Both quantities in the ratio are positive on the complete quadrant through its two endpoints. Thus each (s)-circle meets each bearing once, and every fixed bearing has strictly increasing (X_x). Reflection fills all four quadrants, giving the whole annulus as a single positive-radius (C^2) graph in ((X_x,\beta)). The statement includes the varying roots at the transitions between the straight and helical pieces.

For the native cylindrical sleeve, set (p_*=\tanh(.99\,3.2),\ s_0=\lambda p_*,\ c_0=\sqrt{1-s_0^2},\ m=c_0/\lambda). Its transverse curve is ((0,b,0)+m f(-s_0,0,c_0)) up to the constant initial point, (b'=\sqrt{1-q^2/\lambda^2}, f'=q); the longitudinal unit tangent is ((c_0,0,s_0)). On the quadrant (0\le b\le1, Z\ge1.015,0\le q/\lambda<.17,b'>.985). Multiplying the two signed expressions by the positive arclength density gives (Zb'-b m q c_0>0) and (c_0[Zb'-b q/\lambda]>0), respectively.

On the three remaining pieces the run subdivides the full three variables phase, fraction of piece, and longitudinal material coordinate. Its interval code encloses positions, unit tangents, and normals from the explicit physical primitives. The results below are lower bounds divided by (10^7), rounded downward and then checked by an Arb comparison.

| Quarter piece | Accepted leaves | (10^7(Y N_y+Z N_z)) | (10^7(ZT_y-YT_z)) | (10^7(c-X_x-2)) |
|---|---:|---:|---:|---:|
| First straight | 180 | 2414716 | 4961789 | 15885727 |
| Helix | 273 | 19458 | 478202 | 4052773 |
| Last straight | 512 | 757 | 26916508 | 5373402 |

Every queue and unresolved list is empty. The native source and its sleeve have (X_x<3.45), and the receiver has (X_x\le1.15). Every point of the new hemisphere has (X_x\ge c), giving separation greater than (2r) from the entire earlier assembly. This pays both signed tangent-ball orders in either direction without any choice of material label. Single-sphere tangent balls hold for (r\le R).

At the initial phase, take the distance of an old point to the new center and add (R). The directed upper endpoints are below (9.67123) on both native disks, (9.845736) on the receiver, (8.41734) on the hard sleeve, and (7.20506,8.28341,5.81748) on the three soft pieces. The hemisphere's own diameter is at most (2.1). The already proved bounds for pairs of old points complete the initial diameter estimate. These estimates alone give no curvature control on a future connecting surface.

## Reproduction

The selector uses genuine interval arithmetic on the continuum, with 965 accepted leaves. [Source](../scripts/r940_certify_the_real_entire_ruled_rim_as_a_cylindrical_radial_graph_and_a_moving_common_round_hemisphere_against_all_existing_components.py) blob `0dfb7896c62c2ee87ab03cd6592b7d6a99c700e0`, configuration blob `4be9fbb0e3348189fca1d5ae2333fdba566ea9eb`, unique trigger `294ff1191b12fbcd91b6b98a4b093cff7e2af1d7`. Run `47687737905`, job `146203005194`, total scientific wrapper (0.626809456) seconds. Artifact `16004051296`, 15714 bytes, SHA-256 `cce0b8e1830624a639785c01039b43245ec1388ecbaf05fc11fac996d033b5d9` retains all 965 parameter boxes. A separate trial on both genuine mirror geodesics (run `47687875485`, job `146203431425`) tested 18th degree Bernstein tangent angles and shared arclength across five phases. Its simultaneous endpoint errors remained positive, so that trial supplies no joining curves.
