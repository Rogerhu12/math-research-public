# Three developable sectors on each original rim and six time-dependent XYZ steps

The [last geometry-checked R436 continuation](2026-12-02-2f975-fixed-last-rotational-shoulder-steps.md) supplies the six-chart position. Its physical identity is a08b298f and its overlay is f584457a. A fixed ambient deformation now changes the physical positions of both complete material rims of radius $R=51/50$ and nearby portions of the formerly stationary surface. The new position, complete metric and time-dependent successor have distinct identities.

## The two actual nonplanar rims

Let $e_i$ be the horizontal unit vectors at angles $0,2\pi/3,4\pi/3$, let $p=R/2$, and let $H$ be the positive native planar-sheet height. On the upper and lower sides use $d=z-\sigma H$ and signed coefficient $k=\sigma\kappa$, where $\kappa$ is the literal binary64 value of .004. For each direction put $t=(e_i\cdot X-p)_+$ and $a(t)=kt^3$. The displacement before applying the cutoffs is
$$
 e_i\left[\int_0^t(\cos a(q)-1)\,dq-d\sin a(t)\right]+e_z\left[\int_0^t\sin a(q)\,dq+d(\cos a(t)-1)\right].
$$
The common radial cutoff is one through $\rho=1.10$ and zero from $\rho=1.30$. The height cutoff is one for $|d|\le .08$ and zero for $|d|\ge .16$. Each transition uses $10s^3-15s^4+6s^5$ with clamped tails. Sum the three displacements over both sheet signs. These expressions define one time-independent world map $\Phi$ across every chart interface. The positive-part cubic and the cutoffs give locally Lipschitz second derivatives. The mathematical primitives are the displayed integrals. The floating evaluator sums through orders 18 and 19 in $a$ and uses the differentiated integrand for both other jets. On the support $|a|<.002$, so even the first omitted absolute term in either integral is below $10^{-71}$.

On either planar disk of radius $R$, at most one sector has strictly positive $t$. Two strict sectors require radius greater than $R$ because their bisector must have projection greater than $p/\cos(\pi/3)=R$. Where one sector is active, the plane tangent along $e_i$ becomes $e_i\cos a+e_z\sin a$ and the other horizontal tangent is unchanged. Thus the plane is isometric everywhere on these disks. On their boundary circles only three bisector endpoints have $t=0$ in every sector. Those three points keep their original positions, whereas every other point has a nonzero vertical displacement. The three unchanged points determine the original horizontal plane, so neither new rim is planar. Direct evaluation on each rim gives maximum displacement .0000676520095 and a 360-angle absolute Gram discrepancy below $4.45\times10^{-16}$.

## A single complete prescribed metric

The new complete metric has SHA-256 `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178`. On static charts 2 and 3 and the marked parts of charts 1 and 4 having bare radius at most $R$, it is the actual complete induced metric of the fixed $\Phi$-image. It includes all of the nonplanar inner wall and the full supports of all four marks. On the remaining parts of charts 1 and 4 and on charts 0 and 5 it equals the original prescribed 53d metric. The static planar annuli near $R$ contain no marks. Their induced metric is exactly the original flat metric by the sector calculation, giving the original metric germ on the static side of the join. All prescribed entries are independent of time. Changing the position of an outer chart in later solves leaves this metric unchanged.

The seed `e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5` is $\Phi(X_h)$ at every original phase $0\le h\le\pi/3$. The fixed world map has discrete threefold rotations. The seven-phase six-chart survey uses actual world longitudes and evaluates each marked/static metric. The observed Gram maximum is .000594399535 and maximum absolute principal curvature is 2.618525878. Its whole-time metric supremum remains unverified.

## Position corrections on the formerly fixed shoulders

Add $R_h B(x,u-h,h)$ to the actual seed, with untrimmed native meridian quintics on 128 spans and highest Fourier order 16. Each of the 578 scalar spatial controls gets two coefficients, constant and $\cos(3h)$. The spline has zero value and first two derivatives at the true material rims. Its active support covers the two former rotational caps. The equatorial witness labels lie outside its support. The fit includes four actual phase grids in the normal equations. The nonlinear gate evaluates the six old $h=0$ grids, plus full $2\pi/3$ angular sectors at $h=\pi/9,\pi/6,\pi/3,\pi/14$. All retained grids price the full two-by-two Gram spectrum, including its mixed entry.

| Trial | Ten-grid maximum in ppm |
|---|---:|
| Released-rim seed | 628.951817 |
| Step 1 | 554.462905 |
| Step 2 | 470.405894 |
| Step 3 | 447.606300 |
| Step 4 | 442.353457 |
| Step 5 | 440.499078 |
| Step 6 | 440.185933 |

The seventh iteration found no acceptable direction. The six former grids measure 356.664226, 361.182245, 360.961525, 365.979869, 365.175251 and 364.728253 ppm. The largest of the ten values occurs at $h=\pi/6$. The largest absolute coefficient of the true time-dependent component is .00006930571922. Direct measurement on the two former rotational caps at bare radii 1.035, 1.05 and 1.065 over three phases gives maximum displacements from the released-rim seed above .00022137 and .00011953, respectively. A three-phase branch check on $v\in[.023,.027]$ has lowest signed eigenvalue $-.000124594$ after rounding down. It supplies no continuous definiteness conclusion on those bands.

## Whole-family embedding and both motions

