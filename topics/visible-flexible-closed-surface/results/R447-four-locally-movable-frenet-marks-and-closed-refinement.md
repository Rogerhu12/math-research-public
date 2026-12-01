# R447. Two strict closed refinements with four independently movable Frenet marks

Fix the complete material metric \(g_\star\) with SHA-256 identity
\(\texttt{b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db}\).
It is the original R395 metric off the marked annuli. On each marked annulus it is the induced metric of the R446 initial developed surface with its four original normal bumps. There are three closed \(C^2\) families \(X^0,X^1,X^2\) on this one metric. Define \(e(X)=\sup_{t,p}\|g_\star^{-1/2}(I_{X_t}-g_\star)g_\star^{-1/2}\|_{\rm op}\). Their errors satisfy
\[
 e(X^0)>.01725203818,\qquad
 .00238397870449< e(X^1)<.00380702508054,\qquad
 .00227423798102< e(X^2)<.002383251934463.
\]
These prove two successive strict decreases. The two fitted families have reach at least \(59/160\) at every time. Their respective initial diameters are below 3.687451449 and 3.687451445. For \(X^2\), \(\mathrm{reach}/D>.10000131\), \(\delta_{\rm mat}/D>.05068884\), and \(\delta_E>0\). The whole error of \(X^2\) remains above 2,274 ppm. The four local modifications themselves have whole error below 0.580 ppm. Subsequent fixed-problem refinement concerns the full field.

## Explicit physical positions

Write \(\tau=3h/\pi\in[0,1]\). Off four disjoint material disks, \(X^0,X^1,X^2\) are *exactly* the position fields \(13b7,00e5,8250\) of [R418](R418-cooriented-waist-strict-whole-metric-and-material-tube.md) and [R420](R420-second-cooriented-waist-refinement-and-normal-tube.md), at the same angle, phase and chart. The first exterior uses source commit \(\texttt{13b7ec9afd9c9a4f9fe29638c5433c372071a94a}\). Exterior 1 has coefficient digest \(\texttt{00e5b86fc47108b24e7d39a2f42523fa3624878a84387306b6f4fddc75c4575d}\) and archive \(\texttt{ec2ad3fd0123154b0e9486e0a893b8747f4e3a8904074419089fb73879259fa3}\). Exterior 2 has coefficients \(\texttt{8250ef669fa86c388b71af74f6d01733cd96e2e2878d47b0f460c53960c00b19}\) and archive \(\texttt{20b544a2d194eaa8b3e41489f36e22518b66d3f69dff9937d1a130ebbe12eaa5}\). The two exterior bounds used below apply to those precise fields. The different full fields here also include the following physical patches.

On each of the planar charts use \(x=(r\cos u,r\sin u)\). The upper disk centers \(c_j\) have radius \(101/100\) and arguments \(0,2\pi/3,4\pi/3\). The lower center has that radius and argument zero. Put \(\rho=|x-c_j|,\ a=31/10000,\ b=99/10000\). The entire disk of radius \(b\) lies strictly in \(1<r<1.02\), where all three exterior families are the original static plane apart from the old bumps of radius .003. Let \(P(x)=(x,\sigma H)\), with \(\sigma=1\) on top, \(-1\) below and \(H=(5/4)(1-9/200+2(9/200)^2/7)\).

Take the exact initial bare isometry \(Y\) of [R446](R446-finite-frenet-isometric-marked-annulus.md), with its specified upper/lower world placement, and its marked version \(Y^m\). At each \(c_j\), let \(T_j\) be the proper Euclidean motion that carries \(Y(c_j)\) to \(P(c_j)\), sends the two true orthonormal Cartesian material derivatives of \(Y\) to the two coordinate vectors of the plane, and sends their cross product to \(e_z\). With \(d=33/32000000\), set \(M_j(x,\tau)=T_jY^m(x)+\sigma d\tau e_z\). Every point of each marked core is therefore an explicitly located proper rigid image of its original physical neighbourhood. Equivalently any of the R446 parameter values may supply that core, followed by its actual frame alignment there: the Frenet coefficient equals its initial value throughout those ruling sectors. Each chart has its own fitted pose.

For \(\rho\le a\) take \(X=M_j\). For \(a\le\rho\le b\) take
\[
 X=P+\chi(\rho)\,[M_j-P],\qquad
 \chi=1-(10z^3-15z^4+6z^5),\quad z=(\rho-a)/(b-a).
\]
Use the unchanged exterior for \(\rho\ge b\). Both boundary circles match in position and every first and second material derivative. The disk of radius .003 carrying the nonzero normal bump lies inside the constant plateau. On that entire plateau \(I_X=g_\star\) exactly for all times. On the transition annulus both the target and the original planar material metric are Euclidean. The old bumps do not enter the transition. All six original chart seams lie outside the four disks.

## Directed bound on each transition

