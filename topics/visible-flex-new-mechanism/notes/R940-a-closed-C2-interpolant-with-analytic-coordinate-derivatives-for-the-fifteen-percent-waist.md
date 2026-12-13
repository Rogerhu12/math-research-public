# A closed $C^2$ map at the fifteen-percent waist, with derivatives on the whole material sphere

**Numerical evidence with an explicit regularity argument.** The [Node evaluator](../scripts/r940_interpolate_the_large_planar_waist_as_a_C2_map_of_the_whole_material_sphere.js) defines a $C^2$ map by interpolation between the [mixed-boundary rows](R940-matching-the-positive-ramp-and-the-pole-as-one-boundary-problem-at-the-fifteen-percent-waist.md). It evaluates the position and all first and second derivatives at a requested material point and phase. The regularity assertion concerns the interpolant with its coefficients viewed as real numbers. Injectivity, curvature and metric inequalities on the continuum have not been certified. The material movement estimate remains about $.15004D$ and an angular shift alone keeps the unmarked image fixed.

## Calling the evaluator

Use Node with the preceding mixed-boundary script in the same directory. Running the evaluator directly prints the diagnostic on each of three fixed-input grids. A local caller can use

```js
const source = require('./r940_match_the_positive_ramp_and_pole_and_export_the_fifteen_percent_sphere.js');
const interpolation = require('./r940_interpolate_the_large_planar_waist_as_a_C2_map_of_the_whole_material_sphere.js');
const model = interpolation.model(source.medium);
const frame = model.at(0.25 * model.L, 0.4, Math.PI / 2);
```

The arguments are $s\in[-L,L]$, material angle $\theta$ and phase $\omega$ in radians. The phase adds to $\theta$. The ordinary movement takes $0\le\omega\le\pi/2$. The result has six successive triples
$$
            X,\quad X_s,\quad X_\theta,\quad
                       X_{ss},\quad X_{s\theta},\quad X_{\theta\theta}.
$$
The comparison metric is $ds^2+R(s)^2d\theta^2$, with $R$ returned by `model.radius(s)`. It is the same for all mesh resolutions. An independent profile computation uses 2048 panels on each of the cosine part, cubic ramp and polar interval. Integrate $f,f_x$ on the ramp by Runge–Kutta and the three arclength integrals to fourth order. The radius lookup uses quintic Hermite data $R=1/f$, $R'=-f_x/\sqrt{1+f_x^2}$, $R''=-KR$ at these independent nodes and the corresponding limits at the pole. This fixes $L$ at approximately $2.19491236187433$. On each shooting grid with terminal arc coordinate $L_h$, use $s_h=sL_h/L$ in the physical interpolation, including this chain factor in the returned derivatives.

## Construction

First apply the pole correction of the mixed calculation to the position and its first two meridian derivatives. The uncorrected triples are $X,T,-kN$. Differentiate the correction polynomial in the remaining arc distance $r=L_h-s_h$, using $\partial_{s_h}=-\partial_r$ on each fixed polar material meridian. It vanishes through four derivatives at the outer end of its unit interval. Both this region and the reference to the terminal sample on the same meridian are entirely within the frozen-angle part.

For each row use a uniform auxiliary angle $\eta$ with $N$ intervals on a quadrant, step $h=\pi/(2N)$. Interpolate the nine components of those three corrected triples and the material angle displacement $\theta-\eta$ as functions of $\eta$. Obtain nodal derivatives up to order four by trigonometric differentiation with the two vertical mirrors. Horizontal $x,y$ components use cosines and sines of odd frequencies respectively, vertical components cosines of even frequencies. The angle displacement uses sines of even frequencies. The highest cosine frequency $2N$ has half normalization, and its sine is excluded. Enforce the exact reflection zeros in all the nodal data. The derivatives used in one angular panel are scaled to its local coordinate on $[0,1]$.

The piecewise interpolant uses degree nine with four matching derivatives. More generally for $d$ derivatives and the $k$-th left datum, $0\le k\le d$, the basis function on a normalized interval is
$$
           \frac{u^k}{k!}(1-u)^{d+1}
                    \sum_{j=0}^{d-k}\binom{d+j}j u^j .
$$
The right basis uses $1-u$ and factor $(-1)^k$. The derivative conditions follow from truncating the series for $(1-u)^{-d-1}$. Thus the extension across the vertical mirrors is $C^4$.

