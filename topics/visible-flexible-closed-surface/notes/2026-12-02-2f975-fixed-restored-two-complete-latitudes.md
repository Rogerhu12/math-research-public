# A fixed-53d closed field with the positive branch restored on both complete test latitudes

**Proved for the two test latitudes.** Start at the e743 512-span, degree-97
closed family. Its opposite signs on both flat charts at $v=3/10$ exclude its
oriented $C²$ neighborhood at the fixed 53d metric
([directed e743 result](2026-12-02-2f975-fixed-e743-two-directed-elliptic-circles.md)).
The following actual new field has strictly positive definite oriented second
form at *every angle and every phase* of each of those two latitudes.
The numerical change in Gram error and whole-family geometric checks below
have only their stated sampled scope.

## Axis correction and geometry-constrained solve

In either chart put $Y=X+b(x)e_z$, where $x$ is the original material
meridian coordinate and $b$ is an axisymmetric clamped native spline. Then
$Y_u=X_u$, $Y_x=X_x+b'e_z$. In the original production orientation write
$N=-X_x\times X_u$, $n_1=-e_z\times X_u$. The unnormalized normal of $Y$ is
$N+b'n_1$. For the unnormalized second form the entries become

$$
\begin{aligned}
L_Y &= N\cdot X_{xx}+b'n_1\cdot X_{xx}+b''N_z,\\
M_Y &= N\cdot X_{xu}+b'n_1\cdot X_{xu},\\
H_Y &= N\cdot X_{uu}+b'n_1\cdot X_{uu}.
\end{aligned}
$$

All three are affine in the spline controls since $n_1\cdot e_z=0$.
The three first-form changes are $2b'X_{x,z}+(b')^2$, $b'X_{u,z}$ and zero.
The axis correction leaves the projection on the horizontal plane unchanged.
If $G_{xy}$ is its two-dimensional Gram matrix, then $I_Y\succeq G_{xy}$
and $|N+b'n_1|\geq |N_z|$. Thus imposing the two matrix inequalities
$-k|N_z|G_{xy}\preceq II_Y^{\rm unnorm}\preceq k|N_z|G_{xy}$ is a
sufficient condition for $|\kappa_i|\leq k$ at each imposed site. The
solver uses $k=2.64$ and prices violated minimum-eigenvector inequalities
at sampled sites, then applies the actual nonlinear geometric gates on all
six inherited grids.

On each sheet 21 native $z$ controls can move, confined to the two
disjoint radial supports $[0,.046963]$ and $[.953037,1]$ or smaller in the
normalized active coordinate. The zero extension has the original clamped
two-jets. No equator control moves. The first search enforced only the target branch with an axial second-derivative
budget. It produced a rejected trial with sampled curvature above 3.34.
The additional curvature constraints yield the new field below. The original
closed material registration, static marked patches, starting fixed metric and
phase interval remain the R435 ones. The original six-label all-O(3) material
bound persists because its six equatorial positions have exactly the same
coordinates.

## Complete angular sign enclosure

At the single rational radius $r=1.02+0.1(3/10)$ the consumer evaluates the
true meridian arclength and its local quintic Bernstein controls with outward
arithmetic. It uses the undisturbed reference's exact even Parseval mean and
the verified D3 parity of every literal position control.
At fixed $v$, the signed meridional coefficient $L$ is a trigonometric
polynomial of degree at most $3m$ and its unnormalized determinant has degree
at most $6m$ for $m=97$. The cylindrical frame is an orthonormal rotation, so
the scalar triple products have the same bounds as in the world Cartesian
coordinates. For either polynomial let $d$ denote this degree and let $M$
be the largest absolute endpoint of the outward enclosures at the equidistant
full-circle nodes. Every extremum is within $\pi/n$ of a node, and Bernstein's
inequality bounds the absolute second derivative by $d^2\|p\|_\infty$.
With $\eta=(\pi d/n)^2/2<1$, the oscillation between an extremum and that
node is at most $\eta M/(1-\eta)$. Widening the node hull by this quantity
controls every angle. The full-circle grid is represented by its D3 sector.
Moving the body argument $u-h$ and applying its original world rotation
carries these bounds through the entire time interval.

| Material chart | Directed fixed $K_g$ | Full angular $L$ hull | Full angular determinant hull |
|---:|---|---|---|
| 4 | [0.0027379752772659525, 0.002737975372486398] | [0.0010357891721307808, 0.0023185858991131587] | [1.1857737991624479e-06, 1.9999618497199785e-05] |
| 1 | [0.0027385657614285614, 0.002738565856858971] | [0.0013544110492631843, 0.002647077817505636] | [4.3548414134641945e-07, 2.8350352416030994e-05] |

Both principal minors are strictly positive on each circle. This removes
the identified sign mismatch at those two latitudes for this new field.
Outside these exact circles, the independent grid with 19 radii in [.28,.32]
and 386 sector nodes gives minimum normalized eigenvalues .00187020 and
.00172059 on charts 4 and 1, respectively. These are numerical observations.

## Reproduction and remaining error

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-axial-elliptic-ring.py \
  green512-6/step-6.npz R435/positions/waist-design.npz axis-walls \
  --range .28 .32 --rings 9 --margin .002
python -u scripts/2026-12-02-2f975-fixed-directed-flat-ring.py \
  axis-walls/field.npz R435/positions/waist-design.npz a925-ring.json \
  --arc 8192 --n 12288
```

The new coefficient SHA-256 is `a9252c94f1d4b4097139966cae948267e1f155f4c90c9c2c0e6d9b67ff51202a`, archive
`6c720fc29ef842afc74630c34d6970506a18ca037a42ea87609c1496d5afa762`, restoration producer
`897490866a06aa0feb3aacda440ab32f873291467f7f7aa4afcca43af28a7dc2`, its stdout
`287e74d7ffa1ca9db3cc19c269fdaaefa6fd0a2cbef823a6931a9beeef35def0`, interval consumer
`eeba90fefe6abe86c6e91c2f51810559230d1722fe4945774285738c7b8fd5e9`, and interval receipt
`ae4cb495c954129ef84a7fb96719c60eca645f96e021cb1762da2fc7fdbbba0c`. The six finite spectral maxima
are 4798.66262, 4427.59338, 4869.97868, 4707.98897, 5018.11250, 4965.05937 ppm. The largest
sampled absolute curvature is 2.639264655.
The exact-label absolute displacement bound exceeds .19600892910.
The branch recovery raises the sampled Gram error from about 38 ppm to about
5018 ppm. Continuous-parameter diameter, reach, image separation and the
complete Gram supremum of the altered family still need their own proofs.
