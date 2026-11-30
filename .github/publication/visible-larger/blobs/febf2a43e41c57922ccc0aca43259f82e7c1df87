# R1068. The complete rigid-end material chord budget and paid angular regions for a fixed donor metric

Run132 holds the true initial Cartesian metric of its **own** reconstructed normal-budget annulus fixed. Positive-time shoulder words can change the whole three-dimensional shoulder. Its inner disk and outer rigid body still have prescribed positions at every phase. Here the two moving boundary labels are independent. The result is an exact all-angle boundary-length criterion, a reduction from every pair of material points in the rigid pieces to their two joining rims, and lower bounds valid for every initial material path. A reflection estimate pays a two-dimensional open family of distinct-angle endpoint pairs on the identified Run125 word. A separate allowance is unconditional on each actual Run132 donor at the stated relative metric tolerance.

Use \(a=1,b=1.9,\theta=.163\). Write \(S=R_y(\theta)\) in the source convention \(S e_x=(\cos\theta,0,\sin\theta)\), \(Q=R_z(\alpha)\), \(0\le\alpha\le\pi\), and \(e(q)=(\cos q,\sin q,0)\). The held inner material rim is \(I(q_i)=Sa e(q_i)\). The outer rim is \(O_\alpha(q_o)=SQS^TQ^T b e(q_o)\). The initial outer rim is horizontal. Rigid frames, both labels and \(\theta\) are the ones in Run125 `df04d8ca30c062ea1990ee8da3f406cae061da2d`. Run132's full-budget material-route implementation is `scripts/resume_20261129/r1057_two_rim_material_routes.py` Git blob `a47543b8d51cdf3eeab240289c3a8a88acc148b0`; it computes actual fixed-initial three-entry Gram lengths with both angular, radial and diagonal graph edges, positive quadratures of orders five and nine, and available entire grip chords. The statements here preserve the original Run132 scientific input and budget and involve no additional fitted stages.

## Exact worst phase and the all-pairs condition

After a common rigid inverse the dot product between endpoint radius vectors is
\[
 ab\,[\cos\theta\cos(q_i-\alpha)\cos(q_o-\alpha)+
                   \sin(q_i-\alpha)\sin(q_o-\alpha)].
\]
Let \(\delta=q_i-q_o\), \(\Sigma=q_i+q_o\), \(d=|I-O_0|\). Since the only moving harmonic is \(\cos(\Sigma-2\alpha)\), a full half-turn gives the exact squared maximum
\[
 \begin{split}
 M^2(\delta)
   &=(b-a)^2+4ab\sin^2(\theta/2)
                      +4ab\cos^2(\theta/2)\sin^2(\delta/2),\\
 M^2-d^2&=4ab\sin^2(\theta/2)\sin^2(\Sigma/2).                               \tag{1}
 \end{split}
\]
This separates the initial actual marked orientations from the maximum over phase at those same fixed material labels. Each maximizing phase satisfies \(2\alpha=\Sigma\bmod 2\pi\). The result includes either endpoint of the allowed phase interval.

Let \(D_g\) be the intrinsic distance on the **whole fixed initial closed material shell**, with its actual three metric entries. Every material path on a family satisfying \(g_\alpha\le(1+\varepsilon)g_0\) has spatial chord no greater than \(\sqrt{1+\varepsilon}\) times its original length. In particular
\[
        (1+\varepsilon)\,D_g(I(q_i),O(q_o))^2\ \ge\ M^2(q_i-q_o)
        \quad\text{for every }(q_i,q_o).                                        \tag{2}
\]
The same inequality on every joining-rim pair is **equivalent** to the endpoint-length test on every material pair with one point anywhere in the grip and the other anywhere in the fixed-shape exterior. Indeed any connecting path must encounter an inner rim \(i\) and subsequently an outer rim \(o\), by the material topology. Its first and last subpath lengths bound the two Euclidean end chords at the initial configuration. Each of those end chords is preserved by the corresponding rigid motion, even if an original subpath takes an excursion out of that piece. The middle subpath length is at least \(D_g(i,o)\). Apply (2) and the Euclidean triangle inequality, using \(\sqrt{1+\varepsilon}\ge1\) on the other two subpaths, and take the infimum over paths. Necessity follows by choosing the rim endpoints themselves. This equivalence concerns the length obstruction; it asserts no existence of an immersion interpolating these ends.

