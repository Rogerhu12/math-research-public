# R1704. Two sliding saddles with axial strokes and one free Cartesian bridge

Change the two centers, the registrations and the entire intervening material surface of [R1495](R1495-two-enneper-caps-on-one-embedded-macroscopic-movie.md). This trial imposes no radial metric on the bridge, no planar mirror meridians and no reflection across a waist. The initial bridge is an unknown in the same calculation as all the subsequent times.

For $i=0,1$, $d=1-2i$, $0\le v\le a$, $t\in[0,1]$, $\sigma_i=(\pi-d\gamma)t/2$, prescribe
$$
 F_h=k(v e^{-iu}-v^3 e^{i(3u+4\sigma_i)}/3),\qquad
 F_z=d(Z+Gt+kv^2\cos(2u+2\sigma_i)).
$$
Each true disk keeps its metric $k^2(1+v^2)^2(dv^2+v^2du^2)$. At the rim take the pair of opposite material labels $2u=\pi+d\gamma/2$ modulo $2\pi$ on each disk. The two horizontal pair centroids are identically zero. Initially the two vertical centroids are $\pm(Z-ka^2\cos(\gamma/2))$ and finally $\pm(Z+G+ka^2\cos(\gamma/2))$. The distances of the centroids are invariant under all Euclidean motions, and the discrepancy at either centroid cannot exceed the maximum discrepancy at the labels. Thus
$$
              \delta_{\rm mat}\ge G+2ka^2\cos(\gamma/2)
$$
in absolute length, independent of all the free coefficients. For an embedded movie the *actual initial whole diameter* would still be needed for the ratio.

## The finite physical calculations

The [literal source](../scripts/r1704-two-moving-saddles.py) has selectors in the environment variable HIGHER_POWER. Its parameters use $G$ for the axial travel of one center, $N$ uniform spline cells in the bridge, largest angular order $J$, temporal order $T$ and curvature weight $c$.

|selector|$k$|$a$|$Z$|$G$|$\gamma$|$N$|$J$|$T$|$c$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|3.25|.46|2.70|.86|.42|13|6|6|.03|
|1|3.65|.39|2.57|1.10|.28|14|6|7|.07|
|2|3.08|.48|2.73|.80|.56|16|8|7|.008|
|3|3.42|.45|2.58|.85|.36|15|8|6|.15|

Use a clamped quintic spline in $x\in[0,1]$, Fourier modes in $u$ with odd horizontal and even vertical orders, and Chebyshev polynomials of $2t-1$ for every free coefficient. The first and last three coefficient rows are recomputed from the true time functions at the lips. With $z=d\,11/[k(1+a^2)]$ the three targets are $F,z F_v,z^2(F_{vv}-2a F_v/(1+a^2))$. These are exactly the material two-jets in coordinates extending disk arclength. The Gram columns used in the fit are $F_x/11,F_u/3$. Reference-free least squares penalizes deviation of the three entries from their time means with shear weight two, together with weak radius, speed, smoothness and small-determinant terms. Four normal-curvature hinges use limit $.92$ on the two unit coordinate directions and the two diagonals in these scaled coordinates. The hinge is not a global principal-curvature or reach bound.

The training grid has $T+4$ times, $3N+1$ transverse positions and $2J+4$ angles over a half turn. Run three limited-memory BFGS stages, with iteration caps $220,560,540$ and respective weights $.15c,c,c$. The audit uses $4T+5$ times, $8N+1$ transverse positions and $4J+4$ angles over a half turn. It compares with the **actual initial realization**, dividing the two diagonal errors by their initial entries and the shear error by the geometric mean of the initial diagonal entries. Compute the largest absolute principal curvature from all three second-form entries. The diameter sample includes both disks on $14$ radii and the entire bridge on $73$ levels, each with $80$ angles.

All four [original jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48684575641) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. The directional gradient discrepancy was below $4\cdot10^{-13}$ in each word. Each stage reached its iteration cap.

