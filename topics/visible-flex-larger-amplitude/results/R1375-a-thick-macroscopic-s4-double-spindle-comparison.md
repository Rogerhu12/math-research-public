# R1375 — A complete macroscopic reciprocal double spindle has certified all-time geometry

Use the closed material family and the four-step regeneration in the [complete cold replay note](../notes/2026-12-07-s4-double-spindle-cold-replay.md). This certificate concerns the actual J=5, M=8 fitted shoulder with SHA-256 `ae08ac4402507d1074873df7ab83eedf2fd31e7be8d5e46ec91b5383a08342a1`. It covers the entire parameter interval $27/40\leq a\leq27/40+1/4096$ and every material point. Its conclusions are

$$
D_a<2.729,\qquad \operatorname{reach}(Y_a)\geq0.275,\qquad
\delta_{\rm mat}>0.61951>0.227D_0,\qquad \delta_E>0 .
$$

The family is a comparison for the fixed-metric question. Its sampled Gram discrepancy against the replay's single frozen tensor reaches 0.5147169969.

## Exact definition of the verified field

The runtime exporter reads the regenerated field and writes its coefficients, the eight internal knots and the width in hexadecimal binary64 form. Regard these recorded numbers as exact real constants. On each of the nine distinct knot intervals the northern shoulder has the following form

$$
X(t,q;a)=\sum_{i=0}^2 h_i(t)W^i \partial_s^i X_a^{\rm cap}(R,q)
+\sum_k \bigl(A_k(t)\cos(kq),\,C_k(t)\cos(kq),\,S_k(t)\sin(kq)\bigr).
$$

The first three functions are the left quintic Hermite jet polynomials. The Fourier coefficient functions are sums of right quintic Hermite jet polynomials and clamped quintic B-splines. The recombined base includes the axial contribution $-Wh_4(t)$. Negative horizontal Fourier indices reverse the sine contribution. The outer axial mean $x_c$ is the sole constant-position waist coefficient and is independent of $a$. At the waist the reciprocal operation is $A(x,y,z)=(2x_c-x,z,-y)$ and the material azimuth advances by $\pi/2$. Its second jet has signs $+,-,+$ under the radial chart reversal. The left jet equals the complete analytic cap jet. These identities give a closed oriented $C^2$ sphere as an abstract parametrized surface.

Write $v=X-(x_c,0,0)$ and $Z=X_t\times X_q$. The directed verifier checks the diameter via $2|v|$, the regularity via $|Z|$, and the outward support via $v\cdot Z/|Z|$. For the curvature let $g$ be the physical two-by-two Gram matrix and let $B_{ij}=Z\cdot X_{ij}$. For each sign it checks positive diagonal entries and positive determinant of
$$
(3.62)|Z|\,g\ \pm B .
$$
This is precisely the strict two-sided principal curvature bound when $Z$ is nonzero.

## What the interval computation covers

The quarter $0\leq q\leq\pi/2$ covers the full northern cap and shoulder up to their two spatial mirror symmetries. The reciprocal copy covers the south. On each radial knot span the routine differentiates the B-spline control net and evaluates the resulting curves by de Boor recursion. It combines the midpoint value and an enclosure of the derivative over the complete subinterval. The cap jet and its angular derivatives use elementary interval arithmetic through angular order three. The centered angular mean-value enclosure is intersected with its direct interval evaluation. Products with the independent coefficient functions enclose all six Cartesian jets.

Elementary operations expand the bounds to the neighboring binary64 numbers. Square roots use the IEEE square root and neighboring endpoints. Sine and cosine use alternating Taylor bounds with centered derivative enclosures. Arctangent applies four positive-denominator half-angle reductions before its alternating series. The incomplete elliptic integral in the cap uses the binomial series for the square root and the recurrence for the integrals of even sine powers. With $m=a^2$ the omitted tail is bounded by $1.16 m^{34}/(1-m)$. All its arguments lie between zero and $R=23/20$. The quarter-of-$\pi$ endpoints use adjacent binary64 bounds on $\pi$.

For the cap use $u=\arcsin(\sin(s)\sin(q))$, longitude $\phi=\operatorname{atan2}(\sin(s)\cos q,\cos s)/a$, $d=\cos u$, $e=\sqrt{1-a^2\sin^2u}$, and $z=\int_0^u\sqrt{1-a^2\sin^2v}\,dv$. The outward unit normal is $(e\cos\phi,e\sin\phi,a\sin u)$. Since $x_c<0$, squared centered distance is bounded above by $(ad-x_c)^2+z^2$. Outward support is $ade+a\sin(u)z-x_c e\cos\phi$, with $\cos(R/a)\leq\cos\phi\leq1$. The cap principal curvature bound is $e_R/(a\cos R)$. A one-dimensional interval subdivision of $u\in[0,R]$ verifies the distance and support bounds, including the pole.

