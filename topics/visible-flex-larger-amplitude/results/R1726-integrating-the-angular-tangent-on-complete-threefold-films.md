# R1726. Solving the two free Gram entries by an exact primitive of the angular tangent

For the [R1722 waist](R1722-a-threefold-belt-with-moving-inflections-and-six-whole-polar-returns.md) the angular obstruction for finite Cartesian harmonics with a clamped nonpolynomial end can be eliminated outright. The following construction uses exact angular speed, including the entire transition to both polar disks. The two remaining equations and focal bounds still fail in the five whole motion calculations. The independent [straight generator theorem](R1730-straight-generators-trapped-by-simple-moving-zeros.md) explains why even a much larger smooth space cannot give an exact closure for these inputs.

## An angular integral with only two free moving angles

Write horizontal vectors as complex numbers. Take a common scalar $g(s,u)$ and two moving real fields $p,w$, all periodic in $u$ of period $2\pi/3$. Use $\langle\cdot\rangle$ for the angular mean. Take $w$ of zero mean and a separate free mean vertical position $z(s,t)$. Define
$$
    M=\langle e^{g+iw}\rangle,\qquad
    Z=e^{g+iw}\overline M/|M|,\qquad
    V= \left(i e^{i(u+p)}\Re Z,\Im Z\right).
$$
For nonvanishing $M$, $V$ has mean zero over the whole circle by the threefold character in the plane and by the phase correction in height. Let $F$ be its unique $u$ primitive with mean $(0,z)$. Then
$$
       |F_u|^2=e^{2g}
$$
identically at every material point and every time. There is no angular band limit on $F$. The two remaining equations compare $|F_s|^2,F_s\cdot F_u$ to their actual initial values.

This parametrization includes every such threefold annulus with nonzero horizontal angular tangent of winding one and with a given common positive angular speed. Indeed $V_{\rm hor}/(i e^{iu}|V_{\rm hor}|)$ has a phase lift $p$ with the shorter period by its zero winding, varying continuously over the rectangular transverse and time domain. Take the tilt $\alpha$ in $(-\pi/2,\pi/2)$ with $\sin\alpha=e^{-g}V_3$ and let $w=\alpha-\langle\alpha\rangle$. Then $\langle e^{g+i\alpha}\rangle$ is positive real, recovering $Z=e^{g+i\alpha}$. Equivariance forces the horizontal mean to vanish. This inverse description is local to the stated winding and nonvanishing class.

For the physical derivatives one uses $(\arg M)_s=\Im(M_s/M)$ and $(\arg M)_{ss}=\Im(M_{ss}/M-(M_s/M)^2)$. Integrate the differentiated tangents with the same primitive, adding $z_s,z_{ss}$. In modes of a third-turn this divides the planar envelope by $i(1+3k)$ and the vertical nonconstant modes by $3ik$. The calculation uses periodic FFT quadrature of these expressions. The integral and its Gram identity are the continuous ansatz.

## Real closed inputs

See the [complete source](../scripts/r1726-threefold-tangent-primitive.py), selector HIGHER_POWER. Use the tangent from R1722 on the plane $s=0$, with $A(t)=A_0+dt$, $B(t)=B_1t+P\sin(\pi t)$, unit vertical conormal and zero second transverse derivative. At $s=L$ join by the true incoming arclength jets of the rigid paraboloid
$$
          (r e^{i(u+\omega t)}, H+b t-C r^2/2),\quad 0\le r\le a.
$$
Use reflection in the original plane for the lower side. The angular tangent near the pole rim is specified through second order by $g=\log r$, $p=\omega t$, $w=0$ and the above mean height, with $dr/ds=-(1+C^2r^2)^{-1/2}$. These data and the exact mean give the whole matching two-jets. Near the waist $g,w$ have zero jets and $p$ has the prescribed waist angle correction with both transverse derivatives zero.

|index|$A_0$|$d$|$B_1$|$P$|$\omega$|$a$|$H$|$C$|$L$|$N$|$J$|$T$|penalty|$b$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.735|.020|.027|0|0|.33|.95|.60|1.55|13|4|5|.001|.10|
|1|.784|-.015|-.015|.021|.08|.25|.84|1.8|1.69|14|5|6|.003|-.06|
|2|.797|-.039|.026|-.022|-.05|.42|.91|.80|1.44|13|4|7|.009|.16|
|3|.758|.007|.012|-.02|.10|.215|1.06|1.55|1.87|15|6|7|.00015|-.09|
|4|.790|.030|-.048|.043|.20|.30|1.04|.20|1.70|14|6|7|.030|0|

For these five inputs $3\min A>24\max |B|$ and $3\min A>1+6\max |B|$ even using $|B_1|+|P|$. Thus they all have a simple sweep at the waist. The smoothness used in R1730 holds on each closed annulus for the continuous ansatz when regular with $M\ne0$. In particular the quintics have simple interior knots so are $C^{4,1}$, and on the disk rim $K=C^2/(1+C^2a^2)^2>0$. No such exact common immersion exists.