For every actual donor, regardless of its fitted coefficients, \(D_g\ge d\). Thus the complete explicit domain
\[
       4ab\sin^2(\theta/2)\sin^2(\Sigma/2)\le\varepsilon d^2                    \tag{3}
\]
already satisfies (2). At \(\varepsilon=10^{-6}\) it contains \(|\Sigma\bmod 2\pi|\le.008\) at **all** differences, where distance to \(2\pi\mathbb Z\) is meant. Indeed \(d\ge.90\) and \(4ab\sin^2(.0815)<.0505\). At exact tolerance the complete antidiagonal \(\Sigma=0\bmod2\pi\) follows directly. A same-longitude estimate alone supplies neither (2) for all other angles nor the quantitative regions below.

The exact maximum is relevant even to the existing terminal budget: on a uniform grid \(\alpha=k\pi/64\), the largest squared-chord maximum that could be missed under (1) is bounded by \(ab(1-\cos\theta)(1-\cos(\pi/64))\). That scale is larger than \(10^{-6}(.90)^2\). The four additional phases improve particular labels. Evaluating (1) analytically requires no new phases. A positive difference against a quadrature route becomes a rigorous obstruction only with a genuine **upper** bound on the length of that route. The shortest length in a finite graph and two agreeing floating quadratures do not by themselves give an outward quadrature bound or the full intrinsic distance. Likewise, travelling first along an available disk chord to a same-ray path cannot reveal a stricter angular obstruction by itself if the full phase requirement of that latter path is already paid: the triangle inequality makes the total path long enough for the combined endpoint chord.

## A separator for every path and an open two-angle sector

For any selected material radius \(r_*\in(a,b)\), its entire material circle separates the two rims in the closed sphere. This holds for paths dipping into the disk, outer roof, side or bottom. Let \(N\) be any fixed unit vector and let \(h\) be a lower bound on \(N\cdot F_0(r_*,q)\) for all \(q\). Write \(U=N\cdot I(q_i)\), \(V=N\cdot O_0(q_o)\). If \(U,V\le h\), every connecting path meets the plane \(N\cdot X=h\). Reflect the initial outer endpoint about that plane. The triangle inequality on the two parts of the original spatial path then gives
\[
     D_g^2\ \ge\ d^2+4(h-U)(h-V).                                                \tag{4}
\]
No choice or monotonicity of the angular coordinate along a path is imposed. A tangent-plane projection at just one measured label would not furnish this separator.

For a Run132 donor of the prescribed form, choose \(r_*=\sqrt{ab}\), \(N=S_{\theta/2}e_z\) in the source convention. At this material gate the seed tilt is exactly \(\theta/2\) and the whole seed circle is planar at height \(H_g=H(\sqrt{1.9})\) along \(N\). If \(C\) is an upper bound on that particular donor's maximal row sum of absolute physical coefficients, the B-spline partition and the unit trigonometric factors give \(h=H_g-C\). The endpoints have \(U=a\sin(\theta/2)\cos q_i\) and \(V=-b\sin(\theta/2)\cos q_o\). Consequently (4), or its version at any other material radius with its own seed normal, is an all-angle test on directly specified physical data. In particular whenever
\[
 U,V\le h,\qquad
 4(h-U)(h-V)\ \ge\ 4ab\sin^2(\theta/2)\sin^2(\Sigma/2)                         \tag{5}
\]
the exact chord budget is paid against **every** initial material path for those labels. This is a sufficient domain for (2) at \(\varepsilon=0\).

The actual source arch has crest .130 at \(u=(r-1)/.9=.5\) and zero first derivative there. Its normalization denominator is at least .0575, so \(\sup|H_{uu}|\le .130/.0575<2.261\); the integral and curvature breakpoints are proved in R1065. Since \(1.378<\sqrt{1.9}<1.379\), \(.42<u_g<.422\). Thus \(H_g\ge .130-2.261(.08)^2/2>.12276\). The immutable **Run125** normal-budget primary `87a1af4292e50844adc96d17d34b43c018bdc40e`, 58131 bytes, SHA256 `fa01ec26c70b8d8a7e5e2f787b4bed86a135c6d085afe5ffee368960d7e7e6e3`, identified in R1064, provides \(C\le.095703\). For this word take \(h=.0269\). For all
\[
                         \cos q_i\le-.8,\qquad \cos q_o\ge .8,                  \tag{6}
\]
the left side of (5) exceeds \(4(.0269+.8\sin(.0815))(.0269+.8\cdot1.9\sin(.0815))>.055\). The largest possible right side is \(<.0505\). The squared-length margin exceeds .0045 throughout the product of these two closed sectors, including their entire open interiors and genuinely different longitudes. This statement is proved for the identified initial geometry, independently of any all-phase Gram estimate or continuous reach assumption.

