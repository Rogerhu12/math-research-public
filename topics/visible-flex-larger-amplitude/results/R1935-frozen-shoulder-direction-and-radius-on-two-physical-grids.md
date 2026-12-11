# A spherical direction test on the entire stationary quarter-slide shoulder

**Status.** The pointwise inverse-radius reduction is proved. Both complete numerical words on the frozen belt reproduce its two physical boundary jets. Neither computed free shoulder supplies the full common metric or the tube.

Keep the stationary input, angular registration, reflected lower shoulder and flat receiving ports from [the quarter-slide construction](R1931-a-fixed-four-turn-belt-with-a-macroscopic-quarter-material-slide.md). The actual upper belt rim is $Y=1.04$, the circular rim radius is $.24$, the four panel spacing is $6.12$, and $\sin\gamma=15/17$. A static parametrization $P(u,q)$ with all three Gram entries independent of $q$ would give an exact material isometry on both shoulders throughout the slide. For a fixed radial target matrix $M(u)$, the supremum of the three whitened static errors over $q$ also bounds every translated phase, since $q\mapsto q+\alpha$ has identity Jacobian. The remaining material and image estimates have the hypotheses stated in the earlier geometric construction.

## Recovering a radius from its direction

Let $M$ be a positive definite two-dimensional metric, and let $w$ be a prescribed spatial unit direction with positive definite pullback spherical metric $S=(dw)^Tdw$. For a positive inverse radius $f$, the three actual Gram entries of $P=w/f$ comprise
$$
G=f^{-2}S+f^{-4}df\otimes df.
$$
Consequently the largest eigenvalue $\lambda$ of $M^{-1}S$ is $f^2$ at any solution $G=M$. Indeed $f^2M-S=f^{-2}df\otimes df$ is positive semidefinite and has rank at most one, including where $df=0$. Conversely the prescribed direction realizes $M$ exactly when the resulting positive $\lambda$ has the regularity required of $f=\sqrt\lambda$ and satisfies
$$
 d\lambda\otimes d\lambda=4\lambda^2(\lambda M-S).
$$
In this case $P=w/\sqrt\lambda$ gives the actual surface. At repeated eigenvalues, differentiability requires proof; at such a point the equation additionally imposes $d\lambda=0$. This test determines immersion and metric locally. Global embedding, hard collar data and reach require their own checks on the recovered position. For simple largest eigenvalues with $M$-unit eigenvector $v$, differentiation gives
$$
 \partial_i\lambda=v^T(\partial_iS-\lambda\partial_iM)v .
$$
The physical fit keeps the smooth logarithmic radius as an independent variable. The simple-root reconstruction above serves as an independent diagnostic. No derivative of a numerically unresolved multiple eigenvalue enters the computed three-row diagnostic.

## Two complete fits

For the actual nonplanar belt entrance and the ordinary horizontal disk exit, the zero control is a positive radial graph. Its three scalar spherical coordinates are log radius, azimuth and elevation. The seed uses true collar coordinates on open neighborhoods. Between the neighborhoods it blends the two actual hard inclinations with an ellipsoidal radial seed. The changes of the three scalar coordinates are clamped cubic splines times even angular sine and cosine functions. The spline perturbations and their first two jets vanish at the mouths. Their nonlinear position and the true collar data are not finite angular Fourier polynomials. The fit uses the physical angular average $M(u)=\langle G(u,\cdot)\rangle$, estimated on uniform natural angular nodes. Extra points at the small true turn transitions enter the independent maximum and have zero weight in this mean. The square-error terms use the three Cholesky-whitened entries, a softened algebraic eigenvalue residual, physical curvature and directed normal chords, and the whole initial bounding radius.

Each word used 65 steps at each of two weights on the first space and 85 steps at each of two weights on the prolonged space. No step budget was stopped early. The coarse grid used 29 by 40 ordinary radial and angular nodes, the next 43 by 64, both with extra near-collar radial nodes. Angular mode counts increased from five to eight in the even frequencies. The independent meshes doubled the ordinary resolution and included the actual hard micro-angle locations. The two-jet entrance and exit tests use world position and the five world first and second derivatives. All table entries below refer to the independent meshes. The ratio is the ordered normal-chord ratio at radius $.992$ on the restored sphere, including its separate hard pieces.

| Word and space | Three whitened Gram maxima | Max. absolute curvature | Ordered ratio | Maximum radius |
|---|---|---:|---:|---:|
| metric, first | .8828, .8323, .2603 | 57.28 | 411.72 | 4.474 |
| metric, prolonged | .8566, .7878, .2563 | 42.03 | 225.37 | 4.468 |
| curvature, first | 1.3605, 1.1094, .4789 | 64.90 | 724.39 | 4.538 |
| curvature, prolonged | 1.1368, 1.1076, .4705 | 35.62 | 191.82 | 4.541 |

The final true hard two-jet mismatches were below $6.91\cdot10^{-13}$ in both words. All fitted-radius values were retained. At the independently sampled simple roots, replacing the fitted radii algebraically by the radii determined from their angular maps produced maximum first whitened entries above $6.67\cdot 10^5$ and $1.85\cdot10^7$, respectively. The repeated-root filter used a relative spectral gap threshold $10^{-7}$ and rejected zero nodes in these four returned fine checks. This observation does not establish a gap between samples. In the actual fitted-radius positions even the direct metric and tube diagnostics fail by large margins. The geometry of the true belt and the separate reference shell is unchanged by these failed candidate solves.

The two complete parameter words and their data checksums are indexed in the [restoration ledger](../notes/r1935-frozen-static-shoulder-restoration.json). Run 48765424037 contains the literal producer and both original returned artifacts.
