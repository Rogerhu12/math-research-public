# R2654. Whole-sphere continuous-time bound at the largest B interior peak

**Continuum result.** Use the exact R2642 path, with the R2566 first spatial mesh, the B initial surface fixed, and the two degree-sixteen replacements. On the entire eighth interval (numbered from zero) the relative spectral Gram error of the **actual closed sphere**, over every material point, every tangent direction and every real time, is less than **.35 ppm**. The endpoints are the exact stored dyadics for $1/3$ and $5/12$. This is the interval containing the largest measured peak of R2642. It does not establish the finer convergence target, or a focal-radius estimate.

**Definition and time rule.** Write $P$ for the R2151 position and $V$ for the total correction. At a knot $a$ of the R2566 first mesh take the three R2506 B layers with their own exact cubic cardinal weights at $a$, plus the physical fourth-layer position solved there. At zero use the initial terms only. For $a\le t\le b$ interpolate these *corrections* by their secant. Add the R2642 part 0 polynomial of degree $h=16$ in the fourth space, with zero endpoints. Apply the exact R2506 and R2546 spatial equations. All choices concern actual Cartesian functions, including the shared waist, pole and seam two-jets. These choices give a continuous path in spatial $C^2$.

Use $N=2(\max(d_9,h)+h)=78$ from R2618. The cosine abscissae are $u_i=(1-\cos(i\pi/N))/2$. With $t=(1-u_i)a+u_i b$, each interior field $j=1,\ldots,h-1$ has coefficient
$$
 \frac{1+2\sum_{k=1}^{h-1}\cos(ik\pi/N)\cos(jk\pi/h)+(-1)^j\cos(ih\pi/N)}{h}.
$$
This is the inverse cosine interpolation formula, with the endpoint controls omitted because they vanish. In particular the final frequency is evaluated on the *oversampled* grid. The preliminary run 48962246036 used a wrong last frequency and is discarded throughout. The program below uses the displayed formula.

**Spatial estimate at every time node.** In the regular R2159 frames let $A=dP,\ B=dV$, using $r^{-1}\partial_q$ on the disk with its regular polar limit. Subscript 0 means the actual initial map, so $g=(A_0+B_0)^T(A_0+B_0)$. Split at the union of the native, graded and fourth-layer dyadic knots of the fields in the test. On each radial interval choose a symmetric test matrix $W(q)$ of angular degree 16. It uses even-frequency cosine diagonals and an even-frequency sine off-diagonal. Its exact coefficients are the exported binary64 fit to a numerical inverse square root at the central radius. No accuracy of this fit is assumed. With $D(A,B)=A^TB+B^TA+B^TB$, enclose
$$
 K=W^TgW-I,\qquad H=W^T[D(A,B)-D(A_0,B_0)]W .
$$
Bounds $\|K\|\le k<1,\ \|H\|\le b$ imply invertibility of $W$ and relative Gram bound
$$
 b/(1-k)+7.71\cdot10^{-9}.
$$
Indeed R2259 bounds the omitted difference $A^TA-A_0^TA_0$ by $7.400849$ ppb relative to the original initial Gram, whose ratio to $g$ is below $1.038$ by R2558.

**Polynomial enclosure in space.** Form the true radial derivative polynomials for both repaired spectral families of $P$, with the angular derivative divided algebraically by $r$ on the disk. The disk conversion uses
$$
 u^m\sum_{l=0}^j {j\choose l}{j+m\choose j-l} (u^2-1)^{j-l}u^{2l},\qquad u=r/R
$$
followed by the monomial-to-Chebyshev binomial formula. The shoulder uses the derivative of its original Chebyshev basis. Each spectral entry has global radial degree below 120 in the original normalized coordinate. Its total Chebyshev and angular coefficient mass at each node is below 2, by the checked 1.8 threshold and the rounding estimates below.

On a subinterval the normalized half-width is below .005. The local Bernstein ellipse of parameter 10 lies inside the global ellipse of parameter 1.3. Indeed the sum of distances to $-1,1$ is at most $2+2(.005)(5.05)<1.3+1/1.3$. Thus the spectral entry is bounded there by $2(1.3)^{120}$ for real angle. Truncating the local Chebyshev series at 26 costs at most
$$
 4(1.3)^{120}10^{-27}/(1-1/10)<3\cdot10^{-13}.
$$
This truncation is only in the proof. The numerical kernel evaluates all the spectral coefficients.

Native and correcting positions are quintic in radius on each interval. On disk intervals $[c,f]$ with $c>0$, multiply both matrix expressions by $(r/f)^2$ to clear the angular denominators. Then $(f/c)^2<1.266$ by subdivision. On the first disk interval the constant angular term vanishes and division is exact. No clearing is needed there or on the shoulder. The resulting degrees are at most 54 for $K$ and 33 for $H$, since $H$ has no pure $A^TA$ term. Both angular degrees are at most $2\cdot123+32=278$.

Apply the cosine norming inequality of R2558 to the quadratic form of each fixed unit vector, first radially with 72 Lobatto intervals, then in angle with 384 equal intervals per quadrant. By the parities the matrix spectrum on each quadrant is a reflection of that on the first. The factors are bounded by
$$
 \sec(d\pi/144)\sec(278\pi/1536)
 < \begin{cases}3.15& d=54,\\1.62&d=33.\end{cases}
$$
Use a further factor 1.266 only where the denominator was cleared.

