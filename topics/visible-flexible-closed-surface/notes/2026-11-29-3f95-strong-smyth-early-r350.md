# A CMC Smyth disk at the true early R350 mouth

At the 162nd of the 256 native coast spans, retain the actual R350 quartic and coast fields. Their registered SHA-256 are respectively
`924dccf1e8fd76c5eabaa426d679238937d6532fc4c012adfa6aea2b8a4c220d` and
`03ac2d5f50933a758c7fbfc271c4ba270e0b6430a23011f8f06cc4f745c3b399`.
The coast coordinate there is \(Y=.31(162/256)=.196171875\). This restriction retains its continuous R350 bounds. The new bridge length is \(L=.23\). Its donor has pole height \(h=1.86\), conformal radius parameter \(R=1.994\), and \((\eta,\xi)=(-1.86,.0645)\). The parameter \(R\) is the scaling of the conformal chart. It differs from the ambient cylindrical radius at the junction.

## Exact donor on the entire closed parameter disk

Use the conformal Gauss equation for constant mean curvature \(H=\eta/R\) and holomorphic Hopf differential \(Q=qz\,dz^2\), with \(qR^2=\xi\), in the unit coordinate \(t=|z|/R\). Conventionally the normal entries of \(II\) are \(H I+2\Re(Q)\). With \(\lambda(0)=\lambda'(0)=0\),

\[
\lambda''+\lambda'/t=-\eta^2e^{2\lambda}+4\xi^2t^2e^{-2\lambda}.
\]

The radial metric is \(R^2e^{2\lambda}(dt^2+t^2du^2)\). The radial solution is regular and analytic in \(t^2\) at zero by the radial integral equation; Picard iteration is a contraction on a sufficiently short centered disk. Codazzi follows from holomorphicity and constant \(H\). The fundamental theorem of surfaces then supplies a regular immersion on the simply connected disk once the scalar solution has continued to \(1\). The reflection and rotation by \(2\pi/3\) preserve both forms and their anchored frame. They give the specified ambient \(D_3\) action.

In the orthonormal physical radial, angular, normal frame \(V,U,N\), the ODE on a fixed ray is
\[
X'_t=R e^\lambda V,\qquad
V'_t=\ell N,\quad U'_t=mN,\quad N'_t=-\ell V-mU,\quad
\ell=\eta e^\lambda+2\xi t e^{-\lambda}\cos3u,\quad
m=-2\xi t e^{-\lambda}\sin3u.
\]
The center is \(h e_z\). The initial frame consists of the rotating horizontal polar pair and \(+e_z\). Thus the exact rim jets in outward meridional arclength are \(X,V,(\eta+2\xi e^{-2\lambda(1)}\cos3u)N/R\). These specify a noncircular physical two-jet. The bridge reverses the first radial jet at this end.

Here are full-disk estimates valid for \(-1.88\le\eta\le-1.84,\ |\xi|\le.07,\ 1.97\le R\le2.02,\ 1.84\le h\le1.865\). Compare with \(\sigma=-\log(1+\eta^2t^2/4)\), the exact \(\xi=0\) sphere. Write \(D=1+1.88^2/4,\ d=.007\). The inverse of \(\partial_{tt}+t^{-1}\partial_t\) with zero central data preserves positive upper bounds, and sends \(t^{2j-2}\) to \(t^{2j}/(2j)^2\). If \(|\lambda-\sigma|\le dt^4\), the equation for their difference implies
\[
|\lambda-\sigma|\le \frac{.07^2D^2e^{2d}}4 t^4+
  \frac{2(1.88)^2e^{2d}d}{36}t^6 < d t^4 .
\]
The regular central expansion gives initial coefficient difference \(\xi^2/4\). The strict inequality closes the bootstrap and gives continuation to \(t=1\), including bounded derivatives from the scalar ODE.

The real frames solve skew systems. Variation of constants between the orthogonal propagators gives the operator-norm difference
\[
 \|O-O_0\|\le 1.88e^d d\,t^5/5+.07 D e^d t^2<.136t^2 .
\]
The Hopf part has generator norm \(2|\xi|t e^{-\lambda}\), independent of angle. Comparing \(X_t\) and \(X_{0t}\), then integrating, gives
\[
 |X-X_0|/R \le e^d d\,t^5/5+1.88e^d d\,t^6/30+.07 D e^d t^3/3 < .047t^3 .
\]
For the sphere put \(S=R/|\eta|\), \(c=h-S\), and note that \(X_0=c e_z+S N_0\). In its orientation
\[
 N_{0z}=(1-\eta^2t^2/4)/(1+\eta^2t^2/4),\qquad
 V_{0z}=-|\eta|t/(1+\eta^2t^2/4).
\]
Consequently \(|X_0|\le h\) and \(X_0\cdot V_0=cV_{0z}<-.72t\) for \(t>0\). The perturbation in the latter product is at most \((2.02\cdot .047+1.865\cdot .136)t^2<.35t^2\). The exact ambient norm decreases along every noncentral ray, giving \(|X|\le h\le1.865\). The cap-to-arm distance estimate uses
\(\sqrt{(\rho+2.197)^2+(z+.233)^2}\). The map from a point to this quantity is 1-Lipschitz in \((\rho,z)\). Its sphere supremum is bounded by \(S+\sqrt{2.197^2+(c+.233)^2}\), and allowing the frame comparison gives a complete donor bound \(<3.632\). Thus every pair of opposite disk points is at distance at most 3.730.

The minimum \(z\) exceeds .71 by the same spherical comparison. For the registered R347 field \(W=(x,y,\lambda_W(z))\) one has \(|\lambda_W(z)-(z-.79)|<.08\) there. Put \(S_-=1.97/1.88,\ S_+=2.02/1.84,\ c_-=1.84-S_+,\ c_+=1.865-S_-\), and \(a=\max(|c_--.79|,|c_+-.79|)\). Its outward support satisfies
\[
 W(X)\cdot N\ge S_- - a-(S_++a).136-.047(2.02)-.08 >.66 .
\]
The absolute principal curvatures obey
\[
 |\kappa_i|\le (1.88+2(.07)D^2e^{2d})/1.97<1.22 .
\]
These disk-wide statements concern the exact immersion. The script function `whole_disk_bounds()` checks all scalar inequalities with rational arithmetic and \(e^z\le(1-z)^{-1}\). A full closed normal-tube conclusion requires the joining annulus to pay its own bounds.

## Numerical bridge experiment

A preliminary, independently integrated FD/RK4 3072-angle model of the waist and the full 512 cylindrical threefold incoming harmonics suggested this earlier cut. It was paired with the actual Smyth radial frame equations. Common independent angular/radial observations of one frozen radial metric gave the following relative Gram peak:

| Chebyshev bands × free threefold harmonics | Peak | Max absolute curvature |
|---|---:|---:|
| 7 × 7 | .0104038009 | 8.439 |
| 8 × 8 | .0091753114 | 8.732 |
| 9 × 9 | .0067172303 | 8.653 |

The last three-component level accepted 15 minimax steps, with sampled \(W\cdot N>.7814\) and the cap-to-arm bound \(<3.481\) on the annulus. Those sample values refer to the independent input and do not establish equality to the registered R350 arrays.

The standalone pilot first regenerates and matches both complete R350 hashes, then reads the full knot-162 anchored spectral two-jet superposed on the original analytic R327 curve. An exponential low-frequency extension and a .095-wide compact quintic carry every inlet residual mode. On the right it integrates the real Smyth IVP by DOP853, using 257 half-sector angles and 80 threefold harmonics for a numerical DCT. Higher radial precision and a rigorous error bound on its full angular two-jet remain necessary before identifying this numerical bridge with a globally \(C^2\) analytic-donor completion.

A linearized meridian guide initializes all nonzero cylindrical channels. The nonlinear design changes all three spatial components and uses their radial angular means for the trial rotational metric. Four increasing design spaces precede the freeze. A single literal \(C^2\) piecewise quintic metric, smoothly joined to the true left and right radial germs, then remains fixed throughout a three-level spatial refinement. All levels are remeasured on one complete-circle observation grid. Each accepted spatial step has sampled absolute curvature below 8.80, \(W\)-support above .14, mixed diameter below 3.754 and non-arm norm below 1.873. The output distinguishes design states, frozen target and spatial states by their identities, and reports accepted steps. The experiment supplies numerical evidence only on the bridge.

Run `python -u scripts/3f95_strong_smyth_search.py WORK` from the topic root under the original R350 backend. With preexisting literal arrays, append `--reuse`. Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and default processor dispatch. The one job requires neither the M15 regeneration nor a repeated sleeve certificate. The `WORK` products are disposable research data and are not committed.

## Actual native run

Public run 46278334259, job 141394573905, reproduced both R350 spectra and the literal cut two-jet `2f1ee3737c666bc1e1987d005b98043a9142bbb27aee2da3df46abf3cb0a948a`. The numerical Smyth physical rim has SHA `20c6abdcf8fdd2f01c68d24394bdfe4af2e03e75438372a0c096fabda6590f87`, with mean height .8656996067633866. Four design spaces accepted 26, 32, 36 and 38 three-component steps, with respective same-level observed Gram peaks .00645410, .00580220, .00557678 and .00546575. The scalar metric changed during this design.

The subsequent single frozen target is `38b7991578b8027019ae545e57441936c6a437fa9a7b5a6f9190256df6b0ebac`. On the common 363 radial by 355 angular observation grid, including the entire circle, the 13/12, 15/14 and 17/16 levels gave .00548323534910, .00542392842369 and .00540155528302. They accepted 14, 27 and 32 steps. The last actual bridge is `90b0881c68edaef37f174e71dbfb178bd86bc6595e3318534729863781c1763e`; its sampled maximum absolute curvature was 8.62241245, minimum W-support .79732574 and mixed bound 3.48055348. The seam, whole-domain shape and Gram have not been certified for this fitted bridge. The fixed-mouth route remains above the target. A joint cap and bridge boundary-value space can move both copies of each seam jet while preserving this scalar metric.
