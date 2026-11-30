# R424. Second strict whole-family metric refinement of the rolled waist

Let \(X_{64}\) be R422's closed torus and \(X_{128}\) the 128-span position below, over the same six charts and all phases \(0\le h\le\pi/3\). With the original fixed R395 tensor, including all four static marked germs, their relative spectral Gram errors obey
\[
.00463449<\epsilon(X_{128})<.005079927<.00516066991<\epsilon(X_{64}).
\]
The new family has \(D<3.699087171,\ \inf_h\mathrm{reach}(X_{128,h})/D>.10002467,\ \delta_{\rm mat}/D>.05581656\), and positive endpoint quotient Hausdorff distance. Three independently checked registered triangulations accompany this result. The point lower bound records how far this layer remains from \(10^{-6}\).

The 108-mode shoulder NPZ is `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`. The new two-band NPZ is `9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64`, with literal position coefficients `93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45`. The two 64-span Cartesian splines of R422 were embedded into the new space, which has 128 spans on each band and angular frequencies through 33. Eighteen accepted steps produced this field. Its starting shoulder, true arclength coordinates, clamps and marked target agree with R422. Its four small graph marks retain the original stationary material registration.

## A whole-domain upper bound and two point witnesses

Away from the common shoulder, the original R422 correlated evaluation tested five successive partitions of the new field. The rows, angular cells per row and surviving failed row counts were \((690,384,380),(760,768,685),(1370,1536,669),(1338,3072,808),(1616,6144,1040)\). These paid \(47/20\) of the \(13/5\) exact meridian width. The surviving 1,040 intervals all lie in the upper/lower outer-wall chart past the outer Hermite support. There the original unmarked harmonic profile has a stronger exact expression. In the moving cylindrical frame write \(c=\cos(3u'),s=\sin(3u')\), \(u'=u-h\), \(a=1/400\). Its Cartesian tangents at each angular point have components
\[
V=(r_v-3aB_vc,\ aB_vs,\ z_v+aC_vc),\qquad
U=(8aB s,\ r,\ -3aC s).
\]
The three first-order residuals vanish by the defining shooting ODE. Subtracting the exact original angular mean therefore leaves precisely
\[
a^2(8B_v^2+C_v^2)(c^2-\tfrac12),\quad
a^2(-24B_vB-3C_vC)cs,\quad
a^2(64B^2+9C^2)(s^2-\tfrac12).
\]
The extra 13b radial cap and the whole true \(X_{128}\) position correction supply \(\delta V,\delta U\). Add \(2V\cdot\delta V+|\delta V|^2\), \(U\cdot\delta V+V\cdot\delta U+\delta V\cdot\delta U\), and \(2U\cdot\delta U+|\delta U|^2\) respectively. This retains all nonlinear cross terms, including those involving the cap.

Each of the remaining intervals is bisected and its original meridian arclength enclosed with 262,144 directed cells. The exact angular nodes are midpoint rational turns in \(u'\), with both signs of each full normalized matrix evaluated there. For a fixed material radius every signed unit Rayleigh quotient is a trigonometric polynomial of degree at most \(d=2(33+1)=68\): conversion of Cartesian basis components to the moving cylindrical frame raises degree by at most one, and the frozen diagonal normalization on this unmarked region is angle-independent. At a global extremum the first derivative vanishes. Bernstein's second-derivative inequality and a nearest sample at distance at most \(\pi/N\) give the rigorous norming factor \(1/[1-(d\pi/N)^2/2]\). This applies to the maximizing signed Rayleigh direction held constant, with \(N=1536\). All 2,080 closed radial intervals passed and their largest upper was \(.005012413756427843\). Combining with the prior accepted cells and the unchanged R419 shoulder gives the recorded whole upper \(.0050799260509067235\). The terminal receipt SHA-256 is `3e78669552538381b3cd66e6e576bc4b464ded460492fe80bffe7f07c92cf04f`.

For comparison, the R422 positive witness uses \(v=9933/10000,\ u-h=0\) on the true upper outer wall and has lower \(.005160669911386913\). On the new field choose the lower outer wall \(v=2451/2500,\ (u-h)/(2\pi)=-1/90\) and the rational direction with components \(-8944688506841069/9007199254740992,\ -8474662207562345/72057594037927936\) in the whitened frame. Its signed quotient is in \([.0046344908993649,.0046487229667700]\). The full circle, phases and upper/lower material orientation are included in the upper bound.

## Complete geometry and registered motion

Re-evaluating the R422 six-jet and normal-offset consumers on this exact 128-span archive gave \(522,360,474,354,184\) tested radial rows, leaving \(180,237,177,92,99\). The subsequent two-dimensional levels used \(3072,6144,12288,24576,49152\) angular cells per full circle and actually tested \(304128,294132,481784,622228,1596\) spatial cells. The final uncovered mass was zero against total \(13/5\); the final receipt SHA-256 is `e0bb8e219379721fec2f9876f18d08c525f46e565e5e4d1c38c0d34bd3093e8f`. On both covered sides the signed curvature margins for \(100/37\) exceed \(1.85478566\,10^{-7}\), \(W\cdot n>.37059727,\ \rho>.42609863\), the offset comparison is \(<.07125065\), and \(|X|^2<3.420811474\). Along the homotopy to the rolled parent, \(\rho>.42609863\) and the squared distance to the toroidal core exceeds \(.16797905\). With the precisely unchanged R419 shoulder, these are the regularity, strict transversality and degree-one hypotheses of the global normal-tube argument in R421–R422. They give reach at least \(.37\).

The true equatorial six-label calculation gives \(\delta_{\rm mat}>.20647034674346\), using all rigid motions including reflections. At the four individually identifiable Hölder centers the upper/lower horizontal Jacobian determinant exceeds \(.92487163\); each position increment has norm \(<6.196865\,10^{-6}\). Allowing these perturbations leaves a change of the distance between the identified upper/lower pair greater than \(.01933883663\) at the two phases. Thus the end images are noncongruent.

The meshes use the complete two-band parent and the same material triangulation as R422. Integer validation on their actual ASCII decimals gives 6,360 vertices, 19,080 edges, 12,720 triangles, one oriented link per vertex and one regular ray preimage in every file. Each is an embedded torus.

| Phase | Bytes | Mesh SHA-256 |
|---|---:|---|
| \(0\) | 3,907,055 | `72f4e07a6277565d8320de0744aec7230fe1309bf0b1bff312a4ed1d4b46ae43` |
| \(\pi/6\) | 3,904,266 | `293dcaad98ab03562d4030dbdb27b56550e6c4f6e01c98123365f60565fc0619` |
| \(\pi/3\) | 3,906,431 | `3ab9f33dff381e7e701fea5203aded429af968619da3e592669d059c1a572a61` |

For reproduction, start the five R422 Gram levels with the new archive, threshold \(.00508\), 256 radial cells and angular grids \(384\cdot2^j\) for \(j=0,\ldots,4\). Pass the fifth receipt to `3f95_strong_waist_rolled_outer_native_gram.py SHOULDER CHILD PRIOR --angles 1536 --split 2 --out final.json`. The rational point is the default input of `3f95_strong_waist_rolled_rational_site.py CHILD`. Use the original short geometry consumers with the new archive, 32,768 arclength cells, whole-circle radial starts \(192\cdot2^j\), angular starts \(384\cdot2^j,\ j=0,\ldots,4\), then the five angular refinements listed above. `3f95_strong_waist_two_band_meshes.py SHOULDER CHILD DIRECTORY` writes and verifies the three registered meshes.
