# R2189. Native Hermite and harmonic representations of the fixed-metric spatial corrections

**Exact representation and numerical audit.** Six completed continuous material update paths are obtained by changing angular frequency and time resolution while retaining the full original metric, labels and interval. Every map is a degree-25 positive-weight Bernstein movie in time, a quintic Hermite map on the original 352 shoulder and 224 disk radial cells, and a trigonometric polynomial of angular degree at most 25. Thus the original tensor conversion for an all-time Gram or joint normal-tube certificate can be applied after exact subdivision on the new time intervals. The tested global angular projections lose the small Gram error of the source spline probe grids. Even the smallest tested factor, one eighth, gives 2.77 to 9.66 ppm in the common independent audit at these levels. At the unchanged terminal label grid the full fields yield 18.493710 and 25.101244 ppm independently of the choice of temporal refinement.

## Physical space conversion

Use the actual R2161 endpoint Taylor tables and recorded mixing weights. At the 129 uniform phases $j/128$, evaluate each neighboring Taylor polynomial on its saved side, then form the weighted Cartesian spline coefficients. Set the first coefficient vector to zero exactly. For each coordinate project its ordinary reflected quadrant spline values at 1,024 equally spaced midpoint angles onto the corresponding sine or cosine modes through degree 19 or 25 in the completed cases. For odd horizontal frequencies use the quadrant orthogonality factor 2 for the normalized midpoint sum. The vertical constant term has factor 1, its positive even frequencies factor 2. This defines a particular finite linear transformation, including its computed coefficients. The extra polar orders 0, 1 and 2 remain explicit.

Take the value, first and second radial derivatives on every original material knot, then interpolate those nodal jets by the R2118 quintic Hermite rule. For the tensor part set the three pole rows identically zero. For each explicit polar order retain exactly its designated Cartesian radial derivative. Apply the original waist parity and reconstruct the final shoulder jet from the same disk jet with the actual seam parameters. In the mathematical definition the seam chain rule is exact. This produces a tied spatial-$C^2$ map even at the two poles. The saved basis and projection matrices plus temporal coefficient vectors specify the complete data in factored form. Each factor is shared between all times of a given path.

## A positive time parametrization with unchanged degree

On each interval $[a,b]$ of the new time partition take the exact positive Bernstein controls of the restriction of the original denominator $W$, of degree $n=25$. The endpoint fields $Z_L,Z_R$ are from the converted control vectors at original physical phases $a,b$. At control $i$ use the added spatial field $(1-i/n)Z_L+(i/n)Z_R$. The original positive weights give the actual field $(1-\theta)Z_L+\theta Z_R$, where, with $v=(t-a)/(b-a)$,
$$
 \theta=\frac{\sum_{i=0}^n (i/n)w_i B_{i,n}(v)}{W(v)}
 =v+\frac{v(1-v)W'(v)}{nW(v)} .
$$
Indeed $v(1-v)B_{i,n}'=(i-nv)B_{i,n}$. Here the prime differentiates the restricted denominator in $v$. The time coefficient is between zero and one and has the required endpoint values. At interior times its derivative is the variance of $i$ under the normalized weights divided by $n v(1-v)$ and is positive. Adding the new controls to the original homogeneous position numerators produces the common degree-25 representation. All new time partitions contain the original boundaries $1/4$ and $3/4$. Even if two original time slabs use different overall weight scales, the correcting and original dehomogenized endpoint data agree.

## Independent full-interval grid evaluation

Use one common grid of two shifted interior radii per original radial cell plus endpoints, 91 shifted interior angles plus quadrant endpoints, and 513 phases $j/256$ and $(j+.4381)/256$. At a label whiten derivatives by the original exact first map evaluated numerically. Include the complete linear and quadratic metric change of the realized coordinate field.

| Source spline intervals and angular cutoff | 32 time intervals | 64 time intervals | 128 time intervals |
|---|---:|---:|---:|
| $(48,32,23)$, order 19 | 2.769981 / 22.405703 | 3.207072 / 25.341327 | 3.207072 / 25.341327 |
| $(66,44,31)$, order 25 | 8.262420 / 63.591592 | 9.546022 / 74.732058 | 9.659671 / 74.827474 |

Each pair is the peak in ppm at fractions one eighth and one. The raw peak on this same grid is .802689 ppm. The coarse order-13 branch stopped before its audit because a stored floating-point blend weight violated its nonnegativity assertion. Its result is excluded from the table; the other two branches wrote their complete traces before the combined job exited. The reader also records the other tested fractions $.125,.25,.5,.75,1$ for all levels and all registered phases. The two cutoff fields exceed the one-ppm criterion already on the registered grid. Keeping the full angular resolution in a piecewise rational representation is a different route to a continuous certificate.

## Reproduction

Restore [portable.py](../notes/r2189-176.json), and the angular_panels.py, physical_jets.py and seam_sweep.py modules of R2161. Use the exact R2118 coupled-state.npz and the R2161 atlas and trace pairs for levels 1 and 2. Run portable.py separately with those level numbers, Python 3.11, NumPy 2.2.6, SciPy 1.15.3 and one BLAS thread. Run 48861114117, job 150251963083, artifact 16563110635. Its ZIP contains the retained two numerical JSON traces, their coefficient archives, logs and source, with SHA-256 94178f94e3f95a8b342e66b950e1e00e5118e3209b0bd54d775f6df3ae1a7ee3. The combined job recorded a failure on its separate coarse branch.
