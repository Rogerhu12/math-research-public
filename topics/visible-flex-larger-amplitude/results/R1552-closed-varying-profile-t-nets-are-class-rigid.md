# R1552. A simple closed trajectory prevents a nontrivial material T-net flex

**Status: proved in the specified class.** A continuous exact isometry which preserves a single T-net with a genuinely varying profile and an everywhere nonzero generator cannot bend an embedded annular band with a simple closed trajectory. This does not exclude general surface deformations, assemblies of different T-nets, or approximate isometries at a specified tolerance.

## Input and scope

Let $u$ be periodic with period $P$, and let $v$ range over a connected compact interval $I$. Consider the actual material map
$$
X(u,v)=(\gamma(u)+f(v)\xi(u),z(v)),
\qquad \xi'(u)=\lambda(u)\gamma'(u).
\tag{1}
$$
Here $\gamma,\xi$ are planar and periodic, $\gamma$ is a regular simple closed curve, $f$ is nonconstant, and
$$
g(u)=|\gamma'(u)|>0,\qquad
h(u)=\det(\xi(u),\gamma'(u))\ne0.
\tag{2}
$$
The surface is an immersion. In particular $1+\lambda(u)f(v)$ never vanishes after the normalization $f(v_0)=0$. All spatial functions can be taken $C^2$; the proof uses only the first derivatives and their continuity.

A material T-net deformation means a continuous family, in the spatial $C^1$ topology, of periodic immersions of the form (1), with possibly changing $\gamma,\xi,f,z,\lambda$, with exactly the same full material first form. The same $u$- and $v$-curves remain the designated trajectory and profile curves. A common ambient rotation or translation is immaterial; the parallel trajectory planes may be registered to the horizontal plane throughout the time interval. The theorem concerns this class, not an assumption that every isometry preserves a chosen net.

The normal form and the elementary first-form equations below are consistent with Theorems 4.3 and 5.7 of Ivan Izmestiev, Arvin Rasoulzadeh and Jonas Tervooren, [Isometric Deformations of Discrete and Smooth T-surfaces](https://arxiv.org/html/2302.08925v1), arXiv:2302.08925v1 (2023); published in Computational Geometry 122 (2024), 102104. Their finite formulas describe open-coordinate patches. The periodic obstruction proved here also permits zeros and sign changes of the angle derivative of $\xi$, which the stated hypothesis of their general deformation theorem excludes.

## The material normalization

Absorb the value of $f$ at a fixed $v_0$ into $\gamma$, so $f(v_0)=0$ initially and at every time. The new $\gamma$ is exactly the trajectory at $v_0$. Choose $v_1$ with $f(v_1)\ne0$. The relation $\xi'=\lambda\gamma'$ is preserved by this absorption because $X_u\ne0$.

The first metric entry is
$$
E(u,v)=g(u)^2(1+\lambda(u)f(v))^2 .
\tag{3}
$$
At $v_0$, metric equality fixes $g$. The factors in (3) are continuous and nonzero on the connected $v$ interval and equal one at $v_0$. Their signs therefore agree, and
$$
\lambda_t(u)f_t(v)=\lambda(u)f(v).
\tag{4}
$$
The function $\lambda$ cannot vanish identically. Otherwise $\xi$ would be a fixed vector and
$$
\int_0^P h(u)\,du
=\det\left(\xi,\int_0^P\gamma'(u)\,du\right)=0,
$$
contrary to the fixed nonzero sign of $h$. Thus (4) at some $\lambda(u)\ne0$ implies $f_t(v_1)\ne0$. Rescale $\xi_t$ and inversely rescale $f_t$, without changing $X_t$, so that $f_t(v_1)=f(v_1)$. Equation (4) then gives
$$
f_t=f,\qquad \lambda_t=\lambda,\qquad |\gamma_t'|=g .
\tag{5}
$$
This normalization is continuous in time. It neither changes the material parameters nor discards a metric condition.

Put
$$
a(u)=\gamma'(u)\cdot\xi(u),\qquad c(u)^2=|\xi(u)|^2.
$$
The remaining two first-form entries are
$$
F=f'(1+\lambda f)a,\qquad G=f'^2c^2+z'^2 .
\tag{6}
$$
Because $f$ is nonconstant, $f'(v_*)\ne0$ at some point. Equality of $F$ there fixes $a$. Equality of $G$ implies that, for one real continuous scalar $s(t)$,
$$
|\xi_t(u)|^2=c(u)^2+s(t),\qquad
z_t'(v)^2=z'(v)^2-s(t)f'(v)^2 .
\tag{7}
$$
Initially $s=0$.

## The exact turning integral

The planar Gram determinant gives
$$
\det(\xi_t,\gamma_t')^2
=(c^2+s)g^2-a^2=h^2+s g^2 .
\tag{8}
$$
Let $\varepsilon$ be the constant sign of the initial $h$, and define
$$
d=\min_{u\in[0,P]}\frac{h(u)^2}{g(u)^2}>0.
$$
For $s$ sufficiently close to zero, continuity selects
$$
\det(\xi_t,\gamma_t')=
\varepsilon\sqrt{h^2+s g^2}.
\tag{9}
$$
The angular derivative of the nonzero planar field $\xi_t$ is consequently
$$
\frac{\det(\xi_t,\xi_t')}{|\xi_t|^2}
=\frac{\lambda\varepsilon\sqrt{h^2+s g^2}}{c^2+s}.
$$
Its complete turning is the scalar function
$$
\Theta(s)=\int_0^P
\frac{\lambda(u)\varepsilon\sqrt{h(u)^2+s g(u)^2}}
     {c(u)^2+s}\,du .
\tag{10}
$$
All functions of $u$ in (10) are the fixed initial physical input. The function $\Theta$ is real analytic on $(-d,\infty)$. Indeed, both radicands and denominators are uniformly positive on compact subintervals there; $h^2/g^2\le c^2$. Standard uniformly convergent local power series can therefore be integrated in $u$. Analyticity in this scalar does not require analyticity of the surface.

Because $\xi$ is everywhere transverse to $\gamma'$, it is homotopic through nonzero planar fields to one of the two continuous unit normals to $\gamma$. Its degree is the turning number of the regular simple planar curve, namely $+1$ or $-1$. Thus
$$
\Theta(0)=2\pi n,\qquad n\in\{-1,1\}.
\tag{11}
$$
Periodicity of $\xi_t$ forces its turning to be an integer multiple of $2\pi$. Near the initial time its degree is unchanged, so every actual nearby isometric member obeys $\Theta(s)=2\pi n$.

On the other hand, the integrand in (10) is uniformly $O(s^{-1/2})$ as $s\to+\infty$, and hence
$$
\lim_{s\to+\infty}\Theta(s)=0 .
\tag{12}
$$
No assumption is made that the vertical square root in (7) remains real for large $s$. The large positive scalar is used only in the analytic continuation of the explicitly defined turning function (10), whose radicand and denominator are then positive. Therefore $\Theta$ cannot be identically $2\pi n$. Its level set $\Theta(s)=2\pi n$ is discrete in $(-d,\infty),$ in particular at zero. A continuous physical path starting at $s=0$ must remain at zero locally.

The same argument at every time with $s=0$ shows that the zero set of $s(t)$ is relatively open as well as closed. It is nonempty, and the time interval is connected. Thus $s(t)=0$ for the whole family. This also prevents escape through a later vanishing transverse determinant: (8) remains the original positive $h^2$ throughout.

More generally the argument works for any initial periodic net satisfying (2) whose nonzero field $\xi$ has nonzero degree. Simplicity of the actual trajectory is the direct geometric condition which supplies that degree for an embedded annulus.

## Constant scalar means an actual rigid motion

At $s=0$, the length and angular derivative of $\xi_t$ are the original ones. Hence for one planar rotation $R_t$,
$$
\xi_t=R_t\xi .
$$
The dot product $a$ and the signed determinant $h$ recover
$$
\gamma_t'=\frac{a\,\xi_t+h\,J\xi_t}{c^2},
$$
where $J$ is the counterclockwise quarter-turn. Thus $\gamma_t=R_t\gamma+b_t$. Finally (7) gives $z_t'^2=z'^2$. At each point where $z'\ne0$, continuity in time fixes the original sign. At every zero of $z'$ both sides vanish. Therefore $z_t=z+\beta_t$. Substitution into (1) shows that the whole deformation is the same ambient rotation and translation on the full material band.

The hypothesis that $f$ is nonconstant is essential. If $f\equiv0$, a family of simple closed planar unit-speed curves with the same length produces flexible generalized cylinders $(\gamma_t(u),z(v))$. Choosing their planar unit normals as $\xi_t$ satisfies transversality and $\xi_t'\parallel\gamma_t'$. These cylinders are outside the varying-profile theorem. Nor does this cylinder example by itself close the top and bottom with a common-metric embedded surface.

## Nonzero generators with zero transverse determinant

The theorem also holds when $\xi(u)$ is everywhere nonzero but $h(u)$ is allowed to vanish or change sign. There are two cases, and neither silently assumes a positive minimum for $|h|$.

If $\lambda$ is not identically zero, the same $E$ normalization and $F,G$ equations give (5)--(8). If $h$ has a zero, equation (8) there forces $s\ge0$. On any connected open time component with $s>0$, the determinant $h_t$ is everywhere nonzero and has one sign $\varepsilon$. The simple closed trajectory then makes the degree of $\xi_t$ equal to $+1$ or $-1$. Formula (10) is real analytic for $s>0$ with limit zero at infinity. Hence the level set corresponding to that degree is discrete in $(0,\infty)$. On the connected time component, continuity forces $s$ to be a fixed positive number. Such a component cannot meet a time with $s=0$, even as an endpoint. Since the initial value is zero and the full time interval is connected, there is no such positive component. Thus $s=0$. The signs of $h_t$ at initial nonzero points are fixed by time continuity; at its initial zeros (8) gives zero. Since $c>0$ everywhere, the angular derivative of $\xi_t$ is defined on the full material circle and is the original one. The preceding rigid-motion reconstruction applies unchanged.

If $\lambda\equiv0$, the initial generator is a fixed nonzero planar vector. In a neighborhood of the initial time, $f_t$ remains nonconstant. Equation (3) then forces $\lambda_t=0$, so $\xi_t$ is constant in $u$ too. The initial function $a=\gamma'\cdot\xi$ is not identically zero, because a regular closed planar curve cannot have every tangent orthogonal to one fixed nonzero vector. Equality $f_t'a_t=f'a$ in (6), evaluated at one point where $a\ne0$, makes $f_t$ a scalar multiple of $f$ after the base value is removed. The same generator rescaling therefore fixes $f_t=f$ and $a_t=a$, and (7)--(8) follow. The original $h$ has a zero and changes sign, since its integral is $\det(\xi,\int\gamma')=0$. Negative $s$ is impossible at a zero. Positive $s$ would make $h_t$ everywhere nonzero of one sign, contradicting the same zero-integral identity for the constant vector $\xi_t$ and the closed curve $\gamma_t$. Thus $s=0$, and the preceding reconstruction proves local rigidity. Applying this argument again at each congruent time gives rigidity throughout the connected time interval.

This extension deliberately retains $c>0$. Merely assuming that $\xi$ is not identically zero is insufficient: if $\xi$ vanishes on an open $u$ interval, that interval is an actual generalized-cylinder strip $(\gamma(u),z(v))$. An interior bending of its planar unit-speed directrix can be compatible with its stationary endpoint germs. The extension does not rule out this local mechanism. Closing its other boundaries with a fixed-metric surface would be additional work.

## Consequence for the construction search

The explicit finite T-surface formulas cannot be used as a complete periodic, varying-profile annular receiver while retaining one material T-net and a simple closed trajectory. This includes the corresponding molding and axial subfamilies under the stated nondegeneracy assumptions. The obstruction is exact and needs no time derivatives, curvature estimate, or thin-body approximation.

It does not exclude changing the actual net, joining different open T patches with separately proved material seams, using a generator that vanishes on an open strip, a nonperiodic input, or a general Darboux solution. It supplies no numerical lower bound for the three Gram errors at $1$ ppm or $10^{-11}$. It is a scope check on a new candidate class, not completion of the closed-movie task.

No scientific computation or finite parameter search is used in this proof. The source was read directly in the cited primary paper; the turning and normalization arguments above were independently checked against the full material metric.