Inversion of each angular map is part of the definition. In units of one grid step the angle displacement jets are rounded to multiples of $2^{-42}$. The script checks **with integers** that all degree-eight Bernstein coefficients of the derivative of the full material angle in these units exceed $1/4$. To see the check, let $A_k$ be the left derivatives of the full polynomial in the normalized variable, and let $m=9$. The first five degree-nine Bernstein coefficients of the polynomial are
$$
      B_i=\sum_{k=0}^i\binom ik\frac{A_k}{m(m-1)\cdots(m-k+1)}
                         \qquad(0\le i\le4).
$$
This is the finite-difference formula at zero, inverted. Use the analogous reversed list from the right with alternating derivative signs. The tested derivative coefficients are $m(B_{i+1}-B_i)$. The endpoint displacement is zero, so these maps are strictly increasing onto their quadrants, with $C^4$ inverses. The implementation evaluates the inverse by bisection for the panel index and Newton iteration within the panel. Angular derivatives use the two chain rules for the inverse. Rounding in evaluating these formulas has no interval enclosure.

At a prescribed material angle, use the resulting three triples as the value, first derivative and second derivative in a quintic Hermite interpolation in $s_h$ between consecutive rows. This time $d=2$ in the displayed basis. The angular map of each row is inverted separately. In particular the two ends need not have the same auxiliary angle for this interpolation. The definitions give two continuous mixed derivatives and all other derivatives through order two across the joins. The equatorial reflection matches since the horizontal meridian velocity vanishes there and both the height and its second meridian derivative vanish. The coordinate reflections are also imposed on the derivatives by the chain rule.

At the final row use the exact functions of **material** angle
$$
       H e_z,\qquad -e_r(\theta),\qquad
             -(k_0\cos^2\theta+k_1\sin^2\theta)e_z
$$
for the three triples, with $H,k_0,k_1$ from the endpoint correction. The last quintic as $r\to0$ is consequently
$$
     H e_z+r e_r(\theta)
         -\tfrac12 r^2(k_0\cos^2\theta+k_1\sin^2\theta)e_z
                   +\sum_{j=3}^5 r^j a_j(\theta).
$$
The first three terms are polynomial in $r\cos\theta,r\sin\theta$. Each remaining term has continuous angular derivatives to order two and its Cartesian derivatives of orders $0,1,2$ are $O(r^j),O(r^{j-1}),O(r^{j-2})$. This proves $C^2$ at the pole as well. The south pole follows by reflection. The phase acts smoothly on the source sphere, hence gives continuity into $C^2$.


## Diagnostic and a criterion for a continuous reach certificate

The diagnostic uses the actual derivatives of this interpolant. It takes $N+1$ uniformly spaced **material** angles on one quadrant and four equally spaced positions in each arc panel including the left endpoint. The polar limit is not included in these samples. For $U=X_s$, $V=X_\theta/R$, the Gram error is the operator norm of the $2\times2$ Gram matrix of $U,V$ minus identity. The normal is $(V\times U)/|V\times U|$. The curvatures use the actual first form and the three second derivatives projected onto that normal. The sampled diameter is twice the largest sampled distance from the origin, using the three coordinate mirrors.

| $N$ | Gram error | Diameter | Maximum absolute curvature | Minimum $X\cdot N_{\rm out}$ |
|---:|---:|---:|---:|---:|
| 48 | $2.8035\cdot10^{-6}$ | 2.9389462 | 3.40117049 | .3469338 |
| 72 | $4.6878\cdot10^{-7}$ | 2.9389556 | 3.40117049 | .3469338 |
| 114 | $3.8685\cdot10^{-8}$ | 2.9389579 | 3.40117049 | .3469306 |

The smallest angular Bernstein coefficients were about $.294016$ for all three evaluations. The waist half-width difference is about $.4409573$, giving about $.15004$ of the sampled diameter. The waist points are actual interpolation nodes and give this lower witness independent of the intervening interpolation. The table is not a uniform bound on the quotients. It also does not prove convergence at fixed input past the measured grids.

For a possible continuous check it would suffice to certify immersion, $X\cdot N_{\rm out}>r$ and $\|S\|<1/r$ everywhere on this material sphere. The numerical candidate $r=.294$ is close to the measured curvature limit, so a verified upper bound on the curvature would be necessary. Here is the proof of sufficiency. For $|\xi|\le r$ the map $X+\xi N_{\rm out}$ is an immersion with the same normal. Its radial projection is a local diffeomorphism since its dot product with that normal is positive. Compactness makes this a covering of the unit sphere, and connectedness and simple connectivity give a diffeomorphism. At fixed direction $e$ the radius of the corresponding layer has derivative $1/(e\cdot N_{\rm out})>0$ with respect to $\xi$. Thus all layers are individually embedded and mutually disjoint. Nearest points at distance less than $r$ exist by compactness and lie on such normal segments, so each is unique. This would give the same reach bound at every shift.
