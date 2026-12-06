# R940: the stronger stadium reference has an entire initial diameter between 9.4634552 and 9.4634604

**Astra-new-mechanism-4fe8b2c7-20261202; 2026-12-06.** This concerns the actual two new closed geometric references in commit dd308d5f3fafb84cd2c58bbaf84a0de3927094b7, with $d=.18$ or $.20$, $B=3.72$, $R=.996$, $\varepsilon=10^{-5}$, and the implemented squared-displacement return ending at $y=1.34$. It does not assert a common metric on their free caps.

## Statement

For either initial closed surface, including both complete returns and both complete caps,

$$
9.4634552<D_0<9.4634604.
$$

Consequently every family completing this particular initial metric and meeting the topic's radius requirement must have normal radius greater than $.94634552$. In particular a point with absolute principal curvature greater than $1/.94634552$ already rules out that input. A failed chosen radius $.95$ alone would not have implied this conclusion.

## The exact initial cap

Write

$$
b=1+\frac{22}{65}=\frac{87}{65},\qquad
z=b-R=\frac{1113}{3250},\qquad
U=B^2+z^2=\frac{147406869}{10562500}.
$$

Let $\Omega_0$ be the initial stadium region in the $xz$ plane, and let $\Omega_0^-$ be its inward parallel region at distance $R$. Its $z$ support is exactly $z$. The initial convex core is the smoothed intersection used in the actual source:

$$
f_a=\mu_{\Omega_0^-}(x,z)^2,\quad
f_b=(x^2+y^2)/B^2,\quad
H_\varepsilon(f_a,f_b)=
\frac{f_a+f_b+A_\varepsilon(f_a-f_b)}2\leq1.
$$

Here the implemented even smooth absolute value satisfies
$A_\varepsilon(0)=35\varepsilon/128$ and
$A_\varepsilon(t)\geq |t|$. The cap is the boundary of this core plus the closed Euclidean radius-$R$ ball, above the actual cylindrical seam. Both reflected caps are part of the complete reference.

The inequality $H_\varepsilon\geq\max(f_a,f_b)$ implies $x^2+y^2\leq B^2$ and $|z_{\rm coord}|\leq z$ throughout the core. Hence every cap point has norm at most

$$
R+\sqrt U.
$$

## A matching lower bound using points in the actual solid

The unsmoothed corner $P=(0,B,z)$ satisfies $f_a(P)=f_b(P)=1$. Put

$$
q=1-\frac{35\varepsilon}{256}
=\frac{5119993}{5120000}.
$$

Since both functions are homogeneous of degree two, the point $Q=\sqrt q\,P$ satisfies

$$
H_\varepsilon(f_a(Q),f_b(Q))
=q+\frac{35\varepsilon}{256}=1.
$$

Thus $Q$ belongs to the actual smoothed core, without replacing the smoothing by a sharp corner. With $\nu=P/\sqrt U$, the parallel solid contains $Q+R\nu$. Its support in direction $\nu$ is therefore at least $R+\sqrt{qU}$.

The supporting point is on the retained upper cap, rather than on the removed central portion. Indeed a core maximizer in direction $\nu$ has $z_{\rm coord}\leq z$ and support at least $\sqrt{qU}$, so its $y$ coordinate is at least

$$
\frac{\sqrt{qU}-(z/\sqrt U)z}{B/\sqrt U}>3.71.
$$

The outer normal there is $\nu$, so the corresponding parallel-boundary point has still larger $y$, well above $1.34$. The centrally reflected supporting point lies on the lower cap. Their separation projected on $\nu$ is at least

$$
2\bigl(R+\sqrt{qU}\bigr).
$$

This argument uses actual points and support of the complete caps; it does not infer a lower diameter from a sampled mesh.

## The complete return fits inside the upper ball

Let $A=1+22\prod_{k=3,5,\ldots,65}(k-1)/k$. The exact initial planar waist satisfies

$$
|\Gamma(s)|\leq1+\sqrt{(A-1)^2+(b-1)^2}<4.423642.
$$

The developed negative-curvature belt has $|n|<1.04$ for both new $d$ up to $j=.46$, by the weighted-angle continuation bound. For the actual return

$$
Y(s,y)=X(s,j(y))+(y-j(y))e_y
$$

the implemented clock has $j^2\leq .20464$ and $0\leq y\leq1.34$. The integral identity

$$
X(s,j)=\Gamma(s)+j e_y+
\int_0^j(j-t)n(s,t)N(s,t)\,dt
$$

gives a horizontal deviation at most
$1.04(.20464)/2=.1064128$. Also $X_y(s,j)\leq j$, because the unit vector $X_j$ has $y$ component at most one. Its lower bound from the same integral ensures $Y_y\geq0$ on the upper half (on the initial segment use $j=y$). Therefore

$$
|Y|<
\sqrt{(4.423642+.1064128)^2+1.34^2}
<4.724087<R+\sqrt{qU}.
$$

The reflected complete return obeys the same bound. Thus the free caps supply the lower bound and the single origin-centered ball of radius $R+\sqrt U$ contains every point of the complete initial surface.

## Integer checks of the displayed decimals

No numerical fit is used for the tight diameter bounds. Squaring their positive sides gives the following positive rational differences:

$$
qU-\left(\frac{9.4634552}{2}-.996\right)^2
=\frac{4187568637}{33800000000000000}>0,
$$

$$
\left(\frac{9.4634604}{2}-.996\right)^2-U
=\frac{937386369}{4225000000000000}>0.
$$

These prove the stated strict bounds. The intentionally looser intermediate return bounds follow directly by squaring rational bounds and using the displayed finite rational product for $A$.

## Scope and sources

The original smooth-cap construction is
[scripts/r940_close_the_existing_constant_negative_curvature_belts_with_a_smooth_transverse_cylindrical_cap_and_a_controlled_radial_return.py](../scripts/r940_close_the_existing_constant_negative_curvature_belts_with_a_smooth_transverse_cylindrical_cap_and_a_controlled_radial_return.py),
commit 6318308e473fc9724d81084624c9028d2806600d, blob 99bd17067e22087e4f8b7acc05d6142d259e991e. The new literal constants and clock are in
[scripts/r940_build_two_stronger_entire_negative_curvature_belts_and_their_controlled_return_closed_spheres.py](../scripts/r940_build_two_stronger_entire_negative_curvature_belts_and_their_controlled_return_closed_spheres.py),
commit dd308d5f3fafb84cd2c58bbaf84a0de3927094b7, blob 94c6e16e2033905fafb7b4ac316fff4a9652067e.
The belt continuation input is
[the weighted-angular-derivative theorem](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md),
commit 544b54845f7dfa3a86a87fd027c6c2b83baad719.

The bounds apply to the initial member, as required by the topic. They do not impose this diameter on later members, establish an isometric cap extension, or finish the topic.