When Run132 actually reconstructs its donor, its own coefficient sum or a sharper gate-height bound enters the same formula. For example \(C\le.095703\) suffices for (6) just as above. The new computation's parent identity and coefficient sum do not follow from the identity or the reported norm of the old Run125 word.

## Finite endpoint jets give a second, independent strict margin

A chord from an initial inner rim point to an outer rim point generally meets the two clamped endpoint planes at nonzero angles. An explicit collar estimate makes this constraint uniform. Put \(v=(O_0-I)/d\) and write the exterior and grip normals as \(n_o=e_z\) and \(n_i=Se_z\). Then
\[
 \zeta_o=|v\cdot n_o|=a\sin\theta|\cos q_i|/d,\qquad
 \zeta_i=|v\cdot n_i|=b\sin\theta|\cos q_o|/d,\qquad
 \gamma_j=(1-\zeta_j^2)^{1/2}.
\]
These are initial geometry statements on the actual endpoints.

Use the material circle \(x=1-t\) just inside the roof. In the static frame its true point \(Y\) differs by at most \(\eta\) from the corresponding planar material point at radius \(b e^{-Lt}\). Define \(\Delta_o=b(1-e^{-Lt})\). For any last subpath from that circle to \(O_0\),
\[
 |O_0-Y|-v\cdot(O_0-Y)\ \ge\
       (1-\gamma_o)(\Delta_o-\eta)-\zeta_o\eta .                                 \tag{7}
\]
Its chord has length at least \(\Delta_o-\eta\) and normal component in the endpoint plane frame at most \(\eta\), which proves (7) by resolving the scalar product. The analogous initial subpath to \(x=t\), in the tilted grip frame, gives the same bound with \(\Delta_i=a(e^{Lt}-1)\), \(\zeta_i,\gamma_i\). Any path meets these two circles in the specified order on some subpaths. On the remaining subpaths use length at least their signed projection onto \(v\), and retain the positive parts of the two independent endpoint deficits. Thus their sum is a lower bound for \(D_g-d\). This argument controls every actual initial path, with no hypothesis on geodesic curvature during the later deformation.

For the identified Run125 word, R1065 proves on both true first spans the radial bound \(\eta=(3\cdot10^5)t^3/6\) for \(0<t\le .001\), derived from the actual spline/seed coefficients and the full vanishing two-jet. Choose \(t=10^{-6}\); \(\eta=5\cdot10^{-14}\), \(\Delta_o>1.2\cdot10^{-6}\). If \(|\cos q_i|\ge .1\), then \(d\le a+b=2.9\) gives \(\zeta_o>.0055\). Using \(1-\sqrt{1-\zeta_o^2}\ge\zeta_o^2/2\) in (7) gives \(D_g-d>1.8\cdot10^{-11}\). Hence \(D_g^2-d^2>3.24\cdot10^{-11}\). If \(|\cos q_i|<.1\) and \(\mathrm{dist}(\Sigma,2\pi\mathbb Z)\le4\cdot10^{-5}\), one has \(|\cos q_o|<.101\), \(U<.0082\), \(V<.0157\). The lower bound (4) using \(h=.0269\) gives a squared margin greater than .0008. In both cases (1) demands at most \(.0505(2\cdot10^{-5})^2<2.03\cdot10^{-11}\). Therefore the **entire** strip \(\mathrm{dist}(\Sigma,2\pi\mathbb Z)\le4\cdot10^{-5}\) satisfies (2) at exact tolerance, with positive margin, on this original word. The estimates near axial endpoints use the actual gate arch; a strict collar bound from their normals alone would disappear on the common axis. The larger band (3) at positive tolerance applies without these donor-specific estimates.

Equations (4) and (7) also specify a directly verifiable initial-metric certificate for the actual future donor, in terms of its own gate and collar data. Because each ordinary Run132 reconstruction establishes its own fixed target, a return of a new coefficient identity must be distinguished from an exact remeasurement of the old word. Outside the proved subsets or other inputs satisfying the stated inequalities, neither successful material routing nor an obstruction has been established here. The full-time three-component fit, possible curvature or normal-ball failure, all-geometry convergence and even sufficiency of the endpoint budget for an actual realization remain separate matters.
