# Curvature entering a weak circular seat on the positive side

Let a $C^2$ isometric immersion with principal curvatures of absolute value at most $c=1/r$ realize $d\ell^2+J(\ell)^2ds^2$. Normalize $J(0)=1$ and $J'(0)=0$. On $|s|<a$ its waist is the product of a planar circular arc of curvature $1/A$ with a vertical segment. Choose the sign of the normal making that circumferential curvature positive. Suppose $K=-J''/J$ is continuous, positive on $0<\ell<L$ and $J>0$. The material inside this initially curved strip satisfies the following bound, regardless of how the rest of the surface closes:

$$
 \sqrt{J(\ell)rK(\ell)}
 \le \frac1{\sqrt A}+\frac{\pi}{2a\sqrt r}\int_0^\ell J(v)^{-1/2}\,dv .
$$

There is a sharper scalar differential inequality. Put $\phi(s)=\cos^2(\pi s/(2a))$ on the arc and write $\langle u\rangle=\int_{-a}^a\phi u\,ds/\int_{-a}^a\phi\,ds$. In the angular and meridian orthonormal frame denote the shape entries by $k,m,n$. Then $q=J\langle k\rangle$ is continuously differentiable and
$$
 q(0)=1/A,\quad q\ge JrK,\quad
 q'\le\frac{\pi}{a}\sqrt{(c-q/J)(q/J-rK)}+J'JK/q.
$$

Indeed, $\partial_\ell(Jk)=m_s+J'n$ is distributional Codazzi for the continuous shape, obtained by commuting derivatives of the $C^1$ physical frame. Testing in $s$ with $\phi$ gives a continuous right side $\langle-\phi'm/\phi+J'n\rangle$. The angular and meridian principal curvatures are both positive on the arc at every positive time, by continuity from its positive circumferential curvature at the product waist and $K>0$ on the intervening strip. Thus $k\ge K/c$ there. From $kn-m^2=K$ and $\det(cI-S)\ge0$ one gets $m^2\le(c-k)(k-K/c)$. Jensen gives
$$
 \langle m^2\rangle\le(c-q/J)(q/J-K/c),\qquad
 \langle n\rangle\ge K/\langle k\rangle .
$$
Using $\int(\phi')^2/\phi\,ds=(\pi/a)^2\int\phi\,ds$, Cauchy–Schwarz controls the angular flux, while $J'\le0$ gives the stated sign on the meridian term. Dropping that term and $K$ gives the displayed square-root bound. No differentiability of $S$, agreement with a surface of revolution, or propagation through a parabolic seam is assumed. The test concerns exact realization of the registered physical seat and exact $g$. It does not convert an exact contradiction into a finite distortion lower bound.

## Directed scalar test on an area-coordinate spline

Set $x=\mathcal A/\mathcal A_f$, with $x=1$ where the material leaves the flat collar toward the pole, and let $W(x)$ be the squared orbit radius. Then $d\ell=-\mathcal A_f\,dx/(2\pi\sqrt W)$, $J=\sqrt{W/W(1)}$ and $K=-2\pi^2 W_{xx}/\mathcal A_f^2$. The orbit radius changes by a possible constant normalization at the waist, which leaves $-J''/J$ invariant. For a small cell bound its meridian length above by $\Delta$, and choose lower bounds $J_0>0$ and $K_0\ge0$. Let $B=J_0rK_0$. Starting from an upper bound $U$ on the entering $q$, a new upper bound is
$$
 U_{\rm out}=B+
 \left(\sqrt{(U-B)_+}+\frac{\pi}{2a}\sqrt{\frac{c}{J_0}}\,\Delta\right)^2.
$$
This follows by integrating $q'\le(\pi/a)\sqrt{(c/J_0)(q-B)}$ wherever $q>B$, or after a positive regularization of the square root. Compare $U_{\rm out}$ with a lower bound for $JrK$ at the *same physical station*. The source does all spline evaluation, coefficient conversion and subdivision with rational arithmetic; 224-bit balls are used for the remaining square roots and constants.

This test is different from the [negative-curvature Cauchy development of the weak arc](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md). A short strictly positive entrance must satisfy the angular mass bound even when uniqueness at its parabolic boundary is unknown. The [propagation of a circular orbit arc already inside positive curvature](R940-a-partial-circular-or-helical-latitude-inside-a-positive-curvature-component-determines-the-entire-rotational-action.md) has an additional starting assumption.

If an exact candidate's shape **on the positive side** has a one-sided jointly real-analytic extension in $(s,\ell)$ to an open subarc of the parabolic seam, a separate stronger conclusion follows. Assume the radial metric also has such a one-sided analytic extension. Near the seam $k>0$ and one can eliminate $n=(m^2+K)/k$ in the two Codazzi equations. They are in analytic Cauchy form for $\partial_\ell k$ and $\partial_\ell m$; all normal Taylor coefficients follow recursively from the trace $(1/A,0)$. The analytic local surface of revolution with horizontal radius $AJ$ and height derivative $\sqrt{1-A^2(J')^2}$ has these traces. Equality of the Taylor series gives equality on a genuine open positive-curvature patch. The cited orbit propagation then forces the whole period at that latitude to trace the physical circle, requiring $P/(2\pi A)$ to be a positive integer. The smoothness conclusion here is expressly one-sided on the unknown physical embedding. It does not follow just from analyticity of the radial data in the interior.