The adaptive run used 10 initial radial subdivisions on each knot span, 64 initial angular subdivisions, the full $a$ interval without splitting, and up to five simultaneous bisections in the two spatial coordinates. Every accepted box proves all the shoulder inequalities above. The complete partition had 1,258,167 accepted boxes among 1,675,636 visited nodes. The smaller audited bounds, rounded outwards for display, are

| Region | Upper centered diameter bound | Lower outward support | Further bounds |
| --- | ---: | ---: | --- |
| Two caps | 2.703642 | 0.599668 | $\max|\kappa|<2.856630$ |
| Two shoulders | 2.728951 | 0.329615 | $\max|\kappa|<3.62$ and $|Z|>0.550247$ |

## Embedding and complete reach

Fix $a$, set $c=(x_c,0,0)$, and let $\nu$ be the verified outward unit normal. For $|d|\leq0.275$ consider $X_d=X+d\nu$. The curvature inequality makes $X_d$ an immersion with the same oriented normal as $X$, since $0.275(3.62)<1$. Its support is
$$
(X_d-c)\cdot\nu=(X-c)\cdot\nu+d>0.
$$
The radial projection of $X_d$ from $c$ to the unit sphere is therefore a local diffeomorphism. The material sphere is compact and connected. Its projection is onto and gives a covering of the simply connected unit sphere, hence a single sheet. In particular every fixed offset is an embedded radial graph. If $R_d(\omega)$ is its radial distance along direction $\omega$, differentiating at fixed $\omega$ and taking the normal component gives
$$
\partial_dR_d(\omega)=\frac{1}{\omega\cdot\nu}
=\frac{R_d(\omega)}{(X_d-c)\cdot\nu}>0 .
$$
At different offsets the radial graphs are disjoint. Every nearest-point candidate within distance 0.275 lies on such a normal, so the normal injectivity gives a unique nearest point. This proves the full reach claim for every $a$.

## Material and unlabeled displacements

At radial station $t=23/100$, take two northern half-turn partners at a material azimuth and include their two southern copies. Centering at $c$, the source and target four-point configurations have axial coordinates $(z,z,-z,-z)$ and $(z',z',-z',-z')$. The horizontal vectors are $(u,-u,Ju,-Ju)$, where $J$ is the fixed spatial quarter-turn, and the corresponding rotated set built from $u'$. Their centered cross-covariance has axial singular value $|zz'|$ and two horizontal singular values $|u||u'|/2$. Consequently the least RMS displacement under all Euclidean motions is
$$
\sqrt{(|z|-|z'|)^2+(|u|-|u'|)^2}.
$$
It is attained at every one of the four marks by a horizontal rotation and the matching choice of axial sign. Taking the original angle 0 and its material quarter shift $\pi/2$ in the initial field, the directed computation gives a lower bound 0.61951. At both endpoints $a=27/40$, with the exact material return established in the movie construction.

Physical images at different $a$ are distinguished by the enclosed volume. For the closed oriented family its derivative is the shape derivative $\int X_a\cdot\nu\,dA$, where the subscript denotes a parameter derivative in this formula. In each shoulder box the code encloses $X_a\cdot(X_t\times X_q)$ and sums its lower endpoint times the directed rectangle area. The derivative of the axial cap height $z$ is bounded between $-aJ/e$ and $-aJ$ with $J=(u-\sin u\cos u)/2$. This follows directly by bounding the reciprocal square root in its defining integral. All shoulder coefficients are independent of $a$, so only the three exact mouth jet terms require differentiation.

On a protected cap the normal speed is $ed+a\sin(u)\,\partial_a z$. Uniformly it is bounded below by
$$
e_R\cos R-a^2\sin(R)\frac{R-\sin R\cos R}{2e_R}.
$$
The total intrinsic area of the two caps is $4\pi(1-\cos R)$. The mirror symmetries and the reciprocal copy multiply the northern shoulder quadrant integral by eight. The directed lower bound for the total volume derivative is 4.83503 throughout the entire $a$ interval. Hence the volumes at phases 0 and $\pi/4$ differ by more than $4.83503/4096$. Their embedded image sets cannot be congruent. The infimum of their Hausdorff distance over Euclidean motions is positive, since rotations are compact and translations in any minimizing sequence are bounded.

## Replay

Run the four steps of the comparison replay to generate `work/body2.json`. Then run