|selector|max $E$|max $F$|max $G$|worst at end|min det|max curvature|sample diameter|mark|mark / diameter|focal ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|14.073881081084126|0.6604434785516706|0.5576812522343811|14.073881081084126|1.5699729944348984e-05|171383.88569573747|9.573917133865331|2.205183720111594|0.23033244274815262|6.094531845635609e-07|
|1|0.1881329356129376|0.1033828138871859|0.17324799131965618|0.1881329356129376|0.09143403988501464|4.509613994993325|9.601294977410658|2.1994665270747777|0.22908019514550365|0.02309568341620611|
|2|2.3177310154135524|0.3415944207535861|0.6298682289487618|1.7235172163237726|6.405859399483127e-06|435565.10271372844|9.111587366441219|2.163991385598698|0.2374988351172343|2.519723458431496e-07|
|3|84.77680074771878|1.3227674911342666|0.4261010835642963|12.962099457548899|6.814527730991671e-07|2045240.9688239195|10.104386946422979|2.212721898880827|0.21898625919746129|4.838887745130679e-08|

These are point evaluations. The best of the four maximum Gram discrepancies is still $.18813$ (selector 1), and even that word has a sampled focal radius below $.024$ of the sampled diameter. The mark ratios use sampled initial diameters, which do not certify a lower bound on normalized displacement. The large spikes of the other three words coincide with extremely small sampled metric determinants in the same designs. No embedding, global tube or refinement is inferred.

The untracked output is actual-film.npz in each job. It contains the free controls, knot vector, stage history and timewise maxima and minima.

|selector|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149643863446|230/625/642|16340|08e42b62dea89738dba7c9f5b12e7c2df960b178d1dc610273a4b9589f4d0291|
|1|149643863037|231/582/553|19643|1bbba855aa18d116ffac5d9bd0d417c6ba7cf580eb18ba2eefa7616f99848040|
|2|149643863591|229/609/652|27986|65e1c3373f7cdb91d85bb319dc584472e17d815710fcdd1a064fd1c499953e4f|
|3|149643863303|240/841/869|23358|2d3c81f680dde26307abc32f0aada6b587db81546d73e0fcb4eb4a09b72edcfb|

## Two fixed-space obstructions

First the exact represented movie cannot have time-independent first form. In fact each fixed bridge material derivative is a polynomial in real $t$ plus a bounded trigonometric sum. If its squared length is constant on $[0,1]$, real analytic continuation makes that derivative bounded on the entire real line. Consequently each coefficient of positive polynomial degree in the spatial position is constant in space. The first-degree vertical coefficient at the two lips would have to be both $G$ and $-G$. Only the meridional squared speed is needed for this contradiction by integrating along a single meridian. The same argument applies with arbitrary bounded real analytic terms defined along the full real time axis.

Even replacing the free time polynomials by unrestricted time functions while keeping the **spatial** spline and Fourier space fixed cannot remove the exact defect. [R1706](R1706-a-moving-enneper-disk-crosses-every-closed-analytic-panel-boundary-in-any-genus.md) applies to the circle at each knot and the first hard cap. In fact against any one fixed continuous positive definite target metric on the bridge with the stated cap jets there is a positive uniform error floor for that spatial space. Otherwise take a sequence of errors tending to zero. At each phase, spatial derivatives are bounded by the diagonal entries and positions by the fixed inlet and integration. Finite dimensionality on the compact annulus gives a subsequential limit of the bridge coefficients and all their spatial derivatives on each closed cell. The matched two-jets, immersion and exact metric pass to the limit. Take diagonal subsequences on a countably infinite set of phases with distinct first-cap angles modulo $\pi/2$. The analytic-seam version of R1706 is already contradictory on this set, with no need for time equicontinuity. One can also allow the targets to be the actual initial immersions of the sequence if their two Gram eigenvalues stay uniformly bounded above and away from zero, by taking the initial spatial limit first.

These are fixed-space obstructions. They do not give a numerical lower bound of one part per million, and they do not exclude spatial refinements with growing complexity or changes of the physical caps.
