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