**Arithmetic reserves.** Directed Arb operations at 384 bits construct the repaired coefficient transforms, the physical clocks, the local power-basis restrictions and all trigonometric and radial tables. For the native angular terms on positive disk cells the normalization uses the left endpoint for the constant term and the cell width for every nonconstant term. The compensating evaluation factors are at most one, since $0\le r-c\le r$. At the origin shift the powers down by one. The correction layers follow the same convention. The checked errors on export are $2^{-52}|x|+2^{-142}$ for coefficients and $2^{-52}$ absolute for the evaluation and scalar weight tables. The data are multiplied in binary64. Here are explicit allowances for this step.

* Each native control row has coefficient mass below 120. Native weights are nonnegative with sum one. The spectral mass per control is below .08 and the two cardinal absolute sums are each below ten. A separate initial term has weight one. For the correction the individual and summed power rows have mass below .25, with at most seven terms per sum. The interior cardinal absolute sum is below six, in addition to the unit-mass secant. The indicated mass checks use positive floating sums of fewer than 10,000 entries. In the estimates below one may replace the strict thresholds by 121, .081 and .251.
* For scalar products of length $l\le124$ use $3l\,2^{-53}$ times the sum of absolute products, covering also contraction and regrouping, with an additive $10^{-280}$ for tiny terms. Apply this successively to the clock, radial and angular contractions. For example the native entry uses lengths $27,6,58$ and mass 121. In addition to these product errors the 27 weights cost $27\cdot121\cdot2^{-52}$, and coefficient and table exports cost less than $5\cdot121\cdot2^{-52}$. For the spectral part use lengths $114,120,58$, mass $21(.081)$ and weight error $114(.081)2^{-52}$. For the correction use lengths $18,6,124$, mass $7(.251)$ and weight error $18(.251)2^{-52}$. Even before summing its layers each row has mass below .251, so seven additions and their coefficient exports cost less than $10^{-13}$ in the final entry. Including the join of spectral and native entries and the local Chebyshev tail, errors per entry are below $5\cdot10^{-11}$ for $A$ and $10^{-12}$ for $B$.
* The fitted coefficient mass, measured as the Frobenius norm of the three entrywise absolute sums with the mixed entry counted twice, is below 28. Nine-term evaluation of $W$ costs less than $2\cdot10^{-13}$ in Frobenius norm. Thus the transformed tangent errors in Frobenius norm are below $4\cdot10^{-9}$ for $AW$ and $10^{-10}$ for $BW$, using $\|A\|_F<310,\ \|B\|_F<5$ from the masses. The kernel measures $\|BW\|_F<.08$. The measured initial frame error is below .023, giving $\|(A_0+B_0)W\|_F<1.5$ before these reserves. For this first inference one can use the sum of the two computed squared column lengths on the diagonal, allowing $10^{-10}$ for the short sums. Expanding the Gram and including the two transformed errors costs less than $2\cdot10^{-7}$ for $K$.
* Therefore at the test points $\|AW\|_F<1.6$ by R2558 and R2259. In one $D$ term the propagated error is bounded by $2(.081)(4\cdot10^{-9})+2(1.6+.081)10^{-10}+10^{-16}$. There are two such terms. Short arithmetic in the matrix kernel and the symmetric two-by-two norm formula adds less than $10^{-11}$, using the absolute product sums and the Euclidean norm of the diagonal difference and doubled off-diagonal. The total $H$ allowance $8\cdot10^{-9}$ is sufficient. Both the tests on the polynomial approximants and the return from them to the actual functions are covered: the tail alone, on returning, has transformed error below $3\cdot10^{-11}$ per Frobenius norm of the tangent array. For that return, apply the same norming argument to $BW$, clearing only one denominator where needed. Its degrees are at most 5 and 139, so $\|BW\|_F<1.266(1.62)(.081)<.17$ throughout, using scalar projections in Frobenius space. The extra $H$ cost for both times together is then below $4(.17)3\cdot10^{-11}$. The $K$ polynomial bound gives $\|(A_0+B_0)W\|_F<1.6$ for the truncated initial tangent and a return price below $10^{-10}$. In each allowance one can reserve $10^{-9}$ before extension for this final return, since the norming factors are at least one.

**Numerical cover.** On the shoulder the resulting maximum $k$ is below .04225 and on the disk below .08908. After dividing by $1-k$ and restoring the old error the respective upper bounds are $.221968$ and $.028132$ ppm, rounded up. Finally apply the R2618 transfer, with $h=16$ and $d_9=23$. In ppm this costs at most
$$
 \sqrt2(.222+.01371)+.01371 < .35 .
$$
The bound now includes every intervening time. The comparison uses the single initial $g$ at every step.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/94bfe3b77a8f84f0ebdfed57407951936ded1e53/.github/workflows/larger-6b811939-exact-cosine-rows-in-the-full-continuous-slab-test.yml) · [Public run 48963154782](https://github.com/Rogerhu12/math-research-public/actions/runs/48963154782). Use parts 0 and 1. Rows give part, interval, number of radial cells, open cells, column maxima, SHA-256 of coupled-report.json. The last five maxima are the sampled frame defect, sampled transformed correction norm, maximizing flattened index, enlarged frame bound and resulting node price. The archives give the individual cell values.

```
0 8 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006233151489986634, 4.666424739549786, 1.221085860280578e-07, 0.013409320006384506, 0.0005750393483247319, 1208476.0, 0.0422399880201112, 2.2196779602036515e-07] 918d71372091fcaf9dd25ea5a83e52e37c6a7d47056fa0e5d9ca8585666cd3b3
1 8 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022096, 1.2744338585659566e-09, 0.022335311171498826, 0.001759605937384064, 2236189.0, 0.08907178500082015, 2.813129214137888e-08] cee56a04a0a834ee532bc952fc5e409d4558b1fd95ebad55c5c58b6dd2b02b5b
```