For each contributing sector let $T=1.30-.51$, $a_0=|k|T^3$, $a_1=3|k|T^2$ and $b=.16$. The one-sector displacement has Euclidean norm at most
$$
 M=k^2T^7/14+b a_0+|k|T^4/4+b a_0^2/2 .
$$
This follows from the sine and cosine Taylor inequalities and the triangle inequality. The uncut derivative difference is at most $a_0^2+2a_0+b a_1(1+a_0)$ by differentiating in the horizontal $e_i$ and the vertical directions. The cutoff gradient is at most $(15/8)(1/.20+1/.08)$. At most two sectors contribute at any world point and the upper and lower height windows are disjoint. Rational arithmetic gives $\|\Phi-\mathrm{id}\|_\infty<.001411153$ and $\|D\Phi-I\|_\infty<.056601125$.

For the time-bearing successor bound each Fourier coefficient by the sum of its two absolute time components. The B-spline convex hull and exact rational derivative differences bound height and bare meridian derivative everywhere. Angular derivative weights are the actual harmonic orders. The integral meridian length lower bound and the two reference tangent lower bounds are taken from the a291 geometry receipt. Combining displacement and intrinsic derivative relative to the certified R436 parent $X$ gives the following strict bounds.

| Actual family | $\|F-X\|_\infty$ upper | $\|d(F-X)\|_{I_X}$ upper | $D$ upper | $\delta_{\rm mat}/D$ lower | Witness distance lower |
|---|---:|---:|---:|---:|---:|
| Released rims | .002185812 | .118955568 | 3.697545473 | .05009269890 | .15562837700 |
| Six-step position | .002812157 | .154718066 | 3.698798164 | .05007573375 | .15437568613 |

The parent has reach .370. For a pair of parent points at distance $w\le .370$, projecting their joining segment onto the parent gives intrinsic distance at most $2w$. The child chord is at least $(1-2\|d(F-X)\|_{I_X})w$. For larger distances, subtracting $2\|F-X\|_\infty$ suffices. The derivative bound gives immersion. Compactness proves all-time embeddedness of both actual families. All chart joins retain their $C^2$ jets, and the displayed position varies continuously in $C^2$ in time. This proves no child normal-tube radius.

The six R436 material labels at both endpoint phases have directed radial projection **above 1.39281995559**, beyond the entire support of $\Phi$. The time-bearing spline has identically zero controls on their equator. The original all-Euclidean triangle bound .185220032082396606602181 therefore applies exactly on the new labelled points. The original moving image witness distance exceeds .16, and the triangle inequality gives the new bounds in the table. The four original material marking patches move under $\Phi$ but are still stationary throughout time. Each centre lies in a smooth interior sector. An invertible smooth ambient map preserves its distinct surface regularity type. The three upper centres form a threefold orbit in one horizontal plane, and their radii stay positive by the displacement bound. The lower centre lies strictly below that plane by the same bound and the original sheet separation. Thus the four new centres form a stationary affine frame. Any endpoint congruence must fix that frame and hence be the identity, contradicting the positive image witness separation. Compactness of registrations minimizing Hausdorff distance gives $\delta_E>0$.

## Reproduce

Use the literal R436 packet and the seven-step overlay produced in the [predecessor commands](2026-12-02-2f975-fixed-last-rotational-shoulder-steps.md).

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
a=r436-fit256/step-7.npz
python scripts/2026-12-02-2f975-fixed-three-developable-rim-sectors.py \
  "$p/native.npz" "$p/metric.npz" "$a" three-rim.json --radial 53 --angles 79 --phases 7
python scripts/2026-12-02-2f975-fixed-three-sector-spacetime-steps.py \
  "$p/native.npz" "$p/metric.npz" "$a" three-time --steps 7
python scripts/2026-12-02-2f975-fixed-sector-space-time-geometry.py \
  "$p/native.npz" "$p/metric.npz" "$a" r436-a29-geom.json three-rim-geom.json
python scripts/2026-12-02-2f975-fixed-sector-space-time-geometry.py \
  "$p/native.npz" "$p/metric.npz" "$a" r436-a29-geom.json three-time-geom.json \
  --field three-time/step-6.npz
```

| Item | SHA-256 |
|---|---|
| Released-rim producer | `e663569414fd35a58cd870b0a9d94a32492f9db0c22188a02cb4466d96f0ec06` |
| Space-time producer | `6f4f9c3c0c38bd42b466ce3854911d6003039a55bcf8877e58087cba469174ba` |
| Rational geometry consumer | `a08178bc0496c7cf314e63729063d7f7ecba61cce799390ac48b982727b6ace1` |
| Seed seven-phase receipt | `8e618f6ca27a3e6911b0cbaf04bc3409823357bc99f050707107fa1ff31861a9` |
| Sixth actual physical identity | `f54571fbeb74bb16f8f8999bbd9a4763942f7631c2cdc6e01b13526ddb2821e9` |
| Sixth coefficient archive | `2a18aee11ed7d50b324c800136ca2cf3cbaee83f1947d4f9f0912f01799769ab` |
| Seed embedding/diameter/material record | `c2a23dca5900df4ea92f1a11d9cad333ffebffb913a1cdffff2d9b5aa3355129` |
| Sixth-field embedding/diameter/material record | `c5fc0514a87536dde6d40f0aad3428531ae05ea16695af78f8c4a4bd669029fb` |
