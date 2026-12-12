# R2830. Transfer of the actual tube through a change of initial position

The R2698 common initial metric now has an embedded path through the R2818 special positions with **both** full metric error below $.184$ ppm and reach $>.3307>.1D'_0$ over the entire initial interval $[0,7/512]$. The R2798 amplitude bounds apply.

**Control through a position change.** Use the unscaled regular frames of R2710. Consider the segment of two jets $(U,H)+s(D,B)$, $0\le s\le1$. Assume the endpoint absolute curvatures are at most $k$, the least singular value throughout is at least $b$, and the Hessian norm is at most $h$. Put $p=\|D\|$, $q=\|B\|$. At both signs the least eigenvalue of the curvature test at $k$ is bounded below by
$$
 -\frac18\left(2kp^2+2pq/b+3h(p/b)^2\right).
$$
Indeed $|n'|\le p/b$ by the two normal equations, $|n''|\le3(p/b)^2$ by differentiating again, and the interpolation error for the signed quadratic form in every unit direction gives the formula. Thus raising $k$ by the positive cost divided by $b^2$ suffices. This uses the actual convex combinations of positions.

**Initial segment.** Use $k=3.02378$. R2710 controls the original initial sphere. For the changed initial sphere apply the same computation and reserves to R2698 row 1. The shoulder and disk have 460 and 326 regular cells, zero open, singular bounds $.20995,.81456$ and signed margins above $.00000322,.00604$. The raw jet bounds $30,180$ suffice in both charts by R2710, undoing its disk scaling by at most $16/15$ per order.

Take $p=5\cdot10^{-7}$ and $q=.2$ for $W$. Indeed each derivative column is below $3\cdot10^{-7}$ by R2798. Its quintic cells have length above $.008$ by the .76 grading and counts 46 and 33. Use Markov with degree four on the radial derivative. The angular degree is at most 53. On the disk the mixed and second angular Hessians are
$$
 (\partial_\theta U_r-U_\theta)/r,\qquad
 (\partial_\theta U_\theta+U_r)/r
$$
for the regular columns of $W$. On the first cell the numerators vanish at zero and have radial degree at most four. Their norms before division are bounded by $54(3\cdot10^{-7})$ by trigonometric Bernstein. Thus each quotient is bounded by $32(54)(3\cdot10^{-7})/.008$ there and by direct division on the rest. This gives $q$ even counting the mixed term twice. With $b=.20,h=180$ the preceding loss is below $1.3\cdot10^{-7}$ before division by $b^2$.

**Actual motion.** Multiply just $\lambda_0$ of R2818 by
$$
 \left(1-10^{11}\max(\|U_t-U_0\|_\infty,\|H_t-H_0\|_\infty)\right)_+
$$
for the jets of $Y_R$ in these frames. This is continuous, has value one at zero and preserves every R2818 weight bound. Thus the full metric estimate still holds. While the modified weight is positive the jet of the actual motion differs from the certified initial segment by at most $10^{-11}$ in each order. The singular value stays above $.199$. The Gram perturbation times $k$ is below $2\cdot10^{-9}$ and the normal and Hessian terms together below $10^{-8}$. The increment $.00010$ in $k$ more than pays these losses and the preceding interpolation loss. Else use R2790 directly. R2798 now gives reach at least $\min(.3308,1/3.02388)>.3307$.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/13ad09e1a6e695cc22d1f8110c056bc0b7c01982/.github/workflows/larger-6b811939-curvature-through-the-two-poles-on-the-actual-thirteen-refitted-spheres-with-one-changed-reference.yml) · [Public run 48976692832](https://github.com/Rogerhu12/math-research-public/actions/runs/48976692832) parts 0–1 with R2710 settings. The coupled-report.json SHA-256 values in chart order are

```
ef4e98bb44c3b93563d41032841f456352fcb83c6e72509a18c234575aa5a660
0ee8f573e3e33c53d73dbad531b34c4af5587a2cde4f982dcc79ab1e874734a1
```