Use \(\alpha\) for the original ruling foot angle, \(s\) for its signed ruling coordinate and \(\beta\) for its slope. From the original mean speed bound \(1.0004880<k<1.0004883\), one has \(.0312<\lambda=\sqrt{k^2-1}<.0313\). With \(\ell=\sin(3\xi)/64\), \(w=(\cos^2\ell+\ell_\xi^2)^{1/2}\), the exact formulas in R446 give \(|\beta_\alpha|<12.3\). Specifically for \(U=(\cos^2\ell+2\ell_\xi^2)\sin\ell-9\cos\ell\,\ell\), use \(|U|\le(10+2(3/64)^2)/64\), \(|U_\xi|\le(3/64)(8+30/64^2)\), \(|w_\xi/w|\le10(1/64)(3/64)/.99987^2\) and \(|\beta_\alpha|\le(k/w)^2(|U_\xi|+3|U||w_\xi/w|)/(w^2\lambda)\). At \(|\alpha-\arg c_j|=.02\) the slope is at most .246; the positive radial inverse square root exceeds .997 and \(|s|<.02\). Its angular deflection is below .005. Every point of the disk has material angular deflection below .01 from its center, so the degree-one ruling inverse places it in this bracket. On the whole disk the bare second form has operator norm
\[
 |\lambda|(1+\beta^2)/\{1.02+s(1-\beta_\alpha+\beta^2)\}<.043877<k_b,\qquad k_b=.045.
\]

Write \(V=T_jY-P\) and \(\Pi\) for orthogonal projection to the horizontal plane. The flat Cartesian material connection vanishes, hence \(D^2Y=n\,II\). Integration along the straight segment from \(c_j\) to \(x\) gives
\[
 \|DV\|\le k_b\rho,\quad |V|\le k_b\rho^2/2,\quad
 \|\Pi DV\|\le k_b^2\rho^2/2,\quad |\Pi V|\le k_b^2\rho^3/6.
\]
The second pair uses \(|n(x)-n(c_j)|\le k_b\rho\). For \(Z=X-P\), put
\[
 J=\chi k_b\rho+|\chi'|(k_b\rho^2/2+d),\quad
 J_{\rm xy}=\chi k_b^2\rho^2/2+|\chi'|k_b^2\rho^3/6.
\]
Then \(\|I_X-I\|\le 2J_{\rm xy}+J^2\). The numerator bound for the second form is
\[
 H_2=\chi k_b+2|\chi'|k_b\rho+\max(|\chi''|,|\chi'|/\rho)(k_b\rho^2/2+d).
\]
Its principal-curvature bound is \(H_2/(1-J)^2\). The exact rational consumer partitions \([a,b]\) into 2,048 closed cells and evaluates every sign using rational integers. Its outward results are \(J<.000695359,\ H_2<.430866,\ |\kappa|<.431214,\ \|I_X-I\|<5.791136\,10^{-7}\). In the core, rigid congruence and the R446 reach theorem give \(|\kappa|\le200/81\).

## Whole closed geometry and error

The changed disks have \(.999<|X_{xy}|<1.021,\ 1.19<|X_z|<1.21,\ |X|^2<2.51\). On the marked plateau, the R395 height bump has gradient below .00049 and value below \(10^{-7}\). Together with the preceding \(k_b\) bound this implies \(\|D(X-P)\|<.001\) there; the transition bound is smaller. Thus the outward normal has horizontal component below \(.001/.999\) and the correct vertical orientation. With \(R=69/80,\ W=(|X_{xy}|-R)e_\rho+X_z e_z\), the disks have \(W\cdot n>1.18\), and
\[
 R\,|X_{xy}\times n_{xy}|^2/(|X_{xy}|-59/160)^3<.000003599.
\]
The straight homotopy of each disk from the old marked plane to its new position keeps \(|X_z|>1.19\) and \(|X_{xy}|>.999\), fixes the outside edge, and avoids both singular sets of the two-angle projection. The unchanged exterior in each fitted field retains its own R418 or R420 two-sign curvature, support, size and transversality estimates. Hence every normal offset for \(|s|\le59/160\) is regular and transverse. Its two-angle projection has degree one by this homotopy. The offsets are strictly ordered along each fiber by the positive normal derivative as in R395. This proves a normal tube for the entire new surface, across all four joins. The bounds on initial diameter follow from the original full exterior norm enclosures together with \(2.51\) on the new disks.

The three original Gram lower witnesses lie on the unchanged active exterior, and both old fitted upper bounds exceed the new local bound. This gives the two stated strict separations. The six equatorial labels and both full radius-one marker-free circles also remain unchanged. The original all-\(O(3)\) material witness therefore gives \(\delta_{\rm mat}>.18691263\) for \(X^1\) and \(>.18691265489\) for \(X^2\). The upper and lower centers at argument zero have different pointwise Hölder exponents of the second form, retained under their local rigid motions. No new points of these exponents occur in the \(C^{2,1}\) transition. The chord joining these two centers changes from \(2H\) to \(2H+33/16000000\). Any congruence of the endpoint images must preserve both identified centers and that chord. The two compact endpoint images have positive Hausdorff distance modulo Euclidean isometries by compactness of \(O(3)\) and boundedness of all relevant translations.

The exact rational transition consumer is [3f95_strong_waist_four_frenet_patch_bounds.cjs](../scripts/3f95_strong_waist_four_frenet_patch_bounds.cjs) at commit c28ff7a7b661ae9e0b74d9f176bd58fd63235ad7. The actual six-jet evaluator [3f95_strong_waist_four_frenet_marked_positions.py](../scripts/3f95_strong_waist_four_frenet_marked_positions.py) uses the labeled exterior archive and time, and returns all six direct spatial derivatives. The mesh consumer [3f95_strong_waist_four_frenet_marked_meshes.py](../scripts/3f95_strong_waist_four_frenet_marked_meshes.py) writes three actual frames and tests the decimal facets. Its packet argument selects the exterior archive. A reproduction with different exterior coefficients defines another physical field requiring its own exterior receipts.