The actual target is the first area-coordinate target on the repaired nineteenth field, candidate member SHA256 **672b07a7dcca20111cb7b8966dc400ff1a87eb587bef9329bc191901ddba8011**, artifact **16201787505**, run **48136555135**. The later negative-entrance target is a different function. New directed source blob **9e258db2ce4a51722a4d9766dff008b857dc80d3**, trigger **274330c12e18403db14104fab1c9e871a39bb2bc**.


## Result for the first positive entrance on the repaired nineteenth field

For $A=300$, $a=3.10$, the endpoint controls of $W$ agree in the last four positions. On the last degree-five polynomial span $K$ is therefore a quadratic factor $(1-x)^2$ times a linear function. All 82 visited dyadic cells are in this single span and have nonnegative exact Bernstein controls for $K$, with strictly positive inward endpoint values at the reported stations. Thus $K>0$ in the open interval from the seam to each witness. Enclosing both $\sqrt{W(1)}$ and the supplied radius interval, with an additional $10^{-12}$ on both ends, gave $3.0050127524116<R<3.0050127524137$. The scalar recurrence and the whole arc give these strict inequalities (rounded outwards).

| Radius to be supported | Upper bound on distance from flat entry | Curvature lower bound | Required lower bound for $q$ | Upper bound for $q$ |
|---|---:|---:|---:|---:|
| .950 | .003323084 | .0039152072 | .0037194468 | .0034904144 |
| .619 | .004120624 | .0059828428 | .0037033796 | .0035779256 |
| .500 | .004652318 | .0075948168 | .0037974083 | .0036396472 |
| .250 | .006912015 | .0164679887 | .0041169969 | .0039875773 |
| .125 | .010899716 | .0396500100 | .0049562492 | .0048528692 |

Even the simple closed integral bound suffices at $r=.619$, giving $q<.0036468161$ against $q>.0037033796$. The two true endpoints of the waist arc are separated by $600\sin(6.20/600)>6.1998$. Hence the required tube radius exceeds $.61998$. This *specific* first positive-entrance area metric and the registered circular seat have no exact $C^2$ realization meeting the requested thickness. The stronger last row shows that even $r=.125$ fails. The result imposes no finite-ppm bound and does not apply to the altered area target with a genuinely negative entrance. The earlier pointwise $|K|$ bound on this target remains valid.

Run **48139396151**, job **147736549560**, artifact **16203146670** (1255 bytes, SHA256 **99d694fd03c3a153650f20abc8c358330682e99da5ad94ea43d6e6d54817db10**). The exact binary spline and all its controls were recovered from the original artifact, with no repeated surface or metric fit.


## The integral-defined target and its dependent endpoint controls

The preceding first computation treated the area scale and spline controls saved in binary as exact inputs. The mathematical target instead sets $\mathcal A_f=\pi\int_0^{\exp(-2e/R)}\exp(\alpha(s))\,ds$. The last four controls are jointly $R^2$, and the control at index one depends on $\mathcal A_f$. We enclosed this defining integral and relocked the entire endpoint family. In 16,896 cells, interval Bernstein values and first two derivatives of the density spline bound $(\exp\alpha)''=\exp(\alpha)[(\alpha')^2+\alpha'']$. The midpoint quadrature has absolute error at most $h^3\sup|(\exp\alpha)''|/24$ on each cell. The integration endpoint is enclosed separately and the clamped transition has matching first two derivatives at both ends. The result is
$$
 75.81400120<\mathcal A_f<75.81400227 .
$$
The two exact rational Bernstein polynomials obtained by assigning all four controls the same lower or upper $R^2$ bound enclose $W$ and its second derivative throughout the last span. Here $3.0050127524116<R<3.0050127524137$; the pole controls have support disjoint from this span. The entire prefix to each test point has $K>0$ away from the seam. With these dependencies present simultaneously, at $x=.998973781779661$, $r=.619$ would require $q>.00370337961$, whereas the simple integral bound gives $q<.00364681605$. At $x=.997119968220339$, $r=.125$ would require $q>.00554859304$, whereas $q<.00552181273$. Thus the strict exclusion also holds for the defining integral and dependent endpoint controls. Any other target retaining exactly the same $\alpha,e,R$ may reuse the area integral, but must test its own $W$ on the entrance.

Source **d49a8c1026201908ef5af6bbc01ba84b4120db8a**, blob **0d5976c99d3a3f0ba7a6a0e3993127076559ef4a**, trigger **ba65ee884c03534111dfc96a0a50aa4400f7c66d**, run **48140806819**, job **147741593829**, artifact **16202489431** (973 bytes, SHA256 **b04c3dd57c8cf9d1b9af2128dd56f891f9238033b7e8854cfee417064e31baac**).