Use $N$ uniform quintic cells in $s/L$, angular harmonics through $3J$ in each field and free interior temporal Chebyshev polynomials through $T$ in $2t-1$. Only $g$ is stationary. The mean slot of $w$ stores $z$. The first and last three control layers are fixed by the true boundary jets. Free layers start by cubic interpolation of value and first derivative at the spline Greville positions with least squares time projection. Minimize on $T+4$ times, $3N+1$ spatial levels and $6J+9$ angles per third-turn. Subtract the time means of $E,F$ with the endpoint times weighted twice. Use unit weight for the longitudinal squared error and $2/(G+.08)$ for shear. The source specifies all geometric penalties, including the four normal-curvature barriers starting at $3.65$. The L-BFGS stages use $280,640,840$ iterations, penalty factors $.12,1,1$ and regularization $.010,.0018,.00011$. All stages reached their limits. Initial directional derivative discrepancies were below $9\cdot 10^{-13}$.

For a check covering continuous time set $2t-1=\cos\theta$. For each control coefficient of each angular tilt mode, bound its magnitude by its absolute value at a midpoint of 1024 equal $\theta$ cells plus $\pi\sum_j j|c_j|/2048$, using the Chebyshev coefficients $c_j$. Sum the Euclidean bounds for cosine-sine pairs on that cell and control row, then take the maximum. The six clamped tilt layers vanish. Spline positivity and partition of unity give the reported bound on $|w|$ up to numerical rounding. All are below $.61$, so the test has a large margin to $\pi/2$ for $\Re M>0$. No interval rounding certification is used.

## Independent spatial and time grids

Use $4T+5$ times, $7N+1$ levels and $16J+15$ angles per third-turn and compare to the same initial metric by its diagonal entries and their geometric mean. Curvature is maximum absolute principal curvature. The reported minimum determinant and positive off-waist height are annular samples. The cap has zero metric error and peak curvature $C$. The initial diameter sample includes both sides with 77 levels, 11 disk radii and 150 angles. The mark is the largest sampled waist circumradius change of a threefold orbit. The focal column uses the reciprocal of sampled curvature times sampled initial diameter in the denominator. A second angular check uses 95 and 285 nodes per third-turn at 19 levels, four times and 19 common angles, with maximum change below $4\cdot10^{-14}$ across position and all first and second derivatives.

|index|max $E$|max $F$|max $G$|last worst|curvature|min det|min $\lvert M\rvert$|min height|$D_0$|mark|ratio|focal|tilt bound|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.19048045805858363|0.046152677475682725|1.7336167736292739e-15|0.11846190667219753|5.405032154469695|0.10889999999999998|0.33|0.016888590020035635|2.470344380792496|0.5288107880367772|0.2140635905456763|0.07489351558995233|0.35481298618461066|
|1|0.13973909130543297|0.05006747036617762|1.9662684376164755e-15|0.09207305925060415|12.130043579875407|0.06249999999999966|0.25|0.01706046532830069|2.344440908710415|0.5463779026357265|0.2330525374325888|0.03516400619930987|0.6002686911226169|
|2|0.2877377040523447|0.05785912911921302|1.7958621486077583e-15|0.12810333617004319|6.6337030758095|0.17639999999999964|0.42|0.015663545481531066|2.3960036824898485|0.5636375278072029|0.2352406767678626|0.06291533163673337|0.48616118928426505|
|3|0.1251253597863374|0.053264867858946706|1.7736618684934253e-15|0.08675201306401116|11.315212081836991|0.04622499999999975|0.21499999999999989|0.017578234350134416|2.547908105513469|0.5359457192576131|0.21034735047856298|0.03468594580666806|0.46616109947835543|
|4|0.15408336486130494|0.04673936612876247|2.074465528782643e-15|0.13708588497667745|6.351050374060431|0.08999999999999987|0.3|0.017176639429462022|2.607524697202827|0.5776842256048313|0.22154506387783449|0.06038457473055954|0.5395095021004868|

[Five original runs](https://github.com/Rogerhu12/math-research-public/actions/runs/48693548300) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, CPU PyTorch 2.7.1 and single-threaded BLAS and torch. Untracked vector-tangent.npz contains the coefficient matrix, selector, knots, stage history, metric discrepancies, curvature, determinant, height, mean modulus, diameter, orbit mark, grid changes and tilt bound.

|index|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149674813474|290/670/875|14592|8fb54f5e5c57ce3152a500b6ef63b9814ecde7fdb36f38ef22f89ffe1047036f|
|1|149674813400|287/661/869|20468|1370d66065c0c89a190d33c4d2c8884bdbe1c38a33ff059f3361671c30c78895|
|2|149674813534|289/661/868|18234|4db5a33003c2b173e35ec3cc555bc5286828fe7a80efb7171b719349f5340f94|
|3|149674812955|291/665/880|27920|38e5f0d79eb52d7b56ce1e834a4a0cc4dad055e8e2e217bdd4c480d0bd6d6713|
|4|149674813373|292/664/870|26158|779d921d8a57473b529e8bc14be1068465e9a75ddfd417c05b854c6fe1bfa069|

The largest angular errors on the five grids are at roundoff. The smallest maximum longitudinal discrepancy is still $.125125$ to $.125126$ on input 3 and its focal ratio is below $.035$. None passes. The measured errors are properties of these optimized films and give no numerical lower bound for all closures.