```bash
python computations/export_s4_surface.py work/body2.json work/body.fit
g++ -O3 -std=c++17 -fno-fast-math -ffp-contract=off computations/cert_s4_global.cpp -o work/cert
work/cert work/body.fit 10 64 1 5
```

The verifier uses no fast-math flags. The runtime control file SHA-256 was `7063c762dc2202aab694e636953140f17cf9c2b5c909788084a5762fcf93432c`. The verifier and exporter source SHA-256 values were `f4febf1851530215adca248baaaebba1e662c3e28e4aea0cc50bf11ea56b1043` and `cf52a3adccbbda3916381a7309adfcaaab4b57d09e461046f150af4992da9c8c`. The two-line directed receipt had SHA-256 `6aadc7245abd025a8b6e85e26a54c9b19a3f78b07f632b6e35da8a82d646753d`.


## Independent audits and the remaining common-metric problem

The root read the complete cold axis optimizer, actual whole-shoulder Cartesian fitter, all-time world and material mesh generator, hexadecimal exporter, directed geometry source and this proof. The negative constant axial center required by the cap distance estimate is part of the checked fitted input. The fixed source parameters $R=23/20$ and $a_0=27/40$ define exact rational values in the analytic cap formula; the floating-point Python evaluation approximates that same formula, while the fitted width, spline knots and controls are the exported exact binary64 constants.

The root independently compiled and ran the entire 10×64×1 initial partition with five subdivision levels on the actual 7063c762 runtime control file. It returned actual exit0 with 1,675,636 nodes, 1,258,167 accepted boxes, zero unresolved boxes, $D_{\rm shoulder}<2.728950386$, support $>.32961564022$, rank $>.55024770945$, material lower bound $>.6195109970$, and volume derivative $>4.83503180140$. These are the same accepted bounds as the first complete run.

A separate global auditor read all generators and the interval proof, and independently used a different 12×64 initial partition. Its 1,599,992 nodes and 1,201,722 accepted boxes also left zero unresolved boxes, with shoulder diameter $<2.729074$, support $>.27870009>.275$, rank $>.55424487$, the same curvature threshold 3.62 and volume derivative $>4.82856978$. The latter partition is a slightly less sharp valid enclosure of the same field, not a different fitted object. That full independent log has SHA-256 2088dfcc0c81fab020d62cfb22b3a15ddd2fa24e247ed38f58159fb2c19e5abc.

The complete cold chain was regenerated twice from empty runtime directories and produced identical fitted words. Replacing its dependency with the already published e0b2374b source leaves the imported field functions unchanged and reproduces all 17 phases and three material meshes literally. The public workflow also repeats the entire cold chain before its continuous certificate; no precomputed fit or mesh is an input.

This single family pays the closed-family regularity, full-time embedding, actual reach, macroscopic material motion and positive image-change conditions. Its actual common-metric discrepancy is still about .5147 on the reported test, and it has no fixed-metric convergence sequence. Its geometry cannot be added to the ppm estimate of the different R1373 torus. Subsequent shoulder or time-field corrections must be checked on their own actual world.

## Completed public cold replay

The complete returned log of public run [47741844041](https://github.com/Rogerhu12/math-research-public/actions/runs/47741844041), job 146374582614, has been read. It completed successfully from source commit 4a1f8b55f566e81ab6460a491fc1012282152722. The job actually pulled that same main commit and immediately compared the root, topic and definition README files with its recorded base; all three differences were empty.

This cold runner generated a different binary64 fit, with control file SHA-256 a0a148891d246b97e3c49af1df34edc0a34a0d702e1cf1508b25fd7baa88de00 and complete shoulder JSON 2335c9c34dabe9fd826d57b398f2017657515e42e72b4766370e317373cdd1da. The interval verifier ran on that actual new fit. It accepted 1,258,167 boxes after 1,675,636 nodes, with zero unresolved boxes. Its shoulder diameter bound is 2.7289503857737, support lower bound .32961564022131, rank lower bound .55024770945755, material lower bound .61951099700362 and volume derivative lower bound 4.8350318014074. Thus the published geometric argument is independently certified for this actual public word as well.

The whole 17-phase diagnostic still returns relative Gram .5147169968568062, centered initial diameter 2.727107406517699 and material ratio .22715450701656945. All three same-material meshes have 12,194 vertices and 24,384 faces; their actual files are about 1.16 MB each. The successful geometry job does not change the common-metric failure.

Artifact 16026007499 contains the full generated fields, three meshes and logs. The root downloaded it, verified the complete ZIP SHA-256 36d82435d4a8ee2eec907cca5b87602dccc611b388e2c6f72de0f230bee2bd53, and independently hashed the runtime fit and meshes. Generated arrays remain runtime artifacts.
